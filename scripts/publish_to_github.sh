#!/usr/bin/env bash
set -euo pipefail

OWNER="${1:-itzmoksh01}"
REPO="${2:-roll-camera-action}"
FULL_NAME="${OWNER}/${REPO}"
DESCRIPTION="Roll Camera Action: an adaptive, model-explicit AI visual production director skill for image, video, motion graphics, and hybrid workflows."

if ! command -v gh >/dev/null 2>&1; then
  echo "GitHub CLI (gh) is required. Install it from https://cli.github.com/ and run: gh auth login" >&2
  exit 1
fi
if ! command -v git >/dev/null 2>&1; then
  echo "Git is required. Install it from https://git-scm.com/downloads." >&2
  exit 1
fi
if ! gh auth status >/dev/null 2>&1; then
  echo "Authenticate GitHub CLI first: gh auth login" >&2
  exit 1
fi

# Do not publish from a parent folder accidentally.
if [[ ! -f "SKILL.md" || ! -f "README.md" || ! -d "references" ]]; then
  echo "Run this script from the repository root (the folder containing SKILL.md and README.md)." >&2
  exit 1
fi

if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Using existing Git repository."
else
  git init
fi
git branch -M main

if git remote get-url origin >/dev/null 2>&1; then
  echo "An 'origin' remote already exists:"
  git remote get-url origin
  echo "Refusing to replace it. Inspect the remote and push manually if appropriate." >&2
  exit 1
fi

if ! git config user.name >/dev/null; then
  GH_LOGIN="$(gh api user --jq .login)"
  git config user.name "${GH_LOGIN}"
fi
if ! git config user.email >/dev/null; then
  GH_LOGIN="$(gh api user --jq .login)"
  git config user.email "${GH_LOGIN}@users.noreply.github.com"
fi

if ! git rev-parse --verify HEAD >/dev/null 2>&1; then
  git add -A
  git commit -m "Initial public release: Roll Camera Action v3.0.0"
fi

echo "This will publish the current repository contents publicly as ${FULL_NAME}."
echo "Review all files first. Do not continue if the folder contains private or unauthorized assets."
read -r -p "Create the PUBLIC GitHub repository and push main? [y/N] " CONFIRM
case "${CONFIRM}" in
  y|Y|yes|YES) ;;
  *) echo "Cancelled."; exit 0 ;;
esac

gh repo create "${FULL_NAME}" \
  --public \
  --source=. \
  --remote=origin \
  --push \
  --description="${DESCRIPTION}"

echo
echo "Published: https://github.com/${FULL_NAME}"
