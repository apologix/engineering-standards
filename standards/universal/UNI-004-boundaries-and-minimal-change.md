---
id: UNI-004
title: Explicit Boundaries and Minimal Change
category: universal
status: active
normativity: required
scope: Code design, refactoring, and feature implementation
applies_when: Always
capabilities: []
depends_on: []
conflicts_with: []
summary: Keep responsibilities separated, prefer the smallest complete solution, and avoid speculative abstractions.
---

## Rule

Maintain clear boundaries between distinct responsibilities and implement the smallest complete change that solves the actual requirement. Do not introduce speculative abstractions, unused extension points, or unrelated refactors.

## Rationale

Premature abstractions and tangled responsibilities increase cognitive load, slow down maintenance, and introduce bugs without delivering immediate value.

## Guidance

- Separate domain logic from transport, persistence, and presentation concerns where those layers exist.
- Avoid creating generic frameworks, plugin systems, or wrapper layers for a single use case.
- Keep behavior explicit rather than relying on hidden side effects or implicit magic.

## Verification

- Review every added file, module, or abstraction and confirm it has a concrete, immediate consumer.
- Check diffs to ensure changes stay focused on the requested scope.

## Exceptions

- Explicit architectural spikes or preparatory refactors agreed upon before implementation.
