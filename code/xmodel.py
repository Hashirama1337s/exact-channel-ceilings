"""xmodel.py (lane X): the order-k dual ceiling U_k of a finite-state channel as ONE generic object.

Model = finite average-reward control problem with rational data:
  states W, pairs (w, a) with transition law P(w' | w, a) (exact Fractions) and reward
      G_T(w, a) = sum_{(q,y)} c[(q,y)] * L(q,y) + sum_r d[r] * log2(r),      L(q,y) = -log2 T(y | q),
  c, d exact Fractions >= 0, r rational constants in (0,1), q in Y^k (tuple of output indices), y an output index.
  U_k = min over order-k test laws T of the maximal average reward
      = max over stationary occupation laws mu on pairs of  F(mu) = H_mu(Y_t | Y_{t-k..t-1}) + sum mu(w,a) D(w,a).

Channels:
  input-driven (state = previous input; tables from the PUBLISHED repo certified-memory-channels/code/channel_spec.py):
     ising | dec:EPS | rllbec:EPS | rllbsc:P.   state z = (x_{t-k-1..t-1}) allowed, action x_t allowed, deterministic
     transition; reward f_T(w) of atlas_verify_ub.py:11-14 (cross-entropy minus H(Y_t | x_{t-1}, x_t)).
  trapdoor (hidden state): the collapsed chain of certified-trapdoor-channel/proofs/PROOF-COLLAPSE.md sections 3-4:
     state (s, z_1..z_k), action a, G = g(s; z_1..z_k, a), transition s' ~ K(.|z_1, s).
Self-test (python xmodel.py): the reward of every pair, for random rational T, equals the published verifiers' own
  evaluation (atlas_verify_ub.brute_f / verify_collapsed.g_brute path enumeration), exactly.
"""
import sys, itertools, os
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
REPO_MEM = os.path.dirname(os.path.abspath(__file__))
REPO_TRAP = os.path.dirname(os.path.abspath(__file__))


class Model:
    def __init__(self, name, k, nY):
        self.name = name; self.k = k; self.nY = nY
        self.states = []; self.sidx = {}; self.pairs = []     # pairs: dict(w, a, trans, c, d)
        self.reach = set()                                    # contexts q reachable under some pair

    def add_state(self, w):
        if w not in self.sidx:
            self.sidx[w] = len(self.states); self.states.append(w)

    def add_pair(self, w, a, trans, c, d):
        assert sum(p for _, p in trans) == 1
        assert sum(c.values()) == 1, "cross-entropy weights must sum to one"
        self.pairs.append({"w": w, "a": a, "trans": trans, "c": c, "d": d})
        for (q, y) in c:
            self.reach.add(q)

    def finish(self):
        for p in self.pairs:
            assert p["w"] in self.sidx
            for w2, _ in p["trans"]:
                assert w2 in self.sidx, "transition leaves the state set"
        self.contexts = sorted(self.reach)
        return self

    def label(self, i):
        p = self.pairs[i]
        return "".join(map(str, p["w"])) + ">" + str(p["a"])


def input_driven(spec_str, k):
    sys.path.insert(0, REPO_MEM)
    import channel_spec as CS
    if spec_str.startswith("isingp:"):                    # Ising(p), own table (not in the published repo): on a switch
        pp = Fr(spec_str.split(":")[1])                   # y = x_t w.p. 1-p, x_{t-1} w.p. p; isingp:1/2 == ising (self-test)
        Pt = [[[Fr(1), Fr(0)], [pp, 1 - pp]], [[1 - pp, pp], [Fr(0), Fr(1)]]]
        spec = CS.Spec(f"isingp:{pp}", [0, 1], [[True, True], [True, True]], Pt, pp)
    else:
        spec = CS.parse(spec_str)
    M = Model(spec.name, k, spec.nY)
    for z in itertools.product((0, 1), repeat=k + 1):
        if spec.window_ok(z):
            M.add_state(z)
    for z in list(M.states):
        for b in (0, 1):
            if not spec.allowed[z[-1]][b]:
                continue
            w = z + (b,)
            law = {(): Fr(1)}
            for i in range(1, len(w)):
                new = {}
                for ys, pr in law.items():
                    for y in range(spec.nY):
                        py = spec.P[w[i - 1]][w[i]][y]
                        if py:
                            new[ys + (y,)] = new.get(ys + (y,), Fr(0)) + pr * py
                law = new
            c = {}
            for ys, pr in law.items():
                key = (ys[:k], ys[k]); c[key] = c.get(key, Fr(0)) + pr
            d = {}
            for py in spec.P[w[-2]][w[-1]]:
                if py != 0 and py != 1:
                    d[py] = d.get(py, Fr(0)) + py        # -H = sum p log2 p
            M.add_pair(z, b, [(z[1:] + (b,), Fr(1))], c, d)
    return M.finish()


def trapdoor(k):
    M = Model("trapdoor", k, 2)
    for w in itertools.product((0, 1), repeat=k + 1):
        M.add_state(w)
    half = Fr(1, 2)
    for w in list(M.states):
        s, z = w[0], w[1:]
        # coin chain: B=1 -> y = state, state = x ; B=0 -> y = x, state stays (PROOF-COLLAPSE sec. 2)
        lay = {((), s): Fr(1)}
        for x in z:
            new = {}
            for (ys, st), pr in lay.items():
                if x == st:
                    key = (ys + (x,), st); new[key] = new.get(key, Fr(0)) + pr
                else:
                    for key in ((ys + (st,), x), (ys + (x,), st)):
                        new[key] = new.get(key, Fr(0)) + pr * half
            lay = new
        if z[0] == s:
            nxt = [(s, Fr(1))]
        else:
            nxt = [(s, half), (z[0], half)]
        for a in (0, 1):
            c = {}; d = {}
            for (q, sk), pr in lay.items():
                if a == sk:
                    c[(q, a)] = c.get((q, a), Fr(0)) + pr
                else:
                    for y in (0, 1):
                        c[(q, y)] = c.get((q, y), Fr(0)) + pr * half
                    d[half] = d.get(half, Fr(0)) + pr      # -1 bit = log2(1/2)
            M.add_pair(w, a, [((s2,) + z[1:] + (a,), pr) for s2, pr in nxt], c, d)
    return M.finish()


def build(spec_str, k):
    return trapdoor(k) if spec_str == "trapdoor" else input_driven(spec_str, k)


def selftest():
    import random, math
    rnd = random.Random(20261127)
    sys.path.insert(0, REPO_MEM); sys.path.insert(0, REPO_TRAP)
    import channel_spec as CS, atlas_verify_ub as AV
    n = 0
    for s in ("ising", "dec:1/2", "dec:1/4", "rllbec:1/2", "rllbsc:1/5", "rllbsc:1/4"):
        spec = CS.parse(s)
        for k in (1, 2, 3):
            M = input_driven(s, k); nY = spec.nY
            Lr = {(q, y): Fr(rnd.randint(1, 10 ** 6), rnd.randint(1, 10 ** 6)) for q in itertools.product(range(nY), repeat=k) for y in range(nY)}
            def termfn(qcode, a, b):
                q = []; c = qcode
                for _ in range(k):
                    q.append(c % nY); c //= nY
                q = tuple(q[::-1])
                return sum((spec.P[a][b][y] * Lr[(q, y)] for y in range(nY) if spec.P[a][b][y]), Fr(0))
            br = AV.brute_f(spec, k, termfn)
            for p in M.pairs:
                w = p["w"] + (p["a"],); code = 0
                for x in w:
                    code = (code << 1) | x
                mine = sum((cv * Lr[key] for key, cv in p["c"].items()), Fr(0))
                assert mine == br[code], (s, k, w)
                # noise constant vs H(Y|a,b)
                H = -sum(float(v) * math.log2(float(v)) for v in spec.P[w[-2]][w[-1]] if v)
                dd = sum(float(cv) * math.log2(float(r)) for r, cv in p["d"].items())
                assert abs(dd + H) < 1e-12
                n += 1
            assert len(M.pairs) == len(br)
    for k in (1, 2, 3):                                   # isingp:1/2 must be the published Ising table
        A_, B_ = input_driven("ising", k), input_driven("isingp:1/2", k)
        assert [(p["w"], p["a"], p["trans"], p["c"], p["d"]) for p in A_.pairs] == [(p["w"], p["a"], p["trans"], p["c"], p["d"]) for p in B_.pairs]
    import verify_collapsed as VC
    for k in (1, 2, 3, 4):
        M = trapdoor(k)
        T0 = {q: Fr(rnd.randint(1, 999), 1000) for q in itertools.product((0, 1), repeat=k)}
        for p in M.pairs:
            s, z, a = p["w"][0], p["w"][1:], p["a"]
            # path enumeration with the published kernel VC.chan
            lay = [((), Fr(1), s)]
            for x in z:
                lay = [(ys + (y,), pr * q, sn) for (ys, pr, st) in lay for (y, q, sn) in VC.chan(x, st)]
            tot_c = {}; tot_d = Fr(0)
            for ys, pr, sk in lay:
                for (y, q, sn) in VC.chan(a, sk):
                    tot_c[(ys, y)] = tot_c.get((ys, y), Fr(0)) + pr * q
                    if q != 1:
                        tot_d += pr * q                     # sum q log2 q with q = 1/2: coefficient of log2(1/2)
            assert tot_c == p["c"], (k, p["w"], a)
            assert tot_d == p["d"].get(Fr(1, 2), Fr(0))
            # transition vs published kernel
            tr = {}
            for (y, q, sn) in VC.chan(z[0], s):
                key = (sn,) + z[1:] + (a,); tr[key] = tr.get(key, Fr(0)) + q
            assert tr == dict(p["trans"])
            n += 1
    print("xmodel self-test: every pair's reward weights, noise constant and transition law equal the published"
          " verifiers' path enumeration (exact):", n, "pairs PASS")


if __name__ == "__main__":
    selftest()
