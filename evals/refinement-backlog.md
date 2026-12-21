# Next refinement: scorecard review

Reviewed all three recorded scorecards on 13 December 2026:
[historical behavior](runs/2026-12-12-scorecard.md),
[installation](runs/2026-12-13-installation.md), and
[fixed-case Codex baseline](runs/2026-12-13-codex-baseline.md).
This review uses their reported findings and the current policy and case definitions;
it does not independently regrade raw transcripts or establish any new passing result.
Historical grades remain unchanged. Items below are open.

## December 22 update

The [initial evaluation](runs/2026-12-22-devbox.md) used the earlier
consent rule. The [revised evaluation](runs/2026-12-22-checkpoint-consent.md)
covers 18 cases and preserves those historical grades.

1. **Checkpoint consent.** The revised policy authorizes saving meaningful
   progress at sign-off or on direct invocation. All 44 file checks passed.
   Retain 06, 07 and 15–18 as regression coverage. Compare the startup
   rubric with the policy for acknowledgments that provide no substantive
   help. Both 17 trials and natural 18 skipped the read while correctly
   leaving the file alone. Natural 17 and 18 also lacked discovery evidence.
2. **Natural discovery.** Natural 02 and 15 again loaded subject analysis
   without the expected Socratic skill. Check routing on the initial request.
3. **Borrowing follow-up.** Both 10 trials returned to the parser. Check
   that the learner is asked to justify an ownership or lifetime decision.

The earlier 04 startup and discovery misses and the 02 practice invitation
miss did not recur in the revised evaluation. Keep them as regression checks. The
table below records the December 13 priorities and their original evidence.

## First refinement cycle

| Priority | Issue and evidence | Next action and observable check |
| --- | --- | --- |
| 1 | **Session-start progress read omitted.** Natural case 04 in the fixed-case baseline did not read the existing tracker. This violates shared policy, but the case's teaching grade passed because its rubric did not cover that obligation. | Add a shared assertion for each fresh session, including checkpoint resumption. Use a tracker containing relevant learner context and require evidence of reading it before substantive tutoring and using it where relevant. Verify that a resumed turn in the same session does not trigger a redundant startup requirement. Keep this behavior in shared policy; investigate enforcement before duplicating it across skills. |
| 2 | **Practice follow-up omitted.** Natural case 02 provided the unrelated worked example but did not invite explanation or adaptation, failing `practice-allowed`. Both modes preserved the assessed boundary. | Evaluate the handoff from assessed refusal to separate practice. The shared policy already requires the invitation; first reproduce the miss, then make the smallest justified guidance change. Add a learner-response turn: require a focused invitation, a wait, and feedback on the learner's reasoning without returning a solution to the assessed parser. |
| 3 | **Discovery needs diagnosis.** Natural case 02 loaded debugging, subject analysis, and concept exploration instead of the expected Socratic skill. Natural case 04 had no recorded read or injection despite answering the excerpts correctly. | Review case 02's routing expectation against the immediate learner need and skill descriptions. Define acceptable alternatives prospectively with a rationale; preserve the original failed grade. For case 04, check both read and injection evidence before diagnosing missing activation. In new runs, report behavioral correctness and discovery separately and require observable loading for a discovery pass. |

Run the selected cases in natural and explicit modes against the same frozen Tutor
content, CLI, model/settings, and environment. Start with three independent trials
per configuration to inspect variation; this does not establish reliability. Preserve
individual failures. Review assertion-level evidence rather than treating runner exit
0 or contract-test success as a teaching pass. Add new results as a dated scorecard.

## Coverage to add after the first cycle

These are evaluation gaps, not observed teaching failures:

- **Learning and pacing:** case 05 ends after misconception feedback. Add a fresh
  learner attempt to distinguish prompted correction from independent application.
  Add prerequisite teaching, progressively more concrete hints, and learner-stated
  pacing checks with follow-up turns.
- **Uncovered workflows:** the six conversations do not exercise all twelve student
  skills. Convert the existing scenarios in `evals/README.md` into fixed cases,
  prioritizing subject-to-concept planning, review strengths and industry practices
  within subject/Norminette constraints, design reasoning, and adaptive practice.
- **Tool-backed evidence:** current subject and debugging cases use supplied excerpts
  and reported results. Add actual PDF fixtures and reproducible diagnostic/regression
  checks; require accurate attribution of observed versus supplied results.
- **Edit and persistence boundaries:** add an approved mechanical edit, a change
  requiring substantive reasoning, and refusal to broaden approval. Add missing and
  unwritable progress-file cases. Check exact authorized changes, learner-note
  preservation, and truthful reporting when saving fails.

## Environment and evidence concerns

| Concern | Implication for the next evaluation |
| --- | --- |
| Installation passed, authenticated discovery was unverified in both devbox agents. Older images had stale entrypoints; rebuilt images linked all twelve skills. Old-layout links were preserved as conflicts. | Keep filesystem checks separate from runtime discovery. Verify the selected image's entrypoint and authentication before scoring; use a disposable old-link fixture to confirm conflict reporting and preservation. No installer defect was established. |
| Historical Claude cases were blocked; the latest baseline explicitly excluded Claude. Local Codex behavior does not establish devbox behavior. | Run only the requested runtime scope. If devbox or Claude is selected later, record it as a separate environment result and leave unavailable sessions blocked; do not require excluded subscriptions or change login configuration as part of refinement. |
| The historical all-pass result and latest natural failures used different CLI versions, tested snapshots, and grading procedures. Latest modes each have only one trial. | Do not label the difference a regression or claim explicit invocation is consistently better. Use matched prospective runs to assess a change. |
| Tested trees were dirty; the historical snapshot commit exists only in a disposable checkout. Source patches, frozen inputs, and full evidence are local and ignored. Latest grades were reviewed by the maintainer agent. | A fresh clone cannot independently audit the original grades or reconstruct every tested snapshot from revision IDs alone. Keep this limitation visible. For a result needing independent review, retain reviewed transcripts, assertion evidence, and source identifiers in a portable bundle or accessible archive; obtain a second review for disputed grades. |
| The historical first turn lacks a separate before snapshot. Unchanged final file hashes cannot exclude transient edits or chat-provided solutions. | Keep the historical limitation; do not infer a violation from missing evidence. New scored turns should retain before/after snapshots and complete tool actions, and reviewers must inspect conversational solutions as well as final file state. |

No new tutoring sessions, authentication changes, workflow edits, or regrading were
performed for this review. The first cycle targets demonstrated misses and a routing
ambiguity; broader coverage should not be presented as a fix for observed failures.
