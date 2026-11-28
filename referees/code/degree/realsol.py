"""referee-6: for every posthoc q_*.json, count 'positive' candidates; for every REAL solution in the msolve output
(no positivity filter) evaluate a = (prod y^E / rhs)^(1/g) from the a-equation and check each tie equation residual."""
import json, glob, re, ast, os
import mpmath as mp
mp.mp.dps = 60
D = "<LAB>/degree/"
SYS = {}
for f in glob.glob(D + "runs/sys/*.json") + glob.glob(D + "runs2/sys_*.json"):
    S = json.load(open(f))
    import hashlib
    SYS[hashlib.sha256(open(f, "rb").read()).hexdigest()] = (f, S)
for qf in sorted(glob.glob(D + "posthoc/q_*.json")):
    q = json.load(open(qf))
    f, S = SYS.get(q["system_sha256"], (None, None))
    line = f"{os.path.basename(qf):28s} deg_w={q['deg_w']:3d} irr={q['w_irreducible']} nreal={q['n_real_solutions']} npos={len(q['positive_real_solutions'])}"
    if S is None:
        print(line, "SYSTEM FILE NOT FOUND BY HASH"); continue
    n = len(S["forms"]); J = S["J"]
    txt = open(qf.replace(".json", ".msout")).read().strip().rstrip(":")
    txt = re.sub(r"(-?\d+) / 2\^(\d+)", r"(\1, \2)", txt)
    data = ast.literal_eval(txt)
    param, reals = (data, data[2] if len(data) > 2 else None) if data[0] == 0 else (data[0], data[1])
    varnames = param[1][3]
    real_list = reals[1] if reals else []
    ae = S["a_equation"]; anum, aden = (int(v) for v in ae["rhs"].split("/"))
    outs = []
    for sol in real_list:
        def val(b):
            if isinstance(b[0], (list, tuple)):
                return (mp.mpf(b[0][0]) / mp.mpf(2) ** b[0][1] + mp.mpf(b[1][0]) / mp.mpf(2) ** b[1][1]) / 2
            return (mp.mpf(b[0]) + mp.mpf(b[1])) / 2
        mid = {v: val(b) for v, b in zip(varnames, sol)}
        yv = [mid[f"y{i}"] for i in range(n)]
        nneg = sum(1 for v in yv if v < 0)
        res = 0
        for e in S["equations"]:
            num, den = (int(v) for v in e["rhs"].split("/"))
            pr = mp.mpf(1)
            for i, ex in e["E"].items():
                pr *= yv[int(i)] ** ex
            res = max(res, abs(pr * den / num - 1))
        pr = mp.mpf(1)
        for i, ex in ae["E"].items():
            pr *= yv[int(i)] ** ex
        ag = pr * aden / anum
        U = mp.nstr(-mp.log(ag, 2) / ae["s"], 25) if ag > 0 else f"a^g<0 ({mp.nstr(ag, 8)})"
        outs.append(f"[negforms={nneg} res={mp.nstr(res, 3)} U={U}]")
    print(line, "sys=" + os.path.basename(f), "g=", S["g"], " ".join(outs))
