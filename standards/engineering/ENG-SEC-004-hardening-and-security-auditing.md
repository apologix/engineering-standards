---
id: ENG-SEC-004
title: Security Hardening, Defensive Headers, and Security Event Auditing
category: engineering
status: active
normativity: required
scope: Web applications, reverse proxies, APIs, and security-sensitive operations
applies_when: When exposing services over HTTP or operating systems with security-relevant events
capabilities:
  - security
  - observability
  - api
depends_on:
  - UNI-003
  - ENG-API-001
conflicts_with: []
summary: Harden HTTP headers and exposed endpoints, roll out CSP progressively, and record structured audit logs for security events.
---

## Rule

Harden HTTP boundaries by disabling server version banners, blocking hidden/sensitive paths (`/.env`, `/.git`), and applying defensive security headers. Record structured, tamper-evident audit logs for security-relevant events without logging secrets or raw credentials.

## Rationale

Default server configurations leak stack details and expose sensitive files, while missing security event logs make intrusion detection, incident response, and abuse investigation impossible.

## Guidance

- **Defensive HTTP hardening:**
  - Hide server version headers (e.g., `server_tokens off`, disable `X-Powered-By`).
  - Block access to hidden/internal paths (`/.env`, `/.git`, backups, internal admin endpoints).
  - Apply `Strict-Transport-Security` (HSTS), `X-Content-Type-Options: nosniff`, `X-Frame-Options` (or CSP `frame-ancestors`), and `Referrer-Policy`.
  - Roll out `Content-Security-Policy` progressively: start with `Content-Security-Policy-Report-Only`, verify critical flows (auth, payments, assets), then switch to enforcement.
- **Security event auditing:**
  - Emit structured logs/audit records for authentication failures/successes, authorization denials (`403`), privilege/role changes, rate-limit triggers (`429`), rejected file uploads, and invalid webhook signatures.
  - Include timestamp, event type, actor/subject ID (or anonymized IP), target resource, outcome, and `request_id`.
  - Never record passwords, tokens, secret keys, or raw payment card data in audit logs.

## Verification

- Inspect HTTP response headers on production/staging endpoints to confirm defensive headers are present and version banners are suppressed.
- Trigger representative security events (invalid login, forbidden route, rate limit) in tests and verify structured audit entries are emitted without leaking secrets.

## Exceptions

- Non-HTTP internal libraries or offline CLI tools (HTTP header rules do not apply; audit logging still applies where security events exist).
