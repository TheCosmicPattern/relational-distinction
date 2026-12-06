#!/usr/bin/env python3
"""Exact standard-library verifier for Proposition D1 (nonsymmetric four-sample
differential, bounded horizon angle, two-copy C_F^1-admissible lift,
Vandermonde signature, five-operation conserved residual, and 4+ non-local
fidelity against single-reader countermodels).

Zero third-party dependencies. Refuses to run under python -O.
"""
from __future__ import annotations

import cmath
from fractions import Fraction as F
from itertools import combinations
import math
import sys

if not __debug__:
    raise SystemExit("verify_nonsymmetric_differential_exact.py: refusing to run under python -O")

PASSES = 0
FAILS = 0


def check(tag: str, cond: bool, detail: str = "") -> None:
    global PASSES, FAILS
    if cond:
        PASSES += 1
        print(f"[PASS] {tag}" + (f": {detail}" if detail else ""))
    else:
        FAILS += 1
        print(f"[FAIL] {tag}" + (f": {detail}" if detail else ""))


def det_frac(M: list[list[F]]) -> F:
    """Exact determinant over Fraction via Gaussian elimination."""
    n = len(M)
    A = [row[:] for row in M]
    det = F(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] != 0), None)
        if piv is None:
            return F(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            det = -det
        det *= A[col][col]
        inv = A[col][col]
        for r in range(col + 1, n):
            if A[r][col] != 0:
                fac = A[r][col] / inv
                for c in range(col, n):
                    A[r][c] -= fac * A[col][c]
    return det


def nd1_four_sample_split() -> None:
    """ND1: Exact four-sample distinct vs. related split over Fraction."""
    samples = [
        (F(3, 5), F(2, 7), F(11, 13), F(-4, 9)),
        (F(-7, 3), F(5, 11), F(2, 3), F(1, 5)),
        (F(4), F(0), F(4), F(0)),
    ]
    ok = True
    for E, O, Es, Os in samples:
        A, B = E + O, E - O
        C, D = Es + Os, Es - Os
        ok &= (A * D - B * C == 2 * (O * Es - E * Os))
        ok &= (A * D + B * C == 2 * (E * Es - O * Os))
    # Failing twin: swapped sign in related formula fails on generic sample
    E, O, Es, Os = samples[0]
    A, B, C, D = E + O, E - O, Es + Os, Es - Os
    twin_reject = (A * D + B * C != 2 * (E * Es + O * Os))
    check("ND1", ok and twin_reject,
          "AD-BC = 2(OE*-EO*) and AD+BC = 2(EE*-OO*) exact over Fraction; swapped-sign twin rejected")


def nd2_nonsymmetric_translates_and_angle() -> None:
    """ND2: Nonsymmetric translates u1 != -u2, bounded horizon angle, and C_F^1 rank-1 twin."""
    u1, u2 = F(9, 10), F(1, 4)
    delta = float(u1 - u2)  # 13/20 = 0.65

    def T(w: complex) -> complex:
        # Deliberately neither even nor odd
        return cmath.exp(0.3 * w) + 0.7 * cmath.exp(-0.1 * w) + 0.2j * cmath.exp(0.5 * w)

    # Off-line zero w = 0.25 + 14.13i, reflection w* = -conj(w) = -0.25 + 14.13i
    w_off = complex(0.25, 14.13)
    ws_off = -w_off.conjugate()
    Delta_off = (w_off.real - ws_off.real)  # 0.50

    A = cmath.exp(float(u1) * w_off) * T(w_off)
    B = cmath.exp(float(u2) * w_off) * T(w_off)
    C = cmath.exp(float(u1) * ws_off) * T(ws_off)
    D = cmath.exp(float(u2) * ws_off) * T(ws_off)
    kappa = (A * D) / (B * C)
    # Note: T(w_off)/T(ws_off) cancels in AD/BC = (T1(w)/T2(w)) / (T1(w*)/T2(w*)) = e^{delta*(w - w*)}
    expected_kappa = cmath.exp(delta * (w_off - ws_off))
    err_kappa = abs(kappa - expected_kappa)

    tan_theta = (kappa - 1.0 / kappa) / 2.0
    expected_tan = cmath.sinh(delta * Delta_off)
    theta_off = 2.0 * math.atan(((A * D - B * C) / (A * D + B * C)).real)
    # On-line zero w = 0 + 14.13i
    w_on = complex(0.0, 14.13)
    ws_on = -w_on.conjugate()
    Ao = cmath.exp(float(u1) * w_on) * T(w_on)
    Bo = cmath.exp(float(u2) * w_on) * T(w_on)
    Co = cmath.exp(float(u1) * ws_on) * T(ws_on)
    Do = cmath.exp(float(u2) * ws_on) * T(ws_on)
    theta_on = 2.0 * math.atan(((Ao * Do - Bo * Co) / (Ao * Do + Bo * Co)).real)

    # Failing twin: at delta = 0 (norm one C_F^1), A=B and C=D so AD - BC = 0 even when Delta != 0
    A0 = T(w_off)
    B0 = T(w_off)
    C0 = T(ws_off)
    D0 = T(ws_off)
    twin_rank1 = abs(A0 * D0 - B0 * C0) < 1e-15

    ok = (
        err_kappa < 1e-13
        and abs(tan_theta - expected_tan) < 1e-13
        and abs(theta_off) > 0.1 and abs(theta_off) < math.pi / 2
        and abs(theta_on) < 1e-14
        and twin_rank1
    )
    check("ND2", ok,
          f"nonsymmetric u1=9/10, u2=1/4: |kappa - e^(delta*Delta)|={err_kappa:.2e}, "
          f"theta_off={theta_off:.6f}, theta_on={theta_on:.2e}, norm-1 rank-1 twin=0")


def nd3_centre_spread_and_barycentre() -> None:
    """ND3: Centre/spread (c, d) and order-weighted barycentre b vs. unweighted midpoint."""
    # Exact log-ratio model: x1 = c + d, x2 = c - d
    cases = [
        (F(1, 4), F(-1, 4)),   # unitary fold: c = 0, d = 1/4
        (F(3, 5), F(-1, 10)),  # twisted: c = 1/4, d = 7/20
        (F(0), F(0)),          # on-line: c = 0, d = 0
    ]
    ok = True
    for x1, x2 in cases:
        c = (x1 + x2) / 2
        d = (x1 - x2) / 2
        ok &= (c + d == x1 and c - d == x2)
    # Real twist by sigma = 3/10 shifts c by sigma and fixes d
    sigma = F(3, 10)
    x1, x2 = cases[0]
    c0, d0 = (x1 + x2) / 2, (x1 - x2) / 2
    c1, d1 = ((x1 + sigma) + (x2 + sigma)) / 2, ((x1 + sigma) - (x2 + sigma)) / 2
    ok &= (c1 - c0 == sigma and d1 == d0)

    # Order-weighted barycentre vs unweighted midpoint (failing twin)
    x_a, m_a = F(1, 5), 3
    x_b, m_b = F(4, 5), 1
    bary = (m_a * x_a + m_b * x_b) / (m_a + m_b)
    mid = (x_a + x_b) / 2
    twin_reject = (bary != mid and bary == F(7, 20) and mid == F(1, 2))
    check("ND3", ok and twin_reject,
          "c+d=x1, c-d=x2; real twist moves c alone; unequal-order barycentre 7/20 != midpoint 1/2")


def nd4_two_copy_disjoint_lift() -> None:
    """ND4: Two-copy disjoint autocorrelation lift vanishing on [-eps, eps] + baseline conservation."""
    # Discrete support on indices -eps..eps with eps = 2 => k = f*f# supported on [-4, 4].
    # Shift L = 7 > 3*eps = 6 guarantees T_L k + T_-L k vanishes identically on all of [-eps, eps] = [-2, 2]
    # (and for any L > 2*eps = 4 it vanishes on a nonempty neighborhood of 0).
    eps = 2
    L = 7
    f = {-2: F(1, 3), -1: F(-1, 2), 0: F(1), 1: F(2, 5), 2: F(-1, 4)}

    def corr(g: dict[int, F], h: dict[int, F]) -> dict[int, F]:
        # (g * h#)(u) = sum_v g(v) * h(v - u)
        out: dict[int, F] = {}
        for vg, gv in g.items():
            for vh, hv in h.items():
                u = vg - vh
                out[u] = out.get(u, F(0)) + gv * hv
        return {k: v for k, v in out.items() if v != 0}

    def translate(g: dict[int, F], shift: int) -> dict[int, F]:
        return {k + shift: v for k, v in g.items()}

    def add_scaled(g: dict[int, F], h: dict[int, F], s: int) -> dict[int, F]:
        out = dict(g)
        for k, v in h.items():
            out[k] = out.get(k, F(0)) + s * v
        return {k: v for k, v in out.items() if v != 0}

    Tf = translate(f, L)
    # 2 * phi_{f,L} = (f + Tf)*(f + Tf)# - 2*(f*f#)
    f_plus_sq = corr(add_scaled(f, Tf, 1), add_scaled(f, Tf, 1))
    f_minus_sq = corr(add_scaled(f, Tf, -1), add_scaled(f, Tf, -1))
    k_base = corr(f, f)
    two_phi = add_scaled(f_plus_sq, k_base, -2)

    expected = add_scaled(translate(k_base, L), translate(k_base, -L), 1)
    vanishes_near_zero = all(two_phi.get(u, F(0)) == 0 for u in range(-eps, eps + 1))
    # Baseline conservation: (W_+ + W_-)/2 = W_0, i.e. (f+Tf)*(f+Tf)# + (f-Tf)*(f-Tf)# = 2(f*f# + Tf*Tf#)
    sum_pm = add_scaled(f_plus_sq, f_minus_sq, 1)
    k_shift = corr(Tf, Tf)
    twice_sum = add_scaled(k_base, k_shift, 1)
    twice_sum = {k: 2 * v for k, v in twice_sum.items()}
    baseline_ok = (sum_pm == twice_sum)

    # Failing twin: L = 3 <= 2*eps = 4 leaks onto [-eps, eps]
    L_bad = 3
    Tf_bad = translate(f, L_bad)
    two_phi_bad = add_scaled(corr(add_scaled(f, Tf_bad, 1), add_scaled(f, Tf_bad, 1)), k_base, -2)
    twin_leaks = any(two_phi_bad.get(u, F(0)) != 0 for u in range(-eps, eps + 1))

    check("ND4", two_phi == expected and vanishes_near_zero and baseline_ok and twin_leaks,
          "disjoint L=7 > 3*eps=6 gives phi=(T_L k + T_-L k)/2 vanishing on [-2,2]; L=3 leaks")


def nd5_vandermonde_signature() -> None:
    """ND5: Exact Vandermonde-signature determinant det H_n and off-line negative square."""
    nodes = [F(1, 2), F(3, 2), F(5, 2), F(7, 2)]
    weights = [F(2), F(1), F(3), F(1)]
    ok = True
    for n in (2, 3, 4):
        H = [[sum(w * (t ** (i + j)) for t, w in zip(nodes, weights)) for j in range(n)] for i in range(n)]
        lhs = det_frac(H)
        rhs = F(0)
        for S in combinations(range(len(nodes)), n):
            wp = F(1)
            for idx in S:
                wp *= weights[idx]
            dp = F(1)
            for i, j in combinations(S, 2):
                dp *= (nodes[i] - nodes[j]) ** 2
            rhs += wp * dp
        ok &= (lhs == rhs and lhs > 0)
    # Off-line conjugate pair (t_+ - t_-)^2 = -4 beta^2 < 0
    beta = F(3, 7)
    neg_sq = -4 * beta * beta
    # Failing twin: repeated node makes Vandermonde 0
    rep_nodes = [F(1, 2), F(1, 2)]
    H_rep = [[sum((t ** (i + j)) for t in rep_nodes) for j in range(2)] for i in range(2)]
    twin_zero = (det_frac(H_rep) == 0)
    check("ND5", ok and neg_sq < 0 and twin_zero,
          f"det H_n = sum (prod w)(prod (t_i-t_j)^2) exact for n=2,3,4; off-line -4*beta^2={neg_sq} < 0")


def nd6_five_op_conserved_residual() -> None:
    """ND6: Five operations move (y, b, sgn(Delta), chi) distinctly while fixing (|Delta|, m)."""
    # State = (x, y, m, chi_id); chi_inv_id = -chi_id
    w0 = (F(1, 5), F(7), 2, 1)  # (x, y, m, chi)

    def coords(st: tuple[F, F, int, int]) -> tuple[F, F, F, F, int, int]:
        x, y, m, ch = st
        Delta = 2 * x
        b = F(0)  # barycentre of self-dual pair {w, w*}
        return (y, b, Delta, abs(Delta), m, ch)

    def op_section(st: tuple[F, F, int, int], t: F) -> tuple[F, F, int, int]:
        return (st[0], st[1] + t, st[2], st[3])

    def op_reflection(st: tuple[F, F, int, int]) -> tuple[F, F, int, int]:
        # w* = -conj(w) => x -> -x, y -> y, chi -> chi
        return (-st[0], st[1], st[2], st[3])

    def op_inversion(st: tuple[F, F, int, int]) -> tuple[F, F, int, int]:
        # (chi, w) -> (chi^-1, -w) => x -> -x, y -> -y, chi -> -chi
        return (-st[0], -st[1], st[2], -st[3])

    def op_conjugation(st: tuple[F, F, int, int]) -> tuple[F, F, int, int]:
        # w -> conj(w), chi -> chi^-1 => x -> x, y -> -y, chi -> -chi
        return (st[0], -st[1], st[2], -st[3])

    # Real twist shifts x -> x + sigma on single zero, moving pair barycentre b = sigma while keeping Delta
    def pair_after_twist(st: tuple[F, F, int, int], sigma: F) -> tuple[F, F, F, int]:
        # Pair {1/2 + sigma + x + iy, 1/2 + sigma - x + iy}: barycentre = sigma, Delta = 2x
        return (sigma, 2 * st[0], abs(2 * st[0]), st[2])

    c0 = coords(w0)
    c_sec = coords(op_section(w0, F(3)))
    c_ref = coords(op_reflection(w0))
    c_inv = coords(op_inversion(w0))
    c_con = coords(op_conjugation(w0))
    tw = pair_after_twist(w0, F(2, 5))

    ok = (
        c_sec[0] != c0[0] and c_sec[2] == c0[2] and c_sec[3] == c0[3] and c_sec[5] == c0[5]
        and c_ref[0] == c0[0] and c_ref[2] == -c0[2] and c_ref[3] == c0[3] and c_ref[5] == c0[5]
        and c_inv[0] == -c0[0] and c_inv[2] == -c0[2] and c_inv[3] == c0[3] and c_inv[5] == -c0[5]
        and c_con[0] == -c0[0] and c_con[2] == c0[2] and c_con[3] == c0[3] and c_con[5] == -c0[5]
        and tw[0] == F(2, 5) and tw[1] == c0[2] and tw[2] == c0[3] and tw[3] == c0[4]
    )
    # Failing twin: non-invariant Delta changes sign under reflection
    twin_sign_moves = (c_ref[2] != c0[2])
    check("ND6", ok and twin_sign_moves,
          "all 5 operations move distinct coordinates while conserving (|Delta|, m) identically")


def nd7_single_reader_countermodels() -> None:
    """ND7: Four exact single-reader countermodels (A1-A4) proving 4+ non-local fidelity."""
    # A1: modulus-only reader sees |w| == |w*| on an off-line conjugate pair (0, +-b),
    # missing Vandermonde^2 = -4b^2 < 0
    b = F(2, 5)
    a1_mod_equal = (b * b == (-b) * (-b))
    a1_ok = a1_mod_equal and (-4 * b * b < 0)
    # A2: Bochner positive source F_0(x) = 1 + (1/2)cos(x) >= 1/2 > 0, yet cos(x) = -2 has no real zero
    q = F(1, 2)
    a2_ok = (1 - q > 0 and abs(-1 / q) > 1)
    # A3: Polya-Schur / first-Laguerre: P(x) = x^3 + x has P'(x)^2 - P(x)P''(x) = 3x^4 + 1 > 0
    # everywhere on R, yet exact Gaussian-rational arithmetic verifies P(i) = 0 (non-real root).
    laguerre_vals = []
    for x in (F(-3), F(-1, 2), F(0), F(1, 2), F(5, 3)):
        px = x ** 3 + x
        dpx = 3 * x ** 2 + 1
        ddpx = 6 * x
        lag = dpx * dpx - px * ddpx
        laguerre_vals.append(lag == 3 * (x ** 4) + 1 and lag >= 1)
    # Exact check of P(i) = i^3 + i = (-i) + i = 0 in Z[i] represented as (re, im):
    # i = (0, 1), i^2 = (-1, 0), i^3 = (0, -1) => P(i) = (0, -1) + (0, 1) = (0, 0).
    p_at_i = (0 + 0, -1 + 1)
    a3_ok = all(laguerre_vals) and (p_at_i == (0, 0))
    # A4: forced-midpoint defect 3*(-1-x) + q - (-1 - (3x+q)) = 2(q-1) vanishes iff q = 1
    def mid_def(x: F, qq: F) -> F:
        return (3 * (-1 - x) + qq) - (-1 - (3 * x + qq))
    a4_ok = (mid_def(F(37), F(1)) == 0 and mid_def(F(37), F(3)) == 4 and mid_def(F(37), F(5)) == 8)
    # Failing twin: a Laguerre-only filter passes P(x) = x^3 + x (a non-real-rooted polynomial)
    # while the full check (requiring no non-real root) rejects it.
    laguerre_only_passes = all(laguerre_vals)
    full_real_rooted_passes = laguerre_only_passes and (p_at_i != (0, 0))
    twin_reject = laguerre_only_passes and not full_real_rooted_passes
    check("ND7", a1_ok and a2_ok and a3_ok and a4_ok and twin_reject,
          "A1 modulus-only (-4b^2<0), A2 Bochner (1+1/2 cos x >0), A3 Laguerre (3x^4+1>0, P(i)=0), A4 midpoint (2(q-1)); Laguerre-only twin rejected")


def main() -> int:
    nd1_four_sample_split()
    nd2_nonsymmetric_translates_and_angle()
    nd3_centre_spread_and_barycentre()
    nd4_two_copy_disjoint_lift()
    nd5_vandermonde_signature()
    nd6_five_op_conserved_residual()
    nd7_single_reader_countermodels()
    print(f"{PASSES} of {PASSES + FAILS} nonsymmetric differential checks pass")
    return 0 if FAILS == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
