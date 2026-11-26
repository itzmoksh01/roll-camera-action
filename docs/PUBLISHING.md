# Publish Roll Camera Action to GitHub

The public repository already exists: **[itzmoksh01/roll-camera-action](https://github.com/itzmoksh01/roll-camera-action)**. These steps update that repository; they do not create another one.

## 1. Prerequisites

- [Git for Windows](https://git-scm.com/downloads).
- Recommended: [GitHub CLI](https://cli.github.com/) for deterministic account selection. Git Credential Manager also works, but it can retain credentials for a different GitHub account.

Authenticate once as the repository owner:

```powershell
gh auth login --hostname github.com --git-protocol https --web
gh auth status --hostname github.com
gh auth setup-git --hostname github.com
```

The account shown by `gh auth status` must be `itzmoksh01`. Git push authentication and commit authorship are separate: before making a new commit, inspect the local author identity and make sure its email belongs to `itzmoksh01` (GitHub Settings → Emails shows the verified and `noreply` addresses). For this repository only, set it with:

```powershell
git config user.name "Abhishek Goswami"
git config user.email "YOUR_ITZMOKSH01_VERIFIED_OR_NOREPLY_EMAIL"
```

Replace the email placeholder with the exact address shown in that account's GitHub email settings. A commit email associated with another GitHub account can make the commit appear under that account even when the push itself is authenticated as `itzmoksh01`. GitHub documents that commit attribution is based on the email stored in the Git commit.

## 2. Recommended: Windows publisher script

1. Extract the project package into a folder named `roll-camera-action`.
2. Open PowerShell in that folder—the one containing `SKILL.md`, `README.md`, and `scripts/`.
3. Run:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\publish_to_github.ps1
```

The script checks the project root, initializes Git only when needed, sets `main`, adds `origin` only when absent, refuses an unexpected remote, checks the GitHub CLI account when available, commits changes, fetches the remote, merges `main` without opening an editor, and pushes. It never creates another repository or force-pushes.

## 3. Manual update method (existing local checkout)

Run from your existing `roll-camera-action` folder:

```powershell
git status
git add -A
git commit -m "docs: update Roll Camera Action"
git pull --no-rebase --no-edit origin main
git push -u origin main
```

If `git commit` reports there is nothing to commit, continue with the pull and push commands. If `git pull` reports a conflict, stop and inspect `git status`; resolve the conflict before committing the merge. Do not force-push.

## 4. Manual first-push method (new local checkout)

Use only when the extracted folder has no `.git` directory yet:

```powershell
git init
git branch -M main
git remote add origin https://github.com/itzmoksh01/roll-camera-action.git
git add -A
git commit -m "Initial release: Roll Camera Action v3.0.2"
git fetch origin
git pull --no-rebase --no-edit --allow-unrelated-histories origin main
git push -u origin main
```

If `origin` already exists, inspect it with `git remote -v`; do not add it twice or overwrite an unexpected URL. If Git asks for a username/password, do not enter your GitHub account password. Authenticate with Git Credential Manager or GitHub CLI and use a supported HTTPS token flow.

## 5. Troubleshooting

### `fatal: not a git repository`

Change into the project root first:

```powershell
cd "$HOME\Downloads\roll-camera-action"
```

### `Permission denied` / HTTP 403

Check the account used for Git operations:

```powershell
gh auth status --hostname github.com
gh auth setup-git --hostname github.com
git remote -v
```

If GitHub CLI shows the wrong user, switch or re-authenticate as `itzmoksh01` before pushing. Do not paste a personal access token into chat or commit it to the repository.

### `No such remote 'origin'`

The local repository has no remote yet. The publisher script detects that state and adds the correct `origin`. Do not delete `.git`.

### Merge conflict

Inspect first:

```powershell
git status
git log --oneline --graph --decorate --all
```

Resolve only the files Git lists, then:

```powershell
git add -A
git commit -m "Merge GitHub main with local project"
git push -u origin main
```

If you are unsure which content to keep, stop and review the conflict before continuing.

## 6. Verify publication

Open <https://github.com/itzmoksh01/roll-camera-action>. Confirm the README hero and Director's Console render and that `SKILL.md`, `references/`, `templates/`, `examples/`, `evals/`, `scripts/`, `assets/`, `LICENSE`, and `.github/workflows/` are present. Check the **Actions** tab for the `Validate skill` workflow.

## 7. Create the v3.0.2 release

After the v3.0.2 commit is pushed and the validation workflow passes:

```powershell
git tag v3.0.2
git push origin v3.0.2
```

The release workflow reruns validation, builds `dist/roll-camera-action-skill-v3.0.2.zip`, and attaches it to the GitHub Release.

## 8. Install the published skill

The Skills CLI currently documents Node.js 22.20+:

```bash
npx skills add itzmoksh01/roll-camera-action --all -g -y
```

For a specific agent:

```bash
npx skills add itzmoksh01/roll-camera-action --skill roll-camera-action -g -a claude-code -y
npx skills add itzmoksh01/roll-camera-action --skill roll-camera-action -g -a codex -y
```

Check the [Skills CLI documentation](https://github.com/vercel-labs/skills) for current runtime requirements and agent identifiers.

## Public repository safety

Review files before every push. Do not include private client media, credentials, API keys, personal data, or copyrighted content without permission. The publishing helpers do not force-push.
