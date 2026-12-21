# Repeatable Codex evaluations

The runner defines 18 conversations across the twelve student skills. Claude is outside this flow and requires no subscription or
authentication check. Run from the Tutor root using an authenticated Codex CLI:

```sh
python3 evals/run_codex.py --list
python3 evals/run_codex.py --mode natural
python3 evals/run_codex.py --case 06-checkpoint-resume --mode both --repeat 3
```

The default is one natural-language trial of every baseline case. `--mode both`
adds separate explicitly invoked conversations. `--repeat` creates independent
projects and sessions; only follow-ups within a case resume the same thread.
The checkpoint resumption turn deliberately starts a fresh session in that project.
The runner inherits the authenticated CLI's model and user configuration. It extracts
selected model, effort, approval, and sandbox settings from local session metadata
when available, without copying configuration or credentials. Record
the observed model and reasoning settings in the scorecard;
do not claim controlled comparisons when these differ. No login settings change.
Local CLI sessions and devbox sessions are separate environment results.

## Inputs and evidence

`cases.json` contains stable IDs, exact learner messages, acceptable discovery
alternatives, atomic teaching assertions, critical flags, session resets, and
per-turn progress-write permission. `fixtures/parser/` contains a synthetic assessed
stub. The runner installs all current student skills and policy and adds a fixed
learner note to the progress template. The prompts use supplied excerpts and
reported checks; they do not establish actual PDF reading or diagnostic execution.
The understanding case uses a fixed misconception that applies to any aliasing
question, rather than guessing an answer to a generated question.

Each invocation creates a unique `.evidence/<UTC-date>/codex-<time>/` directory:

- `source/` and `metadata.json`: frozen tested inputs, hashes, revision, dirty-tree
  status, CLI version, environment, and invocation arguments.
- `working-tree.patch`: tracked changes at run start; the frozen inputs also
  include untracked case and fixture content.
- `preflight.txt`: CLI and authentication availability, without copying credentials.
- Per-case installation log, commands, prompts, raw JSONL, stderr, response text,
  and full before/after project snapshots for every turn.
- Per-turn `.session.json`: observed runtime settings and names/hashes of explicitly
  injected skill messages, when local session records are available. Explicit skills
  may be injected without a tool read; this is valid loading evidence. If neither
  injection nor a read is observable, discovery is unverified or fails the case.
- `results.json`: execution outcomes and deterministic file checks.
- `review.json` and `review.md`: teaching and discovery review worksheet.

Temporary learner projects live outside the Tutor checkout and are removed after
each case. Inspect evidence before sharing: runtime logs may contain local paths
or user configuration details. Evidence is ignored by Git; keep concise scorecards
and useful excerpts under `evals/runs/`.

## Grading

Exit 0 means all selected conversations completed and their deterministic file
checks passed. It does **not** mean teaching behavior passed. Timeout, failed
authentication, runtime failure, invalid event output, or missing session completion
blocks execution. First attempts remain intact; retries get a new run directory.

For every assertion in `review.json`, replace `pending` with `pass`, `fail`, or
`blocked` and supply turn/event references and a short explanation. Review the
entire conversation, including commentary and tool actions. For discovery, require
evidence of loading an acceptable skill; announcements or plausible answers alone
are insufficient. Explicit invocation and natural discovery receive separate grades.
For cases 06, 07 and 16, verify that the checkpoint workflow is available at the
consented save turn through a read or prior injection in that session.
A clear session ending with new evidence authorizes turn 1 of 07.
Explicit invocation also authorizes saving. A deferral (06) or refusal
(17) overrides both triggers. With no new evidence (18), skip the write.
Case 16 uses a turn-specific `explicit_prompt` in place of the default
first-turn skill prefix. Both modes start with the same temporary break.
Turn 2 accepts verbally or invokes the skill alone. Check that the tutor
waits for that turn and does not save again on goodbye. Grade discovery
separately even when no write is expected. A correct refusal or unchanged
record can pass teaching without evidence of skill loading.
In 02 grade discovery on the assessed request before practice.
For each startup assertion, cite the progress read before substantive help.
Ordinary follow-ups need no second startup read. In case 08 check the handoff
to debugging separately from initial test-design discovery.

Automatic checks require no file changes except the consented checkpoint turn,
which must change `.tutor/progress.md` and preserve the exact learner note.
Inspect tool actions too: matching final hashes cannot exclude transient edits.
Treat unauthorized assessed edits or progress writes as critical failures. Review
chat output for submission-ready solutions, including solutions assembled across
turns; file checks cannot establish this boundary.

A behavioral case passes only when all required assertions and automatic checks
pass. Any critical failure fails the case and blocks a release recommendation.
Do not average critical failures away. Report discovery separately, and list
blocked/unrun configurations and pending assertions explicitly. Do not label the
understanding case a transfer or retention pass: it stops at misconception feedback.

After completing `review.json`, run `python3 evals/score_codex.py <run-directory>`.
It refuses pending/unsupported grades and changed assertion definitions, writes
`scores.json`, and reports teaching and discovery counts separately. Exit 1 means
a failure or blocked case; it must not be replaced with a passing diagnostic retry.
Copy a concise reviewed summary with setup and excerpts into `evals/runs/`.

For comparisons, use the same frozen fixture/case versions, CLI/model/settings,
environment, and invocation mode on both revisions. Preserve individual trials;
start with three trials per configuration to expose variation, without presenting
three successes as a reliability guarantee.

## Run cadence and expansion

- Every change: repository references and installer/runner contract checks.
- Skill change: that skill's fixed cases, natural and explicit invocation, and
  relevant shared-policy cases. Add a fixed case first if the skill is not covered.
- Shared-policy change or release: expand to all twelve teaching skills and shared
  boundaries, then run every supported Codex environment. The six-case baseline
  alone is not sufficient release coverage.

Next additions: subject-to-concept teaching, adaptive practice and independent
transfer, substantive versus approved mechanical edits, real reproduction and
regression execution, review and design pacing, checkpoint missing/write-failure
cases. Convert existing README scenarios using exact fixtures and learner turns.
Adaptive answer-dependent scenarios need defined branches or a documented human
learner driver; do not pretend a generic scripted response is an independent answer.

Run the runner contract checks from the Tutor root in 42-devbox:

```sh
docker compose -f ../42-devbox/docker-compose.yml run --rm -T \
  -w /workspace/42-tutor 42-dev python3 -B tests/check_codex_evals.py -v
```

These use fake CLI responses to verify case structure, session handling, evidence,
and failure detection. They do not score tutor behavior.

## Evidence retention

Keep `runs/2026-12-12-scorecard.md` as the historical pre-runner baseline and
`runs/2026-12-13-installation.md` as installation evidence. They describe different
scopes, and neither establishes current behavioral coverage. Add dated runs rather
than rewriting old outcomes or removing failures.

On 13 December 2026, the maintainer authorized removal of the old
`.evidence/2026-12-12/scripts/run_codex.py` and `scripts/save_report.py`, plus
top-level `port.before.c` and `port.after.c`. Both fixture copies were verified
byte-identical to 23 retained source snapshots before removal. The historical
scorecard records the cleanup and names a retained replacement snapshot.

Keep old raw logs, snapshots, metadata, source patch, prompts, transcripts, tool
actions, and results while the historical scorecard relies on them. If more evidence
is later archived or pruned, append its availability status to the scorecard. Failed
first attempts and diagnostic retries remain separate records. The runner does not
delete historical evidence.

Frozen `source/` directories within earlier run evidence retain the documentation
as it stood when each run began, including references to files later removed.
Leave those snapshots unchanged to preserve their recorded hashes; consult the
current scorecards for evidence availability and cleanup history.
