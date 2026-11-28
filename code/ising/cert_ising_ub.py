"""Certificate BUILDER for the order-k Ising ceiling (BAR-ISUB1, ledger 7b6345e628). Float search, exact output.

1. Optimal order-k test law T: solved directly from the dual (as TRAPDOOR/build-ub4/ip_sym.py, adapted to the Ising
   de Bruijn chain): min rho s.t. rho + h(prev w) - h(next w) >= g_T(w) for every edge w, with
   g_T(w) = -(1/ln2) sum_{q,y} P(q,y|w) t(q,y) - 1[x_t != x_{t-1}], t = ln T, logsumexp_y t(q,y) <= 0;
   complement symmetry on t (R1). Option --Tsrc primal reads design/T_k{k}.npy (conditional output law of the primal).
2. Snap T(0|q) to dyadics with denominator 2^D (D = 40 or 48), numerators clamped to [1, 2^D - 1], complement-symmetric.
3. Exact upper logs (verify_ising.log_upper_ints), exact f_up; float value iteration (max-mean-cycle) for h on the
   deterministic de Bruijn graph; h snapped to denominator 2^48; rho = exact max residual (rational).
4. Writes certificate JSON (exact integers) for verify_ising.py.
usage: cert_ising_ub.py k D out.json [--Tsrc dual|primal] [--perturb q]   (--perturb: multiply T(1|q) by 1.01, renormalise,
       symmetry left broken at that entry; K3)
"""
import sys, json, time
from fractions import Fraction
import numpy as np, scipy.sparse as sp
sys.dont_write_bytecode = True
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import verify_ising as V

k = int(sys.argv[1]); Dbits = int(sys.argv[2]); out = sys.argv[3]
Tsrc = sys.argv[sys.argv.index("--Tsrc") + 1] if "--Tsrc" in sys.argv else "dual"
pert = int(sys.argv[sys.argv.index("--perturb") + 1]) if "--perturb" in sys.argv else None
t0 = time.time()
W = k + 2; nW = 2 ** W; nq = 2 ** k; nz = 2 ** (k + 1); mask = nz - 1
w = np.arange(nW)
xs = (w[:, None] >> (W - 1 - np.arange(W))[None, :]) & 1
trans = (xs[:, -1] != xs[:, -2]).astype(float)
prev = w >> 1; nxt = w & mask


def build_Mu():
    rows = np.arange(nW); codes = np.zeros(nW, np.int64); probs = np.ones(nW)
    for i in range(1, W):
        agree = xs[rows, i] == xs[rows, i - 1]
        ra, rd = rows[agree], rows[~agree]
        codes = np.concatenate([(codes[agree] << 1) | xs[ra, i], codes[~agree] << 1, (codes[~agree] << 1) | 1])
        probs = np.concatenate([probs[agree], probs[~agree] / 2, probs[~agree] / 2])
        rows = np.concatenate([ra, rd, rd])
    return sp.csr_matrix((probs, (rows, codes)), shape=(nW, 2 * nq))   # column = q*2 + y_t


def solve_dual():
    import cvxpy as cp
    Mu = build_Mu()
    col = np.arange(2 * nq); ccol = (nq - 1 - (col >> 1)) * 2 + (1 - (col & 1))
    ucol, tcol = np.unique(np.minimum(col, ccol), return_inverse=True); nT = len(ucol)
    Ec = sp.csr_matrix((np.ones(2 * nq), (col, tcol)), shape=(2 * nq, nT))
    Mt = (Mu @ Ec).tocsr()
    Dh = (sp.csr_matrix((np.ones(nW), (w, prev)), shape=(nW, nz)) - sp.csr_matrix((np.ones(nW), (w, nxt)), shape=(nW, nz))).tocsr()
    qs = np.arange(nq); keep = qs[qs < nq - 1 - qs]
    i0 = tcol[keep * 2]; i1 = tcol[keep * 2 + 1]
    t = cp.Variable(nT); h = cp.Variable(nz); rho = cp.Variable()
    cons = [cp.log_sum_exp(cp.vstack([t[i0], t[i1]]), axis=0) <= 0, h[0] == 0,
            rho + Dh @ h + (Mt @ t) / np.log(2) >= -trans]
    prob = cp.Problem(cp.Minimize(rho), cons)
    prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-13, tol_gap_rel=1e-13, tol_feas=1e-13, tol_ktratio=1e-10, max_iter=500)
    T = np.exp(t.value[tcol].reshape(nq, 2)); T = T / T.sum(1, keepdims=True)
    print(f"  dual solve: rho_float = {float(rho.value):.12f} status={prob.status} nnz(Mu)={Mu.nnz} ({time.time()-t0:.1f}s)", flush=True)
    return T, float(rho.value)


if Tsrc == "dual":
    T, rho_float = solve_dual()
else:
    T = np.load(f"T_k{k}.npy"); rho_float = None
den = 2 ** Dbits
T0 = T[:, 0].copy()
if pert is not None:
    t1 = T[pert, 1] * 1.01; T0[pert] = 1 - t1 / (T[pert, 0] + t1)   # renormalise row pert
num = np.empty(nq, dtype=object)
for q in range(nq):
    cq = nq - 1 - q
    if q < cq or q == pert or cq == pert:
        num[q] = min(max(int(round(T0[q] * den)), 1), den - 1)
for q in range(nq):
    if num[q] is None:
        num[q] = den - num[nq - 1 - q]          # complement symmetry T(0|~q) = T(1|q)
T0num = [int(v) for v in num]
L = V.log_upper_ints(T0num, den)
F = V.f_up_scaled(k, L)
E = V.P_LOG + 1 + k
f = np.array([float(Fraction(int(v), 2 ** E)) for v in F])
G = f.reshape(nz, 2); NX = np.stack([((np.arange(nz) << 1) | a) & mask for a in (0, 1)], 1)
h = np.zeros(nz)
for it in range(200000):
    best = np.max(G + h[NX], 1)
    d = best - h
    lo, hi = d.min(), d.max()
    hn = 0.5 * h + 0.5 * best
    h = hn - hn[0]
    if hi - lo < 1e-13:
        break
hden = 2 ** 48
hnum = [int(round(v * hden)) for v in h]
R, E2 = V.residuals(k, F, hnum, hden)
Dn = hden * 2 ** E2
rmax = max(int(r) for r in R)
rho = Fraction(rmax, Dn)
cert = {"channel": "ising", "route": "order-k de Bruijn dual", "k": k, "T_den": str(den), "T0_num": [str(v) for v in T0num],
        "h_den": str(hden), "h_num": [str(v) for v in hnum], "rho_num": str(rho.numerator), "rho_den": str(rho.denominator),
        "rho_decimal_up15": V.dec_up(rho, 15),
        "meta": {"bar": "BAR-ISUB1 7b6345e628", "T_source": Tsrc, "snap_bits": Dbits, "perturb_q": pert,
                 "dual_rho_float": rho_float, "value_iteration": [int(it), float(lo), float(hi)]}}
json.dump(cert, open(out, "w"))
print(f"k={k} D=2^{Dbits} Tsrc={Tsrc} perturb={pert}: VI {it} its bracket [{lo:.13f}, {hi:.13f}]; exact rho = "
      f"{V.dec_up(rho, 15)} (rounded up); tail T(1|1^k) = {1 - T0num[-1] / den:.10f}, 2^-rho = {2 ** -float(rho):.10f}; "
      f"wrote {out} ({time.time()-t0:.1f}s)", flush=True)
