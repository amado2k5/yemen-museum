#!/bin/zsh
# Yemen's Wikidata backbone. The hard-block check by links runs before every building of the checklists.
cd /Volumes/LaCie/yemen-museum-raw; export MUSEUM_RAW=$PWD HARVEST_MANIFEST=wikidata TIES_CACHE=$HOME/.cache/ties-yemen.json; mkdir -p $HOME/.cache
T="python3 /Volumes/LaCie/country-museums/tools/hard_block_ties.py yemen index/wikidata/compact.jsonl.gz"
date -u; python3 -u scripts/wikidata.py yemen && python3 -u scripts/wikidata_compact.py && eval $T && python3 -u scripts/must_not_miss.py yemen && \
python3 -u scripts/wikidata_extra.py yemen && python3 -u scripts/wikidata_compact.py && eval $T && python3 -u scripts/must_not_miss.py yemen
echo "exit $?"; date -u; echo chain-done
