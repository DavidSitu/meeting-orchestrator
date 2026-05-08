---
name: meeting-orchestrator
description: Convert meeting minutes into structured project workspaces with analysis, task folders, plans, requirements, and static website or app demos when the minutes contain clear build requirements. Use when Codex receives pasted meeting minutes or meeting files and should extract follow-up work, create per-meeting folders under ./meetings, split tasks into child folders, and build simple HTML/CSS/JS demos for clear web or app requests.
---

# Meeting Orchestrator

Use this skill to turn meeting minutes into executable follow-up work. The output is a meeting folder containing source material, normalized analysis, a task index, one child folder per actionable task, and static demo files for clear website or app requests.

## Core Defaults

- Default output root: `./meetings/<meeting-slug>/` in the current workspace.
- Default demo stack: static HTML, CSS, and JavaScript. Do not install dependencies unless the user explicitly asks.
- Treat the user's minutes as evidence. Separate explicit facts from inference.
- Create one task folder per actionable deliverable, not one folder per sentence or vague topic.
- Auto-build a demo only when audience, purpose, at least one core screen or flow, and core behavior/content are clear enough.
- If a website or app request is too vague, create the task folder and `OPEN_QUESTIONS.md`; do not invent product direction.
- Keep each task folder self-contained enough that another Codex session can continue from it.

## Reference Map

Read only what is needed:

- `references/minutes-analysis.md`: use when extracting facts, inferred requirements, risks, owners, dates, and unknowns from minutes.
- `references/task-planning.md`: use when splitting tasks, writing `PLAN.md`, `REQUIREMENTS.md`, and `02-task-index.md`.
- `references/demo-building.md`: use when deciding whether to build a demo and when creating static demo files.

Use `scripts/create_meeting_workspace.py` to create the folder scaffold from a JSON manifest after analysis. Use `assets/static-demo-template/` as the starter for clear static demos, then customize it to the meeting requirements.

## Workflow

1. Ingest the minutes.
   - For pasted text, preserve the raw text in `00-source/minutes.md`.
   - For local `.md` or `.txt` files, read directly and copy the file into `00-source/`.
   - For `.docx` or `.pdf`, extract text when practical with available tools; if extraction is blocked, ask for pasted text or a readable export.
2. Analyze the minutes with `references/minutes-analysis.md`.
3. Split work into tasks with `references/task-planning.md`.
4. Create a manifest for `scripts/create_meeting_workspace.py`.
5. Run the scaffold script to create the meeting folder and child task folders.
6. For each clear website or app task, read `references/demo-building.md`, copy the static demo template into the task's `demo/` folder, and customize `index.html`, `styles.css`, and `app.js`.
7. Verify the output tree and open generated HTML locally when practical.
8. Finish with a concise report listing the meeting folder, task folders, demos created, unresolved questions, and recommended next actions.

## Manifest Contract

The scaffold script accepts a JSON manifest like this:

```json
{
  "meeting": {
    "title": "Partner onboarding launch review",
    "date": "2026-05-08",
    "source_note": "Pasted meeting minutes from the user."
  },
  "analysis": {
    "business_goal": "Launch a partner onboarding site for beta customers.",
    "decisions": ["Use a single-page demo for the first review."],
    "deliverables": ["Partner onboarding website demo"],
    "explicit_requirements": ["Show pricing tiers", "Include contact form"],
    "inferred_requirements": ["Mobile layout matters because customers will review on phones."],
    "owners_deadlines": ["David: first demo by 2026-05-10"],
    "risks": ["CRM integration scope is not confirmed."],
    "open_questions": ["Which CRM should the contact form target?"]
  },
  "tasks": [
    {
      "title": "Build partner onboarding website demo",
      "type": "web-demo",
      "owner": "David",
      "deadline": "2026-05-10",
      "summary": "Create a static website demo for review.",
      "requirements": ["Landing section", "Pricing tiers", "Contact form"],
      "acceptance_criteria": ["Demo opens from index.html", "Responsive at mobile and desktop widths"],
      "steps": ["Create static demo", "Review missing CRM details"],
      "open_questions": ["Which CRM should receive form submissions?"],
      "demo": {
        "needed": true,
        "clear": true,
        "kind": "website",
        "screens": ["Landing", "Pricing", "Contact"]
      }
    }
  ]
}
```

Run:

```bash
python3 <skill-dir>/scripts/create_meeting_workspace.py --manifest manifest.json --root meetings
```

## Completion Standard

Before finishing, confirm:

- the meeting folder exists under `./meetings/`
- `01-analysis.md` distinguishes explicit facts from inferred requirements
- `02-task-index.md` lists all child task folders
- every task has `PLAN.md` and `REQUIREMENTS.md`
- unclear build requests have `OPEN_QUESTIONS.md`
- clear website or app tasks have a customized static demo under `demo/`
- the final answer reports what was created and what remains unresolved
