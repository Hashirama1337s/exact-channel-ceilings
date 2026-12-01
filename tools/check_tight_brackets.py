#!/usr/bin/env python
"""check_tight_brackets.py -- re-check certificates/tight_brackets.json with exact integer arithmetic only.

For every entry (one exact ceiling U_k of the results table, a = 2^(-U_k), y = a^M):
  B1  a_lo < a_hi, both positive, and the relative width (a_hi - a_lo) / a_lo is at most 1e-15;
  B2  the integer polynomial R (low to high) changes sign between y_lo = a_lo^M and y_hi = a_hi^M: the signs of
      q^n R(p/q) are computed in integers (no floating point), and neither is zero;
  B3  the certificate named in the entry stores balls for a and U: the a ball lies strictly inside (a_lo, a_hi), and the
      U ball lies strictly inside (P - 1e-12, P), where P is the printed value (README: "Every ceiling is rounded up");
  B4  P is the value printed in the README results table for that certificate;
  B5  lean/PrintedDecimals.lean states the theorem named in the entry with exactly these a_lo, a_hi and P
      (Lean then proves P - 1e-12 < -log2 a < P for every a in the bracket; this script does not evaluate logarithms).
Optional, only if python-flint is installed (it is already needed by code/replay_x3.py):
  B6  exactly one root of R meets [y_lo, y_hi] (certified complex root isolation).
What this does not re-check: that the certificate's y really is a root of R (tools/make_tight_brackets.py checks
R(y) = 0 exactly in the number field after code/replay_x3.py passes).

usage (from anywhere):  python tools/check_tight_brackets.py [--no-flint]      exit 0 = ALL PASS
"""
import gzip
import json
import os
import re
import sys
from decimal import Decimal
from fractions import Fraction as F

sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sign_at(cs, x):
    """sign of R(x) = sum cs[i] x^i at x = p/q > 0, as the sign of the integer q^n R(p/q)."""
    p, q, n = x.numerator, x.denominator, len(cs) - 1
    s, pp, qq = 0, 1, q ** n
    for c in cs:
        s += c * pp * qq
        pp *= p
        qq //= q
    return (s > 0) - (s < 0)


def ball(s):
    mid, rad = s.strip().strip("[]").split("+/-")
    m, r = F(Decimal(mid.strip())), F(Decimal(rad.strip()))
    return m - r, m + r


def load(rel):
    raw = open(os.path.join(ROOT, rel), "rb").read()
    return json.loads(gzip.decompress(raw) if rel.endswith(".gz") else raw)


def main():
    use_flint = "--no-flint" not in sys.argv
    if use_flint:
        try:
            from flint import fmpz_poly, arb, fmpq
        except ImportError:
            use_flint = False
    doc = load("certificates/tight_brackets.json")
    readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    lean = open(os.path.join(ROOT, "lean", "PrintedDecimals.lean"), encoding="utf-8").read()
    bad = 0
    for e in doc["entries"]:
        cell, M = e["cell"], int(e["M"])
        R = [int(c) for c in e["poly_low_to_high"]]
        lo, hi, P = F(e["a_lo"]), F(e["a_hi"]), F(e["printed_U"])
        ok = {}
        ok["B1"] = 0 < lo < hi and (hi - lo) <= F(1, 10 ** 15) * lo
        ylo, yhi = lo ** M, hi ** M
        slo, shi = sign_at(R, ylo), sign_at(R, yhi)
        ok["B2"] = slo * shi == -1
        C = load(e["certificate"])
        alo, ahi = ball(C["a"])
        ulo, uhi = ball(C["U"])
        ok["B3"] = lo < alo and ahi < hi and P - F(1, 10 ** 12) < ulo and uhi < P
        row = re.search(r"^\|[^\n]*\| (\d+\.\d{12}) \|[^\n]*`%s` \(" % re.escape(e["certificate"]), readme, re.M)
        ok["B4"] = bool(row) and row.group(1) == e["printed_U"]
        name = e["lean_theorem"].split(".")[-1]
        m = re.search(r"theorem %s \(a : ℝ\) \(hlo : \(([\d.]+) : ℝ\) < a\) \(hhi : a < ([\d.]+)\) :\s*\(([\d.]+) : ℝ\) < -logb 2 a ∧ -logb 2 a < ([\d.]+) :="
                      % re.escape(name), lean)
        ok["B5"] = bool(m) and m.group(1) == e["a_lo"] and m.group(2) == e["a_hi"] and m.group(4) == e["printed_U"] \
            and F(m.group(3)) == P - F(1, 10 ** 12)
        if use_flint:
            hits = 0
            ya, yb = arb(fmpq(ylo.numerator, ylo.denominator)), arb(fmpq(yhi.numerator, yhi.denominator))
            for r, mult in fmpz_poly(R).complex_roots():
                if r.imag.contains(0) and bool(r.real.upper() >= ya.lower()) and bool(r.real.lower() <= yb.upper()):
                    hits += mult
            ok["B6"] = hits == 1
        good = all(ok.values())
        bad += not good
        print("%s  %-18s M=%-4d deg %-3d a in (%s, %s)  P=%s  %s" % (
            "PASS" if good else "FAIL", cell, M, len(R) - 1, e["a_lo"], e["a_hi"], e["printed_U"],
            " ".join(k + ("" if v else "!") for k, v in ok.items())))
    n = len(doc["entries"])
    print("%d of %d brackets pass%s" % (n - bad, n, "" if use_flint else " (B6 skipped: python-flint not used)"))
    print("ALL PASS" if bad == 0 else "FAIL")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
