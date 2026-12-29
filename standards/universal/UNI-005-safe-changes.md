---
id: UNI-005
title: Safe and Non-Destructive Changes
category: universal
status: active
normativity: required
scope: File operations, data mutations, and repository history
applies_when: Always
capabilities: []
depends_on:
  - UNI-001
conflicts_with: []
summary: Do not overwrite unrelated files, destroy data, or perform irreversible operations without explicit authorization.
---

## Rule

Never perform destructive or irreversible operations—such as deleting user data, dropping persistent storage structures, rewriting shared version history, or overwriting unrelated files—without explicit human authorization.

## Rationale

Automated and rapid changes can cause irreversible data loss or break concurrent work if destructive actions are executed implicitly.

## Guidance

- Prefer additive, reversible, and incremental changes.
- Inspect target files before replacing or deleting them.
- Highlight any potentially destructive operation clearly before executing it.

## Verification

- Inspect `git status` and `git diff` to confirm only intended files were modified.
- Confirm no destructive commands or irreversible schema drops are executed automatically.

## Exceptions

- Ephemeral temporary directories or disposable test artifacts created specifically for the current run.
