---
id: UNI-002
title: Verify APIs and Documentation
category: universal
status: active
normativity: required
scope: External libraries, frameworks, protocols, and platform APIs
applies_when: Whenever writing or modifying code that depends on external APIs or tools
capabilities: []
depends_on:
  - UNI-001
conflicts_with: []
summary: Consult official documentation for external APIs and never invent methods, parameters, or endpoints.
---

## Rule

Consult authoritative documentation or verified source definitions when working with external libraries, SDKs, protocols, or CLI tools. Never fabricate API methods, flags, endpoints, configuration keys, or event payloads.

## Rationale

Library APIs evolve across versions. Guessing signatures or behavior introduces subtle runtime bugs and brittle workarounds.

## Guidance

- Match documentation to the actual dependency version declared in the repository.
- When uncertain about an API contract, check official docs or installed type definitions/source before writing code.
- If an API capability cannot be verified, state the uncertainty explicitly instead of guessing.

## Verification

- Confirm all invoked library APIs and configuration keys exist in the target version.
- Run compilation, type checking, or integration tests that exercise the external calls.

## Exceptions

- None. Unverified assumptions must be flagged explicitly.
