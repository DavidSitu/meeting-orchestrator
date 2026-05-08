# Minutes Analysis

Use this guide to convert raw meeting minutes into structured facts. The analysis must be evidence-led. Do not treat every discussion point as a task.

## Extraction Pass

Capture these fields:

- Meeting title and date if present; otherwise infer a short title from the dominant topic and use today's date only for the folder name.
- Business goal: the reason the follow-up work matters.
- Decisions: choices already made in the meeting.
- Deliverables: concrete outputs requested.
- Explicit requirements: stated directly in the minutes.
- Inferred requirements: reasonable conclusions from the minutes; label them as inferred.
- Owners and deadlines: include exact dates when present.
- Dependencies: inputs, approvals, systems, assets, or people needed.
- Risks and blockers: likely failure points or missing information.
- Open questions: unknowns that block implementation or affect major decisions.

## Evidence Rules

- Mark a point as explicit only when the minutes directly say it.
- Mark a point as inferred when it follows from the discussion but is not directly stated.
- Do not invent audience, features, data model, branding, integrations, pricing, or success metrics.
- If two statements conflict, include both in risks or open questions and avoid resolving the conflict silently.
- Preserve names, deadlines, product names, and URLs exactly when available.

## Actionability Test

A discussion point becomes a task only if it has at least one of:

- a deliverable to create
- a decision to prepare
- a review to perform
- an owner or deadline
- a dependency to unblock
- a website, app, document, research, design, operational, or communication output

Reject as tasks:

- background context with no follow-up
- opinions with no decision or action
- vague ambitions such as "improve the product" unless the minutes include a concrete next step

## Web/App Requirement Signal

Flag a task as a web or app build candidate when the minutes mention:

- website, landing page, portal, dashboard, internal tool, web app, mobile app, prototype, demo, UI, screen, page, form, checkout, onboarding, booking, CRM, CMS, admin, analytics, or similar product surfaces
- a need to show, test, pitch, review, or demo an interface

Pass flagged tasks through `references/demo-building.md` before building.
