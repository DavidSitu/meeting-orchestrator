#!/usr/bin/env python3
"""Create a meeting workspace from a Meeting Orchestrator JSON manifest."""

import argparse
import json
import re
import shutil
from datetime import date
from pathlib import Path


def slugify(value, fallback="untitled"):
    value = str(value or "").strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = re.sub(r"-{2,}", "-", value).strip("-")
    return value or fallback


def clean_list(value):
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    text = str(value).strip()
    return [text] if text else []


def md_list(items, empty="- None captured."):
    items = clean_list(items)
    if not items:
        return empty
    return "\n".join(f"- {item}" for item in items)


def md_value(value, empty="Not captured."):
    text = str(value or "").strip()
    return text if text else empty


def paragraph(value, fallback="Not captured."):
    items = clean_list(value)
    if not items:
        return fallback
    return " ".join(items)


def html_escape(value):
    return (
        str(value or "")
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def write_text(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def copy_sources(source_files, source_dir):
    copied = []
    for raw_path in clean_list(source_files):
        src = Path(raw_path).expanduser()
        if not src.exists() or not src.is_file():
            copied.append(f"Missing source file: {raw_path}")
            continue
        target = source_dir / src.name
        counter = 2
        while target.exists():
            target = source_dir / f"{src.stem}-{counter}{src.suffix}"
            counter += 1
        shutil.copy2(src, target)
        copied.append(str(target))
    return copied


def render_analysis(manifest):
    meeting = manifest.get("meeting", {})
    analysis = manifest.get("analysis", {})
    title = md_value(meeting.get("title"))
    meeting_date = md_value(meeting.get("date"))
    source_note = md_value(meeting.get("source_note"))

    return f"""# Meeting Analysis

## Meeting

- Title: {title}
- Date: {meeting_date}
- Source: {source_note}

## Business Goal

{md_value(analysis.get("business_goal"))}

## Decisions

{md_list(analysis.get("decisions"))}

## Deliverables

{md_list(analysis.get("deliverables"))}

## Explicit Requirements

{md_list(analysis.get("explicit_requirements"))}

## Inferred Requirements

{md_list(analysis.get("inferred_requirements"))}

## Owners and Deadlines

{md_list(analysis.get("owners_deadlines"))}

## Risks and Blockers

{md_list(analysis.get("risks"))}

## Open Questions

{md_list(analysis.get("open_questions"))}
"""


def render_task_index(tasks, task_dirs):
    rows = [
        "| ID | Task | Type | Owner | Deadline | Status | Path |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for index, task in enumerate(tasks, start=1):
        task_id = f"task-{index:03d}"
        demo = task.get("demo", {}) if isinstance(task.get("demo"), dict) else {}
        open_questions = clean_list(task.get("open_questions"))
        status = "Planned"
        if open_questions and not demo.get("clear"):
            status = "Blocked"
        if demo.get("needed") and demo.get("clear"):
            status = "Demo built"
        rows.append(
            "| {id} | {title} | {type} | {owner} | {deadline} | {status} | {path} |".format(
                id=task_id,
                title=md_value(task.get("title")),
                type=md_value(task.get("type")),
                owner=md_value(task.get("owner"), "Unassigned"),
                deadline=md_value(task.get("deadline"), "None"),
                status=status,
                path=task_dirs[index - 1].as_posix(),
            )
        )
    return "# Task Index\n\n" + "\n".join(rows) + "\n"


def render_plan(task):
    return f"""# Plan

## Goal

{md_value(task.get("summary"))}

## Current Evidence

{md_list(task.get("evidence"))}

## Scope

{md_list(task.get("scope"))}

## Steps

{md_list(task.get("steps"))}

## Acceptance Criteria

{md_list(task.get("acceptance_criteria"))}

## Dependencies

{md_list(task.get("dependencies"))}

## Verification

{md_list(task.get("verification"))}

## Later

{md_list(task.get("later"))}
"""


def render_requirements(task):
    return f"""# Requirements

## Explicit Requirements

{md_list(task.get("requirements"))}

## Inferred Requirements

{md_list(task.get("inferred_requirements"))}

## Out of Scope

{md_list(task.get("out_of_scope"))}

## Owners and Deadlines

- Owner: {md_value(task.get("owner"), "Unassigned")}
- Deadline: {md_value(task.get("deadline"), "None")}

## Open Questions

{md_list(task.get("open_questions"))}
"""


def render_open_questions(task):
    return "# Open Questions\n\n" + md_list(task.get("open_questions")) + "\n"


def customize_demo(demo_dir, task, manifest):
    analysis = manifest.get("analysis", {})
    title = md_value(task.get("title"), "Meeting Demo")
    goal = md_value(task.get("summary"), md_value(analysis.get("business_goal")))
    audience = md_value(task.get("audience"), "Stakeholders")
    requirements = clean_list(task.get("requirements"))
    steps = clean_list(task.get("steps"))
    questions = clean_list(task.get("open_questions"))

    requirement_text = paragraph(requirements, "No explicit requirements captured.")
    question_text = paragraph(questions, "No blocking review questions captured.")
    step_values = (steps + ["Review the demo with stakeholders"])[:3]
    while len(step_values) < 3:
        step_values.append("Confirm the next implementation decision.")

    index_path = demo_dir / "index.html"
    html = index_path.read_text(encoding="utf-8")
    replacements = {
        "Meeting Demo": html_escape(title),
        "Replace with meeting goal": html_escape(goal),
        "Replace with audience": html_escape(audience),
        "Primary action": "View workflow",
        "Key requirement": "Key requirements",
        "Replace this card with a concrete requirement from the meeting minutes.": html_escape(requirement_text),
        "Decision needed": "Review questions",
        "Replace this with a review decision or open question.": html_escape(question_text),
        "Replace with the first user step.": html_escape(step_values[0]),
        "Replace with the second user step.": html_escape(step_values[1]),
        "Replace with the final state or handoff.": html_escape(step_values[2]),
    }
    for old, new in replacements.items():
        html = html.replace(old, new)
    index_path.write_text(html, encoding="utf-8")


def copy_demo_template(script_path, task_dir, task, manifest):
    skill_dir = script_path.parents[1]
    template_dir = skill_dir / "assets" / "static-demo-template"
    demo_dir = task_dir / "demo"
    if not demo_dir.exists():
        shutil.copytree(template_dir, demo_dir)
    customize_demo(demo_dir, task, manifest)
    return demo_dir


def create_workspace(manifest, root, script_path):
    meeting = manifest.get("meeting", {})
    tasks = manifest.get("tasks", [])
    if not isinstance(tasks, list):
        raise ValueError("manifest.tasks must be a list")

    meeting_title = meeting.get("title") or "meeting"
    meeting_date = meeting.get("date") or date.today().isoformat()
    meeting_slug = f"{slugify(meeting_date)}-{slugify(meeting_title)}"
    meeting_dir = root / meeting_slug
    source_dir = meeting_dir / "00-source"
    tasks_dir = meeting_dir / "tasks"

    source_dir.mkdir(parents=True, exist_ok=True)
    tasks_dir.mkdir(parents=True, exist_ok=True)

    source_files = meeting.get("source_files", [])
    copied_sources = copy_sources(source_files, source_dir)
    source_text = str(meeting.get("source_text") or "").strip()
    if source_text:
        write_text(source_dir / "minutes.md", "# Meeting Minutes\n\n" + source_text)
    source_lines = [
        "# Source Material",
        "",
        f"- Source note: {md_value(meeting.get('source_note'))}",
    ]
    if source_text:
        source_lines.append("- Pasted minutes: minutes.md")
    if copied_sources:
        source_lines.append("- Copied files:")
        source_lines.extend(f"  - {item}" for item in copied_sources)
    write_text(source_dir / "SOURCE.md", "\n".join(source_lines))
    write_text(meeting_dir / "01-analysis.md", render_analysis(manifest))

    task_dirs = []
    for index, task in enumerate(tasks, start=1):
        title = task.get("title") or f"Task {index}"
        task_dir = tasks_dir / f"task-{index:03d}-{slugify(title)}"
        task_dir.mkdir(parents=True, exist_ok=True)
        task_dirs.append(task_dir.relative_to(meeting_dir))

        write_text(task_dir / "PLAN.md", render_plan(task))
        write_text(task_dir / "REQUIREMENTS.md", render_requirements(task))

        if clean_list(task.get("open_questions")):
            write_text(task_dir / "OPEN_QUESTIONS.md", render_open_questions(task))

        demo = task.get("demo", {}) if isinstance(task.get("demo"), dict) else {}
        if demo.get("needed") and demo.get("clear"):
            copy_demo_template(script_path, task_dir, task, manifest)

    write_text(meeting_dir / "02-task-index.md", render_task_index(tasks, task_dirs))
    return meeting_dir


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, help="Path to meeting manifest JSON")
    parser.add_argument("--root", default="meetings", help="Output root directory")
    args = parser.parse_args()

    manifest_path = Path(args.manifest).expanduser().resolve()
    root = Path(args.root).expanduser()
    if not root.is_absolute():
        root = Path.cwd() / root

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    meeting_dir = create_workspace(manifest, root, Path(__file__).resolve())
    print(meeting_dir)


if __name__ == "__main__":
    main()
