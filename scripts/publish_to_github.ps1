# Git uses stderr for routine diagnostics on some failure paths.
# Keep native-command stderr non-terminating; every Git call below is checked via $LASTEXITCODE.
$ErrorActionPreference = "Continue"
$Owner = "itzmoksh01"
$Repository = "roll-camera-action"
$Remote = "https://github.com/$Owner/$Repository.git"

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    throw "Git is required. Install from https://git-scm.com/downloads."
}
if (-not (Test-Path "SKILL.md") -or -not (Test-Path "README.md") -or -not (Test-Path "references")) {
    throw "Run this script from the extracted roll-camera-action project root (folder containing SKILL.md, README.md and references/)."
}

if (-not (Test-Path ".git")) {
    git init
    if ($LASTEXITCODE -ne 0) { throw "git init failed." }
}

git branch -M main
if ($LASTEXITCODE -ne 0) { throw "Could not set branch to main." }

# Do not call `git remote get-url origin` until we know origin exists.
# On a fresh repository, Git writes an error for a missing remote; with
# PowerShell's native stderr handling that can interrupt the script.
$remoteNames = @(git remote)
if ($LASTEXITCODE -ne 0) { throw "Could not inspect configured Git remotes." }

if ($remoteNames -contains "origin") {
    $origin = (git remote get-url origin)
    if ($LASTEXITCODE -ne 0 -or -not $origin) {
        throw "The origin remote exists but its URL could not be read. Inspect it with: git remote -v"
    }
    if ($origin.TrimEnd('/') -ne $Remote.TrimEnd('/') -and $origin.TrimEnd('/') -ne $Remote.Replace('.git','').TrimEnd('/')) {
        throw "An unexpected origin already exists ($origin). Inspect it before changing anything."
    }
    Write-Host "Correct origin already configured: $origin"
} else {
    git remote add origin $Remote
    if ($LASTEXITCODE -ne 0) { throw "Could not add origin remote." }
    Write-Host "Added origin: $Remote"
}

# Ensure Git has an author identity before creating a commit. These settings
# are local to this project; the script does not change your global Git config.
$gitName = (git config user.name)
if (-not $gitName) {
    $gitName = Read-Host "Enter the name to show on this Git commit (for example, Abhishek Goswami)"
    if ([string]::IsNullOrWhiteSpace($gitName)) { throw "A Git commit name is required. Set it with: git config user.name `"Your Name`"" }
    git config user.name $gitName
    if ($LASTEXITCODE -ne 0) { throw "Could not save the local Git commit name." }
}
$gitEmail = (git config user.email)
if (-not $gitEmail) {
    $gitEmail = Read-Host "Enter your GitHub verified email or GitHub noreply email for this commit"
    if ([string]::IsNullOrWhiteSpace($gitEmail)) { throw "A Git commit email is required. Set it with: git config user.email `"you@example.com`"" }
    git config user.email $gitEmail
    if ($LASTEXITCODE -ne 0) { throw "Could not save the local Git commit email." }
}

$hasHead = $true
git rev-parse --verify HEAD *> $null
if ($LASTEXITCODE -ne 0) { $hasHead = $false }
if (-not $hasHead) {
    git add -A
    if ($LASTEXITCODE -ne 0) { throw "git add failed." }
    git commit -m "Initial release: Roll Camera Action v3.0.0"
    if ($LASTEXITCODE -ne 0) { throw "Initial commit failed. Configure git user.name and user.email if requested." }
} else {
    git add -A
    if ($LASTEXITCODE -ne 0) { throw "git add failed." }
    git diff --cached --quiet
    if ($LASTEXITCODE -ne 0) {
        git commit -m "Publish Roll Camera Action v3.0.0"
        if ($LASTEXITCODE -ne 0) { throw "Commit failed." }
    } else {
        Write-Host "No uncommitted changes to add."
    }
}

Write-Host "Fetching the existing GitHub main branch ..." -ForegroundColor Cyan
git fetch origin
if ($LASTEXITCODE -ne 0) { throw "Could not fetch origin/main. Check authentication and repository access." }

# The repository was created by the user before this local project was pushed.
# Merge its existing starter history safely; never overwrite it with a force push.
git pull --no-rebase --allow-unrelated-histories origin main
if ($LASTEXITCODE -ne 0) {
    throw "Remote/local histories could not be merged automatically. Resolve the reported conflicts, commit the merge, then run: git push -u origin main"
}

Write-Host "Pushing local main to $Owner/$Repository ..." -ForegroundColor Cyan
git push -u origin main
if ($LASTEXITCODE -ne 0) {
    throw "Push failed. Check GitHub authentication, branch protection, and whether the GitHub repo is truly empty. If GitHub created a README/license commit, follow the README's safe reconciliation steps rather than force-pushing."
}
Write-Host "Published successfully: https://github.com/$Owner/$Repository" -ForegroundColor Green
