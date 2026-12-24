#!/usr/bin/env python3
"""kos_ingest — bring knowledge from a code repository into the KOS vault.

Usage:
  python3 kos_ingest.py <repo-path | git-url | owner/repo>
  python3 kos_ingest.py owner/repo --dry-run
  python3 kos_ingest.py ./my-repo --auto-file --domain seo

Modes:
  (default)   drafts go to 40-Resources/ with a `suggest:` filing hint
  --auto-file drafts go straight to 30-Areas/<Domain>/<Subfolder>/ as seedlings

Stdlib only. Vault root is derived from this script's location (93-Scripts/).
"""

from __future__ import annotations

import argparse
import datetime
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

# ---------------------------------------------------------------- config ----

DOMAINS = ("seo", "automation", "webdev", "security", "cross")
DOMAIN_FOLDER = {
    "seo": "SEO",
    "automation": "Automation",
    "webdev": "Web-Development",
    "security": "Cybersecurity",
    "cross": "",
}
MOC = {
    "seo": "SEO",
    "automation": "Automation",
    "webdev": "Web-Development",
    "security": "Cybersecurity",
    "cross": "KOS-Home",
}

KEYWORDS: dict[str, list[str]] = {
    "seo": [
        "seo", "serp", "keyword", "crawl", "sitemap", "backlink", "search console",
        "canonical", "hreflang", "core web vitals", "robots.txt", "structured data",
        "schema.org", "ranking", "on-page", "on page", "organic search", "llmo",
        "ai overview", "indexing", "redirect", "meta description", "title tag",
    ],
    "automation": [
        "n8n", "zapier", "webhook", "workflow", "automation", "cron", "scheduler",
        "pipeline", "trigger", "make.com", "airtable", "no-code", "orchestration",
        "erroneous", "retry", "queue",
    ],
    "webdev": [
        "react", "vue", "angular", "svelte", "typescript", "javascript", "frontend",
        "backend", "next.js", "rest api", "graphql", "database", "docker",
        "kubernetes", "css", "html", "component", "framework", "vite", "webpack",
        "node.js", "python", "api", "npm", "compiler",
    ],
    "security": [
        "cve", "vulnerab", "xss", "csrf", "owasp", "pentest", "exploit", "malware",
        "phishing", "encryption", "2fa", "hardening", "incident", "breach",
        "authentication", "access control", "ransomware", "security", "jwt",
        "sanitize", "payload",
    ],
}

SKIP_DIRS = {
    ".git", "node_modules", "vendor", "dist", "build", ".next", "target",
    "__pycache__", ".venv", "venv", "coverage", ".github", ".gitlab", "locale",
    "translations", "__tests__", "tests", "test", "e2e", "fixtures",
}
SKIP_NAMES = {
    "license.md", "licence.md", "copying.md", "changelog.md", "changes.md",
    "code_of_conduct.md", "contributing.md", "security.md.bak",
}
MAX_FILE_CHARS = 60_000
DEFAULT_MAX_FILES = 40

# ------------------------------------------------------------- utilities ----


def slugify(s: str, limit: int = 70) -> str:
    s = s.strip()
    s = re.sub(r'[<>:"/\\|?*\[\]#^`]', "-", s)
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"-{2,}", "-", s).strip("-._ ")
    s = s[:limit].rstrip("-._ ")
    return s or "note"


def strip_frontmatter(text: str) -> str:
    if text.startswith("---"):
        m = re.match(r"^---\s*\n.*?\n---\s*\n?", text, re.S)
        if m:
            return text[m.end():]
    return text


def first_heading(text: str) -> str | None:
    m = re.search(r"(?m)^#\s+(.+?)\s*$", text)
    if m:
        title = re.sub(r"[*_`]", "", m.group(1)).strip()
        return title or None
    return None


def guess_domain(rel: str, content: str) -> str:
    path = rel.lower().replace("\\", "/")
    body = content.lower()
    scores: dict[str, int] = {}
    for dom, kws in KEYWORDS.items():
        score = 0
        for kw in kws:
            score += path.count(kw) * 3 + body.count(kw)
        scores[dom] = score
    best = max(scores, key=lambda k: scores[k])
    return best if scores[best] > 0 else "cross"


def suggest_subfolder(domain: str, content: str) -> str:
    fences = len(re.findall(r"(?m)^\s*```", content)) // 2
    steps = bool(
        re.search(r"(?im)^(#{2,3}\s+(steps?|procedure|how to|workflow)\b|- \[ \])", content)
    )
    if fences >= 3:
        return {
            "webdev": "Snippets",
            "automation": "Recipes",
            "seo": "Techniques",
            "security": "Baselines",
        }.get(domain, "Playbooks")
    if steps:
        return "Playbooks"
    return {
        "seo": "Techniques",
        "webdev": "Patterns",
        "automation": "Playbooks",
        "security": "Playbooks",
    }.get(domain, "Playbooks")


def quote(v: str) -> str:
    return '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'


# --------------------------------------------------------------- gather ----


def resolve_source(source: str) -> tuple[Path, str, str, tempfile.TemporaryDirectory | None]:
    """Return (root, repo_label, source_url, tempdir_or_None)."""
    p = Path(source).expanduser()
    if p.is_dir():
        root = p.resolve()
        label = root.name
        url = ""
        try:
            out = subprocess.run(
                ["git", "-C", str(root), "remote", "get-url", "origin"],
                capture_output=True, text=True, timeout=10,
            )
            if out.returncode == 0:
                url = out.stdout.strip()
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass
        return root, label, url or str(root), None

    if re.fullmatch(r"[\w.-]+/[\w.-]+", source) and "/" in source:
        url = f"https://github.com/{source}.git"
    elif source.startswith(("http://", "https://", "git@")):
        url = source
    else:
        sys.exit(f"error: not a directory and not a git URL: {source}")

    tmp = tempfile.TemporaryDirectory(prefix="kos-ingest-")
    dest = Path(tmp.name) / "repo"
    print(f"cloning {url} …")
    r = subprocess.run(
        ["git", "clone", "--depth", "1", "--quiet", url, str(dest)],
        capture_output=True, text=True, timeout=300,
    )
    if r.returncode != 0:
        tmp.cleanup()
        sys.exit(f"error: git clone failed:\n{r.stderr.strip()}")
    label = dest.name
    return dest, label, url, tmp


def collect_markdown(root: Path, max_files: int) -> list[Path]:
    files: list[Path] = []
    for p in sorted(root.rglob("*.md")):
        rel = p.relative_to(root)
        if any(part.lower() in SKIP_DIRS for part in rel.parts):
            continue
        if rel.name.lower() in SKIP_NAMES:
            continue
        if rel.name.lower().startswith("license"):
            continue
        files.append(p)
        if len(files) >= max_files:
            break
    return files


# ---------------------------------------------------------------- write ----


def build_note(
    repo: str, url: str, rel: str, content: str, domain: str,
    suggest: str | None, today: str,
) -> str:
    body = strip_frontmatter(content)
    if len(body) > MAX_FILE_CHARS:
        body = body[:MAX_FILE_CHARS] + f"\n\n… *(truncated at {MAX_FILE_CHARS} chars — read the source)*"
    title = first_heading(body) or Path(rel).stem
    title = title.replace("[", "").replace("]", "")[:100]

    fm = [
        "---",
        "type: resource",
        f"domain: {domain}",
        "status: seedling",
        f"created: {today}",
        f"updated: {today}",
        f"source: {quote(url)}",
        f"repo: {quote(repo)}",
        f"origin: {quote(rel)}",
    ]
    if suggest:
        fm.append(f"suggest: {quote(suggest)}")
    fm += ["tags:", "  - type/resource", f"  - domain/{domain}", "---", ""]

    header = [
        f"# {title}",
        "",
        f"> Ingested from `{repo}` · `{rel}` · {today}",
    ]
    if suggest:
        header.append(
            f"> Suggested filing: **{suggest}** → review per [[KOS-Manual]] "
            f"(distill or discard within 2 weeks)"
        )
    else:
        header.append(
            "> Auto-filed as a seedling — distill into a real note per [[KOS-Manual]]"
        )
    header += [
        "",
        "## Distill",
        f"- [ ] Keep? Link it from the [[{MOC[domain]}]] MOC or move to `50-Archive/`",
        "- [ ] Promote: rewrite the durable part into a playbook/technique/snippet",
        "",
        "---",
        "",
        body.strip(),
        "",
    ]
    return "\n".join(fm + header)


def update_ingest_index(index: Path, repo: str, url: str, count: int, mode: str, today: str) -> None:
    row = f"| {today} | {repo} | {count} | {mode} | {url} |"
    if index.exists():
        text = index.read_text(encoding="utf-8")
        if row not in text:
            index.write_text(text.rstrip("\n") + "\n" + row + "\n", encoding="utf-8")
    else:
        index.write_text(
            "# Repo Ingests\n\n"
            "Every `kos_ingest.py` run. Notes land in `40-Resources/` (or "
            "`30-Areas/` with `--auto-file`) — see [[Ingest Workflow]].\n\n"
            "| Date | Repo | Files | Mode | Source |\n"
            "|---|---|---|---|---|\n" + row + "\n",
            encoding="utf-8",
        )


# ----------------------------------------------------------------- main ----


def main() -> int:
    ap = argparse.ArgumentParser(description="Ingest repo knowledge into the KOS vault")
    ap.add_argument("source", help="local path, git URL, or owner/repo shorthand")
    ap.add_argument("--vault", type=Path, default=None, help="vault root (default: parent of this script)")
    ap.add_argument("--auto-file", action="store_true", help="write directly into 30-Areas/<Domain>/ instead of 40-Resources/")
    ap.add_argument("--domain", choices=DOMAINS, help="force a domain instead of auto-detect")
    ap.add_argument("--max", type=int, default=DEFAULT_MAX_FILES, help=f"max md files (default {DEFAULT_MAX_FILES})")
    ap.add_argument("--dry-run", action="store_true", help="print the plan, write nothing")
    ap.add_argument("--force", action="store_true", help="overwrite existing notes with the same name")
    args = ap.parse_args()

    script_dir = Path(__file__).resolve().parent
    vault = (args.vault or script_dir.parent).resolve()
    if not (vault / "00-KOS").is_dir():
        sys.exit(f"error: {vault} does not look like the KOS vault")

    tmp: tempfile.TemporaryDirectory | None = None
    try:
        root, label, url, tmp = resolve_source(args.source)
        files = collect_markdown(root, args.max)
        if not files:
            print("no markdown files found (after skips)")
            return 2

        today = datetime.date.today().isoformat()
        repo_label = slugify(label, 40)
        inbox = vault / "40-Resources"
        plan: list[tuple[Path, str, str | None, str, str, str]] = []  # dest, domain, suggest, rel, content, name

        for f in files:
            rel = str(f.relative_to(root)).replace("\\", "/")
            try:
                content = f.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            domain = args.domain or guess_domain(rel, content)
            folder = DOMAIN_FOLDER[domain]
            sub = suggest_subfolder(domain, content)
            name = slugify(f"{repo_label} - {Path(rel).with_suffix('').as_posix()}", 90)
            if args.auto_file and folder:
                dest_dir = vault / "30-Areas" / folder / sub
                suggest = None
            else:
                dest_dir = inbox
                if folder:
                    suggest = f"30-Areas/{folder}/{sub}"
                else:
                    suggest = "30-Areas (pick a domain first)"
            plan.append((dest_dir, domain, suggest, rel, content, name))

        # dry run report
        print(f"repo: {label}  files: {len(plan)}  mode: {'auto-file' if args.auto_file else 'inbox'}")
        for dest_dir, domain, suggest, rel, _c, name in plan:
            flag = " (exists)" if (dest_dir / f"{name}.md").exists() and not args.force else ""
            print(f"  [{domain:10s}] {rel}  ->  {dest_dir.relative_to(vault)}/{name}.md{flag}")
        if args.dry_run:
            print("dry run — nothing written")
            return 0

        written = 0
        skipped = 0
        for dest_dir, domain, suggest, rel, content, name in plan:
            dest_dir.mkdir(parents=True, exist_ok=True)
            final = dest_dir / f"{name}.md"
            if final.exists() and not args.force:
                skipped += 1
                continue
            final.write_text(
                build_note(repo_label, url, rel, content, domain, suggest, today),
                encoding="utf-8",
            )
            written += 1

        if not args.dry_run:
            update_ingest_index(inbox / "Ingests.md", repo_label, url, written,
                                "auto-file" if args.auto_file else "inbox", today)

        print(f"done: {written} written, {skipped} skipped (already present)")
        if written and not args.auto_file:
            print("next: review 40-Resources/ — distill or discard (see [[Ingest Workflow]])")
        elif written:
            print("next: grow the seedlings in 30-Areas/ into real notes")
        return 0
    finally:
        if tmp is not None:
            tmp.cleanup()


if __name__ == "__main__":
    sys.exit(main())
