# Project-Specific Rules — commerce-platform

- Payment provider webhooks must be verified with the project's configured signing secret before updating order state.
- All user-facing API routes live under `/api/v1/`.
- Never expose internal database models directly in HTTP JSON responses.
