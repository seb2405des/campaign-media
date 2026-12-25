#!/bin/bash
# usage: vram_watch.sh LOGFILE  -- samples GPU memory used (MiB) every second until killed
while true; do echo "$(date +%s) $(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits)" >> "$1"; sleep 1; done
