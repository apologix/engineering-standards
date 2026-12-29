---
id: ENG-DATA-001
title: Enforce Critical Data Invariants and Safe Migrations
category: engineering
status: active
normativity: required
scope: Persistent data stores and schema evolution
applies_when: When a project persists business state in a database or structured store
capabilities:
  - database
depends_on:
  - UNI-005
conflicts_with: []
summary: Enforce critical domain invariants at the data layer and keep schema migrations incremental and non-destructive.
---

## Rule

Enforce critical domain invariants (uniqueness, referential integrity, valid state constraints) in the authoritative data store rather than relying solely on application-layer validation. Keep schema migrations incremental, reviewable, and safe for zero-data-loss deployment.

## Rationale

Application code changes frequently and can be bypassed by concurrent requests, background jobs, or scripts. Data-layer constraints protect long-term integrity, and incremental migrations prevent irreversible outages.

## Guidance

- Use database constraints (foreign keys, unique constraints, check constraints) for invariants that must never be violated.
- Prefer stable surrogate identifiers over mutable attributes (such as email addresses) for cross-system linkage.
- Split breaking schema changes into expand-and-contract steps instead of running destructive drops automatically.

## Verification

- Review migration scripts for destructive operations (`DROP`, `TRUNCATE`, lossy type changes) before execution.
- Test migrations forward on a clean or staging dataset and verify constraint enforcement with negative tests.

## Exceptions

- Ephemeral caches, scratch tables, or non-authoritative projections that can be rebuilt deterministically from the source of truth.
