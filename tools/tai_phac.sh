#!/bin/bash
# Cho va tai ban phac PixelLab: tai_phac.sh <tep_ra.png> <job_id> [<tep_ra.png> <job_id> ...]
while [ $# -ge 2 ]; do
  ( f=$1; id=$2; t=$f.tai
    for k in $(seq 130); do c=$(curl -sS -o "$t" -w '%{http_code}' https://api.pixellab.ai/mcp/images/$id/download); [ "$c" = 423 ] || break; sleep 4; done
    if [ "$c" = 200 ]; then mv "$t" "$f"; echo "xong $f"; else echo "LOI $f $c: $(head -c 300 "$t")"; rm -f "$t"; fi ) &
  shift 2
done; wait
