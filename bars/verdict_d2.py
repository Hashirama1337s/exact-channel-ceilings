"""verdict_d2.py (BAR-D2 scorer). usage: verdict_d2.py RUNS2_DIR [out.json]
Per target: N = primary count (msolve 'one', three primes agree; 'inv' must agree if it finished); certification by
xexact3 capped at dmax = N, replay by replay_x3.  HOLD: EXACT, replay PASS, certificate tight set = the float tight set
used for the prediction, field degree = N.  DROP: same but field degree < N.  VOID: certificate tight set differs.
INCONCLUSIVE: N missing or > 128, or no EXACT certificate within the caps.  Null (NULL-A system count N'): teeth only if
N' is conclusive and N' != N; then REFUTED iff the certified degree != N'."""
import sys, json
TARGETS = [("A", "rllbsc_1-5_k2"), ("B", "ising_k5")]


def jl(p):
    try:
        return json.load(open(p))
    except Exception:
        return None


def main():
    runs = sys.argv[1]; outp = sys.argv[2] if len(sys.argv) > 2 else f"{runs}/verdict_d2.json"
    V = {}
    for name, tag in TARGETS:
        st = jl(f"{runs}/struct_{tag}.json"); tf = jl(f"{runs}/tight_{tag}.json")
        row = {"tag": tag}
        if st is None or tf is None:
            row["outcome"] = "INCONCLUSIVE"; row["why"] = "no structure file"; V[name] = row; print(name, tag, row["outcome"], row["why"]); continue
        prim = st["primary"]
        a = jl(f"{runs}/cnt_{prim}_one.json"); b = jl(f"{runs}/cnt_{prim}_inv.json")
        N = None
        if a and a["status"] == "OK" and not (b and b["status"] == "OK" and b["count"] != a["count"]):
            N = a["count"]
        row.update(primary=prim, N=N, J=st["J"], eq_degrees=st["eq_degrees"], g=st["g"],
                   orbits=[q.get("orbit_degrees") for q in a["per_prime"]] if a else None,
                   inv_agrees=(b["count"] == a["count"]) if (a and b and b["status"] == "OK" and a["status"] == "OK") else None)
        n = jl(f"{runs}/cnt_{tag}_null_one.json")
        Nn = n["count"] if n and n["status"] == "OK" else None
        row["N_null"] = Nn; row["null_has_teeth"] = (N is not None and Nn is not None and Nn != N)
        res = jl(f"{runs}/{tag}.json"); rep = jl(f"{runs}/replay_{tag}.json")
        if N is None or N > 128:
            row["outcome"] = "INCONCLUSIVE"; row["why"] = "no conclusive count" if N is None else "count above the certification cap 128"
        elif res is None or res.get("status") != "EXACT" or rep is None or not rep.get("PASS"):
            row["outcome"] = "INCONCLUSIVE"; row["why"] = f"no EXACT certificate with replay PASS (status {None if res is None else res.get('status')})"
        elif sorted(res.get("tight_pairs", [])) != sorted(tf["tight"]):
            row["outcome"] = "VOID"; row["why"] = "certificate tight set differs from the float tight set used"
        else:
            d = res["field_degree"]; row["deg_K"] = d; row["U"] = res.get("U", "")[:45]; row["a_minpoly_degree"] = res.get("a_minpoly_degree")
            row["outcome"] = "HOLD" if d == N else ("DROP" if d < N else "VIOLATION")
            row["null"] = "N/A (no teeth: N' = N or N' unknown)" if not row["null_has_teeth"] else ("REFUTED" if d != Nn else "NOT REFUTED")
            row["why"] = f"certified field degree {d} against prediction {N}"
        V[name] = row
        print(f"{name} {tag}: {row['outcome']}  N={N} N_null={Nn} {row.get('why')} null={row.get('null')} orbits={row.get('orbits')}")
    V["bar"] = V["A"]["outcome"] if V["A"]["outcome"] in ("HOLD", "INCONCLUSIVE", "VOID") else "FAILED"
    print("BAR-D2 overall (target A):", V["bar"], "| target B:", V["B"]["outcome"])
    json.dump(V, open(outp, "w"), indent=1)


if __name__ == "__main__":
    main()
