# EXACT VERIFIER for order-k ceiling certificates of the binary Ising channel (Berger-Bonomi Is(1/2), feedforward).
# BAR-ISUB1 (ledger 7b6345e628). Reads ONLY the certificate JSON.
#
# Channel: state s_{t-1} = x_{t-1}; y_t = x_t if x_t == x_{t-1}, else a fair coin (1911.02113 Sec. V-B).
# Certificate (json): "channel" = "ising", "k"; order-k test law T(0|q) = T0_num[q] / T_den, T(1|q) = 1 - T(0|q), each
# strictly in (0,1); q = (y_{t-k}, ..., y_{t-1}) as a binary number, oldest output = most significant bit.
# Potential h(z) = h_num[z] / h_den on the 2^(k+1) de Bruijn states z = (x_{t-k-1}, ..., x_{t-1}) (oldest = MSB).
# Claimed bound rho = rho_num / rho_den (exact rational).
#
# Edge w = (x_{t-k-1}, ..., x_t) (k+2 bits, oldest = MSB); prev(w) = w >> 1, next(w) = w mod 2^(k+1).
#   f_T(w) = sum_{y_{t-k..t}} P(y | w) (-log2 T(y_t | y_{t-k..t-1})) - 1[x_t != x_{t-1}]       (F1, F2)
# The verifier computes the exact rational
#   rho_up = max_w [ f_up(w) + h(next(w)) - h(prev(w)) ]
# where f_up >= f_T replaces every -log2 T(y|q) by an exact dyadic upper bound (arb enclosure at 192 bits, upper endpoint,
# rounded UP to a multiple of 2^-64). Everything after the logs is exact integer arithmetic; P(y|w) are exact powers of 1/2.
# It checks every edge inequality f_up(w) + h(next) - h(prev) <= rho (claimed) and REJECTS (exit 1) on any violation.
# C <= rho_up <= rho by the dual bound + telescoping (BAR-ISUB1 "Certificate").
#
# Self-tests on every call:
#   (S1') channel kernel chan() vs the 1911.02113 coin definition (y = x_t or s_{t-1} w.p. 1/2 each), exact, n <= 8;
#   (S2') F1: given (x_0, x^n) the output law is uniform on exactly 2^{#transitions} sequences (H = #transitions), n <= 8;
#   (S3') integer local-operator recursion == brute-force path enumeration (chan(), exact Fractions) for random rational
#         terminal tables, k = 1..6, all windows;
#   (S4') for the certificate itself when k <= 8: f_up by recursion == f_up by full path enumeration (incl. y_t), all edges.
# Usage: verify_ising.py cert.json [cert2.json ...]   (exit 1 on any failure)
import sys, json, time, itertools, random, hashlib
from fractions import Fraction
import numpy as np
from flint import arb, fmpq, ctx

ctx.prec = 192
P_LOG = 64  # log upper bounds are multiples of 2^-P_LOG


# ---------------------------------------------------------------- channel (trusted base)
def chan(x, s):
    """Ising kernel: list of (y, prob). x == s: y = x. x != s: y uniform."""
    if x == s:
        return [(x, Fraction(1))]
    return [(0, Fraction(1, 2)), (1, Fraction(1, 2))]


def selftest_channel(nmax=8):
    for n in range(1, nmax + 1):
        for x0 in (0, 1):
            for xs in itertools.product((0, 1), repeat=n):
                lay = {(): Fraction(1)}
                s = x0
                for x in xs:
                    new = {}
                    for ys, p in lay.items():
                        for y, q in chan(x, s):
                            new[ys + (y,)] = new.get(ys + (y,), 0) + p * q
                    lay = new
                    s = x
                # coin definition: B_t fair; y = x_t (B=0) or s_{t-1} (B=1); s_t = x_t
                cj = {}
                for B in itertools.product((0, 1), repeat=n):
                    s = x0; ys = ()
                    for x, b in zip(xs, B):
                        ys += ((s if b else x),)
                        s = x
                    cj[ys] = cj.get(ys, 0) + Fraction(1, 2 ** n)
                if {a: b for a, b in cj.items() if b} != {a: b for a, b in lay.items() if b}:
                    raise SystemExit(f"FAIL (S1') n={n} x0={x0} x={xs}")
                ntr = sum(1 for i in range(n) if xs[i] != (x0 if i == 0 else xs[i - 1]))
                sup = [p for p in lay.values() if p]
                if len(sup) != 2 ** ntr or any(p != Fraction(1, 2 ** ntr) for p in sup):
                    raise SystemExit(f"FAIL (S2') F1 n={n} x0={x0} x={xs}")
    return True


# ---------------------------------------------------------------- f: two independent evaluations
def op_recursion(k, term):
    """term: flat array (len 2^(k+2), C order) indexed by (y_{t-k}..y_{t-1}, x_{t-1}, x_t), entries int or Fraction,
    at some scale. Returns flat array indexed by (x_{t-k-1}..x_t) of 2^k * E[term] (exact: agree case doubled, disagree
    case summed; each step replaces the youngest unresolved y by the next older x)."""
    V = np.array(term, dtype=object).reshape([2] * (k + 2))
    for j in range(k):
        a = k - 1 - j                    # axis holding y_{t-1-j}; axis a+1 holds x_{t-1-j}
        O = np.moveaxis(V, (a, a + 1), (0, 1))
        N = np.empty_like(O)
        for v in (0, 1):
            N[v, v] = 2 * O[v, v]        # u == v: y = x_{t-1-j} = v
            N[1 - v, v] = O[0, v] + O[1, v]  # u != v: y fair coin
        V = np.moveaxis(N, (0, 1), (a, a + 1))
    return V.reshape(-1)


def brute_expect(k, term_fn):
    """exact path enumeration: for each window x_0..x_{k+1} (x_0 = x_{t-k-1}), sum over y_1..y_k (y_i via chan(x_i, x_{i-1}))
    of P * term_fn(q, x_k, x_{k+1})."""
    out = []
    for xs in itertools.product((0, 1), repeat=k + 2):
        lay = [((), Fraction(1))]
        for i in range(1, k + 1):
            lay = [(ys + (y,), p * q) for (ys, p) in lay for (y, q) in chan(xs[i], xs[i - 1])]
        val = Fraction(0)
        for ys, p in lay:
            q = 0
            for y in ys:
                q = (q << 1) | y
            val += p * term_fn(q, xs[k], xs[k + 1])
        out.append(val)
    return out


def selftest_recursion(kmax=6, seed=20261122):
    rnd = random.Random(seed)
    for k in range(1, kmax + 1):
        term = [Fraction(rnd.randint(-10 ** 6, 10 ** 6), rnd.randint(1, 10 ** 6)) for _ in range(2 ** (k + 2))]
        rec = op_recursion(k, term)
        br = brute_expect(k, lambda q, a, b: term[(q << 2) | (a << 1) | b])
        for i in range(len(br)):
            if rec[i] != br[i] * 2 ** k:
                raise SystemExit(f"FAIL (S3') recursion != brute force at k={k}, window {i}")
    return True


# ---------------------------------------------------------------- arithmetic helpers
def exact_upper(a):
    u = a.upper()
    m, e = u.man_exp()
    m, e = int(m), int(e)
    return Fraction(m * 2 ** e) if e >= 0 else Fraction(m, 2 ** (-e))


def ceil_div(a, b):
    return -((-a) // b)


def log_upper_ints(T0num, Tden):
    """integer L[q][y] with L / 2^P_LOG >= -log2 T(y|q)."""
    ln2 = arb(2).log()
    L = []
    for n in T0num:
        row = []
        for num in (n, Tden - n):
            v = -(arb(fmpq(num, Tden)).log() / ln2)
            fu = exact_upper(v)
            row.append(ceil_div(fu.numerator * 2 ** P_LOG, fu.denominator))
        L.append(row)
    return L


def f_up_scaled(k, L):
    """integer array F over edges w with F[w] / 2^(P_LOG+1+k) = f_up(w)."""
    nq = 2 ** k
    term = []
    for q in range(nq):
        for a in (0, 1):          # x_{t-1}
            for b in (0, 1):      # x_t
                if a == b:
                    term.append(2 * L[q][b])                       # 2^(P+1) * (-log2 T(b|q))
                else:
                    term.append(L[q][0] + L[q][1] - 2 ** (P_LOG + 1))  # 2^(P+1) * (avg -log2 T - 1)
    return op_recursion(k, term)


def f_up_brute_check(k, L, F):
    """(S4') full path enumeration including y_t through chan(), exact Fractions."""
    out = []
    for xs in itertools.product((0, 1), repeat=k + 2):
        lay = [((), Fraction(1))]
        for i in range(1, k + 2):
            lay = [(ys + (y,), p * q) for (ys, p) in lay for (y, q) in chan(xs[i], xs[i - 1])]
        val = Fraction(0)
        for ys, p in lay:
            q = 0
            for y in ys[:k]:
                q = (q << 1) | y
            val += p * Fraction(L[q][ys[k]], 2 ** P_LOG)
        val -= 1 if xs[k] != xs[k + 1] else 0
        out.append(val)
    sc = 2 ** (P_LOG + 1 + k)
    for i in range(len(out)):
        if out[i] * sc != F[i]:
            raise SystemExit(f"FAIL (S4') f_up recursion != path enumeration at edge {i}")
    return True


def residuals(k, F, hnum, hden):
    """integer R[w] with R[w] / (hden * 2^E) = f_up(w) + h(next) - h(prev), E = P_LOG+1+k."""
    E = P_LOG + 1 + k
    nW = 2 ** (k + 2); mask = 2 ** (k + 1) - 1
    H = np.array(hnum, dtype=object)
    w = np.arange(nW)
    return hden * F + (2 ** E) * (H[w & mask] - H[w >> 1]), E


def dec_up(fr, dp):
    v = ceil_div(fr.numerator * 10 ** dp, fr.denominator)
    sign = "-" if v < 0 else ""
    v = abs(v)
    return f"{sign}{v // 10 ** dp}.{v % 10 ** dp:0{dp}d}"


# ---------------------------------------------------------------- main check
def verify(path=None, cert=None, quiet=False):
    t0 = time.time()
    raw = open(path, "rb").read() if cert is None else None
    C = json.loads(raw) if cert is None else cert
    assert C["channel"] == "ising" and C["route"] == "order-k de Bruijn dual"
    k = int(C["k"]); nq = 2 ** k; nz = 2 ** (k + 1)
    Tden = int(C["T_den"]); T0 = [int(v) for v in C["T0_num"]]
    assert len(T0) == nq and all(0 < n < Tden for n in T0), "T rows must lie strictly in (0,1)"
    hden = int(C["h_den"]); hn = [int(v) for v in C["h_num"]]
    assert len(hn) == nz and hden > 0
    rho = Fraction(int(C["rho_num"]), int(C["rho_den"]))
    L = log_upper_ints(T0, Tden)
    F = f_up_scaled(k, L)
    s4 = False
    if k <= 8:
        f_up_brute_check(k, L, F); s4 = True
    R, E = residuals(k, F, hn, hden)
    D = hden * 2 ** E
    ib = max(range(len(R)), key=lambda i: R[i])
    best = Fraction(int(R[ib]), D)
    # every edge against the claim: R[w] <= rho * D  <=>  R[w] * rho_den <= rho_num * D
    lhs_bound = rho.numerator * D
    viol = sum(1 for r in R if r * rho.denominator > lhs_bound)
    ok = viol == 0
    sha = hashlib.sha256(raw).hexdigest() if raw is not None else None
    dt = time.time() - t0
    if not quiet:
        print(f"cert {path}")
        print(f"  k={k} states={nz} edges={2*nz}; T rows in (0,1): PASS; T_den = 2^{Tden.bit_length()-1}; h_den = {hden}; "
              f"logs: arb {ctx.prec}-bit, dyadic 2^-{P_LOG} up" + ("; (S4') f_up == path enumeration: PASS" if s4 else ""))
        print(f"  computed rho_up = max_w residual (rounded up) = {dec_up(best, 12)}   [15 dp: {dec_up(best, 15)}]"
              f"   argmax edge w = {format(ib, f'0{k+2}b')}")
        print(f"  claimed rho = {dec_up(rho, 15)} (exact rational in file); edges violating f_up + h(next) - h(prev) <= rho: "
              f"{viol} of {len(R)} -> {'PASS' if ok else 'REJECT'}")
        print(f"  CERTIFIED: C_Ising <= {dec_up(rho, 12) if ok else 'NONE (rejected)'}")
        if sha:
            print(f"  sha256 {sha}")
        print(f"  verifier time {dt:.2f}s")
    return best, rho, ok, viol, sha


def main(paths):
    t = time.time()
    selftest_channel(8)
    selftest_recursion(6)
    print(f"self-tests (S1') kernel == coin definition n<=8, (S2') F1 uniform on 2^#transitions n<=8, "
          f"(S3') recursion == brute force k=1..6: PASS ({time.time()-t:.1f}s)")
    allok = True
    for p in paths:
        _, _, ok, _, _ = verify(p)
        allok = allok and ok
    if not allok:
        print("RESULT: REJECT")
        sys.exit(1)
    print("RESULT: PASS")


if __name__ == "__main__":
    main(sys.argv[1:])
