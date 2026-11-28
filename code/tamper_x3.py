"""tamper_x3.py (BAR-X3 control C3): the replay checker must FAIL on tampered certificates.
For one honest certificate it writes seven tampered copies next to it (<stem>_tamper_<kind>.json), runs replay_x3.py on
the honest file and on each copy (subprocess, memcap), and records exit codes. PASS of this control = honest replay
exit 0 AND every tampered replay exit != 0.
  T     one context's first two T entries: coordinate 0 shifted by +1/1000 and -1/1000 (row sum kept)
  mu    first two masses: coordinate 0 shifted by +1/1000 and -1/1000 (total mass kept)
  tight drop the last tight pair and its coordinate in every lambda_j
  basis drop the last circulation basis vector
  faketight  add strict pairs (least negative residual first) to the tight set until they close a NEW circulation,
        and store a full rational basis of the enlarged left null space (so I1/I2 pass and the identities I4 must
        catch the unequal mean). (Adding a strict pair that closes no circulation leaves a VALID certificate - the
        tight system stays consistent - so that is not a tamper; found on the dev control 11-28.)
  theta shift the isolating interval of theta by +10^-6
  field add 1 to the constant coefficient of the field polynomial
usage: tamper_x3.py CERT.json OUT.json"""
import sys, json, subprocess, copy, os, hashlib
from fractions import Fraction as F
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
MEMCAP = None   # the lab ran the checker under a memory-cap launcher


def run(path):
    p = subprocess.run([sys.executable, os.path.join(HERE, "replay_x3.py"), path],
                       capture_output=True, text=True)
    last = [l for l in p.stdout.splitlines() if l.startswith("REPLAY")]
    fails = [l.strip() for l in p.stdout.splitlines() if l.strip().startswith("FAIL")]
    return p.returncode, (last[-1] if last else "no REPLAY line"), fails


def tampers(C):
    out = {}
    t = copy.deepcopy(C)
    byq = {}
    for i, e in enumerate(t["T"]):
        byq.setdefault(tuple(e["q"]), []).append(i)
    q = next(q for q, ix in byq.items() if len(ix) >= 2)
    i1, i2 = byq[q][:2]
    t["T"][i1]["coords"][0] = str(F(t["T"][i1]["coords"][0]) + F(1, 1000))
    t["T"][i2]["coords"][0] = str(F(t["T"][i2]["coords"][0]) - F(1, 1000))
    out["T"] = t
    t = copy.deepcopy(C)
    t["mu"][0]["coords"][0] = str(F(t["mu"][0]["coords"][0]) + F(1, 1000))
    t["mu"][1]["coords"][0] = str(F(t["mu"][1]["coords"][0]) - F(1, 1000))
    out["mu"] = t
    t = copy.deepcopy(C)
    t["tight"] = t["tight"][:-1]
    t["circulations"]["basis_over_tight"] = [l[:-1] for l in t["circulations"]["basis_over_tight"]]
    out["tight"] = t
    t = copy.deepcopy(C)
    t["circulations"]["basis_over_tight"] = t["circulations"]["basis_over_tight"][:-1]
    out["basis"] = t
    t = copy.deepcopy(C)
    sys.path.insert(0, HERE)
    import replay_x3 as R, sympy as sp
    states, pairs = R.build(C["spec"], int(C["k"]))
    def nullbasis(labels):
        A = sp.Matrix([[sp.Rational(int(pairs[lb]["w"] == w)) - sp.Rational(str(pairs[lb]["trans"].get(w, 0))) for w in states] for lb in labels])
        out_ = []
        for v in A.T.nullspace():
            den = sp.ilcm(*[sp.Rational(z).q for z in v]); out_.append([int(z * den) for z in v])
        return out_
    base = len(nullbasis(t["tight"]))
    cand = sorted(t["strict_residual_balls"], key=lambda lb: -float(t["strict_residual_balls"][lb].strip("[]").split("+/-")[0]))
    added = []
    for lb in cand:
        added.append(lb)
        if len(nullbasis(t["tight"] + added)) > base:
            break
    t["tight"] = t["tight"] + added
    t["circulations"]["basis_over_tight"] = nullbasis(t["tight"])
    t["faketight_added"] = added
    out["faketight"] = t
    t = copy.deepcopy(C)
    t["field"]["theta_lo"] = str(F(t["field"]["theta_lo"]) + F(1, 10 ** 6))
    t["field"]["theta_hi"] = str(F(t["field"]["theta_hi"]) + F(1, 10 ** 6))
    out["theta"] = t
    t = copy.deepcopy(C)
    t["field"]["poly_low_to_high"][0] = str(int(t["field"]["poly_low_to_high"][0]) + 1)
    out["field"] = t
    return out


if __name__ == "__main__":
    src, outp = sys.argv[1], sys.argv[2]
    C = json.load(open(src))
    res = {"cert": os.path.abspath(src), "cert_sha256": hashlib.sha256(open(src, "rb").read()).hexdigest(),
           "replay_sha256": hashlib.sha256(open(os.path.join(HERE, "replay_x3.py"), "rb").read()).hexdigest(),
           "tamper_sha256": hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()}
    rc, line, _ = run(src)
    res["honest"] = {"exit": rc, "line": line}
    print("honest:", rc, line)
    res["tampered"] = {}
    stem = src[:-5]
    for kind, t in tampers(C).items():
        p = f"{stem}_tamper_{kind}.json"
        json.dump(t, open(p, "w"), indent=1)
        rc_t, line_t, fails = run(p)
        res["tampered"][kind] = {"file": os.path.basename(p), "exit": rc_t, "line": line_t, "failed_checks": fails}
        print(f"tamper {kind}: exit {rc_t}  {line_t}  {fails[:3]}")
    res["null_honest_passes"] = res["honest"]["exit"] == 0
    res["null_all_tampers_refused"] = all(v["exit"] != 0 for v in res["tampered"].values())
    res["control_pass"] = bool(res["null_honest_passes"] and res["null_all_tampers_refused"])
    json.dump(res, open(outp, "w"), indent=1)
    print("TAMPER CONTROL", "PASS" if res["control_pass"] else "FAIL")
