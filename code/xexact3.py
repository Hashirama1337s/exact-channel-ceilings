"""xexact3.py (BAR-X3 instrument) = xexact2.py (sha256 bbc6ae14...) with four changes, all in UNTRUSTED steps or I/O:
  (a) recognition: dual basis theta^i / f'(theta) FIRST, power basis as fallback (--power-first swaps the order, to
      exercise the fallback in controls); both use one cached LLL-reduced field-basis lattice per digit level and an
      incremental re-LLL per target (identical lattice and acceptance tests as xexact2, ~25x cheaper per entry);
      identical values are recognised once;
  (b) primitive-element ladder 2,4,8,16,32,48,64,96,128 (<= dmax); after a candidate field of degree d fails to hold
      every entry, the next candidate theta' = theta + c t generates Q(theta, t) (generic c), whose degree is a multiple
      of d, so only multiples 2d, 3d, ... <= dmax are tried; --wall SECONDS stops before any LLL once exceeded
      (status INCONCLUSIVE: wall);
  (c) minimal polynomial of a (descriptive only) skipped when deg K > 64;
  (d) the full certificate is DUMPED to <out>_cert.json for the standalone replay checker replay_x3.py: field
      polynomial, isolating interval of theta (decimal strings), T in power-basis coordinates, the primal law mu
      (coordinates; free masses rationalised), the tight set, the circulation basis lambda_j, potentials (hints as
      rationals + balls) and the ball residuals of every strict pair.
The exact certificate (T)(P)(I)(D) is unchanged from xexact2. Model: xmodel3.py (= xmodel.py + rll12bec/rllforb).
Original xexact2 header follows.

xexact.py (lane X instrument): EXACT order-k dual ceiling U_k of a finite-state channel (model from xmodel.py).

Pipeline (route differs from the ICF referee's cycle enumeration: potentials + circulation identities, generic MDP):
 1. float primal/dual (explore/xfloat.solve)  -> support S, start point.                              [untrusted]
 2. Newton on the KKT system in ball arithmetic (python-flint) to DIG digits.                          [untrusted]
 3. recognition (LLL, python-flint fmpz_mat.lll): minimal polynomial of a primitive element theta among the test-law
    entries; every entry of T written in K = Q(theta).  Holdout digits; the certificate below is the arbiter. [untrusted]
 4. EXACT CERTIFICATE over K (weak duality both ways; this is the only trusted part):
    (T)  every row of T sums to 1 exactly in K; every entry in (0,1) (ball evaluation at the isolated root theta).
    (P)  primal law: exact linear solve over K of  {stationary, mass 1, output conditional law == T}  on S; unique;
         all masses > 0 (balls).
    (I)  circulation identities: for a rational basis lambda_j of the stationary signed vectors on the candidate tight
         set S_c (S_c contains S):  X_j := prod T^(m E_j) prod r^(-m d_j) in K,  and  X_j^(s_0) == X_0^(s_j) in K
         (s_j = sum lambda_j), i.e. every circulation has the same mean reward  rho = -log2 a,  a := X_0^(1/(m s_0)).
    (D)  dual: potentials h solving the tight equalities (exist by (I)), ball-checked STRICT inequality
         G_T + P h - h < rho on every pair outside S_c.
    (T)+(D) => U_k <= rho;  (P)+(I) => U_k >= rho.   So U_k = -log2 a exactly, a algebraic.
 5. minimal polynomial of a: g = minimal polynomial of X_0 (LLL, then g(X_0) == 0 checked in K), factor g(x^M) over Z
    (python-flint), keep the irreducible factor with a as a root (the others are ball-certified nonzero at a).
Options: --tamper-T (null: perturb one entry of T in K; (P) must become inconsistent)
         --fake-tight (null: add one non-tight pair to S_c; (I) must fail)
usage: xexact3.py SPEC k out.json [--dig N[,N2]] [--dmax D] [--wall S] [--power-first] [--tamper-T] [--fake-tight]
"""
import sys, json, time, math, hashlib, os
from fractions import Fraction as Fr
import numpy as np, mpmath as mp, sympy as sp
import flint
from flint import arb, arb_mat, fmpq_poly, fmpq, fmpz_mat, fmpz_poly, ctx
sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
X3 = HERE
sys.path.insert(0, X3); sys.path.insert(0, HERE); sys.path.insert(0, HERE + "/explore")
import xmodel3 as XM
import xfloat as XF

T0 = time.time()
LOG = []
WALL = [1e18]
POWER_FIRST = [False]


class WallStop(Exception):
    pass


def wall_check(what):
    if time.time() - T0 > WALL[0]:
        raise WallStop(f"wall {WALL[0]:.0f} s exceeded before {what}")


def say(*a):
    s = " ".join(str(x) for x in a); LOG.append(s); print(s, flush=True)


# ------------------------------------------------------------------ step 2: Newton in ball arithmetic
def components(M, S):
    par = {}
    def find(x):
        while par.setdefault(x, x) != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    for i in S:
        p = M.pairs[i]
        for w2, _ in p["trans"]:
            par[find(p["w"])] = find(w2)
    comp = {}
    for w in list(par):
        comp.setdefault(find(w), []).append(w)
    return [sorted(v) for v in comp.values()]


def newton(M, R, S, dig):
    """Gauss-Newton on the KKT system. If the primal law is not unique (Jacobian rank-deficient at the solution) the
    redundant masses are frozen at their float values (gauge fixing) and the consistent overdetermined system is solved
    through its normal equations; T, h, rho do not depend on the choice."""
    ctx.prec = int(dig * 3.3219) + 200
    keys = sorted({key for i in S for key in M.pairs[i]["c"]})
    comps = components(M, S)
    anchors = {c[0] for c in comps}
    hstates = [w for c in comps for w in c if w not in anchors]
    nT, nH, nS = len(keys), len(hstates), len(S)
    kT = {key: j for j, key in enumerate(keys)}; kH = {w: nT + j for j, w in enumerate(hstates)}
    iR = nT + nH; kM = {i: iR + 1 + j for j, i in enumerate(S)}
    n = iR + 1 + nS
    LN2 = arb(2).log()
    fq = lambda v: arb(fmpq(v.numerator, v.denominator))
    Dc = {i: sum((fq(v) * fq(r).log() / LN2 for r, v in M.pairs[i]["d"].items()), arb(0)) for i in S}
    hf = {w: R["h"][M.sidx[w]] for c in comps for w in c}
    x = [arb(0)] * n
    Qf = {key: sum(float(M.pairs[i]["c"].get(key, 0)) * R["mu"][i] for i in S) for key in keys}
    Qq = {}
    for key in keys:
        Qq[key[0]] = Qq.get(key[0], 0) + Qf[key]
    for key in keys:
        x[kT[key]] = arb(Qf[key] / Qq[key[0]])
    for c in comps:
        for w in c:
            if w not in anchors:
                x[kH[w]] = arb(hf[w] - hf[c[0]])
    x[iR] = arb(R["U_primal"])
    tot = sum(R["mu"][i] for i in S)
    for i in S:
        x[kM[i]] = arb(R["mu"][i] / tot)
    eqstates = hstates                                    # one flow equation dropped per component (the anchor)
    assert nS + len(eqstates) + 1 + nT == n, "KKT system not square"
    cq_tab = {(i, q): sum((cv for k2, cv in M.pairs[i]["c"].items() if k2[0] == q), Fr(0)) for i in S for q in {k2[0] for k2 in M.pairs[i]["c"]}}

    def assemble(x):
        F = [arb(0)] * n; J = {}
        def add(r, c, v):
            J[(r, c)] = J.get((r, c), arb(0)) + v
        r = 0
        for i in S:
            p = M.pairs[i]; val = Dc[i] - x[iR]
            add(r, iR, arb(-1))
            for key, cv in p["c"].items():
                t = x[kT[key]]; val -= fq(cv) * t.log() / LN2
                add(r, kT[key], -fq(cv) / (t * LN2))
            for w2, pr in p["trans"]:
                if w2 in kH:
                    val += fq(pr) * x[kH[w2]]; add(r, kH[w2], fq(pr))
            if p["w"] in kH:
                val -= x[kH[p["w"]]]; add(r, kH[p["w"]], arb(-1))
            F[r] = val; r += 1
        for w in eqstates:
            val = arb(0)
            for i in S:
                p = M.pairs[i]; co = Fr(int(p["w"] == w)) - sum((pr for w2, pr in p["trans"] if w2 == w), Fr(0))
                if co:
                    val += fq(co) * x[kM[i]]; add(r, kM[i], fq(co))
            F[r] = val; r += 1
        val = arb(-1)
        for i in S:
            val += x[kM[i]]; add(r, kM[i], arb(1))
        F[r] = val; r += 1
        Qk = {key: arb(0) for key in keys}; Qc = {}
        for i in S:
            for key, cv in M.pairs[i]["c"].items():
                Qk[key] += fq(cv) * x[kM[i]]
        for key in keys:
            Qc[key[0]] = Qc.get(key[0], arb(0)) + Qk[key]
        for key in keys:
            F[r] = Qk[key] - x[kT[key]] * Qc[key[0]]
            add(r, kT[key], -Qc[key[0]])
            for i in S:
                cq = cq_tab.get((i, key[0]))
                if cq is None:
                    continue
                add(r, kM[i], fq(M.pairs[i]["c"].get(key, Fr(0))) - x[kT[key]] * fq(cq))
            r += 1
        assert r == n
        return F, J

    # gauge fixing from the float Jacobian
    F, J = assemble(x)
    Jf = np.zeros((n, n))
    for (rr, cc), v in J.items():
        Jf[rr, cc] = float(v.mid())
    rank = lambda A_: int(np.sum(np.linalg.svd(A_, compute_uv=False) > 1e-6 * np.linalg.norm(A_, 2)))
    defect = n - rank(Jf); frozen = []
    if defect:
        cols = list(range(n))
        for i in sorted(S, key=lambda i: -R["mu"][i]):   # freeze large masses first (they stay positive)
            if len(frozen) == defect:
                break
            trial = [c for c in cols if c != kM[i]]
            if rank(Jf[:, trial]) == rank(Jf[:, cols]):
                cols = trial; frozen.append(kM[i])
        assert len(frozen) == defect, "gauge fixing failed (rank defect not in the mass block)"
    cols = [c for c in range(n) if c not in frozen]; nc = len(cols)
    for it in range(80):
        if it:
            F, J = assemble(x)
        A = arb_mat(n, nc); B = arb_mat(n, 1); cpos = {c: j for j, c in enumerate(cols)}
        for (rr, cc), v in J.items():
            if cc in cpos:
                A[rr, cpos[cc]] = v.mid()
        for rr in range(n):
            B[rr, 0] = -F[rr].mid()
        if defect:
            At = A.transpose(); dx = (At * A).solve(At * B)
        else:
            dx = A.solve(B)
        for j, c in enumerate(cols):
            x[c] = (x[c] + dx[j, 0]).mid()
        step = max((dx[j, 0].mid().abs_upper() for j in range(nc)), key=lambda z: float(z.log()) if z > 0 else -1e9)
        lg = float(step.log()) / math.log(10) if step > 0 else -1e9
        if lg < -(dig + 20):
            break
    else:
        raise ZeroDivisionError("Newton did not converge in 80 iterations")
    resid = max((v.mid().abs_upper() for v in assemble(x)[0]), key=lambda z: float(z.log()) if z > 0 else -1e9)
    lr = float(resid.log()) / math.log(10) if resid > 0 else -1e9
    say(f"   Newton: {n} unknowns, rank defect {defect} (masses frozen), {it + 1} iterations, last step 1e{lg:.0f}, residual 1e{lr:.0f}, components {len(comps)}  t={time.time() - T0:.1f}s")
    if lr > -(dig - 30):
        raise ZeroDivisionError(f"KKT residual 1e{lr:.0f} after convergence: inconsistent frozen system")
    tomp = lambda v: mp.mpf(v.str(dig + 30, radius=False))
    return ({key: tomp(x[kT[key]]) for key in keys}, tomp(x[iR]), {i: tomp(x[kM[i]]) for i in S}, keys)



# ------------------------------------------------------------------ step 3: recognition by LLL
def lll_relation(vals, dig):
    """integer relation sum c_i vals_i ~ 0 using the first `dig` digits; returns coefficient list or None."""
    n = len(vals); sc = mp.mpf(10) ** dig
    Mx = fmpz_mat(n, n + 1)
    for i in range(n):
        Mx[i, i] = 1
        Mx[i, n] = int(mp.nint(vals[i] * sc))
    L = Mx.lll()
    row = [int(L[0, j]) for j in range(n)]
    return row


def algdep(x, deg, dig, hold):
    """candidate integer polynomial (low->high) of degree <= deg with root x; None unless the holdout digits agree."""
    with mp.workdps(dig + hold + 30):
        pw = [x ** i for i in range(deg + 1)]
        c = lll_relation(pw, dig)
        res = abs(sum(ci * p for ci, p in zip(c, pw)))
        hgt = max(abs(v) for v in c)
        if hgt == 0 or res > mp.mpf(10) ** -(dig + hold - 10 - len(str(hgt))):
            return None
        if (deg + 1) * len(str(hgt)) > 0.8 * dig:
            return None                                   # chance-sized relation
    return c


LADDER = [2, 4, 8, 16, 32, 48, 64, 96, 128, 160, 192, 224, 256]


def minpoly_num(x, dig, hold, dmax, ladder=None):
    """irreducible integer polynomial (flint fmpz_poly) with root x, by LLL at the ladder degrees (<= dmax); or None."""
    lad = [d for d in (ladder if ladder is not None else LADDER) if d <= dmax]
    if ladder is None and (not lad or lad[-1] < dmax):
        lad.append(dmax)                                  # as xexact2: the last rung is dmax itself
    tried = []
    for dd in lad:
        if (dd + 1) * 8 < dig:                            # need room for coefficients of at least ~8 digits
            wall_check(f"LLL degree {dd}")
            c = algdep(x, dd, dig, hold)
            tried.append(dd)
            if c is not None:
                P = fmpz_poly(c)
                for f, e in P.factor()[1]:
                    cs = [int(v) for v in f.coeffs()]
                    with mp.workdps(dig + hold + 30):
                        val = abs(mp.polyval(cs[::-1], x)); der = abs(mp.polyval([i * cs[i] for i in range(len(cs) - 1, 0, -1)], x)) if len(cs) > 1 else 1
                        if val < mp.mpf(10) ** -(dig + hold - 40) * max(1, der):
                            return f
                return None
    return None


class Field:
    """K = Q[x]/(MP), MP irreducible (fmpz_poly); elements fmpq_poly reduced mod MP; theta isolated at prec bits."""
    def __init__(self, mpoly, theta, dig):
        self.cs = [int(v) for v in mpoly.coeffs()]; self.deg = len(self.cs) - 1
        self.MP = fmpq_poly(self.cs); self.ZERO = fmpq_poly([0]); self.ONE = fmpq_poly([1])
        self.dig = dig
        self.basis_cache = {}
        eps = mp.mpf(10) ** -(dig - 15)
        with mp.workdps(dig + 30):
            lo, hi = theta - eps, theta + eps
        self.TH = arb(mid=arb(mp.nstr((lo + hi) / 2, dig + 25)), rad=arb(mp.nstr(eps, 5)))
        self.lo_s = mp.nstr(lo, dig + 25); self.hi_s = mp.nstr(hi, dig + 25)
        lo_a = arb(self.lo_s); hi_a = arb(self.hi_s)
        slo, shi = self.evp(self.cs, lo_a), self.evp(self.cs, hi_a)
        assert (slo < 0 and shi > 0) or (slo > 0 and shi < 0), "theta not isolated by a sign change"
        d1 = self.evp([i * self.cs[i] for i in range(1, self.deg + 1)], self.TH) if self.deg > 0 else arb(1)
        assert not d1.contains(0), "derivative vanishes on the isolating ball"

    @staticmethod
    def evp(cs, z):
        t = arb(0)
        for c in reversed(cs):
            t = t * z + c
        return t

    def el(self, fr):
        return fmpq_poly([fmpq(fr.numerator, fr.denominator)])

    def red(self, x):
        return x % self.MP

    def mul(self, x, y):
        return (x * y) % self.MP

    def inv(self, x):
        g, s_, t_ = x.xgcd(self.MP)
        assert g.degree() == 0, "not invertible"
        r = (s_ * fmpq_poly([1 / g[0]])) % self.MP
        assert self.mul(r, x) == self.ONE
        return r

    def pow(self, x, n):
        if n < 0:
            x = self.inv(x); n = -n
        r = self.ONE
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

    def _basis(self, dig, hold):
        """LLL-reduced lattice of the rows (e_i | round(theta^i 10^dig)), i < deg, cached per digit level; plus the
        theta powers at dig+hold+30 digits for the holdout test. Same lattice rows as xexact2's lll_relation."""
        key = (dig, hold)
        if key not in self.basis_cache:
            wall_check(f"field-basis LLL (degree {self.deg})")
            with mp.workdps(dig + hold + 30):
                th = mp.mpf(self.TH.mid().str(dig + hold + 25, radius=False))
                pw = [th ** i for i in range(self.deg)]
                sc = mp.mpf(10) ** dig
                n = self.deg
                B = fmpz_mat(n, n + 2)
                for i in range(n):
                    B[i, i] = 1; B[i, n + 1] = int(mp.nint(pw[i] * sc))
            self.basis_cache[key] = (B.lll(), pw, th)
        return self.basis_cache[key]

    def _relation(self, target, dig, hold):
        """integer relation c_0..c_(d-1), c_d among (theta^i, target): incremental re-LLL of the cached reduced basis
        with one appended row (0..0, 1 | round(target 10^dig)); row 0 of the result (as lll_relation). Acceptance tests
        are xexact2's: c_d != 0, holdout residual, chance-size guard."""
        Bred, pw, th = self._basis(dig, hold)
        n = self.deg
        with mp.workdps(dig + hold + 30):
            sc = mp.mpf(10) ** dig
            M = fmpz_mat(n + 1, n + 2)
            for i in range(n):
                for j in range(n + 2):
                    M[i, j] = Bred[i, j]
            M[n, n] = 1; M[n, n + 1] = int(mp.nint(target * sc))
            L = M.lll()
            c = [int(L[0, j]) for j in range(n + 1)]
            if c[-1] == 0:
                return None
            vals = pw + [target]
            res = abs(sum(ci * v for ci, v in zip(c, vals)))
            hgt = max(abs(v) for v in c)
            if res > mp.mpf(10) ** -(dig + hold - 10 - len(str(hgt))) or (self.deg + 1) * len(str(hgt)) > 0.8 * dig:
                return None
        return c

    def _power(self, t, dig, hold):
        c = self._relation(t, dig, hold)
        return None if c is None else fmpq_poly([fmpq(-ci, c[-1]) for ci in c[:-1]])

    def _dual(self, t, dig, hold):
        dcs = [i * self.cs[i] for i in range(1, self.deg + 1)]
        with mp.workdps(dig + hold + 30):
            th = self._basis(dig, hold)[2]
            fp = mp.polyval(dcs[::-1], th)
            c = self._relation(t * fp, dig, hold)
        if c is None:
            return None
        num = fmpq_poly([fmpq(-ci, c[-1]) for ci in c[:-1]])
        return self.mul(num, self.inv(self.red(fmpq_poly(dcs))))

    def recognise(self, t, dig, hold):
        """t (mpf) as an element of K: dual basis theta^i/f'(theta) first, power basis as fallback (--power-first:
        the other order). Untrusted proposal; the exact certificate is the arbiter. None if neither survives."""
        order = (self._power, self._dual) if POWER_FIRST[0] else (self._dual, self._power)
        for fn in order:
            e = fn(t, dig, hold)
            if e is not None:
                return e
        return None

    def rref(self, rows, ncol):
        rows = [r[:] for r in rows]; piv = []; r0 = 0
        for col in range(ncol + 1):
            pr = next((i for i in range(r0, len(rows)) if rows[i][col] != self.ZERO), None)
            if pr is None:
                continue
            rows[r0], rows[pr] = rows[pr], rows[r0]
            iv = self.inv(rows[r0][col]); rows[r0] = [self.mul(iv, x) for x in rows[r0]]
            for i in range(len(rows)):
                if i != r0 and rows[i][col] != self.ZERO:
                    f = rows[i][col]; rows[i] = [self.red(x - self.mul(f, y)) for x, y in zip(rows[i], rows[r0])]
            piv.append(col); r0 += 1
        rankA = sum(1 for p_ in piv if p_ < ncol); rankAb = len(piv)
        sol = [rows[i][ncol] for i in range(ncol)] if rankA == rankAb == ncol else None
        return rankA, rankAb, sol, rows, piv


def rational_nullspace_left(rows):
    """rows: list of lists of Fractions (pairs x states).  Basis of {lambda : lambda^T rows = 0}, integer primitive vectors."""
    Mx = sp.Matrix([[sp.Rational(v.numerator, v.denominator) for v in r] for r in rows])
    out = []
    for v in Mx.T.nullspace():
        den = sp.ilcm(*[sp.Rational(z).q for z in v]); iv = [int(z * den) for z in v]
        g = 0
        for z in iv:
            g = math.gcd(g, abs(z))
        out.append([z // g for z in iv])
    return out


def run(spec, k, dig=600, dmax=96, tamper=False, fake=False, hold=60):
    out = {"spec": spec, "k": k, "dig": dig, "instrument_sha256": hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest(),
           "xmodel_sha256": hashlib.sha256(open(HERE + "/xmodel.py", "rb").read()).hexdigest(), "tamper_T": tamper, "fake_tight": fake}
    mp.mp.dps = dig + 60                                  # global: every mpf below carries the full working precision
    M = XM.build(spec, k)
    R = XF.solve(M)
    S = [i for i in range(len(M.pairs)) if R["mu"][i] > 1e-7]
    Sc = [i for i in range(len(M.pairs)) if R["res"][i] > -1e-7 or i in S]
    out["n_pairs"] = len(M.pairs); out["support"] = [M.label(i) for i in S]; out["float_U"] = float(R["U_primal"])
    unvis = [q for q in M.contexts if R["Qq"][q] < 1e-9]
    out["unvisited_contexts"] = len(unvis)
    say(f"[{spec} k={k}] float U = {R['U_primal']:.12f}; pairs {len(M.pairs)}, support {len(S)}, candidate tight {len(Sc)}, unvisited contexts {len(unvis)}")
    if unvis:
        out["status"] = "OUT-OF-SCOPE: unvisited contexts need a free choice of T (not coded)"; return out
    Tn, rho_n, mu_n, keys = newton(M, R, S, dig)
    out["U_newton"] = mp.nstr(rho_n, 60); out["a_newton"] = mp.nstr(mp.mpf(2) ** (-rho_n), 60)
    # ---- recognition
    ctx.prec = int(dig * 3.3219) + 200
    find = dig - hold - 40
    vals = {}
    for key in keys:
        vals.setdefault(mp.nstr(Tn[key], 40), []).append(key)
    out["distinct_T_values"] = len(vals)

    def try_field(f, t):
        Kt = Field(f, t, dig); TKt = {}; seen = {}
        for key in keys:
            sig = mp.nstr(Tn[key], 60)
            if sig in seen:                               # identical value (60 digits): same proposal; certificate checks it
                TKt[key] = seen[sig]; continue
            e = Kt.recognise(Tn[key], find, hold)
            if e is None:
                return None, key
            TKt[key] = e; seen[sig] = e
        return Kt, TKt

    K = None; theta = Tn[keys[0]]; chain = []
    for trial in range(6):
        lad = None if not chain else [chain[-1] * j for j in range(2, dmax // chain[-1] + 1)]
        f = minpoly_num(theta, find, hold, dmax, lad)
        if f is None:
            say("   recognition: no integer polynomial of degree <=", dmax, "at", find, "digits (trial", trial, ", ladder", lad or "default", ")")
            out["status"] = f"INCONCLUSIVE: no integer polynomial of degree <= {dmax} at {find} digits for the primitive-element candidate"
            out["primitive_chain_degrees"] = chain; return out
        chain.append(f.degree())
        Kt, info = try_field(f, theta)
        if Kt is not None:
            K, TK = Kt, info; break
        theta = theta + (trial + 2) * Tn[info]            # adjoin the first entry not recognised in Q(theta)
    out["primitive_chain_degrees"] = chain
    say("   primitive-element candidates, degrees:", chain, f" t={time.time() - T0:.1f}s")
    if K is None:
        out["status"] = "INCONCLUSIVE: no primitive element found for the field of T (more digits needed, or degree beyond dmax)"; return out
    out["field_degree"] = K.deg; out["field_poly_low_to_high"] = [str(c) for c in K.cs]
    say(f"   field K = Q(theta): degree {K.deg}; all {len(keys)} entries of T recognised in K  t={time.time() - T0:.1f}s")
    fq = K.el
    out["null_tamper"] = bool(tamper)
    if tamper:
        key0 = keys[0]; ctxk = [key for key in keys if key[0] == key0[0]]
        TK[ctxk[0]] = K.red(TK[ctxk[0]] + fq(Fr(1, 1000))); TK[ctxk[1]] = K.red(TK[ctxk[1]] - fq(Fr(1, 1000)))
        say("   NULL tamper-T: entries", ctxk[0], ctxk[1], "shifted by +-1/1000 (row sum kept)")
    # ---- (T) rows
    rows_ok = True; in01 = True
    byq = {}
    for key in keys:
        byq.setdefault(key[0], []).append(key)
    for q, ks in byq.items():
        s_ = K.ZERO
        for key in ks:
            s_ = s_ + TK[key]
        rows_ok &= (K.red(s_) == K.ONE)
    TI = {key: K.emb(TK[key]) for key in keys}
    for key in keys:
        in01 &= bool(TI[key] > 0 and (TI[key] < 1 or TK[key] == K.ONE))   # an entry equal to 1 exactly: a forced output (single reachable key)
    out["cert_T_rows_sum_1"] = bool(rows_ok); out["cert_T_in_01"] = bool(in01)
    coords = lambda x: [str(x[i]) for i in range(K.deg)]
    slab = lambda w: "".join(map(str, w))
    CERT = out["_cert"] = {
        "format": "x3-cert-1", "spec": spec, "k": k, "dig": dig, "tamper_T": tamper, "fake_tight": fake,
        "conventions": "pair label = state digits + '>' + action; state = last k+1 inputs (input-driven) or (s, z_1..z_k) (trapdoor); "
                       "output indices: binary 0/1; dec: y-1 = x_t - x_(t-1) in {-1,0,1} -> index 0,1,2, erasure 3; rllbec/rll12bec: 0,1, erasure 2. "
                       "Field elements: coordinates (power basis 1, theta, ..., theta^(d-1)) as exact rationals.",
        "field": {"poly_low_to_high": [str(c) for c in K.cs], "theta_lo": K.lo_s, "theta_hi": K.hi_s},
        "T": [{"q": list(key[0]), "y": key[1], "coords": coords(TK[key])} for key in keys]}
    # ---- (P) primal law over K
    states_S = sorted({M.pairs[i]["w"] for i in S} | {w2 for i in S for w2, _ in M.pairs[i]["trans"]})
    rows = [[K.ONE] * len(S) + [K.ONE]]
    for w in states_S:
        rows.append([fq(Fr(int(M.pairs[i]["w"] == w)) - sum((pr for w2, pr in M.pairs[i]["trans"] if w2 == w), Fr(0))) for i in S] + [K.ZERO])
    for key in keys:
        row = []
        for i in S:
            c = M.pairs[i]["c"]; cq = sum((cv for k2, cv in c.items() if k2[0] == key[0]), Fr(0))
            row.append(K.red(fq(c.get(key, Fr(0))) - TK[key] * fq(cq)))
        rows.append(row + [K.ZERO])
    rA, rAb, sol, rrows, rpiv = K.rref(rows, len(S))
    if sol is None and rA == rAb:                         # consistent, not unique: fix the free masses at rationals near the numeric law
        free = [c for c in range(len(S)) if c not in rpiv]
        sol = [None] * len(S)
        for c in free:
            sol[c] = fq(Fr(str(mp.nstr(mu_n[S[c]], 12))).limit_denominator(10 ** 6))
        for r_, c in enumerate(rpiv):
            v = rrows[r_][len(S)]
            for c2 in free:
                v = K.red(v - K.mul(rrows[r_][c2], sol[c2]))
            sol[c] = v
        out["primal_free_masses"] = len(free)
    out["primal_rank_A"] = rA; out["primal_rank_Ab"] = rAb; out["primal_unknowns"] = len(S)
    out["cert_primal_consistent"] = bool(rA == rAb); out["primal_unique"] = bool(rA == rAb == len(S))
    say(f"   (P) primal law over K: {len(rows)} equations, {len(S)} unknowns, rank A {rA}, rank [A|b] {rAb}  t={time.time() - T0:.1f}s")
    if sol is not None:
        MU = {i: K.emb(x) for i, x in zip(S, sol)}
        out["cert_primal_positive"] = bool(all(v > 0 for v in MU.values()))
        out["primal_min_mass"] = min(MU.values(), key=lambda v: float(v.mid())).str(12, radius=False)
        out["masses"] = {M.label(i): MU[i].str(20, radius=False) for i in S}
        CERT["support"] = [M.label(i) for i in S]
        CERT["mu"] = [{"pair": M.label(i), "coords": coords(x)} for i, x in zip(S, sol)]
    else:
        out["cert_primal_positive"] = False
    # ---- (I) circulation identities on the candidate tight set
    if fake:
        extra = [i for i in range(len(M.pairs)) if i not in Sc]
        if not extra:
            out["status"] = "NULL fake-tight not applicable: every pair is tight"; out["null_fake_identities_hold"] = None; return out
        def nulldim(idx):
            fr_ = [[Fr(int(M.pairs[i]["w"] == w)) - sum((pr for w2, pr in M.pairs[i]["trans"] if w2 == w), Fr(0)) for w in M.states] for i in idx]
            return len(rational_nullspace_left(fr_))
        base = nulldim(Sc); added = []
        for i in sorted(extra, key=lambda i: -R["res"][i]):
            added.append(i)
            if nulldim(sorted(Sc + added)) > base:
                break
        else:
            out["status"] = "NULL fake-tight not applicable: outside pairs close no circulation"; out["null_fake_identities_hold"] = None; return out
        for i in list(added[:-1]):                        # keep only the pairs the new circulation needs
            trial = [j for j in added if j != i]
            if nulldim(sorted(Sc + trial)) > base:
                added = trial
        worst = added[-1]; Sc = sorted(Sc + added)
        out["null_fake_added"] = [M.label(i) for i in added]
        say("   NULL fake-tight: pairs", [M.label(i) for i in added], "added to the tight set")
    frows = [[Fr(int(M.pairs[i]["w"] == w)) - sum((pr for w2, pr in M.pairs[i]["trans"] if w2 == w), Fr(0)) for w in M.states] for i in Sc]
    LAM = rational_nullspace_left(frows)
    consts = sorted({r for i in Sc for r in M.pairs[i]["d"]})
    def data(lam):
        E = {}; Dd = {}; s_ = 0
        for l, i in zip(lam, Sc):
            if l:
                s_ += l
                for key, cv in M.pairs[i]["c"].items():
                    E[key] = E.get(key, Fr(0)) + l * cv
                for r, cv in M.pairs[i]["d"].items():
                    Dd[r] = Dd.get(r, Fr(0)) + l * cv
        return E, Dd, s_
    info = [data(l) for l in LAM]
    m = 1
    for E, Dd, s_ in info:
        for v in list(E.values()) + list(Dd.values()):
            m = m * v.denominator // math.gcd(m, v.denominator)
    def X(E, Dd):
        x = K.ONE
        for key, v in E.items():
            if v:
                if key not in TK:
                    return None
                x = K.mul(x, K.pow(TK[key], int(v * m)))
        for r, v in Dd.items():
            if v:
                x = K.mul(x, K.pow(fq(r), -int(v * m)))
        return x
    XS = [X(E, Dd) for E, Dd, s_ in info]
    if any(x is None for x in XS):
        out["status"] = "a candidate tight pair uses a context outside the visited set"; out["cert_identities"] = False
        if fake:
            out["null_fake_identities_hold"] = False
        return out
    j0 = min((j for j in range(len(LAM)) if info[j][2] != 0), key=lambda j: abs(info[j][2]))
    s0 = info[j0][2]; X0 = XS[j0]
    if s0 < 0:
        s0 = -s0; X0 = K.inv(X0)
    ident = True
    for j in range(len(LAM)):
        sj = info[j][2]
        lhs = K.pow(XS[j], s0); rhs = K.pow(X0, sj)
        ident &= (lhs == rhs)
    Mexp = m * s0
    out["circulations"] = len(LAM); out["exponent_M"] = Mexp; out["cert_identities"] = bool(ident)
    say(f"   (I) {len(LAM)} circulations on {len(Sc)} tight pairs; common mean reward: {ident};  a^{Mexp} = X_0 in K  t={time.time() - T0:.1f}s")
    CERT["tight"] = [M.label(i) for i in Sc]
    CERT["circulations"] = {"basis_over_tight": [[int(v) for v in l] for l in LAM], "m": m, "j0": j0,
                            "s0_abs": int(s0), "M": int(Mexp), "note": "lambda_j indexed like 'tight'; replay recomputes m, s_j, X_j itself"}
    if fake:
        out["null_fake_identities_hold"] = bool(ident); out["status"] = "NULL-RUN fake-tight"; out["certified_exact"] = False; return out
    X0I = K.emb(X0)
    assert X0I > 0
    aI = (X0I.log() / Mexp).exp(); LN2 = arb(2).log(); rhoI = -aI.log() / LN2
    out["a"] = aI.str(60, radius=False); out["U"] = rhoI.str(60, radius=False); out["U_radius_log10"] = float(rhoI.rad().log()) / math.log(10) if rhoI.rad() > 0 else -1e9
    # ---- (D) dual: potentials and strict inequalities
    GI = []
    for i in range(len(M.pairs)):
        p = M.pairs[i]; v = arb(0); okc = True
        for key, cv in p["c"].items():
            if key not in TI:
                okc = False; break
            v -= arb(fmpq(cv.numerator, cv.denominator)) * TI[key].log() / LN2
        for r, cv in p["d"].items():
            v += arb(fmpq(cv.numerator, cv.denominator)) * arb(fmpq(r.numerator, r.denominator)).log() / LN2
        GI.append(v if okc else None)
    nS = len(M.states)
    aug = [[Fr(0)] * nS for _ in Sc]; rhs = []
    for r_, i in enumerate(Sc):
        p = M.pairs[i]
        for w2, pr in p["trans"]:
            aug[r_][M.sidx[w2]] += pr
        aug[r_][M.sidx[p["w"]]] -= 1
        rhs.append(rhoI - GI[i])
    piv = {}; r0 = 0
    for col in range(nS):
        pr_ = next((r_ for r_ in range(r0, len(aug)) if aug[r_][col] != 0), None)
        if pr_ is None:
            continue
        aug[r0], aug[pr_] = aug[pr_], aug[r0]; rhs[r0], rhs[pr_] = rhs[pr_], rhs[r0]
        f = aug[r0][col]; aug[r0] = [v / f for v in aug[r0]]; rhs[r0] = rhs[r0] / arb(fmpq(f.numerator, f.denominator))
        for r_ in range(len(aug)):
            if r_ != r0 and aug[r_][col] != 0:
                f = aug[r_][col]; aug[r_] = [x - f * y for x, y in zip(aug[r_], aug[r0])]
                rhs[r_] = rhs[r_] - arb(fmpq(f.numerator, f.denominator)) * rhs[r0]
        piv[col] = r0; r0 += 1
    resid_rows = max([abs(float(rhs[r_].mid())) for r_ in range(r0, len(aug))] + [0.0])
    hI = [None] * nS
    for col in range(nS):
        if col not in piv:
            hI[col] = arb(fmpq(Fr(float(R["h"][col])).limit_denominator(10 ** 9).numerator, Fr(float(R["h"][col])).limit_denominator(10 ** 9).denominator))
    for col, r_ in piv.items():
        v = rhs[r_]
        for c2 in range(nS):
            if c2 not in piv and aug[r_][c2] != 0:
                v = v - arb(fmpq(aug[r_][c2].numerator, aug[r_][c2].denominator)) * hI[c2]
        hI[col] = v
    worst = None; strict = True; ntested = 0
    for i in range(len(M.pairs)):
        if i in Sc:
            continue
        p = M.pairs[i]
        if GI[i] is None:
            strict = False; continue
        res = GI[i] - rhoI - hI[M.sidx[p["w"]]]
        for w2, pr in p["trans"]:
            res += arb(fmpq(pr.numerator, pr.denominator)) * hI[M.sidx[w2]]
        ntested += 1
        if not (res < 0):
            strict = False
        if worst is None or float(res.mid()) > worst[1]:
            worst = (M.label(i), float(res.mid()))
    out["tight_pairs"] = [M.label(i) for i in Sc]; out["tight_not_support"] = [M.label(i) for i in Sc if i not in S]
    out["dual_strict_pairs"] = ntested; out["cert_dual_strict"] = bool(strict)
    out["dual_largest_strict_residual"] = worst[1] if worst else None; out["dual_largest_strict_pair"] = worst[0] if worst else None
    out["dual_consistency_float"] = resid_rows
    CERT["h_hint"] = {slab(M.states[c]): str(Fr(hI[c].mid().str(50, radius=False))) for c in range(nS)}
    CERT["h_balls"] = {slab(M.states[c]): hI[c].str(30, radius=True) for c in range(nS)}
    CERT["strict_residual_balls"] = {}
    for i in range(len(M.pairs)):
        if i in Sc or GI[i] is None:
            continue
        res_ = GI[i] - rhoI - hI[M.sidx[M.pairs[i]["w"]]]
        for w2, pr in M.pairs[i]["trans"]:
            res_ += arb(fmpq(pr.numerator, pr.denominator)) * hI[M.sidx[w2]]
        CERT["strict_residual_balls"][M.label(i)] = res_.str(20, radius=True)
    CERT["U"] = rhoI.str(60, radius=True); CERT["a"] = aI.str(60, radius=True)
    say(f"   (D) {ntested} pairs outside the tight set, all certified strictly below rho: {strict}; largest {worst}  t={time.time() - T0:.1f}s")
    cert = all(out[kk] for kk in ("cert_T_rows_sum_1", "cert_T_in_01", "cert_primal_consistent", "cert_primal_positive", "cert_identities", "cert_dual_strict"))
    out["certified_exact"] = bool(cert)
    # ---- loop identity and field membership of a
    with mp.workdps(dig + 30):
        a_n = mp.mpf(2) ** (-rho_n)
    aK = K.recognise(a_n, find, hold)
    a_in_K = False
    if aK is not None:
        a_in_K = (K.pow(aK, Mexp) == X0) and bool(K.emb(aK) > 0)
    out["a_in_field_of_T"] = bool(a_in_K)
    out["a_equals_T_entry"] = [f"{''.join(map(str, key[0]))}|{key[1]}" for key in keys if a_in_K and TK[key] == aK]
    # ---- minimal polynomial of a
    with mp.workdps(dig + 30):
        x0n = a_n ** Mexp
    out["a_minpoly_degree"] = None
    if K.deg > 64:
        g = None; out["a_minpoly_skipped"] = "deg K > 64 (descriptive item, skipped by design)"
    else:
        g = minpoly_num(x0n, find, hold, K.deg)
    if g is not None:
        gc = [int(v) for v in g.coeffs()]
        acc = K.ZERO
        for c in reversed(gc):
            acc = K.red(acc * X0 + fmpq_poly([c]))
        if acc == K.ZERO and Mexp * g.degree() <= 4000:
            big = [0] * (Mexp * g.degree() + 1)
            for i_, c in enumerate(gc):
                big[i_ * Mexp] = c
            facs = fmpz_poly(big).factor()[1]
            hit = []; clear = True
            for f, e in facs:
                v = Field.evp([int(c) for c in f.coeffs()], aI)
                if v.contains(0):
                    hit.append(f)
            if len(hit) == 1:
                f = hit[0]; cs = [int(c) for c in f.coeffs()]
                if cs[-1] < 0:
                    cs = [-c for c in cs]
                out["a_minpoly_degree"] = len(cs) - 1; out["a_minpoly_low_to_high"] = [str(c) for c in cs]
                out["a_minpoly_factor_count"] = len(facs)
                d1 = Field.evp([i_ * cs[i_] for i_ in range(1, len(cs))], aI) if len(cs) > 2 else arb(1)
                out["a_root_isolated"] = bool(not d1.contains(0))
                say(f"   minimal polynomial of a = 2^-U: degree {len(cs) - 1} (g(x^{Mexp}) has {len(facs)} irreducible factors; exactly one vanishes at a)")
    out["status"] = "EXACT" if cert else "NOT CERTIFIED"
    out["seconds"] = time.time() - T0
    say(f"   => U_{k}({spec}) = {out['U'][:40]}  certified_exact = {cert}  a in Q(T): {a_in_K}  t={time.time() - T0:.1f}s")
    return out


if __name__ == "__main__":
    spec, k, outp = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    tiers = [int(v) for v in sys.argv[sys.argv.index("--dig") + 1].split(",")] if "--dig" in sys.argv else [600, 3000]
    dmax = int(sys.argv[sys.argv.index("--dmax") + 1]) if "--dmax" in sys.argv else 64
    if "--wall" in sys.argv:
        WALL[0] = float(sys.argv[sys.argv.index("--wall") + 1])
    POWER_FIRST[0] = "--power-first" in sys.argv
    for dig in tiers:                                     # precision tiers: recognition INCONCLUSIVE -> more digits
        try:
            res = run(spec, k, dig, dmax, "--tamper-T" in sys.argv, "--fake-tight" in sys.argv)
        except WallStop as e:
            res = {"spec": spec, "k": k, "dig": dig, "status": f"INCONCLUSIVE: {e}", "certified_exact": False}
            say("   WALL", str(e))
            break
        except (AssertionError, ZeroDivisionError) as e:  # every item records an outcome, never crashes silently
            res = {"spec": spec, "k": k, "dig": dig, "status": f"ERROR: {type(e).__name__}: {e}", "certified_exact": False}
            say("   ERROR", repr(e))
        if not str(res.get("status", "")).startswith("INCONCLUSIVE"):
            break
    res["tiers"] = tiers; res["dmax"] = dmax; res["wall"] = WALL[0] if WALL[0] < 1e17 else None
    res["power_first"] = POWER_FIRST[0]
    res["instrument_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()
    res["xmodel3_sha256"] = hashlib.sha256(open(X3 + "/xmodel3.py", "rb").read()).hexdigest()
    cert = res.pop("_cert", None)
    if cert is not None:
        cert["instrument_sha256"] = res["instrument_sha256"]; cert["status_of_run"] = res.get("status")
        cp_ = outp[:-5] + "_cert.json" if outp.endswith(".json") else outp + "_cert.json"
        json.dump(cert, open(cp_, "w"), indent=1)
        res["certificate_file"] = os.path.basename(cp_)
        res["certificate_sha256"] = hashlib.sha256(open(cp_, "rb").read()).hexdigest()
    res["log"] = LOG
    json.dump(res, open(outp, "w"), indent=1)
    print("status:", res.get("status"), "| certificate:", res.get("certificate_file"))
