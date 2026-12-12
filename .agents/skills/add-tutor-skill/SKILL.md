---
name: add-tutor-skill
description: Develop a new student-facing 42 Tutor skill for a teaching need that existing workflows do not cover. Use when adding a reusable teaching capability.
---

Read the repository instructions, `tutor-templates/AGENTS.md`, the learning journey, and the descriptions of existing `tutor-skills/` workflows. Identify the learner need, a realistic triggering request, the intended interaction, and observable evidence that it helped. If an existing skill already fits, explain the overlap and prefer a focused refinement unless the user explicitly wants a separate skill.

Create the teaching workflow under `tutor-skills/42-<name>/SKILL.md` with matching YAML `name` and a concise, discriminating `description`. Keep maintainer workflows under `.agents/skills/` without the student-facing prefix. Follow the existing minimal format; add supporting resources only when they provide a concrete reusable benefit.

Define what the tutor does with the learner's attempt or understanding, when it explains or waits, and how it checks learning. Preserve the shared policy's assessed-work boundary and distinguish separate practice from assessed deliverables. Refer to shared policy rather than duplicating it. Do not turn a personal preference into a rule for every learner without a reason.

Add ordinary-request and explicit-invocation scenarios to `evals/README.md`, with expected observable behavior and relevant follow-ups. Cover the boundary most likely to fail for this workflow. Update applicable journey entries and the README skill list. Check discovery overlap and any documented skill counts; inspect installer discovery rather than assuming it needs an edit.

Validate the new skill and relevant installation checks from the repository root in `42-devbox`. Report created files, the workflow's trigger, commands and results, and untested behavior. A static check does not establish successful activation or teaching behavior.
