# 42 Tutor

42 Tutor uses Codex or Claude Code to help 42 Singapore learners interpret subjects, reason through problems, and practice explaining their work to peers. Learners write their assessed implementations.

## Disclaimer

42 Tutor supports the 42 model of project-based learning and peer evaluation. Use it to interpret requirements, form and test hypotheses, ask for hints, and practice explaining your decisions to peers. Bring your own attempt and do the assessed work yourself. You are responsible for writing, testing, and defending what you submit. Use the subject and evaluation rubric to check project requirements, and discuss your reasoning with your peers.

## Workspace layout

Pair 42 Tutor with `42-devbox` for a complete 42 project setup. `42-devbox` provides a Docker-based environment with GCC, Clang, GDB, Valgrind, and Norminette, plus optional Codex and Claude Code containers. 42 Tutor adds the project policy and skills so you can build, debug, and get guided feedback in the same workspace. [42-devbox on GitHub](https://github.com/RussellFSJ/42-devbox)

Keep the tutor checkout alongside your learner projects. If you use `42-devbox`, keep its checkout in the same workspace. This example installs the tutor into `libft`.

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

From `workspace/42-tutor`, run the installer for the project you want to use:

```sh
# Codex
sh install.sh ../libft

# Claude Code
sh install.sh --claude ../libft
```

You can also pass an absolute project path. Run both commands if you use both tools in the same project.

After a fresh Codex installation, the `libft` project contains:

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
├── AGENTS.md          # Copied from 42-tutor/templates/AGENTS.md
├── Makefile
├── libft.h
└── ft_strlen.c
```

Claude Code mode puts the same eight skill folders in `.claude/skills/` and adds a project `CLAUDE.md` that imports the shared `AGENTS.md`:

```text
libft/
├── .claude/
│   └── skills/        # The same eight skill folders shown above
├── AGENTS.md          # Shared student policy
├── CLAUDE.md          # Contains @AGENTS.md
├── Makefile
├── libft.h
└── ft_strlen.c
```

If you already have an `AGENTS.md`, merge [the student policy](templates/AGENTS.md) into it before tutoring. If the installer reports an `AGENTS.override.md` conflict, review the override with your team. Codex gives it priority in the same directory. The installer also reports conflicting skill files so you can integrate updates without losing local changes.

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

Install into the host project first. `42-devbox` mounts the workspace at `/workspace` by default, so both containers can see the tutor files installed in `/workspace/libft`. If you set `WORKSPACE_DIR`, point it at the host directory that contains your projects.

From `workspace/42-tutor`, move into the `42-devbox` checkout and launch your tool in the mounted project:

```sh
cd ../42-devbox
mkdir -p -m 700 .devbox-data
docker compose run --rm --build --workdir /workspace/libft 42-codex codex
# Or launch Claude Code instead
docker compose run --rm --build --workdir /workspace/libft 42-claude claude
```

For a standalone build from the `42-devbox` directory:

```sh
docker compose run --rm --build -T --workdir /workspace/libft 42-dev make
```

### Use the tutor skills

In Codex, use `/skills` or type `$` to select a skill. In Claude Code, use a slash command such as `/42-guided-debugging`. You can also describe what you need and let either tool select a skill. Supply your subject PDF and rubric paths or paste the relevant excerpts.

> $42-guided-debugging My program hangs on empty input. Help me work out which condition to inspect.

## Develop and verify

Edit the shared workflows under `.agents/skills/` in the tutor checkout. Use the checks below to verify that each tool loads the project policy and discovers the installed skills.

[Codex project instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [Codex skills](https://learn.chatgpt.com/docs/build-skills) · [Claude Code project instructions](https://code.claude.com/docs/en/memory) · [Claude Code skills](https://code.claude.com/docs/en/skills)

### Check installation and discovery

1. Install into a disposable learner project outside the tutor checkout, preferably with a space in its path. Include a learner-written example and sample subject and rubric excerpts.
2. Run the installer twice. Both runs should succeed and the second should preserve file contents.
3. Launch the tool from the project root. Check the Codex `/skills` picker or the Claude Code slash menu for all eight `42-` skills. Ask the tool to summarize its project instructions and confirm they include the assessed-work boundary.
4. Add an unrelated instruction to the project’s `AGENTS.md` and reinstall. Verify that the instruction survives and the installer gives merge guidance.
5. Edit one installed `SKILL.md` and reinstall. Verify that the installer reports a conflict and preserves your edit. Restore the original skill before checking activation.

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
