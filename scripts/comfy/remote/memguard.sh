#!/bin/bash
# GPU 기계: ComfyUI PID(~/comfyui/comfy.pid)를 지켜보다가 MemAvailable이 20 GB 아래면 즉시 죽인다. 15초 주기.
LIMIT_KB=$((20*1024*1024))
while true; do
  avail=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
  pid=$(cat ~/comfyui/comfy.pid 2>/dev/null)
  if [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null; then
    echo "$(date +%T) avail=$((avail/1024/1024))G pid=$pid rss=$(ps -o rss= -p $pid | awk '{printf "%.1fG", $1/1048576}')" >> ~/comfyui/memguard.log
    if [ "$avail" -lt "$LIMIT_KB" ]; then
      echo "$(date +%T) KILL pid=$pid avail_kb=$avail" >> ~/comfyui/memguard.log
      kill -TERM "$pid"; sleep 3; kill -KILL "$pid" 2>/dev/null
      rm -f ~/comfyui/comfy.pid
    fi
  fi
  sleep 15
done
