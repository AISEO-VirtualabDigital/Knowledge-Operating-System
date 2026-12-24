---
type: dashboard
domain: kos
status: evergreen
created: 2026-12-08
updated: 2026-12-13
tags:
  - type/dashboard
---

# DSH Review

Everything needed for the weekly review (10–15 min). Open a new [[Weekly Review]] and work through this.

## Changed this week

```dataview
TABLE WITHOUT ID file.link AS "Note", domain AS "Domain", file.mtime AS "Edited"
FROM -"90-Templates" AND -"91-Dashboards" AND -"00-KOS" AND -"92-Journal"
WHERE file.mtime >= date(today) - dur(7 days)
SORT file.mtime DESC
LIMIT 30
```

## Open tasks (all)

```dataview
TASK
WHERE !completed
SORT due ASC
LIMIT 30
```

## Projects not touched in 14 days

```dataview
TABLE WITHOUT ID file.link AS "Project", status AS "Status", file.mtime AS "Last edit"
FROM "20-Projects"
WHERE file.name != "_Project-Template" AND file.mtime < date(today) - dur(14 days)
SORT file.mtime ASC
```

## Seedlings older than 14 days

```dataview
TABLE WITHOUT ID file.link AS "Seedling", domain AS "Domain"
FROM "30-Areas"
WHERE status = "seedling" AND created <= date(today) - dur(14 days)
SORT created ASC
```

## Evergreen, never reviewed

```dataview
TABLE WITHOUT ID file.link AS "Note", domain AS "Domain", created AS "Planted"
FROM "30-Areas"
WHERE status = "evergreen" AND !reviewed
SORT created ASC
LIMIT 30
```

## Review checklist

- [ ] Every open task has a due date or is deleted
- [ ] Seedlings: grow, reclassify or archive
- [ ] Projects: status still true?
- [ ] New captures in `40-Resources/` distilled or discarded

Back to [[KOS-Home]] · [[KOS-Manual]]
