# Personal Codex skills

One directory per personal skill. Codex manages its own system and plugin skills separately.

| Skill | Purpose |
| --- | --- |
| `$branch-status` | Map branches, worktrees, pending edits and live remote sync status. |
| `$clean-tmux` | Identify stale sessions and close only explicitly authorized ones. |
| `$fleet-ops` | Check and manage Lightning Verda fleets, costs, queues and recovery. |
| `$hallmark` | Design distinctive websites and pages with responsive layouts and visual checks. |
| `$hardware-workshop` | Build numbered CAD viewers, assembly guides, parts lists and print kits. |
| `$lightning-ui` | Build or restyle apps using Lightning Console fonts, components, themes and templates. |
| `$project-agent-harness` | Set up a repository with agent instructions, L1/L2 memory and dated handoff notes. |
| `$review-uncommitted` | Review pending changes for bugs, commit readiness and logical commit slices. |
| `$save-context` | Save decisions, lessons and a restartable handoff in the project harness. |
| `$sitrep` | Report progress, blockers and timing for running jobs and experiments. |
| `$work-on-helios` | Connect to Helios and verify storage, environments and job readiness. |
| `$work-on-jetson` | Work with the Jetson deployment, camera, timing and inference tools. |
| `$write-worklog` | Add concise dated project updates and results to the appropriate worklog. |

## Sync

Run from this checkout. Edit the repository copies directly or import personal skills
from Spitfire with `python3 sync.py capture`. Review changes including new files for
private data before committing and pushing.

On each receiving machine with GitHub access, run:

```sh
git pull --ff-only
python3 sync.py install
```

Installation copies the repository skills into `~/.codex/skills` or
`$CODEX_HOME/skills`. Restart Codex to pick up changes. Both directions preserve
unrelated directories and back up changed destinations under the Codex home’s
`skill-backups/` directory. Deletions are manual. The sync does not distribute
SSH credentials, plugins or external runtime environments.
