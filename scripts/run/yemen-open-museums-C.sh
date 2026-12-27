#!/bin/bash
# Yemen museums helper (27 Dec 2026), chain C: Smithsonian Open Access records from its open-data
# bucket (10 units, word sieve then the Yemen test); no pictures (ids.si.edu is closed). Starts after chain A, so no more than
# two of our jobs run at once.
# Resume (everything saved is skipped): cd /Volumes/LaCie/yemen-museum-raw && nohup taskpolicy -b scripts/run/yemen-open-museums-C.sh > /dev/null 2>&1 &
cd /Volumes/LaCie/yemen-museum-raw || exit 1; export MUSEUM_RAW=$PWD
L=logs/open-museums-chains.log
free() { while pgrep -f "python3.*scripts/$1" > /dev/null; do sleep 60; done; }   # one job on a host: any country's run of the same script ends first
python3 scripts/test_yemen_match.py >> $L 2>&1 || { echo "C stopped: the matcher test fails $(date -u)" >> $L; exit 1; }
echo "C start $(date -u)" >> $L
while pgrep -f "yemen-open-museums-A.sh" > /dev/null; do sleep 60; done
free smithsonian.py
HARVEST_MANIFEST=smithsonian python3 -u scripts/smithsonian.py yemen >> logs/smithsonian.log 2>&1
echo "C done $(date -u)" >> $L
