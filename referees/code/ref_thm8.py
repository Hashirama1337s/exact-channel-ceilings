"""Referee seat: symbolic elimination from arXiv:1911.02113 Theorem 8, system (20) (as transcribed in the lane's
src/thm8_check_posthoc.py; the overbars are lost in the lab text copy, so the transcription is checked numerically here).
Minimise (1/4) log2(1/(2 a c d (1-a))) s.t.
  g1 = 2 d (1-c) - a^2 >= 0,  g2 = a^3 - 2 (1-a) c d >= 0,  g3 = 4 b (1-c)^2 (1-d) - a^2 (1-a) c >= 0,
  g4 = 32 b^2 (1-b) (1-c)^2 (1-d)^2 - a c^2 d^2 (1-a)^2 >= 0.
Assumption tested numerically first: at the minimiser g2 = g3 = g4 = 0, g1 > 0, so the value is -log2 a and a is maximal
on the curve {g2 = g3 = g4 = 0}; Lagrange: det d(g2,g3,g4)/d(b,c,d) = 0.   Then eliminate b, d, c exactly."""
import sys, json, time
HERE_ = __import__("os").path.dirname(__import__("os").path.abspath(__file__))
import sympy as sp, mpmath as mp
sys.dont_write_bytecode = True
t0 = time.time()
a, b, c, d = sp.symbols("a b c d")
g1 = 2 * d * (1 - c) - a ** 2
g2 = a ** 3 - 2 * (1 - a) * c * d
g3 = 4 * b * (1 - c) ** 2 * (1 - d) - a ** 2 * (1 - a) * c
g4 = 32 * b ** 2 * (1 - b) * (1 - c) ** 2 * (1 - d) ** 2 - a * c ** 2 * d ** 2 * (1 - a) ** 2
J = sp.Matrix([[sp.diff(g, v) for v in (b, c, d)] for g in (g2, g3, g4)]).det()
# numeric check at the lane's 420-digit point (read-only use of the result file as a comparator)
R = json.load(open(HERE_ + "/../../results/icf/result_icf_main.json"))
mp.mp.dps = 390
Tf = dict(zip(R["k3"]["T_free_ctx"], [mp.mpf(x) for x in R["k3"]["T_free"]]))
num = {a: Tf["000"], d: 1 - Tf["001"], b: Tf["010"], c: 1 - Tf["011"]}
ev = lambda e: sp.lambdify((a, b, c, d), e, "mpmath")(num[a], num[b], num[c], num[d])
print("at the lane's order-3 point: g1 =", mp.nstr(ev(g1), 8), " g2 =", mp.nstr(ev(g2), 5), " g3 =", mp.nstr(ev(g3), 5),
      " g4 =", mp.nstr(ev(g4), 5), " detJ =", mp.nstr(ev(J), 5), flush=True)
# eliminate d (g2 is linear in d), then b (g3 linear in b)
dsol = a ** 3 / (2 * (1 - a) * c)
bsol = sp.together((a ** 2 * (1 - a) * c / (4 * (1 - c) ** 2 * (1 - d))).subs(d, dsol))
E1 = sp.numer(sp.together(g4.subs(b, bsol).subs(d, dsol)))
E2 = sp.numer(sp.together(J.subs(b, bsol).subs(d, dsol)))
E1 = sp.Poly(sp.expand(E1), a, c); E2 = sp.Poly(sp.expand(E2), a, c)
print("E1 degrees (a, c):", E1.degree(a), E1.degree(c), " E2 degrees:", E2.degree(a), E2.degree(c), flush=True)


def sqf_factors(P, gens):
    return [f for f, e in sp.factor_list(P.as_expr(), *gens)[1]]


F1 = sqf_factors(E1, (a, c)); F2 = sqf_factors(E2, (a, c))
pick = lambda Fs: [f for f in Fs if abs(sp.lambdify((a, c), f, "mpmath")(num[a], num[c])) < mp.mpf(10) ** -300]
P1, P2 = pick(F1), pick(F2)
print("factors of E1:", len(F1), "vanishing at the point:", len(P1), "| factors of E2:", len(F2), "vanishing:", len(P2), flush=True)
assert len(P1) == 1 and len(P2) == 1
p1 = sp.Poly(P1[0], a, c); p2 = sp.Poly(P2[0], a, c)
print("vanishing factors: degrees (a,c)", (p1.degree(a), p1.degree(c)), (p2.degree(a), p2.degree(c)), flush=True)
out = {}
for name, elim, keep, val in (("a", c, a, num[a]), ("c", a, c, num[c])):
    res = sp.resultant(p1.as_expr(), p2.as_expr(), elim)
    fl = sp.factor_list(res, keep)
    print(f"resultant eliminating {elim}: degree {sp.Poly(res, keep).degree()}, factors (degree, multiplicity):",
          [(sp.Poly(f, keep).degree(), e) for f, e in fl[1]], f"  t = {time.time() - t0:.1f} s", flush=True)
    for f, e in fl[1]:
        cs = [int(x) for x in sp.Poly(f, keep).all_coeffs()]
        if abs(mp.polyval(cs, val)) < mp.mpf(10) ** -300:
            print(f"  factor vanishing at {name}_3: degree {len(cs) - 1}, irreducible over Q (sympy): {sp.Poly(f, keep).is_irreducible}")
            print("  coefficients high to low:", cs)
            out[name] = cs
PH = json.load(open(HERE_ + "/../../results/icf/posthoc_minpoly.json"))
neg = lambda L: [-x for x in L]
print("MATCH a: lane degree-25 polynomial == mine (up to sign):", out.get("a") in (PH["a"], neg(PH["a"])))
# lane's T_011 polynomial is for 1 - c: substitute x -> 1 - x
x = sp.symbols("x")
lane_c = sp.Poly(sum(co * (1 - x) ** (25 - i) for i, co in enumerate(PH["T_011"])), x)
lc = [int(v) for v in lane_c.all_coeffs()]
print("MATCH c: lane T_011 polynomial at 1 - x == mine (up to sign):", out.get("c") in (lc, neg(lc)))
json.dump(out, open(HERE_ + "/out_thm8_polys.json", "w"))
print("seconds", time.time() - t0)
