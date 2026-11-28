#!/bin/bash
# run_x3.sh (BAR-X3 driver). Phase "controls" (C0-C6) or "main" (R1-R4, N1, L1). Every Python run under memcap 8.
# Outputs in x3/runs/. Each run is capped (timeout); a capped run leaves no result file and is scored as sealed.
cd <LAB>/exact/x3 || exit 1
mkdir -p runs
MC="python <MEMCAP> 8 python -u"
cell() {   # tag cap spec k [xexact3 options...]
  tag=$1; cap=$2; spec=$3; k=$4; shift 4
  echo "== $tag ($spec k=$k, cap ${cap}s) $(date +%H:%M:%S)"
  timeout "$cap" $MC xexact3.py "$spec" "$k" "runs/$tag.json" "$@" 2>&1 | grep -v "^memcap" | tail -14
  [ -f "runs/$tag.json" ] || echo "   NO RESULT FILE (cap ${cap}s or crash)"
  if [ -f "runs/${tag}_cert.json" ]; then
    timeout 600 $MC replay_x3.py "runs/${tag}_cert.json" --out "runs/replay_$tag.json" 2>&1 | grep -v "^memcap" | grep "FAIL\|REPLAY\|U_replay"
  fi
}
if [ "$1" = "controls" ]; then
  cell ising_k1 300 ising 1 --dig 600
  cell ising_k2 300 ising 2 --dig 600
  cell trapdoor_k2 300 trapdoor 2 --dig 600
  timeout 300 $MC xexact3.py trapdoor 2 runs/trapdoor_k2_tamperT.json --dig 600 --tamper-T 2>&1 | grep "status\|NULL\|(I)"
  timeout 300 $MC xexact3.py trapdoor 2 runs/trapdoor_k2_faketight.json --dig 600 --fake-tight 2>&1 | grep "status\|NULL\|(I)"
  timeout 300 $MC xexact3.py trapdoor 2 runs/trapdoor_k2_powerfirst.json --dig 600 --power-first 2>&1 | grep "status\|=>"
  timeout 600 $MC tamper_x3.py runs/ising_k2_cert.json runs/tamper_ising_k2.json 2>&1 | grep -v "^memcap"
  timeout 600 $MC tamper_x3.py runs/trapdoor_k2_cert.json runs/tamper_trapdoor_k2.json 2>&1 | grep -v "^memcap"
  timeout 300 $MC crosscheck_x3.py runs/crosscheck.json 2>&1 | grep -v "^memcap" | tail -2
  timeout 120 $MC formula_x3.py runs/formula.json 2>&1 | grep -v "^memcap"
  echo "CONTROLS DONE $(date +%H:%M:%S)"
fi
if [ "$1" = "main" ]; then
  cell trapdoor_k3 900 trapdoor 3 --dig 3000 --dmax 64
  cell dec_1-2_k2 900 dec:1/2 2 --dig 3000 --dmax 64
  cell rllbsc_1-4_k2 900 rllbsc:1/4 2 --dig 3000 --dmax 64
  for e in 3/7 1/10 5/8 2/9; do cell "dec_${e/\//-}_k1" 600 "dec:$e" 1 --dig 600,3000 --dmax 64; done
  cell rll12bec_1-2_k1 600 rll12bec:1/2 1 --dig 600,3000 --dmax 64
  cell rllbec_1-2_k3 900 rllbec:1/2 3 --dig 6000 --dmax 128 --wall 780
  echo "MAIN DONE $(date +%H:%M:%S)"
fi
