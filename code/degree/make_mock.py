"""make_mock.py (scorer rehearsal, doctrine lesson 4): synthetic runs folders for verdict_d.py.
mock_pass: every item passes.  mock_fail: every item fails or degrades once (a DROP, a WALL, a VIOLATION, a toy miss,
engine disagreements, an unrefuted null, R3 miss, missing fresh cell).  Structure (build.json) is copied from a real build.
usage: make_mock.py REAL_BUILD_DIR OUTBASE"""
import sys, json, os, shutil
sys.path.insert(0, "<LAB>/degree")
import verdict_d as VD
src, base = sys.argv[1], sys.argv[2]
def dump(o, p):
    os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(o, open(p, "w"))
def C(count, status="OK", orb=None, mult=None):
    return {"status": status, "count": count, "count_mult": mult if mult is not None else count,
            "per_prime": [{"status": status, "count": count, "orbit_degrees": orb if orb is not None else ([count] if count else [])} for _ in range(3)]}
for kind in ("mock_pass", "mock_fail"):
    out = f"{base}/{kind}"; bad = kind == "mock_fail"
    B = json.load(open(f"{src}/build.json")); dump(B, f"{out}/build.json")
    for t, c in (("toy1", 2), ("toy2", 1), ("toy3", 6)):
        for r in ("one", "inv"):
            dump(C(c + (1 if bad and t == "toy3" else 0)), f"{out}/toy/{t}_{r}.json")
    d4 = C(0, "EMPTY"); d4["status"] = "OK"; dump(d4, f"{out}/toy/toy4_one.json")
    dump(C(None, "POSDIM"), f"{out}/toy/toy5_one.json")
    dump({"R2": 2}, f"{out}/toy/toy1_r2.json"); dump({"R2": 6}, f"{out}/toy/toy3_r2.json")
    dump({"count": 2}, f"{out}/toy/toy1_uni.json"); dump({"count": 1}, f"{out}/toy/toy2_uni.json")
    for r in B:
        t = r["tag"]; deg = VD.KNOWN[t]; prim = r["primary"]
        pc = deg; st = "OK"; orb = [deg]
        if bad and t == "ising_k3": pc, orb = deg + 3, [deg, 3]            # DROP
        if bad and t == "trapdoor_k3": st, pc = "WALL", None               # WALL
        if bad and t == "dec_1-2_k2": pc, orb = deg - 1, [deg - 1]         # VIOLATION
        if bad and t == "rllbec_1-2_k3": orb = [deg - 1, 1, 1] ; pc = deg + 1   # C5 fails (59 not a sub-sum)
        dump(C(pc, st, orb), f"{out}/cnt/{prim}_actual.json")
        dump(C(pc if not (bad and t == "ising_k4") else (pc or 0) + 1, st, orb), f"{out}/cnt/{prim}_actual_inv.json")
        if prim != t:
            dump(C(2 * deg if not bad else None, "OK" if not bad else "WALL", [deg, deg]), f"{out}/cnt/{t}_actual.json")
        dump(C(deg + 5), f"{out}/cnt/{prim}_genconst.json")
        r2 = 3 * deg if not (bad and t == "dec_3-7_k1") else deg - 1
        dump({"status": "OK", "R2": r2}, f"{out}/r2/{prim}.json")
        dump(C(r2 if not (bad and t == "dec_5-8_k1") else r2 + 1), f"{out}/cnt/{prim}_genforms.json")
        if r[("sym" if prim != t else "full")]["J"] == 2:
            dump({"count": pc if not (bad and t == "ising_k2") else 99, "orbit_degrees_Q": [deg]}, f"{out}/uni/{prim}.json")
        if r["full"]["J"] <= 3 or (prim != t and r["sym"]["J"] <= 3):
            dump(C(pc if not (bad and t == "trapdoor_k2") else 1), f"{out}/cnt/{prim}_singular.json")
        if r["null"] != "none":
            dump(C((pc or 0) + 7 if not (bad and t == "rllbsc_1-4_k2") else pc), f"{out}/cnt/{t}_null.json")
    BF = []
    for e in VD.FRESH:
        tag = "dec_" + e.replace("/", "-") + "_k1"
        if bad and e == "2/7":
            continue                                                        # missing fresh cell -> INCONCLUSIVE
        deg = VD.r3(e) if not (bad and e == "4/9") else VD.r3_null(e)      # R3 miss that the null formula hits
        dump({"status": "EXACT", "field_degree": deg, "U": "0.5"}, f"{out}/dec/{tag}.json")
        dump({"PASS": True}, f"{out}/dec/replay_{tag}.json")
        BF.append({"tag": tag, "primary": tag + "_sym"})
        dump(C(deg if not (bad and e == "2/5") else deg + 2, "OK", [deg] if not (bad and e == "2/5") else [deg, 2]), f"{out}/cnt/{tag}_sym_actual.json")
    dump(BF, f"{out}/build_fresh.json")
print("mock folders written")
