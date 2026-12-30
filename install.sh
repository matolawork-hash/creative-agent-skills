#!/usr/bin/env bash
set -e

ALL_SKILLS=("website-delight" "visual-flow" "carousel-reel")
TARGETS=("$HOME/.claude/skills" "$HOME/.antigravity/skills" "$HOME/.codex/skills")

if [ $# -gt 0 ]; then
    SELECTED_SKILLS=("$@")
else
    SELECTED_SKILLS=("${ALL_SKILLS[@]}")
fi

for dir in "${TARGETS[@]}"; do
    mkdir -p "$dir"
    for skill in "${SELECTED_SKILLS[@]}"; do
        if [ -d "./$skill" ]; then
            rm -rf "$dir/$skill"
            cp -r "./$skill" "$dir/$skill"
            echo "  [OK] $skill -> $dir/$skill"
        else
            echo "  [SKIP] Skill '$skill' not found."
        fi
    done
done
