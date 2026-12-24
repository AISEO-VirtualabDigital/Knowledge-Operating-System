---
type: manual
domain: kos
status: evergreen
created: 2026-12-08
updated: 2026-12-13
tags:
  - type/manual
---

# KOS Schema

Frontmatter + tag contract for the vault. Dashboards query these — keep them exact.

## Properties

| Property | Values | Required on |
|---|---|---|
| `type` | `playbook` · `technique` · `recipe` · `snippet` · `tool` · `resource` · `project` · `note` · `dashboard` · `manual` · `baseline` · `pattern` · `reference` · `moc` · `daily` | all notes |
| `domain` | `seo` · `automation` · `webdev` · `security` · `kos` · `cross` | all except pure templates |
| `status` | `seedling` · `growing` · `evergreen` · `archived` | all notes |
| `created` | `YYYY-MM-DD` | all notes |
| `updated` | `YYYY-MM-DD` | when edited |
| `project` | project note name | notes tied to a project |
| `source` | URL or origin | resources, distilled notes |
| `priority` | `high` · `medium` · `low` | projects, tasks |
| `reviewed` | `YYYY-MM-DD` | last date the note was verified |
| `repo` | `owner/repo` or path | notes made by [[Ingest Workflow]] |
| `origin` | path inside the repo | notes made by [[Ingest Workflow]] |
| `suggest` | target folder, e.g. `30-Areas/SEO/Techniques` | inbox ingests awaiting filing |

## Tags

Tags mirror properties so both the tag pane and Dataview work:

```
domain/seo        domain/automation      domain/webdev      domain/security
type/playbook     type/technique         type/recipe        type/snippet
type/tool         type/resource          type/project       type/dashboard
type/baseline     type/pattern           type/reference     type/moc          type/daily
status/seedling   status/growing         status/evergreen
```

Do **not** invent freehand tags. Need a new one → add it here first.

## Status ladder

1. **seedling** — captured, minimal or unverified. Must be reviewed within 2 weeks.
2. **growing** — actively used, revised, imperfect.
3. **evergreen** — stable procedure, reviewed (`reviewed:` set), still true.
4. **archived** — retired; lives in `50-Archive/`, links still work.

Projects use their own ladder instead: `active` → `blocked` → `done` (then move to `50-Archive/`). Dashboards sort on these values — keep them exact.

## Naming

- Notes: `Title Case`, no abbreviations, no dates in the filename (dates are frontmatter).
- Projects: `PRJ-Client or Site Name`.
- Dashboards: `DSH-Name`.
- Resources: `Source Title` (trim to ≤ 8 words).

## Markdown conventions

- Checkboxes only for real actionable steps; `- [ ]` + `📅` due date when it has a deadline.
- One H1 per note (the title). H2 sections. No H3 unless the note is long.
- Tables for comparisons; callouts (`> [!tip]`) for the one thing that matters.
- Attachments → `40-Resources/attachments/`.

## Dataview expectations

- `domain` and `type` must be lowercase exactly as above (queries group on them).
- Projects must NOT use `status: done` until closed (then move to `50-Archive/`).
- Tasks: use Tasks-plugin syntax, not Dataview inline fields.

Back to [[KOS-Manual]] · [[KOS-Home]]
