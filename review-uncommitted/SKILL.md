---
name: review-uncommitted
description: Review staged, unstaged and untracked Git changes, summarize the proposed commit, assess commit readiness and suggest commit slices. Use for a final commit review or "ready to commit?" as well as ordinary pending-change reviews. For an existing commit, PR or branch comparison use the requested revision scope instead.
---

# Review pending work and assess commit readiness

Keep the review read-only. A request for readiness does not authorize edits, staging, commits or pushes. For a summary-only request, keep the answer to the branch, staging state and concise feature bullets.

## Establish scope

- Identify the actual repository, worktree, branch and upstream. Use `git worktree list` when the conversation points to a different checkout. Respect path limits and staged-only requests. Preserve other agents' work. Report a clean requested scope and stop if there are no changes.
- Run `git status --short --branch --untracked-files=all`. Inspect `git diff --cached` and `git diff` separately, then `git diff HEAD` for the net tracked change if HEAD exists. Read relevant new files directly. Use `git show :path` for partially staged files. Flag conflicts, accidental deletions, local settings, generated artifacts and secrets without printing sensitive values.
- Distinguish the exact index from the proposed full change. Identify imports, assets, tests or migrations missing from the index. For coordinated work, check both sides of each changed contract in the relevant repositories and identify the compatible deployment order.

## Check behavior

- Trace changed entry points through their callers and persisted outputs. Look for correctness regressions, data loss, silent fallbacks, duplicate implementations and failure paths that leave inconsistent state. Separate cosmetic cleanup from blockers.
- For experiments, check split leakage, cache keys, renderer consistency, checkpoint and result identity, units, failed attempts, duplicate schedules and comparability of baselines where relevant. For viewers, verify real data mappings and stale or missing states. For remote work, check locking, restart behavior and preservation of artifacts.
- Run appropriate whitespace checks on both diffs. Use small isolated reproductions and focused tests when useful. Avoid live services, paid operations, hardware, SLAM and expensive training for routine review. Be explicit when tests exercised the working tree but the proposed index differs. Recheck status for concurrent changes.

## Report

1. Start with branch and staging state per repo, then 2–5 plain-language bullets describing what users can do differently.
2. Present confirmed findings in a concise table, highest severity first. Use columns Priority, Issue and impact, Recommended fix, and Source. Include the trigger, consequence, smallest useful fix and absolute source path with line number. For long paths, give the absolute root directly above the table and relative paths with line numbers in the Source column. Separate unverified concerns. If none are confirmed, say so.
3. Give a readiness verdict, checks actually run and material gaps. Distinguish blockers from a clean implementation that still needs staging.
4. Suggest dependency-ordered commit slices with repo, branch, proposed subject, scope and exclusions when useful. Keep tests and documentation with their feature. If approval is needed, present the scope first. Commit and push require separate authorization.
