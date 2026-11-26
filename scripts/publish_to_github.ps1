# Publish this project to the already-existing public GitHub repository.
$ErrorActionPreference = "Continue"
$Owner = "itzmoksh01"
$Repository = "roll-camera-action"
$Remote = "https://github.com/$Owner/$Repository.git"

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    throw "Git is required. Install from https://git-scm.com/downloads."
}
if (-not (Test-Path "SKILL.md") -or -not (Test-Path "README.md") -or -not (Test-Path "references")) {
    throw "Run this script from the project root (the folder containing SKILL.md, README.md and references/)."
}

if (-not (Test-Path ".git")) {
    git init
    if ($LASTEXITCODE -ne 0) { throw "git init failed." }
}
git branch -M main
if ($LASTEXITCODE -ne 0) { throw "Could not set branch to main." }

$remoteNames = @(git remote)
if ($LASTEXITCODE -ne 0) { throw "Could not inspect configured Git remotes." }
if ($remoteNames -contains "origin") {
    $origin = (git remote get-url origin)
    if ($LASTEXITCODE -ne 0 -or -not $origin) { throw "Could not read origin. Inspect with: git remote -v" }
    $normalized = $origin.TrimEnd('/').Replace('.git','')
    $expected = $Remote.TrimEnd('/').Replace('.git','')
    if ($normalized -ne $expected) { throw "Unexpected origin '$origin'. Refusing to overwrite it." }
} else {
    git remote add origin $Remote
    if ($LASTEXITCODE -ne 0) { throw "Could not add origin remote." }
}

# Prefer GitHub CLI when installed so the publishing account can be verified
# before a public push. Otherwise Git Credential Manager must be signed in as $Owner.
if (Get-Command gh -ErrorAction SilentlyContinue) {
    gh auth status --hostname github.com *> $null
    if ($LASTEXITCODE -ne 0) {
        throw "GitHub CLI is not authenticated. Run: gh auth login --hostname github.com --git-protocol https --web"
    }
    $ghUser = (gh api user --jq .login).Trim()
    if ($LASTEXITCODE -ne 0 -or $ghUser -ne $Owner) {
        throw "GitHub CLI is authenticated as '$ghUser', not '$Owner'. Run 'gh auth switch --hostname github.com --user $Owner' or log in as the repository owner."
    }
    gh auth setup-git --hostname github.com
    if ($LASTEXITCODE -ne 0) { throw "Could not configure Git to use GitHub CLI credentials." }
} else {
    Write-Warning "GitHub CLI not found. Ensure Git Credential Manager is authenticated as $Owner before pushing."
}

$gitName = (git config user.name)
if (-not $gitName) {
    $gitName = Read-Host "Name for this Git commit (e.g. Abhishek Goswami)"
    if ([string]::IsNullOrWhiteSpace($gitName)) { throw "Git commit name is required." }
    git config user.name $gitName
    if ($LASTEXITCODE -ne 0) { throw "Could not set local Git author name." }
}
$gitEmail = (git config user.email)
if (-not $gitEmail) {
    $gitEmail = Read-Host "Verified GitHub email or GitHub noreply email for this commit"
    if ([string]::IsNullOrWhiteSpace($gitEmail)) { throw "Git commit email is required." }
    git config user.email $gitEmail
    if ($LASTEXITCODE -ne 0) { throw "Could not set local Git author email." }
}

# Do not commit generated caches or local secrets; .gitignore excludes common build/cache files.
git add -A
if ($LASTEXITCODE -ne 0) { throw "git add failed." }
git diff --cached --quiet
$stagedStatus = $LASTEXITCODE
if ($stagedStatus -gt 1) { throw "Could not inspect staged changes." }
if ($stagedStatus -eq 1) {
    git commit -m "chore: publish Roll Camera Action v3.0.2"
    if ($LASTEXITCODE -ne 0) { throw "Commit failed." }
} else {
    Write-Host "No new local changes to commit." -ForegroundColor Yellow
}

Write-Host "Fetching origin/main ..." -ForegroundColor Cyan
git fetch origin
if ($LASTEXITCODE -ne 0) { throw "Fetch failed. Check the authenticated account and repository access." }
$remoteMain = git ls-remote --heads origin refs/heads/main
if ($LASTEXITCODE -ne 0) { throw "Could not inspect origin/main." }
if ($remoteMain) {
    git pull --no-rebase --no-edit --allow-unrelated-histories origin main
    if ($LASTEXITCODE -ne 0) {
        throw "Could not merge origin/main automatically. Run 'git status', resolve conflicts, then commit the merge. Do not force-push."
    }
} else {
    Write-Host "Remote main does not exist yet; skipping merge." -ForegroundColor Yellow
}

Write-Host "Pushing to $Owner/$Repository ..." -ForegroundColor Cyan
git push -u origin main
if ($LASTEXITCODE -ne 0) {
    throw "Push failed. Confirm gh auth status shows $Owner (or Git Credential Manager uses that account) and that the account has write access."
}
Write-Host "Published successfully: https://github.com/$Owner/$Repository" -ForegroundColor Green
