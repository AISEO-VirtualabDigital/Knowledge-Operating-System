---
type: dashboard
domain: kos
status: evergreen
created: 2026-12-08
updated: 2026-12-13
tags:
  - type/dashboard
---

# DSH Tasks

Single task queue for the vault. Due dates via Tasks plugin (`📅 YYYY-MM-DD`).

## No due date

```dataview
TASK
WHERE !completed AND !due
LIMIT 25
```

## Due soon (next 14 days)

```dataview
TASK
WHERE !completed AND due AND due >= date(today) AND due <= date(today) + dur(14 days)
SORT due ASC
```

## Overdue

```dataview
TASK
WHERE !completed AND due AND due < date(today)
SORT due ASC
```

## Done this week

```dataview
TASK
WHERE completed AND completion >= date(today) - dur(7 days)
SORT completion DESC
LIMIT 20
```

Back to [[KOS-Home]]
