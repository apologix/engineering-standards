---
id: ENG-SEC-001
title: Separate Authentication from Authorization
category: engineering
status: active
normativity: required
scope: Protected APIs, services, and multi-user applications
applies_when: When a system authenticates users or services and enforces access control
capabilities:
  - authentication
  - authorization
depends_on:
  - UNI-003
conflicts_with: []
summary: Verify identity separately from permissions and resolve effective authorization on the server.
---

## Rule

Treat authentication (who the caller is) and authorization (what the caller is allowed to do) as distinct concerns. Never grant privileged access solely by trusting client-supplied role flags or stale identity claims when authoritative permission state exists on the server.

## Rationale

Conflating identity tokens with live authorization state leads to privilege escalation, stale permission windows after revocation, and inconsistent access checks.

## Guidance

- Validate cryptographic signatures, issuer, audience, expiration, and token type explicitly on every protected boundary.
- Resolve effective permissions or entitlements against the system's authoritative store for sensitive operations.
- Fail closed (deny access) if identity validation or permission lookup fails.

## Verification

- Write negative authorization tests verifying unauthenticated, unauthorized, and revoked callers are rejected.
- Audit protected endpoints to confirm server-side authorization checks run before mutating state.

## Exceptions

- Stateless, short-lived, cryptographically signed capability tokens explicitly designed for self-contained authorization with documented revocation trade-offs.
