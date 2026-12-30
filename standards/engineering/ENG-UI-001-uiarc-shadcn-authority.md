---
id: ENG-UI-001
title: UI Architecture Authority (UIArc -> shadcn/ui -> Custom)
category: engineering
status: active
normativity: required
scope: Frontend user interfaces adopting the UIArc design system
applies_when: When designing, selecting, installing, or modifying UI components in projects that adopt UIArc
capabilities:
  - ui-arc
depends_on:
  - UNI-001
  - UNI-006
  - ENG-UX-001
conflicts_with: []
summary: Enforce UIArc as sole visual authority, follow the 7-step UIArc -> shadcn/ui -> custom protocol, and implement standard error views.
---

## Rule

UIArc is the exclusive visual design authority for projects adopting this standard. Component selection must follow this strict hierarchy:

1. **UIArc:** Search for an appropriate free component first (via `uiarc` MCP or official docs).
2. **shadcn/ui:** Use only when UIArc does not provide a suitable free component. Treat `shadcn/ui` strictly as a structural/behavioral source, never as a visual authority.
3. **Custom implementation:** Build using UIArc design tokens and primitives only when neither library provides a suitable component.

### Mandatory Prohibitions

- Never apply `shadcn` presets, initialize its global theme, or replace UIArc's design system.
- Never import a third-party global stylesheet or introduce a second theme provider / global token system.
- Never modify global UIArc design tokens to accommodate third-party components, and never introduce hardcoded colors.
- Never install duplicate components/primitives (e.g., two sidebars or two dialog systems), install community registries without explicit approval, or execute third-party registry scripts without inspecting them first.
- Never assume a UIArc component is free without verifying its license/availability.

## Rationale

Mixing visual authorities, presets, and duplicate component primitives rapidly degrades visual consistency, bloats bundles, and breaks accessibility and theming across a UI.

## Guidance

### 7-Step Component Selection Protocol

Before implementing any visual element:

1. **Inspect the project:** Verify framework and version, styling system/Tailwind version, installed primitives (Base UI, Radix, etc.), existing custom components (reuse before adding), and UIArc tokens/CSS variables.
2. **Search UIArc first:** Use `uiarc` MCP (`search_components`, `list_components`, `get_component`) to check implementation, license, availability, dependencies, accessibility, and behavior. If a suitable free component exists, install it with `get_install_command`.
3. **Fallback to shadcn/ui:** Verify whether the `shadcn` MCP is connected in the current session (otherwise consult `https://ui.shadcn.com/docs/mcp` and `https://ui.shadcn.com/docs/skills`). Check compatibility with existing primitives and reuse installed dependencies.
4. **Custom implementation:** If neither library fits, build with UIArc tokens and visual conventions.
5. **Mandatory adaptation:** Any external component must be adapted to UIArc design tokens, CSS variables, typography, spacing scale, radii, borders, shadows, colors, interaction states (`hover`, `focus`, `active`, `disabled`, `loading`), motion/transitions (respecting `prefers-reduced-motion`), blurred modal backdrops, responsive behavior, and accessibility.
6. **Mandatory UI patterns & error views:** Use UIArc components/tokens consistently for phone-responsive layouts, skeleton loaders, auto-dismissing toast notifications, confirmation modals with backdrop blur, paginated/filterable responsive data tables, and dedicated views for `404` (not found), `403` (forbidden), `429` (rate limited), and `500` (global ErrorBoundary).
7. **UIArc skills reference (`.agents/skills/arc/`):**
   - Design, tokens, and theming: `design`, `arc` (`https://uiarc.dev/docs/theming`)
   - Motion and transitions: `motion` (`https://uiarc.dev/docs/motion`)
   - Structure and views: `components`, `composition`, `responsive`, `accessibility`, `copy`
   - Reference patterns: `example-dashboard`, `example-pricing`, `example-settings`, `checklist`
   - AI guide: `INSTRUCTIONS.md` (`https://uiarc.dev/docs/ai`)

## Verification

- Confirm the component works across interaction states (`hover`, `focus`, `active`, `disabled`, `loading`), viewports, and keyboard navigation.
- Visually compare against existing UIArc views and verify no hardcoded colors, duplicate primitives, or third-party global themes were introduced.
- Document any justified exception to the hierarchy.

## Exceptions

- Headless services, CLI tools, or projects that explicitly adopt a different design system (do not enable the `ui-arc` capability or `personal-ui` profile in those projects).
