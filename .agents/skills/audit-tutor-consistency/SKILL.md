---
name: audit-tutor-consistency
description: Audit consistency across 42 Tutor policy, skills, learning templates, setup documentation, and evaluations. Use for repository-wide drift reviews or cross-file checks after structural changes.
---

Read the repository instructions and inspect the working tree before reviewing. Audit the current content, including relevant uncommitted changes, without treating the previous layout as authoritative.

Trace shared rules to their intended homes: student policy in `tutor-templates/AGENTS.md`, stages and mappings in `tutor-templates/learning-journey.md`, progress fields in `tutor-templates/progress.md`, teaching workflows in `tutor-skills/`, and maintainer workflows in `.agents/skills/`.

Compare skill descriptions and bodies with README discovery guidance, journey references, evaluation scenarios, and installer behavior. Look for contradictory teaching or consent instructions, missing or stale references, overlapping discovery triggers, undocumented installation behavior, and evaluation claims broader than the recorded evidence. Maintainer skills need evaluation coverage but do not belong in the student journey or learner installs.

Distinguish a confirmed contradiction from a possible ambiguity or a stylistic preference. Report findings in priority order with file locations, a concrete consequence or triggering example, and the smallest useful correction. State what was checked and what remains uncertain. If no actionable findings emerge, say so without implying behavioral reliability was proved.

An audit request calls for findings; apply fixes when the user has requested them. For authorized fixes, preserve unrelated work and update the affected discovery descriptions, scenarios, and journey references together. Run relevant checks from the project root in `42-devbox` and report commands and results.
