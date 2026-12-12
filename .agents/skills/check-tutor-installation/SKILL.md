---
name: check-tutor-installation
description: Verify 42 Tutor installer preservation, conflict handling, and skill discovery across Codex, Claude Code, and policy-only modes. Use after installer or layout changes or to diagnose setup failures.
---

Read `install.sh`, the README setup instructions, and the installation section of `evals/README.md`. Inspect the requested runtime and actual devbox configuration before choosing commands. Run checks from the Tutor project root in `42-devbox` using disposable learner projects outside the checkout, including a path with spaces. Do not use a real learner project as a test fixture.

For an installer or layout regression, cover Codex and Claude Code, each with full and policy-only installs. Verify shared policy, journey, and progress files; Claude's `@AGENTS.md` import; and that full installs contain the student skills from `tutor-skills/`, without maintainer skills. A fresh policy-only install must leave skill directories absent; an existing project's skills must survive.

Check repeated installs with learner notes and custom instructions. Exercise an edited installed skill, `AGENTS.override.md`, and conflicting files or symlinks at managed paths. Confirm conflicts preserve existing content and that validation does not partially install files. Check an existing `CLAUDE.md` is preserved with appropriate merge guidance. Derive any additional cases from the changed installer branch.

Separate filesystem installation checks from runtime discovery. For discovery, launch the appropriate agent in a disposable full-install project, or a policy-only project with devbox-provided skills. Check the available skill list and loaded policy. If runtime access or authentication is unavailable, report discovery as unverified or blocked even when file checks pass.

Report the tested modes, exact commands, observed results, and limitations. Retain generated evidence under `.evidence/<run-date>/` if needed. Keep reusable checks in version control. Do not overwrite customized learner files or resolve installation conflicts automatically as part of diagnosis.
