#!/bin/bash
# The release renders (decisions 36): the edit at 1440p (2560x1440, --scale on the 1920x1080 composition), then the
# three vertical Shorts (config/shorts.json; Short-<id>, 1080x1920), one at a time, each Short's audio then faded in
# and out (config/shorts.json fade_in_s, fade_out_s; the picture copied). CRF 16 and AAC 320 kbit/s, as Effective
# Immediately's final. RAM, swap and the load are sampled every 2 s to log/render_logs/final_<tag>_mem.csv.
# Stage the edit's inputs first (scripts/stage_public.py). Skips any output that already exists, so a stopped run
# restarts with the same command.
# Usage: scripts/render_final.sh [tag]   (default rc1)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TAG="${1:-rc1}"
OUT="$ROOT/renders/final"
LOG="$ROOT/log/render_logs"
CONC=10
mkdir -p "$OUT/raw" "$LOG"
cd "$ROOT"

{ echo "== $(date -Is) start ($TAG)"; free -h; nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader || true
  df -h ~ | tail -1; uptime; } >> "$LOG/final_${TAG}.out"

MEM="$LOG/final_${TAG}_mem.csv"
[ -f "$MEM" ] || echo "time,mem_used_mib,mem_avail_mib,swap_used_mib,load1" > "$MEM"
( while true; do
    echo "$(date +%H:%M:%S),$(free -m | awk '/^Mem:/{print $3","$7}'),$(free -m | awk '/^Swap:/{print $3}'),$(cut -d' ' -f1 /proc/loadavg)"
    sleep 2
  done >> "$MEM" ) &
SAMPLER=$!
trap 'kill $SAMPLER 2>/dev/null || true' EXIT

MAIN="$OUT/not-immediate-and-widespread_1440p_${TAG}.mp4"
if [ ! -f "$MAIN" ]; then
  start=$(date +%s)
  (cd remotion && npx remotion render Edit "$MAIN.part.mp4" --scale=1.3333333333333333 --crf=16 --audio-bitrate=320k \
    --concurrency=$CONC) >> "$LOG/final_${TAG}.out" 2>&1
  mv "$MAIN.part.mp4" "$MAIN"
  echo "== $(date -Is) main done in $(( $(date +%s) - start )) s: $MAIN" >> "$LOG/final_${TAG}.out"
fi

FADE_IN=$(.venv/bin/python -I -c "import json; print(json.load(open('config/shorts.json'))['fade_in_s'])")
FADE_OUT=$(.venv/bin/python -I -c "import json; print(json.load(open('config/shorts.json'))['fade_out_s'])")
for id in $(.venv/bin/python -I -c "import json; print(' '.join(json.load(open('config/shorts.json'))['shorts']))"); do
  RAW="$OUT/raw/short_${id}_${TAG}.mp4"
  FIN="$OUT/not-immediate-and-widespread_short_${id}_${TAG}.mp4"
  if [ ! -f "$RAW" ]; then
    start=$(date +%s)
    (cd remotion && npx remotion render "Short-$id" "$RAW.part.mp4" --crf=16 --audio-bitrate=320k \
      --concurrency=$CONC) >> "$LOG/final_${TAG}.out" 2>&1
    mv "$RAW.part.mp4" "$RAW"
    echo "== $(date -Is) Short-$id done in $(( $(date +%s) - start )) s" >> "$LOG/final_${TAG}.out"
  fi
  if [ ! -f "$FIN" ]; then
    dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$RAW")
    st=$(.venv/bin/python -I -c "print(round($dur - $FADE_OUT, 3))")
    ffmpeg -nostdin -y -v error -i "$RAW" -c:v copy -af "afade=t=in:st=0:d=$FADE_IN,afade=t=out:st=$st:d=$FADE_OUT" \
      -c:a aac -b:a 320k -movflags +faststart "$FIN" >> "$LOG/final_${TAG}.out" 2>&1
    echo "== $(date -Is) $FIN ($dur s, fades $FADE_IN s and $FADE_OUT s from $st s)" >> "$LOG/final_${TAG}.out"
  fi
done
echo "== $(date -Is) done" >> "$LOG/final_${TAG}.out"
