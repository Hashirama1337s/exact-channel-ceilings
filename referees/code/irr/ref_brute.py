"""ref_brute.py - referee-7 integer brute force, own code (no reuse of irr_control.py / lj_enum.py).

For every degree N <= NB and every f = cN x^N + cn x^n + cm x^m + c0 with m + n = N, 0 < m < n (n = 2m INCLUDED),
|coefficients| a permutation of (1,1,1,2), cN > 0  (so P = (1,1,-2,-1) and M = (1,1,-1,-2) are two of the 32 shapes),
list ALL integer k of degree N, k(0) != 0, k_N > 0 with k k* = f f*.
Filter: k(2) k*(2) = f(2) f*(2) (necessary), then the full autocorrelation is compared exactly.
Also the teeth shape (1,1,1,-1) (norm 4) at N <= NB.
usage: ref_brute.py NB
"""
import sys, itertools, time
NB = int(sys.argv[1])


def autoc(d):
    out = {}
    it = list(d.items())
    for e1, c1 in it:
        for e2, c2 in it:
            if e2 > e1:
                out[e2 - e1] = out.get(e2 - e1, 0) + c1 * c2
    return {a: b for a, b in out.items() if b}


def ev2(d, N):
    a = b = 0
    for e, c in d.items():
        a += c << e
        b += c << (N - e)
    return a * b


shapes7 = []
for pos2 in range(4):
    for sg in itertools.product((1, -1), repeat=3):
        c = [1, 1, 1, 1]
        c[pos2] = 2
        c = [c[0]] + [c[i + 1] * sg[i] for i in range(3)]
        shapes7.append(tuple(c))
shapes4 = [(1, 1, 1, -1), (1, 1, 1, 1), (1, 1, -1, 1), (1, -1, 1, 1), (1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1),
           (1, -1, -1, -1)]
t0 = time.time()
report = {}          # (shape, m, n) -> list of solutions (dict)
ncand = 0
for N in range(3, NB + 1):
    for norm, shapes in ((7, shapes7), (4, shapes4)):
        targets = {}
        for sh in shapes:
            for m in range(1, N):
                n = N - m
                if m >= n:
                    continue
                fd = {N: sh[0], n: sh[1], m: sh[2], 0: sh[3]}
                targets.setdefault(ev2(fd, N), []).append((sh, m, n, fd, autoc(fd)))
                report[(sh, m, n)] = []
        # candidate (top, bottom, middle magnitudes multiset)
        cands = []
        if norm == 7:
            cands = [(1, 1, (1,) * 5), (1, -1, (1,) * 5), (1, 1, (2, 1)), (1, -1, (2, 1)), (1, 1, (1, 2)),
                     (1, -1, (1, 2)), (1, 2, (1, 1)), (1, -2, (1, 1)), (2, 1, (1, 1)), (2, -1, (1, 1))]
        else:
            cands = [(1, 1, (1, 1)), (1, -1, (1, 1))]
        for top, bot, mags in cands:
            r = len(mags)
            if r > N - 1:
                continue
            for posn in itertools.combinations(range(1, N), r):
                for sg in itertools.product((1, -1), repeat=r):
                    ncand += 1
                    a = top << N
                    a += bot
                    b = top + (bot << N)
                    for p, mg, s in zip(posn, mags, sg):
                        if s > 0:
                            a += mg << p
                            b += mg << (N - p)
                        else:
                            a -= mg << p
                            b -= mg << (N - p)
                    hit = targets.get(a * b)
                    if hit:
                        k = {0: bot, N: top}
                        for p, mg, s in zip(posn, mags, sg):
                            k[p] = mg * s
                        ak = autoc(k)
                        for sh, m, n, fd, af in hit:
                            if ak == af:
                                report[(sh, m, n)].append(k)
print(f"NB={NB}: candidates tested {ncand}, polynomials f {len(report)}, sec {time.time() - t0:.1f}")


def classify(k, fd, N):
    fs = {N - e: c for e, c in fd.items()}
    for name, g in (("f", fd), ("f*", fs)):
        if k == g:
            return name
        if k == {e: -c for e, c in g.items()}:
            return "-" + name
    return "OTHER"


for name, sh in (("P", (1, 1, -2, -1)), ("M", (1, 1, -1, -2))):
    tot = viol = n2m = 0
    for (s, m, n), sols in report.items():
        if s != sh:
            continue
        tot += 1
        n2m += (n == 2 * m)
        fd = {m + n: sh[0], n: sh[1], m: sh[2], 0: sh[3]}
        cl = sorted(classify(k, fd, m + n) for k in sols)
        if cl != ["-f*", "f"]:
            viol += 1
            print("  VIOLATION", name, m, n, cl, sols)
    print(f"{name}: {tot} polynomials with m+n <= {NB} (of which n = 2m: {n2m}); solutions are exactly f and -f* in "
          f"{tot - viol}; violations {viol}")
print("Shapes with a solution k that is not +-f, +-f* (teeth / can-fail evidence):")
seen = {}
for (s, m, n), sols in sorted(report.items()):
    fd = {m + n: s[0], n: s[1], m: s[2], 0: s[3]}
    oth = [k for k in sols if classify(k, fd, m + n) == "OTHER"]
    if oth:
        seen.setdefault(s, []).append((m, n, max(len(k) for k in oth)))
for s, lst in seen.items():
    print(f"  shape {s}: {len(lst)} pairs; first (m, n, max #terms of an OTHER k): {lst[:8]}")
print("DONE")
