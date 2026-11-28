"""field_q.py (lane D, POST HOC, unsealed): the field of a cell read off its tie system over Q, with no LLL.
msolve over Q (-P 2) on SYSTEM(P) gives the eliminating polynomial w(t) of a generic linear form (degree = number of
solutions) and isolating boxes for the real solutions.  Reported: deg w, its factor degrees over Q (exact), the real
solutions with every primitive form positive (candidates for the optimum), and for each of them
U = -log2 a with a^g = prod f^E / rhs (the a-equation of the system), to compare with the builder's Newton value.
WSL python3 + passagemath (factorisation), address space 8 GB.  usage: field_q.py system.json out.json [U_newton]"""
import sys, json, os, ast, subprocess, hashlib, resource, time
resource.setrlimit(resource.RLIMIT_AS, (8 * 2 ** 30, 8 * 2 ** 30))
import sage.all__sagemath_singular
from sage.rings.polynomial.polynomial_ring_constructor import PolynomialRing
from sage.rings.rational_field import QQ
from sage.rings.integer_ring import ZZ
import mpmath as mp
mp.mp.dps = 90
MSOLVE = os.path.expanduser("~/.local/lib/python3.12/site-packages/sage_wheels/bin/msolve")
S = json.load(open(sys.argv[1])); outp = sys.argv[2]
J = S["J"]; n = len(S["forms"])
xs = [f"x{j}" for j in range(J)]; ys = [f"y{i}" for i in range(n)]
polys = []
for i, f in enumerate(S["forms"]):
    polys.append(f"y{i}" + "".join(f"{-c:+d}*{x}" for c, x in zip(f, xs) if c))
polys.append(("".join(f"{c:+d}*{x}" for c, x in zip(S["mass_form"], xs) if c) + f"{-S['mass_den']:+d}").lstrip("+"))
for e in S["equations"]:
    num, den = (int(v) for v in e["rhs"].split("/"))
    lhs = "*".join(f"y{i}^{ex}" for i, ex in e["E"].items() if ex > 0) or "1"
    rhs = "*".join(f"y{i}^{-ex}" for i, ex in e["E"].items() if ex < 0) or "1"
    polys.append(f"{den}*{lhs}{-num:+d}*{rhs}")
polys.append("z*" + "*".join(ys) + "-1")
wd = os.path.dirname(os.path.abspath(outp)); tag = os.path.basename(outp).replace(".json", "")
inp = f"{wd}/{tag}.ms"; raw = f"{wd}/{tag}.msout"
open(inp, "w").write(",".join(xs + ys + ["z"]) + "\n0\n" + ",\n".join(polys) + "\n")
t0 = time.time()
subprocess.run([MSOLVE, "-f", inp, "-o", raw, "-P", "1", "-p", "300", "-t", "4"], timeout=800, check=True)
txt = open(raw).read().strip().rstrip(":")
import re
txt = re.sub(r"(-?\d+) / 2\^(\d+)", r"(\1, \2)", txt)       # dyadic box ends "num / 2^k" -> (num, k)
data = ast.literal_eval(txt)
if data[0] == 0:                     # parametrisation only
    param, reals = data, (data[2] if len(data) > 2 else None)
else:                                # [parametrisation, [1, [real solutions]]]
    param, reals = data[0], data[1]
body = param[1]; deg = body[2]; varnames = body[3]
w = body[5][1][0][1]
R = PolynomialRing(QQ, "t"); W = R(w)
fac = sorted(int(f.degree()) for f, m in W.factor() for _ in range(m))
real_list = reals[1] if (isinstance(reals, list) and len(reals) > 1 and isinstance(reals[1], list)) else []
out = {"spec": S["spec"], "k": S["k"], "deg_w": int(deg), "factor_degrees_over_Q": fac, "w_irreducible": fac == [int(deg)],
       "n_real_solutions": len(real_list), "seconds": round(time.time() - t0, 1),
       "w_coeffs_low_to_high": [str(c) for c in w], "w_height_digits": max(len(str(abs(int(c)))) for c in w),
       "system_sha256": hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest()}
cands = []
ae = S["a_equation"]; anum, aden = (int(v) for v in ae["rhs"].split("/"))
for sol in real_list:
    mid = {v: (mp.mpf(b[0][0]) / mp.mpf(2) ** b[0][1] + mp.mpf(b[1][0]) / mp.mpf(2) ** b[1][1]) / 2 if isinstance(b[0], (list, tuple)) else (mp.mpf(b[0]) + mp.mpf(b[1])) / 2 for v, b in zip(varnames, sol)}
    yv = [mid[f"y{i}"] for i in range(n)]
    if all(v > 0 for v in yv):
        prod = mp.mpf(1)
        for i, ex in ae["E"].items():
            prod *= yv[int(i)] ** ex
        a = (prod * aden / anum) ** (mp.mpf(1) / ae["s"])
        cands.append({"U": mp.nstr(-mp.log(a, 2), 62), "a": mp.nstr(a, 62), "x": [mp.nstr(mid[x], 30) for x in xs]})
out["positive_real_solutions"] = cands
if len(sys.argv) > 3:
    Un = mp.mpf(sys.argv[3])
    out["U_newton"] = sys.argv[3]
    out["min_abs_U_difference"] = mp.nstr(min([abs(mp.mpf(c["U"]) - Un) for c in cands] or [mp.mpf(1)]), 5)
json.dump(out, open(outp, "w"), indent=1)
print({k: v for k, v in out.items() if k not in ("w_coeffs_low_to_high",)})
