"""sysbuild.py (lane D instrument 1 of 3): the TIE SYSTEM of an exact cell, built from the channel model and a pair set alone.

Input : SPEC, k, a set P of pairs (labels as in xmodel: state digits + '>' + action).  NOTHING else: no table T, no
        field, no numerical solve is read.  (run_d.py passes the certificate's "tight" list as P.)
Object (DESIGN-D.md section 2; from PROOF-X.md Proposition B (P),(I)):
  V   = rational space of signed stationary vectors lambda on P, modulo N = the common kernel of all forms below
        (realised on a coordinate complement of N; dim J)
  forms on V: Q(q,y)(lambda) = sum_pairs lambda c_pair(q,y),  Q(q) = sum_y Q(q,y),  s = total mass,
              D_r(lambda) = sum_pairs lambda d_pair(r)  (noise constants r)
  primitive forms f_1..f_n: the distinct forms Q(q,y), Q(q) up to a rational factor (Q(q,y) = t f, t rational)
  With T(y|q) = Q(q,y)(mu)/Q(q)(mu) the tie identity of lambda reads
        prod_i f_i(mu)^(E_i(lambda)) = prod_p p^(w_p(lambda)) * a^(s(lambda)),
        E_i(lambda) = net exponent of f_i (linear in lambda),  w_p(lambda) = p-adic weight of the constant
        (noise constants r^(D_r) and the rational factors t, linear in lambda).
  L   = { lambda in V : E(lambda) in Z^n, w(lambda) in Z^primes, s(lambda) in Z }      (lattice, rank J)
  L0  = { lambda in L : s(lambda) = 0 }  (rank J-1),   g = positive generator of s(L)
  SYSTEM(P): unknown mu in V (complex), s(mu) = 1:
        prod_i f_i(mu)^(E_i(lambda)) = prod_p p^(w_p(lambda))        for lambda in a basis of L0,
        f_i(mu) != 0 for every primitive form (every T numerator and every context mass).
  R1(P) := number of distinct complex solutions of SYSTEM(P).   R1a(P) := g * R1(P).
  --sym: SYSTEM_s(P), the same construction on the subspace of V fixed by the model's bit-flip symmetry (flip every
  input digit and the matching output relabelling), when the model has that symmetry and P is invariant; R1s(P) is its
  count.  A symmetric optimum and all its conjugates lie in SYSTEM_s(P).
  L0 is the largest lattice on which the identity is a Laurent binomial with rational constant, so SYSTEM(P) is
  defined over Q, depends on (model, P) only, and contains every Galois conjugate of the true optimum.
Output JSON: primitive forms (integer vectors in coordinates of an integer basis of V), mass form, equations as integer
  exponents + rational constant, g, structural data.  No counts.
usage: sysbuild.py SPEC k PAIRS_JSON_OR_@certfile out.json [--sym]
"""
import sys, json, math, gzip, hashlib
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
import xmodel3 as XM
from flint import fmpz_mat


def nullspace(rows, n):
    A = [list(r) for r in rows]; piv = []; r = 0
    for c in range(n):
        if r == len(A):
            break
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        iv = A[r][c]; A[r] = [x / iv for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                f = A[i][c]; A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    out = []
    for f in free:
        v = [Fr(0)] * n; v[f] = Fr(1)
        for i, c in enumerate(piv):
            v[c] = -A[i][f]
        out.append(v)
    return out


def rank(rows, n):
    return n - len(nullspace(rows, n))


def primes_of(x):
    x = abs(x); out = set(); d = 2
    while d * d <= x:
        while x % d == 0:
            out.add(d); x //= d
        d += 1
    if x > 1:
        out.add(x)
    return out


def vp(fr, p):
    n, d, e = fr.numerator, fr.denominator, 0
    while n % p == 0:
        n //= p; e += 1
    while d % p == 0:
        d //= p; e -= 1
    return e


def lcm(a, b):
    return a * b // math.gcd(a, b)


def ev(f, c):
    return sum((a * b for a, b in zip(f, c)), Fr(0))


def solve(Mx, rhs):
    n = len(Mx); A2 = [Mx[i][:] + [rhs[i]] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if A2[i][c] != 0)
        A2[c], A2[p] = A2[p], A2[c]
        iv = A2[c][c]; A2[c] = [x / iv for x in A2[c]]
        for i in range(n):
            if i != c and A2[i][c] != 0:
                f = A2[i][c]; A2[i] = [x - f * y for x, y in zip(A2[i], A2[c])]
    return [A2[i][n] for i in range(n)]


def primitive(f):
    """f (Fraction vector, not zero) = t * iv with iv a primitive integer vector whose first nonzero entry is > 0"""
    dl = 1
    for x in f:
        dl = lcm(dl, x.denominator)
    iv = [int(x * dl) for x in f]
    gg = 0
    for x in iv:
        gg = math.gcd(gg, x)
    iv = [x // gg for x in iv]
    if next(x for x in iv if x != 0) < 0:
        iv = [-x for x in iv]
    t = next(a / b for a, b in zip(f, iv) if b != 0)
    return tuple(iv), t


def find_symmetry(M):
    """the bit-flip symmetry of the model, if it is one: pair permutation pi (flip every state digit and the action)
    and an output permutation rho with c_pi(i)(rho q, rho y) = c_i(q, y), d_pi(i) = d_i, transitions mapped.
    Returns (pi as dict label -> label, rho as list) or None."""
    import itertools
    flip = lambda w: tuple(1 - x for x in w)
    idx = {(p["w"], p["a"]): i for i, p in enumerate(M.pairs)}
    pi = {}
    for i, p in enumerate(M.pairs):
        j = idx.get((flip(p["w"]), 1 - p["a"]))
        if j is None:
            return None
        pi[i] = j
    for rho in itertools.permutations(range(M.nY)):
        ok = True
        for i, p in enumerate(M.pairs):
            q2 = M.pairs[pi[i]]
            if q2["d"] != p["d"] or dict((flip(w2), pr) for w2, pr in p["trans"]) != dict(q2["trans"]):
                ok = False; break
            img = {(tuple(rho[t] for t in q), rho[y]): v for (q, y), v in p["c"].items()}
            if img != q2["c"]:
                ok = False; break
        if ok:
            return {M.label(i): M.label(j) for i, j in pi.items()}, list(rho)
    return None


def build_system(spec, k, labels, sym=False):
    """sym=True: restrict V to the vectors fixed by the model's bit-flip symmetry (if the model has one and P is
    invariant under it); otherwise identical to sym=False and the output says symmetry = None."""
    M = XM.build(spec, k)
    symm = find_symmetry(M) if sym else None
    if symm is not None and any(symm[0][l] not in labels for l in labels):
        symm = None                                # P is not invariant: no restriction
    lab = {M.label(i): i for i in range(len(M.pairs))}
    for l in labels:
        assert l in lab, f"pair {l} is not a pair of {spec} order {k}"       # H-P: P is a set of model pairs
    P = [lab[l] for l in labels]
    assert len(set(P)) == len(P)
    nP = len(P)
    st = sorted({M.pairs[i]["w"] for i in P} | {w2 for i in P for w2, _ in M.pairs[i]["trans"]})
    rows = []
    for w in st:
        row = [Fr(0)] * nP
        for j, i in enumerate(P):
            p = M.pairs[i]
            if p["w"] == w:
                row[j] += 1
            for w2, pr in p["trans"]:
                if w2 == w:
                    row[j] -= pr
        rows.append(row)
    if symm is not None:                          # lambda(pi(pair)) = lambda(pair)
        pos = {l: j for j, l in enumerate(labels)}
        for l in labels:
            j1, j2 = pos[l], pos[symm[0][l]]
            if j1 < j2:
                row = [Fr(0)] * nP; row[j1] = Fr(1); row[j2] = Fr(-1); rows.append(row)
    Bfull = nullspace(rows, nP)                   # basis of the stationary signed vectors on P
    assert len(Bfull) >= 1, "no stationary vector on P"
    unused = [labels[j] for j in range(nP) if all(b[j] == 0 for b in Bfull)]   # pairs on no circulation
    if unused:                                    # they carry no stationary mass: prune and rebuild (used by the nulls)
        S = build_system(spec, k, [l for l in labels if l not in unused], sym)
        S["pruned_pairs"] = unused + S.get("pruned_pairs", [])
        return S
    keys = sorted({key for i in P for key in M.pairs[i]["c"]})
    ctx = sorted({q for q, y in keys})
    rs = sorted({r for i in P for r in M.pairs[i]["d"]})

    def forms_on(B):
        Jb = len(B)
        def form(weights):
            return [sum((B[j][t] * wgt for t, wgt in weights.items()), Fr(0)) for j in range(Jb)]
        Qf = {key: form({t: M.pairs[i]["c"][key] for t, i in enumerate(P) if key in M.pairs[i]["c"]}) for key in keys}
        Cf = {q: [sum((Qf[(qq, y)][j] for (qq, y) in keys if qq == q), Fr(0)) for j in range(Jb)] for q in ctx}
        mass = form({t: Fr(1) for t in range(nP)})
        Df = {r: form({t: M.pairs[i]["d"][r] for t, i in enumerate(P) if r in M.pairs[i]["d"]}) for r in rs}
        return Qf, Cf, mass, Df

    # quotient by N: greedy independent columns of the stacked form matrix
    Qf, Cf, mass, Df = forms_on(Bfull)
    stack = [Qf[key] for key in keys] + [Df[r] for r in rs] + [mass]
    cols = []
    for j in range(len(Bfull)):
        trial = cols + [j]
        if rank([[row[t] for t in trial] for row in stack], len(trial)) == len(trial):
            cols = trial
    B = [Bfull[j] for j in cols]; J = len(B); n_kernel = len(Bfull) - J
    Qf, Cf, mass, Df = forms_on(B)
    zero_forms = [f"{key}" for key in keys if all(x == 0 for x in Qf[key])]
    assert not zero_forms, f"T entries with identically zero mass on P: {zero_forms}"   # H-Z
    # primitive forms
    prim = []; pidx = {}
    def pid(f):
        key, t = primitive(f)
        if key not in pidx:
            pidx[key] = len(prim); prim.append(list(key))
        return pidx[key], t
    Qp = {key: pid(Qf[key]) for key in keys}
    Cp = {q: pid(Cf[q]) for q in ctx}
    n = len(prim)
    primes = set()
    for r in rs:
        primes |= primes_of(r.numerator) | primes_of(r.denominator)
    for key in keys:
        tt = Qp[key][1] / Cp[key[0]][1]
        primes |= primes_of(tt.numerator) | primes_of(tt.denominator)
        assert tt > 0 or True
    primes = sorted(primes)
    # linear maps on V (coordinates of B): E_i, w_p, s ; and the sign of the constant
    Erow = [[Fr(0)] * J for _ in range(n)]
    Wrow = {p: [Fr(0)] * J for p in primes}
    neg = [Fr(0)] * J                                   # exponent of (-1) in the constant
    for key in keys:
        (i1, t1), (i2, t2) = Qp[key], Cp[key[0]]
        tt = t1 / t2
        for j in range(J):
            Erow[i1][j] += Qf[key][j]; Erow[i2][j] -= Qf[key][j]
            for p in primes:
                Wrow[p][j] -= vp(tt, p) * Qf[key][j]     # prod (tt f1/f2)^e = kap a^s -> prod f^E = kap * tt^-e * a^s
            if tt < 0:
                neg[j] += Qf[key][j]
    for r in rs:
        for p in primes:
            for j in range(J):
                Wrow[p][j] += vp(r, p) * Df[r][j]
    Phi = Erow + [Wrow[p] for p in primes] + [neg] + [mass]
    assert rank(Phi, J) == J
    den = 1
    for row in Phi:
        for x in row:
            den = lcm(den, x.denominator)
    H = fmpz_mat([[int(x * den) for x in row] for row in Phi]).hnf()
    Hq = [[Fr(int(H[i, j])) for j in range(J)] for i in range(J)]
    for i in range(J, H.nrows()):
        assert all(int(H[i, j]) == 0 for j in range(J))
    Lb = [solve(Hq, [Fr(den) if i == j else Fr(0) for i in range(J)]) for j in range(J)]
    for c in Lb:
        for row in Phi:
            assert ev(row, c).denominator == 1
    sig = [int(ev(mass, c)) for c in Lb]
    vecs = [c[:] for c in Lb]
    while sum(1 for x in sig if x != 0) > 1:
        nz = [i for i, x in enumerate(sig) if x != 0]
        i0 = min(nz, key=lambda i: abs(sig[i]))
        for i in nz:
            if i != i0:
                qn = sig[i] // sig[i0]
                sig[i] -= qn * sig[i0]; vecs[i] = [a - qn * b for a, b in zip(vecs[i], vecs[i0])]
    i0 = next(i for i, x in enumerate(sig) if x != 0)
    g = abs(sig[i0]); lam_star = vecs[i0] if sig[i0] > 0 else [-x for x in vecs[i0]]
    L0 = [v for i, v in enumerate(vecs) if i != i0]
    if L0:
        Em = fmpz_mat([[int(ev(row, v)) for row in Erow] for v in L0])
        if Em.rank() == len(L0):
            _, Tm = Em.lll(transform=True)
            L0 = [[sum((int(Tm[i, j]) * L0[j][t] for j in range(len(L0))), Fr(0)) for t in range(J)] for i in range(len(L0))]

    def equation(lam):
        E = {i: int(ev(Erow[i], lam)) for i in range(n)}
        E = {i: e for i, e in E.items() if e != 0}
        assert sum(E.values()) == 0
        rhs = Fr(1)
        for p in primes:
            rhs *= Fr(p) ** int(ev(Wrow[p], lam))
        if int(ev(neg, lam)) % 2:
            rhs = -rhs
        return {"E": {str(i): e for i, e in sorted(E.items())}, "rhs": f"{rhs.numerator}/{rhs.denominator}",
                "s": int(ev(mass, lam))}
    eqs = [equation(l) for l in L0]
    eq_a = equation(lam_star)
    sat = None
    if eqs:
        Emat = fmpz_mat([[e["E"].get(str(i), 0) for i in range(n)] for e in eqs])
        sn = Emat.snf(); sat = 1
        for i in range(min(sn.nrows(), sn.ncols())):
            if int(sn[i, i]) != 0:
                sat *= abs(int(sn[i, i]))
    mden = 1
    for x in mass:
        mden = lcm(mden, x.denominator)
    return {"format": "d-system-2", "spec": spec, "k": k, "pairs": labels, "J": J, "n_kernel": n_kernel, "n_pairs": nP,
            "pruned_pairs": [], "sym_requested": sym,
            "symmetry": None if symm is None else {"output_permutation": symm[1]}, "n_T_entries": len(keys), "n_contexts": len(ctx), "n_forms": n,
            "forms": prim, "mass_form": [int(x * mden) for x in mass], "mass_den": mden,
            "equations": eqs, "a_equation": eq_a, "g": g, "exponent_lattice_index": sat,
            "max_abs_exponent": max([abs(e) for q in eqs for e in q["E"].values()] or [0]),
            "eq_degrees": [sum(e for e in q["E"].values() if e > 0) for q in eqs],
            "primes": primes, "model_pairs": len(M.pairs), "model_states": len(M.states)}


def load_cert(p):
    return json.load(gzip.open(p, "rt") if p.endswith(".gz") else open(p))


if __name__ == "__main__":
    spec, k, src, outp = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    if src.startswith("@"):
        c = load_cert(src[1:]); assert c["spec"] == spec and c["k"] == k
        labels = c["tight"]
    else:
        labels = json.loads(src)
    S = build_system(spec, k, labels, "--sym" in sys.argv)
    S["instrument_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest()
    json.dump(S, open(outp, "w"), indent=1)
    print(f"{spec} k={k}: J={S['J']} ker={S['n_kernel']} forms={S['n_forms']} eqs={len(S['equations'])} g={S['g']}"
          f" eqdeg={S['eq_degrees']} idx={S['exponent_lattice_index']}")
