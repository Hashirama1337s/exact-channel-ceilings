#!/usr/bin/env python
"""make_tight_brackets.py -- write certificates/tight_brackets.json: for every exact ceiling of the results table, a
rational bracket (a_lo, a_hi) for a = 2^(-U_k) tight enough for every printed digit, and the exact polynomial it is
checked against. Also audits whether each bracket stored before version 1.1.1 supports every printed digit.

How a bracket is made (one cell):
  1. code/replay_x3.py replays the certificate (must PASS). Its field check F1 isolates theta exactly
     (f(theta_lo) f(theta_hi) < 0 in rationals, f' has no zero there), and it builds the exact element
     y = P0/Q0 of K = Q(theta) with U_k = -log2(y) / M, i.e. y = a^M. We take P0, Q0 from that replay.
  2. R = the minimal polynomial of y over Q (minimal polynomial of multiplication by y on K, made primitive in Z[x]);
     R(y) = 0 is re-checked exactly in K.
  3. a is enclosed by ball arithmetic from the theta bracket; a_lo, a_hi are decimals with D digits (D = 17, raised
     if the printed digits need it) and a_lo < a < a_hi rigorously.
  4. Checks recorded: sign change of R at y_lo = a_lo^M and y_hi = a_hi^M (exact integers); exactly one root of R
     meets [y_lo, y_hi] (certified complex root isolation, python-flint); the certificate's stored a and U balls lie
     inside the brackets; -log2(a_hi) > P - 10^-12 and -log2(a_lo) < P (ball arithmetic; Lean proves the same two
     inequalities in lean/PrintedDecimals.lean).
tools/check_tight_brackets.py re-checks the integer parts without this script.

usage (from the repository root):  python tools/make_tight_brackets.py   (about two minutes; needs python-flint)
"""
import gzip
import json
import math
import os
import sys
from decimal import Decimal, ROUND_CEILING, getcontext
from fractions import Fraction as F

sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
getcontext().prec = 120
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "code"))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import replay_x3 as RX  # noqa: E402
from fill_table import ROWS, CERTDIR, up  # noqa: E402
from flint import arb, ctx, fmpq, fmpq_mat, fmpq_poly, fmpz_poly  # noqa: E402

OUT = os.path.join(ROOT, "certificates", "tight_brackets.json")
# brackets stored in the repository before version 1.1.1 (Lean files of versions 1.0/1.1), for the audit
OLD_LEAN = {
    "ising_k2": ("lean/IcfA2.lean", "0.6700308736", "0.6700308737"),
    "trapdoor_k2": ("lean/ChanX.lean", "0.6675550795", "0.6675550796"),
    "dec_1-2_k1": ("lean/ChanX.lean", "0.6147881529", "0.6147881530"),
    "rllbec_1-2_k1": ("lean/ChanX.lean", "0.7598356856", "0.7598356857"),
    "rllbsc_1-4_k1": ("lean/ChanX.lean", "0.8933057436", "0.8933057437"),
}


class KRec(RX.K):
    """replay_x3.K, recording its instance and the last two embedded elements (P0 and Q0 of the replay)."""
    inst = None

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.last = []
        KRec.inst = self

    def emb(self, x):
        self.last = (self.last + [x])[-2:]
        return super().emb(x)


RX.K = KRec


def load(rel):
    raw = open(os.path.join(ROOT, rel), "rb").read()
    return json.loads(gzip.decompress(raw) if rel.endswith(".gz") else raw)


def ball_bounds(s):
    """'[mid +/- rad]' -> exact (lo, hi) as Fractions."""
    s = s.strip().strip("[]")
    mid, rad = s.split("+/-")
    return F(Decimal(mid.strip())) - F(Decimal(rad.strip())), F(Decimal(mid.strip())) + F(Decimal(rad.strip()))


def sign_at(cs, x):
    """sign of R(x) for integer coefficients cs (low to high) and rational x = p/q > 0: integers only."""
    p, q, n = x.numerator, x.denominator, len(cs) - 1
    s = 0
    pp, qq = 1, q ** n
    for c in cs:
        s += c * pp * qq
        pp *= p
        qq //= q
    return (s > 0) - (s < 0)


def frac_arb(x):
    return arb(fmpq(x.numerator, x.denominator))


def neglog2(x):
    return -(x.log() / arb(2).log())


def supported_digits(U_lo, U_hi):
    """largest d <= 15 such that the U interval rounds up to one d-digit decimal (descriptive)."""
    best = 0
    for d in range(1, 16):
        q = Decimal(1).scaleb(-d)
        if Decimal(U_lo.numerator) / Decimal(U_lo.denominator) == 0:
            break
        a = (Decimal(U_lo.numerator) / Decimal(U_lo.denominator)).quantize(q, rounding=ROUND_CEILING)
        b = (Decimal(U_hi.numerator) / Decimal(U_hi.denominator)).quantize(q, rounding=ROUND_CEILING)
        if a == b:
            best = d
    return best


def U_interval_of(a_lo, a_hi):
    """rigorous outer decimal bounds (25 digits) of -log2 over [a_lo, a_hi]."""
    hi = neglog2(frac_arb(a_lo))
    lo = neglog2(frac_arb(a_hi))
    q = Decimal("1e-25")
    lo_d = Decimal(lo.lower().str(40, radius=False)) - q
    hi_d = Decimal(hi.upper().str(40, radius=False)) + q
    assert lo > arb(str(lo_d)) and hi < arb(str(hi_d))
    return F(lo_d), F(hi_d)


def bracket_ok(a_lo, a_hi, P, d):
    Pq = frac_arb(F(Decimal(P)))
    eps = frac_arb(F(1, 10 ** d))
    return bool(neglog2(frac_arb(a_hi)) > Pq - eps) and bool(neglog2(frac_arb(a_lo)) < Pq)


def minpoly_in_K(Kf, y):
    d = Kf.deg
    th = fmpq_poly([0, 1])
    cols, z = [], y
    for i in range(d):
        cols.append([z[j] for j in range(d)])
        z = Kf.mul(z, th)
    Mx = fmpq_mat(d, d, [cols[j][i] for i in range(d) for j in range(d)])
    mp = Mx.minpoly()
    den = 1
    for c in mp.coeffs():
        den = den * c.q // math.gcd(den, c.q)
    ints = [int(c * den) for c in mp.coeffs()]
    g = 0
    for c in ints:
        g = math.gcd(g, c)
    ints = [c // g for c in ints]
    if ints[-1] < 0:
        ints = [-c for c in ints]
    # R(y) = 0 exactly in K
    acc = fmpq_poly([0])
    for c in reversed(ints):
        acc = (acc * y + fmpq_poly([c])) % Kf.f
    assert acc == fmpq_poly([0])
    return ints


def one_cell(ch, par, k, cell, where):
    certrel = CERTDIR[where] + cell + "_cert.json"
    if not os.path.exists(os.path.join(ROOT, certrel)):
        certrel += ".gz"
    C = load(certrel)
    res = load(where + cell + ".json")
    P = up(res["U"])
    out = RX.replay(C)
    assert out["PASS"], (cell, out.get("checks"))
    Kf = KRec.inst
    P0, Q0 = Kf.last
    M = int(out["M"])
    g, s, t = Q0.xgcd(Kf.f)
    assert g == fmpq_poly([1])
    y = Kf.mul(P0, s % Kf.f)
    yI = Kf.emb(P0) / Kf.emb(Q0)
    assert (Kf.emb(y) - yI).contains(0)
    UI = neglog2(yI) / M
    assert (UI - arb(out["U_replay"].split("+/-")[0].strip("[ "))).abs_upper() < arb("1e-50")
    aI = (yI.log() / M).exp()
    R = minpoly_in_K(Kf, y)
    Rz = fmpz_poly(R)
    fac = Rz.factor()[1]
    irreducible = len(fac) == 1 and fac[0][1] == 1
    # bracket on a
    D = 17
    while True:
        sc = 10 ** D
        mid = F(Decimal(aI.mid().str(D + 30, radius=False)))
        a_lo = F(math.floor(mid * sc), sc)
        a_hi = a_lo + F(1, sc)
        if not (bool(aI > frac_arb(a_lo)) and bool(aI < frac_arb(a_hi))):
            a_lo, a_hi = a_lo - F(1, sc), a_hi + F(1, sc)
        assert bool(aI > frac_arb(a_lo)) and bool(aI < frac_arb(a_hi))
        if bracket_ok(a_lo, a_hi, P, 12):
            break
        D += 1
        assert D < 40, cell
    y_lo, y_hi = a_lo ** M, a_hi ** M
    s_lo, s_hi = sign_at(R, y_lo), sign_at(R, y_hi)
    assert s_lo * s_hi < 0, cell
    # exactly one root of R meets [y_lo, y_hi]
    roots = Rz.complex_roots()
    ylo_a, yhi_a = frac_arb(y_lo), frac_arb(y_hi)
    hits = 0
    for r, mult in roots:
        re, im = r.real, r.imag
        if im.contains(0) and bool(re.upper() >= ylo_a.lower()) and bool(re.lower() <= yhi_a.upper()):
            hits += mult
            assert (re - yI).contains(0) or bool(re.lower() > ylo_a.upper()) and bool(re.upper() < yhi_a.lower())
    assert hits == 1, (cell, hits)
    # certificate's stored balls inside the brackets
    ca_lo, ca_hi = ball_bounds(C["a"])
    cU_lo, cU_hi = ball_bounds(C["U"])
    PF = F(Decimal(P))
    stored_a_in = a_lo < ca_lo and ca_hi < a_hi
    stored_U_supports = PF - F(1, 10 ** 12) < cU_lo and cU_hi < PF
    assert stored_a_in and stored_U_supports, cell
    Ulo, Uhi = U_interval_of(a_lo, a_hi)
    assert PF - F(1, 10 ** 12) < Ulo and Uhi < PF
    entry = {
        "cell": cell, "channel": ch, "parameter": par, "order_k": k, "certificate": certrel.replace("\\", "/"),
        "printed_U": P, "rounding": "up to 12 decimals: P - 1e-12 < U_k <= P",
        "M": M, "variable": "y = a^M" if M > 1 else "y = a (M = 1)",
        "poly_low_to_high": [str(c) for c in R], "poly_degree": len(R) - 1, "poly_irreducible": irreducible,
        "a_lo": format((Decimal(a_lo.numerator) / Decimal(a_lo.denominator)).quantize(Decimal(1).scaleb(-D)), "f"),
        "a_hi": format((Decimal(a_hi.numerator) / Decimal(a_hi.denominator)).quantize(Decimal(1).scaleb(-D)), "f"),
        "a_width": "%de-%d" % ((a_hi - a_lo) * 10 ** D, D), "decimals": D,
        "U_bounds_from_bracket": [str(Decimal(Ulo.numerator) / Decimal(Ulo.denominator)),
                                  str(Decimal(Uhi.numerator) / Decimal(Uhi.denominator))],
        "checks": {
            "replay_x3_PASS": True,
            "R_of_y_is_0_exactly_in_K": True,
            "sign_R(y_lo)": s_lo, "sign_R(y_hi)": s_hi,
            "roots_of_R_meeting_[y_lo,y_hi]": hits,
            "certificate_a_ball_inside_bracket": stored_a_in,
            "certificate_U_ball_supports_printed": stored_U_supports,
            "bracket_supports_printed (ball arithmetic)": True,
        },
        "lean_theorem": "ECCDecimals." + lean_name(cell) + "_printed",
    }
    # re-assert the strings parse back to the same rationals
    assert F(Decimal(entry["a_lo"])) == a_lo and F(Decimal(entry["a_hi"])) == a_hi
    # audit rows: the certificate's own isolating data (theta bracket -> replay ball), and any older Lean bracket
    rU = out["U_replay"]
    rlo, rhi = ball_bounds(rU)
    audit = [{"cell": cell, "printed": P, "stored_bracket": "certificate field theta_lo/theta_hi (via replay_x3 U ball)",
              "supported_digits": supported_digits(rlo, rhi) if rhi - rlo > F(1, 10 ** 15) else ">=15",
              "verdict": "SUPPORTED" if PF - F(1, 10 ** 12) < rlo and rhi < PF else "TOO LOOSE"},
             {"cell": cell, "printed": P, "stored_bracket": "certificate stored U ball",
              "supported_digits": ">=15", "verdict": "SUPPORTED" if stored_U_supports else "TOO LOOSE"}]
    if cell in OLD_LEAN:
        f_, lo_s, hi_s = OLD_LEAN[cell]
        olo, ohi = U_interval_of(F(Decimal(lo_s)), F(Decimal(hi_s)))
        ok = PF - F(1, 10 ** 12) < olo and ohi < PF
        audit.append({"cell": cell, "printed": P, "stored_bracket": "%s a in (%s, %s)" % (f_, lo_s, hi_s),
                      "supported_digits": supported_digits(olo, ohi), "verdict": "SUPPORTED" if ok else "TOO LOOSE"})
    return entry, audit, (Kf, aI, UI)


def lean_name(cell):
    return cell.replace("-", "_")


def main():
    entries, audit, extra = [], [], {}
    for ch, par, k, cell, where, status in ROWS:
        e, a, num = one_cell(ch, par, k, cell, where)
        entries.append(e)
        audit += a
        extra[cell] = (e, num)
        print("%-18s M=%-4d deg R=%-3d D=%d  a in (%s, %s)  printed %s  OK" % (
            cell, e["M"], e["poly_degree"], e["decimals"], e["a_lo"], e["a_hi"], e["printed_U"]))
    # other printed decimals tied to these brackets (README / paper.md)
    others = []

    def trunc_ok(e, P, d, what):
        lo, hi = F(Decimal(e["a_lo"])), F(Decimal(e["a_hi"]))
        PF = F(Decimal(P))
        if what == "U":
            ulo, uhi = U_interval_of(lo, hi)
        else:
            ulo, uhi = lo, hi
        return PF < ulo and uhi < PF + F(1, 10 ** d)

    E = {e["cell"]: e for e in entries}
    for where, P, d, cell, what, form in [
            ("paper.md, Sec. 4 (Ising order 3)", "0.547993471940176", 15, "ising_k3", "U", "truncated (\"...\")"),
            ("paper.md, Sec. 4.1 (no-two-ones flip p = 1/5, order 2)", "0.2282856813809", 13, "rllbsc_1-5_k2_a1", "U", "truncated (\"...\")"),
            ("paper.md, Sec. 5.2 (a_2)", "0.67003087", 8, "ising_k2", "a", "truncated (\"...\")"),
            ("paper.md, Sec. 5.2 (a_3)", "0.68397074", 8, "ising_k3", "a", "truncated (\"...\")"),
            ("README, The Ising plateau (a_3)", "0.68397", 5, "ising_k3", "a", "approximately; holds truncated"),
            ("README, dicode closed form (U_1 at eps = 1/2)", "0.70184", 5, "dec_1-2_k1", "U", "rounded up (holds as P - 1e-5 < U < P)")]:
        if "rounded up" in form:
            lo, hi = F(Decimal(E[cell]["a_lo"])), F(Decimal(E[cell]["a_hi"]))
            ulo, uhi = U_interval_of(lo, hi)
            ok = F(Decimal(P)) - F(1, 10 ** d) < ulo and uhi < F(Decimal(P))
        else:
            ok = trunc_ok(E[cell], P, d, what)
        assert ok, (where, P)
        others.append({"where": where, "printed": P, "quantity": ("U_k" if what == "U" else "a = 2^(-U_k)") + " of " + cell,
                       "reading": form, "from_bracket": cell, "verdict": "SUPPORTED by the tight bracket",
                       "lean_theorem": "ECCDecimals." + lean_name(cell) + "_" + ("paper" if d > 5 else "readme") + "_" + what})
    closed = [
        {"value": "log2(3/2)", "printed": "0.584962500722", "rows": ["ising_k1", "trapdoor_k1"], "form": "3a = 2",
         "lean_theorem": "ECCDecimals.log2_three_halves_printed"},
        {"value": "log2(7)/4", "printed": "0.701838730515", "rows": ["dec_1-2_k1"], "form": "7a^4 = 1",
         "lean_theorem": "ECCDecimals.quarter_log2_seven_printed"},
        {"value": "log2(3)/4", "printed": "0.396240625181", "rows": ["rllbec_1-2_k1", "rll12bec_1-2_k1 (NOT CERTIFIED cell; value only)"],
         "form": "3a^4 = 1", "lean_theorem": "ECCDecimals.quarter_log2_three_printed"},
    ]
    doc = {
        "format": "tight-brackets-1",
        "about": ("Rational brackets a_lo < a < a_hi for a = 2^(-U_k) of every exact ceiling in the README results table, "
                  "tight enough for every printed digit. y = a^M is a root of the integer polynomial 'poly' (low to high), "
                  "the minimal polynomial of the certificate's element y = P0/Q0 of the number field (code/replay_x3.py); "
                  "R changes sign between a_lo^M and a_hi^M (exact integers) and has exactly one root there. "
                  "Version 1.1.1 (GitHub only). Re-check: python tools/check_tight_brackets.py. "
                  "Lean: lean/PrintedDecimals.lean proves each printed decimal from its bracket."),
        "made_by": "tools/make_tight_brackets.py",
        "rounding_convention": "README: every ceiling is rounded up to 12 decimals, so a printed P is right exactly when P - 1e-12 < U_k <= P",
        "entries": entries,
        "closed_forms": closed,
        "other_printed_decimals": others,
        "audit_of_previously_stored_brackets": audit,
        "not_covered": ("The certified Ising window (0.544311327267, 0.544571151943), the sealed band, the order-5 ceiling "
                        "0.547314072464 and the Sharov-Roth values are not exact ceilings; they come from checker logs, "
                        "not from these brackets. The row 'no-two-ones-no-three-zeros erasure' is NOT CERTIFIED; only "
                        "the closed form log2(3)/4 that it prints is covered."),
    }
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, indent=1)
        f.write("\n")
    loose = [a for a in audit if a["verdict"] != "SUPPORTED"]
    print("entries %d, other printed %d, audit rows %d, TOO LOOSE %d" % (len(entries), len(others), len(audit), len(loose)))
    for a in loose:
        print("  TOO LOOSE %-14s %s supports %s digits" % (a["cell"], a["stored_bracket"], a["supported_digits"]))
    print("wrote", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
