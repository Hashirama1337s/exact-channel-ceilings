"""Referee seat: own channel tables, written from the channel definition (not from the lane's code).
Ising(p): y_t = x_t if x_t == x_{t-1}; else y_t = x_t w.p. 1-p, x_{t-1} w.p. p.  Window = tuple of k+2 inputs
(oldest first); it fixes the law of the k+1 outputs y_{t-k..t} (independent given inputs)."""
from fractions import Fraction as Fr
from itertools import product


def out_law(win, p=Fr(1, 2)):
    """dict: output tuple (len(win)-1) -> exact probability."""
    law = {(): Fr(1)}
    for i in range(1, len(win)):
        a, b = win[i - 1], win[i]
        new = {}
        for ys, pr in law.items():
            if a == b:
                opts = [(b, Fr(1))]
            else:
                opts = [(b, 1 - p), (a, p)]
            for y, py in opts:
                if py:
                    new[ys + (y,)] = new.get(ys + (y,), Fr(0)) + pr * py
        law = new
    return law


def all_windows(n):
    return list(product((0, 1), repeat=n))


def comp(t):
    return tuple(1 - v for v in t)


def s(t):
    return "".join(map(str, t))
