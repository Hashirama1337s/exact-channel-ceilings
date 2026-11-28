"""irr_control.py - controls for PROOF-IRR (not evidence for the theorem; the proof does not use this file).

(A) exact factorisation scan (python-flint), every pair 1 <= m < n <= NMAX, coprime or not:
      P_(m,n) = x^(n+m) + x^n - 2 x^m - 1,   M_(m,n) = x^(n+m) + x^n - x^m - 2,
    and for coprime pairs also G_(m,n) and G_(-m,n) of PROOF-D.  Theorem A predicts: P, M irreducible whenever
    n != 2m.  (n = 2m is covered by Theorem A too, through the --n2m mode; it is listed separately.)
(B) brute force, independent of lj_enum.py: for every pair 1 <= m < n, n != 2m, m+n <= NB, every integer vector k of
    degree m+n with k(0) != 0 and sum of squares 7 is tested for k k* = f f*; expected survivors: +-f, +-f* only.
(C) teeth for (B): same search for f = x^8 + x^7 + x - 1 (sum of squares 4) must find a k that is not +-f, +-f*
    (Mills' exceptional quadrinomial; its factorisation is printed).
usage: irr_control.py NMAX NB
"""
import sys, math, time, itertools
from flint import fmpz_poly

NMAX, NB = int(sys.argv[1]), int(sys.argv[2])
x = fmpz_poly([0, 1])
one = fmpz_poly([1])


def is_irr(P):
    c, fac = P.factor()
    return sum(mult for f, mult in fac if f.degree() > 0) == 1


t0 = time.time()
cnt = {'P': 0, 'M': 0, 'G+': 0, 'G-': 0}
bad = {'P': [], 'M': [], 'G+': [], 'G-': []}
n2m = []
for n in range(2, NMAX + 1):
    for m in range(1, n):
        P = x ** (n + m) + x ** n - 2 * x ** m - 1
        M = x ** (n + m) + x ** n - x ** m - 2
        if n == 2 * m:
            n2m.append((m, n, is_irr(P), is_irr(M)))
            continue
        for name, pol in (('P', P), ('M', M)):
            cnt[name] += 1
            if not is_irr(pol):
                bad[name].append((m, n))
        if math.gcd(m, n) == 1:
            Gp = x ** n * (one + x) ** m - (one + 2 * x) ** m
            Gm = x ** n * (one + 2 * x) ** m - (one + x) ** m
            for name, pol in (('G+', Gp), ('G-', Gm)):
                assert pol.degree() == n + m
                cnt[name] += 1
                if not is_irr(pol):
                    bad[name].append((m, n))
print(f"(A) NMAX={NMAX}: tested {cnt}; reducible {bad}; sec={time.time() - t0:.1f}")
print("    n = 2m cases (m, n, P irreducible, M irreducible), first 12:", n2m[:12])
print("    n = 2m: P reducible for m in", [m for m, n, p, q in n2m if not p], "; M reducible for m in",
      [m for m, n, p, q in n2m if not q])


def autocorr(k):
    """dict d -> sum k_i k_(i+d), d >= 0, for a dict exponent -> coefficient"""
    out = {}
    items = list(k.items())
    for e1, c1 in items:
        for e2, c2 in items:
            if e2 >= e1:
                out[e2 - e1] = out.get(e2 - e1, 0) + c1 * c2
    return {d: v for d, v in out.items() if v != 0}


def all_k(N, S, prod):
    """all k (dict) of degree N, k(0) != 0, sum squares S, k_0 k_N = prod, k_N > 0"""
    for top in range(1, math.isqrt(S) + 1):
        if prod % top:
            continue
        bot = prod // top
        rest = S - top * top - bot * bot
        if rest < 0:
            continue
        # multisets of squares summing to rest
        def parts(rem, lo):
            if rem == 0:
                yield ()
                return
            for a in range(lo, math.isqrt(rem) + 1):
                for tail in parts(rem - a * a, a):
                    yield (a,) + tail
        for mags in parts(rest, 1):
            r = len(mags)
            if r > N - 1:
                continue
            for posn in itertools.combinations(range(1, N), r):
                for perm in set(itertools.permutations(mags)):
                    for signs in itertools.product((1, -1), repeat=r):
                        k = {0: bot, N: top}
                        for p, a, s in zip(posn, perm, signs):
                            k[p] = a * s
                        yield k


def brute(fd):
    N = max(fd)
    S = sum(c * c for c in fd.values())
    target = autocorr(fd)
    fstar = {N - e: c for e, c in fd.items()}
    sols = []
    for k in all_k(N, S, fd[0] * fd[N]):
        if autocorr(k) == target:
            sols.append(k)
    other = []
    for k in sols:
        neg = {e: -c for e, c in k.items()}
        if k in (fd, fstar) or neg in (fd, fstar):
            continue
        other.append(k)
    return len(sols), other


t0 = time.time()
tested = 0
others = []
for N in range(3, NB + 1):
    for m in range(1, N):
        n = N - m
        if not (m < n) or n == 2 * m:
            continue
        for name, fd in (('P', {N: 1, n: 1, m: -2, 0: -1}), ('M', {N: 1, n: 1, m: -1, 0: -2})):
            ns, oth = brute(fd)
            tested += 1
            if ns != 2 or oth:
                others.append((name, m, n, ns, oth))
print(f"(B) NB={NB}: {tested} polynomials; each must have exactly 2 solutions k with k_N > 0 (f or -f*, up to sign) "
      f"and no other: violations {others}; sec={time.time() - t0:.1f}")
fd = {8: 1, 7: 1, 1: 1, 0: -1}
ns, oth = brute(fd)
f8 = x ** 8 + x ** 7 + x - 1
print(f"(C) teeth x^8+x^7+x-1: solutions {ns}, not +-f/+-f*: {oth}; factorisation {f8.factor()}")
print("DONE")
