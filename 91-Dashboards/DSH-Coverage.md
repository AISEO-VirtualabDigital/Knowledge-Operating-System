---
type: dashboard
domain: kos
status: evergreen
created: 2026-12-08
updated: 2026-12-08
tags:
  - type/dashboard
---

# DSH Coverage

Where the knowledge is thin. Seedlings = gaps to grow, empty sections = gaps to fill.

## Notes per type

```dataview
TABLE WITHOUT ID type AS "Type", length(rows) AS "Notes"
FROM "30-Areas"
GROUP BY type
```

## Per domain × status

```dataview
TABLE WITHOUT ID domain AS "Domain", length(rows) AS "Notes"
FROM "30-Areas"
GROUP BY domain
```

```dataview
TABLE WITHOUT ID status AS "Status", length(rows) AS "Notes"
FROM "30-Areas"
GROUP BY status
```

## Seedlings to review

```dataview
TABLE WITHOUT ID file.link AS "Note", domain AS "Domain", created AS "Planted"
FROM "30-Areas"
WHERE status = "seedling" AND created <= date(today) - dur(14 days)
SORT created ASC
```

## Orphans (not linked from anywhere) — run manually

Global search: `file:30-Areas` then check Backlinks of suspects, or use the graph's orphan view.

Back to [[KOS-Home]]
