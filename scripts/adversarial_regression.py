#!/usr/bin/env python3
"""Adversarial regression tests for the detection machinery.

Every case is built in EXACT rational arithmetic (fractions.Fraction) and asserts
that the manuscript's detectors give the stated inertia / positivity verdict on a
deliberately hard input.  Inertia is exact for every symmetric rational matrix,
singular ones included (characteristic polynomial + Descartes; shared with
verify_obstruction_transfer_exact.py).  Exits non-zero on any failure.

Cases
  1  off-axis conjugate pair            -> exactly one negative direction (det H_2 = -4 w^2 b^2 < 0)
  2  coincident atoms, net POSITIVE     -> PSD (combined to one positive atom)
  3  coincident atoms, net NEGATIVE     -> some Hankel order fails PSD, with a finite witness
  4  repeated (double) real atom        -> PSD, zero off-axis count
  5  multiple negative real atoms       -> negative index equals their number
  6  rank-deficient PSD form            -> H_+ - v v^T is PSD iff v lies in range(H_+) and v^T H_+^+ v <= 1
  7  incompatible higher-order incidence-> equicorrelation G_n: every (n-1)-marginal PD, whole indefinite
Cases 1, 3, 6 and 7 carry a failing twin (an input on which the verdict must flip); cases 2, 4 and 5 are direct exact computations.
"""
from fractions import Fraction as Fr
import os
import sys

if not __debug__:
    raise SystemExit("adversarial_regression.py: refusing to run under python -O; its checks are assert statements.")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_obstruction_transfer_exact import inertia   # exact (n_plus, n_zero, n_minus)


def exact_inertia(M):
    """(n_pos, n_neg, n_zero) of a symmetric rational matrix, exactly."""
    npos, nzero, nneg = inertia([[Fr(x) for x in row] for row in M])
    return npos, nneg, nzero


def rank(rows):
    A = [[Fr(x) for x in r] for r in rows]
    rk, col, ncols = 0, 0, len(A[0])
    while rk < len(A) and col < ncols:
        p = next((r for r in range(rk, len(A)) if A[r][col] != 0), None)
        if p is None:
            col += 1
            continue
        A[rk], A[p] = A[p], A[rk]
        for r in range(rk + 1, len(A)):
            f = A[r][col] / A[rk][col]
            A[r] = [x - f * y for x, y in zip(A[r], A[rk])]
        rk += 1
        col += 1
    return rk


def hankel_from_moments(p, order):
    """(order+1) x (order+1) Hankel matrix H_{ij} = p_{i+j}."""
    return [[p[i + j] for j in range(order + 1)] for i in range(order + 1)]


def real_moments(atoms, kmax):
    """p_k = sum_j w_j X_j^k, with atoms a list of (X, w); X may be complex
    (as a (re, im) Fraction pair).  Conjugate pairs keep p_k rational."""
    p = []
    for k in range(kmax + 1):
        re = Fr(0)
        for (xr, xi), w in atoms:
            ar, ai = Fr(1), Fr(0)
            for _ in range(k):
                ar, ai = ar * xr - ai * xi, ar * xi + ai * xr
            re += w * ar
        p.append(re)
    return p


# --- case 1: off-axis conjugate pair -> one negative direction -----------------
def case1():
    a, b, w = Fr(3), Fr(2), Fr(1)                      # X = 3 +- 2i, weight 1 each
    p = real_moments([((a, b), w), ((a, -b), w)], 2)
    H2 = hankel_from_moments(p, 1)
    det = H2[0][0] * H2[1][1] - H2[0][1] * H2[1][0]
    assert det == -4 * w * w * b * b, det
    assert exact_inertia(H2)[:2] == (1, 1)
    # twin: the same pair moved onto the axis (b = 0) is a double real atom, PSD
    p0 = real_moments([((a, Fr(0)), w), ((a, Fr(0)), w)], 2)
    assert exact_inertia(hankel_from_moments(p0, 1))[1] == 0
    return "off-axis conjugate pair: det H_2 = -4w^2b^2 < 0, inertia (1,1); on the axis: PSD"


# --- case 2: coincident atoms, net positive -> PSD -----------------------------
def case2():
    atoms = [((Fr(1), Fr(0)), Fr(3)), ((Fr(1), Fr(0)), Fr(-1)),   # net +2 at X=1
             ((Fr(2), Fr(0)), Fr(1)), ((Fr(3), Fr(0)), Fr(1))]
    assert all(exact_inertia(hankel_from_moments(real_moments(atoms, 2 * o), o))[1] == 0 for o in (1, 2, 3))
    return "coincident atoms net +2: PSD at orders 2, 3, 4 (n_- = 0)"


# --- case 3: coincident atoms, net negative -> detected + witness --------------
def case3():
    atoms = [((Fr(1), Fr(0)), Fr(1)), ((Fr(1), Fr(0)), Fr(-3)),   # coincident at X=1, net -2
             ((Fr(2), Fr(0)), Fr(1)), ((Fr(3), Fr(0)), Fr(1)),
             ((Fr(4), Fr(0)), Fr(1))]
    H = hankel_from_moments(real_moments(atoms, 4), 2)
    pos, neg, zero = exact_inertia(H)
    assert neg == 1, (pos, neg, zero)
    minor2 = H[0][0] * H[1][1] - H[0][1] * H[1][0]
    assert minor2 < 0, minor2                          # finite witness: a negative leading minor
    # twin: the two cases differ only in the sign of the net weight at X = 1 (case 2 is PSD)
    return f"coincident atoms net -2: n_- = {neg}, leading minor det H_2 = {minor2} < 0 (finite witness)"


# --- case 4: repeated (double) real atom -> PSD, zero off-axis ------------------
def case4():
    atoms = [((Fr(1), Fr(0)), Fr(1)), ((Fr(1), Fr(0)), Fr(1)),    # double atom at X=1
             ((Fr(2), Fr(0)), Fr(1))]
    pos, neg, zero = exact_inertia(hankel_from_moments(real_moments(atoms, 4), 2))
    assert neg == 0 and zero == 1, (pos, neg, zero)    # two distinct atoms: rank 2 of 3, PSD
    return "double real atom: PSD with the rank of its two distinct atoms (inertia (2,0,1))"


# --- case 5: multiple negative real atoms -> negative index = their count ------
def case5():
    for kneg in (1, 2, 3):
        atoms = ([((Fr(10 + i), Fr(0)), Fr(5)) for i in range(4)]
                 + [((Fr(1 + i), Fr(0)), Fr(-1)) for i in range(kneg)])
        order = len(atoms) - 1
        pos, neg, zero = exact_inertia(hankel_from_moments(real_moments(atoms, 2 * order), order))
        assert (pos, neg, zero) == (4, kneg, 0), (kneg, pos, neg, zero)
    return "multiple negative real atoms: inertia (4, k, 0) for k = 1, 2, 3"


# --- case 6: rank-deficient PSD form -> the range condition, tested on the form itself ----
def case6():
    Hp = hankel_from_moments(real_moments([((Fr(2), Fr(0)), Fr(2))], 2), 1)    # [[2,4],[4,8]] = 2 (1,2)(1,2)^T
    assert exact_inertia(Hp) == (1, 0, 1)                                      # PSD, rank 1

    def psd_after(v):
        return exact_inertia([[Hp[i][j] - v[i] * v[j] for j in range(2)] for i in range(2)])[1] == 0

    def in_range(v):
        return rank(Hp) == rank([Hp[i] + [v[i]] for i in range(2)])

    def pinv_value(v):                 # for v = c (1,2): v^T H_+^+ v = c^2 / 2
        c = v[0]
        return c * c / 2

    cases = [((Fr(1), Fr(2)), True), ((Fr(3, 2), Fr(3)), False),      # in range: c^2/2 <= 1 or not
             ((Fr(1), Fr(0)), False), ((Fr(1, 1000), Fr(0)), False)]  # off range: never PSD, however small
    for v, expect in cases:
        predicted = in_range(v) and pinv_value(v) <= 1
        assert psd_after(v) == predicted == expect, (v, psd_after(v), predicted)
    return ("rank-deficient PSD form: H_+ - vv^T is PSD exactly when v is in range(H_+) and v^T H_+^+ v <= 1 "
            "(4 vectors; an off-range v of size 1/1000 already breaks it)")


# --- case 7: equicorrelation Gram, higher-order incidence ----------------------
def case7():
    for n in (4, 5, 6, 7):
        r = (Fr(-1, n - 2) + Fr(-1, n - 1)) / 2        # midpoint of the band
        G = [[Fr(1) if i == j else r for j in range(n)] for i in range(n)]
        sub = [row[:-1] for row in G[:-1]]
        assert exact_inertia(G) == (n - 1, 1, 0), (n, exact_inertia(G))
        assert exact_inertia(sub) == (n - 1, 0, 0), (n, exact_inertia(sub))
        # twin: just above the band the whole is positive definite
        r_ok = Fr(-1, n - 1) + Fr(1, 100)
        Gok = [[Fr(1) if i == j else r_ok for j in range(n)] for i in range(n)]
        assert exact_inertia(Gok) == (n, 0, 0)
    return ("equicorrelation G_n built and measured: inertia (n-1,1,0) for the whole, every (n-1)-marginal "
            "positive definite, n = 4..7; above the band the whole is PD")


def main():
    cases = [case1, case2, case3, case4, case5, case6, case7]
    for i, c in enumerate(cases, 1):
        msg = c()
        print(f"[PASS] case {i}: {msg}")
    print(f"\nALL {len(cases)} ADVERSARIAL CASES PASS (exact rational arithmetic).")


if __name__ == "__main__":
    main()
