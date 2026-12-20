#!/usr/bin/env bash
set -eu
case "${1:-}" in
    "") mode=basic ;;
    --gpu) mode=gpu ;;
    *) echo "Usage: $0 [--gpu]" >&2; exit 64 ;;
esac
ssh -o BatchMode=yes helios "bash -s -- $mode" <<'REMOTE'
set -eu
hostname
id -un
if [[ $(hostname -s) != helios || $(id -un) != yashturkar ]]; then
    echo 'Unexpected remote identity' >&2
    exit 2
fi
mount=/mnt/share/local-1
for name in data workspace; do
    path=/home/yashturkar/$name
    if [[ ! -d $path || ! -w $path || $(realpath -e "$path") != "$mount/yashturkar/$name" || $(findmnt -n -o TARGET -T "$path") != "$mount" ]]; then
        echo "Check storage before writing to $path" >&2
        exit 2
    fi
    realpath "$path"
done
df -hT /home/yashturkar/data
uname -r
free -h
for tool in git tmux rsync python3 /home/yashturkar/miniconda3/bin/conda; do
    command -v "$tool" || echo "Unavailable in SSH shell: $tool"
done
ls -1 /home/yashturkar/miniconda3/envs/ 2>/dev/null || true
if [[ "$1" == basic ]]; then exit 0; fi
grep -E '^Model|^Bus Location' /proc/driver/nvidia/gpus/*/information || true
if ! nvidia-smi --query-gpu=index,name,pci.bus_id,memory.total,memory.free,utilization.gpu,driver_version --format=csv; then
    head -1 /proc/driver/nvidia/version || true
    readlink -f /usr/lib/x86_64-linux-gnu/libnvidia-ml.so.1 || true
    for kernel in /lib/modules/*; do
        version=$(modinfo -k "${kernel##*/}" -F version nvidia 2>/dev/null) || continue
        echo "Kernel ${kernel##*/} NVIDIA $version"
    done
    if [[ -f /var/run/reboot-required ]]; then echo 'OS reports reboot required'; fi
    exit 3
fi
REMOTE
