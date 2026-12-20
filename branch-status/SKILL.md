---
name: branch-status
description: Show recent Git branches, how they relate, which commits are pushed or local, and where pending work lives. Use for branch structure, worktree inventories, sync status, or branch consolidation planning across one or more repositories.
---

# Branch status

Give a compact, read-only Git map in chat. Use the requested repositories and hosts, otherwise the current repository on this host. Resolve names from context and group linked worktrees by their common Git directory. Follow local access guidance. Do not fetch, switch, stage, merge, push, delete branches or change worktrees for a status report.

## Verify the map

- Identify the host, repository root, current branch and default branch. Inspect `git worktree list --porcelain` and `git for-each-ref --sort=-committerdate --format='%(refname:short) %(objectname:short) %(committerdate:short) %(upstream:short) %(upstream:track) %(subject)' refs/heads`. Include checked-out branches, recent feature lines and relevant bases. Summarize old detached worktrees separately.
- In each relevant checkout run `git --no-optional-locks -C <path> status --short --branch --untracked-files=all`. Distinguish staged, unstaged and untracked files, counting each path once. Flag conflicts, inaccessible paths and detached HEADs. Never infer cleanliness from a different worktree. Use commit subjects, diffs and project notes to explain branch purposes.
- Verify likely relationships with `git merge-base --is-ancestor A B` and `git rev-list --left-right --count A...B`. A zero left count means B contains A. Two zeros mean same tip. For divergence show the common commit and both sides’ unique counts. Use a compact ancestry sketch, not a claim about historical branch creation. Never infer ancestry from names or dates. Show aliases at the same tip separately from shared uncommitted work.
- Check the actual tracking remote and branch, falling back to the same name on origin when untracked. Use a bounded noninteractive `git ls-remote --symref <remote> HEAD 'refs/heads/*'` to verify live tips. Never print credentials. Compare local against the live SHA if available locally. Left count is ahead, right count is behind. If a live object is missing, report differing tips and unknown counts. Label cached-only information when offline. Missing upstream alone does not establish local-only status. Distinguish a branch name absent on the remote from commits already published via another branch.

## Report format

Use one numbered section per repository. Keep the tree and table together. Match this illustrative layout using real names, counts and commits.

### 1. Project name

```text
main
└── feature/base
    ├── experiment/model
    └── feature/deploy  ← current
```

| Branch | Purpose | Tip | Git status |
|---|---|---|---|
| main | Stable release | abc1234 | 🟢 Synced |
| feature/base | Shared runtime | def5678 | 🟡 Ahead 2 |
| experiment/model | Training | eab1234 | 🟠 Behind 1 · 3 modified, 2 untracked |
| feature/deploy | Device installation | fed4321 | ⚪ Local only · clean |

**Active worktrees**

| Absolute directory | Branch | Pending work |
|---|---|---|
| /absolute/path | feature/deploy | Clean |

Use 🔴 for conflicts, 🟠 for divergence or pending edits, and explicit text for unverified status. Show both sync and worktree state when they differ. Name the host and remote used for verification. Call out the most important integration gap, especially changes present only in a working tree.

Finish with a short **Recommendation** when useful. Identify fast-forward opportunities, dependencies, or potentially redundant branches with evidence. Preserve unique work and distinguish a local merge from a push. Keep the recommendation advisory.
