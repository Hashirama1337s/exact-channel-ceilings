#!/bin/bash
# run_d.sh (BAR-D driver). Phases: controls | main | fresh.  Outputs in degree/runs/.
# Windows Python runs under memcap 8; WSL runs cap their own address space at 8 GB (resource.setrlimit in the scripts).
# Every capped run that hits its cap leaves status WALL / no result file and is scored INCONCLUSIVE as sealed.
cd <LAB>/degree || exit 1
OUT=runs
mkdir -p $OUT/cnt $OUT/toy $OUT/dec
MC="python <MEMCAP> 8 python -u"
W() { wsl -e bash -lc "cd <LAB-WSL>/degree && $*" 2>&1 | tr -d '\0' | grep -v "considering the image\|skipping text"; }
mc() {   # system-json out-json wall [extra]
  s=$1; o=$2; w=$3; shift 3
  W "python3 mcount_d.py $s $o --wall $w $*" | cut -c1-400
}

if [ "$1" = "controls" ]; then
  echo "== controls $(date +%H:%M:%S)"
  for t in toy1 toy2 toy3; do
    mc toy/$t.json $OUT/toy/${t}_one.json 60 --rab one
    mc toy/$t.json $OUT/toy/${t}_inv.json 60 --rab inv
    $MC r2_d.py toy/$t.json $OUT/toy/${t}_r2.json | grep -v "^memcap"
  done
  mc toy/toy4.json $OUT/toy/toy4_one.json 60 --rab one      # EMPTY branch
  mc toy/toy5.json $OUT/toy/toy5_one.json 60 --rab one      # POSDIM branch
  $MC uni_d.py toy/toy1.json $OUT/toy/toy1_uni.json | grep -v "^memcap"
  $MC uni_d.py toy/toy2.json $OUT/toy/toy2_uni.json | grep -v "^memcap"
  $MC build_d.py $OUT | grep -v "^memcap"
  echo "CONTROLS DONE $(date +%H:%M:%S)"
fi

if [ "$1" = "main" ]; then
  echo "== main $(date +%H:%M:%S)"
  for f in $OUT/sys/*.json; do
    t=$(basename $f .json)
    mc $f $OUT/cnt/${t}_actual.json 100 --rab one
    if [[ $t == *_sym ]] || [ ! -f $OUT/sys/${t}_sym.json ]; then          # primary system of its cell
      mc $f $OUT/cnt/${t}_actual_inv.json 60 --rab inv                     # second formulation (control)
      mc $f $OUT/cnt/${t}_genconst.json 60 --rab one --mode genconst       # descriptive D1
      mc $f $OUT/cnt/${t}_genforms.json 40 --rab one --mode genforms       # second engine for R2
    fi
  done
  for f in $OUT/null/*.json; do
    t=$(basename $f .json)
    mc $f $OUT/cnt/${t}_null.json 100 --rab one
  done
  # third engine (Singular, different algorithm) on the systems with at most two unknowns
  for f in $OUT/sys/*.json; do
    t=$(basename $f .json)
    J=$(grep -m1 '"J":' $f | tr -dc '0-9')
    if [ "$J" -le 3 ]; then
      W "timeout 120 python3 count_d.py $f $OUT/cnt/${t}_singular.json --wall 100" | cut -c1-300
    fi
  done
  echo "MAIN DONE $(date +%H:%M:%S)"
fi

if [ "$1" = "fresh" ]; then
  echo "== fresh DEC order 1 $(date +%H:%M:%S)"
  for e in 3/11 4/9 7/12 2/5 2/7 5/6; do
    tag="dec_${e/\//-}_k1"
    timeout 600 $MC <LAB>/exact/x3/xexact3.py "dec:$e" 1 "<LAB>/degree/$OUT/dec/$tag.json" --dig 600,3000 --dmax 64 2>&1 | grep -v "^memcap" | tail -4
    if [ -f "$OUT/dec/${tag}_cert.json" ]; then
      timeout 600 $MC <LAB>/exact/x3/replay_x3.py "<LAB>/degree/$OUT/dec/${tag}_cert.json" --out "<LAB>/degree/$OUT/dec/replay_$tag.json" 2>&1 | grep "FAIL\|REPLAY\|U_replay"
    fi
  done
  $MC build_d.py $OUT --fresh | grep -v "^memcap"
  for e in 3/11 4/9 7/12 2/5 2/7 5/6; do
    tag="dec_${e/\//-}_k1"
    for s in $tag ${tag}_sym; do
      [ -f $OUT/sys/$s.json ] && mc $OUT/sys/$s.json $OUT/cnt/${s}_actual.json 100 --rab one
    done
  done
  echo "FRESH DONE $(date +%H:%M:%S)"
fi
