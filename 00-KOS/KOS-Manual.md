---
type: manual
domain: kos
status: evergreen
created: 2026-12-08
updated: 2026-12-08
tags:
  - type/manual
---

# KOS Manual

How this Knowledge Operating System works. Read once, skim when lost.

## The loop

**Capture → Classify → Connect → Distill → Retrieve → Review**

1. **Capture** — raw stuff lands in `40-Resources/` (QuickAdd "Capture" button, or paste). No thinking yet.
2. **Classify** — give it `type` + `domain` + `status` frontmatter and the right template. Unguided notes rot; classified notes compound.
3. **Connect** — link it from the domain MOC in `10-Domains/` and from related notes. If nothing links to it, it doesn't exist.
4. **Distill** — when you use a note 3+ times, rewrite it into a playbook/technique in `30-Areas/`. Working knowledge becomes reusable knowledge.
5. **Retrieve** — search first (Omnisearch), then check dashboards, then the MOCs. Build notes so retrieval is trivial.
6. **Review** — weekly: [[DSH-Review]] + open loops + seedlings that deserve growth.

## Where things go

| Content | Folder | Template |
|---|---|---|
| OS docs, dashboards | `00-KOS/`, `91-Dashboards/` | — |
| Domain maps (MOCs) | `10-Domains/` | — |
| Client / site / build work | `20-Projects/` | [[Project]] |
| Reusable knowledge | `30-Areas/<Domain>/<Type>/` | [[Playbook]], [[Technique]], [[Snippet]], [[Recipe]], [[Tool]] |
| Raw captures, articles | `40-Resources/` | [[Resource]] |
| Retired stuff | `50-Archive/` | — |
| Templates | `90-Templates/` | — |
| Daily / weekly notes | `92-Journal/` | [[Daily]], [[Weekly Review]] |
| Scripts & workflows | `93-Scripts/` | — |

**Rule of thumb:** if you'd do it again next month → `30-Areas/`. If it's tied to a client or deadline → `20-Projects/`. If you might never look at it again → `40-Resources/`.

## Note types

- **Playbook** — a procedure with checkboxes: audits, launches, workflows. The unit of execution.
- **Technique** — a single method explained once (e.g. canonical tags). Linked *by* playbooks.
- **Recipe** — a concrete automation implementation (n8n-style steps, nodes, payloads).
- **Snippet** — copy-paste code/config (headers, JSON-LD, meta tags).
- **Tool** — what a tool is for, how you use it, what it costs.
- **Resource** — captured external content, to be distilled or discarded.
- **Project** — active work with status, tasks and deliverables.

## Properties & tags

Full reference: [[KOS-Schema]]. Non-negotiables:

- Every note in `30-Areas/` and `20-Projects/` has `type`, `domain`, `status`, `created`.
- Tags: `domain/*` and `type/*` mirror the properties (so graph + tag pane work).
- Status ladder: `seedling` (just planted) → `growing` (being used/revised) → `evergreen` (stable, still true) → `archived`.

## Linking rules

- MOCs (`10-Domains/`) link **down** to every note in their domain.
- Notes link **sideways** to siblings they relate to, and **up** to their MOC.
- Prefer `[[Note Name]]` wikilinks (auto-update on rename is ON).
- Never leave an orphan: if you can't link it anywhere, it belongs in `40-Resources/` until you know where.

## Templates & buttons

- Core Templates → `90-Templates/` (Templater engine, smart placeholders).
- QuickAdd buttons on the ribbon: **Capture**, **New Project**, **New Playbook**, **New Technique**.
- Periodic Notes: daily = `92-Journal/YYYY-MM-DD.md`, weekly = `92-Journal/Weekly/YYYY-[W]ww.md`.

## Task rules

- Tasks live inside notes as `- [ ] …` (Tasks plugin picks them up vault-wide).
- Add `📅 YYYY-MM-DD` for due dates, `🛫` start, `✅` done. Recurring: `🔁 every week`.
- DSH-Tasks is the single queue — don't keep private lists.

## Repo ingest

Have knowledge locked in a code repo? Pull it in, auto-classified:

```bash
python3 ~/Obsidian/KOS/93-Scripts/kos_ingest.py owner/repo
```

Notes land in `40-Resources/` (or `30-Areas/` with `--auto-file`) with domain and
filing suggestion pre-filled. Details + flags: [[Ingest Workflow]].

## Hygiene (10 min / week)

- Nothing stays `seedling` forever: grow it, or archive it.
- Broken links = fix or archive (search `[[` in global search).
- Duplicate notes → merge, keep the older name.
- Changelog: record structural changes in [[KOS-Changelog]].

See also: [[KOS-Home]] · [[KOS-Schema]] · [[KOS-Changelog]]
