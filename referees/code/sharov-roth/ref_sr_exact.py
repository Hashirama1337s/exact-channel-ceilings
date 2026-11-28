# Exact-rational evaluation of the printed Sharov-Roth ISIT 2015 Thm 2.1 functional
#   S = H(Y_{zeta+1} | Y_2..Y_zeta, X_1) - Pr(X_2 != X_1)      (Ising, p = 1/2)
# for a stationary order-mu Markov input with RATIONAL switch probabilities (th snapped to denominator 10^6).
# Stationary law solved exactly (Fractions, Gaussian elimination); joint law of (X_1, Y_2..Y_{zeta+1}) exact;
# entropies enclosed with mpmath interval arithmetic. Prints a rigorous interval for S.
import sys, itertools, math
from fractions import Fraction as F
import numpy as np
from mpmath import iv
iv.prec = 200

th = np.load(sys.argv[1]); zeta = int(sys.argv[2]); DEN = 10 ** 6
mu = int(round(math.log2(2 * len(th)))); M = 1 << mu
q = [F(int(round(float(t) * DEN)), DEN) for t in th]
def sw(z): return q[min(z, M - 1 - z)]
# exact stationary law: pi P = pi, sum pi = 1
A = [[F(0)] * M for _ in range(M)]
for z in range(M):
    last = z & 1
    for a in (0, 1):
        p = sw(z) if a != last else 1 - sw(z)
        A[((z << 1) | a) & (M - 1)][z] += p      # row = target, col = source  (P^T)
for i in range(M): A[i][i] -= 1
A[-1] = [F(1)] * M; b = [F(0)] * (M - 1) + [F(1)]
for c in range(M):  # Gauss-Jordan
    r = next(r for r in range(c, M) if A[r][c] != 0)
    A[c], A[r] = A[r], A[c]; b[c], b[r] = b[r], b[c]
    inv = 1 / A[c][c]; A[c] = [v * inv for v in A[c]]; b[c] *= inv
    for r in range(M):
        if r != c and A[r][c] != 0:
            f = A[r][c]; A[r] = [x - f * y for x, y in zip(A[r], A[c])]; b[r] -= f * b[c]
pi = b
assert sum(pi) == 1 and min(pi) >= 0
pt = sum(pi[z] * sw(z) for z in range(M))
joint = {}
for z in range(M):
    if pi[z] == 0: continue
    for ext in itertools.product((0, 1), repeat=zeta):
        p = pi[z]; cur = z; xs = [z & 1]
        for a in ext:
            s = sw(cur); p *= s if a != (cur & 1) else 1 - s
            cur = ((cur << 1) | a) & (M - 1); xs.append(a)
        if p == 0: continue
        free = [xs[j + 1] != xs[j] for j in range(zeta)]
        nf = sum(free)
        for coins in itertools.product((0, 1), repeat=nf):
            it = iter(coins); y = tuple(next(it) if free[j] else xs[j + 1] for j in range(zeta))
            key = (z & 1,) + y
            joint[key] = joint.get(key, F(0)) + p / (1 << nf)
assert sum(joint.values()) == 1
marg = {}
for k_, v in joint.items(): marg[k_[:-1]] = marg.get(k_[:-1], F(0)) + v
def Hiv(d):
    s = iv.mpf(0)
    for v in d.values():
        if v > 0:
            x = iv.mpf(v.numerator) / iv.mpf(v.denominator); s -= x * iv.log(x)
    return s / iv.log(iv.mpf(2))
S = Hiv(joint) - Hiv(marg) - iv.mpf(pt.numerator) / iv.mpf(pt.denominator)
print("exact-rational input (den 1e6) mu=%d zeta=%d: S in [%s, %s]" % (mu, zeta, iv.nstr(iv.mpf(S.a), 15), iv.nstr(iv.mpf(S.b), 15)))
print("  Pr(X2 != X1) = %s ~ %.10f" % (pt, float(pt)))
print("  switch probs:", [str(v) for v in q])
