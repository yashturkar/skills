# SPEAR on Helios

- Use `/home/yashturkar/workspace/spear` and `/home/yashturkar/workspace/VSLAM-LAB` for the two checkouts.
- Default the dataset root to `/home/yashturkar/data/clid-sim-dataset`, with `route-studio` and `sequences` beneath it. Put supporting data under `/home/yashturkar/data/spear`.
- Run the preflight with `--gpu`. Check Vulkan and confirm the selected GPU in the Unreal startup log.
- Read the checkout's AGENTS.md, harness and collection docs. Inspect the target Git state and source revision. Audit Spitfire defaults, especially uppercase Workspace paths, /mnt/share/local/eph, rig, Unreal editor, launcher, renderer imports, build products and log destinations. Verify effective paths before starting jobs.
- Verify the editor, project modules, map identity, calibrated rig, dependencies and available display or offscreen rendering. Preserve the native writer lock and check for active workers. Studio startup may resume queued jobs. Keep human route approval and manual batch start. Use a short audited stereo smoke run before production when commissioning the host.
