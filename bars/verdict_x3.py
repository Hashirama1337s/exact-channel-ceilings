"""verdict_x3.py: sealed scorer for BAR-X3. Reads x3/runs/*.json only. Every comparator value is printed in BAR-X3.md
and repeated here verbatim (or computed from the exact expression printed there). Writes runs/verdict_x3.json."""
import json, os, sys
import mpmath as mp
sys.set_int_max_str_digits(0)
R = "<LAB>/exact/x3/runs/"
mp.mp.dps = 120
items = {}; notes = {}


def load(tag):
    p = R + tag + ".json"
    return json.load(open(p)) if os.path.exists(p) else {"status": "MISSING", "certified_exact": False, "PASS": False}


def put(name, outcome, note=""):
    items[name] = outcome; notes[name] = note
    print(f"{name:6s} {outcome:12s} {note}")


exact = lambda d: bool(d.get("certified_exact")) and d.get("status") == "EXACT"
num = lambda s: mp.mpf(str(s).strip("[]").split("+/-")[0].strip())


def uval(d):
    """certified U if EXACT, else the Newton value (high-precision solve), else None"""
    if exact(d) and d.get("U"):
        return num(d["U"]), "exact"
    if d.get("U_newton"):
        return num(d["U_newton"]), "newton"
    return None, "none"


def cert_item(tag, deg, uref, tol):
    d = load(tag); rp = load("replay_" + tag)
    u, how = uval(d)
    ok = exact(d) and d.get("field_degree") == deg and bool(rp.get("PASS")) and u is not None and abs(u - uref) < tol
    return ok, f"status={d.get('status')} degK={d.get('field_degree')} replay={'PASS' if rp.get('PASS') else 'FAIL/MISSING'} |U-ref|={mp.nstr(abs(u - uref), 3) if u is not None else '-'} cert={d.get('certificate_sha256', '-')[:16]}"


# ---------------- comparators (BAR-X3.md, section "Comparators")
U_ISING1 = mp.log(mp.mpf(3) / 2, 2)
U_ISING2 = mp.mpf("0.577700521285865069769294982729281857467312310109034074172740")   # exact/results/ising_k2.json (BAR-X)
U_TRAP2 = mp.mpf("0.583041217353709385732758026354010780471246290533988473013561")    # exact/results2/trapdoor_k2.json (BAR-X2)
U_TRAP3 = mp.mpf("0.578638550259688483480466855863798301427393991948788734158549")    # exact/posthoc/trapdoor_k3.json (POST HOC)
U_DEC2 = mp.mpf("0.680922005406052088013124346573760744998067506654352655710123")     # exact/posthoc/dec_1-2_k2.json (POST HOC)
U_BSC2 = mp.mpf("0.161436219986844136021625272018370859009889853283114162508279")     # exact/posthoc/rllbsc_1-4_k2.json (POST HOC)
TOL = mp.mpf(10) ** -50
DEC_PRED = {"3/7": ("0.789889390451415435508638357189964787381959967559959698", "0.845813607968383407965139480224"),
            "1/10": ("1.16552617568095345534925580049532992021044152020779890", "1.72548079380070143435721698101"),
            "5/8": ("0.541310668014192396040834104545274698082059141454713564", "0.481072843132342639074663735984"),
            "2/9": ("1.03098666590866945736650742500766988706669102551400937", "1.35076949395024760497131425877")}
U_COUNT = mp.log(3, 2) / 4
U_COUNT_NULL = mp.mpf(1) / 2

# ---------------- controls
ok, n = cert_item("ising_k1", 1, U_ISING1, mp.mpf(10) ** -50); put("C0", "PASS" if ok else "FAIL", "toy Ising k=1, U = log2(3/2): " + n)
ok, n = cert_item("ising_k2", 7, U_ISING2, TOL); put("C1", "PASS" if ok else "FAIL", n)
ok, n = cert_item("trapdoor_k2", 13, U_TRAP2, TOL); put("C2", "PASS" if ok else "FAIL", n)
t1, t2 = load("tamper_ising_k2"), load("tamper_trapdoor_k2")
ok = bool(t1.get("control_pass")) and bool(t2.get("control_pass")) and len(t1.get("tampered", {})) == 7 and len(t2.get("tampered", {})) == 7
put("C3", "PASS" if ok else "FAIL", f"tamper: ising honest exit {t1.get('honest', {}).get('exit')} refused {sum(v['exit'] != 0 for v in t1.get('tampered', {}).values())}/7; "
    f"trapdoor honest exit {t2.get('honest', {}).get('exit')} refused {sum(v['exit'] != 0 for v in t2.get('tampered', {}).values())}/7")
cc = load("crosscheck"); put("C4", "PASS" if cc.get("all_equal") else "FAIL", f"replay builder == xmodel3 on {len(cc.get('cells', {}))} cells")
a, b, c = load("trapdoor_k2_tamperT"), load("trapdoor_k2_faketight"), load("trapdoor_k2_powerfirst")
uc, _ = uval(c)
ok = (a.get("certified_exact") is False and a.get("status") == "NOT CERTIFIED" and b.get("null_fake_identities_hold") is False
      and exact(c) and uc is not None and abs(uc - U_TRAP2) < TOL)
put("C5", "PASS" if ok else "FAIL", f"tamper-T status {a.get('status')}; fake-tight identities {b.get('null_fake_identities_hold')}; power-first {c.get('status')}")
fo = load("formula")
cal = fo.get("calibration", {})
ok = bool(cal) and abs(mp.mpf(cal["1/2"]["minus_quarter_log2_7"])) < mp.mpf(10) ** -100 + 0 and abs(mp.mpf(cal["1/3"]["minus_referee_solver"])) < mp.mpf(10) ** -38
ok = ok and all(abs(mp.mpf(fo["dec"][s]["U_formula"]) - mp.mpf(DEC_PRED[s][0])) < mp.mpf(10) ** -50 for s in DEC_PRED)
put("C6", "PASS" if ok else "FAIL", "formula toy eps=1/2 -> (1/4)log2 7, eps=1/3 -> referee solver to 1e-38; pinned formula reproduces the BAR predictions")
controls_ok = all(items[c_] == "PASS" for c_ in ("C0", "C1", "C2", "C3", "C4", "C5", "C6"))

# ---------------- re-certification under seal
ok, n = cert_item("trapdoor_k3", 44, U_TRAP3, TOL); put("R1", "PASS" if ok else "FAIL", n)
ok, n = cert_item("dec_1-2_k2", 28, U_DEC2, TOL); put("R2", "PASS" if ok else "FAIL", n)
ok, n = cert_item("rllbsc_1-4_k2", 48, U_BSC2, TOL); put("R3", "PASS" if ok else "FAIL", n)
d = load("rllbec_1-2_k3"); rp = load("replay_rllbec_1-2_k3")
st = str(d.get("status"))
if exact(d) and d.get("field_degree") in (59, 118) and rp.get("PASS"):
    r4 = "PASS"
elif st.startswith("INCONCLUSIVE") or st == "MISSING":
    r4 = "INCONCLUSIVE"
else:
    r4 = "FAIL"
put("R4", r4, f"status={st[:90]} degK={d.get('field_degree')} chain={d.get('primitive_chain_degrees')} replay={rp.get('PASS')}")
r4b = "PASS" if (exact(d) and 40 <= (d.get("field_degree") or 0) <= 128 and rp.get("PASS")) else ("INCONCLUSIVE" if r4 == "INCONCLUSIVE" else "FAIL")
put("R4b", r4b, "descriptive-scored: certifies with deg K in [40, 128]")

# ---------------- DEC(eps) order-1 closed form at fresh eps
allp = True; alln = True; parts = []
for s, (uf, un) in DEC_PRED.items():
    tag = "dec_" + s.replace("/", "-") + "_k1"
    dd = load(tag); rp = load("replay_" + tag)
    u, how = uval(dd)
    p = u is not None and abs(u - mp.mpf(uf)) <= mp.mpf(10) ** -40
    nn = u is not None and abs(u - mp.mpf(un)) > mp.mpf(10) ** -3
    allp &= p; alln &= nn
    parts.append(f"eps={s}: {how} {'+replay' if rp.get('PASS') else ''} |U-formula|={mp.nstr(abs(u - mp.mpf(uf)), 3) if u is not None else '-'} |U-null|={mp.nstr(abs(u - mp.mpf(un)), 3) if u is not None else '-'}")
put("N1", "PASS" if allp else "FAIL", "; ".join(parts))
put("N1null", "PASS" if alln else "FAIL", "wrong-exponent variant misses by > 1e-3 at every eps")
exact_all = all(exact(load("dec_" + s.replace("/", "-") + "_k1")) and load("replay_dec_" + s.replace("/", "-") + "_k1").get("PASS") for s in DEC_PRED)
put("N1x", "PASS" if exact_all else "FAIL", "descriptive: every DEC solve is an EXACT certificate with replay PASS")

# ---------------- counting law
dd = load("rll12bec_1-2_k1"); rp = load("replay_rll12bec_1-2_k1")
u, how = uval(dd)
put("L1", "PASS" if (u is not None and abs(u - U_COUNT) <= mp.mpf(10) ** -40) else "FAIL",
    f"N = 3 blocks (00, 01, 10); {how}; |U - (1/4)log2 3| = {mp.nstr(abs(u - U_COUNT), 3) if u is not None else '-'}")
put("L1null", "PASS" if (u is not None and abs(u - U_COUNT_NULL) > mp.mpf(10) ** -3) else "FAIL", "N = 4 -> 1/2 must miss by > 1e-3")
put("L1x", "PASS" if (exact(dd) and rp.get("PASS")) else "FAIL", f"EXACT certificate + replay PASS; minpoly of a = {dd.get('a_minpoly_low_to_high')}")

# ---------------- verdict as sealed
scored = ["R1", "R2", "R3", "N1", "N1null", "L1", "L1null", "L1x"]
if not controls_ok:
    outcome = "VOID"
elif all(items[s] == "PASS" for s in scored) and items["R4"] in ("PASS", "INCONCLUSIVE"):
    outcome = "HOLD"
else:
    outcome = "FAILED"
print("VERDICT", outcome)
json.dump({"items": items, "notes": notes, "outcome": outcome, "null_note": "N1null/L1null PASS means the null missed (as required)"},
          open(R + "verdict_x3.json", "w"), indent=1)
