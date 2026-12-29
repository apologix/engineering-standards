---
id: UNI-001
title: Inspect Before Modifying
category: universal
status: active
normativity: required
scope: All repositories and technical changes
applies_when: Always
capabilities: []
depends_on: []
conflicts_with: []
summary: Inspect existing code, versions, and environment state before designing or making changes.
---

## Rule

Always inspect the existing repository structure, dependency versions, configuration, and git state before proposing architecture or modifying files. Never assume files, modules, schemas, or tooling exist without verifying them.

## Rationale

Assumptions about project structure or runtime versions cause broken edits, duplicate abstractions, and wasted work. Grounding every change in observed repository state prevents drift.

## Guidance

- Read existing manifests, lockfiles, and relevant source files before editing.
- Verify available tools and runtime versions in the current environment.
- Preserve existing project conventions unless a change is explicitly requested.

## Verification

- Confirm every referenced file path, version, and symbol was inspected prior to modification.
- Review diffs to ensure changes align with existing repository patterns.

## Exceptions

- Creating a brand-new repository where no prior files exist (still verify the target directory is empty first).
