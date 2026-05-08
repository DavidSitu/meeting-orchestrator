# Demo Building

Use this guide when a meeting task asks for a website, app, portal, dashboard, internal tool, form, or UI prototype.

## Build Decision

Build a static demo when all are clear enough:

- Audience: who will use or review it.
- Purpose: what outcome the interface supports.
- Surface: at least one page, screen, view, or flow.
- Core behavior/content: what the user can see or do.

Do not build a demo when any major item is missing. Instead create `OPEN_QUESTIONS.md` listing the missing audience, purpose, surface, behavior, data, branding, or integration details.

## Static Demo Standard

- Use only `index.html`, `styles.css`, and `app.js` unless the user asked for a different stack.
- Start from `assets/static-demo-template/`, then customize the copy, controls, layout, and data to the meeting.
- Make the first screen the actual usable demo, not a marketing explanation.
- Include realistic sample data only when the meeting gives enough context or the data is obviously placeholder.
- Keep interactions local in JavaScript: tabs, filters, forms, modals, toggles, mock state, or simple validation.
- Do not claim backend, auth, payment, CRM, analytics, email, or persistence works unless implemented.
- If a form is visual-only, show local validation and a clear non-network success state.

## UI Quality Rules

- Prefer a dense, functional interface for SaaS, operations, CRM, admin, booking, analytics, or internal tools.
- Avoid oversized hero sections unless the task is explicitly a landing page.
- Use responsive layout with explicit breakpoints.
- Use restrained colors with enough contrast; do not rely on one hue family only.
- Keep text inside buttons and cards from overflowing.
- Use stable dimensions for toolbars, cards, tables, dashboards, and mock device frames.
- Avoid decorative blobs, gradient orbs, and vague stock-like visuals.

## Demo Folder Contract

Place static demos here:

```text
tasks/task-001-<slug>/demo/
  index.html
  styles.css
  app.js
```

Add a short `demo/NOTES.md` only if the demo has important limitations or review instructions that are not obvious from the task plan.

## Verification

Before reporting a demo as built:

- confirm `demo/index.html` exists
- confirm CSS and JS paths are relative and correct
- inspect the page in a browser or with local file preview when practical
- check mobile and desktop layout mentally or with available screenshot tools
- report any unverified behavior honestly
