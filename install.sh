#!/bin/sh
set -eu

runtime='Codex / Google Antigravity CLI'
install_skills=true
project_arg=

usage() {
    cat <<EOF
Usage: $0 [OPTIONS] PROJECT_DIRECTORY

The default layout supports Codex and Google Antigravity CLI.

Options:
  --claude       Install for Claude Code
  --policy-only  Install policy and learning resources without skills
  -h, --help     Show this help

Examples:
  $0 ../libft
  $0 --claude ../libft
  $0 --policy-only ../libft
  $0 --claude --policy-only ../libft
EOF
}

while [ "$#" -gt 0 ]; do
    case "$1" in
        --claude)
            runtime=claude
            ;;
        --policy-only)
            install_skills=false
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        -*)
            printf 'Unknown option: %s\n' "$1" >&2
            usage >&2
            exit 2
            ;;
        *)
            if [ -n "$project_arg" ]; then
                printf 'Only one project directory may be specified.\n' >&2
                usage >&2
                exit 2
            fi
            project_arg=$1
            ;;
    esac
    shift
done

if [ -z "$project_arg" ] || [ ! -d "$project_arg" ]; then
    usage >&2
    exit 2
fi

source_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd -P)
project_dir=$(CDPATH='' cd -- "$project_arg" && pwd -P)

tutor_dir=$project_dir/.tutor
policy=$project_dir/AGENTS.md
journey=$tutor_dir/learning-journey.md
progress=$tutor_dir/progress.md

skill_parent=$project_dir/.agents
if [ "$runtime" = claude ]; then
    skill_parent=$project_dir/.claude
fi
skill_dir=$skill_parent/skills

conflict() {
    printf 'Installation conflict at %s. Review and resolve it before retrying.\n' "$1" >&2
    exit 1
}

# Validate all required templates before modifying the project.
for template in \
    "$source_dir/tutor-templates/AGENTS.md" \
    "$source_dir/tutor-templates/learning-journey.md" \
    "$source_dir/tutor-templates/progress.md"
do
    if [ ! -f "$template" ]; then
        printf 'Missing required template: %s\n' "$template" >&2
        exit 1
    fi
done

# Validate Tutor skills for full installation.
if [ "$install_skills" = true ]; then
    skill_count=0

    for source in "$source_dir"/tutor-skills/42-*; do
        if [ ! -f "$source/SKILL.md" ]; then
            printf 'Invalid or missing skill: %s/SKILL.md\n' "$source" >&2
            printf 'Use a complete 42-tutor checkout.\n' >&2
            exit 1
        fi
        skill_count=$((skill_count + 1))
    done

    if [ "$skill_count" -eq 0 ]; then
        printf 'No 42-* Tutor skills found.\n' >&2
        exit 1
    fi
fi

# Validate metadata directory.
if [ -L "$tutor_dir" ] ||
    { [ -e "$tutor_dir" ] && [ ! -d "$tutor_dir" ]; }; then
    conflict "$tutor_dir"
fi

# Validate policy.
if [ -e "$project_dir/AGENTS.override.md" ] ||
    [ -L "$project_dir/AGENTS.override.md" ]; then
    conflict "$project_dir/AGENTS.override.md"
fi

if [ -L "$policy" ] ||
    { [ -e "$policy" ] && [ ! -f "$policy" ]; }; then
    conflict "$policy"
fi

# Validate learning resources.
for target in "$journey" "$progress"; do
    if [ -L "$target" ] ||
        { [ -e "$target" ] && [ ! -f "$target" ]; }; then
        conflict "$target"
    fi
done

# Validate Claude policy.
claude_policy=$project_dir/CLAUDE.md

if [ "$runtime" = claude ]; then
    if [ -L "$claude_policy" ] ||
        { [ -e "$claude_policy" ] && [ ! -f "$claude_policy" ]; }; then
        conflict "$claude_policy"
    fi
fi

# Validate skill installation directories.
if [ "$install_skills" = true ]; then
    for path in "$skill_parent" "$skill_dir"; do
        if [ -L "$path" ] ||
            { [ -e "$path" ] && [ ! -d "$path" ]; }; then
            conflict "$path"
        fi
    done

    for source in "$source_dir"/tutor-skills/42-*; do
        target=$skill_dir/${source##*/}

        if [ -L "$target" ] ||
            { [ -e "$target" ] && [ ! -d "$target" ]; }; then
            conflict "$target"
        fi

        if [ -d "$target" ]; then
            if [ -L "$target/SKILL.md" ] ||
                [ ! -f "$target/SKILL.md" ] ||
                ! cmp -s "$source/SKILL.md" "$target/SKILL.md"; then
                conflict "$target"
            fi
        fi
    done
fi

# All preflight checks passed. Begin installation.
mkdir -p "$tutor_dir"

publish_template() (
    temporary=$(mktemp "${2%/*}/.42-tutor.XXXXXXXX")
    trap 'rm -f "$temporary"' 0
    trap 'exit 1' HUP INT TERM

    cat "$1" > "$temporary"
    chmod =rw "$temporary"
    # Publish the complete file without replacing an existing destination.
    link "$temporary" "$2"
)

install_if_missing() {
    source=$1
    target=$2
    description=$3

    if [ ! -e "$target" ]; then
        publish_template "$source" "$target"
        printf 'Installed: %s\n' "$description"
    elif cmp -s "$source" "$target"; then
        printf 'Already up to date: %s\n' "$description"
    else
        printf 'Preserved existing %s: %s\n' "$description" "$target"
        printf 'Review and merge changes manually if needed.\n'
    fi
}

install_if_missing \
    "$source_dir/tutor-templates/AGENTS.md" \
    "$policy" \
    "student policy"

install_if_missing \
    "$source_dir/tutor-templates/learning-journey.md" \
    "$journey" \
    "learning journey"

install_if_missing \
    "$source_dir/tutor-templates/progress.md" \
    "$progress" \
    "learning progress tracker"

# Install Claude Code policy import.
if [ "$runtime" = claude ]; then
    if [ ! -f "$claude_policy" ]; then
        (set -C; printf '@AGENTS.md\n' > "$claude_policy")
        printf 'Installed: Claude policy import\n'
    elif grep -Fxq '@AGENTS.md' "$claude_policy"; then
        printf 'Claude policy import already present.\n'
    else
        printf 'Existing CLAUDE.md preserved.\n'
        printf 'Add @AGENTS.md on its own line to include student policy.\n'
    fi
fi

# Install skills only for full installation.
if [ "$install_skills" = true ]; then
    mkdir -p "$skill_dir"

    for source in "$source_dir"/tutor-skills/42-*; do
        target=$skill_dir/${source##*/}

        if [ ! -d "$target" ]; then
            mkdir "$target"
            (set -C; cat "$source/SKILL.md" > "$target/SKILL.md")
            printf 'Installed skill: %s\n' "${source##*/}"
        else
            printf 'Preserved existing skill: %s\n' "${source##*/}"
        fi
    done

    printf '\nTutor skills available in %s\n' "$skill_dir"
else
    printf '\nPolicy-only installation; skills were not copied.\n'
fi

printf '\n42 Tutor installation completed.\n'
printf 'Project: %s\n' "$project_dir"
printf 'Runtime: %s\n' "$runtime"
