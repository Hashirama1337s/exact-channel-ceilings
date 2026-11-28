"""xmodel3.py (BAR-X3): xmodel.py (unchanged, imported) plus one channel family with a longer input constraint.

  rll12bec:EPS  (1,2)-RLL input constraint (no '11' and no '000' in the input sequence) over BEC(EPS):
                y = x_t w.p. 1-EPS, erasure (index 2) w.p. EPS.  Output index convention as rllbec (0, 1, e=2).
                Model: state z = last k+1 inputs, action b; a window (z, b) is allowed iff it contains no forbidden
                substring; transition z -> z[1:] + (b,). Reward weights exactly as xmodel.input_driven (the BEC law
                depends on x_t only).
  rllforb:PAT1+PAT2+...:EPS   same with an arbitrary forbidden-substring list (self-test: rllforb:11:1/2 == rllbec:1/2).
Every other spec is passed to xmodel.build unchanged.
Self-test (python xmodel3.py): rllforb:11:EPS equals xmodel's rllbec:EPS pair for pair (k = 1, 2, 3; EPS = 1/2, 1/4);
  rll12bec has no window containing 11 or 000 and every allowed (z, b) of length k+2 appears.
"""
import sys, itertools
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import xmodel as XM


def _ok(bits, forb):
    s = "".join(map(str, bits))
    return not any(p in s for p in forb)


def rll_forb(forb, eps, k, name):
    eps = Fr(eps)
    M = XM.Model(name, k, 3)
    # P[a][b] over Y = [0, 1, e]: depends on b only (BEC)
    def law(a, b):
        r = [Fr(0)] * 3
        r[b] += 1 - eps; r[2] += eps
        return r
    for z in itertools.product((0, 1), repeat=k + 1):
        if _ok(z, forb):
            M.add_state(z)
    for z in list(M.states):
        for b in (0, 1):
            w = z + (b,)
            if not _ok(w, forb):
                continue
            lw = {(): Fr(1)}
            for i in range(1, len(w)):
                new = {}
                for ys, pr in lw.items():
                    for y in range(3):
                        py = law(w[i - 1], w[i])[y]
                        if py:
                            new[ys + (y,)] = new.get(ys + (y,), Fr(0)) + pr * py
                lw = new
            c = {}
            for ys, pr in lw.items():
                key = (ys[:k], ys[k]); c[key] = c.get(key, Fr(0)) + pr
            d = {}
            for py in law(w[-2], w[-1]):
                if py != 0 and py != 1:
                    d[py] = d.get(py, Fr(0)) + py
            M.add_pair(z, b, [(z[1:] + (b,), Fr(1))], c, d)
    return M.finish()


def build(spec, k):
    if spec.startswith("rll12bec:"):
        return rll_forb(["11", "000"], spec.split(":", 1)[1], k, spec)
    if spec.startswith("rllforb:"):
        _, pats, eps = spec.split(":")
        return rll_forb(pats.split("+"), eps, k, spec)
    return XM.build(spec, k)


def selftest():
    n = 0
    for eps in ("1/2", "1/4"):
        for k in (1, 2, 3):
            A = XM.build(f"rllbec:{eps}", k); B = build(f"rllforb:11:{eps}", k)
            assert A.states == B.states
            assert [(p["w"], p["a"], p["trans"], p["c"], p["d"]) for p in A.pairs] == \
                   [(p["w"], p["a"], p["trans"], p["c"], p["d"]) for p in B.pairs], (eps, k)
            n += len(A.pairs)
    for k in (1, 2, 3):
        M = build("rll12bec:1/2", k)
        allw = [w for w in itertools.product((0, 1), repeat=k + 2) if _ok(w, ["11", "000"])]
        got = sorted(p["w"] + (p["a"],) for p in M.pairs)
        assert got == sorted(allw), k
        n += len(M.pairs)
    print("xmodel3 self-test: rllforb:11 == xmodel rllbec pair for pair; rll12bec windows exact:", n, "pairs PASS")


if __name__ == "__main__":
    selftest()
