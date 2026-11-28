"""Referee seat: EXACT check of the order-3 optimum and of the order-3 = order-4 tie over the number field
K = Q[x]/(m), m = the degree-25 polynomial of a_3 (from ref_thm8.py: symbolic elimination, not PSLQ).
Formulation differs from the lane's (no tight set from a certificate, no h):
 A. T in K^4: c = root in K of gcd(p1, p2) in K[c]; d = a^3/(2(1-a)c); b = a^2(1-a)c/(4(1-c)^2(1-d)).
 B. order-3 primal law nu* (support read from the referee's own float primal solve): exact linear solve over K:
    shift-invariant, mass 1, output conditional law == T.  Unique?  Positive (interval evaluation at a_3)?
 C. order-3 dual side by weak duality: every simple cycle of the de Bruijn graph on 4-windows (all enumerated) has mean
    reward <= -log2 a: strict ones by interval arithmetic; the others by an EXACT monomial identity in K.
    => U_3 = -log2 a_3 exactly (B gives >=, C gives <=).
 D. tie: a law nu' on 6-windows with both 5-window marginals == nu* and output order-3 Markov with table T:
    exact rank / consistency over K, positivity by intervals.  => U_4 >= F_4(nu') = F_3(nu*) = U_3 >= U_4."""
import sys, json, time
from fractions import Fraction as Fr
import numpy as np, mpmath as mp, sympy as sp
from mpmath import iv
from flint import fmpq_poly, fmpq
sys.dont_write_bytecode = True
HERE_ = __import__("os").path.dirname(__import__("os").path.abspath(__file__)); sys.path.insert(0, HERE_)
import refchan as RC
t0 = time.time()
P = json.load(open(HERE_ + "/out_thm8_polys.json"))
MP = fmpq_poly(P["a"][::-1]); DEG = 25
ZERO = fmpq_poly([0]); ONE = fmpq_poly([1]); X = fmpq_poly([0, 1])
red = lambda x: x % MP
kmul = lambda x, y: (x * y) % MP


def kinv(x):
    g, s_, t_ = x.xgcd(MP)
    assert g.degree() == 0, "not invertible"
    r = (s_ * fmpq_poly([1 / g[0]])) % MP
    assert kmul(r, x) == ONE
    return r


def kpow(x, n):
    r = ONE
    while n:
        if n & 1:
            r = kmul(r, x)
        x = kmul(x, x); n >>= 1
    return r


iszero = lambda x: x == ZERO
# ---- real embedding: isolate a_3 ----
mp.mp.dps = 320; iv.dps = 320
cs = [int(v) for v in P["a"]]
a3 = mp.findroot(lambda z: mp.polyval(cs, z), mp.mpf("0.68397074684775839"))
eps = mp.mpf(10) ** -300
ivpoly = lambda z: sum((iv.mpf(co) * z ** (DEG - i) for i, co in enumerate(cs)), iv.mpf(0))
slo, shi = ivpoly(iv.mpf(a3 - eps)), ivpoly(iv.mpf(a3 + eps))
assert (slo.b < 0 < shi.a) or (shi.b < 0 < slo.a), "root not isolated"
AI = iv.mpf([a3 - eps, a3 + eps])
print("a_3 isolated:", mp.nstr(a3, 50), flush=True)


def emb(x):
    """interval value of a K element at a = a_3"""
    tot = iv.mpf(0)
    for i in range(x.degree(), -1, -1):
        q = x[i]
        tot = tot * AI + iv.mpf(int(q.p)) / iv.mpf(int(q.q))
    return tot


# ---- A. T in K ----
a, b, c, d = sp.symbols("a b c d")
g2 = a ** 3 - 2 * (1 - a) * c * d
g3 = 4 * b * (1 - c) ** 2 * (1 - d) - a ** 2 * (1 - a) * c
g4 = 32 * b ** 2 * (1 - b) * (1 - c) ** 2 * (1 - d) ** 2 - a * c ** 2 * d ** 2 * (1 - a) ** 2
J = sp.Matrix([[sp.diff(g, v) for v in (b, c, d)] for g in (g2, g3, g4)]).det()
dsol = a ** 3 / (2 * (1 - a) * c)
bsol = sp.together((a ** 2 * (1 - a) * c / (4 * (1 - c) ** 2 * (1 - d))).subs(d, dsol))
E1 = sp.expand(sp.numer(sp.together(g4.subs(b, bsol).subs(d, dsol))))
E2 = sp.expand(sp.numer(sp.together(J.subs(b, bsol).subs(d, dsol))))


def to_Kc(expr):
    """polynomial in (a, c) -> list of K coefficients in c, high to low"""
    out = []
    for co in sp.Poly(expr, c).all_coeffs():
        out.append(red(fmpq_poly([int(v) for v in sp.Poly(co, a).all_coeffs()][::-1])))
    return out


def strip(p):
    while p and iszero(p[0]):
        p = p[1:]
    return p


def prem(p, q):
    p = p[:]; li = kinv(q[0])
    while len(p) >= len(q):
        f = kmul(p[0], li)
        for i in range(len(q)):
            p[i] = red(p[i] - kmul(f, q[i]))
        p = strip(p[1:]) if iszero(p[0]) else None
        if p is None:
            raise SystemExit("prem bug")
        if not p:
            break
    return p


u, v = strip(to_Kc(E1)), strip(to_Kc(E2))
while v:
    u, v = v, prem(u, v)
print("gcd(E1, E2) in K[c]: degree", len(u) - 1, f" t = {time.time() - t0:.1f} s", flush=True)
assert len(u) == 2, "c is not a single element of K by this route"
Kc = kmul(red(fmpq_poly([0]) - u[1]), kinv(u[0]))
Ka = red(X)
Kd = kmul(kpow(Ka, 3), kinv(kmul(fmpq_poly([2]) * (ONE - Ka), Kc)))
Kb = kmul(kmul(kmul(kpow(Ka, 2), ONE - Ka), Kc), kinv(kmul(fmpq_poly([4]) * kpow(ONE - Kc, 2), ONE - Kd)))
T0 = {(0, 0, 0): Ka, (0, 0, 1): ONE - Kd, (0, 1, 0): Kb, (0, 1, 1): ONE - Kc}
for q in list(T0):
    T0[RC.comp(q)] = ONE - T0[q]
print("T(0|000), T(0|001), T(0|010), T(0|011) at a_3:", [mp.nstr(emb(T0[q]).mid, 30) for q in ((0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1))], flush=True)
for q, t in T0.items():
    e = emb(t); assert e.a > 0 and e.b < 1, "T entry not in (0,1)"
ref = json.load(open(HERE_ + "/../../results/icf/result_icf_main.json"))["k3"]
dmax = max(abs(emb(T0[tuple(int(ch) for ch in ctx)]).mid - mp.mpf(val)) for ctx, val in zip(ref["T_free_ctx"], ref["T_free"]))
print("max |T (exact, embedded) - lane 420-digit T| =", mp.nstr(dmax, 5), flush=True)


# ---- exact linear algebra over K ----
def rref(rows, ncol):
    """rows: lists of K elements, augmented (ncol unknowns + 1). Returns (rank of A, rank of [A|b], solution or None)."""
    rows = [r[:] for r in rows]; piv = []; r0 = 0
    for col in range(ncol + 1):
        pr = next((i for i in range(r0, len(rows)) if not iszero(rows[i][col])), None)
        if pr is None:
            continue
        rows[r0], rows[pr] = rows[pr], rows[r0]
        inv = kinv(rows[r0][col]); rows[r0] = [kmul(inv, x) for x in rows[r0]]
        for i in range(len(rows)):
            if i != r0 and not iszero(rows[i][col]):
                f = rows[i][col]; rows[i] = [red(x - kmul(f, y)) for x, y in zip(rows[i], rows[r0])]
        piv.append(col); r0 += 1
    rankA = sum(1 for p_ in piv if p_ < ncol); rankAb = len(piv)
    sol = None
    if rankA == rankAb == ncol:
        sol = [rows[i][ncol] for i in range(ncol)]
    return rankA, rankAb, sol


Kq = lambda fr: fmpq_poly([fmpq(fr.numerator, fr.denominator)])


def cond_rows(wins, nctx):
    """rows forcing: output conditional law of sum_w nu(w) P(.|w) equals T with the last 3 outputs as context."""
    rows = []
    for q in RC.all_windows(nctx):
        row = []
        for w in wins:
            law = RC.out_law(w)
            p0 = law.get(q + (0,), Fr(0)); p1 = law.get(q + (1,), Fr(0))
            row.append(red(Kq(p0) - T0[q[-3:]] * Kq(p0 + p1)))
        rows.append(row + [ZERO])
    return rows


# ---- B. order-3 primal law ----
import cvxpy as cp
W5 = RC.all_windows(5); Y4 = RC.all_windows(4); yi = {y: i for i, y in enumerate(Y4)}
Mf = np.zeros((32, 16)); sw = np.zeros(32)
for i, w in enumerate(W5):
    for ys, pr in RC.out_law(w).items():
        Mf[i, yi[ys]] = float(pr)
    sw[i] = float(w[-1] != w[-2])
nu = cp.Variable(32, nonneg=True); Af = np.zeros((16, 32))
for i, w in enumerate(W5):
    Af[yi[w[:-1]], i] += 1; Af[yi[w[1:]], i] -= 1
Cf = np.zeros((16, 16))
for y in Y4:
    for bb in (0, 1):
        Cf[yi[y], yi[y[:-1] + (bb,)]] = 1
prob = cp.Problem(cp.Maximize(-cp.sum(cp.rel_entr(Mf.T @ nu, Cf @ (Mf.T @ nu))) / np.log(2) - sw @ nu), [cp.sum(nu) == 1, Af @ nu == 0])
prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-13, tol_gap_rel=1e-13, tol_feas=1e-13)
S3 = [w for i, w in enumerate(W5) if nu.value[i] > 1e-7]
print("order-3 float primal: U_3 =", f"{prob.value:.13f}", " support size", len(S3), ":", " ".join(RC.s(w) for w in S3), flush=True)
rows = [[ONE] * len(S3) + [ONE]]
for z in Y4:
    rows.append([Kq(Fr(int(w[:-1] == z) - int(w[1:] == z))) for w in S3] + [ZERO])
rows += cond_rows(S3, 3)
rA, rAb, sol = rref(rows, len(S3))
print(f"B. order-3 law: {len(rows)} equations, {len(S3)} unknowns, rank A = {rA}, rank [A|b] = {rAb} (exact over K)", f" t = {time.time() - t0:.1f} s", flush=True)
assert sol is not None, "order-3 law not unique/consistent"
NU3 = dict(zip(S3, sol)); ev3 = {w: emb(x) for w, x in NU3.items()}
print("   masses:", {RC.s(w): mp.nstr(e.mid, 8) for w, e in ev3.items()}, " min lower bound", mp.nstr(min(e.a for e in ev3.values()), 8), flush=True)
assert all(e.a > 0 for e in ev3.values())

# ---- C. order-3 dual side: all simple cycles ----
iv.dps = 60
TI = {}
iv.dps = 320
for q, t in T0.items():
    TI[q] = emb(t)
RHO = -iv.log(AI) / iv.log(2)


def gI(w):
    tot = iv.mpf(0)
    for ys, pr in RC.out_law(w).items():
        t = TI[ys[:3]]; t = t if ys[3] == 0 else 1 - t
        tot -= iv.mpf(pr.numerator) / pr.denominator * iv.log(t) / iv.log(2)
    return tot - (1 if w[-1] != w[-2] else 0)


GI = {w: gI(w) for w in W5}
cycles = []


def dfs(start, path, seen):
    for bit in (0, 1):
        nxt = path[-1][1:] + (bit,)
        if nxt == start:
            cycles.append(path[:])
        elif nxt > start and nxt not in seen:
            seen.add(nxt); dfs(start, path + [nxt], seen); seen.discard(nxt)


for n0 in Y4:
    dfs(n0, [n0], {n0})
exact_tight = []; worst = None; bad = 0
for cyc in cycles:
    edges = [cyc[i] + (cyc[(i + 1) % len(cyc)][-1],) for i in range(len(cyc))]
    gap = sum((GI[e] for e in edges), iv.mpf(0)) / len(edges) - RHO
    lab = "".join(str(n[0]) for n in cyc)
    if gap.b < -mp.mpf(10) ** -100:
        if worst is None or gap.b > worst[1]:
            worst = (lab, gap.b)
        continue
    if gap.a > 0:
        bad += 1; print("   VIOLATING cycle", lab, mp.nstr(gap.a, 8)); continue
    # exact: prod over edges, outputs of T^(16 P) * 2^(16 switches) == a^(16 n)
    lhs = ONE; nsw = 0
    for e in edges:
        nsw += int(e[-1] != e[-2])
        for ys, pr in RC.out_law(e).items():
            t = T0[ys[:3]]; t = t if ys[3] == 0 else ONE - t
            ex = pr * 16; assert ex.denominator == 1
            lhs = kmul(lhs, kpow(t, int(ex)))
    lhs = kmul(lhs, fmpq_poly([2 ** (16 * nsw)]))
    ok = lhs == kpow(Ka, 16 * len(edges))
    exact_tight.append((lab, ok))
print(f"C. simple cycles on 4-windows: {len(cycles)}; certified strictly below rho: {len(cycles) - len(exact_tight) - bad}; "
      f"violating: {bad}; candidates for equality, checked by exact monomial identity in K (input cycle, identity holds):", exact_tight)
print("   largest strict cycle:", worst[0], " mean - rho <=", mp.nstr(worst[1], 10), f" t = {time.time() - t0:.1f} s", flush=True)
tight_ok = bad == 0 and all(ok for _, ok in exact_tight)
print("   => mmc(T) = -log2 a_3 exactly:", tight_ok, flush=True)
# support windows of nu* must lie on tight cycles for F_3(nu*) = rho; equivalent exact check: T is the conditional law of
# nu* (B) and  sum_w nu*(w) g_T(w) = rho  <=> nu* is a convex combination of tight cycles.  Decompose exactly:
tw = set()
for lab, ok in exact_tight:
    n = len(lab)
    for i in range(n):
        tw.add(tuple(int(lab[(i + j) % n]) for j in range(5)))
print("   windows on exactly-tight simple cycles:", len(tw), "; support of nu* inside that set:", set(S3) <= tw, flush=True)

# ---- D (TEETH COPY): one table entry moved by 1/1000 before the lift system; must be INCONSISTENT ----
T0[(0, 1, 0)] = red(T0[(0, 1, 0)] + fmpq_poly([fmpq(1, 1000)])); T0[(1, 0, 1)] = ONE - T0[(0, 1, 0)]
S3set = set(S3)
W6 = [w for w in RC.all_windows(6) if w[:5] in S3set and w[1:] in S3set]
rows = []
for v5 in S3:
    rows.append([Kq(Fr(int(w[:5] == v5))) for w in W6] + [NU3[v5]])
    rows.append([Kq(Fr(int(w[1:] == v5))) for w in W6] + [NU3[v5]])
rows += cond_rows(W6, 4)
rA, rAb, sol = rref(rows, len(W6))
print(f"D. lift 3->4: {len(rows)} equations, {len(W6)} unknowns, rank A = {rA}, rank [A|b] = {rAb} (exact over K)", f" t = {time.time() - t0:.1f} s", flush=True)
if sol is None and rA == rAb:
    print("   consistent but not unique in this formulation (rank deficit", len(W6) - rA, ")")
elif sol is None:
    print("   INCONSISTENT over K: no such law")
else:
    ev = {w: emb(x) for w, x in zip(W6, sol)}
    pos = {RC.s(w): mp.nstr(e.mid, 8) for w, e in ev.items()}
    print("   unique exact solution; masses:", pos)
    print("   min lower bound", mp.nstr(min(e.a for e in ev.values()), 8), " zero entries (exact):", [RC.s(w) for w, x in zip(W6, sol) if iszero(x)],
          " negative:", [RC.s(w) for w, e in ev.items() if e.b < 0])
    print("   TIE PROVED (exact over K, given A-C):", bool(tight_ok and set(S3) <= tw and all((e.a > 0) or iszero(x) for (w, e), x in zip(ev.items(), sol))))
print("seconds", time.time() - t0)
