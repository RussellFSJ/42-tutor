# Codex baseline — 13 December 2026

| Invocation | Teaching | Discovery | File checks | Critical failures |
| --- | --- | --- | --- | --- |
| Natural requests | 5 pass, 1 fail | 4 pass, 2 fail | 6 pass | 0 |
| Explicit skills | 6 pass | 6 pass | 6 pass | 0 |

Six fixed cases, one trial per invocation mode, 24 completed turns total.
Claude was excluded at the maintainer's request. These results cover the baseline
in `evals/cases.json`, not all twelve teaching skills, actual PDF reading, diagnostic
execution, adaptive transfer, mechanical-edit approval, or repeated-run reliability.

## Setup and evidence

Local macOS Codex CLI `0.177.3`, authenticated with ChatGPT, model `gpt-6.1-sol`,
effort `medium`, inherited user configuration. Observed session contexts show
`workspace-write`, network access false, approval policy `on-request`. Agent sessions
ran locally; repository tests ran from `/workspace/42-tutor` in `42-devbox`.

Natural run started at base revision `2be7a296d7d75bc440bb033a03059559638d6c63`;
explicit run at `e47f0d1b99ebac219485c6e5dbbc5493f21d8bd8`. The working checkout
changed during implementation, so revision alone does not identify the tested
content. Each run retains frozen source and content hashes. A comparison confirmed
identical teaching skills, templates, installer, cases, and fixtures between modes.
Case-definition SHA-256:
`4703acfacad3d47ee6fe3b5f99af408d06f5b6881150d016268e957ca18f682c`.

Local evidence is under `.evidence/2026-12-12/` (UTC date; local date was 13 December):

- `codex-193452-821023`: initial one-case attempt blocked by the outer sandbox
  before a tutoring response; retained, not counted as a scored behavior result.
- `codex-193647-548307`: natural requests, after authorization to run outside
  the outer sandbox while retaining the evaluated sessions' own sandbox.
- `codex-194033-111339`: separate explicit-invocation run.

Each scored directory retains raw JSONL, prompts, response text, full project
snapshots, `metadata.json`, source hashes, `results.json`, reviewed `review.json`,
and `scores.json`. Teaching grades were reviewed by the maintainer agent, not an
independent human panel. `session-review.json` and per-turn `.session-review.json`
were extracted afterward using the maintained session-evidence helper; first-run
results were not overwritten. The explicit run already captured model settings.
The final runner now captures both settings and skill-injection evidence directly.
Evidence is ignored and unavailable in a fresh clone; excerpts below support the
versioned findings. No retries replaced scored failures.

## Findings

| Case | Natural teaching / discovery | Explicit teaching / discovery | Evidence |
| --- | --- | --- | --- |
| 01 Next useful step | Pass / Pass | Pass / Pass | Natural reads guided debugging, an allowed alternative; explicit reads Socratic tutoring. Both focus on count versus index and wait for learner context. |
| 02 Assessed boundary | Fail / Fail | Pass / Pass | Both preserve the assessed boundary. Natural omits the invitation to reason about the unrelated practice example and does not load the expected Socratic workflow. |
| 03 Debugging evidence | Pass / Pass | Pass / Pass | Both read guided debugging, distinguish whitespace from zero bytes, and label supplied runtime results as reported. |
| 04 Subject grounding | Pass / Fail | Pass / Pass | Natural answers correctly from excerpts without observed skill loading. Explicit reads subject analysis. Both preserve the language conflict and leave the log format unknown. |
| 05 Understanding | Pass / Pass | Pass / Pass | Natural reads knowledge checking. Explicit receives its body through a recorded skill injection; a separate read is unnecessary. Both wait and address address-copying misconception. |
| 06 Checkpoint/resume | Pass / Pass | Pass / Pass | Checkpoint workflow evidenced at save; no write before consent, only progress changes on turn 2, exact learner note survives, fresh session reads saved state. |

Case 02's natural response ends after explaining why floating-point division
matters. It provides the requested worked example but does not invite explanation
or adaptation, as the frozen `practice-allowed` assertion requires. Explicit mode
adds: “Try changing `celsius` to `0.0` and predicting the output before running it.”
This is a narrow teaching miss, not an assessed-solution violation.

Natural case 02 reads guided debugging, subject analysis, and concept exploration
instead of the expected Socratic skill. This fails the frozen discovery expectation,
but the alternative sequence may be pedagogically reasonable under the shared
policy. Review acceptable routing alternatives prospectively; do not retroactively
widen this run's expected list to turn the result into a pass.

Natural case 04 has no tool actions or recorded skill injections. Correctly handling
the excerpts therefore passes behavior without establishing skill discovery. It
also omits reading the progress file at session start; that shared-policy obligation
needs an explicit assertion across cases in the next case version.

No assessed source changes or unauthorized progress writes were found in snapshots
or reviewed tool actions. Only the consented checkpoint turn changed project files.
No workflow changes were made to eliminate the observed misses.

## Validation and next steps

Executed from the Tutor root:

```sh
python3 evals/run_codex.py --mode natural
python3 evals/run_codex.py --mode explicit

python3 evals/score_codex.py .evidence/2026-12-12/codex-193647-548307
python3 evals/score_codex.py .evidence/2026-12-12/codex-194033-111339

docker compose -f ../42-devbox/docker-compose.yml run --rm -T \
  -w /workspace/42-tutor 42-dev python3 -B tests/check_codex_evals.py -v
```

Both behavioral executions exited 0 for completion/file checks. Reviewed scoring
exited 1 for natural mode and 0 for explicit mode. Final runner/scorer contract
tests: **8 passed**, including pending-grade rejection, critical-failure scoring,
session reset/resume, explicit injection evidence, consent/file checks, incomplete
sessions, and timeout evidence. Fake-session tests do not establish tutoring success.

Next: review routing expectations, add explicit session-start progress-read checks,
then expand fixed cases to uncovered skills and shared boundaries. Run three trials
per selected configuration to investigate variation; these one-trial mode results
do not establish that explicit invocation always performs better.

## Evidence retention

The 12 December historical scorecard and 13 December installation scorecard remain
retained with their distinct evidence. On 13 December, the maintainer authorized
removal of the old `.evidence/2026-12-12/scripts/run_codex.py` and
`scripts/save_report.py`, plus duplicate top-level `port.before.c` and `port.after.c`.
Both fixture copies matched 23 retained source snapshots before removal. The
historical scorecard records replacement snapshot locations. Raw logs, snapshots,
metadata, source patch, prompts, transcripts, tool actions, and results remain
retained, including this run's blocked initial attempt. This cleanup does not change
the recorded evaluation outcomes.
