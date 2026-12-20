---
name: work-on-helios
description: Use for any project on Helios, including remote development, environment setup, data transfers, storage checks, CPU or GPU jobs, monitoring and troubleshooting over SSH from Spitfire.
---

# Work on Helios

From Spitfire use `ssh -o BatchMode=yes helios` for `yashturkar@100.125.116.35`. The alias in `/home/yashturkar/.ssh/config` selects the dedicated key. Use the same alias with rsync. Keep strict host checking enabled and the private key on Spitfire.

## Storage and environments

- Keep source checkouts under lowercase `/home/yashturkar/workspace`.
- Keep **all project data** under `/home/yashturkar/data`, including datasets, downloads, assets, logs, checkpoints, exports, scratch and large caches. Follow the project's existing layout or use a project-specific subdirectory. If a tool requires a path inside the checkout, link that location to the data tree after checking for existing contents.
- Both directories are symlinks into `/mnt/share/local-1/yashturkar/`. Before transfers and writes, verify the mount, resolved destination and free space. Stop data writes if the drive is unavailable.
- Use explicit remote working directories and quote commands to prevent local expansion. Noninteractive SSH may omit Conda from PATH. Use `/home/yashturkar/miniconda3/bin/conda` or the environment's absolute Python path.

## Check and run

- From Spitfire, run `/home/yashturkar/.codex/skills/work-on-helios/scripts/preflight.sh` for a read-only host and storage check. Add `--gpu` for NVIDIA diagnostics. Exit 2 indicates a host or storage mismatch, 3 indicates a failed GPU check, and 255 indicates SSH failure.
- Inspect the target checkout's instructions, Git state, dependencies and running jobs. For GPU work, check PCI addresses, free memory and active users before selecting a device. Verify the device the application actually uses. Reboots and system driver changes require explicit authorization.
- Use a durable remote session for long jobs, with logs under the data root. Report full paths and identify the host. For requested viewers, discover the serving host's Tailscale IPv4 and provide a plain-text URL.
- For SPEAR sequence collection, also read [the collection notes](references/spear.md).
