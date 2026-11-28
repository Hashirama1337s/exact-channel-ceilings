"""cert_ising_lb.py LAWFILE N [--nb NB] [--chunk ELEMS]
Certified lower endpoint of the Birch floor L_N for the binary Ising channel and the stationary input automaton in
LAWFILE (trapdoor law formats, see ising_rows.py):
    L_N = sum_q pi_q (H(Y^N | Q_0 = q) - H(Y^{N-1} | Q_0 = q)) - Pr(X_t != X_{t-1}),
printed as floor_14(L~_N - E) with E from ERROR-LEMMA-ISING.md.

The numerical kernel is NOT re-implemented: float_rows, run_kernel (backward recursion, proven log2_rig, halving-tree
sums), err_bound and LAMBDA are imported unchanged from the refereed trapdoor kernel
TRAPDOOR/release/RELEASE-V1/code/floor/cert_backward2.py (REFEREE-LB4.md). Only the rows (ising_rows.py), the hidden
state count M = nq, the exact stationary law and the noise term Pr(X_t != X_{t-1}) are Ising-specific.
Assumption A1 (as ERROR-LEMMA2.md): numpy +, -, *, / on float64 arrays are correctly rounded binary64 operations,
frexp exact; Fraction -> float correctly rounded; python-flint fmpq / fmpq_mat exact."""
import sys, time, math
from fractions import Fraction as F
import numpy as np
import os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
pass
import cert_backward2 as K2                     # refereed kernel (read-only import)
from flint import fmpq
from ising_rows import load_input, build_rows_ising, exact_pi_ising, sha256_file

KERNEL_PATH = os.path.join(HERE, 'cert_backward2.py')


def certify_ising(path, N, nb=None, log=print, chunk=1 << 18):
    t0 = time.time()
    inp = load_input(path)
    M = inp.nq
    R, sw_w = build_rows_ising(inp)
    pi, pxs = exact_pi_ising(inp, R, sw_w)
    t_pi = time.time() - t0
    if nb is None:
        nb = min(N, 18 if M <= 256 else 17 if M <= 512 else 16)
    nb = min(nb, N)
    rows, amin = K2.float_rows(R, M)            # asserts <= 2 nonzeros per (y, row)
    # A-priori range (ERROR-LEMMA-ISING.md Sec. 4): positive computed values >= amin^N / 2 > 2^-1000; all values < 2
    assert F(amin) ** N / 2 > F(1, 2 ** 1000), 'a-priori underflow bound fails'
    epsN = (1 + K2.U) ** (3 * N) - 1
    assert 1 + epsN < 2
    assert (1 + epsN) * (1 + K2.U) < 2           # length-(N-1) values also < 2 (ERROR-LEMMA-ISING.md Sec. 4)
    SN, Sm, stats = K2.run_kernel(rows, M, N, nb, log, chunk)
    assert not stats['nan']
    assert np.isfinite(SN).all() and np.isfinite(Sm).all()
    L = fmpq(0)
    for h in range(M):
        if pi[h] == 0:
            continue
        a = fmpq(*float(-SN[h]).as_integer_ratio())
        b = fmpq(*float(-Sm[h]).as_integer_ratio())
        L += pi[h] * (a - b)
    L -= pxs
    Lf = F(int(L.p), int(L.q))
    epsm = (1 + epsN) * (1 + K2.U) - 1
    E = K2.err_bound(N, N, epsN, K2.LAMBDA) + K2.err_bound(N, N - 1, epsm, K2.LAMBDA)
    return dict(label=inp.label, M=M, N=N, nb=nb, Lcomp=Lf, E=E, lower=Lf - E, pxs=F(int(pxs.p), int(pxs.q)),
                stats=stats, amin=amin, time=time.time() - t0, t_pi=t_pi)


if __name__ == '__main__':
    args = sys.argv[1:]
    nb = None
    chunk = 1 << 18
    if '--nb' in args:
        i = args.index('--nb'); nb = int(args[i + 1]); del args[i:i + 2]
    if '--chunk' in args:
        i = args.index('--chunk'); chunk = int(args[i + 1]); del args[i:i + 2]
    path, N = args[0], int(args[1])
    info = certify_ising(path, N, nb, log=lambda s: print(s, flush=True), chunk=chunk)
    print('channel: binary Ising (y = x if x = previous x, else fair coin)')
    print('input sha256 =', sha256_file(path))
    print('kernel cert_backward2.py sha256 =', sha256_file(KERNEL_PATH))
    print('rows ising_rows.py sha256 =', sha256_file(os.path.join(HERE, 'ising_rows.py')))
    print('input %s hidden states M=%d N=%d nb=%d  (proven log2 routine: LAMBDA = %.4e = 2^%.2f)' % (
        info['label'], info['M'], N, info['nb'], float(K2.LAMBDA), math.log2(float(K2.LAMBDA))))
    print('Pr(X_t != X_{t-1}) exact ~', float(info['pxs']))
    print('a-priori: smallest positive float coefficient %.6e, amin^N/2 = %.3e > 2^-1000' % (
        info['amin'], float(F(info['amin']) ** N / 2)))
    print('observed (diagnostic): min positive beta-tilde = %.3e  max beta-tilde = %.17g' % (
        info['stats']['minpos'], info['stats']['maxb']))
    print('L_N computed (exact combination of float entropies) = ' + K2.floor_dec(info['Lcomp'], 16) + ' (rounded down)')
    print('rigorous error bound E = %.3e' % float(info['E']))
    print('CERTIFIED LOWER ENDPOINT:', K2.floor_dec(info['lower'], 14))
    print('time pi %.1fs total %.1fs' % (info['t_pi'], info['time']))
