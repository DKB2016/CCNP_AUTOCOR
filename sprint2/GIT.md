# Git practical: objectives 2.1.a–e
Prerequisites: Bash, Git 2.28+, disposable filesystem. From repo root run bash sprint2/git_lab.sh. It creates and deletes a temporary repository; no remote is used. Expected final line: PASS: merge, squash, cherry-pick, revert, reset and checkout. This is expected, not captured evidence.

## Guided manual exercise
Create a separate temporary directory, git init -b main, configure local user.name/email, commit intent.yml containing vlan: 10. Create feature with git checkout -b feature; change VLAN to 20 and commit. Checkout main, change VLAN to 30 and commit. Merge feature. Inspect git status and git ls-files -u. Conflict markers represent competing edits; choose VLAN 40, remove markers, git add and commit. Inspect git log --graph --oneline --all. A normal merge commit has two parents. Repeat on a new branch with a new file and git merge --squash: staged changes but no merge parent. Commit explicitly.

Cherry-pick copies the patch of a selected commit onto the current branch, typically creating a new commit ID. Revert creates an inverse commit and preserves published history. Reset --soft moves HEAD while retaining index/worktree; --mixed also resets index; --hard resets all three and can destroy local work. Checkout -- file restores worktree from index; checkout commit detaches HEAD. Never practice destructive commands in the real project.

## Independent challenge
On a fresh disposable repo, create baseline, then two commits A and B adding distinct files. Create a branch from baseline, cherry-pick B only, verify A absent and B present. Revert B and verify both absent. Create a new change, commit, reset --soft HEAD~1, verify staged change, then reset --mixed HEAD and verify unstaged change. Solution: git checkout -b challenge BASE_SHA; git cherry-pick B_SHA; git revert --no-edit HEAD; git add FILE; git commit -m temporary; git reset --soft HEAD~1; git diff --cached; git reset --mixed HEAD; git diff. Replace placeholders with actual SHAs and tracked filename.

## Break/fix
During conflict, inspect index stages with git ls-files -u. Abort with git merge --abort if abandoning the operation. During cherry-pick use git cherry-pick --abort or resolve, stage and --continue. If detached HEAD contains useful commits, create a branch before switching away.

## Acceptance
Explain HEAD/index/worktree, demonstrate both merge styles, distinguish reset from revert, and reproduce cherry-pick without notes. Save redacted terminal output and git graph outside the temporary directory. Delete only the disposable directory. Live GitLab is not needed for this exercise.
