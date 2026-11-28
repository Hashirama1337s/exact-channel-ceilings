"""count_d.py (lane D instrument 2 of 3; runs under WSL python3 + passagemath-singular, address space capped at 8 GB).

Counts the solutions of a d-system-2 JSON (sysbuild.py) over the algebraic closure of GF(p), for each prime in PRIMES:
  ring GF(p)[x_0..x_(J-1)], ideal = < mass(x) - mass_den,  prod_{E>0} f^E - rhs * prod_{E<0} f^(-E)  (one per equation) >,
  saturated by every primitive form f_i (all of them, used or not: every T numerator and context mass must be non-zero),
  count_mult = vdim(ideal),  count = number of distinct eigenvalues of multiplication by a random linear form on the quotient
                                                    (= distinct points; this is R1 for mode=actual)
  orbit_degrees = degrees of the irreducible factors of the characteristic polynomial of multiplication by a random
                  linear form (each factor once; descriptive: Frobenius orbit sizes of the solution set).
Modes:  actual   the system as built (R1)
        genconst the same forms, every rhs replaced by a random non-zero element of GF(p) (descriptive D1)
        genforms random linear forms and random rhs (toric degree, the second engine for R2 on small cells)
Status per prime: OK | DIM (ideal not zero-dimensional) | WALL (time cap; INCONCLUSIVE, never FAILED) | ERROR.
--blind: print/write only timings and sha256(salt + counts) (pre-seal instrument rehearsal on real cells).
usage: count_d.py system.json out.json [--mode actual|genconst|genforms] [--wall SEC] [--blind] [--seed N]
"""
import sys, json, time, hashlib, signal, random
import resource
resource.setrlimit(resource.RLIMIT_AS, (8 * 2 ** 30, 8 * 2 ** 30))
import sage.all__sagemath_singular                      # initialises the library; no star import (it shadows builtins)
from sage.rings.polynomial.polynomial_ring_constructor import PolynomialRing
from sage.rings.finite_rings.finite_field_constructor import GF
from sage.matrix.constructor import matrix

PRIMES = [536870909, 536870879, 536870869]          # the three largest primes below 2^29 (Singular kbase path is native there)
SALT = "lane-D-rehearsal-2026-11-28"


class Wall(Exception):
    pass


def _alarm(sig, frm):
    raise Wall()


def count_one(S, p, mode, rnd, wall):
    J = S["J"]; t0 = time.time()
    names = [f"x{j}" for j in range(J)]
    R = PolynomialRing(GF(p), names, order="degrevlex") if J > 1 else PolynomialRing(GF(p), names + ["zz"], order="degrevlex")
    xs = R.gens()[:J]
    if mode == "genforms":
        forms = [sum(R(rnd.randrange(1, p)) * x for x in xs) for _ in S["forms"]]
    else:
        forms = [sum(R(c) * x for c, x in zip(f, xs)) for f in S["forms"]]
    mass = sum(R(c) * x for c, x in zip(S["mass_form"], xs)) - R(S["mass_den"])
    gens = [mass]
    if J == 1:
        gens.append(R.gens()[1])
    for e in S["equations"]:
        num, den = e["rhs"].split("/")
        rhs = R(int(num)) / R(int(den)) if mode == "actual" else R(rnd.randrange(1, p))
        lhs = R(1); rh = R(1)
        for i, ex in e["E"].items():
            if ex > 0:
                lhs *= forms[int(i)] ** ex
            else:
                rh *= forms[int(i)] ** (-ex)
        gens.append(lhs - R(rhs) * rh)
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(int(wall))
    try:
        I = R.ideal(gens)
        for f in forms:
            I = I.saturation(R.ideal([f]))[0]
        if I.dimension() != 0:
            signal.alarm(0)
            return {"p": p, "status": "DIM" if I.dimension() > 0 else "OK", "count": 0 if I.dimension() < 0 else None,
                    "count_mult": 0 if I.dimension() < 0 else None, "dim": int(I.dimension()), "sec": float(int(100 * (time.time() - t0))) / 100}
        cm = int(I.vector_space_dimension())
        c = 0; orb = []
        if cm > 0:
            # distinct points = distinct eigenvalues of multiplication by a random linear form h on R/I
            # (h separates the points with probability >= 1 - cm^2/p); no call to Singular's radical (it refuses p > 32003)
            Ig = R.ideal(I.groebner_basis())
            B = list(I.normal_basis())
            assert len(B) == cm
            h = sum(R(rnd.randrange(1, p)) * x for x in xs)
            idx = {b: i for i, b in enumerate(B)}
            Mx = matrix(GF(p), cm, cm)
            for j, b in enumerate(B):
                nf = Ig.reduce(h * b)
                for co, mo in zip(nf.coefficients(), nf.monomials()):
                    Mx[idx[mo], j] = co
            fac = Mx.charpoly().factor()
            orb = sorted(int(f.degree()) for f, m in fac)        # each irreducible factor once = one Frobenius orbit
            c = sum(orb)
        signal.alarm(0)
        return {"p": p, "status": "OK", "count": c, "count_mult": cm, "orbit_degrees": orb, "sec": float(int(100 * (time.time() - t0))) / 100}
    except Wall:
        return {"p": p, "status": "WALL", "count": None, "count_mult": None, "sec": float(int(100 * (time.time() - t0))) / 100}
    except Exception as ex:
        signal.alarm(0)
        return {"p": p, "status": "ERROR", "error": repr(ex)[:300], "count": None, "count_mult": None, "sec": float(int(100 * (time.time() - t0))) / 100}


def main():
    src, outp = sys.argv[1], sys.argv[2]
    mode = sys.argv[sys.argv.index("--mode") + 1] if "--mode" in sys.argv else "actual"
    wall = float(sys.argv[sys.argv.index("--wall") + 1]) if "--wall" in sys.argv else 600.0
    seed = int(sys.argv[sys.argv.index("--seed") + 1]) if "--seed" in sys.argv else 20261128
    blind = "--blind" in sys.argv
    S = json.load(open(src))
    rnd = random.Random(seed)
    res = [count_one(S, p, mode, rnd, wall) for p in PRIMES]
    ok = [r for r in res if r["status"] == "OK"]
    agree = len(ok) == len(PRIMES) and len({(r["count"], r["count_mult"]) for r in ok}) == 1
    out = {"format": "d-count-1", "system": src, "system_sha256": hashlib.sha256(open(src, "rb").read()).hexdigest(),
           "spec": S["spec"], "k": S["k"], "mode": mode, "seed": seed, "primes": PRIMES, "per_prime": res,
           "status": "OK" if agree else ("WALL" if any(r["status"] == "WALL" for r in res) else "DISAGREE_OR_ERROR"),
           "count": ok[0]["count"] if agree else None, "count_mult": ok[0]["count_mult"] if agree else None,
           "instrument_sha256": hashlib.sha256(open(__file__, "rb").read()).hexdigest()}
    if blind:
        hid = hashlib.sha256((SALT + json.dumps([[r.get("count"), r.get("count_mult")] for r in res])).encode()).hexdigest()
        out = {"format": "d-count-blind", "spec": S["spec"], "k": S["k"], "mode": mode, "status": out["status"],
               "sec": [r["sec"] for r in res], "statuses": [r["status"] for r in res], "counts_sha256": hid}
        print(json.dumps(out))
    else:
        print(f"{S['spec']} k={S['k']} mode={mode}: status={out['status']} count={out['count']} mult={out['count_mult']}"
              f" orbits={[r.get('orbit_degrees') for r in res]} sec={[r['sec'] for r in res]}")
    json.dump(out, open(outp, "w"), indent=1)


if __name__ == "__main__":
    main()
