---
id: ENG-API-002
title: Idempotency and Concurrency Safety
category: engineering
status: active
normativity: required
scope: State-mutating APIs, webhooks, background jobs, and concurrent writes
applies_when: When handling write operations that may be retried or executed concurrently
capabilities:
  - api
  - database
depends_on:
  - ENG-DATA-001
conflicts_with: []
summary: Make retryable write operations idempotent and guard critical state transitions against race conditions.
---

## Rule

Design retryable write endpoints, webhooks, and background jobs to be idempotent so duplicate deliveries do not create duplicate records, double charges, or inconsistent state. Protect critical read-modify-write transitions with atomic database constraints, transactions, or optimistic/pessimistic locking rather than unprotected check-then-act application code.

## Rationale

Network retries, double clicks, and concurrent requests are normal in distributed systems. Non-idempotent writes and unprotected race conditions lead to corrupted balances, duplicate records, and hard-to-reproduce production incidents.

## Guidance

- Accept and persist idempotency keys (or enforce unique business/event keys) for critical creation, billing, and webhook operations.
- Perform conditional state updates atomically (e.g., `UPDATE ... WHERE status = 'pending'` or unique constraint enforcement) inside transactions.
- Document retry safety clearly on API contracts and job handlers.

## Verification

- Test sending identical requests or webhook events twice and verify the second execution does not duplicate side effects.
- Review critical state transitions for check-then-act race conditions under concurrent execution.

## Exceptions

- Naturally idempotent read-only operations (`GET`, `HEAD`, `OPTIONS`) or non-critical append-only telemetry.
