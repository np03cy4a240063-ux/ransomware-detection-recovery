#!/usr/bin/env bash
# Creates a private GitHub repo from this folder and pushes it. Run once, on the Mac.
set -euo pipefail
cd "$(dirname "$0")/.."
command -v brew >/dev/null || { echo "Install Homebrew from https://brew.sh first"; exit 1; }
command -v gh >/dev/null || brew install gh
gh auth status >/dev/null 2>&1 || gh auth login
gh auth setup-git
[ -d .git ] || git init -b main
if ! git config user.email >/dev/null; then
  git config user.name "$(gh api user -q .login)"
  git config user.email "$(gh api user -q '"\(.id)+\(.login)@users.noreply.github.com"')"
fi
git add .
git commit -m "Initial project structure, file watcher and baseline"
gh repo create ransomware-detection-recovery --private --source . --remote origin --push
