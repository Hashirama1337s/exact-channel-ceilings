"""formula_x3.py (BAR-X3): the PREDICTIONS, evaluated from closed forms only (no channel solve).

DEC(eps) order 1, referee closed form (REFEREE-X-1.md:93):
   U_1(eps) = (1-eps) [eps log2(1+4r+2r^2) - (2eps-1) log2(1+2r)],  r > 0 solving (1+2r)^(2eps-1) = r (1+r)^(2eps-1).
Wrong-exponent null (sealed in BAR-X3): same U formula, but r solving (1+2r)^(1-2eps) = r (1+r)^(1-2eps).
Counting law (UNTESTED lead, REFEREE-X-1.md:114): at eps = 1/2, order-1 erasure ceiling = (1/4) log2 N,
   N = number of admissible noiseless 2-blocks; (1,2)-RLL: blocks 00, 01, 10 (11 forbidden; 000 is a 3-block) -> N = 3.
   Wrong-count null: N = 4 (all binary 2-blocks) -> 1/2.
Root r: the unique positive root, found by bracketing g(r) = (2eps-1) [ln(1+2r) - ln(1+r)] - ln r on (0, 10^6) and
mpmath findroot at 120 digits; uniqueness on (0, inf) is checked by a sign scan (descriptive).
usage: formula_x3.py OUT.json
"""
import sys, json, hashlib, os
import mpmath as mp
sys.dont_write_bytecode = True
mp.mp.dps = 120
EPS = ["3/7", "1/10", "5/8", "2/9"]


def root(e, expo):
    g = lambda r: expo * (mp.log(1 + 2 * r) - mp.log(1 + r)) - mp.log(r)
    grid = [mp.mpf(10) ** (j / mp.mpf(4)) for j in range(-80, 25)]
    sc = [(a, b) for a, b in zip(grid, grid[1:]) if g(a) * g(b) < 0]
    assert len(sc) == 1, ("roots", len(sc))
    a, b = sc[0]
    for _ in range(400):                                  # bisection to 1e-110, then polish
        m = (a + b) / 2
        if g(a) * g(m) <= 0:
            b = m
        else:
            a = m
    r = mp.findroot(g, (a + b) / 2)
    assert abs(g(r)) < mp.mpf(10) ** -110
    return r


def U(e, r):
    return (1 - e) * (e * mp.log(1 + 4 * r + 2 * r ** 2, 2) - (2 * e - 1) * mp.log(1 + 2 * r, 2))


out = {"formula_sha256": hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest(), "dec": {}}
for s in EPS:
    e = mp.mpf(mp.fraction(*[int(v) for v in s.split("/")]))
    r = root(e, 2 * e - 1); rn = root(e, 1 - 2 * e)
    u = U(e, r); un = U(e, rn)
    out["dec"][s] = {"r": mp.nstr(r, 60), "U_formula": mp.nstr(u, 60), "r_null": mp.nstr(rn, 60), "U_null": mp.nstr(un, 60),
                     "null_minus_formula": mp.nstr(un - u, 10)}
    print(f"eps={s}: r={mp.nstr(r, 30)}  U_formula={mp.nstr(u, 55)}  U_null={mp.nstr(un, 30)}  diff={mp.nstr(un - u, 6)}")
out["calibration"] = {}                                   # toy / calibration: eps = 1/2 -> (1/4) log2 7 exactly (r = 1);
for s in ("1/2", "1/3"):                                  # eps = 1/3 -> referee's solver value (REFEREE-X-1.md:98)
    e = mp.mpf(mp.fraction(*[int(v) for v in s.split("/")]))
    r = mp.mpf(1) if s == "1/2" else root(e, 2 * e - 1)
    out["calibration"][s] = {"r": mp.nstr(r, 60), "U_formula": mp.nstr(U(e, r), 60)}
out["calibration"]["1/2"]["minus_quarter_log2_7"] = mp.nstr(U(mp.mpf(1) / 2, mp.mpf(1)) - mp.log(7, 2) / 4, 5)
out["calibration"]["1/3"]["minus_referee_solver"] = mp.nstr(U(mp.mpf(1) / 3, root(mp.mpf(1) / 3, -mp.mpf(1) / 3)) - mp.mpf("0.9034930400936163131501394425759241448011"), 5)
print("calibration:", out["calibration"])
cnt = mp.log(3, 2) / 4
out["counting"] = {"channel": "rll12bec:1/2", "k": 1, "blocks": ["00", "01", "10"], "N": 3, "U_pred": mp.nstr(cnt, 60),
                   "U_null_N4": "0.5"}
print("counting law (1,2)-RLL BEC(1/2) k=1: N = 3, U_pred = (1/4) log2 3 =", mp.nstr(cnt, 55))
json.dump(out, open(sys.argv[1], "w"), indent=1)
