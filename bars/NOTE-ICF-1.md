# NOTE-ICF-1: annotation to BAR-ICF (seal d038d90400) after the prior-art gate (PRIOR-ART-ICF.md)

Written by the lane lead on the overall lead's instruction, after the seal and while the main run was in progress.
It changes no prediction, threshold, control or verdict rule of BAR-ICF (the sealed file is untouched); it only corrects
the bar's statement of what is new content and adds the k = 3 anchor citation.

1. k = 3 anchor. At order 3 the loop identity T(1 given 111) = 2^-rho_3 is IMPLIED by arXiv:1911.02113 Theorem 8
   (lab copy <TRAPDOOR>/src/arxiv-1911.02113.txt:483-496): the constraint a^3 >= 2(1-a)cd is active at the
   minimiser, so the bound equals -log2 a (gate re-run: minimum 0.5479934719401712, a = 0.6839707468;
   src/thm8_check_posthoc.py). So in BAR-ICF:
   - K3's clause "|T(1 given 111) - 2^-rho_3| < 1e-380" is a control implied by published work (as the bar already
     files it under controls);
   - P2 (a_3 is algebraic, with an explicit integer polynomial) is an exact evaluation of the Theorem 8 bound. The
     algebraic nature follows from Theorem 8's own constraint system; what the bar adds is the explicit polynomial and the
     400-digit value. Any write-up must cite Theorem 8 as the source of the order-3 bound and must not present the order-3
     identity as ours.
2. New content of this raid, per the gate (PARTIAL verdict on the tail identity): the identity at orders k >= 4 (banked
   certificates k = 4..12, observation), the order-3 = order-4 tie (P3, P3b), the statement and status of the limit
   C = -log2 q* (PROOF-ICF.md, conditional on the support hypothesis), the genericity tests (P4, N1 downward half, N2, N2b,
   N3), the order-2 closed form, and the order-13 forecast (P1). All "pending gate/referee" wording stays: no "new" or
   "first" claims.
3. No closed form or conjecture for the no-feedback capacity was found in print by the gate; the feedback closed form
   (Elishco-Permuter) is used here only as a structural guide, as scoped.
