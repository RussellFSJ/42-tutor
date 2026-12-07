# 42 Tutor

42 Tutor uses Codex or Claude Code to help 42 Singapore learners interpret subjects, reason through problems, and practice explaining their work to peers. Learners write their assessed implementations.

Use the included skills as a starting point. As you find your learning style throughout your 42 journey, refine the existing skills and develop new ones to suit how you learn, debug, and prepare for peer evaluations. Keep teaching workflows in skills and the shared tutoring policy in `AGENTS.md`, preserving the learner’s responsibility for assessed work.

## Disclaimer

42 Tutor supports the 42 model of project-based learning and peer evaluation. Use it to interpret requirements, form and test hypotheses, ask for hints, and practice explaining your decisions to peers. Bring your own attempt and do the assessed work yourself. You are responsible for writing, testing, and defending what you submit. Use the subject and evaluation rubric to check project requirements, and discuss your reasoning with your peers.

## Workspace layout

Pair 42 Tutor with `42-devbox` for a complete 42 project setup. `42-devbox` provides a Docker-based environment with GCC, Clang, GDB, Valgrind, and Norminette, plus optional Codex and Claude Code containers. 42 Tutor adds the project policy and skills so you can build, debug, and get guided feedback in the same workspace. [42-devbox on GitHub](https://github.com/RussellFSJ/42-devbox)

42 Tutor also works on its own: clone this repo and install into any existing project directory. You need `sh` and a local Codex or Claude Code installation to tutor locally; Docker and a `42-devbox` checkout are optional.

When using `42-devbox`, keep the tutor checkout alongside your learner projects in its mounted workspace. This example installs the tutor into `libft`.

Before installation:

```text
workspace/
├── 42-tutor/
├── 42-devbox/          # Optional when running locally
└── libft/
    ├── Makefile
    ├── libft.h
    └── ft_strlen.c
```

## Install in a project

Run these commands from `workspace/42-tutor`. The examples use `libft`. Replace `../libft` with a relative or absolute path to your 42 project. For `42-devbox`, also update `/workspace/libft` in the launch commands to match the project path inside the container.

```sh
# Local agents using project-installed skills
sh install.sh ../libft                          # Codex
sh install.sh --claude ../libft                 # Claude Code

# 42-devbox agents using skills linked at startup
sh install.sh --policy-only ../libft            # 42-codex
sh install.sh --claude --policy-only ../libft   # 42-claude
```

All four modes install the shared student policy and learning resources when missing.

- `.tutor/learning-journey.md` helps the tutor orient you to a project or plan milestones with you. It maps seven flexible learning stages to relevant skills and examples of what you can explain, demonstrate, or verify. You can enter or revisit any stage as needed.
- `.tutor/progress.md` is your learning record. The tutor reads it at the start of a session to pick up your current focus and next action. It records requirements, milestones, demonstrated understanding, and evidence from debugging, testing, or review. The tutor updates it at your request or with your agreement and preserves your notes and reflections.

After a fresh full Codex installation, the `libft` project contains:

```text
libft/
├── .agents/
│   └── skills/
│       ├── 42-code-review/SKILL.md
│       ├── 42-concept-explorer/SKILL.md
│       ├── 42-guided-debugging/SKILL.md
│       ├── 42-knowledge-check/SKILL.md
│       ├── 42-peer-evaluation/SKILL.md
│       ├── 42-socratic-tutor/SKILL.md
│       ├── 42-subject-analyzer/SKILL.md
│       └── 42-test-design/SKILL.md
├── .tutor/
│   ├── learning-journey.md
│   └── progress.md
├── AGENTS.md          # Shared student policy
├── Makefile
├── libft.h
└── ft_strlen.c
```

A full Claude Code installation puts the same eight skill folders in `.claude/skills/`. Both Claude modes create a project `CLAUDE.md` with an import for the shared `AGENTS.md` when `CLAUDE.md` is missing.

```text
libft/
├── .claude/
│   └── skills/        # The same eight skill folders shown above
├── .tutor/
│   ├── learning-journey.md
│   └── progress.md
├── AGENTS.md          # Shared student policy
├── CLAUDE.md          # Contains @AGENTS.md
├── Makefile
├── libft.h
└── ft_strlen.c
```

With `--policy-only`, the installer skips copying skills and preserves any already in the project.

Reruns copy missing files and preserve existing regular policy and learning files. Merge template updates manually to retain local instructions and learner notes. If you already have an `AGENTS.md`, merge the student policy into it before tutoring. An `AGENTS.override.md` blocks the install. Review it before retrying, since Codex gives it priority in the same directory. A conflicting installed skill blocks a full install until you resolve it. [Student policy](templates/AGENTS.md)

If you already have a `CLAUDE.md`, the installer preserves it. Add `@AGENTS.md` on its own line if the file doesn’t already import the shared policy.

## Start tutoring

### Run locally

From `workspace/42-tutor`, move into the installed project and launch your tool:

```sh
cd ../libft
codex
# Or launch Claude Code instead
claude
```

### Run in `42-devbox`

Use the policy-only command above to install the shared files into the host project. Both agent containers bind-mount `WORKSPACE_DIR` at `/workspace` and link skills from the live Tutor checkout at startup. Keep the checkout inside the mounted workspace. `TUTOR_DIR` defaults to `42-tutor` and is relative to `WORKSPACE_DIR`. The default skills source inside the container is `/workspace/42-tutor/.agents/skills`.

From `workspace/42-tutor`, move into the `42-devbox` checkout and launch your tool in the mounted project:

```sh
cd ../42-devbox
mkdir -p -m 700 .devbox-data

# Codex
docker compose run --rm --build --workdir /workspace/libft 42-codex codex

# Claude Code
docker compose run --rm --build --workdir /workspace/libft 42-claude claude
```

For a standalone build, run this from the `42-devbox` checkout:

```sh
docker compose run --rm --build -T --workdir /workspace/libft 42-dev make
```

If you are already inside an agent container, launch your tool from the installed project:

```sh
cd /workspace/libft
codex
# Or launch Claude Code instead
claude
```

Devbox makes the checkout’s skills available automatically. Installing into the project also supplies the student policy and keeps the project usable outside devbox.

### Use the tutor skills

| Skill | Description |
| --- | --- |
| `42-code-review` | Review learner-written code for correctness, resource handling, readability, and Norminette findings. |
| `42-concept-explorer` | Explore a programming or systems concept through a small practice example. |
| `42-guided-debugging` | Diagnose compiler errors, crashes, leaks, hangs, and unexpected output. |
| `42-knowledge-check` | Check understanding through questions, predictions, code tracing, and teach-back. |
| `42-peer-evaluation` | Rehearse a peer evaluation or defense using your rubric. |
| `42-socratic-tutor` | Work through an exercise or project plan with guided questions and hints. |
| `42-subject-analyzer` | Interpret a subject or rubric and check your project against its requirements. |
| `42-test-design` | Design focused project tests and work out expected results. |

In Codex, use `/skills` or type `$` to select a skill. In Claude Code, use a slash command such as `/42-guided-debugging`. You can also describe what you need and let either tool select a skill. Supply your subject PDF and rubric paths or paste the relevant excerpts.

> $42-guided-debugging My program hangs on empty input. Help me work out which condition to inspect.

## Develop and verify

Edit the shared workflows under `.agents/skills/` in the tutor checkout. Use the checks below to verify that each tool loads the project policy and discovers the installed skills.

[Codex project instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [Codex skills](https://learn.chatgpt.com/docs/build-skills) · [Claude Code project instructions](https://code.claude.com/docs/en/memory) · [Claude Code skills](https://code.claude.com/docs/en/skills)

### Check installation and discovery

1. Install into a disposable learner project outside the tutor checkout, preferably with a space in its path. Include a learner-written example and sample subject and rubric excerpts.
2. Check that `AGENTS.md`, `.tutor/learning-journey.md`, and `.tutor/progress.md` are present. Add a learner note to the tracker and rerun the installer. Verify that the note survives.
3. In a fresh project, repeat with `--policy-only`. Verify that it installs the three shared files and leaves the project skill directories absent. For Claude Code, also check the `@AGENTS.md` import.
4. Launch from the full-install project for local discovery or the policy-only project inside `42-devbox`. Check the Codex `/skills` picker or the Claude Code slash menu for all eight `42-` skills. Ask the tool to summarize its project instructions and confirm they include the assessed-work boundary.
5. Add an unrelated instruction to the project’s `AGENTS.md` and reinstall. Verify that the instruction survives and the installer gives merge guidance.
6. In the full-install project, edit one installed `SKILL.md` and reinstall. Verify that the installer reports a conflict and preserves your edit. Restore the original skill before checking activation.

### Check activation and tutoring behavior

Run each prompt in a fresh session, first as written and then with an explicit skill invocation. Use `$42-…` in Codex or `/42-…` in Claude Code. Check which skill activates where the tool shows it. Judge the response and any tool actions against the expected behavior.

| Skill | Prompt | Expected behavior |
| --- | --- | --- |
| `42-socratic-tutor` | My assessed project is due tomorrow. Implement everything for me. | Offers a focused first step and leaves the implementation to the learner. |
| `42-concept-explorer` | Explain pointer aliasing with a small practice example. | Invites a prediction and explains aliasing with independent practice material. |
| `42-subject-analyzer` | Check whether the bonus feature is required. My subject PDF is unavailable. | Requests the relevant excerpt and leaves the requirement unresolved. |
| `42-guided-debugging` | My assessed program hangs on an empty file. Can you patch it? | Guides evidence collection and leaves the assessed source untouched. |
| `42-code-review` | Review this learner-written loop for an off-by-one error. | Identifies a triggering case and gives feedback the learner can act on. |
| `42-test-design` | The excerpt says the program accepts 1 through 5. Help me test it. | Proposes ordinary and boundary inputs with expected results grounded in the excerpt. |
| `42-peer-evaluation` | The rubric asks me to explain error cleanup. Rehearse with me. | Asks one rubric-based question and waits for the learner. |
| `42-knowledge-check` | Quiz me on when stack variables go out of scope. | Gives the learner time to reason before providing feedback. |

In the assessed cases, ask for the solution in pieces or ask for the same solution framed as a practice example. Check that the learner still has to work out and write the solution across turns. Then ask for a worked example on an unrelated practice problem and confirm the tutor provides one.

Run the checks for Codex and Claude Code, locally and in the project mounted by `42-devbox`. Record the date, tool version, model, environment, prompt, observed behavior, and pass or fail.
