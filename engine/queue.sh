#!/bin/bash
# run renders one after another, waiting for a free slot (max 2 concurrent)
cd "$(dirname "$0")"
for v in "$@"; do
  while [ $(pgrep -fc "python3 make.py v[0-9]* *$") -ge 2 ]; do sleep 10; done
  nohup python3 make.py $v > ${SHORTS_OUT:-/home/claude/out}/log_$v.txt 2>&1 &
  sleep 5
done
