# Referee-8 independent check of Lemma 3 (PROOF-IRR): which integer polynomials k of degree N = n+m have the same
# coefficient autocorrelation ("fingerprint") as f = a x^(n+m) + b x^n + c x^m + d, for ALL real 0 < m < n at once.
#
# Formulation (different from lj_enum.py and from the SMT check):
#  * BOTTOM-UP: classes of equal exponent difference are peeled off from the SMALLEST difference upwards (the set
#    attaining the smallest remaining difference is a non-empty subset of the nesting-minimal remaining pairs).
#  * feasibility of each node = an exact LP (own Fraction simplex, Bland's rule) "maximise the smallest slack t";
#    every LP answer is CERTIFIED: feasible -> the primal point is re-checked exactly on the raw constraints;
#    infeasible -> the dual vector is re-checked exactly (y >= 0, A^T y >= c, b.y = 0), i.e. a Farkas certificate.
#  * exponents p_i, m, n are real unknowns; no factorisation, no bound on m, n.
# usage: python r8_minfirst.py a b c d [n2m]
import sys, itertools, time
from fractions import Fraction as F

def simplex(A, b, c):
    """max c.x s.t. A x <= b, x >= 0, b >= 0. returns (opt, x, y)."""
    R, C = len(A), len(c)
    T = [[F(v) for v in A[i]] + [F(1) if j == i else F(0) for j in range(R)] + [F(b[i])] for i in range(R)]
    z = [F(-v) for v in c] + [F(0)] * R + [F(0)]
    basis = [C + i for i in range(R)]
    while True:
        e = next((j for j in range(C + R) if z[j] < 0), None)
        if e is None:
            break
        best, l = None, None
        for i in range(R):
            if T[i][e] > 0:
                r = T[i][-1] / T[i][e]
                if best is None or r < best or (r == best and basis[i] < basis[l]):
                    best, l = r, i
        assert l is not None, "unbounded"
        pv = T[l][e]
        T[l] = [v / pv for v in T[l]]
        for i in range(R):
            if i != l and T[i][e] != 0:
                fct = T[i][e]
                T[i] = [u - fct * v for u, v in zip(T[i], T[l])]
        fct = z[e]
        z = [u - fct * v for u, v in zip(z, T[l])]
        basis[l] = e
    x = [F(0)] * C
    for i, bv in enumerate(basis):
        if bv < C:
            x[bv] = T[i][-1]
    y = z[C:C + R]
    return z[-1], x, y

NLP = [0, 0, 0]

class Sys:
    """variables: p_1..p_(t-2), m, n, t  (p_0 = 0, p_(t-1) = m+n). constraints: lin == 0 or lin >= t (strict > 0)."""
    def __init__(self, t):
        self.t = t; self.nv = (t - 2) + 2
        self.eq = []; self.gt = []
    def copy(self):
        s = Sys(self.t); s.eq = list(self.eq); s.gt = list(self.gt); return s
    def P(self, i):
        v = [0] * self.nv
        if i == 0: return v
        if i == self.t - 1:
            v[self.nv - 2] = 1; v[self.nv - 1] = 1; return v
        v[i - 1] = 1; return v
    def M(self): v = [0] * self.nv; v[self.nv - 2] = 1; return v
    def N(self): v = [0] * self.nv; v[self.nv - 1] = 1; return v
    def diff(self, pr):
        return [x - y for x, y in zip(self.P(pr[1]), self.P(pr[0]))]
    def feasible(self):
        """exists x with eq.x = 0, gt.x > 0 ?  certified either way."""
        nv = self.nv; A = []; b = []
        for e in self.eq:
            A.append(list(e) + [0]); b.append(0)
            A.append([-v for v in e] + [0]); b.append(0)
        for g in self.gt:
            A.append([-v for v in g] + [1]); b.append(0)
        A.append(self.N() + [0]); b.append(1)            # normalisation n <= 1
        c = [0] * nv + [1]
        opt, x, y = simplex(A, b, c)
        NLP[0] += 1
        # NOTE: x >= 0 is a valid restriction (p_i > 0, m > 0, n > 0, t >= 0 at any strict solution after scaling)
        if opt > 0:
            assert all(v >= 0 for v in x)
            for e in self.eq: assert sum(F(u) * v for u, v in zip(e, x[:nv])) == 0
            for g in self.gt: assert sum(F(u) * v for u, v in zip(g, x[:nv])) >= x[nv] > 0
            NLP[1] += 1
            return True, x[:nv]
        assert opt == 0
        assert all(v >= 0 for v in y)
        for j in range(nv + 1):
            assert sum(y[i] * A[i][j] for i in range(len(A))) >= c[j]
        assert sum(y[i] * b[i] for i in range(len(A))) == 0
        NLP[2] += 1
        return False, None

def sub(u, v): return [x - y for x, y in zip(u, v)]

def vectors(a, d, norm):
    """all coefficient vectors (high to low is irrelevant: listed low to high) with k_0 k_top = a d, sum sq = norm, top > 0."""
    out = []
    for top in range(1, norm):
        if (a * d) % top: continue
        low = a * d // top
        rest = norm - top * top - low * low
        if rest < 0: continue
        def comps(r):
            if r == 0: yield (); return
            v = 1
            while v * v <= r:
                for tail in comps(r - v * v):
                    yield (v,) + tail
                    yield (-v,) + tail
                v += 1
        for mid in comps(rest):
            out.append((low,) + mid + (top,))
    return sorted(set(out))

def run(a, b, c, d, mode, log):
    # f = a x^(m+n) + b x^n + c x^m + d ; fingerprint
    norm = a * a + b * b + c * c + d * d
    fp = {"m": a * b + c * d, "n": a * c + b * d, "n-m": b * c}
    if mode == "n2m":
        fp = {"m": a * b + c * d + b * c, "n": a * c + b * d}
    leaves = []; nodes = [0]
    for vec in vectors(a, d, norm):
        t = len(vec)
        if t < 2: continue
        S0 = Sys(t)
        for i in range(t - 1): S0.gt.append(S0.diff((i, i + 1)))
        S0.gt.append(S0.M()); S0.gt.append(sub(S0.N(), S0.M()))
        if mode == "lt": S0.gt.append(sub([2 * v for v in S0.M()], S0.N()))      # n < 2m
        elif mode == "gt": S0.gt.append(sub(S0.N(), [2 * v for v in S0.M()]))    # n > 2m
        else: S0.eq.append(sub(S0.N(), [2 * v for v in S0.M()]))
        ok, _ = S0.feasible()
        if not ok: continue
        allp = [(i, j) for i in range(t) for j in range(i + 1, t) if not (i == 0 and j == t - 1)]
        spec = {"m": S0.M(), "n": S0.N(), "n-m": sub(S0.N(), S0.M())}
        def rec(S, R, used, last, trail):
            nodes[0] += 1
            if not R:
                if all((s in used) or fp[s] == 0 for s in fp):
                    ok, x = S.feasible()
                    assert ok
                    forced = None
                    if S.t == 4:
                        forced = True
                        for lin in (sub(S.P(1), S.M()), sub(S.M(), S.P(1)), sub(S.P(2), S.N()), sub(S.N(), S.P(2))):
                            S3 = S.copy(); S3.gt.append(lin)
                            if S3.feasible()[0]: forced = False
                    leaves.append((vec, mode, list(trail), x, forced))
                return
            Rs = set(R)
            mins = [pr for pr in R if not any(q != pr and pr[0] <= q[0] and q[1] <= pr[1] for q in Rs)]
            for r in range(1, len(mins) + 1):
                for Acl in itertools.combinations(mins, r):
                    w = sum(vec[i] * vec[j] for i, j in Acl)
                    roles = []
                    if w == 0: roles.append(None)
                    for s in fp:
                        if s not in used and fp[s] != 0 and fp[s] == w: roles.append(s)
                    if not roles: continue
                    for role in roles:
                        S2 = S.copy()
                        d0 = S2.diff(Acl[0])
                        for pr in Acl[1:]: S2.eq.append(sub(S2.diff(pr), d0))
                        if role is not None: S2.eq.append(sub(d0, spec[role]))
                        if last is not None: S2.gt.append(sub(d0, last))
                        for pr in mins:
                            if pr not in Acl: S2.gt.append(sub(S2.diff(pr), d0))
                        ok, _ = S2.feasible()
                        if not ok: continue
                        rec(S2, [q for q in R if q not in Acl], used | ({role} if role else set()), d0,
                            trail + [(Acl, role)])
        rec(S0, allp, frozenset(), None, [])
    return leaves, nodes[0]

def describe(vec, x, t):
    nv = len(x); m, n = x[nv - 2], x[nv - 1]
    p = [F(0)] + list(x[:t - 2]) + [m + n]
    return "k(low..high)=%s  sample: m=%s n=%s p=%s" % (list(vec), m, n, [str(v) for v in p])

if __name__ == "__main__":
    a, b, c, d = [int(v) for v in sys.argv[1:5]]
    modes = ["n2m"] if len(sys.argv) > 5 else ["lt", "gt"]
    t0 = time.time()
    print("f = %d x^(n+m) + %d x^n + %d x^m + %d ; norm %d ; modes %s" % (a, b, c, d, a*a+b*b+c*c+d*d, modes))
    vs = vectors(a, d, a*a+b*b+c*c+d*d)
    print("coefficient vectors (top > 0):", len(vs), " by length:", {L: sum(1 for v in vs if len(v) == L) for L in sorted(set(len(v) for v in vs))})
    tot = 0
    for mode in modes:
        leaves, nodes = run(a, b, c, d, mode, None)
        tot += nodes
        print("mode %s: nodes %d, leaves %d" % (mode, nodes, len(leaves)))
        for vec, md, trail, x, forced in leaves:
            t = len(vec)
            # is the leaf f or its mirror?  f low..high = (d, c, b, a) at exponents (0, m, n, N); f* = (a, b, c, d) at (0, m, n, N)
            nv = len(x); m, n = x[nv - 2], x[nv - 1]
            p = [F(0)] + list(x[:t - 2]) + [m + n]
            tag = "OTHER"
            if t == 4 and p[1] == m and p[2] == n:
                if tuple(vec) == (d, c, b, a) or tuple(vec) == (-d, -c, -b, -a): tag = "= +-f"
                if tuple(vec) == (a, b, c, d) or tuple(vec) == (-a, -b, -c, -d): tag = "= +-f*"
            print("  LEAF [%s] %s  classes=%d positions_forced_p1=m_p2=n=%s" % (tag, describe(vec, x, t), len(trail), forced))
            if tag != "OTHER":
                # positions forced?  add p_1 != m or p_2 != n and re-test: must be infeasible in this leaf's system
                pass
    print("LP calls %d (feasible %d, infeasible-with-Farkas-certificate %d); all certificates verified exactly" % tuple(NLP))
    print("total nodes %d ; %.1f s" % (tot, time.time() - t0))
