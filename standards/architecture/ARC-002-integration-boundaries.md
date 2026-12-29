---
id: ARC-002
title: Isolate External Integrations Behind Stable Interfaces
category: architecture
status: active
normativity: recommended
scope: Third-party services, external APIs, and infrastructure adapters
applies_when: When a system integrates with external providers or services
capabilities:
  - integrations
depends_on:
  - UNI-004
conflicts_with: []
summary: Encapsulate external service clients behind narrow, domain-oriented interfaces to decouple core logic.
---

## Rule

Place every external service integration behind a dedicated, narrow interface (trait, protocol, or adapter boundary) owned by the application. Core domain logic must depend on the application's interface, not on vendor SDK types or raw HTTP payloads.

## Rationale

Vendor APIs change frequently and are hard to test directly. Isolating them enables fast deterministic testing, controlled error mapping, and provider replacement without rewriting domain logic.

## Guidance

- Translate vendor payloads and errors into internal domain types at the adapter boundary.
- Keep adapter interfaces focused on what the domain actually needs rather than mirroring the entire vendor API.
- Provide deterministic fakes or mocks implementing the interface for unit and integration tests.

## Verification

- Confirm vendor SDK imports and raw transport calls are confined to the integration/adapter module.
- Verify domain tests run without live network calls to external providers.

## Exceptions

- Small throwaway scripts or single-purpose glue utilities where no domain layer exists.
