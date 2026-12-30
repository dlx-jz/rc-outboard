#!/bin/bash
# build, then run every check and view in parallel
cd "$(dirname "$0")"; PY=../vtol/.venv/bin/python
$PY step.py >step.txt 2>&1 &
$PY build.py >build.txt 2>&1 || { tail -5 build.txt; exit 1; }
$PY check.py hit >1hit.txt 2>&1 & $PY check.py >2float.txt 2>&1 & $PY check2.py rod >3rod.txt 2>&1 & $PY check2.py big >4big.txt 2>&1 & $PY check2.py wall >5wall.txt 2>&1 & $PY export.py >6export.txt 2>&1 &
$PY render.py view-outboard view-inside view-section >r1.txt 2>&1 & $PY render.py view-front view-below >r2.txt 2>&1 & $PY render.py view-exploded view-on-boat >r3.txt 2>&1 &
wait; cat build.txt [1-6]*.txt step.txt; grep -l Error r?.txt
