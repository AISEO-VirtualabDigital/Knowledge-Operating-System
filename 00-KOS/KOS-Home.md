---
type: dashboard
domain: kos
status: evergreen
created: 2026-12-08
updated: 2026-12-08
tags:
  - type/dashboard
---

# KOS Home

> Knowledge Operating System · Digital Marketing · SEO · Automation · Web Development · Cybersecurity

**Start here.** New to the vault? Read [[KOS-Manual]] first. Schema reference: [[KOS-Schema]].

## Domains

| Domain | Map of Content |
|---|---|
| SEO | [[SEO]] |
| Automation | [[Automation]] |
| Web Development | [[Web-Development]] |
| Cybersecurity | [[Cybersecurity]] |

## Active projects

```dataview
TABLE WITHOUT ID file.link AS "Project", status AS "Status", domain AS "Domain", priority AS "Priority"
FROM "20-Projects"
WHERE file.name != "_Project-Template" AND status != "done"
SORT choice(priority = "high", 0, choice(priority = "medium", 1, 2))
```

## Open tasks

```dataview
TASK
WHERE !completed
SORT due ASC
LIMIT 20
```

## Recently edited

```dataview
TABLE WITHOUT ID file.link AS "Note", domain AS "Domain", type AS "Type"
FROM -"90-Templates" AND -"91-Dashboards" AND -"00-KOS"
SORT file.mtime DESC
LIMIT 12
```

## Knowledge coverage

Notes per domain (seedlings = knowledge gaps worth growing):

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

## Dashboards

[[DSH-Projects]] · [[DSH-Tasks]] · [[DSH-Coverage]] · [[DSH-Review]]

## Daily loop

1. **Capture** — anything into [[Resource]] inbox → `40-Resources/`
2. **Classify** — template + properties (see [[KOS-Schema]])
3. **Connect** — link to the right domain MOC
4. **Distill** — promote working knowledge into a playbook
5. **Review** — weekly via `Weekly Review` note

Back to [[KOS-Manual]] · [[KOS-Changelog]]
