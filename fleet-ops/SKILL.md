---
name: fleet-ops
description: Inspect and operate Lightning Verda fleets, including campaign readiness, VM assignments, costs, funding alerts, recovery, export verification and retirement. Use for distributed OIS or cloud IL campaigns. A status request is read-only.
---

# Verda fleet operations

Start with the project's harness and the current checkout's runner, configuration and runbook. Locate the controller host, project, fleet ID, config, state root and pinned software. When operating from another machine, use the authorized controller and its existing credentials. Never copy secrets, display webhook URLs or assume access to Spitfire's paths.

## Status and cost

- Match live provider inventory with the controller's resource IDs, worker assignments, attempt IDs and generations. Historical notes can describe resources that have since been deleted. Report the time of the last successful provider read. If unavailable, label cached information and leave unknowns explicit.
- For OIS check `python -m scripts.run_ois_fleet status --fleet "$fleet_root"` after confirming the CLI in this checkout. Inspect controller, worker, sync, backup and notification health, including systemd user services or tmux as applicable. Distinguish planned, allocated, bootstrapping, doing work, held, exporting, archived and retired. A live heartbeat alone does not prove forward progress.
- Report sequence-to-VM assignments, actual hardware, phase, completed versus maximum slots, recent trial WRMSE versus baselines, failures and ETA when available. Keep reused evaluations separate from native runs, and search scores separate from fresh confirmations.
- Distinguish available balance, accrued estimate, actual provider charges, forecast, approved cap, reserve and hourly burn. Include retained storage, stopped instances and unattached disks when billed. State the basis of estimates. For a fresh positive project burn rate, estimated hours to reserve = max(0, balance − reserve) / hourly burn. Other projects can shorten account runway.
- When funding is insufficient, lead with **ADD MONEY** and the verified shortfall when known. Distinguish a cap, quota, bad quote, stale balance or unavailable capacity from insufficient funds. Preserve work and continue safe diagnosis. Never override budget guards or kill work in response to a warning.

## Planning and launch

- Check `docs/VERDA_FLEETS.md`, `docs/FLEET_PREPARATION.md`, `docs/FLEET_RECOVERY.md` and `docs/FLEET_NOTIFICATIONS.md` where present. Before overnight use, look for actual VM/NFS recovery drill and cloud pilot evidence. Remind the user if pending. Offline tests alone do not qualify recovery.
- Respect the requested scope. OIS typically follows plan → prepare → fresh plan --live → run with the matching approved plan hash. Check current flags, readiness, funds, forecast plus reserve, cap, fees, quota, storage, dependencies and input availability. For IL use its own runner and protocol. Where configured, stage data and SLAM workers before acquiring the training GPU.
- Provision, resize, restart, change worker types, send notifications, resume holds or retire resources only within explicit authorization. Preserve session and machine preferences. Avoid duplicate controllers. Keep native SLAM strictly sequential on each machine.
- Verify a launch by observing assigned workers advance and the local viewer receive current data. Check configured notification delivery evidence without sending test messages. For Lightning, verify hourly summaries, prompt incident and recovery alerts, and the 12/6/3-hour funding thresholds against the active profile. At the three-hour warning, check for compact warm-restart backup after 30 minutes without a top-up if configured.

## Recovery and retirement

Identify the first failing stage and last durable output. Check automatic retry limits and outstanding operations before intervening. Distinguish transport errors from scientific failures. Preserve failed observations. Never rerun a poor result merely to improve the score. Use only the recovery protocol supported by that campaign. For IL export stalls preserve the worker and data and alert the operator unless an approved IL-specific recovery path exists.

Before authorized retirement, verify the required independent archives against manifests, including final results, schedules, weights, checkpoints and inspection data. A compact backup alone cannot establish full archival. Protect borrowed resources and retained coordinator/storage. Distinguish stopping from deletion. Reconcile provider inventory and ongoing charges after changes.

Report concise progress and cost separately, then the next action or blocker. For requested monitoring, follow the requested completion condition or clearly state the concrete limitation. Never claim that starting a timer or launching a command proves completion.
