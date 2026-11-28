"""verdict_x.py: sealed scorer for BAR-X. Reads results/*.json written by run_x.py / xexact.py; prints one line per item
and the verdict exactly as sealed. Writes verdict_x.json. No value is read from any file other than the result files;
every comparator is printed in BAR-X.md and repeated here."""
import json, os, sys
import mpmath as mp
import sympy as sp
R = "<LAB>/exact/results/"
mp.mp.dps = 80


def load(tag):
    p = R + tag + ".json"
    return json.load(open(p)) if os.path.exists(p) else {"status": "MISSING", "certified_exact": False}


def cert(d):
    return bool(d.get("certified_exact")) and d.get("status") == "EXACT"


def poly(d):
    return [int(c) for c in d["a_minpoly_low_to_high"]] if d.get("a_minpoly_low_to_high") else None


def same_poly(p, q):
    return p is not None and (p == q or p == [-c for c in q])


K2 = [-27, 81, -81, 27, 0, 0, 0, 16]
K3 = [36, -192, 1128, -6024, 24848, -82632, 231768, -548312, 1091747, -1852408, 2722588, -3488864, 4142058, -4773584,
      5067540, -4893656, 4423259, -3624128, 2746112, -2035712, 1328128, -702464, 352256, -172544, 57344, -8192][::-1]
SUPPORT = {"trapdoor_k1": 8, "trapdoor_k2": 8, "trapdoor_k3": 20, "dec_1-2_k1": 8, "dec_1-2_k2": 16,
           "rllbec_1-2_k1": 5, "rllbec_1-2_k2": 8, "rllbec_1-2_k3": 13, "rllbsc_1-4_k1": 5, "rllbsc_1-4_k2": 8, "rllbsc_1-4_k3": 10}
BANDS = {"trapdoor_k2": (3, 16), "trapdoor_k3": (7, 64), "dec_1-2_k1": (1, 12), "dec_1-2_k2": (2, 48),
         "rllbec_1-2_k2": (2, 24), "rllbec_1-2_k3": (4, 64), "rllbsc_1-4_k1": (1, 8), "rllbsc_1-4_k2": (2, 32), "rllbsc_1-4_k3": (4, 64)}
items = {}; notes = {}


def put(name, ok, note=""):
    items[name] = "PASS" if ok else "FAIL"; notes[name] = note
    print(f"{name:6s} {'PASS' if ok else 'FAIL'}  {note}")


D = {t: load(t) for t in ["ising_k1", "ising_k2", "ising_k3", "ising_k4", "trapdoor_k1", "trapdoor_k2", "trapdoor_k3", "trapdoor_k4",
                          "rllbec_1-2_k1", "rllbec_1-2_k2", "rllbec_1-2_k3", "dec_1-2_k1", "dec_1-2_k2", "dec_1-2_k3",
                          "rllbsc_1-4_k1", "rllbsc_1-4_k2", "rllbsc_1-4_k3", "isingp_1-4_k2", "rllbec_1-4_k1",
                          "rllbsc_1-5_k1", "rllbsc_1-5_k2", "trapdoor_k2_faketight", "trapdoor_k3_faketight",
                          "rllbsc_1-4_k3_faketight", "trapdoor_k3_tamperT", "dec_1-2_k1_tamperT"]}
U = lambda t: mp.mpf(D[t]["U_newton"]) if D[t].get("U_newton") else None
# ---------------- controls
put("K1", cert(D["ising_k1"]) and same_poly(poly(D["ising_k1"]), [-2, 3]), "Ising order 1: a = 2/3")
put("K2", cert(D["ising_k2"]) and same_poly(poly(D["ising_k2"]), K2), "Ising order 2: 16 a^7 = 27 (1-a)^3")
put("K3", cert(D["ising_k3"]) and same_poly(poly(D["ising_k3"]), K3), "Ising order 3: the degree-25 polynomial of RESULT-ICF")
tie = cert(D["ising_k4"]) and same_poly(poly(D["ising_k4"]), K3) and D["ising_k4"].get("a_root_isolated") and \
    abs(mp.mpf(D["ising_k4"]["a"]) - mp.mpf(D["ising_k3"]["a"])) < mp.mpf(10) ** -50
put("K4", bool(tie), "Ising order 4 = order 3 exactly (same irreducible polynomial, same isolated root)")
put("K5", cert(D["trapdoor_k1"]) and same_poly(poly(D["trapdoor_k1"]), [-2, 3]), "trapdoor order 1 reproduces log2(3/2) (1911.02113 Thm 7)")
put("K6", cert(D["rllbec_1-2_k1"]) and same_poly(poly(D["rllbec_1-2_k1"]), [-1, 0, 0, 0, 3]), "RLL-BEC(1/2) order 1 reproduces (1/4) log2 3 (1609.00189 Thm 3(1))")
u = U("rllbsc_1-5_k2")
put("K7", u is not None and abs(u - mp.mpf("0.2282856814")) < mp.mpf("1e-9"), f"RLL-BSC(1/5) order 2 against 0.2282856814: {mp.nstr(u, 14) if u else None}")
ok = True; txt = []
for fam, ks in (("trapdoor", (1, 2, 3)), ("dec_1-2", (1, 2)), ("rllbec_1-2", (1, 2, 3)), ("rllbsc_1-4", (1, 2, 3))):
    us = [U(f"{fam}_k{k}") for k in ks]
    good = all(x is not None for x in us) and all(us[i] - us[i + 1] > mp.mpf("1e-6") for i in range(len(us) - 1))
    ok &= good; txt.append(f"{fam}:{'ok' if good else 'NO'}")
put("K8", ok, "no plateau in the scored cells (strict drops > 1e-6): " + " ".join(txt))
bad = [t for t, n in SUPPORT.items() if len(D[t].get("support", [])) != n]
put("K9", not bad, "support sizes as in the exploration" + (f"; differ: {bad}" if bad else ""))
# ---------------- predictions
P1c = ["trapdoor_k2", "trapdoor_k3", "dec_1-2_k1", "dec_1-2_k2", "rllbec_1-2_k2", "rllbec_1-2_k3", "rllbsc_1-4_k1", "rllbsc_1-4_k2", "rllbsc_1-4_k3"]
bad = [t for t in P1c if not (cert(D[t]) and D[t].get("field_degree", 999) <= 64)]
put("P1", not bad, "exact certificates with field degree <= 64 in all 9 new cells" + (f"; missing: {bad}" if bad else ""))
bad = [t for t in ("trapdoor_k2", "trapdoor_k3") if not (cert(D[t]) and D[t].get("a_in_field_of_T") and D[t].get("a_minpoly_degree") == D[t].get("field_degree"))]
put("P2", not bad, "trapdoor orders 2, 3: Q(a) = field of the test law" + (f"; fails: {bad}" if bad else ""))
P3c = ["dec_1-2_k1", "dec_1-2_k2", "rllbec_1-2_k2", "rllbec_1-2_k3", "rllbsc_1-4_k1", "rllbsc_1-4_k2", "rllbsc_1-4_k3"]
bad = [t for t in P3c if not (cert(D[t]) and D[t].get("a_in_field_of_T") is False)]
put("P3", not bad, "noisy constant input: a = 2^-U is NOT in the field of the test law" + (f"; fails: {bad}" if bad else ""))
bad = [f"{t}:{D[t].get('field_degree')}" for t, (lo, hi) in BANDS.items() if not (cert(D[t]) and lo <= D[t].get("field_degree", -1) <= hi)]
put("P4", not bad, "field-degree bands" + (f"; outside or uncertified: {bad}" if bad else ""))
fd = lambda t: D[t].get("field_degree") if cert(D[t]) else None
g = []
for fam in ("trapdoor", "rllbec_1-2", "rllbsc_1-4"):
    d1, d2, d3 = fd(f"{fam}_k1"), fd(f"{fam}_k2"), fd(f"{fam}_k3")
    g.append(None not in (d1, d2, d3) and d1 <= d2 < d3)
d1, d2 = fd("dec_1-2_k1"), fd("dec_1-2_k2")
g.append(None not in (d1, d2) and d1 <= d2)
put("P5", all(g), f"degree growth d1 <= d2 < d3 (trapdoor, rllbec, rllbsc:1/4), d1 <= d2 (dec): {g}")
# ---------------- content nulls
d = D["isingp_1-4_k2"]; okn = False; note = "Ising(p = 1/4) order 2"
if cert(d) and poly(d):
    x = sp.symbols("x")
    big = sp.Poly(2 ** 32 * 3 ** 9 * x ** 29 - 13 ** 13 * (1 - x) ** 13, x)
    mine = sp.Poly(sum(c * x ** i for i, c in enumerate(poly(d))), x)
    okn = sp.rem(big, mine).is_zero and not same_poly(poly(d), K2) and d.get("field_degree") == 1
    note += f": minimal polynomial of a has degree {d.get('a_minpoly_degree')}, divides 2^32 3^9 x^29 - 13^13 (1-x)^13: {bool(sp.rem(big, mine).is_zero)}"
put("N1", bool(okn), note)
d = D["rllbec_1-4_k1"]; okn = False
if cert(d):
    beta = mp.findroot(lambda b: b ** 3 - (1 - b) ** 2, mp.mpf("0.57"))
    uth = mp.mpf(9) / 16 * mp.log(1 / beta, 2) + mp.mpf(3) / 16 * mp.log(2 - beta, 2)
    okn = d.get("field_degree") == 3 and abs(mp.mpf(d["U"]) - uth) < mp.mpf("1e-40")
    notes_n2 = f"field degree {d.get('field_degree')}, |U - Thm 3(1) value| = {mp.nstr(abs(mp.mpf(d['U']) - uth), 3)}"
else:
    notes_n2 = "not certified"
put("N2", bool(okn), "RLL-BEC(1/4) order 1: " + notes_n2)
fk = {t: D[t].get("null_fake_identities_hold") for t in ("trapdoor_k2_faketight", "trapdoor_k3_faketight", "rllbsc_1-4_k3_faketight")}
put("N3", all(v is False for v in fk.values()), f"fake tight pair breaks the identities: {fk}")
tm = {}
for t in ("trapdoor_k3_tamperT", "dec_1-2_k1_tamperT"):
    d = D[t]
    tm[t] = (d.get("null_tamper") is True) and (not d.get("certified_exact")) and (d.get("cert_primal_consistent") is False or d.get("cert_identities") is False)
put("N4", all(tm.values()), f"tampered table: certificate refused by (P) or (I): {tm}")
# ---------------- descriptive
print("\nDESCRIPTIVE (not scored)")
for t in D:
    d = D[t]
    print(f"  {t:26s} status {str(d.get('status'))[:44]:44s} U {str(d.get('U', d.get('U_newton')))[:22]:22s} field deg {d.get('field_degree')} deg(a) {d.get('a_minpoly_degree')} a in K {d.get('a_in_field_of_T')} M {d.get('exponent_M')} support {len(d.get('support', []))}/{d.get('n_pairs')}")
ctrl = [k for k in items if k.startswith("K")]; pred = [k for k in items if not k.startswith("K")]
if any(items[k] == "FAIL" for k in ctrl):
    verdict = "VOID"
elif any(items[k] == "FAIL" for k in pred):
    verdict = "FAILED"
else:
    verdict = "HOLD"
print("\nVERDICT:", verdict, "| failed:", [k for k in items if items[k] == "FAIL"])
json.dump({"verdict": verdict, "items": items, "notes": notes}, open("<LAB>/exact/verdict_x.json", "w"), indent=1)
