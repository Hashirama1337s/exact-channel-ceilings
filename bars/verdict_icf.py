"""Sealed scorer for BAR-ICF. Reads result_icf_main.json (and, if present, run_k13/cert_ising_k13_D40.json).
Prints one line per item exactly as sealed, then the verdict. Usage: verdict_icf.py"""
import sys, json, os
from fractions import Fraction
import mpmath as mp
sys.dont_write_bytecode = True
HERE = "<LAB>/ising/v_closedform/"
R = json.load(open(HERE + "result_icf_main.json"))
mp.mp.dps = 450
M = lambda x: mp.mpf(x)
out = {}


def item(name, ok, measured):
    out[name] = bool(ok)
    print(f"{name}: {'PASS' if ok else 'FAIL'}  | {measured}")


# ---------------- controls ----------------
k1 = R["K1"]
item("K1", abs(M(k1["a"]) - M(2) / 3) < M("1e-50") and M(k1["nu_min"]) > 0, f"|a_1 - 2/3| = {k1['abs_a_minus_2_3']}")
k2 = R["K2"]; fp = k2["findpoly_a_toy"]
toy = fp is not None and [abs(int(c)) for c in fp["coeffs_low_to_high"]] == [27, 81, 81, 27, 0, 0, 0, 16]
item("K2", M(k2["abs_a_minus_root"]) < M("1e-50") and M(k2["abs_b_minus_quarter"]) < M("1e-50") and toy,
     f"|a_2 - root| = {k2['abs_a_minus_root']}, |b - 1/4| = {k2['abs_b_minus_quarter']}, toy polynomial recovered = {toy}")
k3 = R["k3"]; rho3 = M(k3["rho"])
CERT3 = M(39487091136529367) / M(72057594037927936)          # banked certified rho_3 (ISUB3), exact rational
ok3 = (M(k3["newton_resid"]) < M("1e-380") and M(k3["max_window_resid"]) < M("1e-380") and M(k3["nu_min"]) > -M("1e-380")
       and M("0.5479934709") <= rho3 <= CERT3 and M(k3["abs_tail_minus_a"]) < M("1e-380"))
item("K3", ok3, f"rho_3 = {k3['rho'][:32]}, newton {k3['newton_resid']}, max window residual {k3['max_window_resid']}, "
     f"nu_min {k3['nu_min']}, |T(1|111) - 2^-rho| = {k3['abs_tail_minus_a']}")
k5 = R["K5_ising_k3_float"]
item("K5", abs(M(k5["rho"]) - rho3) < M("1e-7"), f"small solver rho = {k5['rho']:.12f}, difference {float(M(k5['rho']) - rho3):.2e}")
L = R["P3"]
ok6 = L["1to2"]["l1_resid_float"] > 1e-7 and L["2to3"]["l1_resid_float"] > 1e-7
item("K6", ok6, f"lift 1->2 L1 residual {L['1to2']['l1_resid_float']:.3e}, 2->3 {L['2to3']['l1_resid_float']:.3e} (must be > 1e-7)")
controls = all(out[k] for k in ("K1", "K2", "K3", "K5", "K6"))

# ---------------- predictions ----------------
p2 = R["P2"]["a"]
ok = (p2 is not None and p2["degree_tried"] <= 40 and int(p2["height"]) <= 10 ** 12 and p2["digits_agree_full"] >= 385
      and M(p2["null_root_err"]) > M("1e-350") and p2["chance_ok"])
item("P2", ok, "no polynomial found" if p2 is None else
     f"degree <= {p2['degree_tried']}, height {p2['height']}, digits agreeing {p2['digits_agree_full']:.1f}, null error {p2['null_root_err']}, "
     f"coefficients (low to high) {p2['coeffs_low_to_high']}")
l34 = L["3to4"]
ok = l34["l1_resid_float"] < 1e-9 and "mp_resid" in l34 and M(l34["mp_resid"]) < M("1e-50") and M(l34["mp_nu_min"]) > -M("1e-50")
item("P3", ok, f"lift 3->4: L1 residual {l34['l1_resid_float']:.3e}, 80-digit residual {l34.get('mp_resid')}, min nu {l34.get('mp_nu_min')}, "
     f"support {l34.get('support')} of {l34['cols']} windows")
if out["P3"]:
    item("P3b", L["4to5"]["l1_resid_float"] > 1e-7, f"lift 4->5 L1 residual {L['4to5']['l1_resid_float']:.3e} (must be > 1e-7)")
else:
    print("P3b: NOT SCORED (P3 failed, the lifted order-4 point is not the optimum)"); out["P3b"] = True
p4 = R["P4_ising_p03"]
item("P4", abs(p4["tail_gap_ones"]) < 1e-6 and abs(p4["tail_gap_zeros"]) < 1e-6,
     f"Ising(p=0.3) k=3: rho {p4['rho']:.10f}, T(1|111) - 2^-rho = {p4['tail_gap_ones']:.2e}, T(0|000) - 2^-rho = {p4['tail_gap_zeros']:.2e}")
n1 = R["N1"]
item("N1", n1["plus"]["T1_minus_2powrho"] > 1e-3 and n1["plus"]["rho_minus_rho3"] > 1e-6
     and abs(n1["minus"]["T1_minus_2powrho"]) < 1e-9 and n1["minus"]["rho_minus_rho3"] > 1e-3,
     f"up 1%: T1 - 2^-rho' = {n1['plus']['T1_minus_2powrho']:.3e}, rho' - rho_3 = {n1['plus']['rho_minus_rho3']:.3e}; "
     f"down 1%: T1 - 2^-rho' = {n1['minus']['T1_minus_2powrho']:.3e}, rho' - rho_3 = {n1['minus']['rho_minus_rho3']:.3e}")
n2 = R["N2_ising_bsc005"]
item("N2", abs(n2["tail_gap_ones"]) > 1e-3 and abs(n2["tail_gap_zeros"]) > 1e-3,
     f"Ising+BSC(0.05) k=3: rho {n2['rho']:.10f}, T(1|111) - 2^-rho = {n2['tail_gap_ones']:.3e}")
item("N2b", abs(n2["loop_cost_ones_minus_rho"]) < 1e-6 and abs(n2["loop_cost_zeros_minus_rho"]) < 1e-6,
     f"Ising+BSC(0.05): loop reward - rho = {n2['loop_cost_ones_minus_rho']:.2e} (generalised identity)")
n3a, n3b = R["N3_noloops_k3"], R["N3_noloops_k4"]
item("N3", abs(n3a["tail_gap_ones"]) > 1e-4 and abs(n3b["tail_gap_ones"]) > 1e-4,
     f"no-loop graph: k=3 rho {n3a['rho']:.10f}, T(1|111) - 2^-rho = {n3a['tail_gap_ones']:.3e}; k=4 rho {n3b['rho']:.10f}, gap {n3b['tail_gap_ones']:.3e}")

# ---------------- P1: order-13 (scored only when the certificate exists) ----------------
c13 = HERE + "run_k13/cert_ising_k13_D40.json"
if os.path.exists(c13):
    c = json.load(open(c13)); r13 = Fraction(int(c["rho_num"]), int(c["rho_den"]))
    lo, hi = Fraction(544560982255, 10 ** 12), Fraction(544586982255, 10 ** 12)
    item("P1", c["k"] == 13 and lo <= r13 <= hi, f"rho_13 = {float(r13):.15f} (band [0.544560982255, 0.544586982255])")
    tail = 1 - Fraction(int(c["T0_num"][-1]), int(c["T_den"]))
    print(f"P1 descriptive: T(1|1^13) = {float(tail):.12f}, 2^-rho_13 = {2 ** -float(r13):.12f}; conjecture-note band [0.544566, 0.544582]: "
          f"{'inside' if Fraction(544566, 10**6) <= r13 <= Fraction(544582, 10**6) else 'outside'}")
else:
    print("P1: PENDING (order-13 certificate not built; heavy run handed to the overall lead)")

preds = ("P2", "P3", "P3b", "P4", "N1", "N2", "N2b", "N3")
if not controls:
    v = "VOID"
elif all(out[k] for k in preds):
    v = "HOLD"
else:
    v = "FAILED"
print("items:", ",".join(f"{k}={'HOLD' if out[k] else 'FAILED'}" for k in out))
print("VERDICT:", v, "(P1 scored separately when present)")
