---
id: ENG-API-001
title: Uniform Error Handling and Request Traceability
category: engineering
status: active
normativity: required
scope: HTTP, RPC, and service APIs
applies_when: When exposing an API to clients or internal services
capabilities:
  - api
  - observability
depends_on:
  - UNI-003
conflicts_with: []
summary: Return consistent structured error responses without leaking internals, and propagate a request identifier.
---

## Rule

Return a consistent, documented error payload structure across API endpoints without exposing stack traces, raw database errors, or internal implementation details. Generate or propagate a unique request/correlation identifier in both error responses and structured logs.

## Rationale

Uniform error shapes simplify client handling, prevent information disclosure, and allow operators to correlate user-reported failures with server logs quickly.

## Guidance

- Define a canonical error schema (for example: error code, safe message, and `request_id`).
- Map internal exceptions explicitly at the transport boundary rather than passing raw errors through.
- Include the correlation identifier in structured logs and outbound downstream calls where applicable.

## Verification

- Test error paths (validation, auth, not-found, internal failure) to confirm consistent schema and absence of internal traces.
- Verify logs for failed requests contain the same correlation identifier returned to the client.

## Exceptions

- Local development-only debug modes explicitly disabled in production environments.
