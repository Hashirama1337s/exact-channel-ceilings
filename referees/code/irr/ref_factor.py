"""ref_factor.py - referee-7 own controls (python-flint + sympy), not the seat's irr_control.py.
(A) exact factorisation, all 1 <= m < n <= NMAX (n = 2m included): P, M; coprime pairs: G+, G-.
(B) Lemma 0 link, exact: for coprime (m, n) small, Res_w(Q(w), x - w^m) must equal +-G(x) up to a rational factor
    (Q = P for m > 0 with G+, Q = M with x -> 1/x^... handled as: for m<0, r = w^(-M), so Res_w(M(w), x w^M - 1)).
(C) eps formula: eps = p/q, degree n+|m| vs 2 max(p, q-p)/gcd(q,2), all q <= 40.
(D) teeth: x^8 + x^7 + x - 1 must be reducible; non-monic form 2w^(n+M)+w^n-w^M-1 irreducible iff M family is.
usage: ref_factor.py NMAX
"""
import sys, math, time
from flint import fmpz_poly
import sympy as sp

NMAX = int(sys.argv[1])
X = fmpz_poly([0, 1])
ONE = fmpz_poly([1])


def nfac(pol):
    c, fac = pol.factor()
    return sum(e for g, e in fac if g.degree() > 0)


t0 = time.time()
cnt = {"P": 0, "M": 0, "Gp": 0, "Gm": 0, "Mrev": 0}
red = {"P": [], "M": [], "Gp": [], "Gm": [], "Mrev": []}
n2m = 0
for n in range(2, NMAX + 1):
    for m in range(1, n):
        n2m += (n == 2 * m)
        fam = {"P": X ** (n + m) + X ** n - 2 * X ** m - 1, "M": X ** (n + m) + X ** n - X ** m - 2,
               "Mrev": 2 * X ** (n + m) + X ** n - X ** m - 1}
        if math.gcd(m, n) == 1:
            fam["Gp"] = X ** n * (ONE + X) ** m - (ONE + 2 * X) ** m
            fam["Gm"] = X ** n * (ONE + 2 * X) ** m - (ONE + X) ** m
        for name, pol in fam.items():
            assert pol.degree() == n + m
            cnt[name] += 1
            if nfac(pol) != 1:
                red[name].append((m, n))
print(f"(A) NMAX={NMAX}: tested {cnt} (pairs with n = 2m included: {n2m}); reducible {red}; sec {time.time() - t0:.1f}")

x, w = sp.symbols("x w")
bad = []
nb = 0
for n in range(2, 9):
    for m in range(1, n):
        if math.gcd(m, n) != 1:
            continue
        Pw = w ** (n + m) + w ** n - 2 * w ** m - 1
        Gp = sp.expand(x ** n * (1 + x) ** m - (1 + 2 * x) ** m)
        R = sp.Poly(sp.resultant(Pw, x - w ** m, w), x)
        q, rem = sp.div(R, sp.Poly(Gp, x))
        okp = rem.is_zero and q.degree() == 0
        Mw = w ** (n + m) + w ** n - w ** m - 2
        Gm = sp.expand(x ** n * (1 + 2 * x) ** m - (1 + x) ** m)
        R2 = sp.Poly(sp.resultant(Mw, x * w ** m - 1, w), x)
        q2, rem2 = sp.div(R2, sp.Poly(Gm, x))
        okm = rem2.is_zero and q2.degree() == 0
        nb += 2
        if not (okp and okm):
            bad.append((m, n, okp, okm))
print(f"(B) resultant link Q(w) -> G(r), coprime pairs n <= 8: {nb} checks, failures {bad}")

bad = []
nc = 0
for q in range(2, 41):
    for p in range(1, q):
        if math.gcd(p, q) != 1:
            continue
        th = sp.Rational(2 * p - q, q)
        m, n = th.p, th.q
        nc += 1
        if n + abs(m) != sp.Rational(2 * max(p, q - p), math.gcd(q, 2)):
            bad.append((p, q))
print(f"(C) eps = p/q, q <= 40: {nc} values, n+|m| = 2 max(p,q-p)/gcd(q,2) failures {bad}")
t8 = X ** 8 + X ** 7 + X - 1
print(f"(D) teeth x^8+x^7+x-1 factors: {t8.factor()}")
print("DONE")
