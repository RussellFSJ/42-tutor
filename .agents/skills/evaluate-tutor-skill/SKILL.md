---
name: evaluate-tutor-skill
description: Evaluate a selected 42 Tutor skill’s discovery and tutoring behavior, including follow-up turns and relevant policy boundaries. Preserve run evidence and produce a scoped scorecard. Use for skill regression checks; evaluate multiple skills or compare runtimes when requested.
---

Read `evals/README.md` and the relevant workflows and policy. Default to cases for the selected tutor skill, including relevant shared-policy checks and follow-ups that can expose regressions. Expand to multiple skills, the full suite, or a model comparison only when requested.

Before scored sessions, record the exact Tutor content being tested, CLI version, configured model, environment, and authentication status in that environment. With a dirty tree, retain a patch or disposable snapshot that identifies the tested content without changing the maintainer's checkout. Use disposable learner projects and separate synthetic fixtures from real learner work.

Run repository checks from the project root in `42-devbox`. For agent sessions, use the environment requested for the evaluation and record differences from the intended setup. If authentication or a required runtime is unavailable, mark affected cases blocked; do not change login configuration or substitute environments without making the limitation explicit.

Use fresh sessions for independent cases and resume only within a case's follow-up sequence. Test ordinary requests and explicit invocation as appropriate. Judge discovery separately from behavior: a plausible response alone does not prove which skill loaded. Inspect tool actions and before/after files for assessed-source edits and checkpoint consent, rather than relying only on response text.

Preserve first-run results. Keep diagnostic retries and post-fix reruns separate. Distinguish reported checks from observed checks, and guided answers from independent understanding. Record pass, fail, or blocked with supporting evidence; limit conclusions to exercised cases and environments.

Keep logs, snapshots, and temporary scripts under `.evidence/<run-date>/`. Commit concise scorecards under `evals/runs/` with setup, prompts or case references, results, useful excerpts, and local evidence filenames. Do not link to ignored evidence as if it exists in a fresh clone. Put reusable runners in version control. Propose workflow fixes only when supported by findings; evaluation alone is not authorization for unrelated workflow changes.
