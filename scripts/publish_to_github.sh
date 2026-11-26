#!/usr/bin/env bash
set -euo pipefail

OWNER="itzmoksh01"
REPO="roll-camera-action"
REMOTE="https://github.com/${OWNER}/${REPO}.git"

command -v git >/dev/null 2>&1 || { echo "Git is required: https://git-scm.com/downloads" >&2; exit 1; }
[[ -f SKILL.md && -f README.md && -d references ]] || {
  echo "Run from the Roll Camera Action project root (SKILL.md and README.md must be present)." >&2; exit 1;
}

git rev-parse --is-inside-work-tree >/dev/null 2>&1 || git init
git branch -M main

if git remote get-url origin >/dev/null 2>&1; then
  CURRENT_ORIGIN="$(git remote get-url origin)"
  if [[ "${CURRENT_ORIGIN%.git}" != "${REMOTE%.git}" ]]; then
    echo "Unexpected origin '${CURRENT_ORIGIN}'. Refusing to replace it." >&2
    exit 1
  fi
else
  git remote add origin "$REMOTE"
fi

if command -v gh >/dev/null 2>&1; then
  gh auth status --hostname github.com >/dev/null 2>&1 || {
    echo "Authenticate first: gh auth login --hostname github.com --git-protocol https --web" >&2; exit 1;
  }
  GH_USER="$(gh api user --jq .login)"
  [[ "$GH_USER" == "$OWNER" ]] || {
    echo "GitHub CLI is authenticated as '${GH_USER}', not '${OWNER}'. Switch accounts before publishing." >&2; exit 1;
  }
  gh auth setup-git --hostname github.com
else
  echo "GitHub CLI not installed; Git Credential Manager must be signed in as ${OWNER}." >&2
fi

if ! git config user.name >/dev/null; then
  GH_USER="$(gh api user --jq .login 2>/dev/null || true)"
  if [[ -n "$GH_USER" ]]; then
    git config user.name "$GH_USER"
  else
    read -r -p "Git commit display name: " GIT_NAME
    [[ -n "$GIT_NAME" ]] || { echo "A commit name is required." >&2; exit 1; }
    git config user.name "$GIT_NAME"
  fi
fi
if ! git config user.email >/dev/null; then
  GH_USER="$(gh api user --jq .login 2>/dev/null || true)"
  if [[ -n "$GH_USER" ]]; then
    git config user.email "${GH_USER}@users.noreply.github.com"
  else
    read -r -p "Verified GitHub email or noreply email for this commit: " GIT_EMAIL
    [[ -n "$GIT_EMAIL" ]] || { echo "A commit email is required." >&2; exit 1; }
    git config user.email "$GIT_EMAIL"
  fi
fi

git add -A
if ! git diff --cached --quiet; then
  git commit -m "chore: publish Roll Camera Action v3.0.2"
fi

echo "Fetching ${OWNER}/${REPO} ..."
git fetch origin
if git ls-remote --exit-code --heads origin main >/dev/null 2>&1; then
  git pull --no-rebase --no-edit --allow-unrelated-histories origin main
fi

echo "Pushing main to ${OWNER}/${REPO} ..."
git push -u origin main
echo "Published: https://github.com/${OWNER}/${REPO}"
