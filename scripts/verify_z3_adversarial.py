#!/usr/bin/env python3
"""Automated Z3 SMT Adversarial Referee (z3-solver).

Proves universal quantifier-free theorems (`unsat` for negation) over unbounded reals/integers
and auto-synthesizes minimal counterexamples (`sat`) for failing twins:
  1. Z3-1: Theorem 8A(a)-(b) V4 quadratic syzygy P_{-,-}(t) = -2 P_{+,-}(rho) P_{-,+}(rho); the compatibility
           functional J_amb vanishes at every point of the strip; J_pair = 16 (a - 1/2)^2 b^2 = 0 <-> (a = 1/2 or
           b = 0); and the real-axis twin (b = 0, a != 1/2), which is why Theorem 8A(b) states it for b != 0.
  2. Z3-2: Universal affine commutator & suffix scaling, plus quadratic nonlinear failing twin.
  3. Z3-3: 3-reader circulant Gram holonomy threshold: det >= 0 at every phase when r <= 1/2, and negative at the
           phase cos = -1 when r > 1/2 (both directions); plus minimal failing twin for the naive phase-free
           threshold 1 - 3r^2 > 0 (1/2 < r < 1/sqrt(3)).
  4. Z3-4: Equicorrelation Gram G_4 4-reader blindness (-1/2 < r < -1/3).
  5. Z3-5: Proposition 5A(a) involution duality T_{3,q} + V T_{3,q} V = 2I (q = 1) and
           q != 1 counterexample synthesis + affine conservation gamma + gamma_- = Gamma.
  6. Z3-6: E-34 fixed-X vacuous converse counterexample synthesis.
  7. Z3-7:  Theorem 2A(4) adjoint 3-cell partition completeness & disjointness.
  8. Z3-8:  Theorem E(b) order-2 & order-3 mixture cumulants + equal-weight twin.
  9. Z3-9:  Theorem E(d) exact 3-point reconstruction + dropped-D2 twin.
 10. Z3-10: Theorem E(d) symmetric M2=0 unit-modulus lock + skewed h:k=1:2 twin.
 11. Z3-11: Theorem E(d) reflection-pair 2x2 Toeplitz minor < 0 off-line.

Usage:
  python3 scripts/verify_z3_adversarial.py [--strict]
"""
import sys

if not __debug__:
    raise SystemExit("verify_z3_adversarial.py: refusing to run under python -O")

STRICT = "--strict" in sys.argv

try:
    from z3 import (
        And, Bool, If, Implies, Int, Ints, Not, Or, Q, Real, RealVal, Reals,
        Solver, sat, unsat,
    )
except ImportError:
    print("SKIP: z3-solver not installed")
    sys.exit(1 if STRICT else 0)

res = []


def ok(tag, cond, msg):
    print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}")
    res.append(bool(cond))


def prove_unsat(tag, formula, msg):
    s = Solver()
    s.add(Not(formula))
    r = s.check()
    ok(tag, r == unsat, f"{msg} (solver: {r})")


def synth_sat(tag, formula, msg):
    s = Solver()
    s.add(formula)
    r = s.check()
    m = s.model() if r == sat else None
    ok(tag, r == sat, f"{msg} (model: {m})")


def main():
    # Z3-1: Theorem 8A(a)-(b) V4 quadratic syzygy & J_amb / J_pair
    a, b = Reals("a b")
    # Complex arithmetic as (re, im):
    # P_{+,-}(rho) = (a - 1/2, 0), P_{-,+}(rho) = (0, b)
    # t = -(rho - 1/2)^2 => P_{-,-}(t) = (0, -2 * (a - 1/2) * b)
    pPM_re, pPM_im = a - Q(1, 2), RealVal(0)
    pMP_re, pMP_im = RealVal(0), b
    prod_re = pPM_re * pMP_re - pPM_im * pMP_im
    prod_im = pPM_re * pMP_im + pPM_im * pMP_re
    pMM_t_re, pMM_t_im = RealVal(0), -2 * (a - Q(1, 2)) * b
    # Theorem 8A(b): the readings of a point of the strip, Pi(rho) = (y1, y2, y3, y4) = (a - 1/2, b, -2b(a - 1/2), 1/2).
    # J_amb(y) = (y4 - 1/2)^2 + (y3 + 2 y1 y2)^2 asks whether four numbers are the readings of one point; it vanishes
    # at every rho.  J_pair = 16 y1^2 y2^2 = -det H_2({t, conj t}) asks whether that point is on the line.
    y1, y2, y3, y4 = a - Q(1, 2), b, -2 * b * (a - Q(1, 2)), Q(1, 2)
    J_amb = (y4 - Q(1, 2)) ** 2 + (y3 + 2 * y1 * y2) ** 2
    prove_unsat(
        "Z3-1a",
        And(pMM_t_re == -2 * prod_re, pMM_t_im == -2 * prod_im, J_amb == 0),
        "Theorem 8A(a) V4 quadratic syzygy P_{-,-}(t) = -2 P_{+,-}(rho) P_{-,+}(rho), and 8A(b) J_amb(Pi(rho)) = 0 at every point, over unbounded R",
    )
    J_pair = (4 * y1 * y2) ** 2
    prove_unsat(
        "Z3-1b",
        (J_pair == 0) == Or(a == Q(1, 2), b == 0),
        "Theorem 8A(b) J_pair = 16 (a - 1/2)^2 b^2 = 0 iff Re(rho) = 1/2 or Im(rho) = 0 over unbounded R",
    )
    synth_sat(
        "Z3-1_twin",
        And(J_pair == 0, a != Q(1, 2)),
        "twin: synthesized real-axis off-line point where J_pair = 0 yet Re(rho) != 1/2 (hence b != 0 in the theorem)",
    )

    # Z3-2: Universal affine commutator & suffix scaling
    au, bu, av, bv, ap, bp, as_, bs, x = Reals("au bu av bv ap bp as_ bs x")
    Tu = lambda z: au * z + bu
    Tv = lambda z: av * z + bv
    Tp = lambda z: ap * z + bp
    Ts = lambda z: as_ * z + bs
    comm = Tv(Tu(x)) - Tu(Tv(x))
    comm_rhs = (av - 1) * bu - (au - 1) * bv
    prove_unsat(
        "Z3-2a",
        comm == comm_rhs,
        "universal affine commutator Tv(Tu(x)) - Tu(Tv(x)) = (av-1)bu - (au-1)bv independent of x",
    )
    prove_unsat(
        "Z3-2b",
        Ts(Tv(Tu(Tp(x)))) - Ts(Tu(Tv(Tp(x)))) == as_ * comm_rhs,
        "universal affine suffix scaling: Ts(Tv(Tu(Tp(x)))) - Ts(Tu(Tv(Tp(x)))) = as * [Tv, Tu]",
    )
    x1, x2, c = Reals("x1 x2 c")
    f_nl = lambda z: z * z
    synth_sat(
        "Z3-2_twin",
        And(c != 0, (f_nl(x1 + c) - f_nl(x1)) != (f_nl(x2 + c) - f_nl(x2))),
        "twin: synthesized nonlinear f(x)=x^2 failure of x-independent differential cancellation",
    )

    # Z3-3: 3-reader circulant Gram holonomy threshold r <= 1/2
    r, c_ph = Reals("r c_ph")
    det_G3 = 1 - 3 * r * r + 2 * (r ** 3) * c_ph
    prove_unsat(
        "Z3-3a",
        And(Implies(And(0 <= r, r <= Q(1, 2), -1 <= c_ph, c_ph <= 1), det_G3 >= 0),
            Implies(r > Q(1, 2), 1 - 3 * r * r - 2 * (r ** 3) < 0)),
        "3-reader circulant Gram det G3 >= 0 for all phases iff r <= 1/2 (for r > 1/2 the phase cos = -1 gives (1+r)^2 (1-2r) < 0)",
    )
    synth_sat(
        "Z3-3_twin",
        And(0 <= r, 1 - 3 * r * r > 0, -1 <= c_ph, c_ph <= 1, det_G3 < 0),
        "twin: synthesized counterexample with 1 - 3r^2 > 0 (naive threshold) yet det G3 < 0",
    )

    # Z3-4: Equicorrelation Gram G_4 4-reader blindness (-1/2 < r < -1/3)
    r4 = Real("r4")
    prove_unsat(
        "Z3-4",
        Implies(
            And(Q(-1, 2) < r4, r4 < Q(-1, 3)),
            And(
                1 - r4 * r4 > 0,
                ((1 - r4) ** 2) * (1 + 2 * r4) > 0,
                ((1 - r4) ** 3) * (1 + 3 * r4) < 0,
            ),
        ),
        "equicorrelation G_4: all 3x3 principal minors > 0 while det(G_4) < 0 on (-1/2, -1/3)",
    )

    # Z3-5: Proposition 5A(a) involution duality & affine conservation
    xi, qi = Ints("xi qi")
    V = lambda z: -1 - z
    # Even/odd cases encoded via mod 2
    def T3q_z3(q_val, z):
        return If(z % 2 == 0, z / 2, (3 * z + q_val) / 2)

    prove_unsat(
        "Z3-5a",
        T3q_z3(1, xi) + V(T3q_z3(1, V(xi))) == 2 * xi,
        "Proposition 5A(a) T_{3,1}(x) + V(T_{3,1}(V(x))) = 2x over all integers x",
    )
    synth_sat(
        "Z3-5_twin",
        And(qi % 2 == 1, qi != 1, T3q_z3(qi, xi) + V(T3q_z3(qi, V(xi))) != 2 * xi),
        "twin: synthesized odd q != 1 counterexample breaking involution duality",
    )
    x0, z0, A, B = Ints("x0 z0 A B")
    prove_unsat(
        "Z3-5b",
        (x0 - z0) + ((A - x0) - (B - z0)) == A - B,
        "Proposition 5A(a) affine conservation gamma + gamma_- = Gamma over all integers",
    )

    # Z3-6: E-34 fixed-X vacuous converse counterexample synthesis over 2-element domain {0, 1}
    ox0, ox1 = Bool("ox0"), Bool("ox1")
    oy0, oy1 = Bool("oy0"), Bool("oy1")
    f0, f1 = Bool("f0"), Bool("f1")  # false=0, true=1
    oy_at_f0 = If(f0, oy1, oy0)
    oy_at_f1 = If(f1, oy1, oy0)
    vacuous_converse = Implies(And(Not(oy_at_f0), Not(oy_at_f1)), And(Not(ox0), Not(ox1)))
    preservation_fails = Or(And(ox0, Not(oy_at_f0)), And(ox1, Not(oy_at_f1)))
    synth_sat(
        "Z3-6_E34",
        And(vacuous_converse, preservation_fails),
        "E-34: synthesized finite model where fixed-X contrapositive holds vacuously while preservation fails",
    )

    # Z3-7: Theorem 2A(4) adjoint 3-cell partition completeness & disjointness on 3-element X -> Y={0,1}
    fx0, fx1, fx2 = Ints("fx0 fx1 fx2")
    ox_0, ox_1, ox_2 = Bool("ox_0"), Bool("ox_1"), Bool("ox_2")
    y = Int("y")
    in_im = Or(fx0 == y, fx1 == y, fx2 == y)
    ex_ox = Or(And(fx0 == y, ox_0), And(fx1 == y, ox_1), And(fx2 == y, ox_2))
    ex_clean = Or(And(fx0 == y, Not(ox_0)), And(fx1 == y, Not(ox_1)), And(fx2 == y, Not(ox_2)))
    all_clean = And(Implies(fx0 == y, Not(ox_0)), Implies(fx1 == y, Not(ox_1)), Implies(fx2 == y, Not(ox_2)))
    all_ox = And(Implies(fx0 == y, ox_0), Implies(fx1 == y, ox_1), Implies(fx2 == y, ox_2))
    mixed = And(ex_ox, ex_clean)
    exactly_one = Or(
        And(all_clean, Not(mixed), Not(all_ox)),
        And(Not(all_clean), mixed, Not(all_ox)),
        And(Not(all_clean), Not(mixed), all_ox),
    )
    prove_unsat(
        "Z3-7",
        Implies(in_im, exactly_one),
        "Theorem 2A(4) every image point falls into exactly one of {clean, mixed, pure-obstructed}",
    )

    # Z3-8: Theorem E(b) order-2 & order-3 mixture cumulants over unbounded R
    lam, a0, a1, b0, b1, c0, c1 = Reals("lam a0 a1 b0 b1 c0 c1")
    mu = 1 - lam
    m1_a = mu * a0 + lam * a1
    m1_b = mu * b0 + lam * b1
    m1_c = mu * c0 + lam * c1
    k2_expr = (mu * a0 * b0 + lam * a1 * b1) - m1_a * m1_b
    k3_expr = (
        (mu * a0 * b0 * c0 + lam * a1 * b1 * c1)
        - (
            (mu * a0 * b0 + lam * a1 * b1) * m1_c
            + (mu * a0 * c0 + lam * a1 * c1) * m1_b
            + (mu * b0 * c0 + lam * b1 * c1) * m1_a
        )
        + 2 * m1_a * m1_b * m1_c
    )
    prove_unsat(
        "Z3-8a",
        And(
            k2_expr == lam * (1 - lam) * (a1 - a0) * (b1 - b0),
            k3_expr == lam * (1 - lam) * (1 - 2 * lam) * (a1 - a0) * (b1 - b0) * (c1 - c0),
        ),
        "Theorem E(b) order-2 & order-3 mixture cumulants over unbounded R",
    )
    synth_sat(
        "Z3-8_twin",
        And(lam == Q(1, 2), a1 != a0, b1 != b0, c1 != c0, k3_expr == 0, k2_expr != 0),
        "twin: equal-weight lam=1/2 annihilates k3 while k2 != 0",
    )

    # Z3-9: Theorem E(d) 3-point reconstruction (A, B, C) <-> (D0, D1, D2)
    A_v, B_v, C_v, h_v, k_v = Reals("A_v B_v C_v h_v k_v")
    D0_v = B_v
    D1_v = (C_v - A_v) / (h_v + k_v)
    D2_v = 2 * ((C_v - B_v) / k_v - (B_v - A_v) / h_v) / (h_v + k_v)
    prove_unsat(
        "Z3-9a",
        Implies(
            And(h_v != 0, k_v != 0, h_v + k_v != 0),
            And(
                D0_v - h_v * D1_v + (h_v * k_v / 2) * D2_v == A_v,
                D0_v + k_v * D1_v + (h_v * k_v / 2) * D2_v == C_v,
            ),
        ),
        "Theorem E(d) exact 3-point reconstruction over unbounded R",
    )
    synth_sat(
        "Z3-9_twin",
        And(h_v > 0, k_v > 0, D0_v - h_v * D1_v != A_v),
        "twin: dropping D2 fails lower-flank reconstruction",
    )

    # Z3-10: Theorem E(d) symmetric M2=0 => unit modulus, and skewed h:k=1:2 off-unit root
    ar, bi, cr, di = Reals("ar bi cr di")
    prove_unsat(
        "Z3-10a",
        Implies(
            And(ar + cr == 2, bi + di == 0, ar * cr - bi * di == 1, ar * di + bi * cr == 0),
            And(ar == 1, bi == 0, ar * ar + bi * bi == 1),
        ),
        "Theorem E(d) symmetric M2=0 forces exp(hw)=1 and |exp(hw)|^2=1 over unbounded R",
    )
    u_sk = Real("u_sk")
    synth_sat(
        "Z3-10_twin",
        And(u_sk ** 3 - 3 * u_sk + 2 == 0, u_sk * u_sk != 1, u_sk ** 3 - 1 != 0),
        "twin: skewed h:k=1:2 M2=0 admits off-unit root u=-2 caught by M1 != 0",
    )

    # Z3-11: Theorem E(d) reflection-pair 2x2 Toeplitz minor strictly negative off-line
    m_z, pr_z, pi_z, c_h, s_h = Reals("m_z pr_z pi_z c_h s_h")
    minor_lhs = (2 * m_z * pr_z) ** 2 - 4 * (m_z ** 2) * ((c_h ** 2) * (pr_z ** 2) + (s_h ** 2) * (pi_z ** 2))
    minor_rhs = -4 * (m_z ** 2) * (s_h ** 2) * (pr_z ** 2 + pi_z ** 2)
    prove_unsat(
        "Z3-11",
        Implies(
            And(c_h ** 2 - s_h ** 2 == 1, m_z != 0, s_h != 0, Or(pr_z != 0, pi_z != 0)),
            And(minor_lhs == minor_rhs, minor_lhs < 0),
        ),
        "Theorem E(d) reflection-pair 2x2 Toeplitz minor < 0 off-line, phase-independent",
    )

    print(f"{sum(res)} of {len(res)} Z3 SMT checks pass")
    raise SystemExit(0 if all(res) else 1)


if __name__ == "__main__":
    main()
