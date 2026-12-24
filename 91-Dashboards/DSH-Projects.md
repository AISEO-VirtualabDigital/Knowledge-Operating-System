---
type: dashboard
domain: kos
status: evergreen
created: 2026-12-08
updated: 2026-12-08
tags:
  - type/dashboard
---

# DSH Projects

All active work with status, domain and priority.

```dataview
TABLE WITHOUT ID file.link AS "Project", status AS "Status", domain AS "Domain", priority AS "Priority", choice(deadline = none, "—", string(deadline)) AS "Deadline"
FROM "20-Projects"
WHERE file.name != "_Project-Template"
SORT choice(status = "active", 0, choice(status = "blocked", 1, 2)), choice(priority = "high", 0, choice(priority = "medium", 1, 2))
```

Closed projects move to `50-Archive/`.

**Create one:** QuickAdd "New Project" · template [[Project]]

Back to [[KOS-Home]]
