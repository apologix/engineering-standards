---
id: ARC-003
title: Non-Authoritative Cache and Safe Degradation
category: architecture
status: active
normativity: recommended
scope: Caching layers, ephemeral session stores, and rate limiters
applies_when: When a system uses an in-memory or distributed cache alongside a primary store
capabilities:
  - caching
depends_on:
  - UNI-003
conflicts_with: []
summary: Never treat ephemeral caches as the source of truth for security or critical state; degrade safely on cache failure.
---

## Rule

Treat caches as non-authoritative performance optimizations, never as the sole source of truth for identity, authorization, or durable business workflows. When a cache is unavailable or stale, fail safely by falling back to the authoritative store or denying privileged actions—never by granting permissions from expired cache entries.

## Rationale

Caches evict entries, lose state on restart, and can drift from the primary database. Relying on them as authoritative causes silent data loss or security bypasses.

## Guidance

- Set explicit TTLs and clear invalidation rules for cached entries.
- Ensure critical write workflows and queued jobs are persisted in durable storage before acknowledging success.
- Define and test behavior when the cache backend is unreachable.

## Verification

- Run failure-mode tests with the cache unavailable or stale to confirm safe degradation and no unauthorized access.
- Verify no durable workflow state exists exclusively in volatile cache memory.

## Exceptions

- Purely ephemeral data with no durability or security impact (such as non-critical UI hints).
