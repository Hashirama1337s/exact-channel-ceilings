# Referee-8, faster driver for r8_minfirst.py: same search, same certified LP answers, but the equalities are
# eliminated exactly (Fraction RREF) before the LP, and each coefficient vector is run separately with progress.
# usage: python r8_fast.py a b c d MODE[lt|gt|n2m] [i0 i1]   (vector index slice, default all)
import sys, time
from fractions import Fraction as F
import r8_minfirst as m

def rref(rows, nv):
    R = [[F(v) for v in r] for r in rows]
    piv = []; r = 0
    for c in range(nv):
        k = next((i for i in range(r, len(R)) if R[i][c] != 0), None)
        if k is None: continue
        R[r], R[k] = R[k], R[r]
        pv = R[r][c]; R[r] = [v / pv for v in R[r]]
        for i in range(len(R)):
            if i != r and R[i][c] != 0:
                f = R[i][c]; R[i] = [u - f * v for u, v in zip(R[i], R[r])]
        piv.append(c); r += 1
        if r == len(R): break
    return R[:r], piv

def feasible(self):
    nv = self.nv
    R, piv = rref(self.eq, nv) if self.eq else ([], [])
    free = [j for j in range(nv) if j not in piv]
    # x_piv[i] = - sum_{j free} R[i][j] x_j
    def red(g):
        out = {j: F(g[j]) for j in free}
        for i, pc in enumerate(piv):
            if g[pc] != 0:
                for j in free:
                    if R[i][j] != 0: out[j] -= g[pc] * R[i][j]
        return [out[j] for j in free]
    A = []; b = []
    for g in self.gt:
        A.append([-v for v in red(g)] + [1]); b.append(0)
    A.append(red(self.N()) + [0]); b.append(1)
    c = [0] * len(free) + [1]
    opt, z, y = m.simplex(A, b, c)
    m.NLP[0] += 1
    if opt > 0:
        x = [F(0)] * nv
        for j, v in zip(free, z[:len(free)]): x[j] = v
        for i, pc in enumerate(piv): x[pc] = -sum(R[i][j] * x[j] for j in free)
        for e in self.eq: assert sum(F(u) * v for u, v in zip(e, x)) == 0          # exact re-check on the RAW system
        for g in self.gt: assert sum(F(u) * v for u, v in zip(g, x)) >= z[len(free)] > 0
        m.NLP[1] += 1
        return True, x
    assert opt == 0
    assert all(v >= 0 for v in y)
    for j in range(len(free) + 1):
        assert sum(y[i] * A[i][j] for i in range(len(A))) >= c[j]                  # Farkas certificate, exact
    assert sum(y[i] * b[i] for i in range(len(A))) == 0
    m.NLP[2] += 1
    return False, None

m.Sys.feasible = feasible

if __name__ == "__main__":
    a, b, c, d = [int(v) for v in sys.argv[1:5]]
    mode = sys.argv[5]
    vs = m.vectors(a, d, a*a + b*b + c*c + d*d)
    i0, i1 = (int(sys.argv[6]), int(sys.argv[7])) if len(sys.argv) > 7 else (0, len(vs))
    print("f = %d x^(n+m) + %d x^n + %d x^m + %d ; mode %s ; vectors %d (running %d..%d)" % (a, b, c, d, mode, len(vs), i0, i1), flush=True)
    t0 = time.time(); tot = 0; nleaf = 0; other = 0
    for idx in range(i0, i1):
        vec = vs[idx]
        m.vectors = lambda *args, vec=vec: [vec]
        leaves, nodes = m.run(a, b, c, d, mode, None)
        tot += nodes
        print("vec %d %s: nodes %d leaves %d  (%.0f s)" % (idx, list(vec), nodes, len(leaves), time.time() - t0), flush=True)
        for vec_, md, trail, x, forced in leaves:
            t = len(vec_); nv = len(x); mm, nn = x[nv - 2], x[nv - 1]
            p = [F(0)] + list(x[:t - 2]) + [mm + nn]
            tag = "OTHER"
            if t == 4 and p[1] == mm and p[2] == nn:
                if tuple(vec_) in ((d, c, b, a), (-d, -c, -b, -a)): tag = "= +-f"
                if tuple(vec_) in ((a, b, c, d), (-a, -b, -c, -d)): tag = "= +-f*"
            if tag == "OTHER" or forced is not True: other += 1
            nleaf += 1
            print("  LEAF [%s] %s classes=%d positions_forced=%s" % (tag, m.describe(vec_, x, t), len(trail), forced), flush=True)
    print("SUMMARY mode %s vectors %d..%d: nodes %d, leaves %d, leaves that are not (+-f or +-f* with forced positions): %d" % (mode, i0, i1, tot, nleaf, other))
    print("LP calls %d (feasible %d, infeasible with exact Farkas certificate %d)" % tuple(m.NLP))
    print("DONE %.1f s" % (time.time() - t0), flush=True)
