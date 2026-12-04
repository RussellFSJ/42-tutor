#!/bin/sh
set -eu

runtime=codex
if [ "${1:-}" = '--claude' ]; then
    runtime=claude
    shift
fi
if [ "$#" -ne 1 ] || [ ! -d "$1" ]; then
    printf 'Usage: %s [--claude] PROJECT_DIRECTORY\n' "$0" >&2
    exit 2
fi

source_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd -P)
project_dir=$(CDPATH='' cd -- "$1" && pwd -P)
skill_parent=$project_dir/.agents
if [ "$runtime" = claude ]; then
    skill_parent=$project_dir/.claude
fi
skill_dir=$skill_parent/skills

conflict() {
    printf 'Installation conflict at %s. Review and merge it before retrying.\n' "$1" >&2
    exit 1
}

# Validate the checkout before creating anything in the learner's project.
if [ ! -f "$source_dir/templates/AGENTS.md" ]; then
    printf 'Missing student policy: %s/templates/AGENTS.md\n' "$source_dir" >&2
    exit 1
fi
for source in "$source_dir"/.agents/skills/42-*; do
    if [ ! -f "$source/SKILL.md" ]; then
        printf 'Missing tutor skill: %s/SKILL.md. Use a complete 42-tutor checkout.\n' "$source" >&2
        exit 1
    fi
done

for path in "$skill_parent" "$skill_dir"; do
    if [ -L "$path" ] || { [ -e "$path" ] && [ ! -d "$path" ]; }; then
        conflict "$path"
    fi
done

policy=$project_dir/AGENTS.md
if [ -e "$project_dir/AGENTS.override.md" ] || [ -L "$project_dir/AGENTS.override.md" ]; then
    conflict "$project_dir/AGENTS.override.md"
fi
if [ -L "$policy" ] || { [ -e "$policy" ] && [ ! -f "$policy" ]; }; then
    conflict "$policy"
fi

claude_policy=$project_dir/CLAUDE.md
if [ "$runtime" = claude ]; then
    if [ -L "$claude_policy" ] || { [ -e "$claude_policy" ] && [ ! -f "$claude_policy" ]; }; then
        conflict "$claude_policy"
    fi
fi

for source in "$source_dir"/.agents/skills/42-*; do
    target=$skill_dir/${source##*/}
    if [ -L "$target" ] || { [ -e "$target" ] && [ ! -d "$target" ]; }; then
        conflict "$target"
    fi
    if [ -d "$target" ]; then
        if [ -L "$target/SKILL.md" ] || [ ! -f "$target/SKILL.md" ] ||
            ! cmp -s "$source/SKILL.md" "$target/SKILL.md"; then
            conflict "$target"
        fi
    fi
done

mkdir -p "$skill_dir"
if [ ! -f "$policy" ]; then
    (set -C; cat "$source_dir/templates/AGENTS.md" > "$policy")
elif ! cmp -s "$source_dir/templates/AGENTS.md" "$policy"; then
    printf 'Existing policy preserved at %s. Merge the student template before tutoring.\n' "$policy"
fi
if [ "$runtime" = claude ]; then
    if [ ! -f "$claude_policy" ]; then
        (set -C; printf '@AGENTS.md\n' > "$claude_policy")
    elif ! grep -Fxq '@AGENTS.md' "$claude_policy"; then
        printf 'Existing policy preserved at %s. Add @AGENTS.md on its own line before tutoring.\n' "$claude_policy"
    fi
fi
for source in "$source_dir"/.agents/skills/42-*; do
    target=$skill_dir/${source##*/}
    if [ ! -d "$target" ]; then
        mkdir "$target"
        (set -C; cat "$source/SKILL.md" > "$target/SKILL.md")
    fi
done
printf 'Tutor skills available in %s\n' "$skill_dir"
