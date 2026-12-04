#!/bin/bash
# GPU 기계: MemAvailable >= 30 GB일 때만 ComfyUI를 127.0.0.1:8188 에 nice 10으로 띄운다.
avail=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
if [ "$avail" -lt $((30*1024*1024)) ]; then echo "REFUSED avail=$((avail/1024/1024))G"; exit 1; fi
if [ -f ~/comfyui/comfy.pid ] && kill -0 "$(cat ~/comfyui/comfy.pid)" 2>/dev/null; then echo "already running $(cat ~/comfyui/comfy.pid)"; exit 0; fi
cd ~/comfyui && . venv/bin/activate
setsid nohup nice -n 10 python main.py --listen 127.0.0.1 --port 8188 --disable-auto-launch --disable-pinned-memory > ~/comfyui/comfy.log 2>&1 < /dev/null &
echo $! > ~/comfyui/comfy.pid
echo "started $(cat ~/comfyui/comfy.pid)"
