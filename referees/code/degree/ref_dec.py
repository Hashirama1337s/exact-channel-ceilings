"""referee-6 independent check of Theorem D2 at eps never used by the lane (3/13, 5/9), own model, no lab code.
Dicode erasure, order 1. Triple law mu(x0 x1 x2) on 8 triples (NOT assumed symmetric).
(1) closed form: x:y:z = 1:2r:2r^2, r = positive root of r (1+r)^theta = (1+2r)^theta; U = H(Y_t|Y_(t-1)) - h(eps) bits.
(2) full-space KKT at 50 digits: g(w) = -sum_{o1,o2} P(o1|x0x1) P(o2|x1x2) log2 T(o2|o1) - h(eps); a potential h on the 4 states (x0x1)
    with g(x0x1x2) + h(x1x2) - h(x0x1) = rho for all 8 triples must exist (all cycles tie), rho = U.
(3) brute-force maximisation over all second-order Markov inputs (4 free transition probabilities), random starts, float.
(4) wrong-formula null: the same with r from theta -> eps (r (1+r)^eps = (1+2r)^eps) must FAIL the KKT check."""
import itertools, random, math
import mpmath as mp
mp.mp.dps = 50
TR = list(itertools.product((0, 1), repeat=3))

def stats(mu, e):
    Q = {}
    for w in TR:
        for o1, p1 in ((w[1] - w[0], 1 - e), ('E', e)):
            for o2, p2 in ((w[2] - w[1], 1 - e), ('E', e)):
                Q[(o1, o2)] = Q.get((o1, o2), 0) + mu[w] * p1 * p2
    Qc = {}
    for (q, o), v in Q.items():
        Qc[q] = Qc.get(q, 0) + v
    return Q, Qc

def U_of(mu, e, lg):
    Q, Qc = stats(mu, e)
    mass = sum(mu.values())
    H = -sum(v * lg(v / Qc[q]) for (q, o), v in Q.items() if v > 0)
    return (H + mass * (e * lg(e) + (1 - e) * lg(1 - e))) / mass

def closed(e, theta):
    f = lambda r: mp.log(r) + theta * (mp.log(1 + r) - mp.log(1 + 2 * r))
    r = mp.findroot(f, mp.mpf(1))
    assert r > 0
    x, y, z = mp.mpf(1), 2 * r, 2 * r * r
    mu = {}
    for w in TR:
        key = min(w, tuple(1 - t for t in w))
        mu[w] = {(0, 0, 0): x, (0, 0, 1): y, (0, 1, 1): y, (0, 1, 0): z}[key]
    return r, mu

def kkt(mu, e):
    lg = lambda v: mp.log(v, 2)
    Q, Qc = stats(mu, e)
    T = {k: v / Qc[k[0]] for k, v in Q.items()}
    he = -(e * lg(e) + (1 - e) * lg(1 - e))
    g = {}
    for w in TR:
        s = mp.mpf(0)
        for o1, p1 in ((w[1] - w[0], 1 - e), ('E', e)):
            for o2, p2 in ((w[2] - w[1], 1 - e), ('E', e)):
                s -= p1 * p2 * lg(T[(o1, o2)])
        g[w] = s - he
    # potentials: h(00)=0; unknowns h(01),h(10),h(11),rho ; 8 equations
    st = [(0, 0), (0, 1), (1, 0), (1, 1)]
    A = mp.zeros(8, 4); b = mp.zeros(8, 1)
    for i, w in enumerate(TR):
        cur, nxt = (w[0], w[1]), (w[1], w[2])
        for j, s_ in enumerate(st[1:]):
            A[i, j] = (1 if nxt == s_ else 0) - (1 if cur == s_ else 0)
        A[i, 3] = -1
        b[i] = -g[w]
    sol = mp.lu_solve(A, b)          # least squares for the overdetermined system
    res = mp.norm(A * sol - b, mp.inf)
    return sol[3], res, min(T.values()), max(T.values())

def brute(e, seed, tries=6):
    import scipy.optimize as so
    rnd = random.Random(seed); best = (-1, None)
    ef = float(e)
    def neg(p):
        if any(v <= 1e-9 or v >= 1 - 1e-9 for v in p):
            return 10.0
        # states (x0,x1); p[2*x0+x1] = P(x2=1 | x0 x1)
        import numpy as np
        P = np.zeros((4, 4))
        for a in (0, 1):
            for b_ in (0, 1):
                P[2 * a + b_, 2 * b_ + 1] = p[2 * a + b_]; P[2 * a + b_, 2 * b_] = 1 - p[2 * a + b_]
        wv, V = np.linalg.eig(P.T)
        pi = np.real(V[:, np.argmin(abs(wv - 1))]); pi = pi / pi.sum()
        mu = {}
        for w in TR:
            pp = p[2 * w[0] + w[1]]
            mu[w] = pi[2 * w[0] + w[1]] * (pp if w[2] == 1 else 1 - pp)
        return -U_of(mu, ef, math.log2)
    for _ in range(tries):
        x0 = [rnd.uniform(0.1, 0.9) for _ in range(4)]
        rr = so.minimize(neg, x0, method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-15, "maxiter": 20000, "maxfev": 20000})
        if -rr.fun > best[0]:
            best = (-rr.fun, list(rr.x))
    return best

for (num, den) in [(3, 13), (5, 9)]:
    e = mp.mpf(num) / den; theta = 2 * e - 1
    r, mu = closed(e, theta)
    U = U_of(mu, e, lambda v: mp.log(v, 2))
    rho, res, tmin, tmax = kkt(mu, e)
    print(f"eps={num}/{den} theta={mp.nstr(theta, 8)} r={mp.nstr(r, 30)}")
    print(f"   closed-form U = {mp.nstr(U, 40)}")
    print(f"   full-space KKT: rho = {mp.nstr(rho, 40)}  residual = {mp.nstr(res, 3)}  |rho-U| = {mp.nstr(abs(rho - U), 3)}  T in ({mp.nstr(tmin, 5)}, {mp.nstr(tmax, 5)})")
    try:
        bU, bp = brute(e, 7)
        print(f"   brute-force max over 2nd-order Markov inputs (float, 6 starts): {bU:.12f}  diff to closed form {float(U) - bU:.2e}  p={['%.6f' % v for v in bp]}")
        # closed-form transition probabilities for comparison: P(1|00)=y/(x+y), P(1|01)=y/(y+z), P(1|10)=z/(y+z), P(1|11)=x/(x+y)
        x, y, z = 1, 2 * r, 2 * r * r
        print("   closed-form p =", [mp.nstr(v, 7) for v in (y / (x + y), y / (y + z), z / (y + z), x / (x + y))])
    except Exception as ex:
        print("   brute force skipped:", repr(ex)[:200])
    # null: wrong exponent (eps where theta belongs)
    r2, mu2 = closed(e, e)
    rho2, res2, _, _ = kkt(mu2, e)
    print(f"   NULL (theta -> eps): KKT residual = {mp.nstr(res2, 3)} (must be far from 0)")
