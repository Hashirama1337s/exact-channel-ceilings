"""r2_d.py (lane D instrument 3 of 3): R2 = degree of the lattice (toric) ideal of the tie exponents = the Kushnirenko
count: the number of solutions of the tie system when the linear forms and the constants are replaced by generic ones.

Gale-dual formula (DESIGN-D.md section 3): B = n x r integer matrix, row i = exponents of primitive form i in the r tie
equations (columns sum to zero).  For a generic psi in R^r,
        R2 = sum over r-subsets I of rows with psi in the open cone spanned by {b_i : i in I} of |det B_I|.
Self-check: two independent random psi must give the same sum (else status MISMATCH).  Exact integer determinants
(python-flint); cone membership by exact rational solve.  Cap: C(n, r) <= CAP subsets, beyond it status CAP
(INCONCLUSIVE, never FAILED).
usage: r2_d.py system.json out.json
"""
import sys, json, math, itertools, random, hashlib
from fractions import Fraction as Fr
from flint import fmpz_mat, fmpq_mat, fmpq
CAP = 3_000_000


def r2(S, seed):
    eqs = S["equations"]; r = len(eqs); n = len(S["forms"])
    if r == 0:
        return {"status": "OK", "R2": 1, "subsets": 0}
    B = [[e["E"].get(str(i), 0) for e in eqs] for i in range(n)]
    rows = [i for i in range(n) if any(B[i])]
    tot = math.comb(len(rows), r)
    if tot > CAP:
        return {"status": "CAP", "R2": None, "subsets": tot}
    rnd = random.Random(seed)
    sums = []
    for trial in range(2):
        psi = [rnd.randrange(10 ** 6, 10 ** 7) * rnd.choice((-1, 1)) for _ in range(r)]
        total = 0; used = 0
        for I in itertools.combinations(rows, r):
            Mi = fmpz_mat([B[i] for i in I])
            d = int(Mi.det())
            if d == 0:
                continue
            # psi = sum_i c_i b_i  <=>  Mi^T c = psi
            c = fmpq_mat(Mi.transpose()).solve(fmpq_mat(r, 1, psi))
            if all(c[j, 0] > 0 for j in range(r)):
                total += abs(d); used += 1
        sums.append((total, used))
    ok = sums[0][0] == sums[1][0]
    return {"status": "OK" if ok else "MISMATCH", "R2": sums[0][0] if ok else None, "subsets": tot,
            "simplices": [s[1] for s in sums], "sums": [s[0] for s in sums]}


if __name__ == "__main__":
    S = json.load(open(sys.argv[1]))
    out = {"format": "d-r2-1", "spec": S["spec"], "k": S["k"], "system_sha256": hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest(),
           **r2(S, 20261128), "instrument_sha256": hashlib.sha256(open(__file__, "rb").read()).hexdigest()}
    json.dump(out, open(sys.argv[2], "w"), indent=1)
    print(f"{S['spec']} k={S['k']}: R2 status={out['status']} R2={out['R2']} subsets={out['subsets']}")
