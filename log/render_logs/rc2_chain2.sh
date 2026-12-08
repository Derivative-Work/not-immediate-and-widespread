#!/bin/bash
# rc2, second run (decisions 44): the main video patched in four stretches and lengthened to 8,529 frames (the series
# card), with the composition's own sound; then the migrate Short (B7); then the checks. A memory sampler runs
# throughout and is killed on exit.
set -euo pipefail
cd /home/antiai-aiclub/Projects/sitting-on-it
LOG=log/render_logs
MEM=$LOG/patch_rc2_mem.csv
echo "time,mem_used_mib,mem_avail_mib,swap_used_mib,load1" > $MEM
( while true; do
    echo "$(date +%H:%M:%S),$(free -m | awk '/^Mem:/{print $3","$7}'),$(free -m | awk '/^Swap:/{print $3}'),$(cut -d' ' -f1 /proc/loadavg)"
    sleep 2
  done >> $MEM ) &
SAMPLER=$!
trap 'kill $SAMPLER 2>/dev/null || true' EXIT

echo "== $(date -Is) main"
.venv/bin/python -I scripts/render_patch.py renders/final/not-immediate-and-widespread_1440p_rc1.mp4 \
  renders/final/not-immediate-and-widespread_1440p_rc2.mp4 rc2 Edit 1.3333333333333333 --frames=8529 \
  470-990 3300-3480 6215-6600 7400-8528 > $LOG/patch_rc2.out 2>&1
cat $LOG/patch_rc2.out
echo "== $(date -Is) migrate Short"
.venv/bin/python -I scripts/render_patch.py renders/final/raw/short_migrate_rc1.mp4 \
  renders/final/raw/short_migrate_rc2.mp4 rc2-short-migrate Short-migrate 1 0-206 > $LOG/patch_rc2_short_migrate.out 2>&1
cat $LOG/patch_rc2_short_migrate.out
RAW=renders/final/raw/short_migrate_rc2.mp4
FIN=renders/final/not-immediate-and-widespread_short_migrate_rc2.mp4
FADE_IN=$(.venv/bin/python -I -c "import json; print(json.load(open('config/shorts.json'))['fade_in_s'])")
FADE_OUT=$(.venv/bin/python -I -c "import json; print(json.load(open('config/shorts.json'))['fade_out_s'])")
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$RAW")
st=$(.venv/bin/python -I -c "print(round($dur - $FADE_OUT, 3))")
ffmpeg -nostdin -y -v error -i "$RAW" -c:v copy -af "afade=t=in:st=0:d=$FADE_IN,afade=t=out:st=$st:d=$FADE_OUT" \
  -c:a aac -b:a 320k -movflags +faststart "$FIN"
echo "== $(date -Is) $FIN ($dur s, fades $FADE_IN s and $FADE_OUT s from $st s)"
echo "== $(date -Is) checks"
.venv/bin/python -I scripts/av_check.py renders/final/not-immediate-and-widespread_1440p_rc2.mp4 0 8529 \
  5 15 30 60 100 112 150 200 210 240 260 275 279 282
.venv/bin/python -I scripts/av_check.py "$FIN" 6394 976 2 5 8 12 20 28
echo "== $(date -Is) rc2 against rc1 where nothing changed (PSNR, dB)"
for r in 250:470 3265:3337 6060:6214 7310:7414; do
  a=${r%:*}; b=${r#*:}
  v=$(ffmpeg -nostdin -v error -i renders/final/not-immediate-and-widespread_1440p_rc2.mp4 \
        -i renders/final/not-immediate-and-widespread_1440p_rc1.mp4 -filter_complex \
        "[0:v]trim=start_frame=$a:end_frame=$b,setpts=PTS-STARTPTS[x];[1:v]trim=start_frame=$a:end_frame=$b,setpts=PTS-STARTPTS[y];[x][y]psnr=stats_file=-" \
        -f null - 2>/dev/null | awk '{for(i=1;i<=NF;i++) if($i ~ /^psnr_avg:/){split($i,p,":"); s+=p[2]; n++; if(m==""||p[2]<m)m=p[2]}} END{printf "mean %.2f, lowest %.2f over %d frames", s/n, m, n}')
  echo "  frames $a-$((b-1)): $v"
done
echo "== $(date -Is) done"
