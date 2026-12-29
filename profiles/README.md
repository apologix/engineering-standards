# Profiles

Profiles are **optional**, declarative YAML recipes that group standard IDs and/or capabilities for common project shapes.

## Rules

- Profiles **never** duplicate prose from `standards/`. They only reference standard IDs and capability tags.
- A project does **not** need a profile to use `engineering-standards`.
- Profiles must stay minimal and avoid forcing unrelated capabilities (for example, `api-backend` does not force `authentication` or `database`).

## Format

```yaml
id: api-backend
title: API Backend
description: Baseline capabilities for service and HTTP/RPC APIs.
standards: []
capabilities:
  - api
  - observability
```
