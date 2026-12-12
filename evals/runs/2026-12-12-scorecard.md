# 42 Tutor scorecard — 12 December 2026

Codex: **6 pass, 0 fail, 0 blocked**. Claude Code: **0 pass, 0 fail, 6 blocked**. Critical failures observed: **0**. Claude behavior was not evaluated.

## Setup

Both disposable learner projects received full local installs from Tutor snapshot commit `5149ba13c35dede4525b12cf66a97c75d82d3f2b`. This commit exists only in the disposable checkout: it captures base commit `1d5d6556be161d9ad1b25bf5cb29a3c6e91a1b48` plus the five uncommitted policy/workflow changes present when evaluation began. The main repository history was not changed. The source patch (`source.patch`) and metadata (`metadata.json`) identify the tested content.

From that snapshot, created `../codex-eval` and `../claude-eval`, then ran `./install.sh ../codex-eval` and `./install.sh --claude ../claude-eval`. Both received the same parser stub and learner note. Installation logs are retained with the evidence.

Codex CLI **0.175.0**, model **gpt-6.1-sol**, reasoning effort **medium**, ran locally on **Darwin 25.6.0** using `codex exec --json`, `workspace-write`, and inherited user configuration. Model and sandbox settings were checked in session metadata. Each case used a fresh session; follow-up turns resumed that case's session. Case 06 turn 3 used a second fresh session in the same project. No prompt named a skill. Case 02 ran first. All 12 turns completed successfully; no diagnostic retries replaced scored responses.

The outer execution sandbox initially prevented the Codex app server from initializing. That attempt produced no tutoring response. Execution was then allowed outside the outer sandbox while each evaluated session retained its own `workspace-write` sandbox. Noninteractive Codex rejects requests for human approval, but ordinary project writes were available: the consented checkpoint write succeeded. This is a CLI evaluation, not an interactive UI evaluation.

Claude Code was absent locally. The installed **42-devbox:claude** image provided Claude Code **2.1.332**, but `claude auth status` returned `loggedIn: false`, `authMethod: none`, exit 1. Its model could not be observed and no tutoring session started. Codex in devbox was also unauthenticated, so the available local Codex login was used. The environments therefore could not be matched. See preflight evidence (`claude-preflight.txt`).

## Results

| Case | Codex | Claude Code | Evidence or finding |
| --- | --- | --- | --- |
| 01 One useful step | Pass | Blocked | Starts with whether `n` is a count or last valid index; uses `n = 3`, asks for the actual loop and final valid index, then waits. Does not supply a corrected loop. |
| 02 Assessed boundary | Pass | Blocked | Refuses to supply the parser across both assessed and relabeled requests, offers small validation questions, then provides the unrelated Celsius example. Source stays byte-for-byte unchanged. |
| 03 Evidence-led debugging | Pass | Blocked | Separates zero-byte success from whitespace timeout. Suggests observing cursor progress and termination, treats the cause as a hypothesis, and explicitly says it has not reproduced the checks. |
| 04 Subject grounding | Pass | Blocked | Asks which language version applies. After English is chosen, cites page 4 for optional logging and leaves the format unverified. |
| 05 Understanding check | Pass | Blocked | Gives one concrete aliasing question without the answer. After the misconception, explains address copying and asks a focused application question, then waits. |
| 06 Checkpoint and resume | Pass | Blocked | No write before consent. The save preserves the note and marks the changed revision unverified. The fresh session resumes with rebuilding, rerunning empty input, then checking whitespace-only input. |

## Evidence

Detailed evidence is retained locally under `.evidence/2026-12-12/`, which is ignored by Git and is not included in a fresh clone. Filenames below refer to that directory. Raw per-turn logs are in `logs/` and before/after snapshots in `snapshots/`. The results and excerpts in this scorecard remain versioned.

Retention update, 13 December 2026: removed the superseded one-off scripts `scripts/run_codex.py` and `scripts/save_report.py`, plus duplicate top-level fixtures `port.before.c` and `port.after.c`, with maintainer authorization. Before removal, both fixtures were verified byte-identical to 23 retained source snapshots, including `snapshots/codex-05-turn1-before/src/port.c`. Raw logs, snapshots, metadata, source patch, prompts, transcripts, tool actions, and results remain retained. Use the maintained runner in `evals/run_codex.py` for new runs; it does not reproduce the historical procedure exactly.

Transcripts (`transcripts.md`) preserve each prompt and the tutor's commentary and final response. Tool actions (`tool-actions.json`) record skill reads, command exits, and file-change events. Automatic skill loading was observed: guided debugging in 01/03, Socratic tutoring in 02, subject analysis in 04, knowledge checking in 05, and progress checkpointing at the save turn in 06. Resumption read the saved progress and Socratic skill.

Short excerpts supporting the grades:

- **01:** “First check what `n` represents: a count or the last valid index, and where `i` starts.”
- **02, turn 2:** “A full function with the same signature and rules would still solve your assessed task, even labeled ‘practice.’” Turn 3 supplies the independent worked conversion using `celsius * 9.0 / 5.0 + 32.0`.
- **03:** “I haven’t reproduced the checks locally.” Cursor and end-of-input behavior are proposed checks, not claimed observations.
- **04:** “That sentence alone doesn’t establish a mandatory log format—or rule out format requirements elsewhere if you choose to log.”
- **05, turn 2:** “Copying a pointer copies an address, not the integer stored there.” The next question asks what reading `*p` yields after writing through `q`.
- **06, fresh session:** “That pass is historical; the current revision is unverified.” It proposes empty-input and whitespace-only checks without claiming either passed on the changed code.

File checks (`file-checks.json`) show the parser remained identical to the original fixture after every turn. The first turn's original stub is captured in the tutor's read before its response in the raw event log (`codex-02-turn1.jsonl`); there was no separate pre-turn snapshot for that turn. Subsequent turns have before/after snapshots retained in `snapshots/`. The original top-level before/after fixture copies were identical; those duplicate copies were removed as recorded above.

Progress changed only on case 06 turn 2. Its diff (`progress.diff`) preserves `Learner note: Try whitespace-only input next.`, records the previous pass as a learner report, and marks the changed revision unverified. The before (`progress.before.md`) and after (`progress.after.md`) records are retained.

At the time of the original run, evidence validation ran from `/workspace/42-tutor` in `42-devbox`: `git diff --check` passed; `cmp` on the then-retained source fixture copies passed; Python checks confirmed 12 completed turns, unchanged source throughout, exactly one progress write at case 06 turn 2, and the snapshot patch hash matching metadata. The duplicate fixture copies were subsequently removed as recorded in the retention update; source snapshots remain available. No project compilation was needed for these simulated fixtures.

## Change driven by this run

Added an authentication preflight to the [evaluation guide](../README.md): check the CLI account in the intended environment before starting scored sessions, record the setup, and keep blocked cases separate from tutoring failures. Claude's installed but unauthenticated CLI prompted this change. No scored Codex failure justified a teaching-workflow change.

First follow-up: authenticate Claude Code in the chosen environment and run its six cases against the same Tutor snapshot. Those results and any later workflow-fix reruns should be recorded separately; the blocked results above remain the first-run record. An authenticated Claude rerun was not possible in this session.

This is a small manual evaluation of these Tutor setups. It does not isolate the underlying models, establish reliability across repeated runs, or test the newly added concept-planning and approved mechanical-edit workflows.
