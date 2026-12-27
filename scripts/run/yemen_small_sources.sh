#!/bin/zsh
# Yemen's small sources, one after another. Resume: run it again (what is saved is skipped).
cd /Volumes/LaCie/yemen-museum-raw || exit 1; export MUSEUM_RAW=$PWD
HARVEST_MANIFEST=copied xargs python3 -u scripts/copy_from_country.py /Volumes/LaCie/syria-museum-raw < sources-raw/copied-from-syria.txt >> logs/copied.log 2>&1
HARVEST_MANIFEST=files python3 -u scripts/files.py yemen >> logs/files.log 2>&1
HARVEST_MANIFEST=hdx python3 -u scripts/hdx.py yemen >> logs/hdx.log 2>&1
echo "small sources done $(date -u)" >> logs/files.log
