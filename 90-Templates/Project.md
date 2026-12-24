---
type: project
domain: <% tp.system.prompt("Domain (seo/automation/webdev/security)", "seo") %>
status: active
priority: <% tp.system.prompt("Priority (high/medium/low)", "medium") %>
created: <% tp.date.now("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
tags:
  - type/project
---

# <% tp.file.title %>

> **Outcome:** what "done" looks like.
> **Client / site:**
> **Deadline:**

## Brief

- ...

## Tasks

- [ ] ...
- [ ] ... 📅 <% tp.date.now("YYYY-MM-DD", 7) %>

## Deliverables

- ...

## Log

- <% tp.date.now("YYYY-MM-DD") %> — started

## Linked knowledge

- Playbooks:
- Resources:
