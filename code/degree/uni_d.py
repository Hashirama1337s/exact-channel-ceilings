"""uni_d.py (lane D control engine): EXACT count over Q for one-unknown tie systems (J = 2), independent of msolve.
Substitutes mass = mass_den, forms become linear polynomials in x0; P = den*prod f^(E+) - num*prod f^(E-); roots that
are zeros of any primitive form are divided out; count = degree of the squarefree part; factor degrees over Q are the
exact Galois orbit sizes.  python-flint fmpz_poly / fmpq_poly.  usage: uni_d.py system.json out.json"""
import sys, json, hashlib
from fractions import Fraction as Fr
from flint import fmpq_poly, fmpq


def run(S):
    """exact count over Q of a one-unknown system"""
    assert S["J"] == 2 and len(S["equations"]) == 1
    m0, m1 = S["mass_form"]; md = S["mass_den"]
    x = fmpq_poly([0, 1])
    if m1 != 0:
        sub = (fmpq_poly([md]) - m0 * x) / fmpq(m1); xs = [x, sub]
    else:
        xs = [fmpq_poly([fmpq(md, m0)]), x]
    forms = [f[0] * xs[0] + f[1] * xs[1] for f in S["forms"]]
    e = S["equations"][0]; num, den = (int(v) for v in e["rhs"].split("/"))
    L = fmpq_poly([den]); R = fmpq_poly([num])
    for i, ex in e["E"].items():
        if ex > 0:
            L *= forms[int(i)] ** ex
        else:
            R *= forms[int(i)] ** (-ex)
    P = L - R
    assert P.degree() >= 1
    for f in forms:
        if f.degree() < 1:
            assert f != 0
            continue
        while True:
            q, r = divmod(P, f)
            if r != 0:
                break
            P = q
    sq = P / P.gcd(P.derivative()) if P.degree() > 0 else P
    num_p = sq.numer()
    c, facs = num_p.factor()
    degs = sorted(int(f.degree()) for f, m in facs if f.degree() > 0)
    return {"status": "OK", "count": int(sq.degree()) if sq.degree() > 0 else 0, "orbit_degrees_Q": degs}


if __name__ == "__main__":
    S = json.load(open(sys.argv[1]))
    out = {"format": "d-uni-1", "spec": S["spec"], "k": S["k"], **run(S),
           "instrument_sha256": hashlib.sha256(open(__file__, "rb").read()).hexdigest()}
    json.dump(out, open(sys.argv[2], "w"), indent=1)
    print(f"{S['spec']} k={S['k']}: exact-Q count={out['count']} orbits={out['orbit_degrees_Q']}")
