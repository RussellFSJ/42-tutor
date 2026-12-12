---
name: refine-tutor-skill
description: Refine an existing 42 Tutor teaching workflow from learner preferences, session evidence, or a demonstrated failure. Use when changing how a tutor skill teaches.
---

Read the repository instructions, the affected skill in `tutor-skills/`, and `tutor-templates/AGENTS.md`. Use supplied preferences or session evidence to identify the behavior that should change. Separate an explicit preference from a hypothesis about what helps the learner; do not infer a recurring weakness from one incident.

Make the smallest coherent workflow change that addresses the need while preserving the assessed-work boundary. Keep shared student policy in `tutor-templates/AGENTS.md`, stage mappings in `tutor-templates/learning-journey.md`, and progress fields in `tutor-templates/progress.md`. A request to customize teaching does not authorize completing the learner's assessed implementation.

Review the skill's frontmatter description, its scenarios in `evals/README.md`, and every journey entry that references it. Update these where the changed behavior requires it; explain when existing descriptions or mappings still fit. Check neighboring skills for overlap before adding a new mode. If the need is distinct enough to warrant a new skill, explain the distinction and follow the requested scope rather than creating one silently.

Add or adjust an evaluation scenario with an observable outcome. Include a follow-up when the change involves waiting, hint progression, consent, or transfer. Validate the edited skill and run the relevant checks from the repository root in `42-devbox`. Report the behavior changed, commands and results, and any behavior that remains untested. Do not claim a scenario passed merely because its definition was updated.
