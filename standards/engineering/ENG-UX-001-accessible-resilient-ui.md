---
id: ENG-UX-001
title: Accessible, Responsive, and Heuristic-Driven User Interfaces
category: engineering
status: active
normativity: required
scope: User-facing web, desktop, and mobile interfaces
applies_when: When building or modifying interactive user interfaces
capabilities:
  - web-ui
depends_on: []
conflicts_with: []
summary: Enforce phone-first responsiveness, Nielsen usability heuristics, paginated/filterable data tables, skeletons, toasts, blurred confirm modals, and 404/403/429/500 error views.
---

## Rule

All user interfaces must be **mobile/phone-responsive first**, follow **Jakob Nielsen's 10 Usability Heuristics**, and enforce consistent interaction patterns across views:

1. **Responsive & accessible layout:** Support narrow mobile viewports and wide desktops without horizontal page overflow. Preserve semantic HTML, keyboard navigation, focus trapping in dialogs, accessible labels, and touch-friendly tap targets.
2. **Feedback & loading states:** Never render blank screens or jarring layout shifts while fetching data. Use **skeleton loaders** for loading views/tables, auto-dismissing **toast notifications** (with manual close) for asynchronous feedback, and disable/indicate loading on submit buttons to prevent duplicate submissions.
3. **Destructive action safety:** Require a **confirmation modal** with **blurred backdrop** (`backdrop-blur`), clear impact wording, and explicit cancel/confirm actions before destructive or irreversible operations (delete, unenroll, revoke, suspend).
4. **Purposeful motion:** Apply smooth, consistent transitions and micro-interactions where helpful, always honoring `prefers-reduced-motion`.
5. **Data tables standard:** Every data table must support **pagination** (server-side with explicit page-size caps for growing datasets), **filters/search**, **responsive mobile behavior** (controlled horizontal scroll or compact stacked cards), explicit loading (skeleton), empty, and error/retry states, and clear row interaction (click/action to inspect details or manage the record). Never dump unrelated entities (e.g., all students across all courses) into a single flat ungrouped table when a hierarchical view is clearer.
6. **Form discipline:** Validate fields inline with explicit length limits, format rules, and human-readable error messages; sync server validation errors clearly to fields and preserve user input on failure.
7. **Dedicated error views:** Always implement dedicated, branded error views for `404` (not found), `403` (forbidden), `429` (rate limited), and `500` (unexpected error / ErrorBoundary) without exposing stack traces.

## Rationale

AI-generated interfaces frequently fail on UX fundamentals: broken mobile layouts, raw unpaginated tables, missing loading/empty states, silent failures, and destructive actions without confirmation. Encoding Nielsen's heuristics and concrete UI interaction rules prevents fragile, inconsistent interfaces.

## Guidance

- **Nielsen's 10 Heuristics checklist:** (1) Visibility of system status (skeletons, progress, toasts), (2) Match between system and real world (plain language), (3) User control and freedom (cancel, back, close), (4) Consistency and standards, (5) Error prevention (inline validation, confirm modals), (6) Recognition rather than recall (clear labels, filters, contextual breadcrumbs), (7) Flexibility and efficiency, (8) Aesthetic and minimalist design, (9) Help users recognize/recover from errors, (10) Contextual help where needed.
- **URL state hygiene:** Persist active table filters, search queries, and pagination in URL query parameters where practical so reloads and shared links preserve context.
- **Prevent double submits:** Disable primary action buttons and show loading indicators while mutations (login, checkout, enrollment, save) are in flight.

## Verification

- Test every primary flow, form, modal, and data table at mobile (~375px) and desktop (~1280px+) widths with zero horizontal page overflow.
- Verify skeleton states, empty states, error/retry states, auto-dismissing toasts, blurred confirmation modals, keyboard navigation, and `404`/`403`/`429`/`500` views.

## Exceptions

- Headless services, CLI tools, or internal batch jobs with no graphical interface.
