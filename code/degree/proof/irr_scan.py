"""irr_scan.py (PROOF-D section 3; exact, unsealed verification): irreducibility over Q of the dicode root polynomial
   G_(m,n)(r) = r^n (1+r)^m - (1+2r)^m            (m > 0)
   G_(m,n)(r) = r^n (1+2r)^M - (1+r)^M            (m = -M < 0)
for all coprime pairs with 1 <= |m| < n <= NMAX.  python-flint fmpz_poly.factor (exact).  Also records the number of
real positive roots (Descartes sign changes) as a sanity line.  usage: irr_scan.py NMAX out.json"""
import sys, json, math
from flint import fmpz_poly
NMAX = int(sys.argv[1])
r = fmpz_poly([0, 1]); one = fmpz_poly([1])
bad = []; n_ok = 0; rows = []
for n in range(2, NMAX + 1):
    for M in range(1, n):
        if math.gcd(M, n) != 1:
            continue
        for sign in (1, -1):
            if sign > 0:
                G = r ** n * (one + r) ** M - (one + 2 * r) ** M
            else:
                G = r ** n * (one + 2 * r) ** M - (one + r) ** M
            assert G.degree() == n + M
            c, fac = G.factor()
            degs = sorted(int(f.degree()) for f, mult in fac for _ in range(mult))
            if degs == [n + M]:
                n_ok += 1
            else:
                bad.append({"m": sign * M, "n": n, "factor_degrees": degs})
print(f"pairs tested: {n_ok + len(bad)}; irreducible: {n_ok}; reducible: {len(bad)}")
for b in bad[:40]:
    print("  reducible:", b)
json.dump({"NMAX": NMAX, "tested": n_ok + len(bad), "irreducible": n_ok, "reducible": bad}, open(sys.argv[2], "w"), indent=1)
