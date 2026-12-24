---
type: manual
domain: kos
status: evergreen
created: 2026-12-08
updated: 2026-12-13
tags:
  - type/manual
---

# KOS Changelog

Structural changes to the OS (not daily content). Newest first.

## 2026-12-13 — v1.2.0

- Optimization pass (audit by MuseSpark-X): schema drift fixed — `baseline`, `pattern`, `reference`, `moc`, `daily` types and the project status ladder (`active`/`blocked`/`done`) now documented in [[KOS-Schema]].
- [[DSH-Review]]: "Changed this week" now filters on edit time (was creation); seedling list now actually filters older-than-14-days; new "Evergreen, never reviewed" section so the status ladder gets exercised honestly.
- [[DSH-Tasks]]: "Due soon" no longer double-lists overdue tasks.
- Removed stray test files: `Untitled.canvas`, `40-Resources/Untitled.base`, test Excalidraw drawing, un-rendered journal copy `92-Journal/2026-12-09.md`.
- Created missing `40-Resources/Ingests.md` (referenced since v1.1.0).
- Registered schema properties in `.obsidian/types.json` (dates render as dates in Properties UI); added `.gitignore` for git readiness. Template zip excludes `.obsidian/workspace.json` (personal window state).

## 2026-12-09 — v1.1.0

- Added `93-Scripts/` with `kos_ingest.py` — repo → notes ingestion, auto-classifies domain, inbox or `--auto-file` mode → [[Ingest Workflow]].
- Schema: new ingest properties `repo`, `origin`, `suggest`.
- `40-Resources/Ingests.md` — running log of ingest runs.

## 2026-12-08 — v1.0.0

- Vault created: `~/Obsidian/KOS`.
- Structure: `00-KOS` · `10-Domains` · `20-Projects` · `30-Areas` · `40-Resources` · `50-Archive` · `90-Templates` · `91-Dashboards` · `92-Journal`.
- Domain MOCs: [[SEO]], [[Automation]], [[Web-Development]], [[Cybersecurity]].
- Plugins: Dataview, Templater, Tasks, QuickAdd, Excalidraw, Kanban, Periodic Notes, Omnisearch.
- Seed content: 45+ playbooks, techniques, recipes, snippets, baselines across the 4 domains.
- Dashboards: [[KOS-Home]], [[DSH-Projects]], [[DSH-Tasks]], [[DSH-Coverage]], [[DSH-Review]].

Rules for future entries: one line per change, date + version, only OS-level changes.

Back to [[KOS-Manual]]
