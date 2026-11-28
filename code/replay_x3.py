"""replay_x3.py (BAR-X3): standalone replay checker for one exact-ceiling certificate (<cell>_cert.json).

Imports NOTHING from the lane's code (no xexact*, xmodel*, xfloat; only json, fractions, itertools and python-flint).
It reads only the certificate JSON, rebuilds the channel graph (states, pairs, transition law, reward weights c, noise
constants d) from the channel definitions written out below, and re-verifies Proposition B of PROOF-X.md (lines 53-68)
with the two hypotheses REFEREE-X-1 fix 2 asked to add:
   (H1) T is defined on every (q, y) used by ANY pair of the model (so G_T is defined on every pair);
   (H2) every context q used by any pair has positive mass Q_mu(q) > 0 under the primal law mu.
Checks (all must pass):
   F1  field: f(theta_lo) f(theta_hi) < 0 exactly (rationals) and f' has no zero on [theta_lo, theta_hi] (ball):
       exactly one root theta of f there; every field element is the real number sum c_i theta^i (evaluation at theta
       is a ring map Q[x]/(f) -> R, so every identity checked mod f holds for the real numbers; no inverse is used).
   T1  (H1).   T2 every row of T sums to 1 exactly.   T3 every entry > 0, and < 1 unless exactly 1 (balls).
   P1  support subset of tight subset of pairs; sum mu = 1 exactly.   P2 stationarity at every state exactly.
   P3  T(y|q) Q_mu(q) = Q_mu(q, y) exactly for every (q, y) used by any pair.   P4 every mass > 0 (balls).   P5 (H2).
   I1  every lambda_j of the stored basis is a left null vector of (1[w_i = w] - P(w | i)) over the tight pairs
       (exact); I2 they are independent and their number is |tight| - rank (they span the left null space);
   I3  some s_j = sum lambda_j != 0;  I4  X_j^(s_0) = X_0^(s_j) in K for every j, where X_j = prod T^(m E_j)
       prod r^(-m D_j) with m, E_j, D_j, s_j recomputed HERE from the rebuilt model (cleared of denominators:
       no field inverse needed). Then rho := -log2(X_0) / (m s_0).
   D1  potentials: the tight system G_T + P h - h = rho is solved here (exact rational elimination, ball right side;
       free coordinates from the stored hints - any value is allowed by Prop B); every pair OUTSIDE the tight set has
       G_T + P h - h - rho < 0 strictly (ball upper end < 0).
   Sanity (reported, also required): tight rows' residual balls contain 0; consistency rows contain 0; <mu, G_T>
   contains rho; the replayed U agrees with the certificate's stored U to 1e-50.
usage: replay_x3.py CERT.json [--out result.json]        exit 0 = PASS, 1 = FAIL, 2 = could not run
"""
import sys, json, itertools, math, hashlib, os
from fractions import Fraction as F
sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
from flint import fmpq, fmpq_poly, fmpz_poly, arb, ctx

HALF = F(1, 2)


# ============================================================ channel definitions (written from the textbook descriptions)
def channel(spec):
    """returns (law(a, b) -> {output index: prob}, forbidden input substrings). Output index conventions are stated in
    the certificate's 'conventions' field and fixed here."""
    if spec == "ising":                                   # y = x_t if x_t == x_(t-1), else a fair coin
        return (lambda a, b: {b: F(1)} if a == b else {0: HALF, 1: HALF}), []
    kind, par = spec.split(":", 1)
    if kind == "isingp":                                  # on a switch: y = x_t w.p. 1-p, x_(t-1) w.p. p
        p = F(par)
        return (lambda a, b: {b: F(1)} if a == b else {b: 1 - p, a: p}), []
    if kind == "dec":                                     # y = x_t - x_(t-1) (index +1) w.p. 1-p, erasure (3) w.p. p
        p = F(par)
        return (lambda a, b: {(b - a) + 1: 1 - p, 3: p}), []
    if kind == "rllbec":                                  # no 11; y = x_t w.p. 1-e, erasure (2) w.p. e
        e = F(par)
        return (lambda a, b: {b: 1 - e, 2: e}), ["11"]
    if kind == "rll12bec":                                # (1,2)-RLL: no 11, no 000; BEC
        e = F(par)
        return (lambda a, b: {b: 1 - e, 2: e}), ["11", "000"]
    if kind == "rllbsc":                                  # no 11; y = x_t xor Bernoulli(p)
        p = F(par)
        return (lambda a, b: {b: 1 - p, 1 - b: p}), ["11"]
    raise ValueError("unknown channel " + spec)


def clean(law):
    return {y: v for y, v in law.items() if v != 0}


def build(spec, k):
    """model: states (list of tuples), pairs {label: {w, a, trans{state: prob}, c{(q, y): w}, d{r: w}}}"""
    if spec == "trapdoor":
        return build_trapdoor(k)
    law, forb = channel(spec)
    ok = lambda bits: not any(p_ in "".join(map(str, bits)) for p_ in forb)
    states = [z for z in itertools.product((0, 1), repeat=k + 1) if ok(z)]
    pairs = {}
    for z in states:
        for b in (0, 1):
            w = z + (b,)
            if not ok(w):
                continue
            joint = {(): F(1)}
            for i in range(1, k + 2):
                L = clean(law(w[i - 1], w[i]))
                joint = {ys + (y,): pr * py for ys, pr in joint.items() for y, py in L.items()}
            c = {}
            for ys, pr in joint.items():
                c[(ys[:k], ys[k])] = c.get((ys[:k], ys[k]), F(0)) + pr
            d = {}
            for py in clean(law(w[-2], w[-1])).values():
                if py != 1:
                    d[py] = d.get(py, F(0)) + py          # -H(Y_t | x_(t-1), x_t) = sum p log2 p
            pairs[lab(z) + ">" + str(b)] = {"w": z, "a": b, "trans": {z[1:] + (b,): F(1)}, "c": c, "d": d}
    return states, pairs


def trap_kernel(x, s):
    """Blackwell trapdoor: input x, ball in the trap s. x == s: output x, trap keeps s. Else a fair coin: output the
    trapped ball s (the new ball x stays in the trap) or output x (trap keeps s)."""
    if x == s:
        return [(x, F(1), s)]
    return [(s, HALF, x), (x, HALF, s)]


def build_trapdoor(k):
    """collapsed chain: state (s, z_1..z_k) = trap content before z_1 and the last k inputs; action a = next input;
    context q = outputs of z_1..z_k, y = output of a; transition s' = trap after z_1."""
    states = list(itertools.product((0, 1), repeat=k + 1))
    pairs = {}
    for w in states:
        s, z = w[0], w[1:]
        paths = [((), F(1), s)]
        for x in z:
            paths = [(ys + (y,), pr * q, sn) for ys, pr, st in paths for y, q, sn in trap_kernel(x, st)]
        for a in (0, 1):
            c = {}; d = {}
            for ys, pr, st in paths:
                for y, q, sn in trap_kernel(a, st):
                    c[(ys, y)] = c.get((ys, y), F(0)) + pr * q
                    if q != 1:
                        d[HALF] = d.get(HALF, F(0)) + pr * q
            trans = {}
            for y, q, sn in trap_kernel(z[0], s):
                key = (sn,) + z[1:] + (a,); trans[key] = trans.get(key, F(0)) + q
            pairs[lab(w) + ">" + str(a)] = {"w": w, "a": a, "trans": trans, "c": c, "d": d}
    return states, pairs


def lab(w):
    return "".join(map(str, w))


# ============================================================ number field K = Q[x]/(f) and its real embedding
class K:
    def __init__(self, f_cs, lo, hi):
        self.cs = f_cs; self.deg = len(f_cs) - 1
        self.f = fmpq_poly(f_cs)
        self.lo, self.hi = lo, hi

    def el(self, coords):
        return fmpq_poly([fmpq(F(c).numerator, F(c).denominator) for c in coords]) % self.f

    def const(self, r):
        return fmpq_poly([fmpq(r.numerator, r.denominator)])

    def mul(self, x, y):
        return (x * y) % self.f

    def pow(self, x, n):
        assert n >= 0
        r = fmpq_poly([1])
        while n:
            if n & 1:
                r = self.mul(r, x)
            x = self.mul(x, x); n >>= 1
        return r

    def emb(self, x):
        t = arb(0)
        for i in range(x.degree(), -1, -1):
            t = t * self.TH + arb(x[i])
        return t


def horner_exact(cs, x):
    t = F(0)
    for c in reversed(cs):
        t = t * x + c
    return t


def rank_frac(rows):
    rows = [r[:] for r in rows]; rk = 0; ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        pr = next((i for i in range(rk, len(rows)) if rows[i][col] != 0), None)
        if pr is None:
            continue
        rows[rk], rows[pr] = rows[pr], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][col] != 0:
                f_ = rows[i][col] / rows[rk][col]
                rows[i] = [a - f_ * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def afr(v):
    return arb(fmpq(v.numerator, v.denominator))


# ============================================================ the replay
def replay(C):
    chk = {}
    out = {"spec": C["spec"], "k": C["k"]}
    states, pairs = build(C["spec"], int(C["k"]))
    sidx = {w: i for i, w in enumerate(states)}
    out["model_pairs"] = len(pairs); out["model_states"] = len(states)
    # ---- F1 field and root isolation
    f_cs = [int(c) for c in C["field"]["poly_low_to_high"]]
    lo, hi = F(C["field"]["theta_lo"]), F(C["field"]["theta_hi"])
    Kf = K(f_cs, lo, hi)
    flo, fhi = horner_exact(f_cs, lo), horner_exact(f_cs, hi)
    width = hi - lo
    assert width > 0
    ctx.prec = int(-math.log2(float(width))) + 400 if float(width) > 0 else 20000
    Kf.TH = afr(lo).union(afr(hi))
    d1 = arb(0)
    dcs = [i * f_cs[i] for i in range(1, len(f_cs))]
    for c in reversed(dcs):
        d1 = d1 * Kf.TH + c
    chk["F1_root_isolated"] = bool(flo * fhi < 0 and (len(f_cs) == 2 or not d1.contains(0)))
    fac = fmpz_poly(f_cs).factor()[1]
    out["field_degree"] = Kf.deg; out["field_poly_irreducible (descriptive)"] = bool(len(fac) == 1 and fac[0][1] == 1)
    out["working_bits"] = ctx.prec
    # ---- T
    T = {}
    for e in C["T"]:
        T[(tuple(e["q"]), int(e["y"]))] = Kf.el(e["coords"])
    used = set(key for p in pairs.values() for key in p["c"])
    chk["T1_defined_on_every_used_key (H1)"] = bool(used <= set(T))
    rows = {}
    for (q, y), v in T.items():
        rows[q] = rows.get(q, fmpq_poly([0])) + v
    chk["T2_rows_sum_to_1"] = all((v % Kf.f) == fmpq_poly([1]) for v in rows.values())
    TI = {key: Kf.emb(v) for key, v in T.items()}
    chk["T3_entries_in_(0,1]"] = all(bool(TI[key] > 0) and (bool(TI[key] < 1) or T[key] == fmpq_poly([1])) for key in T)
    if not chk["T1_defined_on_every_used_key (H1)"]:
        return finish(out, chk, "T not defined on every used key")
    # ---- P primal law
    tight = list(C["tight"]); support = [m_["pair"] for m_ in C["mu"]]
    chk["P1a_support_in_tight_in_pairs"] = bool(set(support) <= set(tight) <= set(pairs) and len(set(tight)) == len(tight))
    if not chk["P1a_support_in_tight_in_pairs"]:
        return finish(out, chk, "labels")
    MU = {m_["pair"]: Kf.el(m_["coords"]) for m_ in C["mu"]}
    tot = fmpq_poly([0])
    for v in MU.values():
        tot = tot + v
    chk["P1b_mass_1"] = bool((tot % Kf.f) == fmpq_poly([1]))
    stat = True
    for w in states:
        acc = fmpq_poly([0])
        for lb, v in MU.items():
            p = pairs[lb]
            co = F(int(p["w"] == w)) - p["trans"].get(w, F(0))
            if co:
                acc = acc + Kf.const(co) * v
        stat &= bool((acc % Kf.f) == fmpq_poly([0]))
    chk["P2_stationary"] = stat
    Qk = {}
    for lb, v in MU.items():
        for key, cv in pairs[lb]["c"].items():
            Qk[key] = Qk.get(key, fmpq_poly([0])) + Kf.const(cv) * v
    Qq = {}
    for key in used:
        Qq[key[0]] = Qq.get(key[0], fmpq_poly([0])) + Qk.get(key, fmpq_poly([0]))
    cond = True
    for key in used:
        lhs = Kf.mul(T[key], Qq[key[0]] % Kf.f); rhs = Qk.get(key, fmpq_poly([0])) % Kf.f
        cond &= bool(lhs == rhs)
    chk["P3_conditional_law_equals_T"] = cond
    MUI = {lb: Kf.emb(v) for lb, v in MU.items()}
    chk["P4_masses_positive"] = all(bool(v > 0) for v in MUI.values())
    QqI = {q: Kf.emb(v % Kf.f) for q, v in Qq.items()}
    chk["P5_every_context_positive_mass (H2)"] = all(bool(v > 0) for v in QqI.values())
    out["contexts"] = len(QqI); out["min_mass"] = min(MUI.values(), key=lambda v: float(v.mid())).str(10, radius=False)
    # ---- I circulation identities
    A = [[F(int(pairs[lb]["w"] == w)) - pairs[lb]["trans"].get(w, F(0)) for w in states] for lb in tight]
    LAM = [[int(v) for v in l] for l in C["circulations"]["basis_over_tight"]]
    i1 = all(len(l) == len(tight) for l in LAM)
    if i1:
        for l in LAM:
            for j in range(len(states)):
                if sum((l[i] * A[i][j] for i in range(len(tight))), F(0)) != 0:
                    i1 = False
    chk["I1_basis_in_left_null_space"] = bool(i1)
    rA = rank_frac(A) if A else 0
    chk["I2_basis_spans_left_null_space"] = bool(i1 and len(LAM) == len(tight) - rA and (not LAM or rank_frac([[F(v) for v in l] for l in LAM]) == len(LAM)))
    info = []
    for l in LAM:
        E = {}; D = {}; s_ = 0
        for li, lb in zip(l, tight):
            if li:
                s_ += li
                for key, cv in pairs[lb]["c"].items():
                    E[key] = E.get(key, F(0)) + li * cv
                for r, cv in pairs[lb]["d"].items():
                    D[r] = D.get(r, F(0)) + li * cv
        info.append([E, D, s_])
    nz = [j for j in range(len(LAM)) if info[j][2] != 0]
    chk["I3_some_circulation_has_nonzero_length"] = bool(nz)
    if not (nz and chk["I1_basis_in_left_null_space"] and chk["I2_basis_spans_left_null_space"]):
        return finish(out, chk, "circulation basis")
    m = 1
    for E, D, s_ in info:
        for v in list(E.values()) + list(D.values()):
            m = m * v.denominator // math.gcd(m, v.denominator)
    j0 = min(nz, key=lambda j: (abs(info[j][2]), j))
    if info[j0][2] < 0:
        E, D, s_ = info[j0]
        info[j0] = [{a: -b for a, b in E.items()}, {a: -b for a, b in D.items()}, -s_]
    s0 = info[j0][2]

    def PQ(E, D):
        P = fmpq_poly([1]); Q = fmpq_poly([1])
        for key, v in E.items():
            n = int(v * m)
            assert n == v * m
            if n > 0:
                P = Kf.mul(P, Kf.pow(T[key], n))
            elif n < 0:
                Q = Kf.mul(Q, Kf.pow(T[key], -n))
        for r, v in D.items():
            n = -int(v * m)                               # exponent of r in X is -m D_r
            assert n == -v * m
            if n > 0:
                P = Kf.mul(P, Kf.const(r ** n))
            elif n < 0:
                Q = Kf.mul(Q, Kf.const(r ** (-n)))
        return P, Q
    PQs = [PQ(E, D) for E, D, s_ in info]
    P0, Q0 = PQs[j0]
    ident = True
    for j, (E, D, sj) in enumerate(info):
        Pj, Qj = PQs[j]
        if sj >= 0:
            lhs = Kf.mul(Kf.pow(Pj, s0), Kf.pow(Q0, sj)); rhs = Kf.mul(Kf.pow(P0, sj), Kf.pow(Qj, s0))
        else:
            lhs = Kf.mul(Kf.pow(Pj, s0), Kf.pow(P0, -sj)); rhs = Kf.mul(Kf.pow(Qj, s0), Kf.pow(Q0, -sj))
        ident &= bool(lhs == rhs)
    chk["I4_common_mean_reward_identities"] = ident
    Mexp = m * s0
    LN2 = arb(2).log()
    P0I, Q0I = Kf.emb(P0), Kf.emb(Q0)
    assert P0I > 0 and Q0I > 0
    rho = -(P0I.log() - Q0I.log()) / (Mexp * LN2)
    out["M"] = int(Mexp); out["m"] = int(m); out["s0"] = int(s0); out["circulations"] = len(LAM)
    out["U_replay"] = rho.str(60, radius=True)
    # ---- D dual
    G = {}
    for lb, p in pairs.items():
        v = arb(0)
        for key, cv in p["c"].items():
            v -= afr(cv) * TI[key].log() / LN2
        for r, cv in p["d"].items():
            v += afr(cv) * afr(r).log() / LN2
        G[lb] = v
    nS = len(states)
    aug = []; rhs = []
    for lb in tight:
        p = pairs[lb]; row = [F(0)] * nS
        for w2, pr in p["trans"].items():
            row[sidx[w2]] += pr
        row[sidx[p["w"]]] -= 1
        aug.append(row); rhs.append(rho - G[lb])
    piv = {}; r0 = 0
    for col in range(nS):
        pr_ = next((r for r in range(r0, len(aug)) if aug[r][col] != 0), None)
        if pr_ is None:
            continue
        aug[r0], aug[pr_] = aug[pr_], aug[r0]; rhs[r0], rhs[pr_] = rhs[pr_], rhs[r0]
        f_ = aug[r0][col]; aug[r0] = [v / f_ for v in aug[r0]]; rhs[r0] = rhs[r0] / afr(f_)
        for r in range(len(aug)):
            if r != r0 and aug[r][col] != 0:
                f_ = aug[r][col]; aug[r] = [a - f_ * b for a, b in zip(aug[r], aug[r0])]
                rhs[r] = rhs[r] - afr(f_) * rhs[r0]
        piv[col] = r0; r0 += 1
    consistent = all(rhs[r].contains(0) for r in range(r0, len(aug)))
    hint = {key: F(v) for key, v in C.get("h_hint", {}).items()}
    h = [None] * nS
    for col in range(nS):
        if col not in piv:
            h[col] = afr(hint.get(lab(states[col]), F(0)))
    for col, r in piv.items():
        v = rhs[r]
        for c2 in range(nS):
            if c2 not in piv and aug[r][c2] != 0:
                v = v - afr(aug[r][c2]) * h[c2]
        h[col] = v
    strict = True; worst = None; tight_ok = True
    for lb, p in pairs.items():
        res = G[lb] - rho - h[sidx[p["w"]]]
        for w2, pr in p["trans"].items():
            res += afr(pr) * h[sidx[w2]]
        if lb in tight:
            tight_ok &= bool(res.contains(0))
            continue
        if not (res < 0):
            strict = False
        if worst is None or float(res.mid()) > worst[1]:
            worst = (lb, float(res.mid()), res.str(8, radius=True))
    chk["D1_strict_outside_tight_set"] = bool(strict)
    chk["S1_tight_rows_and_consistency_contain_0"] = bool(tight_ok and consistent)
    out["strict_pairs"] = len(pairs) - len(tight); out["largest_strict_residual"] = worst
    # ---- sanity: <mu, G> = rho; stored U
    muG = arb(0)
    for lb, v in MUI.items():
        muG += v * G[lb]
    chk["S2_mu_dot_G_contains_rho"] = bool((muG - rho).contains(0))
    try:
        Ust = arb(C["U"])
        chk["S3_stored_U_agrees_1e-50"] = bool((Ust - rho).abs_upper() < arb("1e-50"))
    except Exception as e_:
        chk["S3_stored_U_agrees_1e-50"] = False; out["S3_error"] = repr(e_)
    return finish(out, chk, None)


def finish(out, chk, stop):
    out["checks"] = chk
    out["stopped_at"] = stop
    out["PASS"] = bool(stop is None and all(chk.values()))
    return out


if __name__ == "__main__":
    path = sys.argv[1]
    raw = open(path, "rb").read()
    try:
        C = json.loads(raw)
        res = replay(C)
    except Exception as e:
        res = {"PASS": False, "error": f"{type(e).__name__}: {e}"}
    res["cert_file"] = os.path.abspath(path); res["cert_sha256"] = hashlib.sha256(raw).hexdigest()
    res["replay_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()
    for kk, v in res.get("checks", {}).items():
        print(f"  {'ok  ' if v else 'FAIL'} {kk}")
    for kk in ("spec", "k", "field_degree", "M", "circulations", "contexts", "min_mass", "strict_pairs", "largest_strict_residual", "U_replay", "stopped_at", "error"):
        if kk in res:
            print(f"  {kk}: {res[kk]}")
    print("REPLAY", "PASS" if res["PASS"] else "FAIL", os.path.basename(path))
    if "--out" in sys.argv:
        json.dump(res, open(sys.argv[sys.argv.index("--out") + 1], "w"), indent=1)
    sys.exit(0 if res["PASS"] else (2 if "error" in res else 1))
