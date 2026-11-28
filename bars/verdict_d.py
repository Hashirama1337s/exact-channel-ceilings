"""verdict_d.py (BAR-D scorer). Reads a runs folder, prints one line per item exactly as sealed, writes verdict_d.json.
usage: verdict_d.py RUNS_DIR [out.json]
Comparator values (also printed in BAR-D.md): KNOWN field degrees, R3 predictions, null-formula values.
Outcome words per cell: EQUAL (count = deg K), DROP (count > deg K), VIOLATION (count < deg K), INCONCLUSIVE (cap/wall).
"""
import sys, json, os
from fractions import Fraction as Fr

KNOWN = {"ising_k1": 1, "ising_k2": 7, "ising_k3": 25, "ising_k4": 25, "trapdoor_k1": 1, "trapdoor_k2": 13,
         "trapdoor_k3": 44, "dec_1-2_k1": 1, "dec_1-2_k2": 28, "dec_3-7_k1": 8, "dec_1-10_k1": 9, "dec_5-8_k1": 5,
         "dec_2-9_k1": 14, "rllbec_1-2_k1": 1, "rllbec_1-2_k2": 11, "rllbec_1-2_k3": 59, "rllbec_1-4_k1": 3,
         "rllbsc_1-4_k1": 5, "rllbsc_1-4_k2": 48, "rllbsc_1-5_k1": 13}
IMPLIED = ["ising_k1", "ising_k2", "trapdoor_k1", "trapdoor_k2", "dec_1-2_k1", "rllbec_1-2_k1", "rllbec_1-4_k1",
           "rllbsc_1-4_k1", "rllbsc_1-5_k1"]       # primary system has one unknown or Bezout number 1: EQUAL is forced
NEW = [t for t in KNOWN if t not in IMPLIED]      # 11 cells that test new content
KNOWN_DEG_A = {"ising_k1": 1, "ising_k2": 7, "ising_k3": 25, "ising_k4": 25, "trapdoor_k1": 1, "trapdoor_k2": 13,
               "dec_1-2_k1": 4, "dec_1-2_k2": 224, "dec_5-8_k1": 320, "rllbec_1-2_k1": 4, "rllbec_1-2_k2": 88,
               "rllbec_1-2_k3": 944, "rllbec_1-4_k1": 48, "rllbsc_1-4_k1": 40}
FRESH = ["3/11", "4/9", "7/12", "2/5", "2/7", "5/6"]


def r3(eps):
    x = 2 * Fr(eps) - 1
    return x.denominator + abs(x.numerator)


def r3_null(eps):
    x = Fr(eps)
    return x.denominator + x.numerator


def jl(path):
    try:
        return json.load(open(path))
    except Exception:
        return None


def cnt(runs, name, suffix="actual"):
    d = jl(f"{runs}/cnt/{name}_{suffix}.json")
    if d is None:
        return None, "MISSING", None
    return d.get("count"), d.get("status"), d


def subset_sum(target, parts):
    reach = {0}
    for p in parts:
        reach |= {r + p for r in reach if r + p <= target}
    return target in reach


def outcome(count, status, deg):
    if status not in ("OK",) or count is None:
        return "INCONCLUSIVE"
    return "EQUAL" if count == deg else ("DROP" if count > deg else "VIOLATION")


def main():
    runs = sys.argv[1]; outp = sys.argv[2] if len(sys.argv) > 2 else f"{runs}/verdict_d.json"
    V = {"items": {}, "cells": {}, "fresh": {}}
    def item(name, ok, msg):
        word = ok if isinstance(ok, str) else ("PASS" if ok else "FAIL")
        V["items"][name] = {"result": word, "detail": msg}; print(f"{name:10s} {word:13s} {msg}")
    # ---------------- C0 toys
    exp = {"toy1": 2, "toy2": 1, "toy3": 6}
    tz = []
    for t, c in exp.items():
        for r in ("one", "inv"):
            d = jl(f"{runs}/toy/{t}_{r}.json"); tz.append(d is not None and d["status"] == "OK" and d["count"] == c)
    d4 = jl(f"{runs}/toy/toy4_one.json"); d5 = jl(f"{runs}/toy/toy5_one.json")
    tz.append(d4 is not None and d4["count"] == 0 and all(q["status"] == "EMPTY" for q in d4["per_prime"]))
    tz.append(d5 is not None and d5["status"] == "POSDIM")
    for t, c in (("toy1", 2), ("toy3", 6)):
        d = jl(f"{runs}/toy/{t}_r2.json"); tz.append(d is not None and d["R2"] == c)
    for t, c in (("toy1", 2), ("toy2", 1)):
        d = jl(f"{runs}/toy/{t}_uni.json"); tz.append(d is not None and d["count"] == c)
    item("C0", all(tz), f"toys with hand counts: {sum(tz)}/{len(tz)} checks")
    B = jl(f"{runs}/build.json")
    if B is None:
        item("BUILD", False, "build.json missing"); json.dump(V, open(outp, "w"), indent=1); return
    rows = {r["tag"]: r for r in B}
    item("C7", all(r["deg_K_cert"] == KNOWN[t] and r["tight_equals_support"] and r["H_S_cert_T_symmetric"] in (True, None)
                   for t, r in rows.items()) and set(rows) == set(KNOWN),
         "20 cells built; certificate degrees equal the sealed table; tight = support; certificate T symmetric where a symmetry exists")
    # ---------------- per cell
    c1 = []; c2 = []; c3 = []; cge = []; csub = []; c6 = []
    for t, deg in KNOWN.items():
        r = rows.get(t)
        if r is None:
            continue
        prim = r["primary"]
        pc, ps, pd = cnt(runs, prim)
        fc, fs, fd = cnt(runs, t)
        cell = {"deg_K": deg, "primary": prim, "R1s": pc, "R1s_status": ps, "R1s_outcome": outcome(pc, ps, deg),
                "R1_full": fc, "R1_full_status": fs, "R1_full_outcome": outcome(fc, fs, deg),
                "mult_primary": pd.get("count_mult") if pd else None,
                "orbits_primary": [q.get("orbit_degrees") for q in pd["per_prime"]] if pd else None,
                "g": r["full"]["g"], "R1a": (r["full"]["g"] * pc if pc is not None else None), "deg_a_known": KNOWN_DEG_A.get(t)}
        for name in {prim, t}:
            u = jl(f"{runs}/uni/{name}.json"); c, s, d = cnt(runs, name)
            if u is not None and s == "OK":
                c1.append(u["count"] == c); cell.setdefault("uni", {})[name] = [u["count"], u["orbit_degrees_Q"]]
            sg = jl(f"{runs}/cnt/{name}_singular.json")
            if sg is not None and sg.get("status") == "OK" and s == "OK":
                c3.append(sg["count"] == c)
            if s == "OK":
                cge.append(c >= deg)
        ic, is_, _ = cnt(runs, prim, "actual_inv")
        if ps == "OK" and is_ == "OK":
            c2.append(ic == pc)
        if ps == "OK" and pc and pd:
            csub.append(all(subset_sum(deg, q["orbit_degrees"]) for q in pd["per_prime"]))
        r2 = jl(f"{runs}/r2/{prim}.json"); gc, gs, _ = cnt(runs, prim, "genforms")
        cell["R2"] = r2["R2"] if r2 and r2["status"] == "OK" else None; cell["R2_status"] = r2["status"] if r2 else "MISSING"
        if cell["R2"] is not None and gs == "OK":
            c6.append(gc == cell["R2"]); cell["R2_second_engine"] = gc
        dc, ds, _ = cnt(runs, prim, "genconst"); cell["D1_generic_constants"] = dc if ds == "OK" else None
        # null A
        if r["null"] == "none" or deg == 1:
            cell["null_A"] = "N/A"
        else:
            nc, ns, nd = cnt(runs, t, "null")
            if ps != "OK" or ns in ("WALL", "MISSING", "DISAGREE_OR_ERROR"):
                cell["null_A"] = "INCONCLUSIVE"
            else:
                cell["null_A"] = "REFUTED" if (ns in ("POSDIM",) or nc != pc) else "NOT REFUTED"
            cell["null_count"] = nc; cell["null_status"] = ns
        V["cells"][t] = cell
    item("C1", (all(c1) and len(c1) >= 6) if c1 else False, f"exact-Q one-unknown engine = modular count: {sum(c1)}/{len(c1)} (need all, at least 6)")
    item("C2", all(c2) and len(c2) >= 15, f"formulations 'one' and 'inv' agree on primary systems: {sum(c2)}/{len(c2)} (need all, at least 15)")
    item("C3", all(c3) and len(c3) >= 5, f"Singular engine = msolve engine on small systems: {sum(c3)}/{len(c3)} (need all, at least 5)")
    item("C4", all(cge) and len(cge) >= 20, f"Theorem D1 count >= deg K on every conclusive system: {sum(cge)}/{len(cge)}")
    item("C5", all(csub) and len(csub) >= 15, f"deg K is a sub-sum of the Frobenius orbit sizes (3 primes): {sum(csub)}/{len(csub)}")
    item("C6", all(c6) and len(c6) >= 5, f"R2 Gale formula = generic-forms count: {sum(c6)}/{len(c6)} (need all, at least 5)")
    # ---------------- P1
    for t in KNOWN:
        c = V["cells"].get(t, {})
        print(f"   cell {t:15s} degK={KNOWN[t]:3d}  R1s={str(c.get('R1s')):>5s} {c.get('R1s_outcome', '?'):12s} "
              f"R1full={str(c.get('R1_full')):>5s} {c.get('R1_full_outcome', '?'):12s} R2={str(c.get('R2')):>7s} "
              f"D1={str(c.get('D1_generic_constants')):>5s} nullA={c.get('null_A')} orbits={c.get('orbits_primary')}")
    def overall(key, cells, need):
        oc = [V["cells"].get(t, {}).get(key, "INCONCLUSIVE") for t in cells]
        if "VIOLATION" in oc:
            return "FAILED", oc
        if "DROP" in oc:
            return "FAILED", oc
        if oc.count("EQUAL") >= need:
            return "HOLD", oc
        return "INCONCLUSIVE", oc
    w, oc = overall("R1s_outcome", NEW, 9)
    item("P1", w, f"R1s = deg K on the 11 new-content cells: EQUAL {oc.count('EQUAL')}, DROP {oc.count('DROP')}, INCONCLUSIVE {oc.count('INCONCLUSIVE')}, VIOLATION {oc.count('VIOLATION')}")
    w, oc = overall("R1s_outcome", IMPLIED, 9)
    item("P1impl", w, f"R1s = deg K on the 9 implied cells (forced by the degree of one equation): EQUAL {oc.count('EQUAL')}/9")
    w, oc = overall("R1_full_outcome", list(KNOWN), 14)
    item("P1full", w, f"full-space R1 = deg K on all 20 cells: EQUAL {oc.count('EQUAL')}, DROP {oc.count('DROP')}, INCONCLUSIVE {oc.count('INCONCLUSIVE')}")
    stop = [V["cells"].get(t, {}).get("R1s_outcome") for t in ("ising_k2", "ising_k3")]
    item("STOP", "CONTINUE" if stop == ["EQUAL", "EQUAL"] else "STOP", f"stop rule: Ising order 2, 3 outcomes {stop}")
    na = [V["cells"][t]["null_A"] for t in KNOWN if t in V["cells"]]
    item("NA", "NOT REFUTED" not in na and na.count("REFUTED") >= 10,
         f"NULL-A (one tied pair removed) changes the count: REFUTED {na.count('REFUTED')}, NOT REFUTED {na.count('NOT REFUTED')}, N/A {na.count('N/A')}, INCONCLUSIVE {na.count('INCONCLUSIVE')}")
    both = [(V["cells"][t]["R2"], V["cells"][t]["R1s"]) for t in KNOWN if t in V["cells"] and V["cells"][t]["R2"] is not None and V["cells"][t]["R1s"] is not None]
    item("P2a", all(a >= b for a, b in both) and len(both) >= 15, f"R2 >= R1s where both are known: {sum(a >= b for a, b in both)}/{len(both)}")
    item("P2b", "HOLD" if both and all(a == b for a, b in both) else "FAILED", f"R2 = R1s in every cell (sealed expectation: FAILED): equal in {sum(a == b for a, b in both)}/{len(both)}")
    ga = [(t, V["cells"][t]["R1a"], d) for t, d in KNOWN_DEG_A.items() if t in V["cells"] and V["cells"][t]["R1a"] is not None]
    item("D-a", "INFO", f"descriptive (disclosed, not scored): g * R1s = known deg a in {sum(a == d for _, a, d in ga)}/{len(ga)} cells")
    # ---------------- P3 fresh DEC cells
    p3 = []; nb = []; p1x = []
    BF = {r["tag"]: r for r in (jl(f"{runs}/build_fresh.json") or [])}
    for e in FRESH:
        tag = "dec_" + e.replace("/", "-") + "_k1"
        res = jl(f"{runs}/dec/{tag}.json"); rep = jl(f"{runs}/dec/replay_{tag}.json")
        pred = r3(e); nul = r3_null(e)
        if res is None or res.get("status") != "EXACT" or rep is None or not rep.get("PASS"):
            V["fresh"][tag] = {"eps": e, "R3_pred": pred, "outcome": "INCONCLUSIVE",
                               "status": None if res is None else res.get("status"), "replay": None if rep is None else rep.get("PASS")}
            p3.append("INCONCLUSIVE"); print(f"   fresh {tag}: INCONCLUSIVE (status {None if res is None else res.get('status')})"); continue
        deg = res["field_degree"]
        row = BF.get(tag, {}); prim = row.get("primary", tag)
        pc, ps, pd = cnt(runs, prim)
        fr = {"eps": e, "deg_K": deg, "R3_pred": pred, "null_B_value": nul, "outcome": "HOLD" if deg == pred else "FAILED",
              "null_B": "REFUTED" if deg != nul else "NOT REFUTED", "R1s": pc, "R1s_outcome": outcome(pc, ps, deg),
              "U": res.get("U", "")[:40], "replay": True}
        V["fresh"][tag] = fr; p3.append(fr["outcome"]); nb.append(fr["null_B"]); p1x.append(fr["R1s_outcome"])
        print(f"   fresh {tag:14s} degK={deg:3d} R3={pred:3d} {fr['outcome']:7s} nullB={nul} {fr['null_B']}  R1s={pc} {fr['R1s_outcome']}")
    w = "FAILED" if "FAILED" in p3 else ("HOLD" if p3.count("HOLD") >= 4 else "INCONCLUSIVE")
    item("P3", w, f"R3 deg K = n + |m| on six fresh eps: HOLD {p3.count('HOLD')}, FAILED {p3.count('FAILED')}, INCONCLUSIVE {p3.count('INCONCLUSIVE')}")
    item("NB", "NOT REFUTED" not in nb and len(nb) >= 4, f"NULL-B (num + den of eps) misses: REFUTED {nb.count('REFUTED')}/{len(nb)}")
    w = "FAILED" if ("DROP" in p1x or "VIOLATION" in p1x) else ("HOLD" if p1x.count("EQUAL") >= 4 else "INCONCLUSIVE")
    item("P1x", w, f"R1s = deg K on the fresh cells (uncertified before this bar): EQUAL {p1x.count('EQUAL')}, DROP {p1x.count('DROP')}, INCONCLUSIVE {p1x.count('INCONCLUSIVE')}, VIOLATION {p1x.count('VIOLATION')}")
    ctrl = all(V["items"][c]["result"] == "PASS" for c in ("C0", "C1", "C2", "C3", "C4", "C5", "C6", "C7"))
    V["controls_all"] = ctrl
    V["content"] = {k: V["items"][k]["result"] for k in ("P1", "P1impl", "P1full", "P1x", "P2a", "P2b", "P3", "NA", "NB", "STOP")}
    scored = ["P1", "P1x", "P2a", "P3"]
    if not ctrl:
        V["bar"] = "VOID-OR-FAILED: a control failed (see items)"
    elif all(V["items"][k]["result"] == "HOLD" or V["items"][k]["result"] == "PASS" for k in scored) and V["items"]["NA"]["result"] == "PASS" and V["items"]["NB"]["result"] == "PASS":
        V["bar"] = "HOLD"
    else:
        V["bar"] = "FAILED"
    V["expected_false"] = ["controls_all"] if False else []
    print("BAR-D overall:", V["bar"], "| controls:", "PASS" if ctrl else "FAIL")
    json.dump(V, open(outp, "w"), indent=1)


if __name__ == "__main__":
    main()
