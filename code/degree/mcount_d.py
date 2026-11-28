"""mcount_d.py (lane D instrument 2 of 3; WSL python3, msolve 0.10.1 as the solver, address space 8 GB).

Counts the solutions of a d-system-2 JSON (sysbuild.py) over the algebraic closure of GF(p), for each prime in PRIMES.
Polynomial system handed to msolve (variables x_0..x_(J-1), y_0..y_(n-1), u_0..u_(n-1)):
    y_i - f_i(x)                          (one per primitive form: y_i IS the form)
    mass(x) - mass_den
    den * prod_{E>0} y^E - num * prod_{E<0} y^(-E)      (one per tie equation, rhs = num/den)
    u_i * y_i - 1  for every i            (every primitive form non-zero; --rab one: z * y_0...y_(n-1) - 1 instead)
msolve returns a rational parametrisation over GF(p); its eliminating polynomial w(t) is read back and
    count_mult = deg w,   count = deg of the squarefree part of w   (distinct solutions; R1 for mode=actual),
    orbit_degrees = degrees of the irreducible factors of the squarefree part (Frobenius orbits; descriptive).
Modes:  actual   the system as built
        genconst same forms, every rhs replaced by a random non-zero element of GF(p)        (descriptive)
        genforms random linear forms and random rhs (toric degree; second engine for R2 on small cells)
Status per prime: OK | EMPTY (no solution: count 0) | POSDIM (infinitely many solutions) | WALL (time cap) | ERROR.
A WALL or ERROR is an instrument limit: the cell scores INCONCLUSIVE, never FAILED.
--blind: write only timings and sha256(salt + counts) (pre-seal rehearsal on real cells).
usage: mcount_d.py system.json out.json [--rab inv|one] [--mode M] [--wall SEC] [--threads N] [--blind] [--seed N]
"""
import sys, json, time, hashlib, random, subprocess, os, ast, tempfile
import resource
resource.setrlimit(resource.RLIMIT_AS, (8 * 2 ** 30, 8 * 2 ** 30))
import sage.all__sagemath_singular                         # library init only; univariate factorisation over GF(p)
from sage.rings.polynomial.polynomial_ring_constructor import PolynomialRing
from sage.rings.finite_rings.finite_field_constructor import GF

MSOLVE = os.path.expanduser("~/.local/lib/python3.12/site-packages/sage_wheels/bin/msolve")
PRIMES = [536870909, 536870879, 536870869]                 # the three largest primes below 2^29
SALT = "lane-D-rehearsal-2026-11-28"
RAB = ["inv"]                                              # non-vanishing device: "inv" (default) or "one"


def write_input(S, p, mode, rnd, path):
    J = S["J"]; n = len(S["forms"])
    xs = [f"x{j}" for j in range(J)]; ys = [f"y{i}" for i in range(n)]
    polys = []
    for i, f in enumerate(S["forms"]):
        co = [rnd.randrange(1, p) for _ in range(J)] if mode == "genforms" else [c % p for c in f]
        polys.append(f"y{i}" + "".join(f"-{c}*{x}" for c, x in zip(co, xs) if c))
    polys.append("+".join(f"{c % p}*{x}" for c, x in zip(S["mass_form"], xs) if c % p) + f"-{S['mass_den'] % p}")
    for e in S["equations"]:
        num, den = (int(v) for v in e["rhs"].split("/"))
        if mode != "actual":
            num, den = rnd.randrange(1, p), 1
        assert num % p and den % p, "prime divides a constant"
        lhs = "*".join(f"y{i}^{ex}" for i, ex in e["E"].items() if ex > 0) or "1"
        rhs = "*".join(f"y{i}^{-ex}" for i, ex in e["E"].items() if ex < 0) or "1"
        polys.append(f"{den % p}*{lhs}-{num % p}*{rhs}")
    if RAB[0] == "one":
        polys.append("z*" + "*".join(ys) + "-1"); extra = ["z"]
    else:                                                    # "inv": one inverse per primitive form (lower degree)
        polys += [f"u{i}*y{i}-1" for i in range(n)]; extra = [f"u{i}" for i in range(n)]
    with open(path, "w") as fh:
        fh.write(",".join(xs + ys + extra) + "\n" + str(p) + "\n" + ",\n".join(polys) + "\n")
    return len(polys)


def count_one(S, p, mode, rnd, wall, threads, workdir):
    t0 = time.time()
    inp = os.path.join(workdir, f"in_{p}.ms"); outp = os.path.join(workdir, f"out_{p}.txt")
    write_input(S, p, mode, rnd, inp)
    if os.path.exists(outp):
        os.remove(outp)
    try:
        pr = subprocess.run([MSOLVE, "-f", inp, "-o", outp, "-t", str(threads)], capture_output=True, text=True, timeout=wall)
    except subprocess.TimeoutExpired:
        return {"p": p, "status": "WALL", "count": None, "count_mult": None, "sec": float(int(100 * (time.time() - t0))) / 100}
    sec = float(int(100 * (time.time() - t0))) / 100
    try:
        txt = open(outp).read().strip().rstrip(":")
        data = ast.literal_eval(txt)
    except Exception as ex:
        return {"p": p, "status": "ERROR", "error": (repr(ex) + " | " + pr.stderr[-200:])[:400], "count": None, "count_mult": None, "sec": sec}
    if data == [-1]:
        return {"p": p, "status": "EMPTY", "count": 0, "count_mult": 0, "orbit_degrees": [], "sec": sec}
    if data[0] == 1:
        return {"p": p, "status": "POSDIM", "count": None, "count_mult": None, "sec": sec}
    try:
        body = data[1]; assert body[0] == p
        w = body[5][1][0]; deg, co = w[0], w[1]
        assert len(co) == deg + 1 and deg == body[2]
        P = PolynomialRing(GF(p), "t")(co)
        sqf = P // P.gcd(P.derivative())
        orb = sorted(int(f.degree()) for f, m in sqf.factor()) if sqf.degree() > 0 else []
        return {"p": p, "status": "OK", "count": int(sqf.degree()), "count_mult": int(deg), "orbit_degrees": orb, "sec": sec}
    except Exception as ex:
        return {"p": p, "status": "ERROR", "error": repr(ex)[:300], "count": None, "count_mult": None, "sec": sec}


def run(S, mode="actual", wall=600.0, threads=4, seed=20261128, workdir=None):
    rnd = random.Random(seed)
    wd = workdir or tempfile.mkdtemp(prefix="mcount_")
    res = [count_one(S, p, mode, rnd, wall, threads, wd) for p in PRIMES]
    good = [r for r in res if r["status"] in ("OK", "EMPTY")]
    agree = len(good) == len(PRIMES) and len({(r["count"], r["count_mult"]) for r in good}) == 1
    if agree:
        status = "OK"
    elif any(r["status"] == "WALL" for r in res):
        status = "WALL"
    elif any(r["status"] == "POSDIM" for r in res):
        status = "POSDIM"
    else:
        status = "DISAGREE_OR_ERROR"
    return {"status": status, "count": good[0]["count"] if agree else None,
            "count_mult": good[0]["count_mult"] if agree else None, "per_prime": res}


def main():
    src, outp = sys.argv[1], sys.argv[2]
    opt = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
    mode = opt("--mode", "actual"); wall = float(opt("--wall", "600")); threads = int(opt("--threads", "4"))
    seed = int(opt("--seed", "20261128")); blind = "--blind" in sys.argv
    RAB[0] = opt("--rab", "inv")
    S = json.load(open(src))
    r = run(S, mode, wall, threads, seed)
    out = {"format": "d-count-2", "system": src, "system_sha256": hashlib.sha256(open(src, "rb").read()).hexdigest(),
           "spec": S["spec"], "k": S["k"], "mode": mode, "seed": seed, "primes": PRIMES, **r,
           "instrument_sha256": hashlib.sha256(open(__file__, "rb").read()).hexdigest()}
    if blind:
        hid = hashlib.sha256((SALT + json.dumps([[q.get("count"), q.get("count_mult")] for q in r["per_prime"]])).encode()).hexdigest()
        out = {"format": "d-count-blind", "spec": S["spec"], "k": S["k"], "mode": mode, "status": r["status"],
               "sec": [q["sec"] for q in r["per_prime"]], "statuses": [q["status"] for q in r["per_prime"]], "counts_sha256": hid}
        print(json.dumps(out), flush=True)
    else:
        print(f"{S['spec']} k={S['k']} mode={mode}: status={r['status']} count={r['count']} mult={r['count_mult']}"
              f" orbits={[q.get('orbit_degrees') for q in r['per_prime']]} sec={[q['sec'] for q in r['per_prime']]}", flush=True)
    json.dump(out, open(outp, "w"), indent=1)


if __name__ == "__main__":
    main()
