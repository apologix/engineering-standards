---
id: UNI-003
title: Security by Default and Secret Hygiene
category: universal
status: active
normativity: required
scope: All source code, configuration, logs, and outputs
applies_when: Always
capabilities: []
depends_on: []
conflicts_with: []
summary: Apply secure defaults, validate untrusted input, and never commit or expose secrets.
---

## Rule

Never hardcode, commit, log, or return secrets, credentials, private keys, or sensitive tokens in source files, error messages, or version control. Apply least-privilege defaults and validate untrusted inputs at system boundaries.

## Rationale

Leaked credentials and permissive defaults are among the highest-impact and easiest-to-prevent security failures.

## Guidance

- Load secrets from environment variables or a dedicated secret manager; commit only sanitized example templates.
- Enforce explicit input validation and safe error messages that do not leak internal state or stack traces.
- Default to denying access when configuration or verification fails.

## Verification

- Scan repository diffs and logs to ensure no credentials, tokens, or private keys are present.
- Verify sensitive configuration files are excluded via `.gitignore`.

## Exceptions

- Clearly labeled, non-functional placeholder values in documentation or test fixtures (e.g., `example-placeholder-token`).
