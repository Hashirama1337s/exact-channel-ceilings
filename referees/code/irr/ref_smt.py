"""ref_smt.py - referee-7 independent check of PROOF-IRR Lemma 3 (does NOT import or reuse lj_enum.py).

Formulation (different from the seat's branch-and-cut): one quantifier-free linear-real-arithmetic formula per
coefficient vector, decided by an SMT solver (exact rational simplex).

f = cN x^(m+n) + cn x^n + cm x^m + c0, REAL exponents 0 < m < n (scale fixed by m = 1; NO assumption n != 2m:
coincidences among the differences of f are handled by the formula itself).
k = sum_i k_i x^(p_i), 0 = p_0 < p_1 < ... < p_(t-1) = m+n, k_i nonzero integers.
Identity k(x) k(1/x) = f(x) f(1/x) for real exponents  <=>  for every real d > 0
      sum_{pairs e of k, diff(e) = d} w_e  =  sum_{pairs g of f, diff(g) = d} W_g.
Both sides vanish unless d is a difference of k or of f, so it is enough to impose it at d = diff(e) for every
k-pair e and at d = diff(g) for every f-pair g.  d = 0 is sum k_i^2 = sum c^2 (imposed on the vector list).

For every vector: assert the identity AND "k is not f and not -f*" -> expect UNSAT (P, M families).
Teeth: family (1,1,1,-1) must be SAT with a solution off f, f* (Mills, m/n = 1/7).
usage: ref_smt.py cN cn cm c0 [--list]     (--list: enumerate the solution rays that are not f, -f*)
"""
import sys, time, itertools
from math import isqrt
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)) + "/pylib")
import z3

print("z3", z3.get_version_string())


def vectors(S, prod):
    """all tuples (k_0..k_(t-1)), nonzero ints, sum sq = S, k_0 k_(t-1) = prod, k_(t-1) > 0"""
    out = set()

    def comps(rem):            # ordered compositions of rem into nonzero squares, signed
        if rem == 0:
            yield ()
            return
        a = 1
        while a * a <= rem:
            for tail in comps(rem - a * a):
                yield (a,) + tail
                yield (-a,) + tail
            a += 1
    for top in range(1, isqrt(S) + 1):
        for bot in range(-isqrt(S), isqrt(S) + 1):
            if bot == 0 or bot * top != prod:
                continue
            rest = S - top * top - bot * bot
            if rest < 0:
                continue
            for mid in comps(rest):
                out.add((bot,) + mid + (top,))
    return sorted(out, key=lambda v: (len(v), v))


def run(c, do_list):
    cN, cn, cm, c0 = c
    S = sum(x * x for x in c)
    fvec = (c0, cm, cn, cN)                     # constant term first
    negrev = tuple(-x for x in reversed(fvec))  # -f*
    if fvec[-1] < 0:
        fvec, negrev = tuple(-x for x in fvec), tuple(-x for x in negrev)
    if negrev[-1] < 0:
        negrev = tuple(-x for x in negrev)       # +f* if that is the one with positive top
    vs = vectors(S, c0 * cN)
    print(f"family c = {c}: sum sq {S}, vectors {len(vs)} (by length: "
          f"{ {t: sum(1 for v in vs if len(v) == t) for t in sorted(set(len(v) for v in vs))} })")
    print(f"  f as vector {fvec}; mirror with positive top {negrev}")
    tot_sat = 0
    t0 = time.time()
    for kv in vs:
        t = len(kv)
        m, n = z3.Real('m'), z3.Real('n')
        p = [z3.RealVal(0)] + [z3.Real(f'p{i}') for i in range(1, t - 1)] + [m + n]
        s = z3.Solver()
        s.add(m == 1, n > m)
        for i in range(t - 1):
            s.add(p[i] < p[i + 1])
        kp = [(i, j) for i in range(t) for j in range(i + 1, t)]
        kd = {e: p[e[1]] - p[e[0]] for e in kp}
        kw = {e: kv[e[0]] * kv[e[1]] for e in kp}
        fpos = [z3.RealVal(0), m, n, m + n]
        fp = [(i, j) for i in range(4) for j in range(i + 1, 4)]
        fd = {g: fpos[g[1]] - fpos[g[0]] for g in fp}
        fw = {g: fvec[g[0]] * fvec[g[1]] for g in fp}

        def lhs(d):
            return z3.Sum([z3.If(kd[e] == d, kw[e], 0) for e in kp])

        def rhs(d):
            return z3.Sum([z3.If(fd[g] == d, fw[g], 0) for g in fp])
        for e in kp:
            s.add(lhs(kd[e]) == rhs(kd[e]))
        for g in fp:
            s.add(lhs(fd[g]) == rhs(fd[g]))
        excl = []
        if t == 4 and kv in (fvec, negrev) and "--noexcl" not in sys.argv:
            # k = f or the mirror exactly when the two middle exponents are m, n
            s.add(z3.Not(z3.And(p[1] == m, p[2] == n)))
            excl.append("excluded cell p1=m,p2=n")
        found = []
        while True:
            r = s.check()
            if r == z3.unsat:
                break
            if r != z3.sat:
                print(f"  k={kv}: solver returned {r} -> INCONCLUSIVE")
                found.append("UNKNOWN")
                break
            mod = s.model()
            nv = mod.eval(n, model_completion=True)
            pv = [mod.eval(x, model_completion=True) for x in p]
            found.append((str(nv), [str(x) for x in pv]))
            if not do_list or len(found) >= 40:
                break
            # block this ray (m = 1 fixed): same n and same positions
            s.add(z3.Not(z3.And([n == nv] + [p[i] == pv[i] for i in range(1, t - 1)])))
        status = "UNSAT" if not found else f"SAT {len(found)}"
        if found or t == 4:
            print(f"  k={kv} {' '.join(excl)}: {status}" + "".join(
                f"\n      n/m = {a}, positions/m = {b}" for a, b in (x for x in found if x != 'UNKNOWN')))
        tot_sat += len(found)
    print(f"  vectors {len(vs)}, vectors-with-solutions-off-f/-f* total models {tot_sat}, sec {time.time() - t0:.1f}")
    print("RESULT:", "ONLY f AND MIRROR" if tot_sat == 0 else "OTHER SOLUTIONS EXIST")


if __name__ == '__main__':
    a = sys.argv[1:]
    do_list = '--list' in a
    a = [x for x in a if x not in ("--list", "--noexcl")]
    run(tuple(int(x) for x in a[:4]), do_list)
    print("DONE")
