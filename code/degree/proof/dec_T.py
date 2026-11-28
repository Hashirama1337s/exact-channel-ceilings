"""dec_T.py (PROOF-D section 3): the order-1 dicode table as rational functions of r (x = 1, y = 2r, z = 2r^2) and e."""
import sympy as sp, itertools
e, r = sp.symbols('e r', positive=True)
X, Y, Z = 1, 2 * r, 2 * r ** 2
mu = {}
for w in itertools.product((0, 1), repeat=3):
    key = min(w, tuple(1 - t for t in w))
    mu[w] = {(0, 0, 0): X, (0, 0, 1): Y, (0, 1, 1): Y, (0, 1, 0): Z}[key]
law = lambda a, b: {b - a: 1 - e, 'E': e}
Q = {}
for w, m in mu.items():
    for o1, p1 in law(w[0], w[1]).items():
        for o2, p2 in law(w[1], w[2]).items():
            Q[(o1, o2)] = Q.get((o1, o2), 0) + m * p1 * p2
Qc = {}
for (q, o), v in Q.items():
    Qc[q] = Qc.get(q, 0) + v
for (q, o), v in sorted(Q.items(), key=str):
    print(f"T({o}|{q}) =", sp.factor(sp.simplify(v / Qc[q])))
print("masses: x : y : z = 1 : 2r : 2r^2, all positive for r > 0; total mass =", sp.factor(sum(mu.values())))
