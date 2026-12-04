#!/bin/sh
set -eu

if [ "$#" -ne 1 ] || [ ! -d "$1" ]; then
    printf 'Usage: %s PROJECT_DIRECTORY\n' "$0" >&2
    exit 2
fi

source_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd -P)
project_dir=$(CDPATH='' cd -- "$1" && pwd -P)
skill_dir=$project_dir/.agents/skills

conflict() {
    printf 'Installation conflict at %s. Review and merge it before retrying.\n' "$1" >&2
    exit 1
}

for path in "$project_dir/.agents" "$skill_dir"; do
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
for source in "$source_dir"/.agents/skills/42-*; do
    target=$skill_dir/${source##*/}
    if [ ! -d "$target" ]; then
        mkdir "$target"
        (set -C; cat "$source/SKILL.md" > "$target/SKILL.md")
    fi
done
printf 'Tutor skills available in %s\n' "$skill_dir"
