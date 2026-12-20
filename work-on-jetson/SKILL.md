---
name: work-on-jetson
description: Work on the user's docked Jetson AGX Orin for Lightning deployment, inference benchmarks, FLIR camera and exposure timing, or Beacon illumination tests. Use for Jetson access, preflight, and results retrieval.
---

# Work on the docked Jetson

## Connect from Spitfire

- Use `ssh -o BatchMode=yes jetson hostname` for a read-only connection check. The `jetson` alias in `/home/yashturkar/.ssh/config` reaches `moog@192.168.50.167` through `ProxyJump globemaster`. The robot needs to be on the dock network. Use the same alias for `scp` and `rsync`.
- If it fails, check `ssh -o BatchMode=yes globemaster hostname` first, then distinguish a dock network timeout from an authentication or host-key error. Keep strict host-key checking enabled and agent forwarding disabled. Keep the dedicated private key on Spitfire. See the [access runbook](/home/yashturkar/Workspace/lightning/docs/JETSON_ACCESS.md) for recovery.

## Choose the right checkout and environment

| Purpose | Path |
| --- | --- |
| Lightning IL and Jetson development on Spitfire | `/home/yashturkar/Workspace/lightning` on `feat/il-joint-controls` |
| Collector checkout on the robot | `/home/moog/Workspace/clid-dataset` |
| Beacon checkout on the robot | `/home/moog/Workspace/beacon` |
| Robot run directories | `/home/moog/lightning-runs/deployment/` or `/home/moog/lightning-runs/beacon/` |
| Spitfire results mirror | `/mnt/share/local/eph/lightning/analysis/jetson/` or `/mnt/share/local/eph/lightning/analysis/beacon/` |

- Read the relevant repo guidance and harness notes for current work. Check paths, Git status, running jobs, and device ownership before using them. Preserve other agents' changes and existing robot sessions. Use a separate run directory or worktree when needed. Treat the robot's `~/Workspace/lightning-jetson-policy` as a separate checkout and verify its state before changing branches. Keep commit and push approvals separate.
- For TensorRT and ROS 2, use the Jetson's existing system Python and installed overlays. In Bash, source `/opt/ros/humble/setup.bash`, `/home/moog/vision_ws/install/setup.bash`, and `/home/moog/ws_lightning/install/setup.bash` as needed. For standalone FLIR PySpin, use `/home/moog/.venvs/beacon-bench/bin/python`. It has NumPy 2.2.6 for PySpin 4.2.0.46. Keep the NumPy 2 environment separate from system ROS.
- For Lightning policy runs, follow the [deployment runbook](/home/yashturkar/Workspace/lightning/docs/JETSON_DEPLOYMENT.md). For optical tests, use the [Beacon bench runbook](/home/yashturkar/Workspace/lightning/tools/beacon_bench/README.md). Use their existing code and read the linked project notes for prior measurements.

## Run the requested test

- Honor the scope of the request. For hardware work, confirm docked state and check whether capture or another process owns the FLIR or `/dev/beacon`. Establish the starting state before changing settings. Keep each hardware test scoped to the requested devices and restore settings and release temporary device ownership when it ends.
- For inference qualification, verify the bundle and build the TensorRT engine on the Jetson. Check reference actions and traces, record the precision that actually ran, and measure preprocessing, inference and total latency separately. Use recorded inputs first, then distinguish passive ROS shadow inference from any test that sends commands. Check camera mode, serial and timestamp pairing before using live data. The left FLIR used by Lightning is serial `25366346`.
- When comparing timing, record the camera and control rates, power mode, sample count, percentiles, missed deadlines and whether capture was running. Keep inference time, optical settling and exposure application timing separate. Lightning's tested starting cadence is 5 Hz control with 10 FPS capture. Consult the latest measurements before reusing a latency budget.
- Run longer authorized tests in named Jetson tmux sessions with logs. Verify completion and cleanup, then mirror results to Spitfire and verify transferred artifacts. For visual results, prefer the existing viewer on Spitfire. If a dedicated viewer is needed, discover the Tailscale IPv4 with `tailscale ip -4` and keep the server in tmux. Use the Jetson dashboard on port 8504 and the Beacon benchmark viewer on 8527 when they are already serving the requested results.
- Report the headline result, relevant test conditions, a viewer link, and full artifact paths. Use `$write-worklog` when asked to save a worklog entry.
