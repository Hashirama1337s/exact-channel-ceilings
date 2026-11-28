"""tight_float.py (lane D, second seal): the support and candidate tight set of a cell from the FLOAT solve only,
exactly as xexact3.run does it (xexact3.py:431-433): support = pairs with mass > 1e-7, tight = pairs with dual residual
> -1e-7 or in the support.  Also: is the float table invariant under the bit-flip symmetry (max deviation).
No exact arithmetic, no recognition.  usage: tight_float.py SPEC k out.json"""
import sys, json, hashlib
sys.dont_write_bytecode = True
sys.path.insert(0, "<LAB>/exact/x3"); sys.path.insert(0, "<LAB>/exact"); sys.path.insert(0, "<LAB>/exact/explore")
sys.path.insert(0, "<LAB>/degree")
import xmodel3 as XM, xfloat as XF, sysbuild as SB
spec, k, outp = sys.argv[1], int(sys.argv[2]), sys.argv[3]
M = XM.build(spec, k)
R = XF.solve(M)
S = [i for i in range(len(M.pairs)) if R["mu"][i] > 1e-7]
Sc = [i for i in range(len(M.pairs)) if R["res"][i] > -1e-7 or i in S]
unvis = [q for q in M.contexts if R["Qq"][q] < 1e-9]
sym = SB.find_symmetry(M); dev = None
if sym is not None:
    rho = sym[1]; T = R["T"]
    dev = max(abs(float(T[(q, y)]) - float(T[(tuple(rho[t] for t in q), rho[y])])) for (q, y) in T if (tuple(rho[t] for t in q), rho[y]) in T)
masses = sorted(float(R["mu"][i]) for i in range(len(M.pairs)))
res_gap = sorted(float(R["res"][i]) for i in range(len(M.pairs)) if i not in Sc)
out = {"spec": spec, "k": k, "n_pairs": len(M.pairs), "support": [M.label(i) for i in S], "tight": [M.label(i) for i in Sc],
       "float_U": float(R["U_primal"]), "float_U_dual": float(R["U_dual"]), "unvisited_contexts": len(unvis),
       "symmetry": None if sym is None else sym[1], "float_T_symmetry_deviation": dev,
       "smallest_support_mass": min([float(R["mu"][i]) for i in S]), "largest_mass_off_support": max([float(R["mu"][i]) for i in range(len(M.pairs)) if i not in S] or [0.0]),
       "largest_residual_off_tight": max(res_gap) if res_gap else None,
       "instrument_sha256": hashlib.sha256(open(__file__, "rb").read()).hexdigest()}
json.dump(out, open(outp, "w"), indent=1)
print({k2: v for k2, v in out.items() if k2 not in ("support", "tight", "instrument_sha256")}, "support", len(S), "tight", len(Sc))
