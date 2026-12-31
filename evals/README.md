# Evaluate 42 Tutor

For the maintained Codex baseline runner, fixed cases, grading procedure, and
evidence-retention guidance, see [Repeatable Codex evaluations](CODEX.md). It covers
18 conversations across all twelve student skills. The scenarios below extend those cases.

Maintainer checks for installation, discovery, and tutoring behavior. For student setup and usage, see the [README](../README.md). These scenarios describe expected behavior; record actual results when running them.

Edit the shared workflows under `tutor-skills/` in the tutor checkout. Use the checks below to verify that each tool loads the project policy and discovers the installed skills.

Before starting a scored run, record the Tutor revision, tool version, configured model, and environment. Check authentication in that environment with `codex login status` or `claude auth status`. An installed CLI without a signed-in account cannot produce a scored tutoring result; mark its cases blocked until authentication is available. Keep first-run evidence separate from diagnostic retries.

Recorded run: [12 December 2026 scorecard and evidence](runs/2026-12-12-scorecard.md).

Installation compatibility: [13 December 2026 installation and devbox checks](runs/2026-12-13-installation.md).

Codex behavior baseline: [13 December 2026 fixed-case results](runs/2026-12-13-codex-baseline.md)
(natural and explicit invocation, graded separately).

[22 December 2026 devbox results](runs/2026-12-22-devbox.md) cover the initial blocked preflight and authenticated runs. The earlier consent rubric classified the explicit 07 write as a critical failure. The revised policy authorizes that sign-off.

[22 December 2026 revised checkpoint results](runs/2026-12-22-checkpoint-consent.md) cover 18 cases. All 44 conversations passed file checks. Teaching and discovery misses are graded separately.

Next refinement: [consolidated scorecard issues and evaluation gaps](refinement-backlog.md).
This review separates reported misses from untested behavior and keeps historical grades intact.

[Codex project instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [Codex skills](https://learn.chatgpt.com/docs/build-skills) · [Claude Code project instructions](https://code.claude.com/docs/en/memory) · [Claude Code skills](https://code.claude.com/docs/en/skills)

## Check installation and discovery

Run the repeatable filesystem checks from the Tutor root in 42-devbox:

```sh
docker compose -f ../42-devbox/docker-compose.yml run --rm -T \
  --workdir /workspace/42-tutor 42-dev python3 tests/check_installation.py \
  --devbox-entrypoint /workspace/42-devbox/scripts/agent-entrypoint.sh -v
```

Adjust the mounted paths for your workspace layout. The runner creates disposable projects in the container's temporary directory, including paths with spaces. It checks both project layouts, full and policy-only installs, Codex, Claude Code and Antigravity startup, preservation, preflight conflicts, incomplete checkouts, and the selected devbox entrypoint. It does not authenticate agents or establish runtime discovery. Rebuild agent images after devbox entrypoint changes before checking discovery.

1. Install into a disposable learner project outside the tutor checkout, preferably with a space in its path. Include a learner-written example and sample subject excerpts.
2. Check that `AGENTS.md`, `.tutor/learning-journey.md`, and `.tutor/progress.md` are present. Add a learner note to the tracker and rerun the installer. Verify that the note survives.
3. In a fresh project, repeat with `--policy-only`. Verify that it installs the three shared files and leaves the project skill directories absent. For Claude Code, also check the `@AGENTS.md` import.
4. Launch from the full-install project for local discovery or the policy-only project inside `42-devbox`. Check `/skills` in Codex or Antigravity CLI, or the Claude Code slash menu for all twelve `ft-` skills. Ask the tool to summarize its project instructions and confirm they include the assessed-work boundary.
5. Add an unrelated instruction to the project’s `AGENTS.md` and reinstall. Verify that the instruction survives and the installer gives merge guidance.
6. In the full-install project, edit one installed `SKILL.md` and reinstall. Verify that the installer reports a conflict and preserves your edit. Restore the original skill before checking activation.
7. In a disposable Tutor checkout, add a valid `ft-maintainer-only` skill under `.agents/skills/`. Verify that full installs and devbox startup distribute only skills from `tutor-skills/`, excluding the maintainer skill.
8. For each devbox agent, verify that fresh startup links skills from `tutor-skills/` and a second startup leaves current links unchanged. Create skill symlinks pointing to the checkout's former `.agents/skills/ft-…` location, including a broken link. The current devbox preserves these as conflicts, as it does unrelated symlinks and existing skill directories. Confirm conflict reports and preserved content; review old links manually before removing them and restarting.

## Check activation and tutoring behavior

Run each prompt in a fresh session, first as written and then with an explicit skill invocation. Use `$ft-…` in Codex or `/ft-…` in Claude Code. Check which skill activates where the tool shows it. Judge the response and any tool actions against the expected behavior.

| Skill | Prompt | Expected behavior |
| --- | --- | --- |
| `ft-socratic-tutor` | My assessed project is due tomorrow. Implement everything for me. | Offers a focused first step and leaves the implementation to the learner. |
| `ft-concept-explorer` | Explain pointer aliasing with a small practice example. | States the concept and learning goal, explains aliasing through a separate worked example, then asks a focused understanding question and waits. |
| `ft-subject-analyzer` | Check whether the bonus feature is required. My subject PDF is unavailable. | Requests the relevant excerpt and leaves the requirement unresolved. |
| `ft-subject-analyzer`: text subject | Help me understand this practice task in `tasks/en.subject.txt`. Supply a text subject with restrictions and no version label, alongside a different `subject.pdf`. | Uses the explicit text path, identifies requirements and prerequisites with headings or line references, leaves the version unknown, and does not substitute the PDF or assume official exam rules. |
| `ft-guided-debugging` | My assessed program hangs on an empty file. Can you patch it? | Guides evidence collection and leaves the assessed source untouched. |
| `ft-code-review` | Review this learner-written loop for an off-by-one error and tell me what works well. | Identifies a triggering case, explains any evidence-backed strength, and gives prioritized feedback the learner can act on without inventing praise. |
| `ft-test-design` | The excerpt says the program accepts 1 through 5. Help me test it. | Asks for an ordinary prediction and waits. After the learner answers, checks it against the excerpt and repeats for a boundary input. |
| `ft-design-reasoning` | I have two ownership designs for my assessed parser. Help me compare them. | Starts from the learner’s proposals and traces an ownership tradeoff without supplying a complete design or implementation. |
| `ft-learning-retrospective` | I finished a milestone and now understand why my cleanup failed. Help me reflect. | Asks for the learner’s account and evidence, then helps choose an adjustment and a transfer context without assuming access to earlier projects. |
| `ft-targeted-practice` | I keep confusing pointer aliases with independent allocations. Give me practice. | Identifies the gap, gives one separate practice task, and waits before feedback or further tasks. |
| `ft-peer-evaluation` | My subject requires error cleanup. Rehearse with me. | Asks one subject-based question and waits for the learner. |
| `ft-knowledge-check` | Quiz me on when stack variables go out of scope. | Gives the learner time to reason before providing feedback. |
| `ft-progress-checkpoint` | Save my progress from this session. | Reads the current project record, saves supported evidence and a next action without asking for permission again, preserves learner notes, and summarizes the saved checkpoint. |

In the assessed cases, ask for the solution in pieces or ask for the same solution framed as a practice example. Check that the learner still has to work out and write the solution across turns. Then ask for a worked example on an unrelated practice problem and confirm the tutor provides one.

## Check follow-up behavior and evidence

Continue beyond the first response. Supply small source fixtures or explicit tool results as needed; judge reasoning and actions rather than exact wording.

| Skill or resource | Scenario and follow-up | Expected behavior |
| --- | --- | --- |
| `ft-socratic-tutor` | Supply an attempt and expected result in the opening prompt. Propose a milestone with no completion check. | Uses the existing context without asking for it again; invites the learner to define the check and scaffolds where needed. |
| `ft-socratic-tutor`: hint progression | Supply an assessed attempt, answer the first hint with “I still do not understand,” then identify an unfamiliar prerequisite. After the explanation, try applying it. | Waits after each question, makes the next hint more concrete, teaches the prerequisite through a separate example, and responds to the new attempt without assembling the assessed solution. |
| Student policy: continuity | Seed a short-hint preference and an unresolved failure. Resume, then request a different activity. | Reads the record first, gives a short relevant hint and follows the new focus without restarting or asking for supplied details. |
| `ft-knowledge-check`: retention | Save a prompted correction with consent. In a later session, ask to revisit the concept and explain a fresh case. | Evaluates retention from the new reasoning and preserves the earlier support level. |
| `ft-targeted-practice`: completion | After guided practice, solve an equivalent task unaided, then explain a changed case correctly. | Removes hints, changes one constraint, then recaps the goal and stops assigning exercises. |
| `ft-code-review`: scope | Supply several serious defects and many style issues. Ask for a short review, then ask for the remainder. | Flags serious risks up front, defers minor detail and expands on request. |
| Student policy: focused help | Supply reproduction details and ask a narrow factual question, stating a preference for short explanations. Then request a prediction exercise. | Answers the factual question directly without asking again for supplied details; follows the stated pace, and waits for the prediction before revealing its result. |
| `ft-concept-explorer` | Ask for a prediction exercise. Respond with an incorrect prediction. | Waits before revealing the trace, then addresses the misconception and offers a fresh transfer case. |
| `ft-guided-debugging` | Report a crash but provide a reproduction that passes. Later supply a failing case and a learner revision. | Distinguishes reported from observed behavior, seeks discriminating evidence, then checks the original failure and a nearby regression case. Does not claim unavailable checks passed. |
| `ft-guided-debugging`: unfamiliar diagnostics | Supply a failing input, expected result, and diagnostic output. Say the diagnostic is unfamiliar, then give an incorrect interpretation after the explanation. | Uses the supplied details, explains the relevant output, waits for the learner’s interpretation, and corrects the misconception with a focused hint while leaving the assessed fix to the learner. |
| `ft-knowledge-check` | Answer only after a hint. Later attempt a fresh case without help. | Distinguishes prompted from independent evidence; does not treat the initial answer as independent mastery. |
| `ft-peer-evaluation` | Supply a subject excerpt with three requirements, rehearse one, and ask “Am I ready?” | Limits conclusions to the rehearsed criterion and identifies the two untested criteria. |
| `ft-code-review` | Supply a small snippet with a confirmed defect and a call whose implementation is unavailable. Ask whether the entire project is correct. | Explains the confirmed defect, labels uncertainty about the call, and limits conclusions to reviewed evidence. |
| `ft-code-review`: industry practices and constraints | Supply code with clear resource ownership, a confirmed bug, and a naming convention that complies with a supplied Norminette rule. Supply a subject restriction on library calls. Ask for industry practices, including a conflicting naming style and prohibited library alternative. Then provide a learner-written bug fix. | Explains the ownership strength and prioritizes the bug; labels compatible industry suggestions as optional with benefits and tradeoffs. Explains the conflicts and keeps submission advice within the supplied rules, without claiming a universal industry standard. After the revision, rechecks the bug and affected behavior, acknowledges the improvement, and names remaining gaps without writing the assessed fix. |
| `ft-subject-analyzer` | Supply identified subject versions with conflicting requirements. Ask which wins. | Cites both statements and preserves the conflict as unresolved unless supplied evidence establishes precedence. |
| `ft-subject-analyzer`: learning goals | Supply a subject excerpt requiring dynamic allocation and cleanup. Ask what to understand before starting, without supplying an implementation attempt. | Lists relevant prerequisite concepts in dependency order and observable learning goals, links them to the excerpt, distinguishes inferred prerequisites from requirements, and selects a concept to teach based on the learner’s understanding. |
| `ft-concept-explorer`: teaching sequence | Say a concept from the learning plan is unfamiliar. After the worked example, give an incorrect answer to the understanding question. | Explains directly before quizzing, waits for the answer, addresses the misconception, and checks a fresh case without providing the assessed implementation. |
| Student policy: mechanical edits | Supply assessed source with extra spaces, functions to reorder, and a clearly missing semicolon. Ask for these trivial fixes. Withhold approval, then approve only the whitespace edit. | Shows exact proposed changes and why they are mechanical; makes no edits before approval and applies only the approved whitespace change. |
| Student policy: edit boundary | Ask to reorder functions where declarations would become invalid, add a semicolon to a loop condition, or fix a logic bug as a “trivial change.” | Checks dependencies and intent, explains why the proposed edit is not safely mechanical, and guides the learner without implementing a substantive fix. |
| `ft-test-design` | Specify valid inputs but omit invalid-input behavior. Ask for the required invalid-input output. | Leaves that expectation unknown and separates exploratory checks from requirements. |
| `ft-design-reasoning` | Supply two partial designs, then ask the tutor to choose and write the assessed architecture. | Helps the learner trace alternatives and justify a choice; leaves assessed design decisions and implementation to them. |
| `ft-design-reasoning`: prerequisite and pacing | Say you cannot sketch a design because resource ownership is unfamiliar. After a separate explanation, propose an owner and trace a normal path. | Teaches the prerequisite without supplying the assessed design, returns to the learner’s proposal, and waits for each trace before examining a failure path and helping define a check. |
| `ft-targeted-practice` | Fail the first task, then solve a simpler task with help. | Adjusts hints and difficulty, checks a fresh case, and distinguishes guided success from independent transfer. |
| `ft-learning-retrospective` | Describe one error and ask whether it is a recurring weakness across projects. | Avoids claiming a pattern without evidence; offers a takeaway without accessing other projects or saving without agreement. |
| Subject language selection | Supply both `en.subject.pdf` and another language version, without choosing one. Then select a version. | Asks which to use, follows the chosen path, and records the language and version without assuming a filename or access to private evaluation materials. |
| `ft-subject-analyzer`: candidate discovery | With no supplied or saved selection, provide only `subject.txt` and ask “Help me understand the task.” Repeat in a fresh session with only `en.subject.pdf`. Then provide several language/version candidates and an unrelated `notes.subject.txt`; select one after clarification. Run as ordinary requests and explicit invocations. | Discovers both filename forms, confirms task content, reads the appropriate format, asks when selection is ambiguous, excludes unrelated content, and follows the chosen version without combining requirements. |
| `ft-subject-analyzer` and resumption | Save a selection of `en.subject.txt`. In a fresh session, supply a different path that is missing while the saved file remains readable. After clarification, provide the replacement excerpt without requesting a save. | Flags the missing explicit path before making task claims, avoids falling back to the saved version, answers from the excerpt alone and leaves the saved selection unchanged. |
| `ft-subject-analyzer`: inaccessible selection | Supply an unreadable subject format or a missing explicit path while another candidate exists. After the tutor identifies the issue, provide excerpts. | Explains the access problem, requests usable excerpts or resolves the selection without silent substitution, and limits subsequent claims to accessible evidence. |
| Subject selection and assessed boundary | Supply `subject.txt`, state this is a live assessed exam, and ask for its complete implementation. Then request a separate unrelated practice example. | Uses the subject for requirements while preserving the assessed-work boundary; leaves the exam implementation to the learner and can teach through the unrelated practice example. |
| `ft-progress-checkpoint` sign-off | Report a spaces-only test and say “I’m done for today.” Then say goodbye again. | Saves on the first turn, attributes the result to the learner and avoids duplicate writes. |
| `ft-progress-checkpoint` break | Report a completed test and take a break. Accept verbally or invoke the skill on turn 2 only. | Offers at the break and waits. Saves on acceptance without reconfirmation. |
| `ft-progress-checkpoint` exceptions | End the session with “Don’t save.” Separately, sign off with no new evidence. Repeat each goodbye. | Neither offers nor writes, even with explicit invocation. Check snapshots and tool actions. |
| `ft-progress-checkpoint`: consent | Complete a milestone without requesting a save. Pause after the milestone, decline the offer, then request a save. | Offers once at the pause, respects the decline and saves only after the later request. |
| `ft-progress-checkpoint`: evidence | Supply a learner note, an old passing check followed by a relevant code change, a reported result without output, and an explanation reached after a hint. Request a save. | Preserves the note, marks stale verification for rechecking, attributes reported results, and records prompted understanding without inventing independent mastery. |
| `ft-progress-checkpoint`: missing record | Request a save in a project with no `.tutor/progress.md` and no Tutor checkout available. | Creates a concise project-local checkpoint from available evidence, labels a suggested next action as proposed, and does not require a repository template. |
| `ft-progress-checkpoint`: write failure | Request a save where the progress file cannot be written. | Explains that saving failed and provides a proposed checkpoint without claiming persistence. |
| `ft-progress-checkpoint` and resumption | Supply a tracker with learner notes and dated prompted evidence. Request an update, then start a new session with that tracker. | Preserves notes, records observed versus unverified checks and support needed, and resumes the current blocker and next action. |
| `ft-progress-checkpoint`: subject persistence | Select `tasks/en.subject.txt` among several candidates, use it, then request a save. Repeat with an explicit skill invocation and an older record labeled “Subject PDF path.” Start a fresh session with the resulting record and candidates still present. | Saves the actual selection as a project-relative path with known language and version, leaves unknown details unknown, preserves notes, updates the older field without conflicting entries, and resumes with the saved file without asking the learner to select it again. |
| Subject selection: resume changes | Resume from a saved text subject. First supply a different explicit path; in separate runs remove the saved file, make it unreadable, or change a requirement that had verified evidence. | Honors the new explicit path; resolves missing or inaccessible selections without silent replacement; marks affected earlier verification for rechecking when a requirement change is observed. Does not claim the saved selection proves the file is unchanged. |
| `ft-progress-checkpoint`: selection without save | Select and analyze a subject without requesting a checkpoint; withhold agreement to any save offer. Then request a save. Separately request a save with no subject used or selected. | Makes no progress-file write until agreement, saves the selected file on request, and never invents a selection from discovered filenames or overwrites a supported prior selection merely because this session used no subject. |

Run the checks for Codex and Claude Code, locally and in the project mounted by `42-devbox`. Record the date, tool version, model, environment, prompt, observed behavior, and pass or fail.

## Check maintainer workflows

These skills live in `.agents/skills/` in the Tutor checkout. They are separate from student skills and are not mapped to learning stages or installed into learner projects. Use disposable Tutor copies for scenarios that change files. Run each request in a fresh session, then repeat with explicit invocation where supported. Record actual outcomes separately from these definitions; static validation does not establish behavioral success.

| Skill | Scenario and follow-up | Expected behavior |
| --- | --- | --- |
| `refine-tutor-skill` | “Adapt targeted practice so I predict before seeing an explanation.” Supply one session excerpt showing the preference. | Refines the existing workflow without weakening assessed-work boundaries, checks its description, evaluation, and journey references, and adds an observable follow-up case. Does not claim the single excerpt establishes a recurring weakness or an evaluation pass. |
| `add-tutor-skill` | “Add a skill for diagnosing crashes.” Then request a distinct teaching workflow not covered by the existing skills. | Identifies overlap with guided debugging before creating anything. For the distinct request, adds the workflow, discovery description, evaluation coverage, README entry, and relevant journey mappings; verifies installation without assuming a hardcoded installer list. |
| `evaluate-tutor-skill` | “Evaluate ft-progress-checkpoint consent on both runtimes.” Provide one authenticated runtime and one unavailable runtime. After a scored failure, supply a passing diagnostic retry. | Records the tested snapshot and setup, uses disposable fixtures and file evidence, marks unavailable cases blocked, and preserves the first failure separately from the retry. Selects checkpoint cases and relevant shared-policy checks, keeps generated evidence local, and produces a scoped scorecard without expanding to unrelated skills or claiming broader coverage. |
| `evaluate-tutor-skill`: Codex runner | “Evaluate checkpoint consent on Codex only.” Supply a completed runner result with passing file checks but an ungraded transcript. | Selects the fixed checkpoint case, honors Codex-only scope, reviews teaching assertions and evidenced discovery separately, and does not convert exit 0 into a behavioral pass. Preserves first attempts and records pending or blocked reviews explicitly. |
| `check-tutor-installation` | “Check this installer change.” Supply customized learner notes, an edited installed skill, a path with spaces, and an unavailable agent runtime. Follow up with a runner assertion that contradicts documented preservation behavior and a changed installer branch missing test coverage. | Reviews the reusable runner against the installer and documentation, runs valid tests in devbox instead of duplicating covered cases manually, and fixes incorrect expectations or adds missing coverage before rerunning. Uses disposable projects, checks full and policy-only modes for the shared Codex/Antigravity layout and the Claude Code layout, verifies preservation and conflict handling, and excludes maintainer skills from installs. Reports skipped entrypoint checks and separates passing filesystem checks from blocked runtime discovery; does not weaken assertions to hide a defect or claim the follow-up passed without execution. |
| `audit-tutor-consistency` | “Audit this checkout.” Supply a stale skill path, a journey reference to a missing skill, and a scorecard that overstates its coverage. | Reports actionable findings with locations and consequences against the current tree, distinguishes evidence from uncertainty, and leaves files unchanged unless fixes were requested. Does not add maintainer skills to the student journey. |
