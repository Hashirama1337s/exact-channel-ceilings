"""Referee seat: order-2 ceiling from scratch, as a PROOF by weak duality (no strong duality, no certificate):
 (i) dual side: for T = (a, b) with b = p(1-p) and a the root of the cycle equation, every simple cycle of the de Bruijn
     graph on 3-windows has mean reward <= -log2 a  (interval arithmetic, all simple cycles enumerated);
 (ii) primal side: the law nu on {0000, 1111} (mass m each) + {0011, 0110, 1100, 1001} (mass c each) is shift-invariant,
     its output conditional law is exactly T (exact rational identities in a), so F_2(nu) = <g_T, nu> = -log2 a.
Cycle equation for Ising(p), derived by hand (see report):  a^(4-2p(1-p)) = (1-a)^e (1-b)^e b^(2p(1-p)) * 2^(-2 h2(p)),
 e = 2p + 2(1-p)^2 = 2(1-p) + 2p^2.   p = 1/2: 16 a^7 = 27 (1-a)^3.   p = 3/10: a^179 (3/10)^9 (7/10)^49 = ((79/100)(1-a))^79.
Usage: ref_order2.py <p>"""
import sys
from fractions import Fraction as Fr
import mpmath as mp
from mpmath import iv
sys.dont_write_bytecode = True
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import refchan as RC

p = Fr(sys.argv[1]); mp.mp.dps = 60; iv.dps = 60
if p == Fr(1, 2):
    f = lambda a: 16 * a ** 7 - 27 * (1 - a) ** 3
    desc = "16 a^7 - 27 (1-a)^3"
elif p == Fr(3, 10):
    f = lambda a: a ** 179 * mp.mpf(3) ** 9 * mp.mpf(7) ** 49 / mp.mpf(10) ** 58 - (mp.mpf(79) / 100 * (1 - a)) ** 79
    desc = "a^179 (3/10)^9 (7/10)^49 - ((79/100)(1-a))^79"
else:
    raise SystemExit("p not coded")
a = mp.findroot(f, mp.mpf("0.66"))
print("p =", p, " polynomial:", desc)
print("root a_2 =", mp.nstr(a, 40), " U_2 = -log2 a =", mp.nstr(-mp.log(a, 2), 40))
lo, hi = a - mp.mpf(10) ** -50, a + mp.mpf(10) ** -50
assert f(lo) < 0 < f(hi), "bracket"
A = iv.mpf([lo, hi]); b = Fr(p * (1 - p)); B = iv.mpf(b.numerator) / b.denominator
T0 = {(0, 0): A, (0, 1): B, (1, 0): 1 - B, (1, 1): 1 - A}        # T(0 | q)
P = iv.mpf(p.numerator) / p.denominator
h2 = -(P * iv.log(P) + (1 - P) * iv.log(1 - P)) / iv.log(2)
rho = -iv.log(A) / iv.log(2)


def g(w):
    sres = iv.mpf(0)
    for ys, pr in RC.out_law(w, p).items():
        t = T0[ys[:2]]; t = t if ys[2] == 0 else 1 - t
        sres -= iv.mpf(pr.numerator) / pr.denominator * iv.log(t) / iv.log(2)
    return sres - (h2 if w[-1] != w[-2] else 0)


# all simple cycles of the de Bruijn graph on 3-windows (nodes), edges = 4-windows
nodes = RC.all_windows(3); cycles = []


def dfs(start, path):
    for bit in (0, 1):
        nxt = path[-1][1:] + (bit,)
        if nxt == start:
            cycles.append(path[:])
        elif nxt > start and nxt not in path:
            dfs(start, path + [nxt])


for n0 in nodes:
    dfs(n0, [n0])
print("simple cycles:", len(cycles))
worst = None; tight = []
for c in cycles:
    edges = [c[i] + (c[(i + 1) % len(c)][-1],) for i in range(len(c))]
    tot = sum((g(e) for e in edges), iv.mpf(0)) / len(edges) - rho
    lab = "".join(str(n[0]) for n in c)
    if tot.b > -mp.mpf(10) ** -40:
        tight.append((lab, mp.nstr(tot.a, 5), mp.nstr(tot.b, 5)))
    else:
        if worst is None or tot.b > worst[1]:
            worst = (lab, tot.b)
print("cycles with mean - rho not certified < -1e-40 (must be exactly the loops and 0011):", tight)
print("largest certified-negative cycle: input cycle", worst[0], " mean - rho <=", mp.nstr(worst[1], 12))
# primal side, exact in a:  m (1-a) = c (a - p(1-p)... ) solved from the conditional law
aq = mp.mpf(a)
W = {(0, 0, 0, 0): "m", (1, 1, 1, 1): "m", (0, 0, 1, 1): "c", (0, 1, 1, 0): "c", (1, 1, 0, 0): "c", (1, 0, 0, 1): "c"}
Q = {}
for w, kind in W.items():
    for ys, pr in RC.out_law(w, p).items():
        Q.setdefault(ys, {"m": Fr(0), "c": Fr(0)})[kind] += pr
q010, q011 = Q.get((0, 1, 0)), Q.get((0, 1, 1))
print("Q(010) =", q010, " Q(011) =", q011, " -> T(0|01) = Q(010)/(Q(010)+Q(011)) =", q010["c"] / (q010["c"] + q011["c"]), "(needs m-part zero:", q010["m"], q011["m"], ")")
q000, q001 = Q[(0, 0, 0)], Q[(0, 0, 1)]
print("Q(000) =", q000, " Q(001) =", q001)
# a = (q000)/(q000+q001) with masses m, c:  solve for m/c, then normalise 2m + 4c = 1
num_m, num_c = q000["m"], q000["c"]; den_m, den_c = num_m + q001["m"], num_c + q001["c"]
r = (aq * float(den_c) - float(num_c)) / (float(num_m) - aq * float(den_m))      # m / c
c = 1 / (2 * r + 4); m = r * c
print("m/c =", mp.nstr(r, 20), " m =", mp.nstr(m, 20), " c =", mp.nstr(c, 20), " (both > 0:", bool(m > 0 and c > 0), ")")
