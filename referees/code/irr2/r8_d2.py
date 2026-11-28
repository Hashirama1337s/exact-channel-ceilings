# Referee-8 own check of Theorem D2 (a): direct concave maximisation of F over ALL stationary 3-window laws
# (no symmetry assumed), compared with the closed form and the 1 : 2r : 2r^2 law. Own model, scipy SLSQP + mpmath.
import itertools, math, numpy as np, mpmath as mp
from scipy.optimize import minimize, brentq
W = list(itertools.product((0, 1), repeat=3))
def F(mu, e):
    Q = {}
    for w, m in zip(W, mu):
        for o1, p1 in ((w[1] - w[0], 1 - e), ('E', e)):
            for o2, p2 in ((w[2] - w[1], 1 - e), ('E', e)):
                Q[(o1, o2)] = Q.get((o1, o2), 0.0) + m * p1 * p2
    Qc = {}
    for (q, o), v in Q.items(): Qc[q] = Qc.get(q, 0.0) + v
    H = -sum(v * math.log2(v / Qc[q]) for (q, o), v in Q.items() if v > 0)
    h = -(e * math.log2(e) + (1 - e) * math.log2(1 - e))
    return H - h
def solve(e, seed):
    rng = np.random.default_rng(seed)
    cons = [{'type': 'eq', 'fun': lambda m: sum(m) - 1}]
    for a in (0, 1):
        for b in (0, 1):
            cons.append({'type': 'eq', 'fun': (lambda m, a=a, b=b: sum(m[i] for i, w in enumerate(W) if (w[0], w[1]) == (a, b)) - sum(m[i] for i, w in enumerate(W) if (w[1], w[2]) == (a, b)))})
    x0 = rng.dirichlet(np.ones(8))
    r = minimize(lambda m: -F(m, e), x0, constraints=cons, bounds=[(1e-9, 1)] * 8, method='SLSQP', options={'ftol': 1e-15, 'maxiter': 2000})
    return -r.fun, r.x
mp.mp.dps = 40
for (p, q, certU) in [(3, 11, "0.973677752484408758332761016043380633367"), (7, 12, "0.595776655195139276617313836275367912654"),
                      (3, 13, "1.02136132134326016531114058756402617690"), (4, 7, None), (9, 10, None), (1, 3, None)]:
    e = p / q; th = 2 * e - 1
    r = mp.findroot(lambda r: mp.log(r) + (2 * mp.mpf(p) / q - 1) * (mp.log(1 + r) - mp.log(1 + 2 * r)), 1.0)
    eps = mp.mpf(p) / q
    U = (1 - eps) * (eps * mp.log(1 + 4 * r + 2 * r * r, 2) - (2 * eps - 1) * mp.log(1 + 2 * r, 2))
    best = max((solve(e, s) for s in range(4)), key=lambda t: t[0])
    mu = dict(zip(W, best[1]))
    rr = float(r); D = 2 + 8 * rr + 4 * rr * rr
    claim = {w: {(0, 0, 0): 1, (0, 0, 1): 2 * rr, (0, 1, 1): 2 * rr, (0, 1, 0): 2 * rr * rr}[min(w, tuple(1 - t for t in w))] / D for w in W}
    Fclaim = F([claim[w] for w in W], e)
    print("eps=%d/%d r=%s closed-form U=%s" % (p, q, mp.nstr(r, 15), mp.nstr(U, 30)))
    print("   F(claimed law)=%.13f  SLSQP max over all stationary laws=%.13f  diff=%.1e  cert-U diff=%s" % (
        Fclaim, best[0], best[0] - Fclaim, mp.nstr(abs(U - mp.mpf(certU)), 3) if certU else "n/a"))
    # T(0|-1) = (1-eps)/(1+r) check from the claimed law
    Q = {}
    for w in W:
        for o1, p1 in ((w[1] - w[0], 1 - e), ('E', e)):
            for o2, p2 in ((w[2] - w[1], 1 - e), ('E', e)):
                Q[(o1, o2)] = Q.get((o1, o2), 0.0) + claim[w] * p1 * p2
    qm = sum(v for (a, b), v in Q.items() if a == -1)
    print("   T(0|-1)=%.12f  (1-eps)/(1+r)=%.12f" % (Q[(-1, 0)] / qm, (1 - e) / (1 + rr)))
