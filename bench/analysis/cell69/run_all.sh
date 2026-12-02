#!/bin/sh
# Cell 69 queue: screen -> solo -> runs -> measure (registration 75a84f8, pushed 2026-11-29T15:13:53Z)
cd "/Users/sambobo/Documents/Claude Projects/CoE" || exit 1
PY=.venv/bin/python
R=train/run_cell69_industry.py
echo "start $(date -u +%FT%TZ)"
$PY $R selftest || exit 1
echo "screen $(date -u +%FT%TZ)"; $PY $R screen || exit 1
echo "solo $(date -u +%FT%TZ)";   $PY $R solo   || exit 1
echo "runs $(date -u +%FT%TZ)";   $PY $R runs   || exit 1
echo "measure $(date -u +%FT%TZ)"; $PY $R measure > bench/analysis/cell69/measured.txt 2>&1
echo "CELL 69 QUEUE COMPLETE $(date -u +%FT%TZ)"
