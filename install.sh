#!/usr/bin/env bash
# terse — install script
#
# Installs terse as a Claude Code skill into your personal skills directory.
# Requires: git, bash, and a ~/.claude/skills directory writable by you.
#
# Usage:
#   bash <(curl -sL https://raw.githubusercontent.com/Dragoon0x/terse/main/install.sh)
#
# Or locally after cloning:
#   bash install.sh
#
# Disclaimer: this is experimental, educational software. Do your own research.
# See DISCLAIMER.md in the repo before using in any real workflow.

set -euo pipefail

REPO_URL="${TERSE_REPO:-https://github.com/Dragoon0x/terse}"
TARGET_DIR="${TERSE_TARGET:-$HOME/.claude/skills/terse}"
BRANCH="${TERSE_BRANCH:-main}"

printf '\n\033[1mterse installer\033[0m\n'
printf '  source: %s (branch: %s)\n' "$REPO_URL" "$BRANCH"
printf '  target: %s\n\n' "$TARGET_DIR"

printf '\033[33mDISCLAIMER:\033[0m terse is released for educational and experimental purposes only.\n'
printf 'No warranty. Not professional advice. Not affiliated with Anthropic.\n'
printf 'Read DISCLAIMER.md after install. Do your own research before use.\n\n'

if [ -z "${TERSE_YES:-}" ]; then
  printf 'Continue? [y/N] '
  read -r REPLY
  case "$REPLY" in
    [Yy]*) ;;
    *) printf 'aborted.\n'; exit 1;;
  esac
fi

# Check git is available
if ! command -v git >/dev/null 2>&1; then
  printf 'error: git not found. Install git first.\n' >&2
  exit 2
fi

# Ensure parent directory exists
mkdir -p "$(dirname "$TARGET_DIR")"

# Clone or update
if [ -d "$TARGET_DIR/.git" ]; then
  printf 'terse already installed — updating…\n'
  git -C "$TARGET_DIR" fetch --depth=1 origin "$BRANCH"
  git -C "$TARGET_DIR" reset --hard "origin/$BRANCH"
elif [ -e "$TARGET_DIR" ]; then
  printf 'error: %s exists and is not a terse checkout. Please remove it or pick a different target.\n' "$TARGET_DIR" >&2
  exit 3
else
  git clone --depth=1 --branch "$BRANCH" "$REPO_URL" "$TARGET_DIR"
fi

# Make sure scripts are executable
chmod +x "$TARGET_DIR/bin/terse" 2>/dev/null || true
chmod +x "$TARGET_DIR/scripts/"*.py 2>/dev/null || true
chmod +x "$TARGET_DIR/benchmarks/"*.py 2>/dev/null || true

printf '\n\033[32minstalled.\033[0m\n'
printf '  skill location: %s\n' "$TARGET_DIR"
printf '  try it:         claude, then say "be terse" or "caveman mode"\n'
printf '  cli preview:    python %s/bin/terse "your text here" --diff\n' "$TARGET_DIR"
printf '  disclaimer:     %s/DISCLAIMER.md\n\n' "$TARGET_DIR"
