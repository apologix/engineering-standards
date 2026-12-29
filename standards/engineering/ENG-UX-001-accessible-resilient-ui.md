---
id: ENG-UX-001
title: Accessible and Resilient User Interfaces
category: engineering
status: active
normativity: recommended
scope: User-facing web, desktop, and mobile interfaces
applies_when: When building or modifying interactive user interfaces
capabilities:
  - web-ui
depends_on: []
conflicts_with: []
summary: Preserve semantic structure, keyboard accessibility, responsive layouts, and explicit error views (404, 403, 429, 500).
---

## Rule

User interfaces must preserve semantic structure, keyboard navigation, accessible labeling, and responsive behavior across viewport sizes. Explicitly handle loading, empty, and dedicated error views—including `404` (not found), `403` (forbidden), `429` (rate limited), and `500` (unexpected server/application error)—without exposing raw internal traces.

## Rationale

Accessible and resilient interfaces reduce user friction, prevent silent failures, and ensure usability across devices and assistive technologies.

## Guidance

- Use semantic elements and preserve keyboard interaction and focus management when adapting or building components.
- Avoid introducing conflicting global stylesheets or duplicate theme systems.
- Test primary user flows on narrow and wide viewports as well as error states.

## Verification

- Verify keyboard-only navigation and semantic roles on interactive controls.
- Confirm loading, empty, and error states render clearly without crashing the view.

## Exceptions

- Headless services, CLI tools, or internal batch jobs with no graphical interface.
