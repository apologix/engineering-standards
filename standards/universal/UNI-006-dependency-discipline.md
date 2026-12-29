---
id: UNI-006
title: Dependency Discipline
category: universal
status: active
normativity: required
scope: Project dependencies, packages, and external tools
applies_when: Whenever adding, upgrading, or replacing a dependency
capabilities: []
depends_on:
  - UNI-001
conflicts_with: []
summary: Justify every new dependency, avoid duplicates, and prefer standard or mature libraries.
---

## Rule

Do not add new third-party dependencies without clear technical justification. Reuse existing project dependencies or standard library capabilities when they solve the problem cleanly, and avoid duplicate libraries serving the same role.

## Rationale

Every dependency expands the attack surface, maintenance burden, build time, and upgrade risk of a project.

## Guidance

- Check existing manifests before introducing a new package.
- Prefer small, well-maintained dependencies over heavy frameworks when only a narrow capability is needed.
- Document why a non-obvious dependency was chosen.

## Verification

- Review dependency manifest diffs to ensure no redundant or unused packages were added.
- Confirm lockfiles and build checks succeed after dependency changes.

## Exceptions

- Temporary local exploration that is not committed to the repository.
