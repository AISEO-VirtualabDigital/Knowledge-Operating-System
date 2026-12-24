![KOS — Knowledge Operating System](assets/banner.svg)

# KOS — Knowledge Operating System

[![stars](https://img.shields.io/github/stars/AISEO-VirtualabDigital/Knowledge-Operating-System?style=flat-square)](https://github.com/AISEO-VirtualabDigital/Knowledge-Operating-System/stargazers)
[![forks](https://img.shields.io/github/forks/AISEO-VirtualabDigital/Knowledge-Operating-System?style=flat-square)](https://github.com/AISEO-VirtualabDigital/Knowledge-Operating-System/forks)
[![last commit](https://img.shields.io/github/last-commit/AISEO-VirtualabDigital/Knowledge-Operating-System?style=flat-square)](https://github.com/AISEO-VirtualabDigital/Knowledge-Operating-System/commits/main)
[![issues](https://img.shields.io/github/issues/AISEO-VirtualabDigital/Knowledge-Operating-System?style=flat-square)](https://github.com/AISEO-VirtualabDigital/Knowledge-Operating-System/issues)
[![repo size](https://img.shields.io/github/repo-size/AISEO-VirtualabDigital/Knowledge-Operating-System?style=flat-square)](https://github.com/AISEO-VirtualabDigital/Knowledge-Operating-System)
[![license](https://img.shields.io/badge/license-AGPL--3.0--only-blue?style=flat-square)](LICENSE)
[![Obsidian](https://img.shields.io/badge/Obsidian-vault%20template-7C3AED?style=flat-square)](https://obsidian.md)
[![template](https://img.shields.io/badge/template-blank%20%2F%20ready--to--use-092742?style=flat-square)](#quick-start)
[![agent-ready](https://img.shields.io/badge/agent--ready-Hermes--style-D7E600?style=flat-square)](#the-hermes-growth-logic)

A blank, ready-to-use **Obsidian vault template** for people who do knowledge
work with AI agents: SEO, automation, web development, cybersecurity — or any
domain you map into it.

KOS is not a pile of notes. It is an operating system for knowledge:
every note has a type, a domain, and a status; dashboards surface what needs
attention; and an AI agent (Hermes-style) can read, file, and improve the vault
with you — so the more you use it, the smarter the system gets.

> **Blank template.** This repository contains structure, templates,
> dashboards, and one example playbook only. No personal notes, no client
> data, no credentials.

---

## The loop

**Capture → Classify → Connect → Distill → Retrieve → Review**

1. **Capture** — raw material lands in `40-Resources/`. No thinking yet.
2. **Classify** — give it `type` + `domain` + `status` frontmatter and the
   right template. Unguided notes rot; classified notes compound.
3. **Connect** — link it from its domain Map of Content (MOC) in
   `10-Domains/` and from related notes. If nothing links to it, it doesn't exist.
4. **Distill** — used a note 3+ times? Rewrite it into a playbook or
   technique in `30-Areas/`. Working knowledge becomes reusable knowledge.
5. **Retrieve** — search first, then dashboards, then MOCs.
6. **Review** — weekly: open loops, seedlings that deserve growth, archive
   what died.

```mermaid
flowchart LR
    A[Capture<br/>40-Resources] --> B[Classify<br/>type · domain · status]
    B --> C[Connect<br/>domain MOCs]
    C --> D[Distill<br/>30-Areas playbooks]
    D --> E[Retrieve<br/>search · dashboards]
    E --> F[Review<br/>weekly]
    F --> A
    D -. agent learns .-> G[Hermes-style agent<br/>skills + memory]
    G -. files · patches · audits .-> C
```

## Vault structure

| Folder | What lives there |
|---|---|
| `00-KOS/` | Home, Manual, Schema, Changelog — start at `KOS-Home.md` |
| `10-Domains/` | Domain Maps of Content (SEO, Automation, Web Development, Cybersecurity) |
| `20-Projects/` | Active work with status, tasks, deliverables |
| `30-Areas/` | Reusable knowledge: playbooks, techniques, recipes, snippets, tools |
| `40-Resources/` | Raw captures and ingests, waiting to be distilled or discarded |
| `50-Archive/` | Retired material |
| `90-Templates/` | Note templates (Daily, Project, Playbook, Technique, …) |
| `91-Dashboards/` | Dataview dashboards: projects, tasks, coverage, review |
| `92-Journal/` | Daily and weekly notes |
| `93-Scripts/` | Ingest workflow + `kos_ingest.py` repo-ingest helper |
| `examples/` | Sample filled notes showing the schema in use |
| `.obsidian/` | Preconfigured settings + community plugins (see below) |

**Rule of thumb:** you'd do it again next month → `30-Areas/`.
Tied to a client or deadline → `20-Projects/`.
Might never look again → `40-Resources/`.

## Note types & status ladder

- **Playbook** — a procedure with checkboxes. The unit of execution.
- **Technique** — one method explained once, linked *by* playbooks.
- **Recipe** — a concrete automation implementation.
- **Snippet** — copy-paste code/config.
- **Tool** — what a tool is for, how you use it, what it costs.
- **Resource** — captured external content.
- **Project** — active work with status and deliverables.

Status: `seedling` → `growing` → `evergreen` → `archived`.
Full frontmatter reference: [`00-KOS/KOS-Schema.md`](00-KOS/KOS-Schema.md).

## The Hermes growth logic

KOS is designed to be operated **with** an AI agent, not just read by one.
The pattern (proven in daily use with a self-improving local agent):

- **The vault is the agent's long-term memory.** Structured frontmatter +
  MOCs mean the agent can find, file, and cross-link knowledge reliably
  instead of guessing.
- **Work produces playbooks.** After a real task (an audit, a build, a fix),
  the agent distills what worked into a playbook or patches an existing skill.
  The second run starts from the first run's lessons.
- **Self-audit closes the loop.** Periodically the agent audits the vault
  itself — broken links, schema drift, missing backups, stale seedlings —
  logs findings in `KOS-Changelog.md`, and applies approved fixes in batches.
- **You stay the approver.** The agent proposes; you approve structural
  changes. Growth is compounding, but never unsupervised.

Result: the more you use KOS, the more reusable knowledge and agent skill it
accumulates. That is the whole point.

## Quick start

1. Clone or download this repository.
2. Open the folder as a vault in [Obsidian](https://obsidian.md).
3. When prompted, trust the vault / enable community plugins
   (Dataview, Tasks, Templater, QuickAdd, Omnisearch, Kanban, Excalidraw,
   Periodic Notes are preconfigured in `.obsidian/`).
4. Open `00-KOS/KOS-Home.md`, then read `00-KOS/KOS-Manual.md` once.
5. Capture your first resource, classify it, link it from a domain MOC.
6. Rename/add domains in `10-Domains/` to match your work.

### Repo ingest (optional)

Pull knowledge out of a code repo into the vault, auto-classified:

```bash
python3 93-Scripts/kos_ingest.py owner/repo
```

Details: [`93-Scripts/Ingest Workflow.md`](93-Scripts/Ingest%20Workflow.md).

## Samples

- [`examples/Sample Playbook.md`](examples/Sample%20Playbook.md) — a filled playbook
- [`examples/Sample Project.md`](examples/Sample%20Project.md) — a filled project note
- [`examples/Sample Daily.md`](examples/Sample%20Daily.md) — a daily note in the loop
- [`30-Areas/SEO/Playbooks/Example Playbook.md`](30-Areas/SEO/Playbooks/Example%20Playbook.md) — in-vault example

## Hygiene (10 min / week)

- Nothing stays `seedling` forever: grow it, or archive it.
- Broken links = fix or archive.
- Duplicate notes → merge, keep the older name.
- Record structural changes in `00-KOS/KOS-Changelog.md`.
- Back up the vault (git or zip). A knowledge OS without backup is a rumor.

## Plugins & credits

Community plugins bundled under `.obsidian/plugins/` belong to their
respective authors and keep their upstream licenses: Dataview, Tasks,
Templater, QuickAdd, Omnisearch, Kanban, Excalidraw, Periodic Notes.
Update or remove them via Obsidian's Community Plugins browser as you like.

## License

**AGPL-3.0-only.** See [`LICENSE`](LICENSE) for the full text.

Forks are allowed only under the AGPL-3.0 terms — if you modify KOS or
run a modified version as a network service, you must publish your
corresponding source code under the same license.

Bundled community plugins under `.obsidian/plugins/` belong to their
respective authors and keep their upstream licenses.
