---
name: 42-progress-checkpoint
description: Save or update a project-local learning checkpoint, including the selected subject file, when a learner ends a session, requests a save, invokes this skill directly or accepts a checkpoint offer.
---

Update only the current project’s `.tutor/progress.md`. Apply the shared checkpoint policy before writing. Check for a refusal or deferral first. At sign-off, compare session evidence with the existing record and skip the write if nothing meaningful has changed. A tutor choosing this skill is distinct from the learner invoking it. Session-start reading requires no save request.

Read the existing record and relevant session evidence. Follow its fields and preserve learner notes, reflections and local additions. If missing, create a minimal checkpoint from available evidence without requiring the Tutor checkout or overwriting other files.

Record the subject actually used, preferably by project-relative path, with known language and version. Update legacy “Subject PDF path” fields in place, preserving details without duplicate selections. If no subject was used, retain any supported selection. Never infer one from filenames. Resume using the shared subject-selection policy.

Separate implementation, verification and demonstrated understanding, noting support needed. Distinguish reported results from checks observed this session. Retain unresolved gaps and flag affected conclusions and checks for repetition after code, subject or requirement changes. Leave unknown details unknown, including commands, results and learner reflections. Use earlier-project lessons only when the learner supplies them.

Date the concise update. Include current focus, any blocker, next action and expected outcome. Prefer an agreed action and label suggestions as proposed. Avoid copying the conversation.

Read back the changes to confirm that evidence and learner notes were preserved. Summarize what was saved and where to resume. If writing fails or is unavailable, provide a proposed checkpoint and explicitly say it was not saved.
