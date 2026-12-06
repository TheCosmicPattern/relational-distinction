#!/usr/bin/env python3
"""Field complement closure (sections 5.3 and 8.1): conjugation on t = x^2, and what the Hankel
form's signature counts.  Needs mpmath (40-digit floating arithmetic; the counts are integers with wide margins).

On t = x^2 the carrier-relative involution is complex conjugation, t -> conj(t): an involution whose fixed set is the
real axis.  A real atom is a fixed point; a conjugate pair {t, conj(t)} is an orbit of size 2 off the axis.  For a
conjugation-closed atomic measure the Hankel form of its moments has negative index

    n_- = (number of nonreal conjugate pairs) + (number of real atoms of negative weight),

each pair contributing one positive and one negative direction (Theorem N of the manuscript).  So n_- = 0 exactly
when every atom is real with positive weight -- which, with weights equal to the atoms themselves as on the chain of
section 5, means every atom is a positive real: the critical line.  (A negative real t would be a zero of zeta on
(0,1), excluded separately because zeta < 0 there.)

This script checks that count on four small measures.  It checks the form of the statement only; that the zeta
measure has n_- = 0 is the manuscript's section 8.1, not anything computed here.
"""
import sys

if not __debug__:
    raise SystemExit("field_not_closure.py: refusing to run under python -O")

try:
    import mpmath as mp
except ImportError:
    print("SKIP: mpmath not installed")
    sys.exit(1 if "--strict" in sys.argv else 0)

mp.mp.dps = 40
results = []


def ok(tag, cond, msg):
    print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}")
    results.append(bool(cond))


def negative_index(atoms, weights, N):
    """Number of negative eigenvalues of the N x N Hankel matrix of sum_j w_j delta_{t_j}.

    The measure is closed under conjugation, so its moments are real; the imaginary parts (rounding only) are
    checked to vanish before they are dropped.
    """
    moments = [mp.fsum(w * t ** k for t, w in zip(atoms, weights)) for k in range(2 * N - 1)]
    assert all(abs(mp.im(m)) < mp.mpf(10) ** -30 for m in moments), "moments must be real"
    H = mp.matrix(N, N)
    for i in range(N):
        for j in range(N):
            H[i, j] = mp.re(moments[i + j])
    eigenvalues = mp.eigsy(H, eigvals_only=True)
    return sum(1 for e in eigenvalues if e < -mp.mpf(10) ** -20)


# Four measures with four atoms each; N = 4 is full rank, so the index has saturated (Theorem N).
third, fifth = mp.mpf(1) / 3, mp.mpf(1) / 5
all_real = [mp.mpf(1), mp.mpf("0.5"), third, fifth]
one_pair = [mp.mpf(1), mp.mpf("0.5"), mp.mpc("0.4", "0.2"), mp.mpc("0.4", "-0.2")]
two_pairs = [mp.mpc("0.6", "0.1"), mp.mpc("0.6", "-0.1"), mp.mpc("0.3", "0.2"), mp.mpc("0.3", "-0.2")]
neg_real = [mp.mpf(1), mp.mpf("0.5"), third, -fifth]

# Weights equal to the atoms (the even-site chain of section 5: the measure sum_j t_j delta_{t_j}).
n_real = negative_index(all_real, all_real, 4)
n_one = negative_index(one_pair, one_pair, 4)
n_two = negative_index(two_pairs, two_pairs, 4)
n_neg = negative_index(neg_real, neg_real, 4)

ok("F1", n_real == 0, f"four positive real atoms: n_- = {n_real} (expected 0)")
ok("F2", n_one == 1, f"two real atoms and one conjugate pair: n_- = {n_one} (expected 1: one per pair)")
ok("F3", n_two == 2, f"two conjugate pairs: n_- = {n_two} (expected 2)")
ok("F4", n_neg == 1, f"a negative real atom with weight equal to itself: n_- = {n_neg} (expected 1) -- on the axis, yet "
                     "not positive: the real axis is the fixed set, and positivity selects its positive half")
# Twin: the rule 'one negative direction per off-axis ATOM' (rather than per pair) predicts 2 and 4; both are wrong.
ok("F-twin", n_one != 2 and n_two != 4, "counting one per off-axis atom instead of one per pair is refuted")

print(f"\n{sum(results)} of {len(results)} checks pass.")
sys.exit(0 if all(results) else 1)
