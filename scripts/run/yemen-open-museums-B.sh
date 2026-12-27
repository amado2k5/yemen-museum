#!/bin/bash
# Yemen museums helper (27 Dec 2026), chain B: the Walters (CC0 dump copied from a neighbour), Penn
# (Iraq's copy of the CC BY 4.0 CSV, read-only), the Art Institute of Chicago, Cleveland, Mia, Wellcome (records only) and the
# Rijksmuseum (records only), one after another, each once no other country's run of the same source is going. Princeton is held.
# Resume (everything saved is skipped): cd /Volumes/LaCie/yemen-museum-raw && nohup taskpolicy -b scripts/run/yemen-open-museums-B.sh > /dev/null 2>&1 &
cd /Volumes/LaCie/yemen-museum-raw || exit 1; export MUSEUM_RAW=$PWD
L=logs/open-museums-chains.log
free() { while pgrep -f "python3.*scripts/$1" > /dev/null; do sleep 60; done; }   # one job on a host: any country's run of the same script ends first
python3 scripts/test_yemen_match.py >> $L 2>&1 || { echo "B stopped: the matcher test fails $(date -u)" >> $L; exit 1; }
echo "B start $(date -u)" >> $L
HARVEST_MANIFEST=walters python3 -u scripts/seed_from_neighbours.py yemen walters >> logs/walters.log 2>&1
HARVEST_MANIFEST=walters python3 -u scripts/museums.py yemen walters >> logs/walters.log 2>&1
[ -s museums/penn/penn-museum-yemen.csv ] || HARVEST_MANIFEST=penn PENN_CSV=/Volumes/LaCie/iraq-museum-raw/museums/penn/Penn_Museum_Collections_Data.csv python3 -u scripts/museums.py yemen penn >> logs/penn.log 2>&1
free "museums.py [a-z]* aic"
HARVEST_MANIFEST=aic python3 -u scripts/museums.py yemen aic >> logs/aic.log 2>&1
free cleveland.py
HARVEST_MANIFEST=cleveland python3 -u scripts/cleveland.py --country yemen --images all >> logs/cleveland.log 2>&1
free mia.py
HARVEST_MANIFEST=mia python3 -u scripts/mia.py yemen >> logs/mia.log 2>&1
free wellcome.py
HARVEST_MANIFEST=wellcome python3 -u scripts/wellcome.py yemen >> logs/wellcome.log 2>&1
HARVEST_MANIFEST=cleveland python3 -u scripts/check_images.py cleveland >> logs/check-images.log 2>&1
echo "B waits for the Rijksmuseum's host $(date -u)" >> $L
free rijksmuseum.py
HARVEST_MANIFEST=rijksmuseum python3 -u scripts/rijksmuseum.py yemen >> logs/rijksmuseum.log 2>&1
echo "B done $(date -u)" >> $L
