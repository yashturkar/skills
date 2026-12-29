---
name: project-agent-harness
description: Set up or extend a repository-local Codex harness based on Lightning's pattern, with AGENTS.md routing, START_HERE.md, L1 and L2 memory, and dated notes. Use when a project needs durable agent context, resumable handoffs, or this specific harness layout.
---

# Project agent harness

Create a harness agents can use from the repository alone. Use the target project's working tree, instructions, docs, and source as evidence. The Lightning checkout is unnecessary.

## Set up or extend

1. Identify the intended repository root. Inspect Git status, root agent instructions (including any active override), existing memory and notes, README, and relevant runbooks, source, and test configuration. Follow the existing instructions and project conventions. If there is already a harness with equivalent files at other paths, integrate with it in place unless the user asks to standardize the paths.
2. For the default layout, run `python3 <skill-dir>/scripts/scaffold.py <repo-root>`. It creates missing starter files and preserves files already present. If Python is unavailable, use the files in [assets](assets/) as templates. Where root instructions already exist, integrate the [startup and memory protocol](assets/AGENTS.md) into the active file. Merge with existing directions and avoid duplicate sections. Keep applicable project rules near the top or link to the canonical instructions.
3. Adapt the files to the repository:
   - **START_HERE.md** is the first-stop router. Fill the routing table with verified links to the few docs, code entry points, and checks an incoming agent will need. Link permanent runbooks, setup and code style docs, artifact or viewer indexes, and research where applicable. Keep canonical procedures and commands in their existing docs.
   - **L1.md** is a short current handoff. Seed the active task or state, constraints and holds, and the next actionable step from verified evidence. Date transient observations. Live state and permissions must be rechecked before acting.
   - **L2.md** records durable decisions, recurring constraints, and deferred work, organized by topic. Capture rationale, status, source or note links, and the condition for revisiting deferred work. Add project-specific rules only when supported by the repository or user. Record a one-off approval as scoped history in a note.
   - **notes/** holds dated investigations, changes, decisions, and handoffs. Write the bootstrap note using [the note template](assets/NOTE.md) and record what you actually inspected, created, and verified. On a rerun, update the harness and write a note only for meaningful new work.
4. Check that the active root instructions lead to START_HERE, that the new local links resolve from their containing files, and that prior instructions and memory still read correctly. In a Git repo, review status including new files and run `git diff --check`. Report the entry point and material gaps in the available project evidence.

## Apply repository rules and user preferences

Carry forward the memory protocol automatically. For workflow rules, use the target project's instructions and the user's stated preferences. Lightning's examples include separate approvals for committing and pushing, explicit pause and deferral handling, validating paths and equations, documenting machine-wide job constraints, and routing SSH-based reviews through an artifact viewer. Where relevant, record confirmed standing rules in root instructions and link their runbooks. Keep host details, live jobs, historical decisions, experiment records, and access instructions scoped to their own projects.

## Keep the harness useful

After meaningful work, write the dated note with the evidence, changes, checks, open questions, and next action. Update L2 when a durable decision or deferral changes and L1 when current state or the next action changes. Link source and artifact locations. Include verified absolute artifact or data paths when useful for the handoff and safe to store. Keep secrets and large logs out of memory.
