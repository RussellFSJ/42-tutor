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

From `workspace/42-tutor`, run the installer for the project you want to use:

```sh
# Codex
sh install.sh ../libft

# Claude Code
sh install.sh --claude ../libft
```

You can also pass an absolute project path. Run both commands if you use both tools in the same project.

The installer resolves its source files relative to `install.sh`, so you can run it from any directory:

```sh
sh /path/to/42-tutor/install.sh "/path/to/my project"
sh /path/to/42-tutor/install.sh --claude "/path/to/my project"
```

The project directory must already exist. Installation copies the skills and student policy into that project without requiring `42-devbox` or creating links back to this checkout. The installed files continue to work if you move the project or remove the tutor checkout. To update them, rerun the installer from an updated checkout; identical skills are preserved and changed skills are reported as conflicts for you to review and merge.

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

Keep this checkout in the devbox workspace and install into your learner project using the commands above. Follow the [42-devbox README](https://github.com/RussellFSJ/42-devbox#use-42-tutor) to configure and start the Codex or Claude Code container. For a custom checkout location, set `TUTOR_DIR` as described there.

Inside the container, launch your tool from the installed project:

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
