#!/bin/zsh
# Yemen's Commons sets, last in the Commons queue: after Pakistan's waiter ($1) and any running commons.py. No picture of the war.
cd /Volumes/LaCie/yemen-museum-raw || exit 1; export MUSEUM_RAW=$PWD
while kill -0 $1 2>/dev/null; do sleep 120; done
free=0; while [ $free -lt 3 ]; do if pgrep -f "[c]ommons\.py" >/dev/null; then free=0; else free=$((free+1)); fi; sleep 60; done
echo "start $(date -u)"; HARVEST_MANIFEST=commons python3 -u scripts/commons.py yemen >> logs/commons.log 2>&1
HARVEST_MANIFEST=commons python3 -u scripts/check_images.py commons >> logs/check-images.log 2>&1; echo "ended $(date -u)"
