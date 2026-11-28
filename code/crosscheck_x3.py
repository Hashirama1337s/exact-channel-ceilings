"""crosscheck_x3.py (BAR-X3 control C4, structure only - no solve, no values): the replay checker's own channel builder
(replay_x3.build) must equal the instrument's model (xmodel3.build) pair for pair - states, labels, transition laws,
reward weights c and noise constants d, exactly - for every (spec, k) of BAR-X3. Two independent codings of the same
channel definitions agreeing exactly is the evidence that the replay rebuilds the right graph.
usage: crosscheck_x3.py OUT.json"""
import sys, json, hashlib, os
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import replay_x3 as R
import xmodel3 as XM

CELLS = [("ising", 2), ("trapdoor", 2), ("trapdoor", 3), ("dec:1/2", 2), ("rllbsc:1/4", 2), ("rllbec:1/2", 3),
         ("dec:3/7", 1), ("dec:1/10", 1), ("dec:5/8", 1), ("rll12bec:1/2", 1), ("ising", 3), ("trapdoor", 4), ("rll12bec:1/2", 3)]
res = {"cells": {}}
for spec, k in CELLS:
    M = XM.build(spec, k)
    st, pairs = R.build(spec, k)
    ok = [tuple(w) for w in M.states] == [tuple(w) for w in st]
    mine = {M.label(i): (tuple(p["w"]), p["a"], dict(p["trans"]), dict(p["c"]), dict(p["d"])) for i, p in enumerate(M.pairs)}
    theirs = {lb: (p["w"], p["a"], p["trans"], p["c"], p["d"]) for lb, p in pairs.items()}
    ok &= mine == theirs
    res["cells"][f"{spec} k={k}"] = {"pairs": len(pairs), "equal": bool(ok)}
    print(f"{spec} k={k}: {len(pairs)} pairs, equal = {ok}")
res["all_equal"] = all(v["equal"] for v in res["cells"].values())
res["replay_sha256"] = hashlib.sha256(open(HERE + "/replay_x3.py", "rb").read()).hexdigest()
res["xmodel3_sha256"] = hashlib.sha256(open(HERE + "/xmodel3.py", "rb").read()).hexdigest()
json.dump(res, open(sys.argv[1], "w"), indent=1)
print("CROSSCHECK", "PASS" if res["all_equal"] else "FAIL")
