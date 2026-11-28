#!/bin/bash
# run_d2.sh (BAR-D2 driver): phase "count" (prediction N from the float tight set) then phase "certify" (xexact3 capped at N).
cd <LAB>/degree || exit 1
OUT=runs2
MC="python <MEMCAP> 8 python -u"
W() { wsl -e bash -lc "cd <LAB-WSL>/degree && $*" 2>&1 | tr -d '\0' | grep -v "considering the image\|skipping text"; }
cells="rllbsc:1/5,2,rllbsc_1-5_k2 ising,5,ising_k5"
if [ "$1" = "count" ]; then
  for c in $cells; do
    IFS=, read spec k tag <<< "$c"
    $MC predict_d2.py "$spec" $k $OUT/tight_$tag.json $OUT | grep -v "^memcap"
    for s in $tag ${tag}_sym ${tag}_null; do
      [ -f $OUT/sys_$s.json ] || continue
      W "python3 mcount_d.py $OUT/sys_$s.json $OUT/cnt_${s}_one.json --wall 200 --rab one" | cut -c1-300
      W "python3 mcount_d.py $OUT/sys_$s.json $OUT/cnt_${s}_inv.json --wall 100 --rab inv" | cut -c1-300
    done
  done
  echo "COUNT DONE $(date +%H:%M:%S)"
fi
if [ "$1" = "certify" ]; then
  for c in $cells; do
    IFS=, read spec k tag <<< "$c"
    N=$($MC predict_d2.py --read $OUT $tag | grep "^N=" | cut -d= -f2)
    echo "== $tag prediction N=$N $(date +%H:%M:%S)"
    if [ -z "$N" ] || [ "$N" = "None" ] || [ "$N" -gt 128 ]; then echo "   no certification attempt (N missing or above the cap 128)"; continue; fi
    timeout 840 $MC <LAB>/exact/x3/xexact3.py "$spec" $k "<LAB>/degree/$OUT/$tag.json" --dig 3000,6000 --dmax $N --wall 780 2>&1 | grep -v "^memcap" | tail -6 | cut -c1-300
    if [ -f "$OUT/${tag}_cert.json" ]; then
      timeout 600 $MC <LAB>/exact/x3/replay_x3.py "<LAB>/degree/$OUT/${tag}_cert.json" --out "<LAB>/degree/$OUT/replay_$tag.json" 2>&1 | grep "FAIL\|REPLAY\|U_replay"
    fi
  done
  echo "CERTIFY DONE $(date +%H:%M:%S)"
fi
