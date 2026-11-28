"""verdict_x2.py: sealed scorer for BAR-X2. Reads results2/*.json (run_x2.py / xexact2.py). Comparators are printed in
BAR-X2.md and repeated here. Writes verdict_x2.json."""
import json, os
import mpmath as mp
R = "<LAB>/exact/results2/"
mp.mp.dps = 80


def load(tag):
    p = R + tag + ".json"
    return json.load(open(p)) if os.path.exists(p) else {"status": "MISSING", "certified_exact": False}


cert = lambda d: bool(d.get("certified_exact")) and d.get("status") == "EXACT"
poly = lambda d: [int(c) for c in d["a_minpoly_low_to_high"]] if d.get("a_minpoly_low_to_high") else None
same = lambda p, q: p is not None and (p == q or p == [-c for c in q])
K3 = [36, -192, 1128, -6024, 24848, -82632, 231768, -548312, 1091747, -1852408, 2722588, -3488864, 4142058, -4773584,
      5067540, -4893656, 4423259, -3624128, 2746112, -2035712, 1328128, -702464, 352256, -172544, 57344, -8192][::-1]
T2 = [-84375, 421875, -843750, 843750, -421875, 84375, 0, 0, 0, 0, 0, 0, 0, 65536]
items = {}; notes = {}


def put(name, ok, note=""):
    items[name] = "PASS" if ok else "FAIL"; notes[name] = note
    print(f"{name:5s} {'PASS' if ok else 'FAIL'}  {note}")


tags = ["ising_k3", "trapdoor_k2", "rllbec_0_k2", "trapdoor_k3", "ising_k3_faketight", "trapdoor_k2_faketight", "trapdoor_k3_faketight",
        "trapdoor_k2_tamperT", "trapdoor_k3_tamperT", "isingp_1-4_k2_deep", "rllbsc_1-4_k2_deep", "rllbec_1-2_k3_deep", "dec_1-2_k2_deep", "rllbsc_1-5_k2_deep"]
D = {t: load(t) for t in tags}
put("C1", cert(D["ising_k3"]) and same(poly(D["ising_k3"]), K3), "regression: Ising order 3 through xexact2 = the degree-25 polynomial")
put("C2", cert(D["trapdoor_k2"]) and same(poly(D["trapdoor_k2"]), T2), "regression: trapdoor order 2: 2^16 a^13 = 3^3 5^5 (1-a)^5")
put("C3", cert(D["rllbec_0_k2"]) and same(poly(D["rllbec_0_k2"]), [-1, 1, 1]), "toy through the gauge-fixed path: x^2 + x - 1")
d = D["trapdoor_k3"]
u = mp.mpf(d["U_newton"]) if d.get("U_newton") else None
put("C4", u is not None and abs(u - mp.mpf("0.578638550260")) < mp.mpf("1e-9") and len(d.get("support", [])) == 20,
    f"trapdoor order 3: value {mp.nstr(u, 14) if u else None} against the float 0.578638550260, support {len(d.get('support', []))} (20 expected)")
put("P1", cert(d) and 7 <= d.get("field_degree", -1) <= 64, f"trapdoor order 3: exact certificate, field degree {d.get('field_degree')} in [7, 64]")
put("P2", cert(d) and d.get("a_in_field_of_T") is True and d.get("a_minpoly_degree") == d.get("field_degree"), f"trapdoor order 3: Q(a) = K (deg a {d.get('a_minpoly_degree')})")
put("P3", cert(d) and d.get("field_degree", 0) > 13, "trapdoor: field degree grows from order 2 (13) to order 3")
fk = {t: D[t].get("null_fake_identities_hold") for t in ("ising_k3_faketight", "trapdoor_k2_faketight", "trapdoor_k3_faketight")}
put("N3", all(v is False for v in fk.values()), f"fake tight trips break the identities: {fk}")
tm = {}
for t in ("trapdoor_k2_tamperT", "trapdoor_k3_tamperT"):
    e = D[t]
    tm[t] = (e.get("null_tamper") is True) and (not e.get("certified_exact")) and (e.get("cert_primal_consistent") is False or e.get("cert_identities") is False)
put("N4", all(tm.values()), f"tampered table refused by (P) or (I): {tm}")
print("\nDESCRIPTIVE (not scored)")
for t in tags:
    e = D[t]
    print(f"  {t:24s} status {str(e.get('status'))[:60]:60s} U {str(e.get('U', e.get('U_newton')))[:22]:22s} field deg {e.get('field_degree')} deg(a) {e.get('a_minpoly_degree')} a in K {e.get('a_in_field_of_T')} M {e.get('exponent_M')} support {len(e.get('support', []))}/{e.get('n_pairs')}")
ctrl = [k for k in items if k.startswith("C")]; pred = [k for k in items if not k.startswith("C")]
verdict = "VOID" if any(items[k] == "FAIL" for k in ctrl) else "FAILED" if any(items[k] == "FAIL" for k in pred) else "HOLD"
print("\nVERDICT:", verdict, "| failed:", [k for k in items if items[k] == "FAIL"])
json.dump({"verdict": verdict, "items": items, "notes": notes}, open("<LAB>/exact/verdict_x2.json", "w"), indent=1)
