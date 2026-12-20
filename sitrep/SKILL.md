---
name: sitrep
description: Give a concise live status report for ongoing jobs, training, evaluations, transfers, campaign queues or services. Use for "sitrep", "how is it going?", ETA, slow progress or an apparent stall. Use fleet-ops for detailed Verda accounting and recovery.
---

# Live status report

Use read-only checks. Resolve the intended job from the conversation, current project harness and latest run identifiers. When the job is clearly specified, stay on that job. Inspect the named host or the actual worker behind a local monitor. Read the applicable SSH guide first. Distinguish an unreachable worker from a stopped job.

- Check the current time and compare the last successful update, heartbeat and log or artifact timestamps. Match the campaign, sequence, model, attempt and generation. A tmux session, PID, viewer badge or W&B state alone cannot establish progress.
- Cross-check the controller or queue with the worker process tree and the latest small status file or log tail. Look for a new checkpoint, finished repeat, advancing counter or bytes transferred. If a stall is unclear, compare two short samples. Avoid unbounded logs and sensitive arguments.
- Check relevant CPU, GPU, memory, disk space, network or lock ownership only where it helps. Distinguish compute from input waits, export, retries and a deliberate pause. Never restart work, clear a hold or start duplicate jobs for a status request.
- Report progress in meaningful units. Separate planned maximum, completed attempts, successes, failures and reused evaluations. Distinguish trial scores from fresh confirmations and training accuracy from held-out results.
- Estimate remaining time from recent comparable completed units and known remaining phases. Give a range or state why timing is unavailable. Mark early-stop assumptions, setup, serial SLAM and export overhead. For concurrent workers estimate the critical path. Name the timezone for a finish time.

Lead with the current state and bottleneck. Usually give 3–5 short bullets covering progress, latest result, ETA and anything requiring attention. Include a verified viewer URL or tmux attach command when useful. Do not promise future monitoring from a snapshot.
