#!/bin/bash
# usage: step23_run_queue.sh QUEUEFILE   (one job per line: MODEL SHOT W H FRAMES SEED [UPSCALE])
# Runs each job through step23_video.py, sampling GPU memory and WSL RAM/swap. Appends results to runs.jsonl.
cd ~/free-tools-test
OUT=results2/video; mkdir -p $OUT
while read -r line; do
  [ -z "$line" ] && continue
  tag=$(echo "$line" | tr ' ' '_')
  scripts/vram_watch.sh $OUT/vram_$tag.log & V=$!
  ( while true; do free -m | awk '/Mem/{m=$3}/Swap/{s=$3}END{print m, s}' >> $OUT/ram_$tag.log; sleep 2; done ) & R=$!
  res=$(ComfyUI/.venv/bin/python scripts/step23_video.py $line)
  kill $V $R
  pv=$(sort -k2 -n $OUT/vram_$tag.log | tail -1 | cut -d' ' -f2)
  pr=$(sort -k1 -n $OUT/ram_$tag.log | tail -1 | cut -d' ' -f1)
  ps=$(sort -k2 -n $OUT/ram_$tag.log | tail -1 | cut -d' ' -f2)
  echo "$res" | python3 -c "import json,sys; d=json.loads(sys.stdin.read()); d.update(peak_vram_MiB=int('$pv' or 0), peak_ram_MiB=int('$pr' or 0), peak_swap_MiB=int('$ps' or 0)); print(json.dumps(d))" >> $OUT/runs.jsonl
  tail -1 $OUT/runs.jsonl | python3 -c "import json,sys; d=json.loads(sys.stdin.read()); print(d['prefix'], d['status'], d['seconds'], 's', d['n_frames_saved'], 'frames', 'vram', d['peak_vram_MiB'], 'ram', d['peak_ram_MiB'], 'swap', d['peak_swap_MiB'], d['errors'])"
done < "$1"
