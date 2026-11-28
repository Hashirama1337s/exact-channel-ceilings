"""xfloat.py (lane X) - EXPLORATORY, NOT SEALED. Float primal + dual solve of U_k for a model from xmodel.py.
usage: xfloat.py SPEC kmax [kmin]   -> explore/float_<spec>_k<k>.json ; prints value, support, tight set, plateau test."""
import sys, json, math
import numpy as np, cvxpy as cp
sys.dont_write_bytecode = True
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import xmodel as XM


def solve(M, verbose=False):
    nP = len(M.pairs); nS = len(M.states)
    keys = sorted({key for p in M.pairs for key in p["c"]})
    kidx = {key: i for i, key in enumerate(keys)}
    ctxs = M.contexts; cidx = {q: i for i, q in enumerate(ctxs)}
    C = np.zeros((nP, len(keys))); D = np.zeros(nP); A = np.zeros((nS, nP))
    for i, p in enumerate(M.pairs):
        for key, v in p["c"].items():
            C[i, kidx[key]] = float(v)
        D[i] = sum(float(v) * math.log2(float(r)) for r, v in p["d"].items())
        A[M.sidx[p["w"]], i] += 1
        for w2, pr in p["trans"]:
            A[M.sidx[w2], i] -= float(pr)
    S = np.zeros((len(keys), len(keys)))                      # maps Q(q,y) -> Q(q) repeated
    for key, i in kidx.items():
        for key2, j in kidx.items():
            if key2[0] == key[0]:
                S[i, j] = 1
    mu = cp.Variable(nP, nonneg=True)
    Q = C.T @ mu
    prob = cp.Problem(cp.Maximize(-cp.sum(cp.rel_entr(Q, S @ Q)) / math.log(2) + D @ mu), [cp.sum(mu) == 1, A @ mu == 0])
    prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-13, tol_gap_rel=1e-13, tol_feas=1e-13, max_iter=500)
    U = prob.value; muv = np.maximum(mu.value, 0)
    # dual: min rho s.t. G_T(w,a) + (P_a h)(w) - h(w) <= rho
    t = cp.Variable(len(keys)); h = cp.Variable(nS); rho = cp.Variable()
    cons = [-(C @ t) / math.log(2) + D - A.T @ h <= rho, h[0] == 0]
    for q in ctxs:
        ids = [i for key, i in kidx.items() if key[0] == q]
        cons.append(cp.log_sum_exp(t[ids]) <= 0)
    dprob = cp.Problem(cp.Minimize(rho), cons)
    dprob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-13, tol_gap_rel=1e-13, tol_feas=1e-13, max_iter=500)
    Ud = dprob.value
    T = {key: float(np.exp(t.value[i])) for key, i in kidx.items()}
    res = -(C @ t.value) / math.log(2) + D - A.T @ h.value - rho.value
    Qv = C.T @ muv; Qq = {}
    for key, i in kidx.items():
        Qq[key[0]] = Qq.get(key[0], 0) + Qv[i]
    return {"U_primal": U, "U_dual": Ud, "mu": muv, "T": T, "h": h.value, "res": res, "Qq": Qq, "keys": keys, "Qv": Qv}


def lift_feasible(spec, k, R):
    """plateau test U_{k+1} = U_k: is there a stationary law on the order-(k+1) model whose output is order-k Markov
    with table T (visited contexts)?  Float LP residual (EXPLORATORY)."""
    M2 = XM.build(spec, k + 1); nP = len(M2.pairs); nS = len(M2.states)
    keys = sorted({key for p in M2.pairs for key in p["c"]}); kidx = {key: i for i, key in enumerate(keys)}
    C = np.zeros((nP, len(keys))); A = np.zeros((nS, nP))
    for i, p in enumerate(M2.pairs):
        for key, v in p["c"].items():
            C[i, kidx[key]] = float(v)
        A[M2.sidx[p["w"]], i] += 1
        for w2, pr in p["trans"]:
            A[M2.sidx[w2], i] -= float(pr)
    mu = cp.Variable(nP, nonneg=True); Q = C.T @ mu
    rows = []
    for (q, y), i in kidx.items():
        tv = R["T"].get((q[1:], y))
        if tv is None:
            return None
        ids = [j for key, j in kidx.items() if key[0] == q]
        rows.append(Q[i] - tv * cp.sum(Q[ids]))
    prob = cp.Problem(cp.Minimize(cp.norm1(cp.hstack(rows))), [cp.sum(mu) == 1, A @ mu == 0])
    prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-13, tol_gap_rel=1e-13, tol_feas=1e-13)
    return prob.value


if __name__ == "__main__":
    spec = sys.argv[1]; kmax = int(sys.argv[2]); kmin = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    prev = None
    for k in range(kmin, kmax + 1):
        M = XM.build(spec, k); R = solve(M)
        sup = [M.label(i) for i in range(len(M.pairs)) if R["mu"][i] > 1e-7]
        tight = [M.label(i) for i in range(len(M.pairs)) if R["res"][i] > -1e-7]
        unvis = [q for q in M.contexts if R["Qq"][q] < 1e-9]
        lf = None   # lift test not used: as coded it is necessary, not sufficient; plateaus are read from U_k - U_(k-1)
        print(f"NOT SEALED {spec} k={k}: U primal {R['U_primal']:.12f} dual {R['U_dual']:.12f} 2^-U {2 ** -R['U_primal']:.12f}"
              f" | pairs {len(M.pairs)} support {len(sup)} tight {len(tight)} | contexts {len(M.contexts)} unvisited {len(unvis)}"
              f" | lift k->k+1 L1 residual {lf if lf is None else format(lf, '.3e')}"
              + ("" if prev is None else f" | U_k - U_k-1 = {R['U_primal'] - prev:.3e}"), flush=True)
        print("   support:", " ".join(sup))
        print("   tight not in support:", " ".join(sorted(set(tight) - set(sup))))
        prev = R["U_primal"]
        out = {"label": "EXPLORATORY NOT SEALED", "spec": spec, "k": k, "U_primal": R["U_primal"], "U_dual": R["U_dual"],
               "support": sup, "tight": tight, "mu": [float(v) for v in R["mu"]], "h": [float(v) for v in R["h"]],
               "T": {"".join(map(str, q)) + "|" + str(y): v for (q, y), v in R["T"].items()},
               "unvisited": ["".join(map(str, q)) for q in unvis], "lift_resid": lf}
        json.dump(out, open(f"float_{spec.replace(':', '_').replace('/', '-')}_k{k}.json", "w"), indent=1)
