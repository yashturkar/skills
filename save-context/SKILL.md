---
name: save-context
description: Save current project context, lessons, deferred decisions and a restartable handoff in the repository's existing agent harness. Use before switching worktrees, ending a long session, handing off to another agent or when explicitly asked to remember or punt something.
---

# Save a resumable handoff

Identify the project and worktree that own the work. Read its AGENTS.md, harness entry point and current memory before writing. Follow its conventions and any read-only restriction. If there is no established memory destination, offer a concise handoff in chat and ask where to persist it.

For Lightning or CLID projects with `docs/agent_harness/`, use the existing hierarchy.

- **Dated note** under `notes/YYYY-MM-DD-topic.md`. Use the host's current date. Record the objective, decisions and rationale, completed work, checks and outcomes, known issues and the next concrete action. Update a matching same-day note if appropriate. Distinguish plans, assumptions, measured facts and failed attempts.
- **L2.md** records durable decisions, lessons and deferred items with a relative link to the note. For a punt, include the open choice, context and explicit revisit trigger. Keep deferrals open until the user resolves them.
- **L1.md** is a short current handoff. Update the relevant summary and link the note. Replace superseded status without erasing historical evidence. Avoid duplicating logs across levels.

Verify facts before recording them. Where relevant include hostname, absolute worktree, branch, Git revision, staged or uncommitted scope, pushed state, stash object ID, pinned dependencies, campaign ID, config, selected checkpoint, verified absolute paths, viewer URL and exact tmux session. Mark status with a timestamp. For experiments record the split, metric units, sample counts and caveats needed to interpret results. For live jobs give a read-only inspection command before any resume instructions.

Call out holds, approvals still required, protected processes and instructions that another agent could otherwise violate. Preserve unrelated notes and concurrent edits. Exclude credentials, webhook URLs, raw chat dumps and copied datasets. Never restart jobs or create a commit as part of saving context.

Review the resulting memory diff and relative links. Reply briefly with where the handoff lives, what is pending and how to resume.
