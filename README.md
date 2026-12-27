# 42 Tutor

42 Tutor uses Codex, Claude Code, or Google Antigravity CLI to help 42 Singapore learners interpret subjects, reason through problems, and practise explaining their work to peers. Bring your own attempt: you write, test, and defend your assessed implementation. See the [student policy](tutor-templates/AGENTS.md).

The skills are a starting point. Refine them or develop new ones as your learning style evolves, while preserving your responsibility for assessed work.

## Setup

Clone this repository and choose local agents or [42-devbox](https://github.com/RussellFSJ/42-devbox). The examples use this layout; replace `libft` with your project name and adjust paths as needed.

```text
workspace/
├── 42-tutor/
├── 42-devbox/          # Optional for local agents
└── libft/             # Your learner project
```

### Local agents

Requires `sh` and a local Codex, Claude Code, or Google Antigravity CLI installation. From `workspace/42-tutor`, choose one install command for your tool:

```sh
./install.sh ../libft                  # Codex or Antigravity CLI
./install.sh --claude ../libft         # Claude Code
```

Then move into the learner project and launch the same tool:

```sh
cd ../libft

# Choose one:
codex       # Codex
claude      # Claude Code
agy         # Google Antigravity CLI
```

### With 42-devbox

42-devbox provides Docker-based build and diagnostic tools and optional agent containers. Keep the Tutor checkout and learner project inside its mounted workspace. Agent containers link skills from the live Tutor checkout at startup, so use a policy-only install.

From `workspace/42-tutor`, choose one install command for your tool:

```sh
./install.sh --policy-only ../libft            # Codex or Antigravity CLI
./install.sh --claude --policy-only ../libft   # Claude Code
```

Then move into the devbox checkout and launch your chosen agent:

```sh
cd ../42-devbox
mkdir -p -m 700 .devbox-data

# Choose one:
# Codex
docker compose run --rm --build --workdir /workspace/libft 42-codex codex

# Claude Code
docker compose run --rm --build --workdir /workspace/libft 42-claude claude

# Google Antigravity CLI
docker compose run --rm --build --workdir /workspace/libft 42-agy agy
```

If already inside an agent container, change to `/workspace/libft` and run `codex`, `claude`, or `agy`. See the [devbox guide](https://github.com/RussellFSJ/42-devbox#readme) for builds and workspace configuration, including `WORKSPACE_DIR` and `TUTOR_DIR`.

All installation modes add `AGENTS.md`, `.tutor/learning-journey.md`, and `.tutor/progress.md` when missing. Full installs copy skills to `.agents/skills/` for Codex and [Antigravity CLI](https://antigravity.google/docs/customization-discovery/) or `.claude/skills/` for Claude Code. Claude modes also create `CLAUDE.md` importing `AGENTS.md` when missing.

## Using the tutor

Supply your project or practice task’s subject document, such as `subject.txt` or `en.subject.pdf`, and describe what you need. For example:

> My subject is `en.subject.pdf` and my attempt is in `src/`. My program hangs on empty input. Help me work out what to inspect.

The tutor gathers evidence and offers a focused question or hint. You revise the implementation, then check the original failure and a nearby case.

Let the tutor choose a skill for your current need. To select explicitly, use `/skills` or `$42-…` in Codex, `/42-…` in Claude Code, or `/skills` in Antigravity CLI.

| Need | Skill |
| --- | --- |
| Interpret a subject document or check subject compliance | `42-subject-analyzer` |
| Get unstuck or plan a checkable milestone | `42-socratic-tutor` |
| Explore a concept through a small example | `42-concept-explorer` |
| Compare your proposed designs and trade-offs | `42-design-reasoning` |
| Practise something you find difficult | `42-targeted-practice` |
| Diagnose a crash, leak, hang, or unexpected result | `42-guided-debugging` |
| Choose tests and expected results | `42-test-design` |
| Review strengths, improvements, and industry practices within subject and Norminette constraints | `42-code-review` |
| Check understanding through questions or tracing | `42-knowledge-check` |
| Rehearse with a peer or request a mock defence with feedback at the end | `42-peer-evaluation` |
| Reflect on a milestone and apply a lesson elsewhere | `42-learning-retrospective` |
| Save a learning checkpoint | `42-progress-checkpoint` |

You can enter at any point. The installed `.tutor/learning-journey.md` maps activities to skills; see the [journey template](tutor-templates/learning-journey.md). You can also express preferences, such as “Give me smaller hints and time to predict before explaining.”

## Save and resume

- **Request a save:** say “Save my progress” or invoke `42-progress-checkpoint`. This authorises an update to the current project’s `.tutor/progress.md`, preserving your notes and recording evidence, remaining gaps, and a next action.
- **End a session.** Saying “I’m done for today” or “I’m heading out now” saves meaningful new progress automatically. The tutor summarizes the checkpoint and where to resume. A second goodbye without new progress won’t trigger another save.
- **Take a break.** At a pause after a milestone, the tutor offers to save and waits for agreement.
- **Skip saving.** Say “Don’t save” or “Not yet” to override automatic saving, even at sign-off. You can request a save later.
- **Subject selection:** checkpoints remember the subject file used, preferably as a project-relative path, plus its language and version when known. Without a supplied or saved selection, the tutor looks for `subject.*` and `*.subject.*` and clarifies ambiguous choices.
- **Resume next session:** the tutor reads the record at session start, uses relevant preferences and outstanding gaps, and reuses the saved subject selection unless you supply another file. Missing or inaccessible selections are resolved before relying on subject-specific claims. You can say “Resume from my progress.”

The record stays project-local; earlier-project lessons are available only when you supply them. See the [progress template](tutor-templates/progress.md) for the fields.

## Updates and troubleshooting

Rerun the installer to add missing files. Existing regular policy and learning files are preserved; merge template updates manually to retain local instructions and learner notes.

- **Existing `AGENTS.md`:** merge the [student policy](tutor-templates/AGENTS.md) before tutoring.
- **Existing `CLAUDE.md`:** add `@AGENTS.md` on its own line if missing; the installer preserves the file.
- **`AGENTS.override.md`:** blocks installation because it takes priority over `AGENTS.md` in the same directory. Review it before retrying.
- **Conflicting installed skill:** blocks a full install. Review and merge your customisation with the checkout’s version before retrying.
- **Policy-only install:** skips copying skills and preserves any already in the project. In devbox, skills come from the mounted Tutor checkout.
- **Devbox skills missing after an update:** rebuild the chosen agent image. Startup should link from `tutor-skills/`. Old links to `.agents/skills/` are preserved as conflicts, including broken links. Review the reported entries before removing obsolete links and restarting the container. Codex links live under `/root/.agents/skills/`; Claude links live under `/claude-home/.claude/skills/` in the default images. Antigravity links live under `/agy-home/.gemini/config/skills/`.

## For Developers

Use this checkout to improve teaching workflows, maintain the installer, and evaluate tutor behavior. Keep changes in the appropriate location:

| Content | Location |
| --- | --- |
| Teaching workflows | `tutor-skills/` |
| Maintainer workflows | `.agents/skills/` |
| Student policy | `tutor-templates/AGENTS.md` |
| Learning stages and skill mappings | `tutor-templates/learning-journey.md` |
| Progress fields | `tutor-templates/progress.md` |

The installer distributes only `tutor-skills/` and `tutor-templates/`. Maintainer skills live in `.agents/skills/` and are available from this checkout; they are not installed into learner projects.

Choose a maintainer skill for the work:

| Need | Skill |
| --- | --- |
| Adapt an existing teaching workflow to preferences or evidence | `refine-tutor-skill` |
| Develop a distinct teaching capability | `add-tutor-skill` |
| Evaluate a selected tutor skill’s discovery and tutoring behavior | `evaluate-tutor-skill` |
| Verify installation, preservation, conflicts, and discovery | `check-tutor-installation` |
| Review consistency across policy, workflows, templates, and documentation | `audit-tutor-consistency` |

When changing a teaching workflow, review its discovery description, evaluation scenarios, and journey mappings together. Base teaching changes on learner preferences, session evidence, or a concrete ambiguity in the guidance, and preserve the student policy’s boundaries for assessed work.

Add observable evaluation cases for changed behavior. Updated scenarios describe what to check; record a passing result only after running the checks. See [Evaluate 42 Tutor](evals/README.md) for installation, discovery, and behavioural checks for Codex and Claude Code.

Keep generated evaluation logs, snapshots, and temporary scripts locally under `.evidence/<run-date>/`; this directory is ignored by Git. Commit evaluation definitions and concise scorecards under `evals/`, including setup details, results, and useful transcript excerpts. Scorecards should identify locally retained evidence without linking to files absent from a fresh clone. Keep reusable evaluation runners in version control rather than in `.evidence/`.
