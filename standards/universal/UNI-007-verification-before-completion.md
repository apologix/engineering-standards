---
id: UNI-007
title: Verification Before Completion
category: universal
status: active
normativity: required
scope: All code, configuration, and documentation changes
applies_when: Before claiming any task, fix, or feature is complete
capabilities: []
depends_on: []
conflicts_with: []
summary: Run relevant tests, checks, or validations and verify observed output before reporting completion.
---

## Rule

Always run the relevant automated checks, tests, linters, or manual verifications for the modified scope and confirm their actual output before reporting that work is complete or fixed.

## Rationale

Unverified changes frequently hide syntax errors, regressions, or broken assumptions that surface later at much higher cost.

## Guidance

- Run targeted tests for modified modules and broader checks when shared components change.
- Distinguish clearly between what was verified directly and what remains unverified due to environment limits.
- Do not claim success based on assumptions or stale test runs.

## Verification

- Observe passing command exit codes and outputs after the final edit.
- Record any skipped checks and the reason they could not be run.

## Exceptions

- Purely conceptual design discussions where no files or artifacts were modified.
