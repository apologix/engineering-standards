---
id: ENG-TEST-001
title: Testing Strategy and Failure-Path Coverage
category: engineering
status: active
normativity: required
scope: Automated unit, integration, and end-to-end tests
applies_when: When implementing new behavior, modifying business logic, or fixing bugs
capabilities:
  - testing
depends_on:
  - UNI-007
conflicts_with: []
summary: Test negative/security/boundary paths alongside happy paths, keep tests deterministic without live network calls, and add regression tests for bug fixes.
---

## Rule

Automated tests must cover both expected behavior and critical failure paths (invalid inputs, authorization denials, boundary conditions, and error handling). Tests must be deterministic and isolated from live third-party network services, and every production bug fix must include a regression test that reproduces the defect.

## Rationale

Testing only happy paths creates false confidence while leaving authorization bypasses, edge-case crashes, and recurring regressions undetected. Flaky tests tied to live external APIs erode trust in the test suite.

## Guidance

- Test authorization denials, malformed inputs, empty/extreme bounds, and failure recovery alongside normal flows.
- Use local fakes, stubs, or controlled test doubles for third-party providers so tests run fast and deterministically offline.
- When fixing a bug, write a failing test reproducing the bug before confirming the fix passes.

## Verification

- Confirm new or modified modules include negative/edge-case assertions, not only happy-path checks.
- Run the test suite repeatedly to confirm deterministic passes with zero dependency on live external services.

## Exceptions

- Dedicated smoke or contract tests explicitly labeled as live-environment checks and excluded from default offline CI runs.
