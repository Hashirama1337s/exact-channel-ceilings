"""dec_sym.py (PROOF-D section 3, exact symbolic check, own model of the dicode erasure channel at order 1).
Channel: x_t in {0,1}; output erased with probability e, else x_t - x_(t-1) in {-1,0,1}. Order 1: context q = previous
output. Symmetric stationary laws on triples (w0,w1,w2): x = mu(000) = mu(111), y = mu(001) = mu(110) = mu(011) =
mu(100), z = mu(010) = mu(101) (stationarity forces mu(001) = mu(100)).
For a direction v the tie form is  dF(v) = - sum_(q,o) Q_v(q,o) log T(o|q) + sum_r D_v(r) log r,  T = Q(q,o)/Q(q).
Claim checked for symbolic e (theta = 2e - 1): on the zero-mass directions the two tie equations span the same space as
   t1:  log x + log z - 2 log y + log 2 = 0                              (2 x z = y^2)
   t2:  -theta (log(x+y) - log(y+z)) + (1-theta)/2 (log z - log x) - (1+theta)/2 log 2 = 0,
        i.e. ((x+y)/(y+z))^(-theta) (z/x)^((1-theta)/2) = 2^((1+theta)/2); with y^2 = 2xz and r = y/(2x) this is
        r (1+r)^theta = (1+2r)^theta.
Every log is expanded on the basis {log x, log y, log z, log(x+y), log(y+z), log(x+2y+z), log 2, log e, log(1-e)}."""
import sympy as sp, itertools
e = sp.symbols('e', positive=True)
X, Y, Z = sp.symbols('x y z', positive=True)
mu = {}
for w in itertools.product((0, 1), repeat=3):
    f = tuple(1 - t for t in w)
    key = min(w, f)
    mu[w] = {(0, 0, 0): X, (0, 0, 1): Y, (0, 1, 1): Y, (0, 1, 0): Z}[key]
def law(a, b):                       # output law given (x_(t-1), x_t): dict output -> prob ; outputs -1,0,1,'E'
    return {b - a: 1 - e, 'E': e}
Q = {}                               # joint law of (previous output, output)
for w, m in mu.items():
    for o1, p1 in law(w[0], w[1]).items():
        for o2, p2 in law(w[1], w[2]).items():
            Q[(o1, o2)] = Q.get((o1, o2), 0) + m * p1 * p2
Qc = {}
for (q, o), v in Q.items():
    Qc[q] = Qc.get(q, 0) + v
mass = sum(mu.values())
# objective F = H(Y_t | Y_(t-1)) - H(Y_t | x_(t-1), x_t) * mass  (per unit mass the second term is the binary entropy)
F = -sum(v * sp.log(v / Qc[q]) for (q, o), v in Q.items()) + mass * (e * sp.log(e) + (1 - e) * sp.log(1 - e))
grad = [sp.diff(F, t) for t in (X, Y, Z)]
gm = [sp.diff(mass, t) for t in (X, Y, Z)]            # (2, 4, 2)
# zero-mass directions v1 = (1, 0, -1), v2 = (2, -1, 0)
ties = [grad[0] - grad[2], 2 * grad[0] - grad[1]]
basis = [sp.log(X), sp.log(Y), sp.log(Z), sp.log(X + Y), sp.log(Y + Z), sp.log(X + 2 * Y + Z), sp.log(2), sp.log(e), sp.log(1 - e)]
syms = sp.symbols('L0:9')
def vec(expr):
    ex = sp.expand_log(sp.expand(sp.logcombine(sp.expand(expr), force=True) if False else expr), force=True)
    # factor every log argument into the basis by hand: substitute and expand
    ex = sp.expand(ex)
    ex = ex.replace(lambda t: isinstance(t, sp.log), lambda t: sp.expand_log(sp.log(sp.factor(t.args[0])), force=True))
    ex = sp.expand(ex)
    for b, s in zip(basis, syms):
        ex = ex.subs(b, s)
    ex = sp.expand(ex)
    P = sp.Poly(ex, *syms)
    assert P.total_degree() <= 1, P
    const = P.coeff_monomial(1)
    assert sp.simplify(const) == 0, ("non-log remainder", const)
    return [sp.simplify(P.coeff_monomial(s)) for s in syms]
T = [vec(t) for t in ties]
th = 2 * e - 1
t1 = [1, -2, 1, 0, 0, 0, 1, 0, 0]
t2 = [-(1 - th) / 2, 0, (1 - th) / 2, -th, th, 0, -(1 + th) / 2, 0, 0]
print("tie vectors:"); [print("  ", v) for v in T]
M = sp.Matrix(T + [t1, t2])
r_all = M.rank(simplify=True); r_t = sp.Matrix(T).rank(simplify=True); r_c = sp.Matrix([t1, t2]).rank(simplify=True)
print("rank(ties) =", r_t, " rank(claim) =", r_c, " rank(all four) =", r_all)
# explicit combination: ties = C * [t1; t2]
C = sp.Matrix(2, 2, sp.symbols('c0:4'))
sol = sp.solve(list(sp.Matrix(T) - C * sp.Matrix([t1, t2])), list(C), dict=True)
print("ties = C [t1; t2] with C =", sol, " det C =", sp.factor(sp.Matrix(2, 2, [sol[0][c] for c in C]).det()) if sol else None)
print("SYMBOLIC CHECK", "PASS" if (r_t == 2 and r_c == 2 and r_all == 2 and sol) else "FAIL")
