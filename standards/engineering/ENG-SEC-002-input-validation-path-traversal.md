---
id: ENG-SEC-002
title: Strict Input Validation, Bounds, and Path Traversal Prevention
category: engineering
status: active
normativity: required
scope: All untrusted inputs across APIs, forms, CLI arguments, files, and webhooks
applies_when: When accepting any input from users, clients, or external systems
capabilities:
  - security
  - api
depends_on:
  - UNI-003
conflicts_with: []
summary: Validate all untrusted inputs on the server with strict bounds and allowlists, preventing path traversal, injection, SSRF, and resource exhaustion.
---

## Rule

Validate and sanitize all untrusted input on the server using strict schemas, explicit bounds (length, numeric range, pagination limits, payload size), and allowlists rather than denylists. Explicitly guard against path traversal, injection (SQL, command, template, XSS), SSRF, and unbounded resource consumption.

## Rationale

Unvalidated inputs and missing bounds are the root cause of the most severe web and backend vulnerabilities, including arbitrary file read/write via path traversal, remote code execution, data exfiltration, and denial of service.

## Guidance

- **Path traversal prevention:** Never pass raw user-supplied filenames or paths directly to filesystem APIs. Normalize/canonicalize the resolved path and verify it starts with the allowed base directory, rejecting `..`, null bytes, absolute paths, and symlink escapes.
- **Injection prevention:** Always use parameterized queries for databases, argument arrays (never shell string interpolation) for subprocesses, and contextual output encoding for HTML/UI rendering.
- **SSRF prevention:** When fetching user-influenced URLs, validate schemes (`https` only when appropriate), allowlist target hosts if possible, and block loopback, link-local, and private network ranges.
- **Resource bounds & rate limiting:** Enforce maximum request body sizes, maximum page sizes, query timeouts, and rate limits (returning `429 Too Many Requests` with `Retry-After`) on public and sensitive endpoints.

## Verification

- Write negative security tests for path traversal payloads (`../`, encoded `%2e%2e%2f`, absolute paths), oversized payloads, invalid types/ranges, and injection strings.
- Confirm server-side validation cannot be bypassed by calling the API directly without the frontend.

## Exceptions

- Trusted internal-only inputs that have already been validated at an explicit, documented trust boundary in the same process.
