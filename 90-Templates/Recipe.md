---
type: recipe
domain: <% tp.system.prompt("Domain (seo/automation/webdev/security)", "automation") %>
status: seedling
created: <% tp.date.now("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
tags:
  - type/recipe
---

# <% tp.file.title %>

> **Trigger:** what starts it.
> **Output:** what lands where.

## Flow

1. **Trigger** (webhook / schedule / event):
2. **Validate:**
3. **Transform:**
4. **Deliver:**
5. **On error:** → [[Error Workflow Pattern]]

## Node / step details

| Step | Detail |
|---|---|
| | |

## Payload example

```json
{}
```

## Testing

- [ ] Happy path
- [ ] Empty / invalid input
- [ ] Downstream failure → error workflow fires

## Related

- MOC: [[Automation]]
