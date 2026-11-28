"""lj_enum.py - exact enumeration for the Ljunggren-type step of PROOF-IRR.

Object.  f(x) = cN x^(m+n) + cn x^n + cm x^m + c0  with REAL exponents 0 < m < n, n != 2m
(four distinct exponents 0 < m < n < N = m+n).  We list ALL "polynomials" k = sum_i k_i x^(p_i),
0 = p_0 < p_1 < ... < p_(t-1) = N, k_i nonzero integers, with
        k(x) k(1/x) = f(x) f(1/x)                                   (*)
For such k: sum k_i^2 = sum c^2 and k_0 k_(t-1) = c0 cN.  So the coefficient vectors form a finite list and
only the positions p_1..p_(t-2) (and m, n) are unknown.  (*) says: for every d > 0,
        sum over pairs i<j with p_j - p_i = d of k_i k_j  =  coefficient of x^d in f(x) f(1/x),
and the right side is  A_m at d=m, A_n at d=n, A_(n-m) at d=n-m, A_N at d=N, zero elsewhere, with
        A_m = cN cn + cm c0,  A_n = cN cm + cn c0,  A_(n-m) = cn cm,  A_N = cN c0.

Method (exhaustive, exact rational arithmetic, no floating point).
Pairs (i,j) are partially ordered by dominance: (i,j) >= (i',j') iff i <= i' and j >= j'; a dominated pair has a
strictly smaller difference.  Process differences in decreasing order: the set A of remaining pairs attaining the
largest remaining difference is a nonempty subset of the dominance-maximal remaining pairs.  Its weight
s(A) = sum k_i k_j must be 0 (then the pairs of A have equal differences) or equal to the coefficient of a
not-yet-used target difference T in {m, n, n-m} (then every pair of A has difference T).  The pair (0,t-1) is the
unique pair with difference N and is removed first.  Every such choice adds linear equations in
(p_1..p_(t-2), m, n).  A branch is cut when the equations together with the strict inequalities
        0 < p_1 < ... < p_(t-2) < m+n,   0 < m < n
(and: the class just removed is strictly larger than the dominance-maximal pairs left) have no real solution;
this is decided exactly by Fourier-Motzkin elimination over Q.  Only necessary conditions are used, so the
list of surviving leaves is a superset of the true solution cells; nothing can be lost.
A leaf is a linear space L of solutions.  It is reported as
   GENERIC  if m and n stay independent on L (then positions are printed as forms in m, n), or
   RATIO    if L forces m : n to one value (then that coprime pair is printed).

usage: lj_enum.py cN cn cm c0 [--n2m] [--weakcut] [--tree file.txt] [--out file.json]
  --n2m      the excluded case n = 2m (differences m and n-m coincide)
  --weakcut  control: cut only on forced coincidences of neighbouring positions; inequalities tested at leaves only
  --tree     write every branch decision (class, weight, role, go / CUT) to a text file
"""
import sys, json, itertools, time
from fractions import Fraction as Fr
from math import gcd, isqrt

WEAK = False
N2M = False
TREE = None


# ---------- exact linear algebra on forms (tuples of Fraction) ----------
class Space:
    """equalities E y = 0 kept in reduced row echelon form; dim = number of variables"""
    def __init__(self, dim, rows=None):
        self.dim = dim
        self.rows = rows or []          # list of (pivot, tuple)

    def reduce(self, v):
        v = list(v)
        for piv, r in self.rows:
            c = v[piv]
            if c:
                for i in range(self.dim):
                    v[i] -= c * r[i]
        return tuple(v)

    def add(self, v):
        """return new Space with v = 0 added"""
        v = self.reduce(v)
        piv = next((i for i, c in enumerate(v) if c), None)
        if piv is None:
            return self
        inv = 1 / v[piv]
        v = tuple(c * inv for c in v)
        rows = []
        for p, r in self.rows:
            c = r[piv]
            if c:
                r = tuple(r[i] - c * v[i] for i in range(self.dim))
            rows.append((p, r))
        rows.append((piv, v))
        return Space(self.dim, rows)


def normint(v):
    """scale a rational vector by a positive rational to a primitive integer vector"""
    den = 1
    for c in v:
        den = den * c.denominator // gcd(den, c.denominator)
    w = [int(c * den) for c in v]
    g = 0
    for c in w:
        g = gcd(g, abs(c))
    if g > 1:
        w = [c // g for c in w]
    return tuple(w)


def fm_feasible(ineqs, dim):
    """exact Fourier-Motzkin: is {y : a.y > 0 for all a in ineqs} nonempty?  ineqs: integer tuples."""
    cur = set(ineqs)
    zero = tuple([0] * dim)
    if zero in cur:
        return False
    for var in range(dim):
        pos = [a for a in cur if a[var] > 0]
        neg = [a for a in cur if a[var] < 0]
        nxt = set(a for a in cur if a[var] == 0)
        for a in pos:
            for b in neg:
                c = [a[var] * (-b[i]) + (-b[var]) * a[i] for i in range(dim)]
                # = a[var]*(-b) ... positive combination: (-b[var])*a + a[var]*b
                c = [(-b[var]) * a[i] + a[var] * b[i] for i in range(dim)]
                g = 0
                for x in c:
                    g = gcd(g, abs(x))
                if g == 0:
                    return False
                nxt.add(tuple(x // g for x in c))
        cur = nxt
    return True


def feasible(space, forms):
    """is there y with space equalities and form.y > 0 for all forms?"""
    red = []
    for f in forms:
        r = space.reduce(f)
        if not any(r):
            return False
        red.append(normint(r))
    return fm_feasible(red, space.dim)


# ---------- the enumeration ----------
def coefficient_vectors(c):
    """all integer vectors k (length t >= 2, all entries nonzero) with sum k^2 = sum c^2, k_0 k_top = c0 cN, k_top > 0"""
    cN, cn, cm, c0 = c
    S = cN * cN + cn * cn + cm * cm + c0 * c0
    prod = c0 * cN
    out = []
    for top in range(1, isqrt(S) + 1):
        if prod % top:
            continue
        bot = prod // top
        rest = S - top * top - bot * bot
        if rest < 0:
            continue

        def parts(rem):
            if rem == 0:
                yield ()
                return
            for a in range(1, isqrt(rem) + 1):
                for sgn in (1, -1):
                    for tail in parts(rem - a * a):
                        yield (sgn * a,) + tail
        for mid in parts(rest):
            out.append((bot,) + mid + (top,))      # index 0 = constant term, last = leading term
    return sorted(set(out), key=lambda k: (len(k), k))


def enumerate_k(kvec, targets, stats):
    """targets: dict name -> coefficient (nonzero only), names in {'m','n','n-m'}; returns list of leaves"""
    t = len(kvec)
    nv = t - 2 + 2                      # p_1..p_(t-2), m, n
    IM, IN = t - 2, t - 1

    def unit(i):
        v = [Fr(0)] * nv
        v[i] = Fr(1)
        return tuple(v)

    def sub(a, b):
        return tuple(x - y for x, y in zip(a, b))
    zero = tuple([Fr(0)] * nv)
    em, en = unit(IM), unit(IN)
    pos = [zero] + [unit(i) for i in range(t - 2)] + [tuple(x + y for x, y in zip(em, en))]
    tform = {'m': em, 'n': en, 'n-m': sub(en, em)}
    base = [sub(pos[i + 1], pos[i]) for i in range(t - 1)] + [em, sub(en, em)]
    pairs = [(i, j) for i in range(t) for j in range(i + 1, t) if (i, j) != (0, t - 1)]
    diff = {pq: sub(pos[pq[1]], pos[pq[0]]) for pq in pairs}
    wt = {pq: kvec[pq[0]] * kvec[pq[1]] for pq in pairs}
    leaves = []

    def maximal(rem):
        return [a for a in rem if not any(b != a and b[0] <= a[0] and b[1] >= a[1] for b in rem)]

    def rec(space, rem, used, ineqs, trace):
        stats['nodes'] += 1
        if not rem:
            if len(used) == len(targets):
                leaves.append((space, trace))
            return
        mx = maximal(rem)
        for r in range(1, len(mx) + 1):
            for A in itertools.combinations(mx, r):
                s = sum(wt[a] for a in A)
                options = []
                if s == 0:
                    options.append(None)
                else:
                    for name, coef in targets.items():
                        if name not in used and coef == s:
                            options.append(name)
                for opt in options:
                    sp = space
                    d0 = diff[A[0]]
                    for a in A[1:]:
                        sp = sp.add(sub(diff[a], d0))
                    if opt is not None:
                        sp = sp.add(sub(d0, tform[opt]))
                    # the class is strictly larger than the other dominance-maximal pairs
                    new_in = ineqs + [sub(d0, diff[b]) for b in mx if b not in A]
                    if opt is None:
                        # a cancelling class is not at a target difference still to come... (not used: necessary
                        # conditions only)
                        pass
                    if WEAK:
                        # control mode: cut only when an equation forces two neighbouring positions together
                        # (or m = 0 or n = m); the full inequality test is applied at the leaves only
                        ok = all(any(sp.reduce(b)) for b in base)
                        new_in = []
                    else:
                        ok = feasible(sp, base + new_in)
                    if TREE is not None:
                        TREE.write(f"{'  ' * len(trace)}k={kvec} class={list(A)} weight={s} "
                                   f"as={'cancel' if opt is None else opt} -> {'go' if ok else 'CUT (no real solution)'}\n")
                    if not ok:
                        stats['cut'] += 1
                        continue
                    rest = [a for a in rem if a not in A]
                    rec(sp, rest, used | ({opt} if opt else set()), new_in,
                        trace + [(opt or '0', A)])

    start = Space(nv)
    if N2M:
        start = start.add(sub(en, tuple(2 * c for c in em)))      # n = 2m
    rec(start, pairs, frozenset(), [], [])
    if WEAK:
        leaves = [(sp, tr) for sp, tr in leaves if feasible(sp, base)]
    return leaves, (pos, IM, IN, nv, base)


def describe(space, ctx):
    pos, IM, IN, nv, base = ctx
    rm = space.reduce(tuple(Fr(1) if i == IM else Fr(0) for i in range(nv)))
    rn = space.reduce(tuple(Fr(1) if i == IN else Fr(0) for i in range(nv)))
    if N2M:
        i0 = next(i for i in range(nv) if rm[i])
        out = []
        for p in pos[1:-1]:
            r = space.reduce(p)
            a = r[i0] / rm[i0]
            out.append((a, Fr(0)) if all(r[q] == a * rm[q] for q in range(nv)) else None)
        return 'GENERIC', out
    # are rm, rn proportional?
    ratio = None
    prop = True
    for i in range(nv):
        for j in range(nv):
            if rm[i] * rn[j] - rm[j] * rn[i] != 0:
                prop = False
    if prop:
        i = next(i for i in range(nv) if rn[i])
        ratio = rm[i] / rn[i]
        return 'RATIO', ratio
    # generic: positions as forms in (m, n) if determined
    forms = []
    for p in pos[1:-1]:
        r = space.reduce(p)
        # determined by m,n iff r in span(rm, rn): solve
        found = None
        idx = [(i, j) for i in range(nv) for j in range(nv) if rm[i] * rn[j] - rm[j] * rn[i] != 0][0]
        i, j = idx
        det = rm[i] * rn[j] - rm[j] * rn[i]
        a = (r[i] * rn[j] - r[j] * rn[i]) / det
        b = (rm[i] * r[j] - rm[j] * r[i]) / det
        if all(r[q] == a * rm[q] + b * rn[q] for q in range(nv)):
            found = (a, b)
        forms.append(found)
    return 'GENERIC', forms


def main():
    args = sys.argv[1:]
    out = None
    if '--out' in args:
        out = args[args.index('--out') + 1]
        args = args[:args.index('--out')]
    global WEAK, N2M, TREE
    if '--tree' in args:
        TREE = open(args[args.index('--tree') + 1], 'w')
        del args[args.index('--tree'):args.index('--tree') + 2]
    WEAK = '--weakcut' in args
    N2M = '--n2m' in args
    args = [a for a in args if a not in ('--weakcut', '--n2m')]
    c = tuple(int(a) for a in args[:4])
    cN, cn, cm, c0 = c
    if N2M:
        # n = 2m: the differences m and n-m coincide, exponents 0 < m < 2m < 3m
        targets = {'m': cN * cn + cm * c0 + cn * cm, 'n': cN * cm + cn * c0}
    else:
        targets = {'m': cN * cn + cm * c0, 'n': cN * cm + cn * c0, 'n-m': cn * cm}
    targets = {k: v for k, v in targets.items() if v != 0}
    t0 = time.time()
    print(f"mode: {'n = 2m' if N2M else 'n != 2m'}; cuts: {'weak (control)' if WEAK else 'Fourier-Motzkin'}")
    print(f"f = {cN} x^(m+n) + {cn} x^n + {cm} x^m + {c0};  0 < m < n (real exponents)")
    print(f"targets: N: {cN * c0}, " + ", ".join(f"{k}: {v}" for k, v in targets.items()))
    kvs = coefficient_vectors(c)
    print(f"coefficient vectors k (constant term first, leading term last, leading > 0): {len(kvs)}")
    result = {'f': c, 'targets': targets, 'vectors': len(kvs), 'leaves': []}
    tot = {'nodes': 0, 'cut': 0}
    for kv in kvs:
        stats = {'nodes': 0, 'cut': 0}
        leaves, ctx = enumerate_k(kv, targets, stats)
        tot['nodes'] += stats['nodes']
        tot['cut'] += stats['cut']
        seen = set()
        for space, trace in leaves:
            kind, info = describe(space, ctx)
            if kind == 'RATIO':
                key = (kind, str(info))
                txt = f"m/n = {info}"
            else:
                key = (kind, str(info))
                txt = "positions p_1.. = " + ", ".join(
                    "free" if ab is None else f"({ab[0]})m+({ab[1]})n" for ab in info)
            if key in seen:
                continue
            seen.add(key)
            print(f"  LEAF k={kv}: {kind}: {txt}")
            result['leaves'].append({'k': kv, 'kind': kind, 'info': txt})
        if len(kv) <= 4 or leaves:
            pass
    print(f"search nodes {tot['nodes']}, branches cut {tot['cut']}, leaves listed {len(result['leaves'])}, "
          f"sec {time.time() - t0:.1f}")
    print("DONE")
    if out:
        with open(out, 'w') as fh:
            json.dump(result, fh, indent=1, default=str)


if __name__ == '__main__':
    main()
