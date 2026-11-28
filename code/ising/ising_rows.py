"""ising_rows.py: exact (rational) transition rows of the Birch hidden chain for the binary Ising channel, in the format
consumed by the trapdoor backward kernel (TRAPDOOR/release/RELEASE-V1/code/floor/cert_backward2.py: float_rows, run_kernel).

Channel (Berger-Bonomi; 1911.02113 Sec. V-B): channel state s_{t-1} = x_{t-1}; y_t = x_t if x_t = x_{t-1}, otherwise
y_t is a fair coin (y_t = x_t or x_{t-1} with probability 1/2 each); s_t = x_t.
Input: finite automaton (state q, Pr(X = 1 | q) = p1[q] rational, q' = nxt[x][q]) whose state determines the last input
last[q]. Hidden state of the Birch bound: H_t = q_t (the channel state x_t = last[q_t] is a function of q_t), so the
hidden chain has M = nq states (the trapdoor's hidden state is (q, ball), M = 2 nq).

Rows. R[y] = list of (q, j, prob) with prob = Pr(Y = y, Q' = j | Q = q) > 0 (Fractions). For q with v = last[q],
p_rep = Pr(X = v | q), p_sw = Pr(X = 1 - v | q):
   y = v     : (q, nxt[v][q], p_rep)  and  (q, nxt[1-v][q], p_sw / 2)     (at most two nonzeros)
   y = 1 - v : (q, nxt[1-v][q], p_sw / 2)                                  (at most one nonzero)
Zero probabilities are omitted. sw_w[q] = p_sw = Pr(X_t != X_{t-1} | Q_{t-1} = q) = H(Y_t | X_t, X_{t-1}, Q_{t-1} = q)
in bits (F1: given the inputs the output is either determined or a fair coin).
Input files: the trapdoor formats (trapcommon.load_input): an order-K Markov theta file (K-bit contexts, oldest bit
most significant, so the last input is the LOWEST bit; requires K >= 1) or a run-length automaton file '# auto A B C'
(state (v, a, r1, r2), last input v)."""
import sys
from fractions import Fraction as F
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from trapcommon import load_input, exact_pi, sha256_file  # noqa: F401  (read-only reuse of the refereed loader / exact solve)


def last_inputs(inp):
    if hasattr(inp, 'states'):                    # run-length automaton: state (v, a, r1, r2)
        return [st[0] for st in inp.states]
    K = inp.label
    assert K.startswith('K='), inp.label
    assert int(K[2:]) >= 1, 'order-0 input: the automaton state must contain the last input'
    return [c & 1 for c in range(inp.nq)]       # Markov context c: last input = lowest bit


def build_rows_ising(inp):
    nq = inp.nq
    last = last_inputs(inp)
    # the update must keep "last input" consistent: last[nxt[x][q]] == x
    for q in range(nq):
        for x in (0, 1):
            assert last[inp.nxt[x][q]] == x, 'automaton state does not record the last input'
    R = {0: [], 1: []}
    sw_w = [F(0)] * nq
    for q in range(nq):
        v = last[q]
        p1 = F(inp.p1[q])
        assert 0 <= p1 <= 1
        p_rep = p1 if v == 1 else 1 - p1
        p_sw = 1 - p_rep
        sw_w[q] = p_sw
        if p_rep > 0:
            R[v].append((q, inp.nxt[v][q], p_rep))
        if p_sw > 0:
            for y in (0, 1):
                R[y].append((q, inp.nxt[1 - v][q], p_sw / 2))
    # exact checks: every row of A_0 + A_1 sums to 1; at most two nonzeros per (y, q); all entries > 0
    tot = [F(0)] * nq
    cnt = {(y, q): 0 for y in (0, 1) for q in range(nq)}
    for y in (0, 1):
        for q, j, p in R[y]:
            assert p > 0
            tot[q] += p
            cnt[(y, q)] += 1
    assert all(t == 1 for t in tot), 'rows not stochastic'
    assert max(cnt.values()) <= 2
    return R, sw_w


def exact_pi_ising(inp, R, sw_w):
    """exact stationary law of the hidden chain (fmpq_mat solve, checked pi P = pi exactly) and pxs = Pr(X_t != X_{t-1})."""
    return exact_pi(None, R, sw_w, M=inp.nq)
