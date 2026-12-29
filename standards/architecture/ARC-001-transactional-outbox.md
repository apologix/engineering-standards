---
id: ARC-001
title: Transactional Outbox for External Side Effects
category: architecture
status: active
normativity: recommended
scope: Distributed workflows and external system synchronization
applies_when: When domain state changes must reliably trigger external API calls or asynchronous provisioning
capabilities:
  - async-jobs
  - integrations
depends_on:
  - ENG-DATA-001
conflicts_with: []
summary: Persist external synchronization jobs atomically with domain state and process them asynchronously with idempotency.
---

## Rule

Do not execute unreliable external network calls directly inside core domain write paths when consistency matters. Record outbound work in an outbox table/queue within the same atomic transaction as the domain change, and process jobs asynchronously with explicit lifecycle states, worker leasing, retry backoff, dead-letter handling, and idempotent delivery.

## Rationale

Direct network calls inside business transactions couple availability to external services and create partial-failure states where local state commits while the remote call fails (or vice versa).

## Guidance

- Model explicit job states (e.g., `pending`, `processing`, `completed`, `failed`, `dead_letter`).
- Use worker leases/locks with stale-job recovery so crashed workers do not stall processing.
- Apply exponential backoff with jitter and ensure target operations are idempotent.

## Verification

- Verify domain write modules do not invoke external HTTP clients directly where outbox delivery is required.
- Test crash recovery, duplicate execution idempotency, and dead-letter transition on persistent failure.

## Exceptions

- Synchronous, user-blocking reads or interactive checks where immediate external response is inherently required and no local state mutation is committed.
