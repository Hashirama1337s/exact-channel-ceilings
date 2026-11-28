"""predict_d2.py (BAR-D2): build the primary system of an uncertified cell from its FLOAT tight set.
  predict_d2.py SPEC k tight.json OUTDIR   -> OUTDIR/sys_<tag>.json (full), sys_<tag>_sym.json (if symmetric and the float
                                              table is symmetric to 1e-8), sys_<tag>_null.json (NULL-A), struct_<tag>.json
  predict_d2.py --read OUTDIR tag          -> prints N=<primary count> (msolve 'one', 3 primes agree, and 'inv' equal) or N=None
"""
import sys, json, os
sys.dont_write_bytecode = True
sys.path.insert(0, "<LAB>/degree")
if sys.argv[1] == "--read":
    out, tag = sys.argv[2], sys.argv[3]
    st = json.load(open(f"{out}/struct_{tag}.json")); prim = st["primary"]
    try:
        a = json.load(open(f"{out}/cnt_{prim}_one.json")); b = json.load(open(f"{out}/cnt_{prim}_inv.json"))
        ok = a["status"] == "OK" and (b["status"] != "OK" or b["count"] == a["count"])
        print(f"N={a['count'] if ok else None}")
    except Exception as ex:
        print("N=None")
    sys.exit(0)
import sysbuild as SB, xmodel3 as XM
spec, k, tf, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
t = json.load(open(tf)); P = t["tight"]; tag = spec.replace(":", "_").replace("/", "-") + f"_k{k}"
assert t["spec"] == spec and t["k"] == k and t["unvisited_contexts"] == 0
full = SB.build_system(spec, k, P, False); json.dump(full, open(f"{out}/sys_{tag}.json", "w"), indent=1)
use_sym = t["symmetry"] is not None and t["float_T_symmetry_deviation"] is not None and t["float_T_symmetry_deviation"] < 1e-8
prim, pname = full, tag
if use_sym:
    sym = SB.build_system(spec, k, P, True)
    if sym["symmetry"] is not None:
        json.dump(sym, open(f"{out}/sys_{tag}_sym.json", "w"), indent=1); prim, pname = sym, tag + "_sym"
mirror = SB.find_symmetry(XM.build(spec, k))[0] if pname.endswith("_sym") else None
null = None
for l in P:
    drop = {l} | ({mirror[l]} if mirror else set())
    try:
        N = SB.build_system(spec, k, [x for x in P if x not in drop], pname.endswith("_sym"))
    except AssertionError:
        continue
    if N["J"] < prim["J"]:
        json.dump(N, open(f"{out}/sys_{tag}_null.json", "w"), indent=1); null = {"dropped": sorted(drop), "J_null": N["J"]}; break
st = {"spec": spec, "k": k, "tag": tag, "primary": pname, "J": prim["J"], "eq_degrees": prim["eq_degrees"], "g": prim["g"],
      "n_forms": prim["n_forms"], "full_J": full["J"], "null": null, "n_tight": len(P)}
json.dump(st, open(f"{out}/struct_{tag}.json", "w"), indent=1); print(st)
