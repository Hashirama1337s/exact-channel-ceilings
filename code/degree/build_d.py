"""build_d.py (lane D driver, Windows python under memcap): builds every system the bar scores, from models + tight sets.

For each cell (CELLS below, or the fresh DEC cells with --fresh):
  sys/<tag>.json        SYSTEM(P)      full
  sys/<tag>_sym.json    SYSTEM_s(P)    symmetric subspace (only if the model has the bit-flip symmetry and P is invariant)
  null/<tag>.json       NULL-A system: primary system (sym if it exists, else full) on P' = P minus the first pair in
                        certificate order (with its mirror image when sym) whose removal lowers J; "none" if no pair does
  r2/<tag>[_sym].json   R2 by the Gale formula (r2_d.r2)
  uni/<tag>[_sym].json  exact count over Q when the system has one unknown (J = 2)
  build.json            structure table: J, kernel, forms, eq degrees, g, symmetry, H-S (certificate T invariant under
                        the symmetry), null witness J(P') < J(P), certificate sha256 and field degree read from it.
No solution count is computed here except uni (exact one-unknown) and R2 (exponents only).
usage: build_d.py OUTDIR [--fresh]
"""
import sys, json, os, gzip, hashlib
sys.dont_write_bytecode = True
HERE = "<LAB>/degree"
sys.path.insert(0, HERE)
import sysbuild as SB, r2_d, uni_d

X3 = "<LAB>/exact/x3/runs/"; RB = "<REPOS>/exact-channel-ceilings/certificates/"
CELLS = [("ising", 1, X3 + "ising_k1_cert.json"), ("ising", 2, X3 + "ising_k2_cert.json"),
         ("ising", 3, RB + "release-built/ising_k3_cert.json"), ("ising", 4, RB + "release-built/ising_k4_cert.json"),
         ("trapdoor", 1, RB + "release-built/trapdoor_k1_cert.json"), ("trapdoor", 2, X3 + "trapdoor_k2_cert.json"),
         ("trapdoor", 3, RB + "trapdoor_k3_cert.json.gz"),
         ("dec:1/2", 1, RB + "release-built/dec_1-2_k1_cert.json"), ("dec:1/2", 2, X3 + "dec_1-2_k2_cert.json"),
         ("dec:3/7", 1, X3 + "dec_3-7_k1_cert.json"), ("dec:1/10", 1, X3 + "dec_1-10_k1_cert.json"),
         ("dec:5/8", 1, X3 + "dec_5-8_k1_cert.json"), ("dec:2/9", 1, X3 + "dec_2-9_k1_cert.json"),
         ("rllbec:1/2", 1, RB + "release-built/rllbec_1-2_k1_cert.json"), ("rllbec:1/2", 2, RB + "release-built/rllbec_1-2_k2_cert.json"),
         ("rllbec:1/2", 3, X3 + "rllbec_1-2_k3_cert.json"), ("rllbec:1/4", 1, RB + "release-built/rllbec_1-4_k1_cert.json"),
         ("rllbsc:1/4", 1, RB + "release-built/rllbsc_1-4_k1_cert.json"), ("rllbsc:1/4", 2, X3 + "rllbsc_1-4_k2_cert.json"),
         ("rllbsc:1/5", 1, RB + "release-built/rllbsc_1-5_k1_cert.json")]
FRESH_EPS = ["3/11", "4/9", "7/12", "2/5", "2/7", "5/6"]


def tag_of(spec, k):
    return spec.replace(":", "_").replace("/", "-") + f"_k{k}"


def load(p):
    return json.load(gzip.open(p, "rt") if p.endswith(".gz") else open(p))


def dump(obj, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(obj, open(path, "w"), indent=1)


def summary(S):
    return {"J": S["J"], "n_kernel": S["n_kernel"], "n_forms": S["n_forms"], "eq_degrees": S["eq_degrees"], "g": S["g"],
            "exponent_lattice_index": S["exponent_lattice_index"], "pruned_pairs": S["pruned_pairs"]}


def one_cell(spec, k, certpath, out):
    c = load(certpath); assert c["spec"] == spec and c["k"] == k
    tag = tag_of(spec, k); P = c["tight"]
    row = {"spec": spec, "k": k, "tag": tag, "cert": certpath, "cert_sha256": hashlib.sha256(open(certpath, "rb").read()).hexdigest(),
           "deg_K_cert": len(c["field"]["poly_low_to_high"]) - 1, "n_tight": len(P),
           "tight_equals_support": sorted(P) == sorted(c["support"])}
    full = SB.build_system(spec, k, P, False); dump(full, f"{out}/sys/{tag}.json"); row["full"] = summary(full)
    sym = SB.build_system(spec, k, P, True)
    systems = {tag: full}
    if sym["symmetry"] is not None:
        rho = sym["symmetry"]["output_permutation"]
        T = {(tuple(t["q"]), t["y"]): t["coords"] for t in c["T"]}
        row["H_S_cert_T_symmetric"] = all(T.get((tuple(rho[x] for x in q), rho[y])) == v for (q, y), v in T.items())
        dump(sym, f"{out}/sys/{tag}_sym.json"); row["sym"] = summary(sym); row["symmetry"] = sym["symmetry"]
        systems[tag + "_sym"] = sym
        primary, psym = sym, True
    else:
        row["symmetry"] = None; row["H_S_cert_T_symmetric"] = None
        primary, psym = full, False
    row["primary"] = tag + ("_sym" if psym else "")
    # NULL-A
    mirror = None
    if psym:
        import xmodel3 as XM
        mirror = SB.find_symmetry(XM.build(spec, k))[0]
    row["null"] = "none"
    for l in P:
        drop = {l} | ({mirror[l]} if mirror else set())
        P2 = [x for x in P if x not in drop]
        try:
            N = SB.build_system(spec, k, P2, psym)
        except AssertionError as ex:
            continue
        if N["J"] < primary["J"]:
            N["null_dropped"] = sorted(drop)
            dump(N, f"{out}/null/{tag}.json")
            row["null"] = {"dropped": sorted(drop), "J_null": N["J"], "J_primary": primary["J"],
                           "witness_J_null_lt_J": True, **summary(N)}
            break
    for name, S in systems.items():
        r = r2_d.r2(S, 20261128); r.update(spec=spec, k=k); dump(r, f"{out}/r2/{name}.json")
        row.setdefault("r2_status", {})[name] = r["status"]
        if S["J"] == 2 and len(S["equations"]) == 1:
            u = uni_d.run(S); u.update(spec=spec, k=k); dump(u, f"{out}/uni/{name}.json")
    return row


if __name__ == "__main__":
    out = sys.argv[1]
    rows = []
    if "--fresh" in sys.argv:
        for e in FRESH_EPS:
            tag = tag_of(f"dec:{e}", 1); cp = f"{out}/dec/{tag}_cert.json"
            if not os.path.exists(cp):
                rows.append({"spec": f"dec:{e}", "k": 1, "tag": tag, "cert": None}); print(tag, "no certificate"); continue
            rows.append(one_cell(f"dec:{e}", 1, cp, out))
        dump(rows, f"{out}/build_fresh.json")
    else:
        for spec, k, cp in CELLS:
            rows.append(one_cell(spec, k, cp, out))
        dump(rows, f"{out}/build.json")
    hs = {f: hashlib.sha256(open(f"{HERE}/{f}", "rb").read()).hexdigest() for f in ("build_d.py", "sysbuild.py", "r2_d.py", "uni_d.py")}
    dump(hs, f"{out}/build_hashes{'_fresh' if '--fresh' in sys.argv else ''}.json")
    for r in rows:
        if r.get("cert"):
            print(f"{r['tag']:16s} degK={r['deg_K_cert']:3d} primary={r['primary']:20s} full J={r['full']['J']} eqdeg={r['full']['eq_degrees']}"
                  f" sym={None if 'sym' not in r else (r['sym']['J'], r['sym']['eq_degrees'])} H-S={r['H_S_cert_T_symmetric']}"
                  f" g={r['full']['g']} null={'none' if r['null'] == 'none' else (r['null']['dropped'], r['null']['J_null'], r['null']['eq_degrees'])}")
