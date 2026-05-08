# Task Planning

Use this guide to split meeting follow-up into child task folders.

## Task Split Rules

- Create one task per deliverable or independently executable follow-up.
- Merge tiny dependent actions when they only make sense as one workflow.
- Split tasks when they have different owners, deadlines, systems, or verification methods.
- Keep website or app demos as their own task unless the demo is only a small artifact inside a broader task.
- Do not create a backlog of speculative future work. Capture future ideas in the relevant `PLAN.md` as "Later", not as task folders.

## Folder Contract

Each meeting folder must contain:

```text
00-source/
01-analysis.md
02-task-index.md
tasks/
  task-001-<slug>/
    PLAN.md
    REQUIREMENTS.md
```

Each task folder may also contain:

```text
OPEN_QUESTIONS.md
demo/
```

Create `OPEN_QUESTIONS.md` when missing information blocks implementation or demo fidelity.

## PLAN.md Contract

Write `PLAN.md` with these sections:

- Goal
- Current Evidence
- Scope
- Steps
- Acceptance Criteria
- Dependencies
- Verification
- Later

Keep it executable. A future agent should know the next concrete action without rereading the whole meeting.

## REQUIREMENTS.md Contract

Write `REQUIREMENTS.md` with these sections:

- Explicit Requirements
- Inferred Requirements
- Out of Scope
- Owners and Deadlines
- Open Questions

Never mix explicit and inferred requirements.

## 02-task-index.md Contract

Write a compact index table:

```markdown
| ID | Task | Type | Owner | Deadline | Status | Path |
| --- | --- | --- | --- | --- | --- | --- |
| task-001 | Build onboarding demo | web-demo | David | 2026-05-10 | Planned | tasks/task-001-build-onboarding-demo |
```

Use statuses:

- `Planned`: task folder created, work not completed
- `Demo built`: static demo exists
- `Blocked`: open questions prevent meaningful execution
- `Done`: deliverable completed and verified

## Verification Planning

Each task needs at least one concrete verification step:

- static demo opens from `demo/index.html`
- document exists with required sections
- user can complete named UI flow
- owner/deadline captured
- stakeholder review question listed
- source dependency identified
