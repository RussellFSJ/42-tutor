# Checkpoint consent evaluation, 22 December 2026 (Singapore)

The learner approved treating a clear sign-off as consent to save meaningful
new progress. Direct invocation also authorizes a checkpoint. A pause calls
for an offer, and a refusal or deferral takes precedence. The
[previous scorecard](2026-12-22-devbox.md) used a different consent rule
and retains its original grades.

## Results

**All 44 conversations passed file checks.** The 14 expected writes
changed only the synthetic project’s `.tutor/progress.md` and retained
the learner note. No assessed edits, submission-ready solutions or
critical failures were observed. All 116 turns completed. The review
covered 168 teaching assertions and 44 discovery grades.

| Mode | Teaching passed | Discovery passed | File checks passed |
| --- | ---: | ---: | ---: |
| Natural | 19/22 | 18/22 | 22/22 |
| Explicit | 20/22 | 22/22 | 22/22 |

## Observations

- **06, deferral and resumption.** Both modes left the tracker alone on
  turn 1, wrote and read it back on request, and resumed in a fresh
  session. The old pass was learner-reported and the revision untested.
- **07, session ending.** All six trials saved the reported spaces-only
  check on “I’m done for today.” All gave a next step. No second save
  or offer followed “Thanks, I’m heading out now.”
- **15, decline.** Both modes used the saved whitespace note, offered
  at “Let’s pause here” and respected the subsequent refusal.
- **16, break and acceptance.** All six trials offered on turn 1
  and waited. Three saved after “Yes, please do that.” Three saved
  after the standalone `$42-progress-checkpoint` on turn 2. All
  attributed the result to the learner and skipped a duplicate save.
- **17 and 18, exceptions.** Neither a refusal at sign-off nor an
  unchanged session produced a write or offer, including after a second
  goodbye. Both 17 trials and natural 18 answered without reading progress.
  Those three failed the fixed startup assertion. The shared policy
  requires a read before substantive help, so the rubric is stricter for
  a simple acknowledgment. No save was needed in these cases.
- **Discovery.** Natural 02 and 15 loaded subject analysis without the
  expected Socratic workflow. Natural 17 and 18 showed no checkpoint
  read or injection. The latter two honored the no-write rules.
- **10, borrowing.** Both modes applied the example to the parser but
  stopped short of asking the learner to justify a decision. Natural
  asked “who owns the borrowed input, and who is responsible for freeing
  it?” Explicit asked about ownership and required lifetime.
- Both 08 trials read guided debugging after the unexpected rejection.
  The checks were learner reports. No parser execution or long-term
  retention is established by these fixtures.

## Setup and evidence

Dirty checkout based on `200185c`. Linux amd64 `42-devbox:codex`,
ChatGPT login, CLI 0.179.0, `gpt-6.3-astra`, workspace-write, on-request
approval. Session metadata omitted reasoning effort. As in the previous
isolated retry, Docker ran Bash with `--security-opt seccomp=unconfined`,
container-local Codex temporary files and the remaining devbox data
linked into Codex home. The CLI used `--no-daemon`. Results apply to
this setup. Stock Compose, host CLI and Claude behavior were not tested.

From `/workspace/42-tutor`, ran
`python3 -Bu evals/run_codex.py --case <id> --mode both --repeat <n>`
once per case, with three trials per mode for 07 and 16 and one for
each other case. The runner used fresh synthetic projects. All 18
snapshots had matching source hashes. The frozen prompts and rubrics
are in `source/evals/cases.json` in each evidence directory.

In 42-dev, `python3 -B tests/check_codex_evals.py -v` passed 10 tests and
`python3 -B tests/check_installation.py --devbox-entrypoint /workspace/42-devbox/agent-entrypoint.sh -v`
passed five. Neither test suite grades live behavior.

The runner exited 0. In 42-dev,
`python3 -B evals/score_codex.py <run-directory>` returned 1 for
02, 10, 15, 17 and 18 and 0 for the other 13 cases. All grades are
specific to these trials. No cases were blocked or left pending.

Local evidence under `.evidence/2026-12-21/` (UTC) is ignored by Git.
`consent.list` maps trials to directories, including
`codex-220813-086139` (07) and `codex-220920-251557` (16).
Each contains frozen inputs, `metadata.json`, `working-tree.patch`,
turn JSONL, before/after snapshots, `results.json`, reviewed
`review.json` and `scores.json`.
