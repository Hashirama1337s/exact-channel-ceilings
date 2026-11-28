#!/bin/bash
# PROOF-IRR: regenerate every enumeration output. Run from this folder.
MC="python"
$MC lj_enum.py 1 1 -2 -1 --tree tree_P.txt --out enum_P.json > enum_P.out 2>&1
$MC lj_enum.py 1 1 -1 -2 --tree tree_M.txt --out enum_M.json > enum_M.out 2>&1
$MC lj_enum.py 1 1 -2 -1 --n2m > enum_P_n2m.out 2>&1
$MC lj_enum.py 1 1 -1 -2 --n2m > enum_M_n2m.out 2>&1
$MC lj_enum.py 1 1 -2 -1 --weakcut > enum_P_weak.out 2>&1
$MC lj_enum.py 1 1 -1 -2 --weakcut > enum_M_weak.out 2>&1
$MC lj_enum.py 1 1 1 -1 > enum_teeth.out 2>&1
# seven-term teeth (added on the referee's request): neighbouring shapes where a seven-term solution exists
$MC lj_enum.py 1 1 2 -1 > enum_teeth7_1_1_2_-1.out 2>&1
$MC lj_enum.py 1 -1 2 -1 > enum_teeth7_1_-1_2_-1.out 2>&1
$MC lj_enum.py 1 1 2 1 > enum_teeth7_1_1_2_1.out 2>&1
