#!/usr/bin/env bash
# Disposable Git exercise; never modifies the parent repository.
set -euo pipefail
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cd "$work"
git init -q -b main
git config user.name 'Lab Student'
git config user.email 'student@example.invalid'
git config commit.gpgsign false
printf 'vlan: 10\n' > intent.yml
git add intent.yml
git commit -qm baseline
base=$(git rev-parse HEAD)
git checkout -qb feature
printf 'vlan: 20\n' > intent.yml
git commit -qam feature
git checkout -q main
printf 'vlan: 30\n' > intent.yml
git commit -qam main-change
if git merge feature; then
  echo 'Expected conflict' >&2; exit 1
fi
git ls-files -u
printf 'vlan: 40\n' > intent.yml
git add intent.yml
git commit -qm resolved
test "$(git rev-list --parents -n 1 HEAD | wc -w)" -eq 3
git checkout -qb squash
printf 'description: lab\n' > description.yml
git add description.yml
git commit -qm description
git checkout -q main
git merge --squash squash
git commit -qm squash
test "$(git rev-list --parents -n 1 HEAD | wc -w)" -eq 2
git checkout -qb pick-source
printf 'enabled: true\n' > enabled.yml
git add enabled.yml
git commit -qm enable
pick=$(git rev-parse HEAD)
git checkout -q main
git cherry-pick "$pick"
git revert --no-edit HEAD
test ! -e enabled.yml
git checkout -qb reset-lab
printf 'vlan: 50\n' > intent.yml
git commit -qam temporary
git reset --soft HEAD~1
git diff --cached --exit-code && exit 1
git reset --mixed HEAD
git diff --exit-code && exit 1
git checkout -- intent.yml
git diff --exit-code
git checkout --detach "$base"
test "$(cat intent.yml)" = 'vlan: 10'
git checkout -q main
echo 'PASS: merge, squash, cherry-pick, revert, reset and checkout'
