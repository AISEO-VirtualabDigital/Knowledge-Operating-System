---
type: manual
domain: kos
status: evergreen
created: 2026-12-09
updated: 2026-12-09
tags:
  - type/manual
---

# Ingest Workflow

Pull knowledge out of a code repo and into the KOS — auto-classified by domain.

## Run it

```bash
python3 ~/Obsidian/KOS/93-Scripts/kos_ingest.py <repo>
```

`<repo>` can be:
- a **local path** — `~/code/my-project`
- a **git URL** — `https://github.com/owner/repo.git`
- **shorthand** — `owner/repo` (cloned shallow to a temp dir)

## Modes

| Mode | Flag | Where notes land |
|---|---|---|
| **Inbox** (default) | — | `40-Resources/` + a `suggest:` filing hint in frontmatter |
| **Auto-file** | `--auto-file` | straight into `30-Areas/<Domain>/<Subfolder>/` as seedlings |

Auto-file trades safety for speed: raw clips land in the knowledge library and
must be grown or pruned. Inbox mode keeps the two-week distill rule honest.
Default is inbox.

## Flags

```
--dry-run        print the plan, write nothing
--domain seo     force a domain (seo|automation|webdev|security|cross)
--auto-file      file directly into 30-Areas/
--max 40         cap on md files pulled
--force          overwrite existing notes with the same name
--vault PATH     ingest into a different vault
```

## What it does

1. Gathers `.md` files (skips `node_modules`, `tests`, `dist`, licenses, changelogs)
2. **Guesses the domain** from path + content keywords → `seo` / `automation` / `webdev` / `security` / `cross`
3. **Suggests a subfolder** (code-heavy → Snippets/Recipes, steps → Playbooks, else Techniques/Patterns)
4. Writes seedling notes with full frontmatter: `type: resource`, `domain`, `status: seedling`, `source`, `repo`, `origin`, `suggest`
5. Appends the run to `40-Resources/Ingests.md`
6. Re-runs skip existing notes (same name = already ingested)

## After every run (the human part)

- [ ] Review the notes — keep → link from the domain MOC, junk → `50-Archive/`
- [ ] Promote the durable parts into real playbooks/techniques — raw clips are not knowledge yet
- [ ] Within 2 weeks, or it rots (see [[KOS-Manual]])

## Related

- OS rules: [[KOS-Manual]] · Fields: [[KOS-Schema]] · Log: `40-Resources/Ingests.md`
- This script is part of the vault — it travels with the zip backup.
