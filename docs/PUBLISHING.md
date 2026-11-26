# Publish Roll Camera Action to GitHub

The public repository already exists: **[`itzmoksh01/roll-camera-action`](https://github.com/itzmoksh01/roll-camera-action)**. These instructions publish the local project into that repository. They do **not** create a second repository.

## 1. Prerequisites

- Git for Windows: <https://git-scm.com/downloads>
- A GitHub authentication method for Git pushes. The simplest is Git Credential Manager, included with current Git for Windows; the first HTTPS push can open a browser sign-in.

GitHub CLI (`gh`) is optional for this workflow. It is not required to push with Git.

## 2. Recommended: one-command Windows publish

1. Download and extract `roll-camera-action-github-project.zip`.
2. Open PowerShell in the extracted `roll-camera-action` folder—the folder containing `SKILL.md`, `README.md`, and `scripts/`.
3. Run:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\publish_to_github.ps1
```

The script initializes Git if needed, sets the branch to `main`, checks the configured remote names before reading `origin`, adds the exact existing repository as `origin` when missing, prompts for a Git commit name/email only when these are not already configured locally, commits the project files, safely merges the remote starter history, and pushes `main`. It does not create a repository, does not overwrite an unexpected remote, and never force-pushes.

**Fresh-clone / first-run note:** after `git init`, there is normally no `origin` remote yet. The script handles that state by checking `git remote` first; it does not call `git remote get-url origin` until the remote is confirmed to exist.

## 3. Manual Windows PowerShell method

Use this only if you prefer not to run the script. The remote repository already exists and has a starter commit. Run from the project root:

```powershell
git init
git branch -M main
git remote add origin https://github.com/itzmoksh01/roll-camera-action.git
git add -A
git commit -m "Initial release: Roll Camera Action v3.0.0"
git fetch origin
git pull --no-rebase --allow-unrelated-histories origin main
git push -u origin main
```

If `origin` already exists, inspect it first with `git remote -v`. Continue only if it points to `https://github.com/itzmoksh01/roll-camera-action.git`; do not add it a second time or overwrite an unexpected remote.

When prompted, sign in through Git Credential Manager / your browser. If Git asks for a username and password, use a GitHub personal access token for HTTPS—not your GitHub account password. If Git asks you to configure your commit identity, set your own name and email:

```powershell
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## 4. Troubleshooting: `error: No such remote 'origin'`

This message can appear when a script runs `git remote get-url origin` immediately after `git init`. It simply means the local repository does not have a remote configured yet. It is not a reason to delete `.git` or start over.

Use the corrected `scripts/publish_to_github.ps1` from this release. It checks `git remote` first and adds `origin` when it is absent. If you already ran `git init`, leave the `.git` folder in place and rerun the corrected script.

## 5. If the history merge reports conflicts

The publishing script fetches the existing `main` branch and merges it without force-pushing. If Git reports a merge conflict, inspect it with:

```powershell
git status
git log --oneline --graph --decorate --all
```

Resolve the conflict markers in the listed files, then complete the merge:

```powershell
git add -A
git commit -m "Merge GitHub starter history with Roll Camera Action"
git push -u origin main
```

Do not use `git push --force`. If you cannot tell which side to keep, stop and share the output of `git status` before proceeding.

## 6. Verify publication

Open <https://github.com/itzmoksh01/roll-camera-action>. Confirm the README banner renders, `SKILL.md`, `references/`, `templates/`, `examples/`, `evals/`, `scripts/`, `LICENSE`, and `.github/workflows/` are present, and the default branch is `main`.

The `Validate project` workflow should run on the first push. Check the **Actions** tab for its result. A successful local test is not a substitute for checking the hosted workflow.

## 7. Create the first versioned release

After the initial push and after the GitHub Actions validation workflow passes:

```powershell
git tag v3.0.0
git push origin v3.0.0
```

The `Publish skill bundle` workflow builds `dist/roll-camera-action-skill-v3.0.0.zip` and attaches it to the GitHub Release.

## 8. Install the published skill

```bash
npx skills add itzmoksh01/roll-camera-action --all -g -y
```

For an individual agent, use the canonical skill identifier `roll-camera-action`:

```bash
npx skills add itzmoksh01/roll-camera-action --skill roll-camera-action -g -a claude-code -y
npx skills add itzmoksh01/roll-camera-action --skill roll-camera-action -g -a codex -y
```

Check the Skills CLI documentation for current runtime requirements and supported agent targets: <https://github.com/vercel-labs/skills>.

## Public repository safety

Review all files before publishing. Do not include private client media, credentials, API keys, personal data, or copyrighted content without permission. The provided publishing script does not force-push and stops when it detects an unexpected remote.
