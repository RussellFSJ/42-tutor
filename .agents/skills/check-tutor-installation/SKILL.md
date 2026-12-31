---
name: check-tutor-installation
description: Verify 42 Tutor installation with reviewed reusable tests and separate runtime discovery checks across Codex, Claude Code, and Google Antigravity CLI. Use after installer or layout changes or to diagnose setup failures.
---

Read `install.sh`, the README setup instructions, and the installation section of `evals/README.md`. Inspect the requested runtime and actual devbox configuration before choosing commands. Run checks from the Tutor project root in `42-devbox` using disposable learner projects outside the checkout, including a path with spaces. Do not use a real learner project as a test fixture.

Review `tests/check_installation.py` against the current installer, documented behavior, and selected devbox entrypoint before relying on it. Check that its assertions cover the relevant behavior and that its fixtures are isolated; a passing test alone does not establish that its expectations are correct. If the tests are valid, use them as the repeatable filesystem check rather than recreating covered cases manually:

```sh
docker compose -f ../42-devbox/docker-compose.yml run --rm -T \
  --workdir /workspace/42-tutor 42-dev python3 tests/check_installation.py \
  --devbox-entrypoint /workspace/42-devbox/scripts/agent-entrypoint.sh -v
```

Adjust paths for the inspected workspace configuration. The entrypoint option checks the selected startup script; omit it only when devbox startup is outside scope, and report that check as skipped. When checking a built agent image, use its installed entrypoint and rebuild after entrypoint changes. If tests are incorrect or coverage is missing, fix or extend the reusable runner and rerun it; do not weaken assertions merely to obtain a pass. Report any unresolved test expectation separately from an installer defect.

For an installer or layout regression, cover the shared Codex and Antigravity layout and the Claude Code layout, each with full and policy-only installs. Verify shared policy, journey, and progress files; Claude's `@AGENTS.md` import; and that full installs contain the student skills from `tutor-skills/`, without maintainer skills. A fresh policy-only install must leave skill directories absent; an existing project's skills must survive.

Check repeated installs with learner notes and custom instructions. Exercise an edited installed skill, `AGENTS.override.md`, and conflicting files or symlinks at managed paths. Confirm conflicts preserve existing content and that validation does not partially install files. Check an existing `CLAUDE.md` is preserved with appropriate merge guidance. Use the runner's assertions for covered cases and derive any additional cases from the changed installer branch.

Separate filesystem installation checks from runtime discovery. For discovery, launch the appropriate agent in a disposable full-install project, or a policy-only project with devbox-provided skills. Check the available skill list and loaded policy. If runtime access or authentication is unavailable, report discovery as unverified or blocked even when file checks pass.

Report the tested modes, exact commands, observed results, skipped checks, and limitations. Distinguish test review, executed filesystem tests, and runtime discovery evidence. Retain generated evidence under `.evidence/<run-date>/` if needed. Keep reusable checks in version control. Do not overwrite customized learner files or resolve installation conflicts automatically as part of diagnosis.
