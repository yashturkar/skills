---
name: clean-tmux
description: Audit tmux sessions, identify stale shells and completed jobs, and close only explicitly authorized sessions after checking for active services, child processes and other users. Use for tmux cleanup and session sanitation.
---

# Clean tmux safely

Start with an inventory on the requested machine and socket. Default to the current user's local tmux server. A missing server is a valid empty result. Never start one just to inspect it.

- Use `tmux list-sessions` and `tmux list-panes -a` with formats that show session IDs and names, attachments, window and pane IDs, pane PID, current command, working directory, active state and dead status. Inspect every window, including hidden panes and linked windows. Check which sessions share them.
- For candidates, inspect descendants and process groups, background jobs, open listeners and a small pane tail when needed. Redact credentials, commands containing secrets and unrelated private output. A detached session, old activity timestamp or shell prompt alone is insufficient evidence.
- Keep attached sessions, the current session, editors with possible unsaved work, active or held jobs, services, tunnels, viewers, syncs, queues, monitors, shared data servers and explicitly protected sessions. Treat failed jobs with unique unsaved evidence and ambiguous ownership as review items. A dead pane or an unused shell with a verified completed job, durable logs and no remaining work is a good candidate.

Present short groups of **Keep**, **Safe to close** and **Unclear**, with one reason per candidate. If the user only asked for a list, stop there. For broad cleanup, get approval for the candidate list. Honor clear previous approval for that exact list or explicitly named targets.

Before closing, recheck server identity, session ID, name, attached clients and pane processes. Skip anything that changed or acquired work. Prefer graceful service shutdown for any explicitly authorized live service. For an approved idle session use `tmux kill-session -t "$session_id"` with the literal stable ID including its dollar sign. Avoid fuzzy names, kill-server, bulk process kills and wildcard deletion. List survivors, confirm protected services still run, and report what closed or was skipped. Do not remove logs or data.
