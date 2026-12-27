#!/bin/bash
# Yemen museums helper (27 Dec 2026), chain A: the Met (v1.1 searches and the ids found offline
# in Egypt's CC0 copy of MetObjects.csv; public-domain objects only), then the image check.
# Resume (everything saved is skipped): cd /Volumes/LaCie/yemen-museum-raw && nohup taskpolicy -b scripts/run/yemen-open-museums-A.sh > /dev/null 2>&1 &
cd /Volumes/LaCie/yemen-museum-raw || exit 1; export MUSEUM_RAW=$PWD
L=logs/open-museums-chains.log
free() { while pgrep -f "python3.*scripts/$1" > /dev/null; do sleep 60; done; }   # one job on a host: any country's run of the same script ends first
python3 scripts/test_yemen_match.py >> $L 2>&1 || { echo "A stopped: the matcher test fails $(date -u)" >> $L; exit 1; }
echo "A start $(date -u)" >> $L
free met.py
HARVEST_MANIFEST=met python3 -u scripts/met.py --country yemen --threads 4 >> logs/met.log 2>&1
HARVEST_MANIFEST=met python3 -u scripts/check_images.py met >> logs/check-images.log 2>&1
echo "A done $(date -u)" >> $L
