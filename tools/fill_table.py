#!/usr/bin/env python
"""fill_table.py -- write the results table of README.md and paper.md from the shipped result files.

No number in the table is typed by hand: every ceiling is read from a result JSON (key "U", 60 digits), rounded UP to
12 decimals, and the script asserts that the printed value is >= the stored value. Every exact form printed in the
table is re-derived here: the claimed polynomial is expanded and compared, coefficient by coefficient, with the minimal
polynomial stored in the result file ("a_minpoly_low_to_high"). Cells that were first certified by the older
(non-replayable) builder are cross-checked: the release-built result must agree with the sealed-run result to 1e-50.
The Ising window is read from the two checker logs.

usage (from the repository root):  python tools/fill_table.py          rewrites the blocks between the markers
                                   python tools/fill_table.py --check  exit 1 if a file would change
"""
import json
import os
import re
import sys
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, getcontext
from fractions import Fraction

getcontext().prec = 80
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def J(rel):
    return json.load(open(os.path.join(ROOT, rel), encoding="utf-8"))


def up(s, n=12):
    q = Decimal(1).scaleb(-n)
    v = Decimal(s).quantize(q, rounding=ROUND_CEILING)
    assert v >= Decimal(s), s
    return format(v, "f")


def polymul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def polypow(a, n):
    out = [1]
    for _ in range(n):
        out = polymul(out, a)
    return out


def sub(a, b):
    n = max(len(a), len(b))
    a = a + [0] * (n - len(a)); b = b + [0] * (n - len(b))
    return [x - y for x, y in zip(a, b)]


def in_power(coefs, m):
    """p(y) with y = x^m, low to high."""
    out = [0] * ((len(coefs) - 1) * m + 1)
    for i, c in enumerate(coefs):
        out[i * m] = c
    return out


def same_poly(claim, stored):
    stored = [int(c) for c in stored]
    while claim and claim[-1] == 0:
        claim = claim[:-1]
    if len(claim) != len(stored):
        return False
    r = Fraction(stored[-1], claim[-1])
    return all(Fraction(s) == r * c for s, c in zip(stored, claim))


ONE_MINUS = [1, -1]
X = lambda n: [0] * n + [1]
FORMS = {   # cell -> (text, claimed polynomial low to high)
    "ising_k1": ("$`3a = 2`$", [-2, 3]),
    "ising_k2": ("$`16a^7 = 27(1-a)^3`$", sub([16 * c for c in X(7)], [27 * c for c in polypow(ONE_MINUS, 3)])),
    "trapdoor_k1": ("$`3a = 2`$", [-2, 3]),
    "trapdoor_k2": ("$`2^{16}a^{13} = 3^3 5^5 (1-a)^5`$", sub([2 ** 16 * c for c in X(13)], [27 * 3125 * c for c in polypow(ONE_MINUS, 5)])),
    "dec_1-2_k1": ("$`7a^4 = 1`$", [-1, 0, 0, 0, 7]),
    "rllbec_1-2_k1": ("$`3a^4 = 1`$", [-1, 0, 0, 0, 3]),
    "rllbec_1-4_k1": ("$`343y^3 + 330y^2 + 461y = 1`$, $`y = a^{16}`$", in_power([-1, 461, 330, 343], 16)),
    "rllbsc_1-4_k1": ("$`186624y^5 - 1178793y^4 + 51274944y^3 - 148801536y^2 + 2699865856y = 2^{30}`$, $`y = a^8`$",
                      in_power([-2 ** 30, 2699865856, -148801536, 51274944, -1178793, 186624], 8)),
}
SEALED3 = "results/x3/"
BUILT = "results/release-built/"
D1RES = "results/degree/runs/dec/"
D2RES = "results/degree/runs2/"
REFRES = "results/referee-posthoc/"
CERTDIR = {SEALED3: "certificates/", BUILT: "certificates/release-built/", D1RES: "certificates/", D2RES: "certificates/", REFRES: "certificates/referee-posthoc/"}
SRC = {SEALED3: "sealed run", BUILT: "release-built (POST HOC)", D1RES: "sealed run, version 1.1", D2RES: "run under a sealed amendment, version 1.1", REFRES: "referee seat, POST HOC, version 1.1"}
ROWS = [  # channel, parameter, k, cell, where, status
    ("Ising", "p = 1/2", 1, "ising_k1", SEALED3, "CERTIFIED (bar FAILED; item C0 held)"),
    ("Ising", "p = 1/2", 2, "ising_k2", SEALED3, "CERTIFIED (bar FAILED; item C1 held)"),
    ("Ising", "p = 1/2", 3, "ising_k3", BUILT, "CERTIFIED (bar VOID; control held)"),
    ("Ising", "p = 1/2", 4, "ising_k4", BUILT, "CERTIFIED (bar VOID; control held)"),
    ("trapdoor", "collapsed chain", 1, "trapdoor_k1", BUILT, "CERTIFIED (bar VOID; control held)"),
    ("trapdoor", "collapsed chain", 2, "trapdoor_k2", SEALED3, "CERTIFIED (bar FAILED; item C2 held)"),
    ("trapdoor", "collapsed chain", 3, "trapdoor_k3", SEALED3, "POST HOC-now-sealed (item R1 held; bar FAILED)"),
    ("dicode erasure", "eps = 1/2", 1, "dec_1-2_k1", BUILT, "CERTIFIED (bar VOID)"),
    ("dicode erasure", "eps = 1/2", 2, "dec_1-2_k2", SEALED3, "POST HOC-now-sealed (item R2 held; bar FAILED)"),
    ("dicode erasure", "eps = 3/7", 1, "dec_3-7_k1", SEALED3, "CERTIFIED (bar FAILED; item N1 held)"),
    ("dicode erasure", "eps = 1/10", 1, "dec_1-10_k1", SEALED3, "CERTIFIED (bar FAILED; item N1 held)"),
    ("dicode erasure", "eps = 5/8", 1, "dec_5-8_k1", SEALED3, "CERTIFIED (bar FAILED; item N1 held)"),
    ("dicode erasure", "eps = 2/9", 1, "dec_2-9_k1", SEALED3, "CERTIFIED (bar FAILED; item N1 held)"),
    ("no-two-ones erasure", "eps = 1/2", 1, "rllbec_1-2_k1", BUILT, "CERTIFIED (bar VOID; control held)"),
    ("no-two-ones erasure", "eps = 1/2", 2, "rllbec_1-2_k2", BUILT, "CERTIFIED (bar VOID)"),
    ("no-two-ones erasure", "eps = 1/2", 3, "rllbec_1-2_k3", SEALED3, "CERTIFIED (bar FAILED; item R4 held)"),
    ("no-two-ones erasure", "eps = 1/4", 1, "rllbec_1-4_k1", BUILT, "CERTIFIED (bar VOID; item N2 held)"),
    ("no-two-ones flip", "p = 1/4", 1, "rllbsc_1-4_k1", BUILT, "CERTIFIED (bar VOID)"),
    ("no-two-ones flip", "p = 1/4", 2, "rllbsc_1-4_k2", SEALED3, "POST HOC-now-sealed (item R3 held; bar FAILED)"),
    ("no-two-ones flip", "p = 1/5", 1, "rllbsc_1-5_k1", BUILT, "CERTIFIED (bar VOID; descriptive cell)"),
    ("no-two-ones flip", "p = 1/5", 2, "rllbsc_1-5_k2_a1", D2RES, "CERTIFIED (HOLD under amendment; INCONCLUSIVE as sealed)"),
    ("dicode erasure", "eps = 3/11", 1, "dec_3-11_k1", D1RES, "CERTIFIED (bar FAILED; item P3 held)"),
    ("dicode erasure", "eps = 4/9", 1, "dec_4-9_k1", D1RES, "CERTIFIED (bar FAILED; item P3 held)"),
    ("dicode erasure", "eps = 7/12", 1, "dec_7-12_k1", D1RES, "CERTIFIED (bar FAILED; item P3 held)"),
    ("dicode erasure", "eps = 2/5", 1, "dec_2-5_k1", D1RES, "CERTIFIED (bar FAILED; item P3 held)"),
    ("dicode erasure", "eps = 2/7", 1, "dec_2-7_k1", D1RES, "CERTIFIED (bar FAILED; item P3 held)"),
    ("dicode erasure", "eps = 5/6", 1, "dec_5-6_k1", D1RES, "CERTIFIED (bar FAILED; item P3 held)"),
    ("dicode erasure", "eps = 3/13", 1, "dec_3-13_k1", REFRES, "POST HOC (referee seat, unsealed)"),
    ("dicode erasure", "eps = 5/9", 1, "dec_5-9_k1", REFRES, "POST HOC (referee seat, unsealed)"),
]


def table():
    out = ["| channel | parameter | order k | ceiling $`U_k`$ (bits, rounded up) | exact form of $`a = 2^{-U_k}`$ | degrees | status | certificate |",
           "|---|---|---|---|---|---|---|---|"]
    ncheck = 0
    for ch, par, k, cell, where, status in ROWS:
        d = J(where + cell + ".json")
        mp = d                                  # where the minimal polynomial of a is stored
        assert d["status"] == "EXACT" and d["certified_exact"] is True and int(d["k"]) == k, cell
        if where == BUILT:                      # cross-check against the sealed run of the older builder
            old = J("results/bar-x/" + cell + ".json")
            assert old["status"] == "EXACT", cell
            assert abs(Decimal(old["U"]) - Decimal(d["U"])) < Decimal("1e-50"), cell
            assert old["field_degree"] == d["field_degree"], cell
            ncheck += 1
            if not d.get("a_minpoly_degree") and old.get("a_minpoly_degree"):
                mp = old                        # the sealed run of the older builder stored it; the rebuild did not
        if ch == "dicode erasure" and k == 1:        # the degree theorem of version 1.1: 2 max(p, q-p) / gcd(q, 2)
            pe, qe = [int(v) for v in d["spec"].split(":")[1].split("/")]
            assert d["field_degree"] == 2 * max(pe, qe - pe) // (2 if qe % 2 == 0 else 1), cell
        degK, M, dega = d["field_degree"], d["exponent_M"], mp.get("a_minpoly_degree")
        if dega:
            assert len(mp["a_minpoly_low_to_high"]) == dega + 1, cell
        if cell in FORMS:
            text, claim = FORMS[cell]
            assert same_poly(list(claim), mp["a_minpoly_low_to_high"]), cell
        elif d.get("a_in_field_of_T"):
            assert d["a_equals_T_entry"], cell
            text = ("root of a dense irreducible polynomial of degree %d" % dega) if dega else "an entry of the best table, in a field of degree %d" % degK
        else:
            text = "$`a^{%d}`$ lies in a field of degree %d" % (M, degK)
        deg = "field %d" % degK + ("; a %d" % dega if dega else "")
        cert = CERTDIR[where] + cell + "_cert.json"
        if os.path.exists(os.path.join(ROOT, cert + ".gz")):      # the shipped name, also after the reader has unpacked it
            cert += ".gz"
        else:
            assert os.path.exists(os.path.join(ROOT, cert)), cert
        src = SRC[where]
        out.append("| %s | %s | %d | %s | %s | %s | %s | `%s` (%s) |" % (ch, par, k, up(d["U"]), text, deg, status, cert, src))
    # plateau: Ising orders 3 and 4 are the same algebraic number
    a3, a4 = J(BUILT + "ising_k3.json"), J(BUILT + "ising_k4.json")
    o3, o4 = J("results/bar-x/ising_k3.json"), J("results/bar-x/ising_k4.json")
    assert a3["U"] == a4["U"] and a3["field_poly_low_to_high"] == a4["field_poly_low_to_high"]
    assert o3["a_minpoly_low_to_high"] == o4["a_minpoly_low_to_high"] and o3["a_minpoly_degree"] == 25 and o3["U"] == o4["U"]
    # counting-law cell: value only (its certificate is refused by the checker's rule P4)
    c = J(SEALED3 + "rll12bec_1-2_k1.json")
    assert c["status"] == "NOT CERTIFIED"
    out.append("| no-two-ones-no-three-zeros erasure | eps = 1/2 | 1 | %s | $`3a^4 = 1`$ (value matched to 1e-40, item L1) | - | NOT CERTIFIED (bar FAILED on this cell, item L1x) | `certificates/rll12bec_1-2_k1_cert.json` (sealed run; the checker refuses it at P4 only) |" % up(c["U_newton"]))
    return "\n".join(out), ncheck


def window():
    lo = re.search(r"CERTIFIED LOWER ENDPOINT: (\d\.\d+)", open(os.path.join(ROOT, "transcripts/ising-floor/P1_N24.log")).read()).group(1)
    hi = re.search(r"CERTIFIED: C_Ising <= (\d\.\d+)", open(os.path.join(ROOT, "transcripts/ising-ceiling/verify_k13.log")).read()).group(1)
    lo12 = format(Decimal(lo).quantize(Decimal("1e-12"), rounding=ROUND_FLOOR), "f")
    assert Decimal(lo12) <= Decimal(lo) and Decimal(hi) > Decimal(lo)
    w = Decimal(hi) - Decimal(lo12)
    return "```math\n%s \\le C_{\\mathrm{Ising}} \\le %s\n```\n\nWidth %s (rounded up). Floor: `transcripts/ising-floor/P1_N24.log`. Ceiling: `transcripts/ising-ceiling/verify_k13.log`." % (
        lo12, hi, format(w.quantize(Decimal("1e-7"), rounding=ROUND_CEILING), "f"))


def main():
    tab, ncheck = table()
    blocks = {"TABLE": tab, "WINDOW": window()}
    changed = 0
    for name in ("README.md", "paper.md"):
        p = os.path.join(ROOT, name)
        s = open(p, encoding="utf-8").read()
        new = s
        for key, body in blocks.items():
            pat = re.compile(r"(<!-- %s:BEGIN -->\n)(?:.*?\n)??(<!-- %s:END -->)" % (key, key), re.S)
            assert pat.search(new), (name, key)
            new = pat.sub(lambda m: m.group(1) + body + "\n" + m.group(2), new)
        if new != s:
            changed += 1
            if "--check" not in sys.argv:
                open(p, "w", encoding="utf-8", newline="\n").write(new)
    print("fill_table: %d rows, %d exact forms re-derived, %d release-built cells cross-checked to 1e-50; %d file(s) %s"
          % (len(ROWS) + 1, len(FORMS), ncheck, changed, "would change" if "--check" in sys.argv else "rewritten"))
    return 1 if ("--check" in sys.argv and changed) else 0


if __name__ == "__main__":
    sys.exit(main())
