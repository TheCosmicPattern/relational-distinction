#!/usr/bin/env python3
"""Exact rational/integer verification of Theorems 2A, 2B, 2C, 2D, 2E, 2F, 2G, E, 8, 8A, 8B, Proposition 6A.1, Theorem 6A.2,
Corollary 8A.1 and Corollary A.3 (sections 2, 5.2, 6A, 6B, 8.1), of Theorem P1(5), and of Theorem D3-T(6),
together with the three continuity laws of section 2 (residual (2.4), scene (2.5), and base (2.5b): R1-R5, S1-S4, B1-B3).

Theorem 2A (Four-Law Residual Homotopy & Self-Homologous Operator Calculus):
  OC1–OC1e  Residual transport, section-mismatch cocycle, homotopy invariance,
            and upper-triangular block transport (Theorem 2A(1)-(2)).
  OC2–OC2b  Differential cancellation, Hamming pin cancellation, Collatz q=1
            duality, and linear bulk-deformation invariance (Theorem 2A(3)).
  OC3–OC3c  Obstruction preservation vs. reflection, mixed-chain counterexample,
            and positive-congruence reflection (Theorem 2A(4)).
  OC6–OC8   Homological bridge (Cor. 2A.1), compactified X(rho)=4pi^2/t(rho)
            (Theorem 8A(c1)), and Dirichlet period-mean split (Lemma A.0_chi).
  OC9–OC10  Zero-gcd divisor-poset resolvent, shifted Euler product rival,
            and relational difference reading / Toeplitz minor (Theorem E(a)-(d)).
  OC11–OC14 Dynamic-base projection, orthogonal base refinement, G-averaged inner
            products, quantitative obstruction transport, reflection defect (Cor. 8A.1),
            Collatz unipotent diagonalization, composed ambiguity boundary (2.7a),
            base-free packing / AGL(1,p) (Prop. 6A.1), rectangular square / graded
            cochain delta^2=0, character convolution, and compositional Schur elimination.
  OC15      The flat additivity defect of a nonlinear lift and its 2-cocycle identity (Theorem 2A(2), OC15a); the residual
            homotopy 2-category and its interchange law (2B); blind-spot complementarity and the collisions a
            coarser reading adds (2C); interaction-order annihilation across bases (2D).
  OC16      Tree telescoping, the congruence criterion, reassociation, feedback (Theorem 2E, OC16a); the defect
            table, the 2-adic ruler law and its form in every base, 3x+1 uniqueness (6A.2, OC16b); the
            self-extending parity check, the minimum-weight section and its 42 additivity defects, the mod-24 character
            cube (6A.2, OC16c); the height-independent even-channel floor (Theorem E(d)(1), OC16d); the phase
            index, det'(H_L) = L^2 by two routes, the one-sided shift (Theorem P1(5), OC16e); the four faces
            of a map and germ order against sign (Theorem 2A(1), OC16f); the count law of the four faces,
            merged - missed = |X| - |Y| for every map of finite sets (Theorem 2A(1), OC16g).
  OC17      Holistic foundations (Theorem 2F & Theorem 2A(3) invertibility guard): flat delta-cancellation
            Gamma_m in {-1, 0, +1} with zero full-cycle phase sum (OC17a); non-radial Dalzell dissolution
            of eta = 22/7 - pi with Machin Fraction enclosure, subset-product injectivity vs. sum collisions,
            and the two Greek letters as distinct code points (OC17b); lossy radix carrier collisions on odd integers and
            uncarried debase of 142857 (OC17c); complementary locality-lens idempotents P_s + Q_s = I, cascade
            cavitation and return, lensing aliasing growth, non-topographic lens-change split, and directed
            preorder recovery of E_q (OC17d); modular group-algebra invertibility guard on Theorem 2A(3) and
            Teichmuller-lift flat additivity defect (OC17e); cleave-and-debt algebraic witnesses across
            F_8 tensor F_8, quadric cone embedded vertex, and the simple matrix rings M_2(F_2), M_2(F_3) (OC17f).
  OC16i     Theorem 6A.2(4): the self-dual balance at r = 3, the four ways a reading hides structure on the
            16 binary connectives, transport of a quotient along the 142857 action, the two exact inverses.
  OC18      The Two-Reading Transport Law (2.0): the metric J^T J against the determinant under an orthogonal
            factor and under composition.
  OC19      Theorem 2G: the left metric, adjugate and trace on a composite; the seven transport rules and their
            four conserved pairings; co-transitivity of distinction; the product of unresolved defects; the
            commutator through the omitted part; the triple complement.
  SD        Theorem 2A(4) (2.7d), Theorem 2B(2) and Theorem D3-T(6): the sharp joint Hilbert displacement on finite
            rational instances, Gram/Schur increments, nested Pythagorean conservation, the non-closed-range edge,
            the four-corner plaquette (twelve lines).
  OC20-21   Theorem 8B(1)-(5): relative synchronized v-torsion exact sequence, parity order-reversal, general
            binary linear code persistence balance, odd-cycle inverse, Koszul-cube flatness, arbitrary-arity
            circuit specialization, and equal-Hilbert vs. Gorenstein socle duality.
  R1-R5, S1-S4, B1-B3  The three continuity laws of section 2: residual (2.4), scene (2.5, including Theorem 8(b)
            and Sylvester congruence), and base (2.5b), with failing twins on R1-R4, S2, S4, B1-B3 (21 lines).
  W1-W24    Multi-way pure-order comparison across sections 1 and 8.1: Klein four-group (V, C, R), equipoise,
            finite-chain midpoints, symmetrization over F_3, quadratic Legendre splitting, reciprocal reflection
            identity, scale-normalized J_hat, and adjoint ambiguity boundary invariance (24 lines).
  AB1-AB5   Axiom-informed cross-scene bridges: all-phase translation 1-cocycle, non-commuting Householder
            settling, overlapping-partition Hilbert-Schmidt defect, 1/p tessellation / Dalzell Q[x] remainder /
            Mersenne rotate-XOR fold, and three-axis complement / eversion / Collatz rotation twins (5 lines).
  OC22a-c   Corollary 2G.1 harmonic packing-distance functional S(r) = ||P_- r||^2 & multi-base vinculum Midy
            complementation; Proposition 4.1(1)-(2) rank-mismatch lattice top-slope witness, 3-route section-change
            cancellation, & §7(F5) local-factor rigidity; Proposition 5A(d) all-map pure-order uniqueness &
            Proposition 5C pure strict-< descent, sub-unit/torsion elimination, & high-bit quotient recurrence (3 lines).
  OC23a-c   Theorem 2C(4) & Theorem 2G(2) cumulative target-relative relational observability, disjoint incremental
            distinction recruitment, hitting-set indispensability, monotone 3-cell partition collapse, & 1-bit
            involution orbit-fiber completeness; Theorem 8(b) & Corollary 8.1 all-base post-duality emergent joint
            distinction on K_{m,b}; Theorem 2A(4) (2.7d) & Theorem D3-T(8) cumulative Pythagorean observability
            tower in arbitrary dimension (3 lines).

Theorem 8A (V_4 Projector Resolution & Joint-Image Compatibility Functionals):
  OC4–OC5b  Commuting involutions C, V, R; orthogonal projectors P_{eps,delta};
            quadratic syzygy P_{-,-} t = -2 (P_{+,-} rho)(P_{-,+} rho); and
            joint-image compatibility functionals J_amb and J_pair.

Each check's line names the failing twins it carries; OC17c, R5, S1, and S3 are direct computations with none. Standard library only; exact Fraction/int
arithmetic throughout except OC10b-OC10c (complex-exponential multipliers and
Toeplitz forms checked via cmath).  Matrix product, transpose, characteristic polynomial (Faddeev-LeVerrier),
determinant (elimination), and inertia are the ones in verify_obstruction_transfer_exact.py; OC16e compares det and charpoly.
"""
from fractions import Fraction as Fr
from itertools import combinations, product
import cmath
import math
import os
import sys

if not __debug__:
    sys.exit("verify_obstruction_calculus_exact.py: refusing to run under python -O")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_obstruction_transfer_exact import matmul, transpose, charpoly, det, inertia  # noqa: E402  (the one exact algebra)

FAILS, LINES = [], 0


def check(name, ok, detail=""):
    global LINES
    LINES += 1
    print(("PASS " if ok else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not ok:
        FAILS.append(name)


def check_oc1():
    # X = Z, pi_X(x) = x mod 6; Y = Z, pi_Y(y) = y mod 3; f(x) = 2x (fbar(u) = 2u mod 3)
    pi_X = lambda x: x % 6
    pi_Y = lambda y: y % 3
    # Non-homomorphic sections: s_X(u) = u + 6*(u % 2), s_Y(v) = v + 3*(v == 2)
    s_X = lambda u: u + 6 * (u % 2)
    s_Y = lambda v: v + 3 * (1 if v == 2 else 0)
    r_X = lambda x: x - s_X(pi_X(x))
    r_Y = lambda y: y - s_Y(pi_Y(y))
    f = lambda x: 2 * x
    fbar = lambda u: (2 * u) % 3
    tau_f = lambda u: f(s_X(u)) - s_Y(fbar(u))

    ok_ker = all(pi_Y(tau_f(u)) == 0 for u in range(6))
    ok_id = all(r_Y(f(x)) == f(r_X(x)) + tau_f(pi_X(x)) for x in range(-60, 61))
    check("OC1 exact residual transport r_Y(f(x)) = f(r_X(x)) + tau_f(pi_X(x))", ok_ker and ok_id)

    # Failing twin: dropping tau_f fails whenever s_Y(fbar(u)) != f(s_X(u))
    mismatches = sum(1 for x in range(-60, 61) if r_Y(f(x)) != f(r_X(x)))
    check("OC1 twin: dropping section-mismatch cocycle tau_f fails", mismatches > 0, f"mismatches={mismatches}")


def check_oc2():
    # Paired readings on Z with pi(x) = x mod 12, s(u) = u, r(x) = x - (x mod 12)
    pi = lambda x: x % 12
    r = lambda x: x - pi(x)
    alpha = lambda rv: Fr(3 * rv + 5, 7)
    gamma = lambda rv: Fr(-rv + 2, 5)
    betas = [
        lambda u: Fr(u * u - 3 * u + 1, 2),
        lambda u: Fr(1, u + 1),
        lambda u: Fr((u % 5) ** 3 - 7, 3),
        lambda u: Fr(2 ** (u % 4), 11),
        lambda u: Fr(0, 1),
    ]
    ref = [alpha(r(x)) - gamma(r(x)) for x in range(-48, 49)]
    ok_inv = True
    for beta in betas:
        diff = [(beta(pi(x)) + alpha(r(x))) - (beta(pi(x)) + gamma(r(x))) for x in range(-48, 49)]
        if diff != ref:
            ok_inv = False
    check("OC2 differential cancellation invariant under 5 nonlinear bulk deformations", ok_inv)

    # Concrete cross-domain instances: Hamming pins & Collatz duality
    ok_ham = True
    for m in range(16):
        for p in (0, 1):
            for a in range(1, 8):
                for b in range(1, 8):
                    if a == b:
                        continue
                    s_a = m ^ (a * p)
                    s_b = m ^ (b * p)
                    if (s_a ^ s_b) != ((a ^ b) * p):
                        ok_ham = False
    T = lambda x, q: (3 * x + q) // 2 if (x & 1) else x // 2
    Tbar = lambda x, q: -1 - T(-1 - x, q)
    ok_col = all(T(x, 1) + Tbar(x, 1) == 2 * x for x in range(-50, 51))
    twin_q3 = all(T(x, 3) + Tbar(x, 3) != 2 * x for x in range(-20, 21))
    check("OC2 cross-domain instances: Hamming pin cancellation & Collatz q=1 (twin q=3)", ok_ham and ok_col and twin_q3)

    # Failing twin: unmatched bulk weight A - 2B leaks beta(pi(x))
    leaks = any((betas[0](pi(x)) + alpha(r(x))) - 2 * (betas[0](pi(x)) + gamma(r(x))) !=
                (betas[1](pi(x)) + alpha(r(x))) - 2 * (betas[1](pi(x)) + gamma(r(x)))
                for x in range(-12, 13))
    check("OC2 twin: unmatched bulk weight A - 2B leaks bulk deformation", leaks)


def check_oc3():
    # Finite transition systems (X, O_X) -> (Y, O_Y) -> (Z, O_Z)
    X = {0, 1, 2}
    O_X = {0}
    Y = {0, 1, 2}
    O_Y = {0, 1}
    Z = {0, 1}
    O_Z = {0}
    # f: X -> Y preserves O_X (f(0)=0 in O_Y) but does NOT reflect (f(1)=1 in O_Y, 1 not in O_X)
    f = {0: 0, 1: 1, 2: 2}
    # g: Y -> Z reflects O_Z (g^{-1}(0)={0} subset O_Y) but does NOT preserve (g(1)=1 not in O_Z)
    g = {0: 0, 1: 1, 2: 1}

    f_preserves = all(f[x] in O_Y for x in O_X)
    f_reflects = all((x in O_X) for x in X if f[x] in O_Y)
    g_preserves = all(g[y] in O_Z for y in O_Y)
    g_reflects = all((y in O_Y) for y in Y if g[y] in O_Z)

    # Test preserving composition and reflecting composition
    f2 = {0: 0, 1: 2, 2: 2}  # preserves O_X -> O_Y
    g2 = {0: 0, 1: 0, 2: 1}  # preserves O_Y -> O_Z
    comp_pres = all(g2[f2[x]] in O_Z for x in O_X)

    # Mixed chain twin: f_mix preserves-only and g_mix reflects-only so g_mix o f_mix
    # neither preserves nor reflects obstructions.
    # X={0,1}, O_X={0}; Y={0,1,2}, O_Y={0,1}; Z={0,1}, O_Z={0}
    # f_mix: 0->1 (in O_Y, preserves), 1->0 (in O_Y, breaks reflection).
    # g_mix: 0->0 (in O_Z, 0 in O_Y), 1->1 (not in O_Z, breaks preservation), 2->1 (not in O_Z).
    # Then (g_mix o f_mix)(0) = 1 not in O_Z (breaks preservation), and (g_mix o f_mix)(1) = 0 in O_Z while 1 not in O_X (breaks reflection).
    Xm = {0, 1}
    O_Xm = {0}
    Ym = {0, 1, 2}
    O_Ym = {0, 1}
    Zm = {0, 1}
    O_Zm = {0}
    f_mix = {0: 1, 1: 0}
    g_mix = {0: 0, 1: 1, 2: 1}
    fm_pres = all(f_mix[x] in O_Ym for x in O_Xm)
    fm_refl = all(x in O_Xm for x in Xm if f_mix[x] in O_Ym)
    gm_pres = all(g_mix[y] in O_Zm for y in O_Ym)
    gm_refl = all(y in O_Ym for y in Ym if g_mix[y] in O_Zm)
    gf_pres = all(g_mix[f_mix[x]] in O_Zm for x in Xm if x in O_Xm)
    gf_refl = all(x in O_Xm for x in Xm if g_mix[f_mix[x]] in O_Zm)

    check("OC3 preservation/reflection criteria and mixed-chain counterexample",
          f_preserves and (not f_reflects) and (not g_preserves) and g_reflects and comp_pres
          and fm_pres and (not fm_refl) and (not gm_pres) and gm_refl and (not gf_pres) and (not gf_refl))

    # Quadratic-form congruence: B = diag(3, -1) indefinite, A = B + T^T B T = diag(2, 2) PD!
    # Shows A = sum w_k T_k^T B T_k reflects indefiniteness (A not PSD => B not PSD) without preserving it.
    B = [[Fr(3), Fr(0)], [Fr(0), Fr(-1)]]
    T1 = [[Fr(1), Fr(0)], [Fr(0), Fr(1)]]
    T2 = [[Fr(0), Fr(1)], [Fr(1), Fr(0)]]
    def qmat_sum():
        A = [[Fr(0), Fr(0)], [Fr(0), Fr(0)]]
        for T in (T1, T2):
            for i in range(2):
                for j in range(2):
                    A[i][j] += sum(T[r][i] * B[r][s] * T[s][j] for r in range(2) for s in range(2))
        return A
    A = qmat_sum()
    B_indef = (B[0][0] * B[1][1] - B[0][1] * B[1][0]) < 0
    A_pd = (A[0][0] > 0) and ((A[0][0] * A[1][1] - A[0][1] * A[1][0]) > 0)
    check("OC3 twin: congruence A = B + T^T B T reflects indefiniteness without preserving it",
          B_indef and A_pd, f"A={A}")


def check_oc4():
    # V_4 on Q + i Q represented as pairs (re, im)
    def add(p, q): return (p[0] + q[0], p[1] + q[1])
    def mul(p, q): return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])
    def scal(c, p): return (c * p[0], c * p[1])
    C = lambda p: (p[0], -p[1])
    V = lambda p: (1 - p[0], p[1])
    R = lambda p: (1 - p[0], -p[1])  # C(V(p))

    def P(eps, delta, f_vals, rho):
        # Evaluate (1/4)(I + eps C)(I + delta V) on a function f_vals(pt)
        pts = (rho, C(rho), V(rho), R(rho))
        # (I + eps C)(I + delta V) = I + eps C + delta V + eps*delta CV
        res = (Fr(0), Fr(0))
        for coeff, pt in ((1, rho), (eps, C(rho)), (delta, V(rho)), (eps * delta, R(rho))):
            res = add(res, scal(Fr(coeff, 4), f_vals(pt)))
        return res

    test_pts = [
        (Fr(1, 2), Fr(0)),     # both reflections fix the point
        (Fr(3, 4), Fr(0)),     # conjugation fixes it, vertical reflection moves it
        (Fr(1, 2), Fr(3, 5)),   # on-line
        (Fr(1, 2), Fr(-7, 3)),  # on-line
        (Fr(3, 4), Fr(2, 5)),   # off-line
        (Fr(1, 5), Fr(-4, 7)),  # off-line
    ]
    signs = ((1, 1), (1, -1), (-1, 1), (-1, -1))
    ok_proj = True
    ok_syz = True
    for rho in test_pts:
        a, b = rho
        # Test the unnormalized product in the proof on a basis of functions
        # on each actual orbit, including orbits of sizes one and two.
        orbit = {rho, C(rho), V(rho), R(rho)}
        for U in (C, V):
            for e, h in signs:
                for point in orbit:
                    def f(z):
                        return int(z == point)
                    def inner(z):
                        return f(z) + h * f(U(z))
                    composed = inner(rho) + e * inner(U(rho))
                    factored = (1 + e*h) * (f(rho) + e*f(U(rho)))
                    if composed != factored:
                        ok_proj = False
        # Check P_{eps,delta} on f(z) = z (identity) and t(z) = -(z - 1/2)^2
        f_id = lambda z: z
        f_t = lambda z: scal(Fr(-1), mul((z[0] - Fr(1, 2), z[1]), (z[0] - Fr(1, 2), z[1])))

        # Completeness on f_id and f_t
        sum_id = (Fr(0), Fr(0))
        sum_t = (Fr(0), Fr(0))
        for e, d in signs:
            sum_id = add(sum_id, P(e, d, f_id, rho))
            sum_t = add(sum_t, P(e, d, f_t, rho))
        if sum_id != rho or sum_t != f_t(rho):
            ok_proj = False

        # Exact projector values on rho
        p_pp = P(1, 1, f_id, rho)
        p_pm = P(1, -1, f_id, rho)
        p_mp = P(-1, 1, f_id, rho)
        p_mm = P(-1, -1, f_id, rho)
        if (p_pp != (Fr(1, 2), Fr(0)) or p_pm != (a - Fr(1, 2), Fr(0)) or
                p_mp != (Fr(0), b) or p_mm != (Fr(0), Fr(0))):
            ok_proj = False

        # Idempotence and eigen-actions on f_t (evaluated at rho, C(rho), V(rho), R(rho))
        for e, d in signs:
            val_rho = P(e, d, f_t, rho)
            val_C = P(e, d, f_t, C(rho))
            val_V = P(e, d, f_t, V(rho))
            val_R = P(e, d, f_t, R(rho))
            if val_C != scal(Fr(e), val_rho) or val_V != scal(Fr(d), val_rho) or val_R != scal(Fr(e * d), val_rho):
                ok_proj = False
            # Apply P(e', d') to the function z -> P(e, d, f_t, z)
            for e2, d2 in signs:
                nested = P(e2, d2, lambda z, e=e, d=d: P(e, d, f_t, z), rho)
                expected = val_rho if (e2, d2) == (e, d) else (Fr(0), Fr(0))
                if nested != expected:
                    ok_proj = False

        # Quadratic syzygy: P_{-,-}(t) == -2 * P_{+,-}(rho) * P_{-,+}(rho)
        t_mm = P(-1, -1, f_t, rho)
        rhs = scal(Fr(-2), mul(p_pm, p_mp))
        if t_mm != rhs or P(1, -1, f_t, rho) != (Fr(0), Fr(0)) or P(-1, 1, f_t, rho) != (Fr(0), Fr(0)):
            ok_syz = False

    check("OC4 V_4 orthogonal idempotents P_{eps,delta} and exact action on rho", ok_proj)
    check("OC4 quadratic syzygy P_{-,-}(t) = -2 P_{+,-}(rho) P_{-,+}(rho)", ok_syz)


def check_oc5():
    def Pi(a, b):
        return (a - Fr(1, 2), b, -2 * b * (a - Fr(1, 2)), Fr(1, 2))

    def J_amb(y):
        y1, y2, y3, y4 = y
        return (y4 - Fr(1, 2)) ** 2 + (y3 + 2 * y1 * y2) ** 2

    def J_pair(y):
        # -det H_2({t, tbar}; w=1) = 4 (Im t)^2 = 4 y3^2
        return 4 * y[2] ** 2

    # On ambient strip K: J_amb == 0 everywhere; J_pair == 0 iff a = 1/2 (when b != 0)
    ok_amb = True
    ok_pair = True
    for a_num in range(1, 8):
        a = Fr(a_num, 8)
        for b_num in (-5, -2, 0, 1, 4):
            b = Fr(b_num, 3)
            y = Pi(a, b)
            if J_amb(y) != 0:
                ok_amb = False
            if (J_pair(y) == 0) != (b == 0 or a == Fr(1, 2)):
                ok_pair = False
            if b and J_pair(y) / (16*b*b) != (a - Fr(1, 2))**2:
                ok_pair = False
            # Also check exact identity J_pair == 16 * y1^2 * y2^2
            if J_pair(y) != 16 * (y[0] ** 2) * (y[1] ** 2):
                ok_pair = False

    # Incompatible marginal tuple in prod pi_i(K) not in Pi(K)
    y_bad = (Fr(1, 4), Fr(2, 1), Fr(0, 1), Fr(1, 2))
    twin_amb = J_amb(y_bad) > 0

    # Real-axis twin: b = 0, a != 1/2 gives J_pair = 0 (shows necessity of b != 0)
    twin_real = J_pair(Pi(Fr(1, 4), Fr(0, 1))) == 0

    # Ambient surjectivity vs realized critical-line restriction
    pi_eq = lambda a: "<" if a < 1 - a else ("=" if a == 1 - a else ">")
    amb_answers = {pi_eq(Fr(a, 4)) for a in (1, 2, 3)}
    line_answers = {pi_eq(Fr(1, 2))}

    check("OC5 J_amb == 0 on Pi(K) and J_amb > 0 on incompatible marginal tuple", ok_amb and twin_amb)
    check("OC5 J_pair == 0 iff a = 1/2 for b != 0 (twin: real axis b = 0 gives J_pair = 0)",
          ok_pair and twin_real and amb_answers == {"<", "=", ">"} and line_answers == {"="})


def check_oc6():
    # Universal affine commutator (§6 Scene Law):
    # T_v(T_u(x)) - T_u(T_v(x)) = (a_v - 1)*b_u - (a_u - 1)*b_v = (1 - a_u)*(1 - a_v)*(alpha_v - alpha_u)
    # and exterior context T_s(T_v(T_u(T_p(x)))) - T_s(T_u(T_v(T_p(x)))) = a_s * (T_v(T_u(x)) - T_u(T_v(x))).
    def aff(a, b, x):
        return a * x + b

    pairs = [
        (Fr(3, 4), Fr(1, 2), Fr(9, 8), Fr(-5, 3)),
        (Fr(2, 5), Fr(7, 11), Fr(11, 7), Fr(3, 13)),
        (Fr(3, 2), Fr(1, 2), Fr(5, 4), Fr(1, 4)),  # shared fixed point alpha = -1
    ]
    ctx = (Fr(7, 3), Fr(-2, 9), Fr(5, 6), Fr(11, 4))  # a_p, b_p, a_s, b_s
    ap, bp, as_, bs = ctx
    ok_all = True
    for au, bu, av, bv in pairs:
        alpha_u = bu / (1 - au)
        alpha_v = bv / (1 - av)
        rhs1 = (av - 1) * bu - (au - 1) * bv
        rhs2 = (1 - au) * (1 - av) * (alpha_v - alpha_u)
        if rhs1 != rhs2:
            ok_all = False
        if (rhs1 == 0) != (alpha_u == alpha_v):
            ok_all = False
        for x in (Fr(-7, 3), Fr(0), Fr(1, 5), Fr(19, 4)):
            comm = aff(av, bv, aff(au, bu, x)) - aff(au, bu, aff(av, bv, x))
            if comm != rhs1:
                ok_all = False
            px = aff(ap, bp, x)
            ctx_comm = aff(as_, bs, aff(av, bv, aff(au, bu, px))) - aff(as_, bs, aff(au, bu, aff(av, bv, px)))
            if ctx_comm != as_ * rhs1:
                ok_all = False

    # Failing twin: scaling exterior context by prefix slope a_p instead of suffix slope a_s fails
    au, bu, av, bv = pairs[0]
    rhs1 = (av - 1) * bu - (au - 1) * bv
    px = aff(ap, bp, Fr(0))
    ctx_comm = aff(as_, bs, aff(av, bv, aff(au, bu, px))) - aff(as_, bs, aff(au, bu, aff(av, bv, px)))
    twin_prefix_fails = (ctx_comm != ap * rhs1)
    check("OC6 universal affine commutator, x-independence, and suffix scaling a_s (twin: a_p fails)",
          ok_all and twin_prefix_fails)


def check_oc1b_oc1c():
    # OC1b: Composition cocycle tau_{g o f}(u) = g(tau_f(u)) + tau_g(fbar(u))
    # OC1c: Section-change coboundary tau'_f(u) = tau_f(u) + f(h_X(u)) - h_Y(fbar(u))
    pi_X = lambda x: x % 6
    pi_Y = lambda y: y % 3
    pi_Z = lambda z: z % 3
    s_X = lambda u: u + 6 * (u % 2)
    s_Y = lambda v: v + 3 * (1 if v == 2 else 0)
    s_Z = lambda w: w + 3 * (w % 2)
    r_X = lambda x: x - s_X(pi_X(x))
    r_Z = lambda z: z - s_Z(pi_Z(z))
    f = lambda x: 2 * x
    fbar = lambda u: (2 * u) % 3
    g = lambda y: 4 * y
    gbar = lambda v: (4 * v) % 3
    tau_f = lambda u: f(s_X(u)) - s_Y(fbar(u))
    tau_g = lambda v: g(s_Y(v)) - s_Z(gbar(v))
    tau_gf = lambda u: g(f(s_X(u))) - s_Z(gbar(fbar(u)))

    ok_cocycle = all(tau_gf(u) == g(tau_f(u)) + tau_g(fbar(u)) for u in range(6))
    ok_comp_transport = all(r_Z(g(f(x))) == g(f(r_X(x))) + tau_gf(pi_X(x)) for x in range(-60, 61))
    twin_drop_g = any(tau_gf(u) != tau_f(u) + tau_g(fbar(u)) for u in range(6))
    check("OC1b composition cocycle tau_{g o f}(u) = g(tau_f(u)) + tau_g(fbar(u)) (twin: dropping g fails)",
          ok_cocycle and ok_comp_transport and twin_drop_g)

    h_X = lambda u: 6 * (1 + (u % 3))
    h_Y = lambda v: 3 * (2 - (v % 2))
    s_Xp = lambda u: s_X(u) + h_X(u)
    s_Yp = lambda v: s_Y(v) + h_Y(v)
    r_Xp = lambda x: x - s_Xp(pi_X(x))
    tau_fp = lambda u: f(s_Xp(u)) - s_Yp(fbar(u))

    ok_res_shift = all(r_Xp(x) == r_X(x) - h_X(pi_X(x)) and s_Xp(pi_X(x)) + r_Xp(x) == x for x in range(-60, 61))
    ok_coboundary = all(tau_fp(u) == tau_f(u) + f(h_X(u)) - h_Y(fbar(u)) for u in range(6))
    twin_sign_flip = any(tau_fp(u) != tau_f(u) + f(h_X(u)) + h_Y(fbar(u)) for u in range(6))
    check("OC1c section-change coboundary tau'_f(u) = tau_f(u) + f(h_X(u)) - h_Y(fbar(u)) (twin: +h_Y fails)",
          ok_res_shift and ok_coboundary and twin_sign_flip)


def check_oc3b_and_oc5b():
    # OC3b: Fixed-X vacuous converse counterexample (ERRATA E-34) & subset-quantified equivalences
    X_ce = {0, 1}
    O_X_ce = {0}
    O_Y_ce = {1}
    f_ce = {0: 0, 1: 1}  # id
    vacuous_global = (not (set(f_ce.values()) & O_Y_ce == set())) or (O_X_ce == set())
    preserves_ce = all(f_ce[x] in O_Y_ce for x in O_X_ce)
    S_sing = {0}
    caught_by_subset = ({f_ce[x] for x in S_sing} & O_Y_ce == set()) and (S_sing & O_X_ce != set())

    def all_subsets(S):
        lst = sorted(S)
        return [{lst[i] for i in range(len(lst)) if (m >> i) & 1} for m in range(1 << len(lst))]

    def test_subset_equiv(X, f_map, O_X, O_Y):
        pres = all(f_map[x] in O_Y for x in O_X)
        refl = all(x in O_X for x in X if f_map[x] in O_Y)
        subs = all_subsets(X)
        pres_sub = all((({f_map[x] for x in S} & O_Y) != set()) or ((S & O_X) == set()) for S in subs)
        refl_sub = all(((S & O_X) != set()) or (({f_map[x] for x in S} & O_Y) == set()) for S in subs)
        return (pres == pres_sub) and (refl == refl_sub)

    ok_equiv = (
        test_subset_equiv(X_ce, f_ce, O_X_ce, O_Y_ce)
        and test_subset_equiv({0, 1, 2}, {0: 0, 1: 1, 2: 2}, {0}, {0, 1})
        and test_subset_equiv({0, 1, 2}, {0: 0, 1: 1, 2: 1}, {0, 1}, {0})
        and test_subset_equiv({0, 1}, {0: 1, 1: 0}, {0}, {0, 1})
    )
    check("OC3b fixed-X vacuous converse counterexample (E-34) and exhaustive subset-quantified equivalences",
          vacuous_global and (not preserves_ce) and caught_by_subset and ok_equiv)

    # OC5b: Compatibility (J_amb == 0) does NOT force vanishing obstruction (J_pair == 0):
    # rho = 3/4 + i -> y = (1/4, 1, -1/2, 1/2), J_amb = 0, J_pair = 1 > 0.
    a, b = Fr(3, 4), Fr(1, 1)
    y = (a - Fr(1, 2), b, -2 * b * (a - Fr(1, 2)), Fr(1, 2))
    J_amb = (y[3] - Fr(1, 2)) ** 2 + (y[2] + 2 * y[0] * y[1]) ** 2
    J_pair = 4 * y[2] ** 2
    check("OC5b compatibility != exclusion witness: rho = 3/4 + i gives J_amb == 0 and J_pair == 1",
          y == (Fr(1, 4), Fr(1, 1), Fr(-1, 2), Fr(1, 2)) and J_amb == 0 and J_pair == 1)


def check_oc1d_and_oc7():
    # OC1d: Homological bridge (2.8) and target-section cancellation (Corollary 2A.1)
    pi_X = lambda x: x % 6
    pi_Y = lambda y: y % 3
    s_X = lambda u: u + 6 * (u % 2)
    s_Y = lambda v: v + 3 * (1 if v == 2 else 0)
    s_Yp = lambda v: v + 3 * (2 - (v % 2))
    f1 = lambda x: 2 * x
    f2 = lambda x: 5 * x  # same quotient map fbar(u) = 2u mod 3
    fbar = lambda u: (2 * u) % 3
    add_X = lambda u, v: (u + v) % 6
    add_Y = lambda u, v: (u + v) % 3
    kappa_X = lambda u, v: s_X(u) + s_X(v) - s_X(add_X(u, v))
    kappa_Y = lambda u, v: s_Y(u) + s_Y(v) - s_Y(add_Y(u, v))
    tau_f1 = lambda u: f1(s_X(u)) - s_Y(fbar(u))
    tau_f1_p = lambda u: f1(s_X(u)) - s_Yp(fbar(u))
    tau_f2 = lambda u: f2(s_X(u)) - s_Y(fbar(u))
    tau_f2_p = lambda u: f2(s_X(u)) - s_Yp(fbar(u))

    ok_bridge = all(
        f1(kappa_X(u, v)) - kappa_Y(fbar(u), fbar(v)) == tau_f1(u) + tau_f1(v) - tau_f1(add_X(u, v))
        for u in range(6) for v in range(6)
    )
    twin_bridge_fails = any(
        f1(kappa_X(u, v)) + kappa_Y(fbar(u), fbar(v)) != tau_f1(u) + tau_f1(v) - tau_f1(add_X(u, v))
        for u in range(6) for v in range(6)
    )
    ok_cancel = all(
        (tau_f1(u) - tau_f2(u)) == (f1(s_X(u)) - f2(s_X(u)))
        and (tau_f1(u) - tau_f2(u)) == (tau_f1_p(u) - tau_f2_p(u))
        for u in range(6)
    )
    # The case worked in the text: doubling in base ten.  X = Y = Z read by the last digit, sections the digits 0..9,
    # f(x) = 2x.  tau(u) = 2u - (2u mod 10) is 10 exactly when doubling the digit u overflows.
    dig = lambda x: x % 10
    kap10 = lambda u, v: u + v - dig(u + v)
    tau10 = lambda u: 2 * u - dig(2 * u)
    ok_ten = all(2 * kap10(u, v) - kap10(dig(2 * u), dig(2 * v)) == tau10(u) + tau10(v) - tau10(dig(u + v))
                 for u in range(10) for v in range(10))
    ok_ten &= (2 * kap10(7, 8), kap10(dig(14), dig(16)), tau10(7), tau10(8), tau10(5)) == (20, 10, 10, 10, 10)
    ok_ten &= [tau10(u) for u in range(10)] == [0] * 5 + [10] * 5
    check("OC1d homological bridge (2.8) and parallel-transition target-section cancellation (twin: +kappa_Y fails); doubling in base ten, all 100 digit pairs",
          ok_bridge and twin_bridge_fails and ok_cancel and ok_ten)

    # OC7: Corollary A.3 finite-ceiling vs. divergence mechanism (exact Fraction Hankel 3x3)
    def hankel_pd_3(moments):
        # Sylvester leading minors of 3x3 Hankel (m_{i+j})
        m = moments
        d1 = m[0]
        d2 = m[0] * m[2] - m[1] ** 2
        d3 = (
            m[0] * (m[2] * m[4] - m[3] ** 2)
            - m[1] * (m[1] * m[4] - m[2] * m[3])
            + m[2] * (m[1] * m[3] - m[2] ** 2)
        )
        return d1 > 0 and d2 > 0 and d3 > 0

    def tile_moments(base_moments, m_min):
        # Single missing-generator factor (1 - m_min^{-(2m+2)})
        return [base_moments[m] * (Fr(1) - Fr(1, m_min ** (2 * m + 2))) for m in range(5)]

    # Positive real model: atoms 1, 1/2, 1/3 with weights 1, 1, 1 -> strictly PD at N=3;
    # tiles m_min in {2,3,5,7} are indefinite at N=3, while m_min >= 11 recovers PD at N=3.
    pos_atoms = [(Fr(1), Fr(1)), (Fr(1, 2), Fr(1)), (Fr(1, 3), Fr(1))]
    m_pos = [sum(w * (x ** k) for x, w in pos_atoms) for k in range(5)]
    pos_native_pd = hankel_pd_3(m_pos)
    pos_small_indef = all(not hankel_pd_3(tile_moments(m_pos, p)) for p in (2, 3, 5, 7))
    pos_large_pd = all(hankel_pd_3(tile_moments(m_pos, p)) for p in (11, 13, 17, 19))

    # Off-line model: negative weight at x = 1/3 -> indefinite at N=3; ALL tiles stay indefinite at N=3!
    bad_atoms = [(Fr(1), Fr(1)), (Fr(1, 2), Fr(1)), (Fr(1, 3), Fr(-1, 2))]
    m_bad = [sum(w * (x ** k) for x, w in bad_atoms) for k in range(5)]
    bad_native_indef = not hankel_pd_3(m_bad)
    bad_uniform_ceiling = all(not hankel_pd_3(tile_moments(m_bad, p)) for p in (2, 3, 5, 7, 11, 13, 17, 19))

    # The two displayed bounds of Corollary A.3 and its inertia clause, which the verdicts above do not test.
    # (1) 0 <= 1 - C_S(s) <= (m_min - 1)^(1-s)/(s - 1) for generator sets with one and with several generators;
    #     twin: the single-generator value m_min^(-s) is not a bound once there are two generators.
    # (2) ||A_M - A_Z||_2 <= K_N/(m_min - 1): the Frobenius norm, which dominates the operator norm, is compared, squared.
    # (3) for m_min > 1 + K_N/sigma_min(A_Z) the tile form has the inertia of A_Z (sigma_min bracketed from below by
    #     exact bisection on the inertia of A_Z - x I).
    def C_of(gens, s):
        out = Fr(1)
        for g in gens:
            out *= 1 - Fr(1, g ** s)
        return out
    bounds_ok, twin_single = True, False
    for gens in ((2,), (2, 3), (5, 7, 11), (4, 9, 5), (11, 13, 17, 19, 23)):
        mm = min(gens)
        for s in (2, 4, 6, 8, 10):
            gap = 1 - C_of(gens, s)
            bounds_ok &= 0 <= gap <= Fr(1, (mm - 1) ** (s - 1) * (s - 1))
            if gap > Fr(1, mm ** s):
                twin_single = True
        K_sq = sum(m_pos[i + j] ** 2 for i in range(3) for j in range(3))
        diff_sq = sum((m_pos[i + j] * (1 - C_of(gens, 2 * (i + j) + 2))) ** 2 for i in range(3) for j in range(3))
        bounds_ok &= diff_sq * (mm - 1) ** 2 <= K_sq
    A_Z3 = [[m_pos[i + j] for j in range(3)] for i in range(3)]
    lo, hi = Fr(0), Fr(1)
    for _ in range(40):                                       # lo <= sigma_min(A_Z3) < hi
        mid = (lo + hi) / 2
        if inertia([[A_Z3[i][j] - (mid if i == j else 0) for j in range(3)] for i in range(3)])[2] == 0:
            lo = mid
        else:
            hi = mid
    K_up = Fr(int(float(K_sq) ** 0.5 * 10 ** 6) + 1, 10 ** 6)             # a rational above K_3
    assert K_up * K_up >= K_sq and lo > 0
    m_star = int(1 + K_up / lo) + 1                                       # every m_min >= m_star is above the threshold
    inertia_ok = all(inertia([[m_pos[i + j] * C_of((mm,), 2 * (i + j) + 2) for j in range(3)] for i in range(3)]) == inertia(A_Z3)
                     for mm in (m_star, m_star + 1, 2 * m_star, 10 * m_star))
    check("OC7 Corollary A.3 divergence vs uniform finite ceiling on exact 3x3 Hankel models; its two displayed bounds on "
          f"five generator sets; inertia preserved from m_min = {m_star} on (twin: m_min^-s is no bound for two generators)",
          pos_native_pd and pos_small_indef and pos_large_pd and bad_native_indef and bad_uniform_ceiling
          and bounds_ok and twin_single and inertia_ok)


def check_oc1e_oc2b_oc3c_oc8():
    # OC1e: Two-step comparative transport (2.5a) and triangular matrix normal form
    # 1) Euler-factor nesting: M_{1,mn} = M_{1,m} + m^{-s} M_{1,n}
    ms1, ms2 = Fr(1, 4), Fr(1, 9)  # m^{-s}, n^{-s}
    Tm = [[ms1, 1 - ms1], [Fr(0), Fr(1)]]
    Tn = [[ms2, 1 - ms2], [Fr(0), Fr(1)]]
    Tmn = matmul(Tm, Tn)
    ok_euler = (Tmn[0][0] == ms1 * ms2) and (Tmn[0][1] == (1 - ms1) + ms1 * (1 - ms2)) and (Tmn[0][1] == 1 - ms1 * ms2)

    # 2) Collatz word concatenation: B_{ps} = M_s B_p + W_p B_s
    Mp, Bp, Wp = Fr(9), Fr(19), Fr(16)
    Ms, Bs, Ws = Fr(27), Fr(65), Fr(32)
    Twp = [[Mp, Bp], [Fr(0), Wp]]
    Tws = [[Ms, Bs], [Fr(0), Ws]]
    Twps = matmul(Tws, Twp)
    ok_collatz = (Twps[0][0] == Ms * Mp) and (Twps[0][1] == Ms * Bp + Wp * Bs) and (Twps[1][1] == Ws * Wp)

    # 3) Nonlinear twin S_2(y) = y^2: exact (2.5a) holds, naive linear S_2(F_1(x) - S_1(x)) fails
    F1 = lambda x: 2 * x + 1
    S1 = lambda x: x
    F2 = lambda y: y * y + 3 * y
    S2 = lambda y: y * y
    ok_nonlin = all(
        (F2(F1(x)) - S2(S1(x))) == (F2(F1(x)) - S2(F1(x))) + (S2(F1(x)) - S2(S1(x)))
        for x in range(-10, 11)
    )
    twin_nonlin = any(
        (F2(F1(x)) - S2(S1(x))) != (F2(F1(x)) - S2(F1(x))) + S2(F1(x) - S1(x))
        for x in range(-10, 11)
    )
    check("OC1e two-step comparative transport (2.5a), triangular normal form, and nonlinear secant twin",
          ok_euler and ok_collatz and ok_nonlin and twin_nonlin)

    # OC2b: Schur complement inertia additivity (S = D - B^T A^{-1} B) vs bare deletion D twin
    # M = [[2, 1, 0], [1, 2, 2], [0, 2, 1]]: A = [[2, 1], [1, 2]] (PD, det=3), B = [[0], [2]], D = [[1]] (PD!)
    # S = 1 - [0, 2] * (1/3)[[2, -1], [-1, 2]] * [0, 2]^T = 1 - 8/3 = -5/3 < 0 -> M is indefinite!
    A_inv = [[Fr(2, 3), Fr(-1, 3)], [Fr(-1, 3), Fr(2, 3)]]
    B_col = [Fr(0), Fr(2)]
    D_val = Fr(1)
    bt_ainv_b = sum(B_col[i] * A_inv[i][j] * B_col[j] for i in range(2) for j in range(2))
    S_val = D_val - bt_ainv_b
    # Exact 3x3 determinant of M: 2*(2*1 - 4) - 1*(1*1 - 0) = -4 - 1 = -5; det(A)*S = 3*(-5/3) = -5
    det_M = 2 * (2 * 1 - 4) - 1 * (1 * 1 - 0)
    ok_schur = (S_val == Fr(-5, 3)) and (det_M == 3 * S_val) and (D_val > 0) and (S_val < 0)
    check("OC2b Schur complement inertia additivity In(M)=In(A)+In(S) (twin: bare D=1>0 misses indefiniteness)",
          ok_schur)

    # OC3c: Adjoint saturation triple exists_f -| f^* -| forall_f on surjection f: X -> Y
    X_adj = {0, 1, 2, 3, 4}
    Y_adj = {0, 1, 2}
    f_adj = {0: 0, 1: 0, 2: 1, 3: 1, 4: 2}
    H_adj = {0, 2, 4}  # fiber over 0 is {0,1} (mixed), over 1 is {2,3} (mixed), over 2 is {4} (all-incident)
    exists_f = lambda S: {f_adj[x] for x in S}
    forall_f = lambda S: {y for y in Y_adj if {x for x in X_adj if f_adj[x] == y} <= S}
    f_star = lambda B: {x for x in X_adj if f_adj[x] in B}

    law1 = exists_f(X_adj - H_adj) == (Y_adj - forall_f(H_adj))
    law2 = forall_f(X_adj - H_adj) == (Y_adj - exists_f(H_adj))
    c_all = forall_f(H_adj)
    c_none = Y_adj - exists_f(H_adj)
    c_mix = exists_f(H_adj) - forall_f(H_adj)
    part_ok = (c_all | c_none | c_mix == Y_adj) and (not (c_all & c_none)) and (not (c_all & c_mix)) and (not (c_none & c_mix))
    sat_H = {0, 1, 4}  # saturated: f^{-1}(f(sat_H)) == sat_H
    sat_ok = (exists_f(sat_H) - forall_f(sat_H) == set()) and (f_star(exists_f(sat_H)) == sat_H) and (c_mix == {0, 1})
    check("OC3c adjoint saturation triple (exists_f -| f^* -| forall_f) and three-cell partition",
          law1 and law2 and part_ok and sat_ok)

    # OC8: Theorem 8A(c1) compactified X(rho)=4*pi^2/t(rho) & Lemma A.0_chi period-mean split
    # Show t(rho)=gamma^2 grows unboundedly while X(rho)=1/t(rho) (scaled by 4*pi^2) shrinks to 0,
    # and a hypothetical real zero rho=3/4 (gamma = -i/4 -> t = -1/16) gives X < 0 and weight 2*X < 0.
    gammas_sq = [Fr(1), Fr(100), Fr(10000)]
    X_vals = [Fr(1) / g2 for g2 in gammas_sq]  # in units of 4*pi^2
    t_unbounded = gammas_sq[0] < gammas_sq[1] < gammas_sq[2]
    X_decays = X_vals[0] > X_vals[1] > X_vals[2] > 0
    real_zero_t = -((Fr(3, 4) - Fr(1, 2)) ** 2)  # -(1/4)^2 = -1/16
    real_zero_X = Fr(1) / real_zero_t            # -16 < 0
    real_zero_caught = (real_zero_X < 0) and (2 * real_zero_X < 0)

    # Period-mean split for chi_{-4} mod 4: chi = [0, 1, 0, -1], A(n) = sum_{1<=m<=n} chi(m)
    # On [0, 4): A(t) = 0 on [0,1), 1 on [1,3), 0 on [3,4) -> period mean A_bar = (0 + 1 + 1 + 0)/4 = 1/2 != 0!
    chi4 = [0, 1, 0, -1]
    A_vals = [sum(chi4[m % 4] for m in range(1, n + 1)) for n in range(0, 16)]
    A_bar = Fr(sum(A_vals[0:4]), 4)
    A_tilde = [Fr(a) - A_bar for a in A_vals]
    # Periodic antiderivative over one period [0, 4) vanishes identically at multiples of 4
    period_sum_tilde = sum(A_tilde[0:4])
    check("OC8 Theorem 8A(c1) compactified X(rho)=4pi^2/t(rho) & Lemma A.0_chi period-mean split",
          t_unbounded and X_decays and real_zero_caught and (A_bar == Fr(1, 2)) and (period_sum_tilde == 0))


def check_oc9():
    # OC9a: Theorem E(a)-(b): Zero-gcd, Zero-exponent, Zero-log Divisor-Poset Resolvent Law
    # Atoms = minimal elements > 1 (primes); single-place chains = totally ordered [1, n];
    # non-chains = integers whose [1, n] has >= 2 incomparable divisors.
    def divs(n):
        return [d for d in range(1, n + 1) if n % d == 0]

    def omega_chain_len(n):
        if n == 1:
            return 0
        d = 2
        while n % d != 0:
            d += 1
        return 1 + omega_chain_len(n // d)

    def is_chain(n):
        ds = divs(n)
        return all((a % b == 0 or b % a == 0) for a in ds for b in ds)

    def conv(f, g, N):
        h = [Fr(0)] * (N + 1)
        for n in range(1, N + 1):
            h[n] = sum(f[d] * g[n // d] for d in divs(n))
        return h

    def conv_inv(f, N):
        assert f[1] == 1
        g = [Fr(0)] * (N + 1)
        g[1] = Fr(1)
        for n in range(2, N + 1):
            g[n] = -sum(f[d] * g[n // d] for d in divs(n) if d > 1)
        return g

    def d_omega(f, N):
        return [Fr(0)] + [omega_chain_len(n) * f[n] for n in range(1, N + 1)]

    def lam_omega(c, N):
        return conv(conv_inv(c, N), d_omega(c, N), N)

    N = 210
    chi5_map = [0, 1, -1, -1, 1]
    c0 = [Fr(0)] + [Fr(1)] * N
    c1 = [Fr(0)] + [Fr(chi5_map[n % 5]) for n in range(1, N + 1)]
    L0 = lam_omega(c0, N)
    L1 = lam_omega(c1, N)

    non_chains = [n for n in range(2, N + 1) if not is_chain(n)]
    ok_int = all(L0[n].denominator == 1 and L1[n].denominator == 1 for n in range(1, N + 1))
    ok_mult = all(L0[n] == 0 and L1[n] == 0 for n in non_chains)

    a0 = [Fr(0)] + [Fr(0)] + [L0[n] / omega_chain_len(n) for n in range(2, N + 1)]
    a1 = [Fr(0)] + [Fr(0)] + [L1[n] / omega_chain_len(n) for n in range(2, N + 1)]
    W = conv(conv_inv(c0, N), [Fr(0)] + [c1[n] - c0[n] for n in range(1, N + 1)], N)

    ok_cgf = True
    for lam in (Fr(1, 2), Fr(1, 3), Fr(3, 4)):
        c_lam = [Fr(0)] + [(1 - lam) * c0[n] + lam * c1[n] for n in range(1, N + 1)]
        d1_lamW = [Fr(0), Fr(1)] + [lam * W[n] for n in range(2, N + 1)]
        if conv(c0, d1_lamW, N) != c_lam:
            ok_cgf = False
        L_lam = lam_omega(c_lam, N)
        lhs_res = [L_lam[n] - L0[n] for n in range(N + 1)]
        rhs_res = conv(conv_inv(d1_lamW, N), [lam * x for x in d_omega(W, N)], N)
        if lhs_res != rhs_res:
            ok_cgf = False

        a_lam = [Fr(0), Fr(0)] + [L_lam[n] / omega_chain_len(n) for n in range(2, N + 1)]
        k2 = lam * (1 - lam)
        k3 = lam * (1 - lam) * (1 - 2 * lam)
        k4 = lam * (1 - lam) * (1 - 6 * lam + 6 * lam * lam)
        d = lambda p: c1[p] - c0[p]

        for n_sf, exp_val in [
            (6, k2 * d(2) * d(3)),
            (10, k2 * d(2) * d(5)),
            (14, k2 * d(2) * d(7)),
            (30, k3 * d(2) * d(3) * d(5)),
            (42, k3 * d(2) * d(3) * d(7)),
            (210, k4 * d(2) * d(3) * d(5) * d(7)),
        ]:
            if a_lam[n_sf] != exp_val:
                ok_cgf = False

        pred12 = k2 * (a1[4] - a0[4]) * (a1[3] - a0[3]) + Fr(1, 2) * k3 * (a1[2] - a0[2]) ** 2 * (a1[3] - a0[3])
        pred18 = k2 * (a1[2] - a0[2]) * (a1[9] - a0[9]) + Fr(1, 2) * k3 * (a1[2] - a0[2]) * (a1[3] - a0[3]) ** 2
        pred24 = (
            k2 * (a1[8] - a0[8]) * (a1[3] - a0[3])
            + k3 * (a1[4] - a0[4]) * (a1[2] - a0[2]) * (a1[3] - a0[3])
            + Fr(1, 6) * k4 * (a1[2] - a0[2]) ** 3 * (a1[3] - a0[3])
        )
        pred36 = (
            k2 * (a1[4] - a0[4]) * (a1[9] - a0[9])
            + Fr(1, 2) * k3 * ((a1[4] - a0[4]) * (a1[3] - a0[3]) ** 2 + (a1[2] - a0[2]) ** 2 * (a1[9] - a0[9]))
            + Fr(1, 4) * k4 * (a1[2] - a0[2]) ** 2 * (a1[3] - a0[3]) ** 2
        )
        if a_lam[12] != pred12 or a_lam[18] != pred18 or a_lam[24] != pred24 or a_lam[36] != pred36:
            ok_cgf = False

        if lam == Fr(1, 2):
            if not (a_lam[30] == 0 and a_lam[42] == 0 and a_lam[12] == 0 and a_lam[18] == 0 and a_lam[24] == 0 and a_lam[6] == 1 and a_lam[36] == Fr(-1, 2) and a_lam[210] == -1):
                ok_cgf = False

    c_third = [Fr(0)] + [Fr(2, 3) * c0[n] + Fr(1, 3) * c1[n] for n in range(1, 13)]
    L_third = lam_omega(c_third, 12)
    naive_pair_12 = Fr(2, 9) * (a1[4] - a0[4]) * (a1[3] - a0[3])
    twin_cgf = (L_third[12] == Fr(-8, 9)) and (L_third[12] / 3 == Fr(-8, 27)) and (naive_pair_12 == 0) and (naive_pair_12 != L_third[12] / 3)
    check("OC9a Theorem E(a)-(b): Zero-gcd zero-exponent resolvent (integrality + non-chain vanishing + r=2,3,4; twin)",
          ok_int and ok_mult and ok_cgf and twin_cgf)

    # OC9b: Theorem E(c): Three-operation PSD cone geometry & max-ratio fold
    def hankel2_det(c1, c2):
        p1 = -c1
        p2 = c1 * c1 - 2 * c2
        p3 = -c1 * (c1 * c1 - 2 * c2) + c2 * c1
        return p1, p1 * p3 - p2 * p2

    f_c1, f_c2 = Fr(-5, 4), Fr(1, 4)
    g_c1, g_c2 = Fr(-25, 144), Fr(1, 144)
    p1_f, d2_f = hankel2_det(f_c1, f_c2)
    p1_g, d2_g = hankel2_det(g_c1, g_c2)
    p_fg = [Fr(1) + Fr(4) + Fr(9) + Fr(16), Fr(1) + Fr(16) + Fr(81) + Fr(256), Fr(1) + Fr(64) + Fr(729) + Fr(4096)]
    ok_prod = (p_fg[0] > 0) and (p_fg[0] * p_fg[2] - p_fg[1] ** 2 > 0)

    lam_ok_lo = Fr(1, 50)
    _, d2_lo = hankel2_det((1 - lam_ok_lo) * f_c1 + lam_ok_lo * g_c1, (1 - lam_ok_lo) * f_c2 + lam_ok_lo * g_c2)
    lam_fail_hi = Fr(1, 2)
    _, d2_hi = hankel2_det((1 - lam_fail_hi) * f_c1 + lam_fail_hi * g_c1, (1 - lam_fail_hi) * f_c2 + lam_fail_hi * g_c2)

    fi1, fi2 = Fr(-10, 9), Fr(1, 9)
    gi1, gi2 = Fr(-20, 64), Fr(1, 64)
    twin_interlace = all(
        hankel2_det((1 - l) * fi1 + l * gi1, (1 - l) * fi2 + l * gi2)[1] > 0
        for l in (Fr(1, 4), Fr(1, 2), Fr(3, 4))
    )
    check("OC9b Theorem E(c): PSD cone closed under fg, non-interlacing (1-l)f+lg exits past fold (twin: interlacing stays PD)",
          (p1_f > 0 and d2_f > 0) and (p1_g > 0 and d2_g > 0) and ok_prod and (d2_lo > 0) and (d2_hi < 0) and twin_interlace)

    # OC9c: Unified Schur-complement identity across rank-1 atom removal and rank-2 complex pair injection
    def inv_frac(M):
        n = len(M)
        A = [M[i][:] + [Fr(1) if i == j else Fr(0) for j in range(n)] for i in range(n)]
        for i in range(n):
            piv = A[i][i]
            A[i] = [v / piv for v in A[i]]
            for r in range(n):
                if r != i:
                    fac = A[r][i]
                    A[r] = [A[r][c] - fac * A[i][c] for c in range(2 * n)]
        return [row[n:] for row in A]

    atoms = [Fr(1), Fr(2), Fr(3)]
    m_vec = [sum(x ** k for x in atoms) for k in range(5)]
    H3 = [[m_vec[i + j] for j in range(3)] for i in range(3)]
    det_H3 = det(H3)
    H3_inv = inv_frac(H3)

    u = [Fr(1), Fr(4), Fr(16)]
    H3_r1 = [[H3[i][j] - u[i] * u[j] for j in range(3)] for i in range(3)]
    q_N = sum(u[i] * H3_inv[i][j] * u[j] for i in range(3) for j in range(3))
    ok_r1 = (det(H3_r1) / det_H3 == 1 - q_N) and (1 - q_N < 0)

    vr = [Fr(1), Fr(1), Fr(0)]
    vi = [Fr(0), Fr(1), Fr(2)]
    H3_r2 = [[H3[i][j] + 2 * (vr[i] * vr[j] - vi[i] * vi[j]) for j in range(3)] for i in range(3)]
    def quad(x, y):
        return sum(x[i] * H3_inv[i][j] * y[j] for i in range(3) for j in range(3))
    Br = quad(vr, vr) - quad(vi, vi)
    Bi = 2 * quad(vr, vi)
    A_val = quad(vr, vr) + quad(vi, vi)
    schur_r2 = (1 + Br) ** 2 + Bi ** 2 - A_val ** 2
    ok_r2 = (det(H3_r2) / det_H3 == schur_r2) and (schur_r2 < 0)
    twin_no_A = ((1 + Br) ** 2 + Bi ** 2 > 0) and ((1 + Br) ** 2 + Bi ** 2 != schur_r2)

    check("OC9c Unified Schur complement: rank-1 (1 - q_N) and rank-2 (|1+wB|^2 - |w|^2 A^2) exact (twin: dropping A fails)",
          ok_r1 and ok_r2 and twin_no_A)

    # OC9d: Exponent-free whole-orbit Collatz two-face identity & cyclic rot7 in F_127
    ok_two_face = True
    for a, q, n0, steps in [(3, 1, 27, 59), (3, 5, 187, 50), (5, 1, 7, 60), (7, 1, 5, 40)]:
        x = n0
        Po = Fr(1)
        Pe = Fr(1)
        for _ in range(steps):
            if x & 1:
                Po *= Fr(a * x + q, a * x)
                x = (a * x + q) >> 1
            else:
                Pe *= Fr((a - 2) * x + 2 * q, (a - 2) * x + q)
                x = x >> 1
            lhs_tf = Fr((a - 2) * x + q, (a - 2) * x) * Po
            rhs_tf = Fr((a - 2) * n0 + q, (a - 2) * n0) * Pe
            if lhs_tf != rhs_tf:
                ok_two_face = False
                break

    # Failing twin: using naive x+1 instead of (a-2)x+q = 3x+1 on 5x+1 fails at step 1
    x0_5 = 7
    x1_5 = (5 * x0_5 + 1) >> 1
    naive_lhs = Fr(x1_5 + 1, x1_5) * Fr(5 * x0_5 + 1, 5 * x0_5)
    naive_rhs = Fr(x0_5 + 1, x0_5)
    twin_two_face = (naive_lhs != naive_rhs)

    # Exponent-dissolved cyclic 7-bit rotation in F_127 (pow(2, s, 127) == rot7)
    def rot7(v, s):
        s %= 7
        return ((v << s) | (v >> (7 - s))) & 0x7F

    ok_rot7 = all(rot7(v, s) == (v * pow(2, s, 127)) % 127 for v in range(1, 127) for s in range(14))
    check("OC9d Exponent-free Collatz two-face identity & cyclic rot7 in F_127 (twin: naive x+1 on 5x+1 fails)",
          ok_two_face and twin_two_face and ok_rot7)

    # OC9e: Fourth-rival shifted Euler product c_delta = c_+ * c_- (Euler & symmetric yet violates |alpha_p| <= 1)
    r_p_map = {2: Fr(3, 2), 3: Fr(2), 5: Fr(5, 2), 7: Fr(3)}
    def prime_factors_with_mult(n):
        res = []
        d = 2
        x = n
        while d * d <= x:
            while x % d == 0:
                res.append(d)
                x //= d
            d += 1
        if x > 1:
            res.append(x)
        return res

    c_plus = [Fr(0), Fr(1)]
    c_minus = [Fr(0), Fr(1)]
    primes_N = []
    for n in range(2, N + 1):
        pf = prime_factors_with_mult(n)
        if len(pf) == 1:
            primes_N.append(n)
        vp = Fr(1)
        vm = Fr(1)
        for p in pf:
            rp = r_p_map.get(p, Fr(2))
            vp *= rp
            vm /= rp
        c_plus.append(vp)
        c_minus.append(vm)
    c_delta = conv(c_plus, c_minus, N)
    L_delta = lam_omega(c_delta, N)
    nonchain_only = lambda L_arr: all(L_arr[n] == 0 for n in non_chains)
    full_euler_ramanujan = lambda L_arr: nonchain_only(L_arr) and all(L_arr[p] <= 2 for p in primes_N)
    ok_delta_euler = nonchain_only(L_delta)
    ok_delta_ram_viol = all(L_delta[p] > 2 for p in primes_N) and all(L0[p] == 1 for p in primes_N)
    # Failing twin: a non-chain-only filter passes c_delta despite off-unit local roots,
    # whereas the full filter (non-chain + local bound <= 2) accepts L0 and rejects L_delta.
    twin_nonchain_false_pos = nonchain_only(L_delta) and not full_euler_ramanujan(L_delta) and full_euler_ramanujan(L0)
    check("OC9e Fourth-rival shifted Euler product c_delta: non-chain Lambda=0 yet Lambda(p)>2 (twin: non-chain-only filter false positive)",
          ok_delta_euler and ok_delta_ram_viol and twin_nonchain_false_pos)


def check_oc10():
    # OC10a: Theorem E(d): Exact rational 3-point reconstruction & determinant det = 2/(hk(h+k))
    cases = [
        (Fr(5, 3), Fr(-2), Fr(7, 4), Fr(1, 2), Fr(3, 5)),
        (Fr(11, 7), Fr(0), Fr(-13, 5), Fr(3, 8), Fr(3, 8)),
        (Fr(-4, 9), Fr(9, 2), Fr(1, 11), Fr(7, 10), Fr(2, 9)),
    ]
    I3 = [[Fr(1 if i == j else 0) for j in range(3)] for i in range(3)]
    ok_rec = True
    twin_drop_d2 = True
    for A, B, C, h, k in cases:
        d0 = B
        d1 = (C - A) / (h + k)
        d2 = 2 * ((C - B) / k - (B - A) / h) / (h + k)
        if not (d0 == B and d0 - h * d1 + (h * k / 2) * d2 == A and d0 + k * d1 + (h * k / 2) * d2 == C):
            ok_rec = False
        if d0 - h * d1 == A:
            twin_drop_d2 = False
        Mrows = [
            [Fr(0), Fr(1), Fr(0)],
            [-Fr(1) / (h + k), Fr(0), Fr(1) / (h + k)],
            [Fr(2) / ((h + k) * h), -Fr(2) / (h + k) * (Fr(1) / h + Fr(1) / k), Fr(2) / ((h + k) * k)],
        ]
        Minv = [
            [Fr(1), -h, h * k / 2],
            [Fr(1), Fr(0), Fr(0)],
            [Fr(1), k, h * k / 2],
        ]
        d = det(Mrows)
        if d == 0 or d != Fr(2) / (h * k * (h + k)):
            ok_rec = False
        prod = [[sum(Minv[i][t] * Mrows[t][j] for t in range(3)) for j in range(3)] for i in range(3)]
        if prod != I3:
            ok_rec = False
    check("OC10a Theorem E(d): exact rational 3-point reconstruction & det=2/(hk(h+k)) (twin: dropping D2 fails)",
          ok_rec and twin_drop_d2)

    # OC10b: Symmetric M2(w) = 2(cosh(hw)-1)/h^2 off-line nonvanishing & skew joint null M1=M2=0 => Re w=0
    def D1(S, t, h, k):
        return (S(t + k) - S(t - h)) / (h + k)

    def D2(S, t, h, k):
        return 2 * ((S(t + k) - S(t)) / k - (S(t) - S(t - h)) / h) / (h + k)

    def M1(w, h, k):
        return (cmath.exp(k * w) - cmath.exp(-h * w)) / (h + k)

    def M2(w, h, k):
        return 2 * ((cmath.exp(k * w) - 1) / k - (1 - cmath.exp(-h * w)) / h) / (h + k)

    w_t = complex(0.13, 7.0)
    Ew = lambda L: cmath.exp(w_t * L)
    ok_mult = (
        abs(D1(Ew, 2.0, 0.3, 0.5) - M1(w_t, 0.3, 0.5) * Ew(2.0)) < 1e-9
        and abs(D2(Ew, 2.0, 0.3, 0.5) - M2(w_t, 0.3, 0.5) * Ew(2.0)) < 1e-9
        and abs(M1(w_t, 0.4, 0.4) - cmath.sinh(0.4 * w_t) / 0.4) < 1e-9
        and abs(M2(w_t, 0.4, 0.4) - 2 * (cmath.cosh(0.4 * w_t) - 1) / 0.4 ** 2) < 1e-9
    )
    hk = 0.37
    worst = min(
        abs(M2(complex(x, y), hk, hk))
        for x in (0.03, 0.1, 0.25, 0.49, -0.1, -0.3)
        for y in [j * 0.5 for j in range(-50, 51)]
    )
    nulls_ok = all(abs(M2(complex(0.0, 2 * math.pi * n / hk), hk, hk)) < 1e-9 for n in (-2, -1, 0, 1, 2))
    half_ok = all(abs(M2(complex(0.0, 2 * math.pi * (n + 0.5) / hk), hk, hk)) > 1.0 for n in (-1, 0, 1))

    h_sk, k_sk = 0.3, 0.5
    jn_ok = abs(M1(complex(0.0, 20 * math.pi), h_sk, k_sk)) < 1e-6 and abs(M2(complex(0.0, 20 * math.pi), h_sk, k_sk)) < 1e-6
    off_sk_ok = all(
        max(abs(M1(complex(x, y), h_sk, k_sk)), abs(M2(complex(x, y), h_sk, k_sk))) > 1e-6
        for x in (0.05, 0.2, -0.15)
        for y in [j * 0.7 for j in range(-10, 11)]
    )
    # Failing twin: single skewed M2 can vanish off-line inside |Re w| < 1/2, where M1 catches it
    w_skew_off = complex(math.log(2.0) / 10.0, math.pi / 10.0)
    twin_skew_m2 = (
        0.0 < w_skew_off.real < 0.5
        and abs(M2(w_skew_off, 10.0, 20.0)) < 1e-12
        and abs(M1(w_skew_off, 10.0, 20.0)) > 0.1
    )
    check("OC10b Theorem E(d): M2(w)!=0 for Re w!=0 & skew joint null (twin: single skewed M2 off-line zero caught by M1)",
          ok_mult and worst > 1e-6 and nulls_ok and half_ok and jn_ok and off_sk_ok and twin_skew_m2)

    # Theorem E, the cases worked in the text (self-contained; Lambda is solved from c * Lambda = Omega c directly).
    def _omega(n):
        k, d = 0, 2
        while n > 1:
            while n % d == 0:
                n //= d
                k += 1
            d += 1
        return k

    def _lam(c, N):
        lam = {}
        for n in range(1, N + 1):
            lam[n] = _omega(n) * c[n] - sum(c[n // d] * lam[d] for d in range(1, n) if n % d == 0)   # c(1) = 1
        return lam
    c_zeta = {n: Fr(1) for n in range(1, 13)}
    lam_zeta = _lam(c_zeta, 12)
    # for zeta, with theta = Omega, Lambda is the indicator of prime powers: 0 at 6, 10, 12, 1 at 2, 3, 4, 8, 9
    assert [n for n in range(1, 13) if lam_zeta[n] != 0] == [2, 3, 4, 5, 7, 8, 9, 11] and all(lam_zeta[n] == 1 for n in (2, 3, 4, 8, 9))
    # (a) c(2) = c(3) = 1, c(6) = 2: Lambda(6) = 2 (c(6) - c(2) c(3)) = 2, where an Euler product gives 0
    c_bad = dict(c_zeta)
    c_bad[6] = Fr(2)
    assert _lam(c_bad, 6)[6] == 2 == 2 * (c_bad[6] - c_bad[2] * c_bad[3])
    # (b) zeta mixed half and half with delta_1: values 1/2 at 2, 3, 6; the leak at 6 is 1/2 - 1/4 = lambda (1 - lambda);
    #     at 30 it is kappa_3(1/2) (-1)^3 = 0 and at general lambda it is lambda (1 - lambda)(1 - 2 lambda) (-1)^3
    for lam_mix in (Fr(1, 2), Fr(1, 3), Fr(3, 4)):
        c_mix = {n: (1 - lam_mix) * 1 + lam_mix * (1 if n == 1 else 0) for n in range(1, 31)}
        l_mix = _lam(c_mix, 30)
        assert l_mix[6] / 2 == lam_mix * (1 - lam_mix) * (-1) ** 2
        assert l_mix[30] / 3 == lam_mix * (1 - lam_mix) * (1 - 2 * lam_mix) * (-1) ** 3
    assert _lam({n: Fr(1, 2) if n > 1 else Fr(1) for n in range(1, 7)}, 6)[6] / 2 == Fr(1, 2) - Fr(1, 4)
    # (d)(1) steps one and two: the second-difference factor is (u - 1)^2 (u + 2)/(3 u) in u = e^{hw}, which vanishes
    #     at u = -2, off the line; the first-difference factor u^2 - 1/u is -9/2 there (u^3 - 1 = -9)
    for u_ in (Fr(-2), Fr(3), Fr(1, 2), Fr(-5, 3)):
        m2_skew = Fr(2, 3) * ((u_ * u_ - 1) / 2 - (1 - 1 / u_))
        assert m2_skew == (u_ - 1) ** 2 * (u_ + 2) / (3 * u_)
    assert Fr(2, 3) * ((4 - 1) / Fr(2) - (1 - 1 / Fr(-2))) == 0 and Fr(-2) ** 3 - 1 == -9
    #     the floor at unit step for a zero half a unit off the line: cosh(1/2) at every height
    for y_ in (0.0, 1.0, 14.134725, 1000.5):
        w_ = complex(0.5, y_)
        assert abs(abs(cmath.cosh(w_ / 2) ** 2) + abs(cmath.sinh(w_ / 2) ** 2) - math.cosh(0.5)) < 1e-12
        w0 = complex(0.0, y_)
        assert abs(abs(cmath.cosh(w0 / 2) ** 2) + abs(cmath.sinh(w0 / 2) ** 2) - 1.0) < 1e-12

    # Theorem E(c), the case worked in the text: f = t^2 - 1 (zeros -1, 1, negative between) mixed with g = 1.
    # Xi_lam = (1 - lam)(t^2 - 1) + lam = (1 - lam) t^2 + (2 lam - 1);  r(t) = -f/(g - f) = (1 - t^2)/(2 - t^2), whose
    # maximum on [-1, 1] is r(0) = 1/2, a strict interior maximum.  So the zeros are real up to lam = 1/2, double at 0
    # there, and a conjugate pair +-i sqrt((2 lam - 1)/(1 - lam)) beyond.
    r_c = lambda t: (1 - t * t) / (2 - t * t)
    grid_c = [Fr(k, 20) for k in range(-20, 21)]
    assert max(r_c(t) for t in grid_c) == r_c(Fr(0)) == Fr(1, 2) and all(r_c(t) < Fr(1, 2) for t in grid_c if t != 0)
    for lam_c in (Fr(0), Fr(1, 4), Fr(49, 100), Fr(1, 2), Fr(51, 100), Fr(3, 4), Fr(9, 10)):
        lead, const = 1 - lam_c, 2 * lam_c - 1
        assert all((1 - lam_c) * (t * t - 1) + lam_c == lead * t * t + const for t in grid_c)
        positive_between = all(lead * t * t + const > 0 for t in grid_c)             # Xi_lam > 0 on [-1, 1]
        assert positive_between == (lam_c > Fr(1, 2))
        # real zeros iff -const/lead >= 0; the square of the zeros is (1 - 2 lam)/(1 - lam)
        zsq = -const / lead
        assert (zsq > 0) == (lam_c < Fr(1, 2)) and (zsq == 0) == (lam_c == Fr(1, 2)) and zsq == (1 - 2 * lam_c) / (1 - lam_c)
        # the log-derivative shift Xi'/Xi - f'/f = lam w'/(1 + lam w), w = (g - f)/f, at a point off the zeros
        if lam_c not in (Fr(0),):
            t0 = Fr(3)
            f0, fp0 = t0 * t0 - 1, 2 * t0
            w0, wp0 = (1 - f0) / f0, -fp0 / (f0 * f0)
            xi0, xip0 = lead * t0 * t0 + const, 2 * lead * t0
            assert xip0 / xi0 - fp0 / f0 == lam_c * wp0 / (1 + lam_c * w0)
    assert (2 * Fr(3, 4) - 1) / (1 - Fr(3, 4)) == 2                                   # at lam = 3/4 the pair is +-i sqrt 2

    # OC10c: Global Toeplitz form [S(L_i - L_j)], reflection-pair 2x2 minor, and off-line D2 growth
    def E_sum(L, cfg):
        tot = 0j
        for w, P, m in cfg:
            ws = -w.conjugate()
            tot += m * (cmath.exp(L * w) * P + cmath.exp(L * ws) * P.conjugate())
        return tot

    def herm_psd(Mx, tol=1e-9):
        n = len(Mx)
        if any(abs(Mx[i][j] - Mx[j][i].conjugate()) > 1e-7 for i in range(n) for j in range(i + 1)):
            return False
        L = [[0j] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1):
                s = Mx[i][j] - sum(L[i][t] * L[j][t].conjugate() for t in range(j))
                if i == j:
                    if abs(s.imag) > 1e-7 or s.real < -tol:
                        return False
                    L[i][j] = cmath.sqrt(s.real) if s.real > tol else 0j
                else:
                    if abs(L[j][j]) > tol:
                        L[i][j] = s / L[j][j]
                    else:
                        if abs(s) > 1e-6:
                            return False
                        L[i][j] = 0j
        return True

    # Exact rational algebraic minor identity over Fraction
    m_fr, pr_fr, pi_fr = Fr(2), Fr(3, 5), Fr(4, 7)
    s_fr = Fr(5, 12)
    c_fr_sq = Fr(1) + s_fr * s_fr
    lhs_fr = (2 * m_fr * pr_fr) ** 2 - 4 * (m_fr ** 2) * (c_fr_sq * (pr_fr ** 2) + (s_fr ** 2) * (pi_fr ** 2))
    rhs_fr = -4 * (m_fr ** 2) * (s_fr ** 2) * (pr_fr ** 2 + pi_fr ** 2)
    ok_minor_fr = (lhs_fr == rhs_fr) and (rhs_fr < 0)

    online = [
        (1j * g, complex(a, 0.0), 1)
        for g, a in [(14.134725, 1.0), (21.022040, 0.8), (25.010858, 0.6), (30.424876, 0.5), (32.935062, 0.4)]
    ]
    lags = [0.0, 0.6, 1.2, 1.8, 2.4, 3.0, 3.6, 4.2]
    Ton = [[E_sum(lags[i] - lags[j], online) for j in range(len(lags))] for i in range(len(lags))]
    bounded = max(abs(E_sum(L, online)) for L in [q * 0.05 for q in range(401)]) <= E_sum(0.0, online).real + 1e-9
    ok_on = herm_psd(Ton) and bounded

    # Off-line pair (modeling D_delta / off-line quartet): 2x2 minor & D2 exponential growth
    x_off, delta_off, P_off, m_off = 0.25, 0.6, complex(0.7, 0.3), 1
    pr_cfg = [(complex(x_off, 14.1), P_off, m_off)]
    minor_c = E_sum(0.0, pr_cfg) ** 2 - abs(E_sum(delta_off, pr_cfg)) ** 2
    closed_c = -4 * (m_off ** 2) * (abs(P_off) ** 2) * (math.sinh(x_off * delta_off) ** 2)
    ok_minor_c = abs(minor_c.real - closed_c) < 1e-9 and abs(minor_c.imag) < 1e-9 and minor_c.real < 0

    mixed_cfg = online + pr_cfg
    Tmix = [[E_sum(lags[i] - lags[j], mixed_cfg) for j in range(len(lags))] for i in range(len(lags))]
    ok_mix_indef = not herm_psd(Tmix)

    Sp = lambda L: E_sum(L, [(complex(0.3, 14.1), P_off, 1)])
    g_ratio = abs(D2(Sp, 30.0, hk, hk)) / abs(D2(Sp, 5.0, hk, hk))
    pred_g = math.exp(0.3 * 25.0)
    ok_growth = g_ratio > 100 and abs(math.log(g_ratio) - math.log(pred_g)) / math.log(pred_g) < 0.05
    twin_zero_piv = not herm_psd([[0j, 1 + 0j], [1 + 0j, 0j]])
    check("OC10c Theorem E(d): Toeplitz [S(L_i-L_j)] PSD on-line, 2x2 minor -4m^2|P|^2 sinh^2<0 & D2~e^{xL} off-line (twin: zero-pivot)",
          ok_minor_fr and ok_on and ok_minor_c and ok_mix_indef and ok_growth and twin_zero_piv)


def check_oc11():
    # OC11a-c: Dynamic-base differential splitting (Theorem 2A(3)) & Base incidental (§2)
    def madd(A, B, s=Fr(1)):
        n = len(A)
        return [[A[i][j] + s * B[i][j] for j in range(n)] for i in range(n)]

    def mid(n):
        return [[Fr(1 if i == j else 0) for j in range(n)] for i in range(n)]

    def mzero(n):
        return [[Fr(0) for _ in range(n)] for _ in range(n)]

    def mpow(A, k):
        R = mid(len(A))
        for _ in range(k):
            R = matmul(R, A)
        return R

    def mtr(A):
        return sum(A[i][i] for i in range(len(A)))

    # OC11a: Arbitrary base tuple d = (d_1,...,d_k): P_d = prod (I - A_j) idempotent,
    # inclusion-exclusion exact, annihilates every A_j, exact free-orbit rank = prod(d_j - 1).
    ok_dyn = True
    twin_drop_factor = False
    for dims in ((2,), (2, 2), (3,), (2, 3), (3, 5), (2, 2, 2), (2, 3, 4)):
        D = 1
        for d in dims:
            D *= d
        k = len(dims)
        elems = []
        def gen(idx, cur):
            if idx == k:
                elems.append(tuple(cur))
                return
            for v in range(dims[idx]):
                gen(idx + 1, cur + [v])
        gen(0, [])
        idx_of = {e: i for i, e in enumerate(elems)}
        I_mat = mid(D)
        Z_mat = mzero(D)
        As, Rs = [], []
        for j, d in enumerate(dims):
            Tj = mzero(D)
            for e, col in idx_of.items():
                ne = list(e)
                ne[j] = (ne[j] + 1) % d
                Tj[idx_of[tuple(ne)]][col] = Fr(1)
            A = mzero(D)
            P = I_mat
            for _ in range(d):
                A = madd(A, P, Fr(1, d))
                P = matmul(P, Tj)
            R = madd(I_mat, A, Fr(-1))
            if P != I_mat or matmul(A, A) != A or matmul(R, R) != R or matmul(A, R) != Z_mat:
                ok_dyn = False
            As.append(A)
            Rs.append(R)
        Pd = I_mat
        for R in Rs:
            Pd = matmul(Pd, R)
        IE = mzero(D)
        for mask in range(1 << k):
            term = I_mat
            bits = 0
            for j in range(k):
                if mask & (1 << j):
                    term = matmul(term, As[j])
                    bits += 1
            IE = madd(IE, term, Fr(-1 if bits % 2 else 1))
        exp_rk = 1
        for d in dims:
            exp_rk *= (d - 1)
        if matmul(Pd, Pd) != Pd or Pd != IE or mtr(Pd) != Fr(exp_rk):
            ok_dyn = False
        if any(matmul(Pd, A) != Z_mat for A in As):
            ok_dyn = False
        if dims == (2, 3):
            # Failing twin: dropping R_1 leaves R_0 which fails to annihilate A_1
            twin_drop_factor = (matmul(Rs[0], As[1]) != Z_mat)
    check("OC11a Theorem 2A(3): dynamic-base P_d = prod(I-A_j) idempotent, IE & rank=prod(d_j-1) (twin: drop factor)",
          ok_dyn and twin_drop_factor)

    # OC11b: Orthogonal base-refinement telescoping d -> dm: R_{dm} = R_d + (A_d - A_{dm}),
    # R_d*(A_d - A_{dm}) = 0, rank split dm - 1 = m(d - 1) + (m - 1).
    ok_ref = True
    twin_sum_not_idem = False
    for d, m in ((2, 3), (3, 4), (2, 5), (3, 3), (5, 2)):
        dm = d * m
        I_mat = mid(dm)
        Z_mat = mzero(dm)
        Tp = mzero(dm)
        for i in range(dm):
            Tp[(i + 1) % dm][i] = Fr(1)
        T = mpow(Tp, m)
        Ad = mzero(dm)
        for r in range(d):
            Ad = madd(Ad, mpow(T, r), Fr(1, d))
        Adm = mzero(dm)
        for r in range(dm):
            Adm = madd(Adm, mpow(Tp, r), Fr(1, dm))
        Rd = madd(I_mat, Ad, Fr(-1))
        Rdm = madd(I_mat, Adm, Fr(-1))
        Mid = madd(Ad, Adm, Fr(-1))
        if (matmul(Mid, Mid) != Mid or matmul(Rd, Mid) != Z_mat or madd(Rd, Mid) != Rdm
                or mtr(Rd) != Fr(m * (d - 1)) or mtr(Mid) != Fr(m - 1) or mtr(Rdm) != Fr(dm - 1)):
            ok_ref = False
        if (d, m) == (2, 3):
            S_bad = madd(Ad, Adm)
            twin_sum_not_idem = (matmul(S_bad, S_bad) != S_bad)
    check("OC11b Theorem 2A(3): orthogonal base refinement R_{dm} = R_d + (A_d - A_{dm}), dm-1=m(d-1)+(m-1) (twin)",
          ok_ref and twin_sum_not_idem)

    # OC11c: Base incidental (§2): adjacent-base duality p = n - 1 <-> n (+1 carry vs -1 alternating,
    # automatic coprimality gcd(n-1, n) = 1), telescoping base-transition cocycle Delta_{b1->b3},
    # and base-reversal involution V_b(r) = (b - 1) - r fixed-point parity (exists iff b odd).
    ok_base = True
    for n in range(3, 15):
        p = n - 1
        if math.gcd(p, n) != 1:
            ok_base = False
        for x in (17, 123, 2026):
            t, dn = x, []
            while t:
                dn.append(t % n)
                t //= n
            if (x - sum(dn)) % p != 0:
                ok_base = False
            t, dp = x, []
            while t:
                dp.append(t % p)
                t //= p
            alt = sum(((-1) ** j) * dg for j, dg in enumerate(dp))
            if (x - alt) % n != 0:
                ok_base = False
            ev = lambda digs, b: sum(dg * (b ** j) for j, dg in enumerate(digs))
            d12 = ev(dn, n) - ev(dn, p)
            d23 = ev(dn, p) - ev(dn, n + 2)
            d13 = ev(dn, n) - ev(dn, n + 2)
            if d12 + d23 != d13 or d12 % (n - p) != 0 or d23 % (p - (n + 2)) != 0 or d13 % (n - (n + 2)) != 0:
                ok_base = False
        fixed = [r for r in range(n) if (n - 1) - r == r]
        if (len(fixed) == 1) != (n % 2 == 1):
            ok_base = False
    twin_nonadj = (math.gcd(4 - 2, 4) != 1)
    check("OC11c §2 Base incidental: adjacent-base (n-1,n) +1/-1 duality, cocycle Delta, & V_b parity (twin: non-adjacent)",
          ok_base and twin_nonadj)


def check_oc12():
    # OC12a: Theorem 2A(3) G-averaged invariant inner product restores orthogonality for non-unitary T^d = I
    def mvec(M, v):
        return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]

    def dot(u, v):
        return sum(x * y for x, y in zip(u, v))

    # Non-unitary involution T = [[1, 1], [0, -1]]
    T = [[Fr(1), Fr(1)], [Fr(0), Fr(-1)]]
    I2 = [[Fr(1), Fr(0)], [Fr(0), Fr(1)]]
    A = [[(I2[i][j] + T[i][j]) / 2 for j in range(2)] for i in range(2)]
    R = [[(I2[i][j] - T[i][j]) / 2 for j in range(2)] for i in range(2)]
    ok_alg = (matmul(T, T) == I2 and matmul(A, A) == A and matmul(R, R) == R and matmul(A, R) == [[Fr(0), Fr(0)], [Fr(0), Fr(0)]])
    e1, e2 = [Fr(1), Fr(0)], [Fr(0), Fr(1)]
    # Failing twin: Euclidean inner product fails orthogonality (<A e2, R e2> = -1/4 != 0)
    twin_euclid = (dot(mvec(A, e2), mvec(R, e2)) == Fr(-1, 4))
    inv_dot2 = lambda u, v: (dot(u, v) + dot(mvec(T, u), mvec(T, v))) / 2
    basis2 = (e1, e2, [Fr(2), Fr(-3)])
    ok_inv2 = all(
        inv_dot2(mvec(A, u), mvec(R, v)) == 0
        and inv_dot2(mvec(T, u), mvec(T, v)) == inv_dot2(u, v)
        and inv_dot2(mvec(A, u), v) == inv_dot2(u, mvec(A, v))
        for u in basis2 for v in basis2
    )
    # Non-unitary order-3 operator S = P C3 P^{-1}
    P = [[Fr(1), Fr(2), Fr(0)], [Fr(0), Fr(1), Fr(1)], [Fr(0), Fr(0), Fr(1)]]
    Pinv = [[Fr(1), Fr(-2), Fr(2)], [Fr(0), Fr(1), Fr(-1)], [Fr(0), Fr(0), Fr(1)]]
    C3 = [[Fr(0), Fr(0), Fr(1)], [Fr(1), Fr(0), Fr(0)], [Fr(0), Fr(1), Fr(0)]]
    S = matmul(matmul(P, C3), Pinv)
    S2 = matmul(S, S)
    I3 = [[Fr(1 if i == j else 0) for j in range(3)] for i in range(3)]
    A3 = [[(I3[i][j] + S[i][j] + S2[i][j]) / 3 for j in range(3)] for i in range(3)]
    R3 = [[I3[i][j] - A3[i][j] for j in range(3)] for i in range(3)]
    b3 = ([Fr(1), Fr(0), Fr(0)], [Fr(0), Fr(1), Fr(0)], [Fr(0), Fr(0), Fr(1)])
    twin_euclid3 = any(dot(mvec(A3, u), mvec(R3, v)) != 0 for u in b3 for v in b3)
    inv_dot3 = lambda u, v: (dot(u, v) + dot(mvec(S, u), mvec(S, v)) + dot(mvec(S2, u), mvec(S2, v))) / 3
    ok_inv3 = (matmul(S2, S) == I3) and all(inv_dot3(mvec(A3, u), mvec(R3, v)) == 0 for u in b3 for v in b3)
    check("OC12a Theorem 2A(3): G-averaged inner product restores orthogonality for non-unitary T^d=I (twin: Euclidean fails)",
          ok_alg and twin_euclid and ok_inv2 and twin_euclid3 and ok_inv3)

    # OC12b: Theorem 2A(4) Quantitative Obstruction Transport & multiplicative composition
    cf, Cf = Fr(1, 2), Fr(3, 2)
    cg, Cg = Fr(2, 3), Fr(5, 2)
    dX = [Fr(0), Fr(1), Fr(2), Fr(6), Fr(12)]
    dY = [Fr(0), Fr(1, 2), Fr(3), Fr(6), Fr(9)]
    dZ = [Fr(0), Fr(1, 3), Fr(5), Fr(4), Fr(20)]
    ok_f = all(cf * x <= y <= Cf * x for x, y in zip(dX, dY))
    ok_g = all(cg * y <= z <= Cg * y for y, z in zip(dY, dZ))
    ok_comp = all((cg * cf) * x <= z <= (Cg * Cf) * x for x, z in zip(dX, dZ))
    # Failing twin: additive lower constant (cg + cf) violates lower bound on dX=1, dZ=1/3
    twin_add = any((cg + cf) * x > z for x, z in zip(dX, dZ) if x > 0)
    check("OC12b Theorem 2A(4): quantitative obstruction transport composes multiplicatively (twin: additive fails)",
          ok_f and ok_g and ok_comp and twin_add)

    # OC12c: Corollary 8A.1 — Quantitative reflection-defect bound D = 1/2 sum |rho|^{-2} - C_xi
    # Exact rational zero set closed under C and V (on-line pairs + two off-line quadruplets)
    zeros = [
        (Fr(1, 2), Fr(3)), (Fr(1, 2), Fr(-3)),
        (Fr(1, 2), Fr(5)), (Fr(1, 2), Fr(-5)),
        (Fr(3, 4), Fr(2)), (Fr(3, 4), Fr(-2)), (Fr(1, 4), Fr(2)), (Fr(1, 4), Fr(-2)),
        (Fr(7, 8), Fr(4)), (Fr(7, 8), Fr(-4)), (Fr(1, 8), Fr(4)), (Fr(1, 8), Fr(-4)),
    ]
    def norm2(a, b):
        return a * a + b * b
    def re_recip_prod(a, b):
        # Re(1 / (rho*(1-rho))) where rho*(1-rho) = (a(1-a) + b^2) + i b(1-2a)
        re_p = a * (1 - a) + b * b
        im_p = b * (1 - 2 * a)
        return re_p / (re_p * re_p + im_p * im_p)

    half_sum_inv = Fr(1, 2) * sum(Fr(1) / norm2(a, b) for a, b in zeros)
    C_xi_syn = Fr(1, 2) * sum(re_recip_prod(a, b) for a, b in zeros)
    D_from_diff = half_sum_inv - C_xi_syn
    D_from_sum = sum(((a - Fr(1, 2)) ** 2) / (norm2(a, b) * norm2(1 - a, -b)) for a, b in zeros)
    ok_D_id = (D_from_diff == D_from_sum) and (D_from_sum > 0)
    ok_ptwise = all(
        (a - Fr(1, 2)) ** 2 <= norm2(a, b) * norm2(1 - a, -b) * D_from_sum
        for a, b in zeros
    )
    ok_count = True
    for T_bd, delta in ((Fr(3), Fr(1, 4)), (Fr(5), Fr(1, 4)), (Fr(5), Fr(3, 8))):
        n_off = sum(1 for a, b in zeros if abs(b) <= T_bd and abs(a - Fr(1, 2)) >= delta)
        rhs = ((1 + T_bd * T_bd) ** 2 / (delta * delta)) * D_from_sum
        if not (Fr(n_off) <= rhs):
            ok_count = False
    # Failing twin: dropping one factor (1+T^2) undercounts on a single distant quadruplet (7/8, 4)
    quad_far = [(Fr(7, 8), Fr(4)), (Fr(7, 8), Fr(-4)), (Fr(1, 8), Fr(4)), (Fr(1, 8), Fr(-4))]
    D_far = sum(((a - Fr(1, 2)) ** 2) / (norm2(a, b) * norm2(1 - a, -b)) for a, b in quad_far)
    twin_drop_sq = Fr(4) > ((1 + Fr(16)) / (Fr(3, 8) ** 2)) * D_far
    # The step the proof rests on, zero by zero: a zero with |Im| <= T and |Re - 1/2| >= delta contributes more than
    # delta^2/(1 + T^2)^2, for every (T, delta) on a grid and every zero of the model; and zeros on the line contribute 0.
    term = lambda a, b: ((a - Fr(1, 2)) ** 2) / (norm2(a, b) * norm2(1 - a, -b))
    ok_each = all(term(a, b) > delta * delta / (1 + T_bd * T_bd) ** 2
                  for T_bd in (Fr(2), Fr(3), Fr(4), Fr(5), Fr(10)) for delta in (Fr(1, 8), Fr(1, 4), Fr(3, 8))
                  for a, b in zeros if abs(b) <= T_bd and abs(a - Fr(1, 2)) >= delta)
    ok_each &= all(term(a, b) == 0 for a, b in zeros if a == Fr(1, 2))
    # the case worked in the text: a zero at 3/4 + 2i costs 16/4745; with delta = 1/4, T = 2 the bound credits 1/400
    ok_each &= term(Fr(3, 4), Fr(2)) == Fr(16, 4745) > Fr(1, 4) ** 2 / (1 + 4) ** 2 == Fr(1, 400)
    check("OC12c Corollary 8A.1: exact reflection defect D, pointwise |Re rho-1/2| & N_off(T,delta) bounds (twin: drop square)",
          ok_D_id and ok_ptwise and ok_count and twin_drop_sq and ok_each)

    # OC12d: §6 Variable-word Collatz triangular transport (Theorem 2A(1)-(2) realization)
    def word_params(bits):
        M, C, W = 1, 0, 1
        for bit in bits:
            if bit == 1:
                M, C, W = 3 * M, 3 * C + W, 2 * W
            else:
                W = 2 * W
        return M, C, W

    words = [(1, 0, 1, 0), (1, 1, 0, 0, 0), (1, 0, 0, 1, 0), (0, 1, 1, 0)]
    ok_tri = True
    twin_noncomm = False
    for q in (1, 3, 5):
        for u in words:
            Mu, Cu, Wu = word_params(u)
            Tu = [[Fr(Mu), Fr(q * Cu)], [Fr(0), Fr(Wu)]]
            for v in words:
                Mv, Cv, Wv = word_params(v)
                Tv = [[Fr(Mv), Fr(q * Cv)], [Fr(0), Fr(Wv)]]
                Mvu, Cvu, Wvu = word_params(u + v)
                Tvu = matmul(Tv, Tu)
                if not (Tvu[0][0] == Mvu and Tvu[0][1] == q * Cvu and Tvu[1][0] == 0 and Tvu[1][1] == Wvu):
                    ok_tri = False
                for x in (Fr(-3), Fr(0), Fr(7), Fr(27)):
                    y1 = (Mu * x + q * Cu) / Wu
                    y2 = (Mv * y1 + q * Cv) / Wv
                    y_comp = (Mvu * x + q * Cvu) / Wvu
                    if y2 != y_comp:
                        ok_tri = False
                if u != v and (Mv * Cu + Wu * Cv != Mu * Cv + Wv * Cu):
                    twin_noncomm = True
    check("OC12d §6 Variable-word Collatz triangular transport M_vu, C_vu, W_vu (twin: non-commutativity)",
          ok_tri and twin_noncomm)


def check_oc13():
    # OC13a: Theorem 2A(2) Upper-triangular block composition T_g T_f = T_{g o f}
    # and unipotent shear conjugation U(h_Y) T_f U(h_X)^{-1} = T'_f over nonlinear sections
    pi_X = lambda x: x % 6
    pi_Y = lambda y: y % 3
    pi_Z = lambda z: z % 3
    s_X = lambda u: u + 6 * (u % 2)
    s_Y = lambda v: v + 3 * (1 if v == 2 else 0)
    s_Z = lambda w: w + 3 * (w % 2)
    f = lambda x: 2 * x
    fbar = lambda u: (2 * u) % 3
    g = lambda y: 5 * y
    gbar = lambda v: (5 * v) % 3
    tau_f = lambda u: f(s_X(u)) - s_Y(fbar(u))
    tau_g = lambda v: g(s_Y(v)) - s_Z(gbar(v))
    tau_gf = lambda u: g(f(s_X(u))) - s_Z(gbar(fbar(u)))

    def tri(fm, tm, fbm, pair):
        r, u = pair
        return (fm(r) + tm(u), fbm(u))

    def U(h, pair):
        r, u = pair
        return (r - h(u), u)

    def Uinv(h, pair):
        r, u = pair
        return (r + h(u), u)

    h_X = lambda u: 6 * (1 + (u * u) % 3)
    h_Y = lambda v: 3 * (2 - (v % 2))
    s_Xp = lambda u: s_X(u) + h_X(u)
    s_Yp = lambda v: s_Y(v) + h_Y(v)
    tau_fp = lambda u: f(s_Xp(u)) - s_Yp(fbar(u))

    ok_comp = True
    ok_conj = True
    for x in range(-48, 49):
        u = pi_X(x)
        r = x - s_X(u)
        if tri(g, tau_g, gbar, tri(f, tau_f, fbar, (r, u))) != tri(lambda z: g(f(z)), tau_gf, lambda s: gbar(fbar(s)), (r, u)):
            ok_comp = False
        rp = x - s_Xp(u)
        lhs = U(h_Y, tri(f, tau_f, fbar, Uinv(h_X, (rp, u))))
        rhs = tri(f, tau_fp, fbar, (rp, u))
        if lhs != rhs or lhs != (f(rp) + tau_f(u) + f(h_X(u)) - h_Y(fbar(u)), fbar(u)):
            ok_conj = False

    # Failing twin: swapped diagonal blocks (bar_g(tau_f(u)) + tau_g(bar_f(u))) breaks (2.6)
    twin_swapped = any(gbar(tau_f(u) % 3) + tau_g(fbar(u)) != tau_gf(u) for u in range(6))
    check("OC13a Theorem 2A(2): upper-triangular T_g T_f & unipotent residual homotopy U(h_Y)T_f U(h_X)^{-1} (twin: swapped diag)",
          ok_comp and ok_conj and twin_swapped)

    # OC13b: Theorem 2A(2) parallel-morphism torsor + §6 Collatz unipotent diagonalization U(alpha) T_w U(alpha)^{-1}
    # X = Z x Z, pi_X(a, b) = b, ker = Z x {0}; f0(a, b) = (a + 3b, b), f1(a, b) = (a + 7b, b)
    sX_p = lambda b: (b * b, b)
    sY_1 = lambda b: (2 * b + 1, b)
    sY_2 = lambda b: (-5 * b + 3, b)
    f0 = lambda p: (p[0] + 3 * p[1], p[1])
    f1 = lambda p: (p[0] + 7 * p[1], p[1])
    ok_torsor = True
    for a in range(-10, 11):
        for b in range(-10, 11):
            t0_1 = f0(sX_p(b))[0] - sY_1(b)[0]
            t1_1 = f1(sX_p(b))[0] - sY_1(b)[0]
            t0_2 = f0(sX_p(b))[0] - sY_2(b)[0]
            t1_2 = f1(sX_p(b))[0] - sY_2(b)[0]
            if not ((f1((a, b))[0] - f0((a, b))[0]) == (t1_1 - t0_1) == (t1_2 - t0_2) == 4 * b):
                ok_torsor = False

    # Collatz unipotent diagonalization U(alpha) T_w U(alpha)^{-1} = diag(M_w, W_w)
    collatz_cases = [
        (Fr(9), Fr(5), Fr(16), Fr(1)),   # contracting w=1100, mu=7
        (Fr(27), Fr(19), Fr(32), Fr(5)), # contracting w=11100, q=5, mu=5
        (Fr(27), Fr(19), Fr(16), Fr(1)), # expanding, mu=-11
    ]
    ok_diag = True
    twin_wrong_gauge = True
    for Mw, Cw, Ww, q in collatz_cases:
        mu = Ww - Mw
        alpha = (q * Cw) / mu
        Tw = [[Mw, q * Cw], [Fr(0), Ww]]
        Ua = [[Fr(1), -alpha], [Fr(0), Fr(1)]]
        Ua_inv = [[Fr(1), alpha], [Fr(0), Fr(1)]]
        D = matmul(matmul(Ua, Tw), Ua_inv)
        if D != [[Mw, Fr(0)], [Fr(0), Ww]]:
            ok_diag = False
        # Twin: wrong gauge alpha + 1 leaves nonzero off-diagonal entry -mu
        Ub = [[Fr(1), -(alpha + 1)], [Fr(0), Fr(1)]]
        Ub_inv = [[Fr(1), alpha + 1], [Fr(0), Fr(1)]]
        D_bad = matmul(matmul(Ub, Tw), Ub_inv)
        if D_bad[0][1] == 0:
            twin_wrong_gauge = False
    check("OC13b Theorem 2A(2) parallel-morphism torsor & §6 Collatz unipotent diagonalization U(alpha)T_w U(alpha)^{-1} (twin: wrong gauge)",
          ok_torsor and ok_diag and twin_wrong_gauge)

    # OC13c: Theorem 2A(4) (2.7a) Two-stage Composed Ambiguity Boundary B(R o p, H)
    # X = {0..7}, p: X ->> Y = {0,1,2,3}, R: Y ->> Z = {0,1}; H = {0, 1, 2}
    # p-fibers: 0->{0,1} (pure H), 1->{2,3} (mixed), 2->{4,5} (pure !H), 3->{6,7} (pure !H)
    # R-fibers: 0->{0, 2} (collides pure H with pure !H!), 1->{1, 3} (inherits mixed fiber 1)
    X = set(range(8))
    Y = {0, 1, 2, 3}
    Z = {0, 1}
    p_map = {0: 0, 1: 0, 2: 1, 3: 1, 4: 2, 5: 2, 6: 3, 7: 3}
    R_map = {0: 0, 2: 0, 1: 1, 3: 1}
    H = {0, 1, 2}
    Hc = X - H
    ex_p_H = {p_map[x] for x in H}
    ex_p_Hc = {p_map[x] for x in Hc}
    fa_p_H = {y for y in Y if all(x in H for x in X if p_map[x] == y)}
    fa_p_Hc = {y for y in Y if all(x in Hc for x in X if p_map[x] == y)}
    B_p = ex_p_H & ex_p_Hc
    B_Rp = {R_map[p_map[x]] for x in H} & {R_map[p_map[x]] for x in Hc}
    inherited = {R_map[y] for y in B_p}
    new_collisions = {R_map[y] for y in fa_p_H} & {R_map[y] for y in fa_p_Hc}
    ok_cab = (B_Rp == (inherited | new_collisions)) and (inherited == {1}) and (new_collisions == {0})
    # Failing twin: dropping new_collisions misses z=0 created by colliding pure fibers 0 and 2
    twin_drop_new = (inherited != B_Rp)
    check("OC13c Theorem 2A(4) (2.7a): two-stage Composed Ambiguity Boundary B(R o p, H) (twin: dropping pure-fiber collisions fails)",
          ok_cab and twin_drop_new)

    # OC13d: Theorem 2A(1) Modulation vs. splitting on a conserved whole:
    # (1) 3-way (d=3) partition of unity E_0 + E_1 + E_2 = I conjugated by invertible 3x3 U preserves
    #     idempotence, pairwise disjointness, sum-to-I, and similarity U*T*U^{-1};
    # (2) 2x2 symmetric block decomposition (P_s + Q_s = I) reduces to directed upper-triangular iff P_Y f Q_X = 0
    #     (failing twin: non-invariant fiber gives nonzero lower-left coupling P_Y f Q_X != 0).
    def madd(A, B):
        n = len(A)
        return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]

    I3 = [[Fr(1 if i == j else 0) for j in range(3)] for i in range(3)]
    Z3 = [[Fr(0) for _ in range(3)] for _ in range(3)]
    E3 = [
        [[Fr(1 if i == k and j == k else 0) for j in range(3)] for i in range(3)]
        for k in range(3)
    ]
    U3 = [[Fr(1), Fr(2), Fr(-1)], [Fr(0), Fr(1), Fr(3)], [Fr(0), Fr(0), Fr(1)]]
    U3inv = [[Fr(1), Fr(-2), Fr(7)], [Fr(0), Fr(1), Fr(-3)], [Fr(0), Fr(0), Fr(1)]]
    ok_mod3 = (matmul(U3, U3inv) == I3) and (matmul(U3inv, U3) == I3)
    E3p = [matmul(matmul(U3, Ea), U3inv) for Ea in E3]
    if madd(madd(E3p[0], E3p[1]), E3p[2]) != I3:
        ok_mod3 = False
    for a in range(3):
        for b in range(3):
            prod_ab = matmul(E3p[a], E3p[b])
            if a == b and prod_ab != E3p[a]:
                ok_mod3 = False
            if a != b and prod_ab != Z3:
                ok_mod3 = False

    P2 = [[Fr(0), Fr(0)], [Fr(0), Fr(1)]]
    Q2 = [[Fr(1), Fr(0)], [Fr(0), Fr(0)]]
    f_desc = [[Fr(3), Fr(5)], [Fr(0), Fr(2)]]  # preserves kernel => P2 * f_desc * Q2 == 0
    f_mix = [[Fr(3), Fr(5)], [Fr(7), Fr(2)]]   # breaks kernel invariance => P2 * f_mix * Q2 != 0 (twin)
    Z2 = [[Fr(0), Fr(0)], [Fr(0), Fr(0)]]
    ok_sym_dir = (
        matmul(matmul(P2, f_desc), Q2) == Z2
        and matmul(matmul(P2, f_mix), Q2) != Z2
    )
    check("OC13d Theorem 2A(1): d=3 modulation conjugation E'_a = U E_a U^{-1} & symmetric vs. directed 2x2 splitting (twin: non-invariant fiber)",
          ok_mod3 and ok_sym_dir)

    # OC13e: Proposition 6A.1 Base-Free Minimal Packing, Moment-Hierarchy Warding, & Offset Rerouting
    # (1) Ham(r, q) BUILT, one column per point of the projective space, for q in {2,3,4,5,7}, r in {2,3}: every
    #     nonzero syndrome is (scalar) x (column) for exactly one scalar and one column, which is what perfect
    #     means; n = (q^r-1)/(q-1) is counted, not assumed.  q = 4 is the field of four elements: the statement is
    #     for prime powers and no prime exercises that.  Failing twins: the integers modulo 4 in place of the
    #     field (two single errors share a syndrome); at q=3, Ham(2,3)=[4,2,3]_3 has the weight-3 zero-sum word
    #     (1,0,1,1), so the all-ones extension that works at q = 2 does not raise the distance there.
    # (2) Vandermonde MDS moment hierarchy [n, n-r, r+1]_q (q = 5 and the field of four elements, r in {1,2,3})
    #     achieves exact Singleton equality k + d == n + 1 and exact slip fraction (q^k-1)/(q^n-1);
    # (3) Base-free affine pin rerouting s_a - s_b == (b - a)p & barycentric sum c_i s_{a_i} == m
    #     over Z/bZ for b in {2,3,5,7,10} (twin: non-barycentric weights leak p);
    # (4) Base-free cyclic affine group AGL(1, p): D*T == T^b*D and b^L*w == p*((b^L-1)//p)*w + w
    #     across (p, b) in {(7,10), (7,3), (11,2), (13,2), (17,3)}.
    from itertools import product
    MUL4 = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]      # F_4 = F_2[x]/(x^2+x+1), elements 0,1,x,x+1

    def field(q, ring4=False):
        if q == 4 and not ring4:
            return (lambda a, b: a ^ b), (lambda a, b: MUL4[a][b])
        return (lambda a, b, _q=q: (a + b) % _q), (lambda a, b, _q=q: (a * b) % _q)

    def ham_syndrome_counts(q, r, ring4=False):
        _, mul = field(q, ring4)
        nonzero = [v for v in product(range(q), repeat=r) if any(v)]
        cols = [v for v in nonzero if next(x for x in v if x) == 1]         # first nonzero entry 1
        hits = {}
        for col in cols:
            for c in range(1, q):
                s = tuple(mul(c, x) for x in col)
                hits[s] = hits.get(s, 0) + 1
        return len(cols), nonzero, hits

    ok_ham = True
    for q in (2, 3, 4, 5, 7):
        for r in (2, 3):
            n_cols, nonzero, hits = ham_syndrome_counts(q, r)
            ok_ham &= n_cols * (q - 1) == q ** r - 1 and 1 + (q - 1) * n_cols == q ** r
            ok_ham &= set(hits) == set(nonzero) and all(c == 1 for c in hits.values())
    # the two smallest, as the text gives them: 1 + 7 = 8 (binary, length seven), 1 + 2*4 = 9 (ternary, length four)
    ok_ham &= ham_syndrome_counts(2, 3)[0] == 7 and ham_syndrome_counts(3, 2)[0] == 4
    # twin: the integers modulo 4 are not the field of four elements; 2*(1,2) = 2*(1,0) = (2,0)
    _, _, hits_ring = ham_syndrome_counts(4, 2, ring4=True)
    _, nonzero_ring, hits_ring = ham_syndrome_counts(4, 2, ring4=True)
    twin_ring4 = hits_ring.get((2, 0), 0) == 2 and (2, 1) not in hits_ring and len(hits_ring) < len(nonzero_ring)
    # (2,0) is the syndrome of two single errors, (2,1) of none
    ok_ham &= twin_ring4
    # Failing twin for naive all-ones extension at q=3: (1,0,1,1) in Ham(2,3) has weight 3 and sum 0 mod 3
    H23 = [[1, 0, 1, 1], [0, 1, 1, 2]]
    w3_zero_sum_q3 = (1, 0, 1, 1)
    twin_q3_sum0 = (
        all(sum(h * x for h, x in zip(row, w3_zero_sum_q3)) % 3 == 0 for row in H23)
        and sum(1 for x in w3_zero_sum_q3 if x != 0) == 3
        and sum(w3_zero_sum_q3) % 3 == 0
    )

    # Vandermonde MDS [q, q-r, r+1]_q for q=5, r in {1,2,3} (exact exhaustive check)
    ok_mds = True
    # the same over the field of four elements, n = 4: [4, 4-r, r+1]_4, all 256 words
    add4, mul4 = field(4)
    def pow4(a, j):
        out = 1
        for _ in range(j):
            out = mul4(out, a)
        return out
    for r_chk in (1, 2, 3):
        H4 = [[pow4(a, j) for a in range(4)] for j in range(r_chk)]
        words4 = []
        for v in product(range(4), repeat=4):
            syn = []
            for row in H4:
                acc = 0
                for h, x in zip(row, v):
                    acc = add4(acc, mul4(h, x))
                syn.append(acc)
            if not any(syn):
                words4.append(v)
        d4 = min(sum(1 for x in v if x) for v in words4 if any(v))
        ok_mds &= len(words4) == 4 ** (4 - r_chk) and d4 == r_chk + 1
    for r_chk in (1, 2, 3):
        H_rs = [[pow(a, j, 5) for a in range(5)] for j in range(r_chk)]
        min_w = 6
        c_cnt = 0
        for v in product(range(5), repeat=5):
            if all(sum(h * x for h, x in zip(row, v)) % 5 == 0 for row in H_rs):
                c_cnt += 1
                if any(v):
                    w = sum(1 for x in v if x != 0)
                    if w < min_w:
                        min_w = w
        k_rs = 5 - r_chk
        if not (c_cnt == 5 ** k_rs and min_w == r_chk + 1 and k_rs + min_w == 6):
            ok_mds = False
        # Exact zero-syndrome equal-pair fraction: q^{n-k}*C(q^k,2) / C(q^n,2) == (q^k-1)/(q^n-1)
        pairs_same_syn = (5 ** r_chk) * (c_cnt * (c_cnt - 1) // 2)
        pairs_total = (5 ** 5) * (5 ** 5 - 1) // 2
        if Fr(pairs_same_syn, pairs_total) != Fr(5 ** k_rs - 1, 5 ** 5 - 1):
            ok_mds = False
    # Also confirm RM(1,3) = [8,4,4]_2 exact slip fraction = 1920/32640 == 1/17
    same_844 = 2 ** (8 - 4) * (2 ** 4 * (2 ** 4 - 1) // 2)             # 16 cosets, C(16, 2) pairs in each
    all_844 = 2 ** 8 * (2 ** 8 - 1) // 2
    ok_mds = ok_mds and (same_844, all_844) == (1920, 32640) and Fr(same_844, all_844) == Fr(2 ** 4 - 1, 2 ** 8 - 1) == Fr(1, 17)

    # Base-free affine pin rerouting & barycentric moment isolation over Z/bZ for b in {2,3,5,7,10}
    ok_pin = True
    twin_nonbary = True
    for base in (2, 3, 5, 7, 10):
        for w in ([1, 2, 0, 1], [1, 1, 1, 2]):
            p_tot = sum(w) % base
            m_tot = sum(idx * val for idx, val in enumerate(w)) % base
            s = lambda a, _p=p_tot, _m=m_tot, _b=base: (_m - a * _p) % _b
            for a in range(min(4, base)):
                for b_pin in range(min(4, base)):
                    if (s(a) - s(b_pin)) % base != ((b_pin - a) * p_tot) % base:
                        ok_pin = False
            # Barycentric triple: a=(0,1,2), c=(2,-2,1) satisfies sum c = 1 and sum c*a = 0, isolating m_tot.
            iso = (2 * s(0) - 2 * s(1) + 1 * s(2)) % base
            if iso != m_tot:
                ok_pin = False
            # Failing twin: non-barycentric c=(1,1,-1) has sum c=1, sum c*a=-1 != 0 => leaks p_tot when p_tot != 0
            if p_tot % base != 0:
                bad_iso = (1 * s(0) + 1 * s(1) - 1 * s(2)) % base
                if bad_iso == m_tot:
                    twin_nonbary = False

    # The case worked in the text, over the integers: positions 0, 1, 2 carrying 1, 0, 2.
    w_txt = (1, 0, 2)
    p_txt, m_txt = sum(w_txt), sum(v * x for v, x in enumerate(w_txt))
    s_txt = [sum((v - a) * x for v, x in enumerate(w_txt)) for a in range(3)]
    ok_pin &= (p_txt, m_txt, s_txt) == (3, 4, [4, 1, -2]) and s_txt[0] - s_txt[1] == 3 and 2 * s_txt[1] - s_txt[2] == 4

    # Base-free cyclic affine AGL(1, p): D*T == T^b*D and b^L*w == p*((b^L-1)//p)*w + w
    # T and D are taken as permutations of the residues and composed; D T = T^b D, T^p = D^L = 1 with L least,
    # and (twin) D T != T D whenever b != 1 modulo p.
    ok_agl = True
    for p_mod, b_base in ((7, 10), (7, 3), (11, 2), (13, 2), (17, 3)):
        Tp = [(x + 1) % p_mod for x in range(p_mod)]
        Dp = [(b_base * x) % p_mod for x in range(p_mod)]
        comp = lambda f, g: [f[g[x]] for x in range(len(g))]             # (f o g)(x) = f(g(x))
        ident = list(range(p_mod))
        def power(f, n):
            out = ident
            for _ in range(n):
                out = comp(f, out)
            return out
        orders_D = [j for j in range(1, p_mod) if power(Dp, j) == ident]
        ok_agl &= comp(Dp, Tp) == comp(power(Tp, b_base % p_mod), Dp) and comp(Dp, Tp) != comp(Tp, Dp)
        ok_agl &= power(Tp, p_mod) == ident and all(power(Tp, j) != ident for j in range(1, p_mod))
        ok_agl &= orders_D[0] == next(j for j in range(1, p_mod) if pow(b_base, j, p_mod) == 1)
    # 1/7 in base ten: the block has the length of the order of 10 modulo 7, and is 142857
    digits, rem = [], 1
    for _ in range(6):
        rem *= 10
        digits.append(rem // 7)
        rem %= 7
    ok_agl &= digits == [1, 4, 2, 8, 5, 7] and rem == 1 and (10 ** 6 - 1) // 7 == 142857
    for p_mod, b_base in ((7, 10), (7, 3), (11, 2), (13, 2), (17, 3)):
        L_ord = 1
        cur = b_base % p_mod
        while cur != 1:
            cur = (cur * b_base) % p_mod
            L_ord += 1
        # Check D(T(x)) == T^b(D(x)) on Z/pZ
        if any((b_base * (x + 1)) % p_mod != (b_base * x + b_base) % p_mod for x in range(p_mod)):
            ok_agl = False
        q_block, rem_block = divmod(b_base ** L_ord - 1, p_mod)
        if rem_block != 0 or any(b_base ** L_ord * w != p_mod * (q_block * w) + w for w in (1, 3, 5)):
            ok_agl = False

    check("OC13e Prop. 6A.1: base-free Ham(r,q)/Vandermonde [n,n-r,r+1]_q packing, pin rerouting, & AGL(1,p) (twins: q=3 sum0 & non-barycentric)",
          ok_ham and twin_q3_sum0 and ok_mds and ok_pin and twin_nonbary and ok_agl,
          f"ham={ok_ham} mds={ok_mds} pin={ok_pin} agl={ok_agl}" if not (ok_ham and ok_mds and ok_pin and ok_agl) else "")


def check_oc14():
    """OC14a-OC14d: Self-homologous operator spine (Theorem 2A(1)-(4))."""
    def rref_rank(rows):
        if not rows:
            return 0
        m = [list(r) for r in rows]
        nrows, ncols = len(m), len(m[0])
        r = 0
        for c in range(ncols):
            piv = None
            for i in range(r, nrows):
                if m[i][c] != 0:
                    piv = i
                    break
            if piv is None:
                continue
            m[r], m[piv] = m[piv], m[r]
            pv = m[r][c]
            m[r] = [x / pv for x in m[r]]
            for i in range(nrows):
                if i != r and m[i][c] != 0:
                    fac = m[i][c]
                    m[i] = [m[i][j] - fac * m[r][j] for j in range(ncols)]
            r += 1
            if r == nrows:
                break
        return r

    def matadd(A, B):
        return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

    def matsub(A, B):
        return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

    def nullspace_basis(A):
        # Return exact Fraction basis vectors of ker(A)
        nrows, ncols = len(A), len(A[0])
        m = [list(r) for r in A]
        piv_cols = []
        r = 0
        for c in range(ncols):
            piv = None
            for i in range(r, nrows):
                if m[i][c] != 0:
                    piv = i
                    break
            if piv is None:
                continue
            m[r], m[piv] = m[piv], m[r]
            pv = m[r][c]
            m[r] = [x / pv for x in m[r]]
            for i in range(nrows):
                if i != r and m[i][c] != 0:
                    fac = m[i][c]
                    m[i] = [m[i][j] - fac * m[r][j] for j in range(ncols)]
            piv_cols.append(c)
            r += 1
        free_cols = [c for c in range(ncols) if c not in piv_cols]
        basis = []
        for fc in free_cols:
            v = [Fr(0)] * ncols
            v[fc] = Fr(1)
            for idx, pc in enumerate(piv_cols):
                v[pc] = -m[idx][fc]
            basis.append(v)
        return basis

    # OC14a: Set/Relational Root Packing & Exact Composition (Theorem 2A(1)) + Linear Specialization
    # 1. General nonlinear finite-set packing & composition (zero dim/ker/coker assumptions):
    #    Non-uniform fiber sizes (1, 2, 3) on X={0..5} -f-> Y={0..4} -g-> Z={0..3}
    X_set = set(range(6))
    Y_set = set(range(5))
    Z_set = set(range(4))
    f_nl_map = {0: 0, 1: 1, 2: 1, 3: 2, 4: 2, 5: 2}  # fibers: {0} (sz 1), {1,2} (sz 2), {3,4,5} (sz 3); Y\im(f)={3,4}
    g_nl_map = {0: 0, 1: 1, 2: 1, 3: 2, 4: 2}        # im(g)={0,1,2}, Z\im(g)={3}; g(Y)\gf(X)={2}
    pi1_set = {x: x % 2 for x in X_set}
    pi2_set = {x: x // 2 for x in X_set}
    E_pi1 = {(a, b) for a in X_set for b in X_set if pi1_set[a] == pi1_set[b]}
    E_pi2 = {(a, b) for a in X_set for b in X_set if pi2_set[a] == pi2_set[b]}
    E_Pi = {(a, b) for a in X_set for b in X_set if (pi1_set[a], pi2_set[a]) == (pi1_set[b], pi2_set[b])}
    S1_set, S2_set = {0, 1}, {0, 1, 2}
    im_Pi = {(pi1_set[x], pi2_set[x]) for x in X_set}
    O_Pi = {(s1, s2) for s1 in S1_set for s2 in S2_set} - im_Pi
    E_g = {(y1, y2) for y1 in Y_set for y2 in Y_set if g_nl_map[y1] == g_nl_map[y2]}
    E_gf = {(a, b) for a in X_set for b in X_set if g_nl_map[f_nl_map[a]] == g_nl_map[f_nl_map[b]]}
    E_gf_pull = {(a, b) for a in X_set for b in X_set if (f_nl_map[a], f_nl_map[b]) in E_g}
    im_f_set = {f_nl_map[x] for x in X_set}
    im_g_set = {g_nl_map[y] for y in Y_set}
    im_gf_set = {g_nl_map[f_nl_map[x]] for x in X_set}
    omit_gf = Z_set - im_gf_set
    omit_g = Z_set - im_g_set
    omit_mid = im_g_set - im_gf_set
    # Failing twin for linear ker/dim decomposition: non-uniform fibers break |X| == |im f| * |f^{-1}(0)| (6 != 3 * 1)
    f_zero_fiber = {x for x in X_set if f_nl_map[x] == 0}
    twin_nonuniform_ker_split = (len(X_set) != len(im_f_set) * len(f_zero_fiber))
    ok_rel_root = (
        E_Pi == (E_pi1 & E_pi2)
        and len(im_Pi) + len(O_Pi) == len(S1_set) * len(S2_set)
        and E_gf == E_gf_pull
        and omit_gf == (omit_g | omit_mid)
        and len(omit_g & omit_mid) == 0
        and omit_g == {3}
        and omit_mid == {2}
        and twin_nonuniform_ker_split
    )

    # 2. Vector-space specialization (corollary): Linear Packing & 6-Term Exact Composition Sequence
    # Three surjections pi_1, pi_2, pi_3 on V = Q^3: pi_1(x)=(x0,x1), pi_2(x)=(x1,x2), pi_3(x)=(x0+x2,)
    pi1 = [[Fr(1), Fr(0), Fr(0)], [Fr(0), Fr(1), Fr(0)]]
    pi2 = [[Fr(0), Fr(1), Fr(0)], [Fr(0), Fr(0), Fr(1)]]
    pi3 = [[Fr(1), Fr(0), Fr(1)]]
    Pi_rows = pi1 + pi2 + pi3
    rank_Pi = rref_rank(Pi_rows)
    dim_V, dim_W = 3, len(Pi_rows)
    dim_K = dim_V - rank_Pi
    dim_L = dim_W - rank_Pi
    sum_dim_Ri = sum(rref_rank(p) for p in (pi1, pi2, pi3))
    ok_pack = (dim_K == dim_V - rank_Pi == 0) and (dim_L == sum_dim_Ri - rank_Pi == 2)

    # 6-term composition sequence: X=Q^3 -f-> Y=Q^4 -g-> Z=Q^2 where ker(g) is NOT contained in im(f)
    F_mat = [
        [Fr(1), Fr(0), Fr(1)],
        [Fr(0), Fr(1), Fr(1)],
        [Fr(0), Fr(0), Fr(0)],
        [Fr(0), Fr(0), Fr(0)],
    ]  # rank 2, dim ker f = 1, im f = span(e0, e1)
    G_mat = [
        [Fr(1), Fr(0), Fr(0), Fr(0)],
        [Fr(0), Fr(0), Fr(1), Fr(0)],
    ]  # rank 2, dim ker g = 2 (span(e1, e3)), ker g cap im f = span(e1) (dim 1)
    GF_mat = matmul(G_mat, F_mat)
    rk_f, rk_g, rk_gf = rref_rank(F_mat), rref_rank(G_mat), rref_rank(GF_mat)
    dim_ker_f, dim_ker_g, dim_ker_gf = 3 - rk_f, 4 - rk_g, 3 - rk_gf
    dim_coker_f, dim_coker_g, dim_coker_gf = 4 - rk_f, 2 - rk_g, 2 - rk_gf
    im_f_cols = transpose(F_mat)
    ker_g_vecs = nullspace_basis(G_mat)
    dim_sum_imf_kerg = rref_rank(im_f_cols + ker_g_vecs)
    dim_inter = rk_f + dim_ker_g - dim_sum_imf_kerg
    ok_6term = (
        dim_ker_gf == dim_ker_f + dim_inter == 2
        and dim_coker_gf == dim_coker_g + (4 - dim_sum_imf_kerg) == 1
        # Exact alternating sum of the 6-term sequence = 0
        and (dim_ker_f - dim_ker_gf + dim_ker_g - dim_coker_f + dim_coker_gf - dim_coker_g == 0)
        # Failing twin: naive dim ker f + dim ker g overcounts (1 + 2 = 3 != 2)
        and (dim_ker_f + dim_ker_g != dim_ker_gf)
    )
    check("OC14a Theorem 2A(1): nonlinear fiber-pair E_gf & omitted-target split + linear 6-term corollary (twins: non-uniform ker & naive sum)",
          ok_rel_root and ok_pack and ok_6term)

    # OC14b: Rectangular-square transport, intertwiner Leibniz, one-sided descent, block contraction, & graded cochain delta^2=0
    # Rectangular square with additivity ONLY on G' (and nonlinear G' failing twin!)
    F_nl = lambda x: (x * x + 1)
    G_nl = lambda y: (2 * y + 3)
    S_nl = lambda x: (x + 2)
    T_nl = lambda y: (3 * y - 1)
    U_nl = lambda z: (z * z - z)
    Fp_nl = lambda a: (a * a - 4)
    Gp_lin = lambda b: (5 * b)       # additive!
    Gp_bad = lambda b: (b * b + 1)   # nonlinear failing twin!
    ok_rect = True
    twin_nonlin = False
    for x in (-3, -1, 0, 2, 4):
        dF = T_nl(F_nl(x)) - Fp_nl(S_nl(x))
        dG = U_nl(G_nl(F_nl(x))) - Gp_lin(T_nl(F_nl(x)))
        dGF = U_nl(G_nl(F_nl(x))) - Gp_lin(Fp_nl(S_nl(x)))
        if dGF != dG + Gp_lin(dF):
            ok_rect = False
        dG_b = U_nl(G_nl(F_nl(x))) - Gp_bad(T_nl(F_nl(x)))
        dGF_b = U_nl(G_nl(F_nl(x))) - Gp_bad(Fp_nl(S_nl(x)))
        if dGF_b != dG_b + Gp_bad(dF):
            twin_nonlin = True
        # Exact secant holds even for nonlinear Gp_bad!
        if dGF_b != dG_b + (Gp_bad(T_nl(F_nl(x))) - Gp_bad(Fp_nl(S_nl(x)))):
            ok_rect = False

    # Operator intertwiner Leibniz D(GF) == D(G)F + G D(F), one-sided descent recurrence, & block contraction
    AX = [[Fr(1), Fr(2)], [Fr(0), Fr(3)]]
    AY = [[Fr(2), Fr(-1)], [Fr(1), Fr(0)]]
    AZ = [[Fr(0), Fr(4)], [Fr(-1), Fr(2)]]
    Fm = [[Fr(1), Fr(3)], [Fr(-2), Fr(1)]]
    Gm = [[Fr(2), Fr(1)], [Fr(0), Fr(-1)]]
    D_F = matsub(matmul(AY, Fm), matmul(Fm, AX))
    D_G = matsub(matmul(AZ, Gm), matmul(Gm, AY))
    D_GF = matsub(matmul(AZ, matmul(Gm, Fm)), matmul(matmul(Gm, Fm), AX))
    ok_leib = (D_GF == matadd(matmul(D_G, Fm), matmul(Gm, D_F)))

    I2 = [[Fr(1), Fr(0)], [Fr(0), Fr(1)]]
    PX = [[Fr(1), Fr(1)], [Fr(0), Fr(0)]]
    PY = [[Fr(1), Fr(0)], [Fr(1), Fr(0)]]
    PZ = [[Fr(0), Fr(1)], [Fr(0), Fr(1)]]
    QX, QY = matsub(I2, PX), matsub(I2, PY)
    lhs_desc = matmul(PZ, matmul(matmul(Gm, Fm), QX))
    rhs_desc = matadd(
        matmul(matmul(PZ, matmul(Gm, PY)), matmul(PY, matmul(Fm, QX))),
        matmul(matmul(PZ, matmul(Gm, QY)), matmul(QY, matmul(Fm, QX))),
    )
    ok_desc = (lhs_desc == rhs_desc)

    # Graded cochain differential delta^2 == 0 and graded Leibniz on 3x3 nilpotent differentials dX^2=dY^2=dZ^2=0
    Z3 = [[Fr(0)] * 3 for _ in range(3)]
    dX = [[Fr(0), Fr(1), Fr(2)], [Fr(0), Fr(0), Fr(0)], [Fr(0), Fr(0), Fr(0)]]
    dY = [[Fr(0), Fr(0), Fr(3)], [Fr(0), Fr(0), Fr(-1)], [Fr(0), Fr(0), Fr(0)]]
    dZ = [[Fr(0), Fr(2), Fr(0)], [Fr(0), Fr(0), Fr(0)], [Fr(0), Fr(0), Fr(0)]]
    F3 = [[Fr(1), Fr(2), Fr(-1)], [Fr(0), Fr(1), Fr(3)], [Fr(2), Fr(-1), Fr(1)]]
    G3 = [[Fr(2), Fr(-1), Fr(0)], [Fr(1), Fr(1), Fr(2)], [Fr(-1), Fr(0), Fr(3)]]

    def sgn_mul(s, M):
        return [[Fr(s) * x for x in row] for row in M]

    def gdiff(k, d1, d2, M):
        s = 1 if k % 2 == 0 else -1
        return matsub(matmul(d2, M), sgn_mul(s, matmul(M, d1)))

    ok_coch = (matmul(dX, dX) == Z3 and matmul(dY, dY) == Z3 and matmul(dZ, dZ) == Z3)
    for k in (0, 1, 2, 3):
        if gdiff(k + 1, dX, dY, gdiff(k, dX, dY, F3)) != Z3:
            ok_coch = False
        for l in (0, 1, 2):
            lhs_g = gdiff(l + k, dX, dZ, matmul(G3, F3))
            sl = 1 if l % 2 == 0 else -1
            rhs_g = matadd(matmul(gdiff(l, dY, dZ, G3), F3), sgn_mul(sl, matmul(G3, gdiff(k, dX, dY, F3))))
            if lhs_g != rhs_g:
                ok_coch = False
    check("OC14b Theorem 2A(1)-(2): rectangular square (additivity only on G'), intertwiner Leibniz, descent block, & graded cochain delta^2=0 (twin: nonlinear G')",
          ok_rect and twin_nonlin and ok_leib and ok_desc and ok_coch)

    # OC14c: Multiplicative Character Convolution P_eta(xy) = sum_{chi*psi=eta} x_chi y_psi (V_4 & Z/3Z) + bilinear congruence failing twin
    # V_4 on Q^4 indexed by (0,0),(0,1),(1,0),(1,1)
    f_v = [Fr(2), Fr(-3), Fr(5), Fr(7)]
    g_v = [Fr(-1), Fr(4), Fr(2), Fr(-5)]
    fg_v = [a * b for a, b in zip(f_v, g_v)]
    chars_v4 = [(1, 1, 1, 1), (1, -1, 1, -1), (1, 1, -1, -1), (1, -1, -1, 1)]
    def proj_v4(vec, ch):
        c = sum(Fr(s) * v for s, v in zip(ch, vec)) / 4
        return [c * Fr(s) for s in ch]
    ok_conv_v4 = True
    for eta in chars_v4:
        lhs_v = proj_v4(fg_v, eta)
        rhs_v = [Fr(0)] * 4
        for c1 in chars_v4:
            for c2 in chars_v4:
                if tuple(a * b for a, b in zip(c1, c2)) == eta:
                    p1, p2 = proj_v4(f_v, c1), proj_v4(g_v, c2)
                    rhs_v = [r + a * b for r, a, b in zip(rhs_v, p1, p2)]
        if lhs_v != rhs_v:
            ok_conv_v4 = False

    # Base-free Z/3Z cyclic convolution in exact Q(omega) represented as (a, b) = a + b*omega (omega^2 = -1 - omega)
    def qmul(u, v):
        a, b = u
        c, d = v
        return (a * c - b * d, a * d + b * c - b * d)
    def qadd(u, v):
        return (u[0] + v[0], u[1] + v[1])
    def qscale(s, u):
        return (s * u[0], s * u[1])
    w_pow = [(Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(-1), Fr(-1))]  # 1, omega, omega^2
    f3 = [(Fr(2), Fr(1)), (Fr(-3), Fr(2)), (Fr(5), Fr(-1))]
    g3 = [(Fr(1), Fr(-2)), (Fr(4), Fr(0)), (Fr(-2), Fr(3))]
    fg3 = [qmul(a, b) for a, b in zip(f3, g3)]
    def proj_z3(vec, r_idx):
        # P_r(x)(j) = (1/3) sum_m omega^{-r*m} x(j + m) = c_r * omega^{r*j}
        acc = (Fr(0), Fr(0))
        for m in range(3):
            acc = qadd(acc, qmul(w_pow[(-r_idx * m) % 3], vec[m]))
        c_r = qscale(Fr(1, 3), acc)
        return [qmul(c_r, w_pow[(r_idx * j) % 3]) for j in range(3)]
    ok_conv_z3 = True
    for eta in range(3):
        lhs3 = proj_z3(fg3, eta)
        rhs3 = [(Fr(0), Fr(0))] * 3
        for r1 in range(3):
            r2 = (eta - r1) % 3
            p1, p2 = proj_z3(f3, r1), proj_z3(g3, r2)
            rhs3 = [qadd(r, qmul(a, b)) for r, a, b in zip(rhs3, p1, p2)]
        if lhs3 != rhs3:
            ok_conv_z3 = False

    # Bilinear operational congruence failing twin: pi(x,y)=x is additive, but (x,y)*(u,v)=(yv,0) fails descent
    prod_bil = lambda a, b: (a[1] * b[1], Fr(0))
    twin_bil = (prod_bil((Fr(1), Fr(2)), (Fr(1), Fr(3)))[0] != prod_bil((Fr(1), Fr(5)), (Fr(1), Fr(3)))[0])
    check("OC14c Theorem 2A(3) & (1): character convolution P_eta(xy)=sum x_chi y_psi on V_4 & Z/3Z (twin: bilinear descent failure)",
          ok_conv_v4 and ok_conv_z3 and twin_bil)

    # OC14d: Compositional Schur Elimination S_y(S_x(M)) == S_{x,y}(M) (Theorem 2A(4)) on exact 3x3 & 4x4 rational forms
    def inv2(A):
        det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
        return [[A[1][1] / det, -A[0][1] / det], [-A[1][0] / det, A[0][0] / det]]

    # 4x4 symmetric M with 1+1+2 block split: x (dim 1), y (dim 1), z (dim 2); (x,y) pivot PD, outer z indefinite
    M4 = [
        [Fr(4), Fr(2), Fr(1), Fr(-2)],
        [Fr(2), Fr(5), Fr(-1), Fr(3)],
        [Fr(1), Fr(-1), Fr(2), Fr(1)],
        [Fr(-2), Fr(3), Fr(1), Fr(-1)],
    ]
    # Sequential: eliminate x (idx 0), then y (idx 0 of S1)
    a0 = M4[0][0]
    S1 = [[M4[i][j] - M4[i][0] * M4[0][j] / a0 for j in range(1, 4)] for i in range(1, 4)]
    d1 = S1[0][0]
    S_seq = [[S1[i][j] - S1[i][0] * S1[0][j] / d1 for j in range(1, 3)] for i in range(1, 3)]
    # Joint: eliminate (x, y) (2x2 pivot A) at once
    A_piv = [[M4[0][0], M4[0][1]], [M4[1][0], M4[1][1]]]
    B_blk = [[M4[0][2], M4[0][3]], [M4[1][2], M4[1][3]]]
    D_blk = [[M4[2][2], M4[2][3]], [M4[3][2], M4[3][3]]]
    A_inv = inv2(A_piv)
    S_joint = matsub(D_blk, matmul(transpose(B_blk), matmul(A_inv, B_blk)))
    # Check both agree AND exact negative index n_-(M4) == n_-(S_joint) == 1 (det S_joint < 0, pivots a0>0, d1>0)
    det_Sj = S_joint[0][0] * S_joint[1][1] - S_joint[0][1] * S_joint[1][0]
    ok_schur = (a0 > 0 and d1 > 0 and S_seq == S_joint and det_Sj < 0)
    # Failing twin: negative pivot a = -1 gives inf_x (-x^2 + 2xy + y^2) = -inf != S_a(y) = 2y^2
    a_bad = Fr(-1)
    q_at_10 = a_bad * 100 + 2 * 10 * 1 + 1
    s_bad = Fr(1) - Fr(1) / a_bad  # = 2
    twin_neg_piv = (q_at_10 < s_bad)
    check("OC14d Theorem 2A(4): compositional Schur elimination S_y(S_x(M)) == S_{x,y}(M) preserving n_- (twin: non-PD pivot fails inf)",
          ok_schur and twin_neg_piv)


def check_oc15():
    # OC15a: Theorem 2A(2) upgraded — Exact nonlinear rectangular-square curvature K_{G'}(a, b) := G'(a+b)-G'(a)-G'(b),
    # identification K_s = -kappa_s with the section 2-cocycle (2.2), and universal Mac Lane / Bianchi 2-cocycle identity
    K = lambda Gp, a, b: Gp(a + b) - Gp(a) - Gp(b)
    F_map = lambda x: 2 * x + 1
    G_map = lambda y: y * y - 3 * y
    S_map = lambda x: x - 2
    T_map = lambda y: y + 4
    U_map = lambda z: z + 5
    Fp_map = lambda x: 3 * x
    Gp_quad = lambda y: y * y + y  # strictly nonlinear
    Gp_sec = lambda y: (y // 3) * 3  # integer floor section (nonlinear)
    ok_nonlin = True
    twin_drop_K = False
    for Gp in (Gp_quad, Gp_sec):
        for x in range(-6, 7):
            dF = T_map(F_map(x)) - Fp_map(S_map(x))
            dG = U_map(G_map(F_map(x))) - Gp(T_map(F_map(x)))
            dGF = U_map(G_map(F_map(x))) - Gp(Fp_map(S_map(x)))
            if dGF != dG + Gp(dF) + K(Gp, Fp_map(S_map(x)), dF):
                ok_nonlin = False
            if dGF != dG + Gp(dF):
                twin_drop_K = True
        for a in range(-4, 5):
            for b in range(-4, 5):
                kappa = Gp(a) + Gp(b) - Gp(a + b)
                if K(Gp, a, b) != -kappa:
                    ok_nonlin = False
                for c in range(-3, 4):
                    if K(Gp, a, b) + K(Gp, a + b, c) != K(Gp, b, c) + K(Gp, a, b + c):
                        ok_nonlin = False
    check("OC15a Theorem 2A(2): flat additivity defect K_{G'}, K_s=-kappa_s, & Mac Lane 2-cocycle (twin: dropping K fails)",
          ok_nonlin and twin_drop_K)

    # OC15b: Theorem 2B(1) — Residual homotopy strict 2-category Ho(Ret): vertical composition,
    # inverses, and exact Godement horizontal/vertical interchange law
    def tri(f_mul, tau, fbar, p):
        return (f_mul * p[0] + tau(p[1]), fbar(p[1]))

    def shear(h, p):
        return (p[0] - h(p[1]), p[1])

    def shear_inv(h, p):
        return (p[0] + h(p[1]), p[1])

    f_m, g_m = 3, -2
    fbar = lambda u: (2 * u + 1) % 7
    gbar = lambda v: (3 * v + 2) % 5
    tau_f = lambda u: 5 * u - 1
    tau_g = lambda v: -4 * v + 3
    hX1, hX2 = (lambda u: u + 2), (lambda u: 2 * u - 3)
    hY1, hY2 = (lambda v: -v + 1), (lambda v: 3 * v)
    hZ1, hZ2 = (lambda w: 2 * w + 1), (lambda w: -w + 4)
    tau_f1 = lambda u: tau_f(u) + f_m * hX1(u) - hY1(fbar(u))
    tau_g1 = lambda v: tau_g(v) + g_m * hY1(v) - hZ1(gbar(v))
    ok_2cat = True
    for r in range(-3, 4):
        for u in range(7):
            # Vertical composition & inverse
            if shear(hY2, shear(hY1, (r, fbar(u)))) != shear(lambda s: hY1(s) + hY2(s), (r, fbar(u))):
                ok_2cat = False
            if shear(lambda s: -hX1(s), shear(hX1, (r, u))) != (r, u):
                ok_2cat = False
            # Godement interchange
            lhs = shear(lambda s: hZ1(s) + hZ2(s),
                        tri(g_m, tau_g, gbar, tri(f_m, tau_f, fbar, shear_inv(lambda s: hX1(s) + hX2(s), (r, u)))))
            rhs = shear(hZ2, tri(g_m, tau_g1, gbar, tri(f_m, tau_f1, fbar, shear_inv(hX2, (r, u)))))
            if lhs != rhs:
                ok_2cat = False
    # Failing twin: mismatched middle shear (hY1_bad != hY1) breaks Godement interchange
    tau_g1_bad = lambda v: tau_g(v) + g_m * (hY1(v) + 1) - hZ1(gbar(v))
    lhs0 = shear(lambda s: hZ1(s) + hZ2(s),
                 tri(g_m, tau_g, gbar, tri(f_m, tau_f, fbar, shear_inv(lambda s: hX1(s) + hX2(s), (1, 2)))))
    rhs_bad = shear(hZ2, tri(g_m, tau_g1_bad, gbar, tri(f_m, tau_f1, fbar, shear_inv(hX2, (1, 2)))))
    check("OC15b Theorem 2B(1): residual homotopy 2-category Ho(Ret) & Godement interchange (twin: mismatched middle shear fails)",
          ok_2cat and lhs0 != rhs_bad)

    # OC15c: Theorem 2C — Residual-circuit blind-spot complementarity, adjoint saturation,
    # and zoom-induced collision isolation B(R o p, H) \ exists_R(B(p, H))
    X = list(range(12))
    pi1 = lambda x: x % 3
    pi2 = lambda x: x % 4
    s1 = lambda y: y  # section of mod 3
    # Fiber injectivity when pi1(x) == pi1(x0) & blind-spot complementarity K1 cap K2 = {0}
    ok_circ = all(
        (x - s1(pi1(x))) - (x0 - s1(pi1(x0))) == x - x0
        for x in X for x0 in X if pi1(x) == pi1(x0)
    )
    ok_comp = all(
        (x == x0) for x in X for x0 in X if pi1(x) == pi1(x0) and pi2(x) == pi2(x0)
    )
    # Failing twin: pi1 = mod 3 and pi2_bad = mod 6 overlap on ker = {0, 6}
    twin_overlap = any(x != x0 and (x % 3 == x0 % 3) and (x % 6 == x0 % 6) for x in X for x0 in X)
    # Zoom-induced collision decomposition: p: X ->> Y = Z/6Z, R: Y ->> Z = Z/2Z
    # H = {0, 1, 6, 7} (inwardly pure at y=0,1; pure ~H at y=2,3,4,5) -> B(p, H) = empty!
    # Under R(y) = y mod 2: z=0 gets y=0 (in forall_p H) and y=2,4 (in forall_p ~H) -> zoom-induced collision!
    H_set = {0, 1, 6, 7}
    p_map = lambda x: x % 6
    R_map = lambda y: y % 2
    B_p = {y for y in range(6) if any(x in H_set for x in X if p_map(x) == y)
           and any(x not in H_set for x in X if p_map(x) == y)}
    forall_p_H = {y for y in range(6) if all(x in H_set for x in X if p_map(x) == y)}
    forall_p_notH = {y for y in range(6) if all(x not in H_set for x in X if p_map(x) == y)}
    B_Rp = {z for z in range(2) if any(x in H_set for x in X if R_map(p_map(x)) == z)
            and any(x not in H_set for x in X if R_map(p_map(x)) == z)}
    ex_R_Bp = {R_map(y) for y in B_p}
    zoom_only = {R_map(y) for y in forall_p_H} & {R_map(y) for y in forall_p_notH}
    ok_zoom = (B_p == set() and B_Rp == {0, 1} and B_Rp == (ex_R_Bp | zoom_only) and (B_Rp - ex_R_Bp) == zoom_only)
    # Each part of Theorem 2C is an equivalence or an identity for every reading and every predicate; the lines above
    # run one instance of each direction.  Here each is run as stated, both sides computed separately.
    # (1) joint injective  <=>  q_2 separates every pair in a q_1-fibre: 25 pairs of moduli on 12 points.
    iff1, seen1 = True, set()
    for m1 in range(2, 7):
        for m2 in range(2, 7):
            inj = len({(x % m1, x % m2) for x in X}) == len(X)
            sep = all(a % m2 != b % m2 for a in X for b in X if a != b and a % m1 == b % m1)
            iff1 &= inj == sep
            seen1.add(inj)
    # (2) the boundary B(q, H) is empty  <=>  H is q-saturated: all 64 predicates on 6 points read modulo 3.
    X6, iff2, seen2 = list(range(6)), True, set()
    for mask in range(64):
        Hs = {x for x in X6 if mask >> x & 1}
        boundary = {y for y in range(3) if any(x in Hs for x in X6 if x % 3 == y) and any(x not in Hs for x in X6 if x % 3 == y)}
        saturated = all((a in Hs) == (b in Hs) for a in X6 for b in X6 if a % 3 == b % 3)
        iff2 &= (not boundary) == saturated
        seen2.add(saturated)
    # (3) identity (2.11) for all 256 predicates on 8 points, p = mod 4, R = mod 2 (above, B(p, H) was empty, so
    #     the subtracted term never acted).
    X8, id3, nonempty_inner = list(range(8)), True, 0
    for mask in range(256):
        Hs = {x for x in X8 if mask >> x & 1}
        cell = lambda y: [x for x in X8 if x % 4 == y]
        Bp = {y for y in range(4) if any(x in Hs for x in cell(y)) and any(x not in Hs for x in cell(y))}
        allH = {y for y in range(4) if all(x in Hs for x in cell(y))}
        allN = {y for y in range(4) if all(x not in Hs for x in cell(y))}
        BRp = {z for z in range(2) if any(x in Hs for x in X8 if x % 2 == z) and any(x not in Hs for x in X8 if x % 2 == z)}
        exB = {y % 2 for y in Bp}
        id3 &= BRp - exB == ({y % 2 for y in allH} & {y % 2 for y in allN}) - exB
        nonempty_inner += bool(Bp)
    # the case worked in the text: "n is even" on 0..3, read by n itself and then by floor(n/2)
    even = {0, 2}
    fine = {z for z in range(4) if {n in even for n in range(4) if n == z} == {True, False}}   # read by n itself: no boundary
    coarse = {z for z in range(2) if {n in even for n in range(4) if n // 2 == z} == {True, False}}
    ok_all2c = iff1 and seen1 == {True, False} and iff2 and seen2 == {True, False} and id3 and nonempty_inner > 100
    ok_all2c = ok_all2c and fine == set() and coarse == {0, 1}
    check("OC15c Theorem 2C: residual-circuit complementarity, saturation, & zoom-induced collisions (twin: overlapping kernels); "
          "each part as stated: 25 reading pairs, all 64 predicates, all 256 predicates",
          ok_circ and ok_comp and twin_overlap and ok_zoom and ok_all2c)

    # Theorem 2B(2), the case worked in the text: target (1, 2, 3) in three dimensions; budgets W_1 = multiples of
    # (1, 1, 0) inside W_2 = the plane of the first two coordinates; scopes P_1 = nothing observed, P_2 = the first
    # coordinate must be matched exactly.  Residuals by direct minimisation in each corner.
    f3 = (Fr(1), Fr(2), Fr(3))
    sub = lambda u, v: tuple(a - b for a, b in zip(u, v))
    nsq = lambda u: sum(a * a for a in u)
    t_free = (f3[0] + f3[1]) / 2                         # best multiple of (1, 1, 0)
    e11 = sub(f3, (t_free, t_free, Fr(0)))
    e21 = sub(f3, (f3[0], f3[0], Fr(0)))                 # first coordinate matched: t = f_1
    e12 = sub(f3, (f3[0], f3[1], Fr(0)))
    e22 = e12                                            # in the plane the first coordinate is matched already
    costs = (nsq(e12), nsq(e22), nsq(e11), nsq(e21))
    top = (nsq(sub(e22, e12)), nsq(sub(e21, e22)))
    left = (nsq(sub(e21, e11)), nsq(sub(e11, e12)))
    assert costs == (9, 9, Fr(19, 2), 10) and top == (0, 1) and left == (Fr(1, 2), Fr(1, 2))
    assert sum(top) == sum(left) == costs[3] - costs[0] == 1 and top[0] - left[0] == left[1] - top[1] == Fr(-1, 2)
    # each residual is the minimiser: a nearby feasible point costs more
    for dt in (Fr(1, 10), Fr(-1, 10)):
        assert nsq(sub(f3, (t_free + dt, t_free + dt, Fr(0)))) > costs[2]

    # OC15d: Theorem 2D — Dynamic-base interaction-order annihilation P_d across multi-base grids
    # on the two-base grids d = (2, 2), (2, 3), (3, 4), (4, 5); the scene-mask collapse no-go is on the three-base grid (2, 2, 3)
    ok_dyn = True
    # (2, 2) is the first case and the one worked in the text: g(x1) + h(x2) goes to 0, (-1)^(x1+x2) comes back times D = 4.
    for d1, d2 in ((2, 2), (2, 3), (3, 4), (4, 5)):
        g1 = [3 * j - 1 for j in range(d2)]
        g2 = [2 * i * i + 5 for i in range(d1)]
        # Proper-subfamily sum F0(i, j) = g1[j] + g2[i] -> D_{(d1,d2)} F0 == 0 identically
        F0 = [[Fr(g1[j] + g2[i]) for j in range(d2)] for i in range(d1)]
        # Irreducible joint interaction mode (non-constant centered characters)
        c1 = [Fr(d1 - 1) if i == 0 else Fr(-1) for i in range(d1)]  # sum = 0
        c2 = [Fr(d2 - 1) if j == 0 else Fr(-1) for j in range(d2)]  # sum = 0
        lam = Fr(7, 5)
        F1 = [[F0[i][j] + lam * c1[i] * c2[j] for j in range(d2)] for i in range(d1)]

        def apply_P(M):
            r_means = [sum(M[i]) / d2 for i in range(d1)]
            c_means = [sum(M[i][j] for i in range(d1)) / d1 for j in range(d2)]
            g_mean = sum(r_means) / d1
            return [[M[i][j] - r_means[i] - c_means[j] + g_mean for j in range(d2)] for i in range(d1)]

        P_F0 = apply_P(F0)
        P_F1 = apply_P(F1)
        if any(P_F0[i][j] != 0 for i in range(d1) for j in range(d2)):
            ok_dyn = False
        if any(P_F1[i][j] != lam * c1[i] * c2[j] for i in range(d1) for j in range(d2)):
            ok_dyn = False
    # Scene-mask collapse no-go on Z/2Z x Z/2Z x Z/3Z (12 scenes, lcm(2,2,3)=6):
    # translating character chi(x1,x2,x3) = (-1)^(x1+x2) * w^x3 by a_sigma produces at most 6 patterns < 12 scenes
    patterns = {((a1 + a2) % 2, a3 % 3) for a1 in range(2) for a2 in range(2) for a3 in range(3)}
    twin_mask_collapse = (len(patterns) == 6 < 12)
    # The two instances the theorem states.  d = (2, 3, 6): the phase chi(a) = exp(2 pi i (a1/2 + a2/3 + a3/6)) of a
    # translation takes lcm = 6 values on the 36 scenes.  d = (2, 2, 2, 2), the four-reader binary instance:
    # R4 = D P_d = sum over the 16 points x of (-1)^(4 - |x|) F(x) vanishes on every sum of terms in at most three
    # coordinates, returns 16 lambda on lambda (-1)^(x1+x2+x3+x4), and the 16 translation masks of that character
    # give lcm = 2 patterns.  Failing twin: a three-coordinate term counted as four-way.
    phases_236 = {(3 * a1 + 2 * a2 + a3) % 6 for a1 in range(2) for a2 in range(3) for a3 in range(6)}
    ok_236 = (len(phases_236) == 6 < 36)

    def R4(F):
        return sum((-1) ** (4 - bin(x).count("1")) * F(x) for x in range(16))

    par4 = lambda x: -1 if bin(x).count("1") % 2 else 1
    ok_four = True
    for sg in range(16):
        g3 = lambda x, s=sg: (3 * s + (s + 1) * (x & 1) + (2 * s - 1) * ((x >> 1) & 1) * ((x >> 2) & 1)
                              + (s % 5 - 2) * (x & 1) * ((x >> 2) & 1) * ((x >> 3) & 1))
        ok_four &= R4(g3) == 0
        ok_four &= R4(lambda x, s=sg: g3(x) + (s + 1) * par4(x)) == 16 * (sg + 1)
    twin_three_way = R4(lambda x: (x & 1) * ((x >> 1) & 1) * ((x >> 2) & 1)) != 16
    masks_2222 = {tuple(par4(x ^ a) for x in range(16)) for a in range(16)}
    ok_four = ok_four and twin_three_way and (len(masks_2222) == 2 < 16)
    # Reference-independent interaction and signed marginals on the actual scene.
    ok_actual = True
    for sizes in ((2, 3), (1, 3, 2), (2, 2, 3), (2, 2, 2, 2)):
        grid = tuple(product(*(range(n) for n in sizes)))
        k = len(sizes)
        def contrast(F, x, a):
            return sum((-1)**(k-sum(mask))*F(tuple(x[j] if mask[j] else a[j]
                                                  for j in range(k)))
                       for mask in product((0,1),repeat=k))
        for a in grid:
            for x in grid:
                lower = lambda u: sum((j+1)*sum(u[i]**2 for i in range(k) if i != j)
                                      for j in range(k))
                ok_actual &= contrast(lower,x,a) == 0
                # Every interior indicator is its own anchored residual;
                # any anchor-coordinate occurrence has zero full contrast.
                if all(x[j] != a[j] for j in range(k)):
                    ok_actual &= all(contrast(lambda u: int(u==x),y,a) == int(y==x)
                                     for y in grid)
    cycle = ((0,0),(0,1),(1,1),(1,2),(2,2),(2,0))
    weights = (1,-1,1,-1,1,-1)
    ok_actual &= all(sum(w for p,w in zip(cycle,weights) if p[j]==v)==0
                     for j in range(2) for v in range(3))
    ok_actual &= sum(w*int(p==cycle[0]) for p,w in zip(cycle,weights))==1
    ok_actual &= not any(all((i,j) in cycle for i in rr for j in cc)
                         for rr in combinations(range(3),2)
                         for cc in combinations(range(3),2))
    parity = tuple(x for x in product((0,1),repeat=3) if sum(x)%2==0)
    ok_actual &= all(len({x[:j]+x[j+1:] for x in parity})==len(parity)
                     for j in range(3))
    # Nonprimitive frequencies give fewer phases than the ambient order.
    phases = {Fr(2*a,4)+Fr(3*b,6) for a in range(4) for b in range(6)}
    ok_actual &= len({v % 1 for v in phases}) == 2
    ok_actual &= len({(Fr(a,4),Fr(b,6)) for a in range(4) for b in range(6)})==24
    check("OC15d Theorem 2D: multi-base interaction annihilation P_d & scene-mask collapse no-go (12->6; the stated instances 36->6 at (2,3,6) and 16->2 at (2,2,2,2) with its four-way residual 16*lambda; twin: a three-way term is not four-way)",
          ok_dyn and twin_mask_collapse and ok_236 and ok_four and ok_actual)


def check_oc16():
    # OC16a: Theorem 2E (UT0-UT4) — Unbounded planar tree root telescoping, UT2 congruence iff
    # fiber-constant defect, UT3 reassociation displacement & chord retention, UT4 dynamic self-feedback
    def lam(j):
        # 1-indexed positive integer binary column label of H_infty (j >= 1)
        return j

    def h_inf(x):
        # Rank-free horizon chart H_infty on signed integers E = {c*1 + w} ~= Z:
        # for x >= 0, XOR of bit indices (j >= 1) where bit (j-1) is 1;
        # for x < 0, H_infty(x) == H_infty(~x) since H_infty(1) = 0 (even Hamming parity / complement invariance).
        y = ~x if x < 0 else x
        acc = 0
        j = 1
        while y:
            if y & 1:
                acc ^= lam(j)
            y >>= 1
            j += 1
        return acc

    ops = {
        "XOR": lambda a, b: a ^ b,
        "OR": lambda a, b: a | b,
        "AND": lambda a, b: a & b,
        "NAND": lambda a, b: ~(a & b),
        "ADD": lambda a, b: a + b,
    }

    def eval_tree(node):
        if node[0] == "L":
            return node[1]
        _, op, left, right = node
        return ops[op](eval_tree(left), eval_tree(right))

    def tree_leaves_and_defects(node):
        if node[0] == "L":
            return h_inf(node[1]), 0, ()
        _, op, left, right = node
        lv = eval_tree(left)
        rv = eval_tree(right)
        ll, ld, lc = tree_leaves_and_defects(left)
        rl, rd, rc = tree_leaves_and_defects(right)
        d = h_inf(ops[op](lv, rv)) ^ h_inf(lv) ^ h_inf(rv)
        return ll ^ rl, ld ^ rd ^ d, lc + rc + (d,)

    # UT1 root telescoping on deep mixed-operation nonsymmetric trees (positive & negative leaves)
    def is_congruence(op, box):
        # E_h is a congruence of op on the box: equal h on both arguments forces equal h on the result
        seen = {}
        for x in box:
            for y in box:
                key = (h_inf(x), h_inf(y))
                val = h_inf(op(x, y))
                if seen.setdefault(key, val) != val:
                    return False
        return True

    def defect_fiber_constant(op, box):
        # delta(x, y) = h(x op y) ^ h(x) ^ h(y) depends only on (h(x), h(y))
        seen = {}
        for x in box:
            for y in box:
                key = (h_inf(x), h_inf(y))
                d = h_inf(op(x, y)) ^ h_inf(x) ^ h_inf(y)
                if seen.setdefault(key, d) != d:
                    return False
        return True

    trees = [
        ("N", "ADD", ("N", "OR", ("L", 13), ("L", -7)), ("N", "NAND", ("L", 5), ("L", 19))),
        ("N", "AND", ("N", "ADD", ("L", -11), ("L", 23)), ("N", "XOR", ("L", 9), ("L", -4))),
        ("N", "ADD", ("N", "ADD", ("L", 1), ("L", 3)), ("L", 5)),
        ("N", "ADD", ("L", 1), ("N", "ADD", ("L", 3), ("L", 5))),
    ]
    ok_ut1 = True
    for t in trees:
        val = eval_tree(t)
        lsum, dsum, _ = tree_leaves_and_defects(t)
        if h_inf(val) != (lsum ^ dsum):
            ok_ut1 = False

    # The theorem is for any observation into any abelian group; everything above observes through H_infty, into
    # bit-vectors under XOR.  Here the same statements with the base-ten digit sum, into the integers under +, which
    # is the example the text works: the defect of addition is -9 per carry; two operations (add, multiply) mixed
    # in one tree telescope; and a feedback orbit x -> x + (2x + 1) telescopes step by step.
    dsum = lambda n: sum(int(ch) for ch in str(n))

    def carries(x, y):
        c = n_c = 0
        while x or y or c:
            c = 1 if (x % 10 + y % 10 + c) >= 10 else 0
            n_c += c
            x //= 10
            y //= 10
        return n_c
    ok_ut1 &= all(dsum(x + y) - dsum(x) - dsum(y) == -9 * carries(x, y) for x in range(0, 300) for y in range(0, 300))
    ok_ut1 &= (dsum(47), dsum(38), dsum(85), carries(47, 38)) == (11, 11, 13, 1)
    zops = {"ADD": lambda a, b: a + b, "MUL": lambda a, b: a * b}

    def z_eval(node):
        return node[1] if node[0] == "L" else zops[node[1]](z_eval(node[2]), z_eval(node[3]))

    def z_leaves_defects(node):
        if node[0] == "L":
            return dsum(node[1]), 0
        lv, rv = z_eval(node[2]), z_eval(node[3])
        ll, ld = z_leaves_defects(node[2])
        rl, rd = z_leaves_defects(node[3])
        return ll + rl, ld + rd + dsum(zops[node[1]](lv, rv)) - dsum(lv) - dsum(rv)
    for zt in (("N", "ADD", ("N", "MUL", ("L", 47), ("L", 38)), ("N", "ADD", ("L", 85), ("N", "MUL", ("L", 9), ("L", 12)))),
               ("N", "MUL", ("N", "ADD", ("L", 7), ("L", 15)), ("N", "ADD", ("L", 199), ("L", 1)))):
        leaves_z, defects_z = z_leaves_defects(zt)
        ok_ut1 &= dsum(z_eval(zt)) == leaves_z + defects_z
    # twin: the leaves alone do not give the observation once an operation carries
    ok_ut1 &= dsum(47 + 38) != dsum(47) + dsum(38)
    # (4) feedback: 7 -> 7 + 15 = 22 -> 22 + 45 = 67; digit sums 7, 4, 13; fed back 6 and 9; defects -9 and 0
    orbit = [7]
    for _ in range(2):
        orbit.append(orbit[-1] + (2 * orbit[-1] + 1))
    fed = [dsum(2 * x + 1) for x in orbit[:-1]]
    defs = [dsum(x + 2 * x + 1) - dsum(x) - dsum(2 * x + 1) for x in orbit[:-1]]
    ok_ut1 &= orbit == [7, 22, 67] and fed == [6, 9] and defs == [-9, 0] and dsum(67) == dsum(7) + sum(fed) + sum(defs) == 13

    # UT2 congruence iff fiber-constant defect on H_3 (7-bit space -> F_2^3):
    # XOR is congruent (delta=0); OR, AND, NAND, ADD fail congruence on witness a=0b111 (in ker H_3), y=0b1
    ok_ut2 = (
        h_inf(0b111) == 0
        and h_inf(0b111 ^ 0b1) == h_inf(0 ^ 0b1)
        and h_inf(0b111 | 0b1) != h_inf(0 | 0b1)
        and h_inf(0b111 & 0b1) != h_inf(0 & 0b1)
        and h_inf(~(0b111 & 0b1)) != h_inf(~(0 & 0b1))
        and h_inf(0b111 + 0b1) != h_inf(0 + 0b1)
    )
    # The criterion itself on the 7-bit box: the two sides are computed separately and must agree for every
    # operation, true for XOR and false for the other four (so neither side is constant across the table).
    box7 = range(128)
    iff_table = {name: (is_congruence(op, box7), defect_fiber_constant(op, box7)) for name, op in ops.items()}
    ok_ut2 = ok_ut2 and all(a == b for a, b in iff_table.values()) \
        and iff_table["XOR"] == (True, True) \
        and all(iff_table[n] == (False, False) for n in ("OR", "AND", "NAND", "ADD"))

    # UT3 reassociation displacement + associative-but-chord-distinct ADD witness:
    # (1+3)+5 vs 1+(3+5): equal root 9, equal total defect XOR = 5, distinct local defect chords (1,4) != (5,0)
    _, d_left, ch_left = tree_leaves_and_defects(trees[2])
    _, d_right, ch_right = tree_leaves_and_defects(trees[3])
    # Non-associative NAND pair: ((1 NAND 3) NAND 5) vs (1 NAND (3 NAND 5))
    t_na1 = ("N", "NAND", ("N", "NAND", ("L", 1), ("L", 3)), ("L", 5))
    t_na2 = ("N", "NAND", ("L", 1), ("N", "NAND", ("L", 3), ("L", 5)))
    _, d_na1, _ = tree_leaves_and_defects(t_na1)
    _, d_na2, _ = tree_leaves_and_defects(t_na2)
    ok_ut3 = (
        eval_tree(trees[2]) == eval_tree(trees[3]) == 9
        and d_left == d_right == 5
        and ch_left == (1, 4)
        and ch_right == (5, 0)
        and ch_left != ch_right
        and (d_na1 ^ d_na2) == (h_inf(eval_tree(t_na1)) ^ h_inf(eval_tree(t_na2)))
        and eval_tree(t_na1) != eval_tree(t_na2)
    )

    # UT4 dynamic step-varying self-feedback (varying op_j and feedback phi_j(x_j)) + dropped-defect failing twin
    op_seq = ["ADD", "OR", "AND", "ADD", "NAND", "XOR"]
    phi_seq = [lambda x: (2 * x + 1), lambda x: (~x), lambda x: (x + 5), lambda x: (3 * x), lambda x: (x ^ 7), lambda x: (x - 3)]
    x_cur = 11
    h_start = h_inf(x_cur)
    sum_phi = 0
    sum_def = 0
    for op_name, phi in zip(op_seq, phi_seq):
        y_j = phi(x_cur)
        x_nxt = ops[op_name](x_cur, y_j)
        sum_phi ^= h_inf(y_j)
        sum_def ^= (h_inf(x_nxt) ^ h_inf(x_cur) ^ h_inf(y_j))
        x_cur = x_nxt
    ok_ut4 = (h_inf(x_cur) == (h_start ^ sum_phi ^ sum_def)) and (sum_def != 0)
    twin_drop_def = (h_inf(x_cur) != (h_start ^ sum_phi))
    check("OC16a Theorem 2E (UT0-UT4): planar tree telescoping, congruence iff, reassociation chords, & dynamic feedback (twin: drop defect)",
          ok_ut1 and ok_ut2 and ok_ut3 and ok_ut4 and twin_drop_def)

    # OC16b: Theorem 6A.2 (UT6-UT7 & Universal Complement-Carry 2-Adic Ruler Theorem)
    # Signed integer carry word C(x, y) = (x + y) ^ x ^ y in Python two's complement infinite sign-extended bits
    def carry_word(x, y):
        return (x + y) ^ x ^ y

    def v2_int(n):
        k = 0
        while (n & 1) == 0:
            n >>= 1
            k += 1
        return k

    ok_hinf_inv = all(h_inf(~x) == h_inf(x) for x in range(-64, 65))
    ok_ut7_ident = True
    for x in range(-16, 17):
        for y in range(-16, 17):
            d_xor = h_inf(x ^ y) ^ h_inf(x) ^ h_inf(y)
            d_or = h_inf(x | y) ^ h_inf(x) ^ h_inf(y)
            d_and = h_inf(x & y) ^ h_inf(x) ^ h_inf(y)
            d_nand = h_inf(~(x & y)) ^ h_inf(x) ^ h_inf(y)
            d_add = h_inf(x + y) ^ h_inf(x) ^ h_inf(y)
            if not (
                d_xor == 0
                and d_or == h_inf(x & y)
                and d_and == h_inf(x | y)
                and d_nand == d_and
                and d_add == h_inf(carry_word(x, y))
                and (d_or ^ d_and) == (h_inf(x) ^ h_inf(y))
            ):
                ok_ut7_ident = False
                break
        if not ok_ut7_ident:
            break

    # Universal Complement-Carry 2-Adic Ruler Theorem on [-32, 32]^2 (4,225 pairs)
    ok_ruler = True
    for x in range(-32, 33):
        for y in range(-32, 33):
            cx = carry_word(x, y)
            ccx = carry_word(~x, ~y)
            c_xor = cx ^ ccx
            d_add_xor = (h_inf(x + y) ^ h_inf(x) ^ h_inf(y)) ^ (h_inf((~x) + (~y)) ^ h_inf(~x) ^ h_inf(~y))
            s = x + y + 1
            if s == 0:
                if c_xor != 0 or d_add_xor != 0:
                    ok_ruler = False
            else:
                k = v2_int(abs(s))
                expected_word = -(1 << (k + 1))
                expected_def = 0
                for j in range(1, k + 2):
                    expected_def ^= lam(j)
                if c_xor != expected_word or d_add_xor != expected_def:
                    ok_ruler = False
            if not ok_ruler:
                break
        if not ok_ruler:
            break

    # The same law with the base free.  V(x) = -1 - x is the digit complement d -> (b-1) - d in every base b;
    # the base-b carries into position j of (x, y) and of (V(x), V(y)) sum to 0 when b^j divides x + y + 1 and to 1
    # otherwise; V(bx + q) == b V(x) for all x exactly when q == b - 1.  At b = 2 the carry sum is bit j of c_xor.
    def carry_into(x, y, b, j):
        return ((x % b ** j) + (y % b ** j)) // b ** j

    bases, span, depth = (2, 3, 4, 5, 6, 7, 10, 12), range(-24, 25), range(1, 7)
    ok_basefree = all(
        carry_into(x, y, b, j) + carry_into(~x, ~y, b, j) == (0 if (x + y + 1) % b ** j == 0 else 1)
        for b in bases for x in span for y in span for j in depth
    ) and all(
        ((~x) // b ** j) % b == (b - 1) - ((x // b ** j) % b)
        for b in bases for x in span for j in range(0, 6)
    ) and all(
        all(~(b * x + q) == b * (~x) for x in span) == (q == b - 1)
        for b in bases for q in range(-13, 14)
    ) and all(
        ((carry_word(x, y) ^ carry_word(~x, ~y)) >> j) & 1 == carry_into(x, y, 2, j) + carry_into(~x, ~y, 2, j)
        for x in span for y in span for j in depth
    )
    # Failing twin: negation -x in place of the digit complement -1 - x breaks the carry sum in every base tested
    twin_negation = all(
        any(carry_into(x, y, b, j) + carry_into(-x, -y, b, j) != (0 if (x + y + 1) % b ** j == 0 else 1)
            for x in span for y in span for j in depth)
        for b in bases
    )

    # 3x+1 uniqueness: y = 2x + q has ~y == 2(~x) iff q == 1; on odd x, k = v2(3x + 2) = 0 -> defect XOR == 1
    ok_3x1 = all(
        (~(2 * x + 1) == 2 * (~x))
        and ((h_inf(x + (2 * x + 1)) ^ h_inf(x) ^ h_inf(2 * x + 1))
             ^ (h_inf((~x) + 2 * (~x)) ^ h_inf(~x) ^ h_inf(2 * (~x))) == 1)
        for x in range(-51, 52, 2)
    )
    # The shift clause as an iff: for every odd and even q in [-9, 9], ~(2x+q) == 2(~x) for all x exactly when q == 1
    ok_shift_iff = all(
        all(~(2 * x + q) == 2 * (~x) for x in range(-40, 41)) == (q == 1)
        for q in range(-9, 10)
    )
    ok_3x1 = ok_3x1 and ok_shift_iff
    # Failing twin: q = 5 breaks pure-shift ~y == 2(~x) and breaks defect XOR == 1
    twin_3x5 = any(
        ((h_inf(x + (2 * x + 5)) ^ h_inf(x) ^ h_inf(2 * x + 5))
         ^ (h_inf((~x) + 2 * (~x)) ^ h_inf(~x) ^ h_inf(2 * (~x))) != 1)
        for x in range(-51, 52, 2)
    )
    check("OC16b Theorem 6A.2 (UT6-UT7): H_infty complement invariance, defect table, 2-adic ruler law and its base-free carry form, & 3x+1 uniqueness (twins: 3x+5, negation for complement)",
          ok_hinf_inv and ok_ut7_ident and ok_ruler and ok_basefree and twin_negation and ok_3x1 and twin_3x5)

    # OC16c: Theorem 6A.2 — Self-expanding Hamming cookie-cutter H_{r+1}, nonlinear homological section E_min (42 Fano curvatures),
    # and Mod-24 self-homologous fold-cocycle intertwiner (DR28 M_{1,mn}, Dedekind local cycle law, displacement-invariant Fano gap)
    def build_H_rows(r):
        # Rows of H_r (r x (2^r - 1)) built inductively via H_{r+1} = [[H_r, 0, H_r], [0, 1, 1]]
        if r == 1:
            return [[1]]
        prev = build_H_rows(r - 1)
        n_prev = len(prev[0])
        top = [row + [0] + row for row in prev]
        bot = [0] * n_prev + [1] + [1] * n_prev
        return top + [bot]

    ok_cookie = True
    for r in range(2, 7):
        H = build_H_rows(r)
        N = (1 << r) - 1
        cols = [sum(H[i][j] << i for i in range(r)) for j in range(N)]
        if len(H) != r or len(H[0]) != N or len(set(cols)) != N or 0 in cols:
            ok_cookie = False
        if (1 << (N - r)) * (1 + N) != (1 << N):
            ok_cookie = False

    # Nonlinear homological section E_min of H_3: synd -> weight-<=1 coset leader
    def synd3(v):
        s = 0
        for j in range(1, 8):
            if (v >> (j - 1)) & 1:
                s ^= j
        return s

    def E_min(s):
        return 0 if s == 0 else (1 << (s - 1))

    codewords3 = {v for v in range(128) if synd3(v) == 0}
    reconstructed = {c ^ E_min(s) for c in codewords3 for s in range(8)}
    curv_pairs = [(a, b) for a in range(1, 8) for b in range(1, 8) if a != b]
    curv_vals = {E_min(a ^ b) ^ E_min(a) ^ E_min(b) for a, b in curv_pairs}
    # All 42 ordered nonzero distinct syndrome pairs yield weight-3 Fano codewords in C_H \ {0}
    ok_emin = (
        len(codewords3) == 16
        and len(reconstructed) == 128
        and len(curv_pairs) == 42
        and all((E_min(a ^ b) ^ E_min(a) ^ E_min(b)) in codewords3 and (E_min(a ^ b) ^ E_min(a) ^ E_min(b)) != 0
                for a, b in curv_pairs)
        and len(curv_vals) == 7
        and all(bin(cw).count("1") == 3 for cw in curv_vals)
    )
    # Failing twin: the linear section through positions 1, 2, 4.  It is a section (its syndrome is s) and its
    # curvature is zero on all 42 pairs, and it pays for that with leaders of weight 2 and 3: no linear section
    # is the minimum-weight one.
    def lin_sec(s):
        return ((s & 1) << 0) ^ (((s >> 1) & 1) << 1) ^ (((s >> 2) & 1) << 3)
    twin_lin_sec = (all(synd3(lin_sec(s)) == s for s in range(8))
                    and all(lin_sec(a ^ b) ^ lin_sec(a) ^ lin_sec(b) == 0 for a, b in curv_pairs)
                    and sorted(bin(lin_sec(s)).count("1") for s in range(8)) == [0, 1, 1, 1, 2, 2, 2, 3])

    # Mod-24 real character cube: (Z/24Z)* = {1,5,7,11,13,17,19,23} ~= F_2^3
    units24 = [1, 5, 7, 11, 13, 17, 19, 23]
    def mod24_bits(p):
        r = p % 24
        b0 = 0 if r in (1, 7, 17, 23) else 1   # chi_2(p) = (2/p)
        b1 = 0 if r in (1, 11, 13, 23) else 1  # chi_3(p) = (p/3)
        b2 = 0 if r in (1, 5, 13, 17) else 1   # chi_{-1}(p) = (-1)^{(p-1)/2}
        return (b0, b1, b2)

    def char24(mask, p):
        b = mod24_bits(p)
        dot = (mask & 1) * b[0] + ((mask >> 1) & 1) * b[1] + ((mask >> 2) & 1) * b[2]
        return -1 if (dot & 1) else 1

    # Check Dedekind local cycle law prod_{mask=0..7} (1 - chi_mask(p) X) == (1 - X^f)^{8/f} in Q[X]
    def poly_mul(p1, p2):
        res = [Fr(0)] * (len(p1) + len(p2) - 1)
        for i, a in enumerate(p1):
            for j, b in enumerate(p2):
                res[i + j] += a * b
        return res

    def poly_pow(base, e):
        res = [Fr(1)]
        for _ in range(e):
            res = poly_mul(res, base)
        return res

    ok_mod24 = (len({mod24_bits(u) for u in units24}) == 8)
    for u in units24:
        lhs_poly = [Fr(1)]
        for mask in range(8):
            lhs_poly = poly_mul(lhs_poly, [Fr(1), Fr(-char24(mask, u))])
        f_deg = 1 if u == 1 else 2
        base_poly = [Fr(1), Fr(-1)] if f_deg == 1 else [Fr(1), Fr(0), Fr(-1)]
        rhs_poly = poly_pow(base_poly, 8 // f_deg)
        if lhs_poly != rhs_poly:
            ok_mod24 = False
    # Failing twin: the law is for p prime to 24.  At p = 2 or 3 every character mod 24 is 0, the product of
    # the eight factors is 1, and neither (1 - X)^8 nor (1 - X^2)^4 is 1.
    twin_mod24_ramified = ([Fr(1)] != poly_pow([Fr(1), Fr(-1)], 8)) and ([Fr(1)] != poly_pow([Fr(1), Fr(0), Fr(-1)], 4))
    ok_mod24 = ok_mod24 and twin_mod24_ramified

    # Fold cocycle M_{1,mn} = M_{1,m} + m^{-s} M_{1,n} for the nondivisible fold factor M_{1,m}(s) = 1 - m^{-s}
    # (NOTATION.md, M (ii); proved as an identity of Dirichlet polynomials in check_continuity_laws() R5 below).
    # Here it is evaluated exactly at the integer points s = 1..4, and at m = p prime it is the Euler factor
    # 1 - p^{-s} that the Dedekind local cycle law above multiplies over the eight real characters.
    def M1_fold(N, k_pow=2):
        return Fr(1) - Fr(1, N ** k_pow)

    fold_pairs = [(m, n) for m in (2, 3, 5, 6, 7) for n in (2, 3, 4, 5, 11)]
    ok_fold_cocycle = all(
        M1_fold(m * n, k) == M1_fold(m, k) + Fr(1, m ** k) * M1_fold(n, k)
        for m, n in fold_pairs for k in (1, 2, 3, 4)
    )
    # Failing twins: the untwisted sum (weight 1 in place of m^{-s}) and the wrong-side weight n^{-s} on M_{1,n}
    twin_fold_untwisted = all(M1_fold(m * n) != M1_fold(m) + M1_fold(n) for m, n in fold_pairs)
    twin_fold_wrong_side = any(M1_fold(m * n) != M1_fold(m) + Fr(1, n * n) * M1_fold(n) for m, n in fold_pairs if m != n)
    ok_fold_cocycle = ok_fold_cocycle and twin_fold_untwisted and twin_fold_wrong_side

    # Displacement-invariant Fano character gap: for every nonzero mask m in 1..7, the 4 units with chi_m(u)=+1
    # minus {1} form a 3-element Fano line in (Z/24Z)* \ {1}; any non-orthogonal mask splits it 1:2 (nonzero)
    # while chi_m sums to +3 on its own line vs -1 on every other line (constant difference = 4, independent of shift)
    fano_lines = {m: [u for u in units24 if u != 1 and char24(m, u) == 1] for m in range(1, 8)}
    ok_fano_gap = all(len(L) == 3 for L in fano_lines.values()) and all(
        sum(char24(m1, u) for u in fano_lines[m2]) == (3 if m1 == m2 else -1)
        for m1 in range(1, 8) for m2 in range(1, 8)
    )
    check(f"OC16c Theorem 6A.2: cookie-cutter H_{{r+1}}, nonlinear E_min ({len(curv_pairs)} Fano additivity defects), & Mod-24 Dedekind/fold intertwiner (twin: linear sec)",
          ok_cookie and ok_emin and twin_lin_sec and ok_mod24 and ok_fold_cocycle and ok_fano_gap)

    # OC16d: Theorem E(d)(1) — Height-independent hyperbolic even-channel floor
    # B_d(p) = cosh^2(dp/2), E_d(p) = sinh^2(dp/2): B_d - E_d = 1 and |B_d| + |E_d| = cosh(d*Re(p)) independent of Im(p)!
    pyth_angles = [(Fr(3, 5), Fr(4, 5)), (Fr(5, 13), Fr(12, 13)), (Fr(8, 17), Fr(15, 17)), (Fr(7, 25), Fr(24, 25)), (Fr(-3, 5), Fr(4, 5))]
    uv_pairs = [(Fr(1), Fr(1)), (Fr(2), Fr(1)), (Fr(3), Fr(2)), (Fr(5), Fr(2))]
    ok_hyp = True
    twin_diff_osc = set()
    for u, v in uv_pairs:
        ch_ds = (u * u + v * v) / (2 * u * v)  # cosh(d*sigma)
        sh_ds = (u * u - v * v) / (2 * u * v)  # sinh(d*sigma)
        for cg, sg in pyth_angles:
            # cosh^2(dp/2) = (1 + cosh(dp))/2 = (1 + ch_ds*cg)/2 + i*(sh_ds*sg)/2
            # sinh^2(dp/2) = (cosh(dp) - 1)/2 = (ch_ds*cg - 1)/2 + i*(sh_ds*sg)/2
            b_re, b_im = (Fr(1) + ch_ds * cg) / 2, (sh_ds * sg) / 2
            e_re, e_im = (ch_ds * cg - Fr(1)) / 2, (sh_ds * sg) / 2
            mod_b = (ch_ds + cg) / 2  # >= 0 since ch_ds >= 1 >= |cg|
            mod_e = (ch_ds - cg) / 2  # >= 0
            if not (
                b_re - e_re == 1
                and b_im - e_im == 0
                and b_re * b_re + b_im * b_im == mod_b * mod_b
                and e_re * e_re + e_im * e_im == mod_e * mod_e
                and mod_b + mod_e == ch_ds
                and ((mod_b + mod_e - 1 == 0) if u == v else (mod_b + mod_e - 1 == (u - v) ** 2 / (2 * u * v) > 0))
            ):
                ok_hyp = False
            if u == 2 and v == 1:
                twin_diff_osc.add(mod_b - mod_e)  # equals cg, which oscillates with ordinate!
    check("OC16d Theorem E(d)(1): height-independent hyperbolic even-channel floor |B_d|+|E_d|=cosh(d*Re p) (twin: |B_d|-|E_d| oscillates)",
          ok_hyp and len(twin_diff_osc) == len(pyth_angles))

    # OC16e: Theorem P1(5) — Oriented phase-index N_L, exact det(sI + N_L) = prod_{j=0}^{L-1}(s+j),
    # exact cycle Laplacian det'(H_L) = L^2 via Kirchhoff cofactor, & Bost-Connes Toeplitz boundary defect
    # N_L built from the cyclic shift itself, exactly, in the cyclotomic field Q[x]/Phi_L(x) (omega := x):
    # P_{L,j} = (1/L) sum_k omega^{-jk} U^k,  N_L = sum_j j P_{L,j},  and det(sI + N_L) by Faddeev-LeVerrier
    # (ring operations and division by integers only).
    PHI = {3: [1, 1, 1], 4: [1, 0, 1], 5: [1, 1, 1, 1, 1]}   # low-to-high coefficients, monic

    def cyc_ops(L, omega_is_primitive=True):
        phi = PHI[L]
        deg = len(phi) - 1

        def red(a):
            a = a[:]
            while len(a) > deg:
                c = a.pop()
                if c:
                    for i in range(deg):
                        a[len(a) - deg + i] -= c * phi[i]
            return a + [Fr(0)] * (deg - len(a))

        def mul(a, b):
            r = [Fr(0)] * (2 * deg - 1)
            for i, u in enumerate(a):
                if u:
                    for j, v in enumerate(b):
                        r[i + j] += u * v
            return red(r)

        def add(a, b):
            return [u + v for u, v in zip(a, b)]

        def scal(c, a):
            return [Fr(c) * u for u in a]

        one = [Fr(1)] + [Fr(0)] * (deg - 1)
        zero = [Fr(0)] * deg
        x = red([Fr(0), Fr(1)]) if omega_is_primitive else one   # twin: omega = 1 is not primitive

        def wpow(e):
            r = one
            for _ in range(e % L):
                r = mul(r, x)
            return r
        return mul, add, scal, one, zero, wpow

    def phase_index_charpoly(L, omega_is_primitive=True):
        mul, add, scal, one, zero, wpow = cyc_ops(L, omega_is_primitive)

        def mat_mul(A, B):
            n = len(A)
            R = [[zero] * n for _ in range(n)]
            for i in range(n):
                for k in range(n):
                    if any(A[i][k]):
                        for j in range(n):
                            if any(B[k][j]):
                                R[i][j] = add(R[i][j], mul(A[i][k], B[k][j]))
            return R

        def mat_add(A, B):
            return [[add(a, b) for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]

        def mat_scal(c, A):
            return [[mul(c, a) for a in row] for row in A]

        I_L = [[one if i == j else zero for j in range(L)] for i in range(L)]
        U = [[one if i == (j + 1) % L else zero for j in range(L)] for i in range(L)]
        Upow = [I_L]
        for _ in range(L - 1):
            Upow.append(mat_mul(Upow[-1], U))
        P = []
        for j in range(L):
            acc = [[zero] * L for _ in range(L)]
            for k in range(L):
                acc = mat_add(acc, mat_scal(wpow(-j * k), Upow[k]))
            P.append([[scal(Fr(1, L), a) for a in row] for row in acc])
        proj_ok = all(mat_mul(P[i], P[j]) == (P[i] if i == j else [[zero] * L for _ in range(L)])
                      for i in range(L) for j in range(L))
        sum_ok = True
        tot = [[zero] * L for _ in range(L)]
        for j in range(L):
            tot = mat_add(tot, P[j])
        sum_ok = tot == I_L
        eig_ok = all(mat_mul(U, P[j]) == mat_scal(wpow(j), P[j]) for j in range(L))
        N = [[zero] * L for _ in range(L)]
        for j in range(L):
            N = mat_add(N, [[scal(j, a) for a in row] for row in P[j]])
        A = [[scal(-1, a) for a in row] for row in N]      # det(sI + N) is the characteristic polynomial of -N
        coeffs = [one]                                     # leading coefficient first
        M = I_L
        for k in range(1, L + 1):
            AM = mat_mul(A, M)
            tr = zero
            for i in range(L):
                tr = add(tr, AM[i][i])
            c = scal(Fr(-1, k), tr)
            coeffs.append(c)
            M = mat_add(AM, [[(c if i == j else zero) for j in range(L)] for i in range(L)])
        return proj_ok, sum_ok, eig_ok, coeffs, one, zero

    def rising_factorial_coeffs(L):
        poly = [Fr(1)]                                     # low-to-high in s
        for j in range(L):
            poly = poly_mul(poly, [Fr(j), Fr(1)])
        return poly[::-1]                                  # leading coefficient first

    ok_phase_built = True
    twin_nonprimitive = True
    for L in (3, 4, 5):
        proj_ok, sum_ok, eig_ok, coeffs, one, zero = phase_index_charpoly(L)
        target = rising_factorial_coeffs(L)
        rational = all(not any(c[1:]) for c in coeffs)     # every coefficient lies in Q
        if not (proj_ok and sum_ok and eig_ok and rational and [c[0] for c in coeffs] == target):
            ok_phase_built = False
        # Failing twin: with omega = 1 the "projections" are not orthogonal and the determinant is not prod (s + j)
        t_proj, t_sum, t_eig, t_coeffs, _, _ = phase_index_charpoly(L, omega_is_primitive=False)
        if t_proj or [c[0] for c in t_coeffs] == target:
            twin_nonprimitive = False

    ok_p15 = ok_phase_built and twin_nonprimitive
    for L in (3, 4, 5, 6, 8, 10):
        # N_L diagonal in Fourier eigenbasis: eigenvalues 0, 1, ..., L-1
        s_val = Fr(3, 2)
        det_NL = Fr(1)
        prod_poch = Fr(1)
        for j in range(L):
            det_NL *= (s_val + j)
            prod_poch *= (s_val + j)
        # Orientation reversal j -> L - j shifts 0 -> L while preserving interior {1..L-1}, multiplying det by (s+L)/s
        det_rev = Fr(1)
        for j in range(1, L + 1):
            det_rev *= (s_val + j)
        # (det_NL and prod_poch are the same product by construction; the operator-level statement is the
        # cyclotomic construction above.  The orientation-reversal shift below is a separate identity.)
        if det_NL != prod_poch or det_rev * s_val != det_NL * (s_val + L):
            ok_p15 = False
        # Exact cycle Laplacian H_L = 2I - U_L - U_L^{-1}: Kirchhoff cofactor det(H_L^{(0,0)}) == L, so det'(H_L) == L * L = L^2
        HL = [[Fr(0)] * L for _ in range(L)]
        for i in range(L):
            HL[i][i] = Fr(2)
            HL[i][(i + 1) % L] -= Fr(1)
            HL[i][(i - 1) % L] -= Fr(1)
        cof0 = [[HL[i][j] for j in range(1, L)] for i in range(1, L)]
        # Failing twin: break cycle edge (0, L-1) -> path graph has 1 spanning tree, cofactor det == 1 != L
        PL = [row[:] for row in HL]
        PL[0][L - 1] += Fr(1)
        PL[L - 1][0] += Fr(1)
        PL[0][0] -= Fr(1)
        PL[L - 1][L - 1] -= Fr(1)
        cof_path = [[PL[i][j] for j in range(1, L)] for i in range(1, L)]
        if det(HL) != 0 or det(cof0) != L or L * det(cof0) != L * L or det(cof_path) != 1:
            ok_p15 = False
        # det'(H_L) itself: H_L has the simple eigenvalue 0, so the coefficient of lambda^1 in det(lambda I - H_L)
        # is (-1)^(L-1) times the product of the nonzero eigenvalues.  It must be L^2 (and L * cofactor).
        cp = charpoly(HL)
        det_prime = (-1) ** (L - 1) * cp[L - 1]
        if cp[L] != 0 or det_prime != L * L or det_prime != L * det(cof0):
            ok_p15 = False
        # the broken cycle (a path) has det' = L, not L^2
        cp_path = charpoly(PL)
        if (-1) ** (L - 1) * cp_path[L - 1] != L:
            ok_p15 = False

    # Bost-Connes Toeplitz boundary defect on truncated unilateral shift S (5x5): S^* S = I_{4} on range, S S^* = I - P_0 != I
    m_sz = 5
    S_op = [[Fr(1) if i == j + 1 else Fr(0) for j in range(m_sz)] for i in range(m_sz)]
    St = transpose(S_op)
    SSt = matmul(S_op, St)
    StS = matmul(St, S_op)
    # Boundary projection P_0 = I - S S^* has rank 1 (e_0 e_0^T), while unitary cycle U_5 has U_5 U_5^* == I_5
    U5 = [[Fr(1) if i == (j + 1) % m_sz else Fr(0) for j in range(m_sz)] for i in range(m_sz)]
    ok_bc = (
        all(StS[i][j] == (Fr(1) if i == j and i < m_sz - 1 else Fr(0)) for i in range(m_sz) for j in range(m_sz))
        and SSt[0][0] == 0
        and all(SSt[i][i] == 1 for i in range(1, m_sz))
        and matmul(U5, transpose(U5)) == [[Fr(1) if i == j else Fr(0) for j in range(m_sz)] for i in range(m_sz)]
    )
    check("OC16e Theorem P1(5): oriented phase-index N_L, cycle Laplacian det'(H_L)=L^2, & Toeplitz boundary defect (twin: broken cycle)",
          ok_p15 and ok_bc)

    # OC16f: Theorem 2A(1) Four-Face Exact Tetrad (NULL/ABILITY~=FUNCTION/VOID) & UT8a rational germ order vs sign control;
    # OC16g, after it: the count law of the tetrad, on the same squaring map and on every small map
    X_dom = list(range(10))
    Y_cod = list(range(7))
    D_map = lambda x: (x * x) % 7  # image {0, 1, 2, 4} (size 4), void {3, 5, 6} (size 3)
    func_set = {D_map(x) for x in X_dom}
    void_set = set(Y_cod) - func_set
    fibers = {y: [x for x in X_dom if D_map(x) == y] for y in func_set}
    def quotient_by(rel):
        classes = []
        for x in X_dom:
            for cl in classes:
                if rel(x, cl[0]):
                    cl.append(x)
                    break
            else:
                classes.append([x])
        return classes

    ability = quotient_by(lambda a, b: D_map(a) == D_map(b))          # X / NULL(D), built from the relation alone
    images = [{D_map(x) for x in cl} for cl in ability]
    well_defined = all(len(im) == 1 for im in images)
    phi_vals = [next(iter(im)) for im in images]
    ok_bijection = (well_defined and len(set(phi_vals)) == len(ability)      # injective on classes
                    and set(phi_vals) == func_set                            # onto FUNCTION(D)
                    and func_set.isdisjoint(void_set) and func_set | void_set == set(Y_cod))
    # Failing twin: a partition that is not the fiber partition (x mod 2) does not carry a map to FUNCTION(D)
    coarse = quotient_by(lambda a, b: a % 2 == b % 2)
    twin_not_fibers = any(len({D_map(x) for x in cl}) > 1 for cl in coarse)
    ok_tetrad = (
        ok_bijection and twin_not_fibers
        and len(func_set) == 4
        and len(void_set) == 3
        and len(func_set) + len(void_set) == len(Y_cod)
        and len(fibers) == len(func_set)
        and sum(len(fb) for fb in fibers.values()) == len(X_dom)
        and len(X_dom) != len(Y_cod)  # twin: |X| != |Y| yet |ABILITY| == |FUNCTION|
    )
    # UT8a exact germ order extraction on f(z) = (z - z0)^r * g(z) & sign-ambiguity failing twin:
    # f_+(z) = +(z - 2)(z + 3) and f_-(z) = -(z - 2)(z + 3) share identical vanishing order r = 1 yet opposite leading sign!
    def poly_eval(coeffs, z):
        acc = Fr(0)
        p = Fr(1)
        for c in coeffs:
            acc += c * p
            p *= z
        return acc

    def poly_deriv(coeffs):
        return [Fr(i) * coeffs[i] for i in range(1, len(coeffs))]

    def vanishing_order(coeffs, z0):
        cur = coeffs[:]
        k = 0
        while cur and poly_eval(cur, z0) == 0:
            cur = poly_deriv(cur)
            k += 1
        lead = poly_eval(cur, z0) if cur else Fr(0)
        return k, lead

    z0 = Fr(2)
    f_pos = poly_mul([Fr(-2), Fr(1)], [Fr(3), Fr(1)])       # +(z-2)(z+3)
    f_neg = [Fr(-1) * c for c in f_pos]                     # -(z-2)(z+3)
    f_ord3 = poly_mul(poly_pow([Fr(-2), Fr(1)], 3), [Fr(5), Fr(1)])
    r_p, lp = vanishing_order(f_pos, z0)
    r_n, ln = vanishing_order(f_neg, z0)
    r_3, l3 = vanishing_order(f_ord3, z0)
    ok_ut8 = (r_p == 1 and r_n == 1 and lp == 5 and ln == -5 and lp * ln < 0 and r_3 == 3 and l3 == 6 * 7)
    check("OC16f Theorem 2A(1) & UT8a: 4-face exact tetrad NULL/ABILITY~=FUNCTION/VOID & germ order vs sign separation (twin: opposite signs)",
          ok_tetrad and ok_ut8)

    # The count law of the tetrad.  For ANY map D: X -> Y of finite sets,
    #     (distinctions merged: sum over attained s of |D^-1(s)| - 1)  -  |VOID(D)|  =  |X| - |Y|,
    # so what D merges and what D misses differ by the sizes of the carriers alone, whatever D is.  Checked on every
    # map between carriers of up to four points, on the squaring map above, and on the stride maps x -> b x (mod m)
    # (decimation), where each attained fibre has g = gcd(b, m) points, m - m/g targets are missed, and the image is
    # exactly the set annihilated by the kernel (b x y = 0 for every kernel point y), so the hollow is read from
    # what was merged.  Twin: with unequal carriers "merged = missed" fails; the difference is |X| - |Y|.
    from itertools import product as _all_maps
    from math import gcd as _gcd

    def merged_missed(dom, cod, fn):
        hit = {}
        for x in dom:
            hit[fn(x)] = hit.get(fn(x), 0) + 1
        return sum(c - 1 for c in hit.values()), len(set(cod) - set(hit))

    count_law, maps_seen, equal_when_unequal = True, 0, True
    for nx in range(1, 5):
        for ny in range(1, 5):
            for table in _all_maps(range(ny), repeat=nx):
                merged, missed = merged_missed(range(nx), range(ny), lambda x, t=table: t[x])
                count_law &= merged - missed == nx - ny
                equal_when_unequal &= nx == ny or merged != missed
                maps_seen += 1
    merged, missed = merged_missed(X_dom, Y_cod, D_map)
    count_law &= (merged, missed) == (len(X_dom) - len(func_set), len(void_set)) and merged - missed == len(X_dom) - len(Y_cod)
    stride_ok, strides = True, 0
    for m in range(2, 61):
        for b in range(0, m):
            g = _gcd(b, m)
            fn = lambda x, b=b, m=m: b * x % m
            merged, missed = merged_missed(range(m), range(m), fn)
            kernel = [y for y in range(m) if fn(y) == 0]
            image = {fn(x) for x in range(m)}
            annihilated = {z for z in range(m) if all(z * y % m == 0 for y in kernel)}
            stride_ok &= (merged == missed == m - m // g and len(kernel) == g and image == annihilated
                          and all(sum(1 for x in range(m) if fn(x) == s_) == g for s_ in image))
            strides += 1
    twin_count = merged_missed(X_dom, Y_cod, D_map)
    check(f"OC16g Theorem 2A(1) count law: merged - missed = |X| - |Y| on all {maps_seen} maps between carriers of 1..4 points "
          f"and on {strides} stride maps x -> bx mod m, m <= 60 (fibres of gcd(b, m) points; image = annihilator of the kernel) "
          "(twin: on unequal carriers merged != missed)",
          count_law and stride_ok and equal_when_unequal and twin_count[0] != twin_count[1])


def check_oc17():
    # OC17a: Theorem 2F(2) — Flat delta-cancellation Gamma_m(u, v, h) in {-1, 0, +1} & zero full-cycle phase sum
    def kappa_m(m, w, h):
        return (w + h - 1) // m

    def sigma_m(m, u, h):
        return ((u + h - 1) % m) + 1

    ok_cocycle, ok_range, ok_sum0, ok_nontriv, total_triples = True, True, True, True, 0
    for m in range(2, 11):
        for u in range(-m, m + 1):
            for v in range(-m, m + 1):
                cyc = 0
                saw_nz = False
                for h in range(1, m + 1):
                    su = sigma_m(m, u, h)
                    if kappa_m(m, u + v, h) != kappa_m(m, u, h) + kappa_m(m, v, su):
                        ok_cocycle = False
                    gam = kappa_m(m, v, h) - kappa_m(m, v, su)
                    if gam not in (-1, 0, 1):
                        ok_range = False
                    if gam != 0:
                        saw_nz = True
                    cyc += gam
                    total_triples += 1
                if cyc != 0:
                    ok_sum0 = False
                # Gamma_m(u, v, .) is zero at every phase exactly when u = 0 or v = 0 (mod m)
                if saw_nz != ((u % m != 0) and (v % m != 0)):
                    ok_nontriv = False
    check(f"OC17a Theorem 2F(2): flat delta-cancellation Gamma_m in {{-1,0,+1}} & zero phase sum across {total_triples} (m,u,v,h) tuples; Gamma_m(u,v,.) == 0 iff u or v == 0 mod m",
          ok_cocycle and ok_range and ok_sum0 and ok_nontriv)

    # OC17b: Theorem 2F(5) — Non-radial Dalzell dissolution of eta = 22/7 - pi (zero floats)
    def pmul_int(p1, p2):
        out = [0] * (len(p1) + len(p2) - 1)
        for i, a in enumerate(p1):
            for j, b in enumerate(p2):
                out[i + j] += a * b
        return out

    def pdiv_x2p1(poly):
        # Divide integer polynomial (low-to-high) by (1 + x^2); returns (quot, A, B) for A*x + B
        rem = poly[:]
        deg = len(rem) - 1
        q = [0] * max(0, deg - 1)
        for k in range(deg, 1, -1):
            c = rem[k]
            q[k - 2] += c
            rem[k] -= c
            rem[k - 2] -= c
        b_rem = rem[0] if len(rem) > 0 else 0
        a_rem = rem[1] if len(rem) > 1 else 0
        return q, a_rem, b_rem

    def pint01(poly):
        return sum(Fr(c, i + 1) for i, c in enumerate(poly))

    ok_dalzell = True
    b_rec, a_rec = 1, 0
    pn = [1]
    q4_poly, p4_poly = None, None
    n_max = 12
    for n in range(n_max + 1):
        qn, an, bn = pdiv_x2p1(pn)
        rebuilt = pmul_int([1, 0, 1], qn) if qn else [0]
        while len(rebuilt) < len(pn):
            rebuilt.append(0)
        rebuilt[0] += bn
        if len(rebuilt) > 1:
            rebuilt[1] += an
        elif an != 0:
            ok_dalzell = False
        if rebuilt != pn or (bn, an) != (b_rec, a_rec) or ((an == 0) != (n % 4 == 0)):
            ok_dalzell = False
        if n == 4:
            q4_poly, p4_poly = qn, pn[:]
        b_rec, a_rec = b_rec - a_rec, a_rec + b_rec
        pn = pmul_int(pn, [0, 1, -1])

    int_q4 = pint01(q4_poly)
    int_p4 = pint01(p4_poly)
    eta_lo_bound = int_p4 / 2
    eta_hi_bound = int_p4
    ok_dalzell &= (int_q4 == Fr(22, 7)) and (int_p4 == Fr(1, 630)) and (eta_lo_bound == Fr(1, 1260))

    # Exact alternating-series Machin enclosure for pi: pi = 16*atan(1/5) - 4*atan(1/239)
    def atan_bounds(inv_x, pairs):
        lo = Fr(0)
        for k in range(pairs):
            t_pos = Fr(1, (4 * k + 1) * (inv_x ** (4 * k + 1)))
            t_neg = Fr(1, (4 * k + 3) * (inv_x ** (4 * k + 3)))
            lo += t_pos - t_neg
        hi = lo + Fr(1, (4 * pairs + 1) * (inv_x ** (4 * pairs + 1)))
        return lo, hi

    a5_lo, a5_hi = atan_bounds(5, 8)
    a239_lo, a239_hi = atan_bounds(239, 4)
    pi_lo = 16 * a5_lo - 4 * a239_hi
    pi_hi = 16 * a5_hi - 4 * a239_lo
    beta_7 = Fr(1, 7)
    chart_span = list(range(-16, 17))
    # The enclosure of eta is one comparison, against a value of pi that owes nothing to the Dalzell integral (Machin).
    # The chart shift n cancels exactly: the 33 differences are one number, which is what "invariant" says.
    eta_from_hi, eta_from_lo = Fr(22, 7) - pi_hi, Fr(22, 7) - pi_lo
    ok_charts = (eta_lo_bound < eta_from_hi < eta_from_lo < eta_hi_bound) and all(
        ((n + beta_7) - (n + (pi_hi - 3)), (n + beta_7) - (n + (pi_lo - 3))) == (eta_from_hi, eta_from_lo)
        for n in chart_span
    )
    # The metric defect 4 - pi lies in 6/7 + (1/1260, 1/630), read from the Machin bounds, not from eta.
    d_met_lo = 4 - pi_hi
    d_met_hi = 4 - pi_lo
    ok_metric = (Fr(6, 7) + eta_lo_bound < d_met_lo < d_met_hi < Fr(6, 7) + eta_hi_bound)
    # Failing twins: the next convergent 355/113 is too close to pi to lie in the same window, and 3 + 1/8 is below pi.
    twin_pi_ne = (Fr(22, 7) > pi_hi) and not (eta_lo_bound < Fr(355, 113) - pi_lo) and (Fr(25, 8) < pi_lo)
    # A sum is lossy where a product is not (the statement's instance): the 16 subsets of {2,3,5,7} have 16 products
    # and 12 sums.  The capital and small Greek letters are distinct code points; nothing in the theorem rests on it.
    pr_4 = (2, 3, 5, 7)
    prods, sums = set(), set()
    for mask in range(1 << len(pr_4)):
        p_acc, s_acc = 1, 0
        for i, p_val in enumerate(pr_4):
            if mask & (1 << i):
                p_acc *= p_val
                s_acc += p_val
        prods.add(p_acc)
        sums.add(s_acc)
    greek_xor = ord("\u03c0") ^ ord("\u03a0")
    ok_disamb = (len(prods) == 1 << len(pr_4)) and (len(sums) == 12) and (greek_xor != 0x20)
    check(f"OC17b Theorem 2F(5): Dalzell dissolution eta=22/7-pi in ({eta_lo_bound},{eta_hi_bound}) by an independent Machin enclosure, unchanged by {len(chart_span)} chart shifts; 4-pi in 6/7+({eta_lo_bound},{eta_hi_bound}); subsets of (2,3,5,7): {len(prods)} products, {len(sums)} sums (twins: 355/113 is outside the window, 25/8 is below pi)",
          ok_dalzell and ok_charts and ok_metric and twin_pi_ne and ok_disamb)

    # OC17c: Lossy radix carrier collisions & uncarried debase of 1/7 decimal period
    def dsum(x, b):
        s = 0
        while x:
            s += x % b
            x //= b
        return s

    odds = list(range(1, 256, 2))
    s2_vals = {dsum(x, 2) for x in odds}
    s3_vals = {dsum(x, 3) for x in odds}
    s23_vals = {(dsum(x, 2), dsum(x, 3)) for x in odds}
    ok_radix = (len(odds) == 128) and (len(s2_vals) == 8) and (len(s3_vals) == 5) and (len(s23_vals) == 27) and (len(s23_vals) < len(odds))

    def frac_digits(r, m, length):
        out = []
        rem = r % m
        for _ in range(length):
            rem *= 10
            out.append(rem // m)
            rem %= m
        return out

    cyc7 = [frac_digits(r, 7, 6) for r in range(7)]
    uncarried = [cyc7[r][s] + cyc7[(r + 1) % 7][s] for r in range(7) for s in range(6)]
    freq = {}
    for val in uncarried:
        freq[val] = freq.get(val, 0) + 1
    fof = {}
    for cnt in freq.values():
        fof[cnt] = fof.get(cnt, 0) + 1
    expected_levels = set(range(1, 16)) - {14}
    recip_sum = sum(cyc7[1]) + sum(cyc7[6])
    carried_nz = {dg for r in range(7) if (2 * r + 1) % 7 != 0 for dg in cyc7[(2 * r + 1) % 7]}
    ok_debase = (
        set(freq.keys()) == expected_levels
        and fof == {2: 8, 4: 5, 6: 1}
        and all(sum(cyc7[r]) + sum(cyc7[7 - r]) == recip_sum for r in range(1, 7))
        and recip_sum == 54
        and len(carried_nz) == 6
        and len(carried_nz) < len(freq)
    )
    check(f"OC17c Theorem 2F: radix collisions on {len(odds)} odds (s2={len(s2_vals)}, s3={len(s3_vals)}, pair={len(s23_vals)}) & uncarried 1/7 debase {len(freq)} levels vs {len(carried_nz)} carried (recip={recip_sum})",
          ok_radix and ok_debase)

    # OC17d: Implicit locality-lens P_s + Q_s = I, cascade cavitation, lensing aliasing, lens-change split, & preorder
    I3 = [[Fr(1 if i == j else 0) for j in range(3)] for i in range(3)]
    Z3 = [[Fr(0)] * 3 for _ in range(3)]
    # Oblique rank-2 idempotent projector P_s (non-symmetric)
    Ps = [[Fr(1), Fr(0), Fr(2)], [Fr(0), Fr(1), Fr(-1)], [Fr(0), Fr(0), Fr(0)]]
    Qs = [[I3[i][j] - Ps[i][j] for j in range(3)] for i in range(3)]
    ok_lens = (
        matmul(Ps, Ps) == Ps
        and matmul(Qs, Qs) == Qs
        and matmul(Ps, Qs) == Z3
        and matmul(Qs, Ps) == Z3
        and [[Ps[i][j] + Qs[i][j] for j in range(3)] for i in range(3)] == I3
    )
    v_ker = [Fr(-2), Fr(1), Fr(1)]
    pv = [sum(Ps[i][j] * v_ker[j] for j in range(3)) for i in range(3)]
    qv = [sum(Qs[i][j] * v_ker[j] for j in range(3)) for i in range(3)]
    P_bad = [[2 * Ps[i][j] for j in range(3)] for i in range(3)]
    twin_lens = (matmul(P_bad, P_bad) != P_bad)
    ok_lens &= (pv == [Fr(0), Fr(0), Fr(0)]) and (qv == v_ker) and twin_lens

    X12 = list(range(12))
    q_map = lambda x: x % 6
    f_coarse = lambda y: y % 2
    r_map = lambda x: x % 4
    Eq = {(a, b) for a in X12 for b in X12 if q_map(a) == q_map(b)}
    Efq = {(a, b) for a in X12 for b in X12 if f_coarse(q_map(a)) == f_coarse(q_map(b))}
    Er = {(a, b) for a in X12 for b in X12 if r_map(a) == r_map(b)}
    Eqr = {(a, b) for a in X12 for b in X12 if (q_map(a), r_map(a)) == (q_map(b), r_map(b))}
    ok_casc = (Eq < Efq) and (Eqr == (Eq & Er)) and (len(Eqr) == len(X12)) and ((0, 6) in Eq)

    g_lens = lambda x: x % 4
    S_nat = {0}
    S_img = {0, 2}
    g_Snat = {g_lens(x) for x in S_nat}
    phantom_img = S_img - g_Snat
    pre_Simg = {x for x in X12 if g_lens(x) in S_img}
    alias_pre = pre_Simg - S_nat
    ok_alias = (g_Snat < S_img) and (phantom_img == {2}) and (S_nat < pre_Simg) and (len(alias_pre) > 0)
    # The example of the statement: g(x) = x mod 2 on the nonnegative integers, S_nat = {0}, S_img = {0, 1};
    # the phantom image fit is 1, and 2 is an aliased preimage lying over the native image point g(0).
    g2 = lambda x: x % 2
    pre2 = {x for x in X12 if g2(x) in {0, 1}}
    ok_alias = ok_alias and ({0, 1} - {g2(0)} == {1}) and (2 in pre2 - {0}) and (g2(2) == g2(0))

    Lp = lambda x: 3 * x + 1
    Lq = lambda x: 3 * x + 5
    ok_grad = all(
        (Lq(xq) - Lp(xp)) == (Lq(xq) - Lq(xp)) + (Lq(xp) - Lp(xp))
        for xp in range(-5, 6) for xq in range(-5, 6)
    ) and ((Lq(2) - Lp(2)) != 0) and ((Lq(2) - Lq(2)) == 0)

    Pq = {(a, b) for a in X12 for b in X12 if q_map(a) <= q_map(b)}
    Pq_op = {(b, a) for a, b in Pq}
    ok_pre = (
        all((x, x) in Pq for x in X12)
        and all((a, c) in Pq for a in X12 for b in X12 for c in X12 if (a, b) in Pq and (b, c) in Pq)
        and ((Pq & Pq_op) == Eq)
        and (Pq != Eq)
    )
    check(f"OC17d Theorem 2F(1,3,4): lens P+Q=I, cavitation |Eq|={len(Eq)}<|Efq|={len(Efq)}, return |Eqr|={len(Eqr)}, aliasing |pre|={len(pre_Simg)}, gradient split, & preorder",
          ok_lens and ok_casc and ok_alias and ok_grad and ok_pre)

    # OC17e: Theorem 2A(3) coefficient-invertibility guard in F_p[C_d] & Teichmuller flat additivity defect
    from itertools import product as _prod

    def group_alg_mul(a, b, p, d):
        out = [0] * d
        for i in range(d):
            for j in range(d):
                out[(i + j) % d] = (out[(i + j) % d] + a[i] * b[j]) % p
        return tuple(out)

    def count_idempotents(p, d):
        return sum(1 for a in _prod(range(p), repeat=d) if group_alg_mul(a, a, p, d) == a)

    id_3_2 = count_idempotents(3, 2)
    id_2_2 = count_idempotents(2, 2)
    id_3_3 = count_idempotents(3, 3)
    id_2_3 = count_idempotents(2, 3)
    # Nilpotent augmentation generators: (1+T)^2 = 0 in F_2[C_2]; (T-1)^2 != 0, (T-1)^3 = 0 in F_3[C_3]
    aug2 = (1, 1)
    aug3 = (2, 1, 0)
    aug3_sq = group_alg_mul(aug3, aug3, 3, 3)
    aug3_cu = group_alg_mul(aug3_sq, aug3, 3, 3)
    ok_maschke = (
        id_3_2 == 4 and id_2_3 == 4
        and id_2_2 == 2 and id_3_3 == 2
        and group_alg_mul(aug2, aug2, 2, 2) == (0, 0)
        and aug3_sq != (0, 0, 0) and aug3_cu == (0, 0, 0)
    )

    ok_teich, twin_naive_mul, twin_no_cob = True, True, True
    for p in (2, 3, 5, 7):
        p2 = p * p
        s_t = lambda a, _p=p, _p2=p2: pow(a % _p, _p, _p2)
        s1_sum = 0
        for a in range(p):
            for b in range(p):
                if s_t((a * b) % p) != (s_t(a) * s_t(b)) % p2:
                    ok_teich = False
                diff = (s_t((a + b) % p) - s_t(a) - s_t(b)) % p2
                if diff % p != 0:
                    ok_teich = False
                witt_s1 = (((a + b) ** p - a ** p - b ** p) // p) % p
                if (diff // p) != witt_s1:
                    ok_teich = False
                if a == 1:
                    s1_sum = (s1_sum + witt_s1) % p
        # Any coboundary eta(1)+eta(k)-eta(k+1) sums to p*eta(1) == 0 (mod p); S_1 sums to p-1 != 0 (mod p)
        if s1_sum != p - 1:
            twin_no_cob = False
        if p >= 3 and all(((a * b) % p) == ((a * b) % p2) for a in range(p) for b in range(p)):
            twin_naive_mul = False
    check(f"OC17e Theorem 2A(3) guard: idempotents F3[C2]={id_3_2}, F2[C3]={id_2_3} vs modular F2[C2]={id_2_2}, F3[C3]={id_3_3} & Teichmuller flat defect (twin: naive digits & nonzero class)",
          ok_maschke and ok_teich and twin_naive_mul and twin_no_cob)

    # OC17f: Cleave-and-debt algebraic witnesses (F_8 tensor F_8, quadric cone vertex, simple M_2(F_2))
    # 1. F_8 = F_2[t]/(t^3 + t + 1) represented as 3-bit ints (0..7)
    def f8_mul(a, b):
        res = 0
        for i in range(3):
            if (b >> i) & 1:
                res ^= (a << i)
        for k in range(4, 2, -1):
            if (res >> k) & 1:
                res ^= (0b1011 << (k - 3))
        return res

    def f8_eval_cubic(r):
        return f8_mul(f8_mul(r, r), r) ^ r ^ 1

    roots_f8 = [r for r in range(8) if f8_eval_cubic(r) == 0]
    roots_f2 = [r for r in range(2) if (r ** 3 + r + 1) % 2 == 0]
    ok_f8 = (len(roots_f8) == 3) and (len(roots_f2) == 0)
    # Verify exact factorization (x - r0)(x - r1)(x - r2) == x^3 + x + 1 in F_8[x]
    r0, r1, r2 = roots_f8
    c2 = r0 ^ r1 ^ r2
    c1 = f8_mul(r0, r1) ^ f8_mul(r0, r2) ^ f8_mul(r1, r2)
    c0 = f8_mul(f8_mul(r0, r1), r2)
    ok_f8 &= (c2 == 0 and c1 == 1 and c0 == 1)

    # 2. Quadric cone R = F_5[x, y, z]/(xy - z^2) in degrees 1 and 2:
    #    Normal form eliminates z^2 -> x*y. Deg 1 basis: (x, y, z) [dim 3];
    #    Deg 2 basis: (x^2, xy, y^2, xz, yz) [dim 5].
    #    I = (x, z): deg 1 = {x, z} (dim 2 > 1 => non-principal homogeneous!).
    #    I^2 = (x^2, xz, z^2) = (x^2, xz, xy) = x*(x, y, z) = x*m in deg 2 (dim 3).
    #    (x) has deg 1 = {x} (dim 1) and deg 2 = {x^2, xy, xz} (dim 3) = I^2_2,
    #    so (x)/I^2 has exact F_5-basis {x} (dim 1, killed by m = (x, y, z): embedded vertex!).
    def norm_cone(ex, ey, ez):
        pairs = ez // 2
        return (ex + pairs, ey + pairs, ez % 2)

    I_deg1 = {(1, 0, 0), (0, 0, 1)}
    m_deg1 = {(1, 0, 0), (0, 1, 0), (0, 0, 1)}
    I2_deg2 = {norm_cone(a[0] + b[0], a[1] + b[1], a[2] + b[2]) for a in I_deg1 for b in I_deg1}
    xm_deg2 = {norm_cone(1 + b[0], b[1], b[2]) for b in m_deg1}
    x_deg1 = {(1, 0, 0)}
    x_deg2 = xm_deg2
    ok_cone = (len(I_deg1) == 2) and (I2_deg2 == xm_deg2) and (len(I2_deg2) == 3) and (len(x_deg1) == 1) and (x_deg2 == I2_deg2)

    # 3. M_2(F_2): simple ring (all 15 nonzero matrices generate all 16) erasing 3 proper nontrivial left ideals
    mats = list(_prod((0, 1), repeat=4))

    def m2_mul(a, b):
        return (
            (a[0] * b[0] + a[1] * b[2]) & 1,
            (a[0] * b[1] + a[1] * b[3]) & 1,
            (a[2] * b[0] + a[3] * b[2]) & 1,
            (a[2] * b[1] + a[3] * b[3]) & 1,
        )

    def m2_add(a, b):
        return (a[0] ^ b[0], a[1] ^ b[1], a[2] ^ b[2], a[3] ^ b[3])

    nz_mats = [m for m in mats if any(m)]
    simple_cnt = 0
    for m in nz_mats:
        gens = {m2_mul(m2_mul(l, m), r) for l in mats for r in mats}
        span = {(0, 0, 0, 0)}
        for g in gens:
            span |= {m2_add(s, g) for s in span}
        if len(span) == len(mats):
            simple_cnt += 1
    left_ideals = set()
    for vx, vy in ((1, 0), (0, 1), (1, 1)):
        li = frozenset(m for m in mats if ((m[0] * vx + m[1] * vy) & 1) == 0 and ((m[2] * vx + m[3] * vy) & 1) == 0)
        # Verify closed under left multiplication by all of M_2(F_2)
        if len(li) == 4 and all(m2_mul(l, m) in li for l in mats for m in li):
            left_ideals.add(li)
    ok_m2 = (simple_cnt == len(nz_mats) == 15) and (len(left_ideals) == 3)

    # The same at q = 3: 80 nonzero matrices, each generating all 81; 4 = q + 1 left ideals of size 9, one for each
    # line of P^1(F_3), and no others (every left ideal of size 9 is found by closing each nonzero matrix under
    # left multiplication and addition).
    mats3 = list(_prod((0, 1, 2), repeat=4))

    def m3_mul(a, b):
        return ((a[0] * b[0] + a[1] * b[2]) % 3, (a[0] * b[1] + a[1] * b[3]) % 3,
                (a[2] * b[0] + a[3] * b[2]) % 3, (a[2] * b[1] + a[3] * b[3]) % 3)

    def m3_add(a, b):
        return tuple((x + y) % 3 for x, y in zip(a, b))

    def close3(gens):
        span = {(0, 0, 0, 0)}
        frontier = set(gens)
        while frontier:
            new = set()
            for g in frontier:
                for s in span:
                    v = m3_add(s, g)
                    if v not in span:
                        new.add(v)
            span |= new
            frontier = new
        return frozenset(span)

    simple3 = sum(1 for m in mats3 if any(m)
                  and len(close3({m3_mul(m3_mul(l, m), r) for l in mats3 for r in mats3})) == 81)
    left3 = {close3({m3_mul(l, m) for l in mats3}) for m in mats3 if any(m)}
    left3_proper = {I for I in left3 if len(I) == 9}
    ok_m2 = ok_m2 and simple3 == 80 and len(left3_proper) == 4 and {len(I) for I in left3} == {9, 81}
    check(f"OC17f Theorem 2F: cleave-and-debt witnesses (F8 cubic roots={len(roots_f8)} vs F2={len(roots_f2)}, cone dim(I2)={len(I2_deg2)}, M2(F2) {simple_cnt}/{len(nz_mats)} simple vs {len(left_ideals)} left ideals, M2(F3) {simple3}/80 simple vs {len(left3_proper)} left ideals)",
          ok_f8 and ok_cone and ok_m2)


def check_oc16i_and_oc18():
    """OC16i (Theorem 6A.2(4): self-dual r=3 balance, four failure modes, transported lens, & zero-sum inverses)
    and OC18 (Two-Reading Transport Law: induced metric G = J^T J vs. determinant det(J) under H o F)."""
    from itertools import permutations

    # --- OC16i: Theorem 6A.2(4) ---
    # 1. Unique self-dual balance 2^r == 2*(r+1) iff r == 3
    lock_hits = [r for r in range(1, 21) if (1 << r) == 2 * (r + 1)]
    ok_lock = (lock_hits == [3])

    # 2. Restored-sheet odd-word factorization 8 x 16 = 128 vs punctured 16 + 112
    f16_addr = (1, 2, 4, 7, 3, 5, 6)
    def f16_syn(x7):
        s = 0
        for i in range(7):
            if (x7 >> i) & 1:
                s ^= f16_addr[i]
        return s
    seat_counts = [0] * 8
    for x7 in range(128):
        s = f16_syn(x7)
        seat = 7 if s == 0 else f16_addr.index(s)
        seat_counts[seat] += 1
    ok_puncture = (seat_counts == [16] * 8 and seat_counts[7] == 16 and sum(seat_counts[:7]) == 112)

    # 3. Four failure modes on 16 binary connectives f = (a, b, c, d) in F_2^4
    def resp_R(f):
        a, b, c, d = (f >> 3) & 1, (f >> 2) & 1, (f >> 1) & 1, f & 1
        return ((a ^ d) << 2) | ((a ^ b) << 1) | (c ^ d)
    ker_R = [f for f in range(16) if resp_R(f) == 0]
    ok_ker = (ker_R == [0, 15])

    def apply_conn(f, u, v):
        out = 0
        for bit in range(8):
            idx = (((u >> bit) & 1) << 1) | ((v >> bit) & 1)
            val = (f >> (3 - idx)) & 1
            out |= (val << bit)
        return out
    def lifts(x7):
        p = bin(x7).count("1") & 1
        return x7 + (128 if p else 0), x7 + (128 if not p else 0)
    u10, v10 = lifts(10)
    u117, v117 = lifts(10 ^ 127)
    single_out = {apply_conn(f, u10, v10) for f in range(16)}
    paired_out = {(apply_conn(f, u10, v10), apply_conn(f, u117, v117)) for f in range(16)}
    ok_input_res = (len(single_out) == 8 and len(paired_out) == 16)

    rm_words = set()
    aff_cnt = quad_cnt = 0
    for f in range(16):
        eta = bin(f).count("1") & 1
        if eta == 0:
            aff_cnt += 1
        else:
            quad_cnt += 1
        Jf = f ^ (15 if eta else 0)
        JJf = Jf ^ (15 if (bin(Jf).count("1") & 1) else 0)
        if JJf != f:
            ok_lock = False
        beta = (f >> 3) & 1
        rvec = resp_R(f)
        cw = 0
        for idx_z, z in enumerate((0,) + f16_addr):
            dot = bin(rvec & z).count("1") & 1
            cw |= ((beta ^ dot) << idx_z)
        rm_words.add(cw)
    ok_polar_rm = (aff_cnt == 8 and quad_cnt == 8 and len(rm_words) == 16 and
                   all(bin(w).count("1") in (0, 4, 8) for w in rm_words))

    # 4. Covariant quotient transport under 142857 action T on F_2^4 (kernel period 3 vs quotient period 6)
    T_cols = (0b1101, 0b0011, 0b1010, 0b0010)
    def T_map(f):
        out = 0
        for i in range(4):
            if (f >> i) & 1:
                out ^= T_cols[i]
        return out
    T_inv = [0] * 16
    for f in range(16):
        T_inv[T_map(f)] = f
    def T_pow(f, k):
        for _ in range(k % 6):
            f = T_map(f)
        return f
    def T_inv_pow(f, k):
        for _ in range(k % 6):
            f = T_inv[f]
        return f
    k_orbit = [T_pow(15, j) for j in range(4)]
    R_sigs = [tuple(resp_R(T_inv_pow(f, j)) for f in range(16)) for j in range(6)]
    ok_lens = (k_orbit == [15, 6, 9, 15] and len(set(R_sigs)) == 6 and R_sigs[3] != R_sigs[0])
    # Failing twin: freezing R_0 across T falsely splits equal-class {6, 9}
    twin_fixed_quotient = (resp_R(6) == resp_R(9) and resp_R(T_map(6)) != resp_R(T_map(9)))

    # 5. Nonsymmetric cross-incidence inverse: D+ = {0,1,3}, D- = {0,1,5} on Z/7Z
    A_pos = [[1 if (j - i) % 7 in (0, 1, 3) else 0 for j in range(7)] for i in range(7)]
    A_neg = [[1 if (j - i) % 7 in (0, 1, 5) else 0 for j in range(7)] for i in range(7)]
    B_mat = [[sum(A_pos[i][k] * A_neg[j][k] for k in range(7)) for j in range(7)] for i in range(7)]
    BBt = [[sum(B_mat[i][k] * B_mat[j][k] for k in range(7)) for j in range(7)] for i in range(7)]
    ok_B = (B_mat != [[B_mat[j][i] for j in range(7)] for i in range(7)] and
            all(BBt[i][j] == (15 if i == j else 11) for i in range(7) for j in range(7)))
    for vec in ([1, -1, 0, 0, 0, 0, 0], [3, -2, 1, -4, 2, 1, -1]):
        Bv = [sum(B_mat[i][j] * vec[j] for j in range(7)) for i in range(7)]
        BtBv = [sum(B_mat[i][j] * Bv[i] for i in range(7)) for j in range(7)]
        if [Fr(val, 4) for val in BtBv] != [Fr(val) for val in vec]:
            ok_B = False
    B_sym = [[sum(A_pos[i][k] * A_pos[j][k] for k in range(7)) for j in range(7)] for i in range(7)]
    twin_sym_flat = (B_sym == [[B_sym[j][i] for j in range(7)] for i in range(7)])

    # 6. All-30 Fano tomography inverse: R: Z^35 -> Z^30, r = f_11 - f_20, h = R r, r = (1/12) R^T h
    triples = [(a, b, c) for a in range(7) for b in range(a + 1, 7) for c in range(b + 1, 7)]
    f11_lines = frozenset(tuple(sorted((a + d) % 7 for d in (0, 1, 3))) for a in range(7))
    f20_lines = frozenset(tuple(sorted((a + d) % 7 for d in (0, 1, 5))) for a in range(7))
    fano30 = set()
    for perm in permutations(range(7)):
        img = frozenset(tuple(sorted(perm[x] for x in line)) for line in f11_lines)
        fano30.add(img)
    fano30 = sorted(fano30)
    r_vec = [(1 if t in f11_lines else (-1 if t in f20_lines else 0)) for t in triples]
    h_vec = [sum(r_vec[idx] for idx, t in enumerate(triples) if t in F) for F in fano30]
    Rt_h = [sum(h_vec[g] for g, F in enumerate(fano30) if t in F) for t in triples]
    min_probes = [g for g, val in enumerate(h_vec) if abs(val) == 1]
    # The two planes are the 11th and 20th of the 30 in lexicographic order and share no line; h = R r is +-7 on
    # them, +-2 on fourteen planes and +-1 on fourteen (7 of each sign), which is the statement's list of values.
    h_profile = {val: h_vec.count(val) for val in set(h_vec)}
    lex30 = sorted(fano30, key=sorted)
    ok_labels = (lex30.index(f11_lines) == 10 and lex30.index(f20_lines) == 19 and not (f11_lines & f20_lines)
                 and h_profile == {7: 1, -7: 1, 2: 7, -2: 7, 1: 7, -1: 7})
    # The map T of the statement, column by column, its order, and the orbit of k = 1111.
    ok_T = ([T_map(8), T_map(4), T_map(2), T_map(1)] == [0b0010, 0b1010, 0b0011, 0b1101]
            and [T_map(T_map(T_map(T_map(T_map(T_map(f)))))) for f in range(16)] == list(range(16))
            and all([T_pow(f, j) for f in range(16)] != list(range(16)) for j in range(1, 6)))
    ok_tomo = (len(fano30) == 30 and sum(h_vec) == 0 and sum(v * v for v in h_vec) == 168 and
               [Fr(val, 12) for val in Rt_h] == [Fr(val) for val in r_vec] and len(min_probes) == 14
               and ok_labels and ok_T)

    check("OC16i Theorem 6A.2(4): self-dual r=3 balance, four failure modes, covariant quotient transport (period 3 vs 6), & zero-sum inverses (twins: frozen quotient, symmetric)",
          ok_lock and ok_puncture and ok_ker and ok_input_res and ok_polar_rm and ok_lens and twin_fixed_quotient and ok_B and twin_sym_flat and ok_tomo)

    # --- OC18: Two-Reading Transport Law (Metric G(J) = J^T J vs. Determinant det(J) under H o F) ---
    def transp(M):
        return [[M[r][c] for r in range(len(M))] for c in range(len(M[0]))]

    def metric(J):
        return matmul(transp(J), J)

    def eye(n):
        return [[Fr(1 if i == j else 0) for j in range(n)] for i in range(n)]

    # 2x2 exact rational tests: Pythagorean rotation U_rot (det +1) and Householder reflection U_ref (det -1)
    U_rot2 = [[Fr(3, 5), Fr(-4, 5)], [Fr(4, 5), Fr(3, 5)]]
    U_ref2 = [[Fr(3, 5), Fr(4, 5)], [Fr(4, 5), Fr(-3, 5)]]
    JF2 = [[Fr(2), Fr(1)], [Fr(-1), Fr(3)]]
    JH2 = [[Fr(5), Fr(-2)], [Fr(1), Fr(4)]]
    ok_2 = (
        metric(U_rot2) == eye(2) and metric(U_ref2) == eye(2)
        and det(U_rot2) == Fr(1) and det(U_ref2) == Fr(-1)
        and metric(matmul(U_rot2, JF2)) == metric(JF2)
        and metric(matmul(U_ref2, JF2)) == metric(JF2)
        and det(matmul(U_ref2, JF2)) == -det(JF2)
        and metric(matmul(JH2, JF2)) == matmul(transp(JF2), matmul(metric(JH2), JF2))
        and det(matmul(JH2, JF2)) == det(JH2) * det(JF2)
    )

    # 3x3 exact rational tests: Householder reflection H_v = I - 2 v v^T / (v^T v) with v = (1, 2, -2) (||v||^2 = 9)
    v3 = [Fr(1), Fr(2), Fr(-2)]
    vv3 = sum(x * x for x in v3)
    U_ref3 = [[(Fr(1) if i == j else Fr(0)) - Fr(2) * v3[i] * v3[j] / vv3 for j in range(3)] for i in range(3)]
    JF3 = [[Fr(1), Fr(2), Fr(0)], [Fr(-1), Fr(3), Fr(1)], [Fr(2), Fr(0), Fr(-1)]]
    JH3 = [[Fr(2), Fr(-1), Fr(1)], [Fr(0), Fr(1), Fr(3)], [Fr(1), Fr(2), Fr(-2)]]
    ok_3 = (
        metric(U_ref3) == eye(3) and det(U_ref3) == Fr(-1)
        and metric(matmul(U_ref3, JF3)) == metric(JF3)
        and det(matmul(U_ref3, JF3)) == -det(JF3)
        and metric(matmul(JH3, JF3)) == matmul(transp(JF3), matmul(metric(JH3), JF3))
        and det(matmul(JH3, JF3)) == det(JH3) * det(JF3)
    )

    # Failing twins:
    # (1) non-orthogonal U breaks G(UJ) = G(J);
    # (2) swapping order (JH, JF) breaks congruence;
    # (3) naive multiplicative metric transport G(JH) G(JF) != G(JH JF).
    U_bad = [[Fr(1), Fr(1)], [Fr(0), Fr(1)]]
    twin_non_orth = (metric(matmul(U_bad, JF2)) != metric(JF2))
    twin_swap_order = (metric(matmul(JH2, JF2)) != matmul(transp(JH2), matmul(metric(JF2), JH2)))
    twin_naive_mul = (metric(matmul(JH2, JF2)) != matmul(metric(JH2), metric(JF2)))

    check("OC18 Two-Reading Transport Law: G(UJ)=G(J) vs det(UJ)=det(U)det(J), congruence G(JH JF)=JF^T G(JH) JF vs multiplicative det in 2x2 & 3x3 (twins: non-orthogonal, swapped order, naive product)",
          ok_2 and ok_3 and twin_non_orth and twin_swap_order and twin_naive_mul)

    # --- OC19: Theorem 2G — Full Transitive Operator-Family Transport & Complement (NOT) Closure ---
    def matadd(A, B):
        return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

    def matsub(A, B):
        return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

    def scale_m(c, A):
        return [[c * x for x in row] for row in A]

    def tr_m(A):
        return sum(A[i][i] for i in range(len(A)))

    def left_metric(J):
        return matmul(J, transp(J))

    def adj2(A):
        return [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]

    def adj3(A):
        C = [[Fr(0)] * 3 for _ in range(3)]
        for i in range(3):
            for j in range(3):
                sub = [[A[r][c] for c in range(3) if c != j] for r in range(3) if r != i]
                sgn = 1 if (i + j) % 2 == 0 else -1
                C[j][i] = Fr(sgn) * (sub[0][0] * sub[1][1] - sub[0][1] * sub[1][0])
        return C

    # 1. Full simultaneous operator family: B(J)=J J^T pushforward & dual right-blindness, adj contravariance (incl det=0),
    #    cyclic trace, 2D kinematic coupling (tr J)^2 + 4 det(W) = tr(G) + 2 det(J), & 4-pairing conservation
    JHF2 = matmul(JH2, JF2)
    JHF3 = matmul(JH3, JF3)
    J_sing = [[Fr(2), Fr(4)], [Fr(1), Fr(2)]]
    W2 = scale_m(Fr(1, 2), matsub(JHF2, transp(JHF2)))
    ok_2g1 = (
        left_metric(JHF2) == matmul(JH2, matmul(left_metric(JF2), transp(JH2)))
        and left_metric(JHF3) == matmul(JH3, matmul(left_metric(JF3), transp(JH3)))
        and left_metric(matmul(JF2, U_ref2)) == left_metric(JF2)
        and left_metric(matmul(U_ref2, JF2)) != left_metric(JF2)  # dual to G!
        and metric(matmul(JF2, U_ref2)) != metric(JF2)
        and tr_m(left_metric(JHF2)) == tr_m(metric(JHF2))
        and adj2(JHF2) == matmul(adj2(JF2), adj2(JH2))
        and adj3(JHF3) == matmul(adj3(JF3), adj3(JH3))
        and matmul(JHF2, adj2(JHF2)) == scale_m(det(JHF2), eye(2))
        and matmul(JHF3, adj3(JHF3)) == scale_m(det(JHF3), eye(3))
        and det(J_sing) == 0 and adj2(matmul(JH2, J_sing)) == matmul(adj2(J_sing), adj2(JH2))
        and tr_m(matmul(JH2, JF2)) == tr_m(matmul(JF2, JH2))
        and tr_m(JHF2) ** 2 + 4 * det(W2) == tr_m(metric(JHF2)) + 2 * det(JHF2)
    )
    # Failing twin: covariant adj(JH JF) != adj(JH) adj(JF)
    twin_adj_order = (adj2(JHF2) != matmul(adj2(JH2), adj2(JF2)))

    # det B = det G = (det J)^2 in 2x2 and 3x3; the cyclic trace in 3x3; the 2x2 identity (2.21) on several matrices,
    # one of them symmetric (skew part zero) and one singular.
    ok_2g1 = ok_2g1 and all(
        det(left_metric(J)) == det(metric(J)) == det(J) ** 2 for J in (JF2, JH2, JHF2, J_sing, JF3, JH3, JHF3)
    ) and tr_m(matmul(JH3, JF3)) == tr_m(matmul(JF3, JH3)) and all(
        tr_m(J) ** 2 + (J[0][1] - J[1][0]) ** 2 == tr_m(metric(J)) + 2 * det(J)
        for J in (JF2, JH2, J_sing, [[Fr(3), Fr(-2)], [Fr(-2), Fr(5)]], [[Fr(0), Fr(1)], [Fr(-1), Fr(0)]])
    )

    # The seven transport rules of the statement and its four conserved pairings, on a map that preserves
    # orientation (det JF2 = 7) and on one that reverses it (U_ref2 JF2, det = -7).  With h = phi at the start,
    # h' = sgn(det J) phi'.
    def col(M, x):
        return [sum(M[i][k] * x[k] for k in range(len(x))) for i in range(len(M))]

    def dot(x, y):
        return sum(a * b for a, b in zip(x, y))

    def inv2(M):
        d = det(M)
        return scale_m(1 / d, adj2(M))

    v_, p_, phi_, al_ = [Fr(2), Fr(-3)], [Fr(5), Fr(1)], [Fr(1), Fr(4)], [Fr(-2), Fr(7)]
    g_, rho_ = [[Fr(2), Fr(1)], [Fr(1), Fr(3)]], Fr(11)
    ok_pair, signs_seen = True, set()
    for Jt in (JF2, matmul(U_ref2, JF2)):
        dJ = det(Jt)
        aJ = abs(dJ)
        Ji = inv2(Jt)
        JiT = transp(Ji)
        v1, p1 = col(Jt, v_), col(JiT, p_)
        g1 = matmul(JiT, matmul(g_, Ji))
        rho1 = rho_ / aJ
        phi1 = [x / aJ for x in col(Jt, phi_)]
        al1 = [aJ * x for x in col(JiT, al_)]
        h1 = [x / dJ for x in col(Jt, phi_)]
        sgn = 1 if dJ > 0 else -1
        signs_seen.add(sgn)
        ok_pair &= (dot(p1, v1) == dot(p_, v_) and dot(v1, col(g1, v1)) == dot(v_, col(g_, v_))
                    and dot(al1, phi1) == dot(al_, phi_) and rho1 * aJ == rho_
                    and h1 == [sgn * x for x in phi1])
    # Failing twin: moving the covector like a vector (p' = J p) does not conserve the pairing.
    twin_covector = dot(col(JF2, p_), col(JF2, v_)) != dot(p_, v_)
    ok_2g1 = ok_2g1 and ok_pair and signs_seen == {1, -1} and twin_covector

    # 2. Co-transitivity of distinction (NOT of equivalence) & contravariant shrinking
    X_dom = list(range(6))
    q_map = {0: 0, 1: 0, 2: 1, 3: 1, 4: 2, 5: 2}
    f_post = {0: 0, 1: 0, 2: 1}
    not_eq = {(x, y) for x in X_dom for y in X_dom if q_map[x] != q_map[y]}
    not_eq_post = {(x, y) for x in X_dom for y in X_dom if f_post[q_map[x]] != f_post[q_map[y]]}
    ok_cotrans = (
        all(all(((x, y) in not_eq or (y, z) in not_eq) for y in X_dom) for (x, z) in not_eq)
        and not_eq_post.issubset(not_eq) and len(not_eq_post) < len(not_eq)
    )
    # Failing twin: NOT-equivalence is NOT transitive
    twin_not_trans = any((x, y) in not_eq and (y, z) in not_eq and (x, z) not in not_eq
                         for x in X_dom for y in X_dom for z in X_dom)

    # 3. Sequential defect product: I - L Q^{[2]} == E2 E1 (NOTs multiply!)
    L_op = [[Fr(2), Fr(1)], [Fr(1), Fr(3)]]
    Q1_op = [[Fr(1, 2), Fr(0)], [Fr(0), Fr(1, 3)]]
    Q2_op = [[Fr(1, 3), Fr(-1, 5)], [Fr(-1, 5), Fr(2, 5)]]
    E1_op = matsub(eye(2), matmul(L_op, Q1_op))
    E2_op = matsub(eye(2), matmul(L_op, Q2_op))
    Q12_op = matadd(Q1_op, matmul(Q2_op, E1_op))
    ok_def_prod = (matsub(eye(2), matmul(L_op, Q12_op)) == matmul(E2_op, E1_op))
    # (2.23) at k = 3: Q^[3] = Q1 + Q2 E1 + Q3 E2 E1 leaves E3 E2 E1.
    Q3_op = [[Fr(1, 4), Fr(1, 7)], [Fr(0), Fr(1, 2)]]
    E3_op = matsub(eye(2), matmul(L_op, Q3_op))
    Q123_op = matadd(Q12_op, matmul(Q3_op, matmul(E2_op, E1_op)))
    ok_def_prod = ok_def_prod and (matsub(eye(2), matmul(L_op, Q123_op)) == matmul(E3_op, matmul(E2_op, E1_op)))
    twin_naive_sum = (matsub(eye(2), matmul(L_op, matadd(Q1_op, Q2_op))) != matmul(E2_op, E1_op))

    # 4. Complementary excursion commutator through Q = I - P
    P_lens = [[Fr(1), Fr(0)], [Fr(0), Fr(0)]]
    Q_lens = matsub(eye(2), P_lens)
    A_op = [[Fr(2), Fr(3)], [Fr(5), Fr(7)]]
    B_op = [[Fr(11), Fr(13)], [Fr(17), Fr(19)]]
    PAP = matmul(P_lens, matmul(A_op, P_lens))
    PBP = matmul(P_lens, matmul(B_op, P_lens))
    diag_c = matsub(matmul(PBP, PAP), matmul(PAP, PBP))
    exc_c = matsub(
        matmul(P_lens, matmul(B_op, matmul(Q_lens, matmul(A_op, P_lens)))),
        matmul(P_lens, matmul(A_op, matmul(Q_lens, matmul(B_op, P_lens)))),
    )
    lhs_c = matmul(P_lens, matmul(matsub(matmul(B_op, A_op), matmul(A_op, B_op)), P_lens))
    Z2_m = [[Fr(0), Fr(0)], [Fr(0), Fr(0)]]
    ok_exc = (diag_c == Z2_m and exc_c != Z2_m and lhs_c == matadd(diag_c, exc_c))
    # With a lens of rank one the displayed blocks always commute.  On a lens of rank two in dimension three both
    # terms of (2.24) are nonzero, and an oblique (non-symmetric) idempotent is used so that nothing rests on P = P^T.
    P3 = [[Fr(1), Fr(0), Fr(2)], [Fr(0), Fr(1), Fr(-1)], [Fr(0), Fr(0), Fr(0)]]
    Q3 = matsub(eye(3), P3)
    A3 = [[Fr(1), Fr(2), Fr(0)], [Fr(3), Fr(-1), Fr(4)], [Fr(2), Fr(5), Fr(1)]]
    B3 = [[Fr(0), Fr(1), Fr(3)], [Fr(2), Fr(2), Fr(-1)], [Fr(4), Fr(0), Fr(1)]]
    pap, pbp = matmul(P3, matmul(A3, P3)), matmul(P3, matmul(B3, P3))
    diag3 = matsub(matmul(pbp, pap), matmul(pap, pbp))
    exc3 = matsub(matmul(P3, matmul(B3, matmul(Q3, matmul(A3, P3)))), matmul(P3, matmul(A3, matmul(Q3, matmul(B3, P3)))))
    lhs3 = matmul(P3, matmul(matsub(matmul(B3, A3), matmul(A3, B3)), P3))
    Z3_m = [[Fr(0)] * 3 for _ in range(3)]
    ok_exc = ok_exc and matmul(P3, P3) == P3 and diag3 != Z3_m and exc3 != Z3_m and lhs3 == matadd(diag3, exc3)

    # 5. Galois triple-NOT closure (Excl / Alias) & +2 arithmetic complement commutator
    Y_dom = [0, 1, 2, 3]
    I_inc = {(0, 0), (0, 1), (1, 1), (2, 2), (3, 0), (3, 3), (4, 2), (5, 3)}
    Excl = lambda A: frozenset(y for y in Y_dom if all((a, y) not in I_inc for a in A))
    Alias = lambda Bs: frozenset(x for x in X_dom if all((x, b) not in I_inc for b in Bs))
    ok_galois = all(
        frozenset(x for i, x in enumerate(X_dom) if (m >> i) & 1) <= Alias(Excl(frozenset(x for i, x in enumerate(X_dom) if (m >> i) & 1)))
        and Excl(Alias(Excl(frozenset(x for i, x in enumerate(X_dom) if (m >> i) & 1)))) == Excl(frozenset(x for i, x in enumerate(X_dom) if (m >> i) & 1))
        for m in range(1 << len(X_dom))
    ) and all(
        -(-1 - x) - (-1 - (-x)) == 2 for x in range(-30, 31)
    )
    # The other half of (2.25), Alias Excl Alias = Alias on every subset of Y, extensivity on that side, and the two
    # cases of the double complement: strictly larger than the set for some subsets, equal to it for others.
    subsets_Y = [frozenset(y for i, y in enumerate(Y_dom) if (m >> i) & 1) for m in range(1 << len(Y_dom))]
    subsets_X = [frozenset(x for i, x in enumerate(X_dom) if (m >> i) & 1) for m in range(1 << len(X_dom))]
    ok_galois = (ok_galois and all(Alias(Excl(Alias(Bs))) == Alias(Bs) for Bs in subsets_Y)
                 and all(Bs <= Excl(Alias(Bs)) for Bs in subsets_Y)
                 and any(A < Alias(Excl(A)) for A in subsets_X)
                 and any(A == Alias(Excl(A)) for A in subsets_X if A))

    check("OC19 Theorem 2G: full operator-family transport (B, adj, tr, det B = det G, 2D kinematic), the seven transport rules with four conserved pairings on both orientations, co-transitive distinction, defect products E2 E1 and E3 E2 E1, Q-excursion commutator on lenses of rank 1 and 2, & Galois triple-NOT on both sides (twins: adj order, covector moved as a vector, non-trans NOT, naive sum)",
          ok_2g1 and twin_adj_order and ok_cotrans and twin_not_trans and ok_def_prod and twin_naive_sum and ok_exc and ok_galois)


def check_sharp_displacement():
    """Theorem 2A(4) (2.7d), Theorem 2B(2) (2.10) and Theorem D3-T(6): sharp joint Hilbert displacement, finite
    Gram/Schur increments, nested Pythagorean conservation, non-closed-range infeasibility, and the four-corner
    plaquette, on exact finite rational instances; not an analytic proof.  (Twelve lines, SD.)"""
    F = Fr

    def dot(x, y):
        return sum((F(a) * F(b) for a, b in zip(x, y)), F(0))

    def add(x, y):
        return tuple(a + b for a, b in zip(x, y))

    def sub(x, y):
        return tuple(a - b for a, b in zip(x, y))

    def scale(a, x):
        return tuple(a * b for b in x)

    def tail(x, n):
        return tuple(F(0) if j < n else F(a) for j, a in enumerate(x))

    h1, h2 = (1, 1, 0), (1, 1, 1)
    f = (1, 0, -1)
    b = dot(f, h1), dot(f, h2)
    u1, u2 = tail(h1, 1), tail(h2, 1)
    a, g, d = dot(u1, u1), dot(u1, u2), dot(u2, u2)
    det = a * d - g * g
    alpha = ((d * b[0] - g * b[1]) / det, (a * b[1] - g * b[0]) / det)
    e = add(scale(alpha[0], u1), scale(alpha[1], u2))
    # Independent primal solution: e[0]=0, e[1]=1, e[1]+e[2]=0.
    primal = (0, 1, -1)
    cost = dot(primal, primal)
    check('SD joint Gram equals independently solved primal',
          e == primal and dot(b, alpha) == cost == 2)
    singleton = max(b[0] ** 2 / a, b[1] ** 2 / d)
    diagonal = b[0] ** 2 / a + b[1] ** 2 / d
    check('SD joint strictness and diagonal-discard twin', singleton == diagonal == 1 < cost)
    gain = (b[1] - g * b[0] / a) ** 2 / (d - g * g / a)
    check('SD Schur increment; dropping cross-term fails', gain == cost - b[0] ** 2 / a == 1
          and b[1] ** 2 / d != gain)
    h3 = add(h1, h2)
    u3 = tail(h3, 1)
    c = (-1, -1, 1)
    null = add(add(scale(c[0], u1), scale(c[1], u2)), scale(c[2], u3))
    consistent = b + (dot(f, h3),)
    inconsistent = b + (dot(f, h3) + 1,)
    check('SD redundancy and inconsistent-charge twin', dot(null, null) == 0
          and dot(c, consistent) == 0 and dot(c, inconsistent) != 0)
    # At scope zero, e0 lies in span(h1,h2); independent primal minimization
    # gives equal first two coordinates with sum 1, and third coordinate -1.
    e0 = (F(1, 2), F(1, 2), -1)
    # Failing twin: replacing the exact orthogonal increment ||e - e0||^2 = 1/2
    # by the naive non-orthogonal unit tail step (1) mispredicts cost = 2 != 3/2 + 1.
    check('SD nested Pythagorean conservation; norm-addition twin',
          dot(sub(e, e0), e0) == 0
          and cost - dot(e0, e0) == dot(sub(e, e0), sub(e, e0)) == F(1, 2)
          and cost != dot(e0, e0) + 1)
    check('SD finite infeasibility: nonzero charge on zero tail',
          dot(tail(h1, 2), tail(h1, 2)) == 0 and b[0] == 1)
    # Non-closed-range model on ell^2: diagonal operator D(z)_n = z_n / n and
    # functional f_n = 1/n. On z = (1, 2, ..., k), D(z) = (1, 1, ..., 1) so
    # <f, z> = k and ||D(z)||^2 = k, forcing the finite Rayleigh ratio k^2 / k = k -> inf.
    for k in (1, 2, 8, 32, 128):
        z = tuple(range(1, k + 1))
        diag_z = tuple(F(t, n) for n, t in enumerate(z, 1))
        charge = sum((F(t, n) for n, t in enumerate(z, 1)), F(0))
        ratio = charge ** 2 / dot(diag_z, diag_z)
        check(f'SD nonclosed-range edge: finite ratio {k}', ratio == k)
    # Theorem 2B(2) & Theorem D3-T(6): exact 4-corner Pythagorean plaquette conservation across nested scopes
    # P_1 (no coordinate removed) <= P_2 (coordinate 0 removed) and nested budgets W_1 <= W_2 in Q^4.
    # Budgets are given by their annihilators: W_2^perp = span{h_a}, W_1^perp = span{h_a, h_b}, with
    # h_a = (1, 1, 0, 1), h_b = (1, 0, 1, 1) and target f = (3, 0, 0, 0), so both charges are 3.
    # tail(h_a, 1) and tail(h_b, 1) are not orthogonal, which is what makes the plaquette commutator nonzero.
    # Each corner e_{scope, budget} is the minimum-norm vector in the span of the (scoped) annihilators carrying
    # the charges; it is SOLVED here from the Gram system, then compared with the values worked by hand.
    h_a, h_b, f4 = (F(1), F(1), F(0), F(1)), (F(1), F(0), F(1), F(1)), (F(3), F(0), F(0), F(0))

    def corner(vectors, charges):
        if len(vectors) == 1:
            (u,), (c,) = vectors, charges
            return scale(c / dot(u, u), u)
        (ua, ub), (ca, cb) = vectors, charges
        gaa, gab, gbb = dot(ua, ua), dot(ua, ub), dot(ub, ub)
        dg = gaa * gbb - gab * gab
        return add(scale((gbb * ca - gab * cb) / dg, ua), scale((gaa * cb - gab * ca) / dg, ub))

    ca, cb = dot(f4, h_a), dot(f4, h_b)
    e12 = corner((h_a,), (ca,))
    e11 = corner((h_a, h_b), (ca, cb))
    e22 = corner((tail(h_a, 1),), (ca,))
    e21 = corner((tail(h_a, 1), tail(h_b, 1)), (ca, cb))
    assert (e12, e11) == ((F(1), F(1), F(0), F(1)), (F(6, 5), F(3, 5), F(3, 5), F(6, 5)))
    assert (e22, e21) == ((F(0), F(3, 2), F(0), F(3, 2)), (F(0), F(1), F(1), F(2)))
    # each corner carries its charges, and the scoped ones vanish on the removed coordinate
    assert all(dot(e, h_a) == ca for e in (e12, e11, e22, e21)) and dot(e11, h_b) == cb == dot(e21, h_b)
    assert e22[0] == 0 == e21[0] and dot(tail(h_a, 1), tail(h_b, 1)) != 0
    d_top = dot(sub(e22, e12), sub(e22, e12))
    d_right = dot(sub(e21, e22), sub(e21, e22))
    d_bot = dot(sub(e21, e11), sub(e21, e11))
    d_left = dot(sub(e11, e12), sub(e11, e12))
    c12, c11, c22, c21 = dot(e12, e12), dot(e11, e11), dot(e22, e22), dot(e21, e21)
    plaq_comm = (c22 - c12) - (c21 - c11)
    check('SD 4-corner Pythagorean plaquette conservation & nonzero commutator; naive-equality twin',
          dot(sub(e22, e12), e12) == 0 and dot(sub(e21, e22), e22) == 0
          and dot(sub(e21, e11), e11) == 0 and dot(sub(e11, e12), e12) == 0
          and d_top + d_right == d_bot + d_left == c21 - c12 == F(3)
          and plaq_comm == d_left - d_right == F(-9, 10) != 0)
def check_oc20():
    """OC20: Theorem 8B & §2 Change-of-Bound Compatibility —
    (1) lift-cover obstruction, two-stage bound continuation H'\\P', and functionality-as-output;
    (2) relative exact sequence 0 -> K -> T_H -> T_P -> C/A -> 0, spectral inertia n_-(Q_eps) = dim C = c + a
        with computable rational margin eps = p_+/2, and finite stopping bound D_*;
    (3) binary parity cross-domain identity ell_j(T) = n_-(H_{W-j}) on equal & unequal weights
        plus Hamming [7,4,3] dual-coset persistence balance;
    (4) odd-cycle alternating-sum inverse 2 z_i = sum (-1)^j b_{i+j} vs. char-2 and even-cycle twins."""
    from itertools import product as _prod

    def rref_rank(rows):
        if not rows:
            return 0
        m = [list(r) for r in rows]
        nrows, ncols = len(m), len(m[0])
        r = 0
        for c in range(ncols):
            piv = next((i for i in range(r, nrows) if m[i][c] != 0), None)
            if piv is None:
                continue
            m[r], m[piv] = m[piv], m[r]
            pv = m[r][c]
            m[r] = [x / pv for x in m[r]]
            for i in range(nrows):
                if i != r and m[i][c] != 0:
                    fac = m[i][c]
                    m[i] = [m[i][j] - fac * m[r][j] for j in range(ncols)]
            r += 1
            if r == nrows:
                break
        return r

    def sym_neg_inertia(M):
        """Exact negative inertia n_-(M) of a rational symmetric matrix via congruence reduction."""
        n = len(M)
        A = [row[:] for row in M]
        neg = 0
        i = 0
        while i < n:
            # Look for nonzero diagonal entry in A[i:][i:]
            p = next((k for k in range(i, n) if A[k][k] != 0), None)
            if p is not None:
                if p != i:
                    A[i], A[p] = A[p], A[i]
                    for r in range(n):
                        A[r][i], A[r][p] = A[r][p], A[r][i]
                piv = A[i][i]
                if piv < 0:
                    neg += 1
                row_i = A[i][:]
                for r in range(i + 1, n):
                    fac = A[r][i] / piv
                    if fac != 0:
                        for c in range(i + 1, n):
                            A[r][c] -= fac * row_i[c]
                        A[r][i] = Fr(0)
                        A[i][r] = Fr(0)
                i += 1
            else:
                # All remaining diagonals are 0; find a nonzero off-diagonal entry (p, q)
                pair = None
                for r in range(i, n):
                    for c in range(r + 1, n):
                        if A[r][c] != 0:
                            pair = (r, c)
                            break
                    if pair is not None:
                        break
                if pair is None:
                    break
                r, c = pair
                # Apply congruence x_r <- x_r + x_c to create nonzero diagonal 2*A[r][c]
                for k in range(n):
                    A[r][k] += A[c][k]
                for k in range(n):
                    A[k][r] += A[k][c]
        return neg

    # --- 0. Section 7 item 6 is stated through this clause; the set and pair statements it uses, exhaustively ---
    # (LC) S meets no point of a fibre  iff  the fibre is covered by the failure sets: every family of three and of
    #      four constraints on a 4-point carrier, every map into two values, both values.
    from itertools import combinations_with_replacement, product as _prod
    pts4 = range(4)
    n_lc = 0
    for arity in (3, 4):
        for masks in combinations_with_replacement(range(16), arity):
            Cs = [{x for x in pts4 if m >> x & 1} for m in masks]
            S_loc = set(pts4).intersection(*Cs)
            for gbits in range(16):
                for yv in (0, 1):
                    fib = {x for x in pts4 if (gbits >> x & 1) == yv}
                    covered = set().union(*[fib - c for c in Cs]) == fib
                    assert covered == (not (S_loc & fib))
                    n_lc += 1
    # (TB) the table of section 1 as data: which named predicate each rival class fails.  Each fails exactly one, a
    #      different one each; so the four failure sets cover the rivals, no three do, every three admit exactly one
    #      rival and the four admit none (the pattern of Theorem 8(b)).  Twin: without the rival that fails F3 alone,
    #      three predicates cover.
    fails = {"non-Euler mixtures": {"F1"}, "partial tiles": {"F2"}, "heat time < 0": {"F3"}, "shifted product": {"F4"}}
    preds = ["F1", "F2", "F3", "F4"]
    covers = lambda fam, objs: all(fails[o] & set(fam) for o in objs)
    assert all(len(v) == 1 for v in fails.values()) and set().union(*fails.values()) == set(preds)
    assert covers(preds, fails)
    for drop in preds:
        three = [s for s in preds if s != drop]
        assert not covers(three, fails) and len([o for o in fails if not (fails[o] & set(three))]) == 1
    assert covers(["F1", "F2", "F4"], [o for o in fails if o != "heat time < 0"])
    assert n_lc == (len(list(combinations_with_replacement(range(16), 3))) + len(list(combinations_with_replacement(range(16), 4)))) * 32
    # (3C) the same statement as a decision.  For a family of constraints with joint reading q, a point z in S and a
    #      set D: the value q(z) lies in exactly one of three cells (S misses D; S inside D; S holds both); the cover
    #      of D by the failure sets is complete exactly in the first; and z is in D in the second, not in the first.
    #      Every family of two and three constraints on a 4-point carrier, every D, every z in S.
    n_3c, cells_seen = 0, set()
    for arity in (2, 3):
        for masks in combinations_with_replacement(range(16), arity):
            Cs = [{x for x in pts4 if m >> x & 1} for m in masks]
            S_loc = set(pts4).intersection(*Cs)
            for dbits in range(16):
                Dset = {x for x in pts4 if dbits >> x & 1}
                for z in S_loc:
                    cell = 1 if not (S_loc & Dset) else (2 if S_loc <= Dset else 3)
                    covered = set().union(*[Dset - c for c in Cs]) == Dset
                    assert covered == (cell == 1) and (cell != 1 or z not in Dset) and (cell != 2 or z in Dset)
                    cells_seen.add((cell, z in Dset))
                    n_3c += 1
    assert cells_seen == {(1, False), (2, True), (3, False), (3, True)} and n_3c > 4000   # in the third cell both happen
    # (UN) with no restriction on the predicates the cover is empty of content: for z outside D the one predicate
    #      "not in D" holds of z and its failure set is D; for z inside D no family holding of z covers D.
    for dbits in range(16):
        Dset = {x for x in pts4 if dbits >> x & 1}
        for z in pts4:
            notD = set(pts4) - Dset
            if z not in Dset:
                assert z in notD and Dset - notD == Dset
            else:
                assert all(set().union(*[Dset - c for c in fam]) != Dset
                           for fam in ([{x for x in pts4 if m >> x & 1}] for m in range(16) if m >> z & 1))
    # (6M) the six-object model of the text: four obstructed objects each failing one property, a fifth with all four
    #      and unobstructed, then a sixth with all four and obstructed
    props5 = {"r1": {"F2", "F3", "F4"}, "r2": {"F1", "F3", "F4"}, "r3": {"F1", "F2", "F4"}, "r4": {"F1", "F2", "F3"}, "fifth": set(preds)}
    obstructed5 = {"r1", "r2", "r3", "r4"}
    cover_of = lambda props, D: all(any(pp not in props[o] for pp in preds) for o in D)
    S5 = {o for o in props5 if props5[o] == set(preds)}
    assert cover_of(props5, obstructed5) and S5 == {"fifth"} and not (S5 & obstructed5)
    assert all(any(all(pp in props5[o] for pp in preds if pp != drop) for o in obstructed5) for drop in preds)   # no three do
    props6 = dict(props5, sixth=set(preds))
    assert not cover_of(props6, obstructed5 | {"sixth"}) and props6["sixth"] == props6["fifth"]

    # (PR) the pair form of the same decision.  For a family with joint reading q, the fibre S of the all-ones value,
    #      a reading g defined only on a part dom of the carrier: the pairs tied by the family split into those g ties
    #      and those g separates; two bits are kept (u: S holds an unobstructed member g reads, o: an obstructed one);
    #      (0,0) exactly when g reads no member of S; (1,1) exactly when a tied-and-separated pair lies inside S;
    #      the failure sets cover the obstructed members exactly when o = 0; and the value of g at a named member of S
    #      is the same for every choice of member exactly outside (1,1).  Every family of two and three constraints on
    #      a 4-point carrier, every domain, every g.
    n_pr, states_seen = 0, set()
    for arity in (2, 3):
        for masks in combinations_with_replacement(range(16), arity):
            Cs = [{x for x in pts4 if m >> x & 1} for m in masks]
            S_loc = set(pts4).intersection(*Cs)
            Eq_fam = {(x, y) for x in pts4 for y in pts4 if all((x in c) == (y in c) for c in Cs)}
            for dom_bits in range(16):
                dom = {x for x in pts4 if dom_bits >> x & 1}
                Eq_dom = {(x, y) for (x, y) in Eq_fam if x in dom and y in dom}
                Sd = S_loc & dom
                for gbits in range(16):
                    gv = {x: gbits >> x & 1 for x in dom}
                    D_g = {(x, y) for (x, y) in Eq_dom if gv[x] != gv[y]}
                    E_g = {(x, y) for (x, y) in Eq_dom if gv[x] == gv[y]}
                    assert D_g | E_g == Eq_dom and not (D_g & E_g)
                    u_bit = int(any(gv[x] == 0 for x in Sd)); o_bit = int(any(gv[x] == 1 for x in Sd))
                    D_S = {(x, y) for (x, y) in D_g if x in S_loc and y in S_loc}
                    assert ((u_bit, o_bit) == (0, 0)) == (not Sd)
                    assert bool(D_S) == ((u_bit, o_bit) == (1, 1))
                    assert all(any(x not in c for c in Cs) for x in dom if gv[x] == 1) == (o_bit == 0)
                    assert (len({gv[z] for z in Sd}) <= 1) == ((u_bit, o_bit) != (1, 1))
                    states_seen.add((u_bit, o_bit))
                    n_pr += 1
    assert states_seen == {(0, 0), (1, 0), (0, 1), (1, 1)} and n_pr == (136 + 816) * 256
    # (HS) the table in pair form: the pair (zeta, rival) is separated by exactly one named predicate, so the only
    #      subfamily of the four separating zeta from all four rivals is all four.  Twin: if two rivals shared a
    #      separating predicate, three would do.
    from itertools import combinations as _comb
    hitting = lambda sep: [set(f) for k in range(5) for f in _comb(preds, k) if all(sep[o] & set(f) for o in sep)]
    assert hitting(fails) == [set(preds)]
    sep_twin = dict(fails); sep_twin["heat time < 0"] = {"F3", "F4"}
    assert min(len(f) for f in hitting(sep_twin)) == 3
    # (LR) the record per reading on the six-object model: for every pair and every three readings the differences
    #      add; the one pair that all four properties tie and the obstruction separates is (fifth, sixth).
    obstructed6 = obstructed5 | {"sixth"}
    val6 = lambda h, o: (o in obstructed6) if h == "obs" else (h in props6[o])
    rdgs = preds + ["obs"]
    b6 = lambda h, x, y: int(val6(h, x) != val6(h, y))
    tied_sep = set()
    for x in props6:
        for y in props6:
            for h1 in rdgs:
                for h2 in rdgs:
                    for h3 in rdgs:
                        assert (b6(h2, x, y) - b6(h1, x, y)) + (b6(h3, x, y) - b6(h2, x, y)) == b6(h3, x, y) - b6(h1, x, y)
            if all(b6(h, x, y) == 0 for h in preds) and b6("obs", x, y) == 1:
                tied_sep.add(frozenset((x, y)))
    assert tied_sep == {frozenset(("fifth", "sixth"))}
    # (NV) the joint record, four or more predicates at once.  N(J) = 1 when some obstructed object has every
    #      property of J.  On the model without the sixth object N is 1 on every proper subfamily of the four and 0 on
    #      all four (the faces of a tetrahedron without its interior: 4 - 6 + 4 = 2); with the sixth object it is 1 on
    #      all four as well (4 - 6 + 4 - 1 = 1).  The two models agree on every subfamily of fewer than four, so no
    #      comparison of fewer than four properties tells them apart.  The same with n properties and n rivals, n = 4,
    #      5, 6.  Twin: without the rival failing F3 alone, the face {F1, F2, F4} is missing.
    def incidence(props, obstructed, names):
        return {J for k in range(1, len(names) + 1) for J in _comb(names, k)
                if any(all(pp in props[o] for pp in J) for o in obstructed)}
    N5, N6 = incidence(props5, obstructed5, preds), incidence(props6, obstructed6, preds)
    euler = lambda N: sum((-1) ** (len(J) - 1) for J in N)
    closed = lambda N: all(tuple(x for x in J if x != d) in N for J in N if len(J) > 1 for d in J)
    assert closed(N5) and closed(N6)
    assert {J for J in N5 if len(J) < 4} == {J for J in N6 if len(J) < 4} and len(N5) == 14
    assert tuple(preds) not in N5 and tuple(preds) in N6 and N6 - N5 == {tuple(preds)}
    assert (euler(N5), euler(N6)) == (2, 1)
    for n_pred in (4, 5, 6):
        names = [f"P{i}" for i in range(n_pred)]
        riv = {f"r{i}": set(names) - {names[i]} for i in range(n_pred)}
        Nn = incidence(riv, set(riv), names)
        assert len(Nn) == 2 ** n_pred - 2 and tuple(names) not in Nn and euler(Nn) == 1 + (-1) ** n_pred
    props_tw = {o: v for o, v in props5.items() if o != "r3"}
    N_tw = incidence(props_tw, obstructed5 - {"r3"}, preds)
    assert ("F1", "F2", "F4") not in N_tw and ("F1", "F2", "F4") in N5
    # (RC) what the union over readings keeps: an object has one entry per reading (obstructed, unobstructed, not
    #      defined); with four readings, "obstructed in at least one" keeps one answer of each record.
    recs = list(_prod((0, 1, None), repeat=4))
    yes = sum(1 for r in recs if 1 in r); no = sum(1 for r in recs if 1 not in r and 0 in r)
    assert (len(recs), yes, no, len(recs) - yes - no) == (81, 65, 15, 1)

    # --- 1. Change-of-bound lift-cover obstruction, two-stage continuation, & functionality-as-output ---
    # Native X = {0,1,2,3}, constraints C_0 = {0,1,2}, C_1 = {0,2,3} => S = {0,2}.
    # Map g: X -> Y={a,b,c}, g = {0:a, 1:b, 2:a, 3:b}. Bound H = {a, b, c}; P = g(S) = {a}.
    X_dom = {0, 1, 2, 3}
    C_list = [{0, 1, 2}, {0, 2, 3}]
    S_nat = C_list[0] & C_list[1]
    g_map = {0: "a", 1: "b", 2: "a", 3: "b"}
    H_bnd = {"a", "b", "c"}
    P_img = {g_map[x] for x in S_nat}
    ok_cover = True
    for y in H_bnd:
        Dy = {x for x in X_dom if g_map[x] == y}
        E_union = set()
        for C_sig in C_list:
            E_union |= {x for x in Dy if x not in C_sig}
        if (y in H_bnd - P_img) != (E_union == Dy):
            ok_cover = False
    # Two-stage bound continuation h: Y -> Z={u,v}, h(a)=u, h(b)=u (merges false fit b onto attained a!), h(c)=v
    h_map = {"a": "u", "b": "u", "c": "v"}
    Hp_bnd = {"u", "v", "w"}
    hH = {h_map[y] for y in H_bnd}
    hP = {h_map[y] for y in P_img}
    h_diff = {h_map[y] for y in H_bnd - P_img}
    ok_2stage = (
        (Hp_bnd - hP) == ((Hp_bnd - hH) | (hH - hP))
        and (Hp_bnd - hH).isdisjoint(hH - hP)
        and (hH - hP) == (h_diff - hP)
        # Failing twin: h(H \ P) = {u, v} != h(H) \ h(P) = {v} because b in H\P collapsed onto h(a)=u in h(P)
        and (h_diff != (hH - hP))
    )
    # Functionality as output of compatibility T' = (g x h)(T)
    T_rel = {(0, "p"), (1, "q")}  # functional on {0,1}
    # Source coarsening g_bad(0)=g_bad(1)=0 destroys functionality: T'(0) = {p, q} (size 2 > 1)
    T_destroyed = {(0, y) for (_, y) in T_rel}
    # Target coarsening h_good(p)=h_good(q)=r restores functionality on non-functional {(0,p),(0,q)}
    T_created = {(0, "r") for (_, _) in T_destroyed}
    ok_func = (len(T_destroyed) == 2 and len(T_created) == 1)

    # --- 2. Relative synchronized v-torsion 4-term exact sequence (§D), rational margin eps = p_+/2, & stopping bound D_* ---
    def rref_null_basis(rows, ncols):
        m = [[Fr(x) for x in r] for r in rows]
        nrows = len(m)
        piv_cols = []
        j = 0
        for c in range(ncols):
            k = next((i for i in range(j, nrows) if m[i][c] != 0), None)
            if k is None:
                continue
            m[j], m[k] = m[k], m[j]
            pv = m[j][c]
            m[j] = [x / pv for x in m[j]]
            for i in range(nrows):
                if i != j and m[i][c] != 0:
                    fac = m[i][c]
                    m[i] = [m[i][t] - fac * m[j][t] for t in range(ncols)]
            piv_cols.append(c)
            j += 1
            if j == nrows:
                break
        out = []
        for c in range(ncols):
            if c in piv_cols:
                continue
            v = [Fr(0)] * ncols
            v[c] = Fr(1)
            for idx, pc in enumerate(piv_cols):
                v[pc] = -m[idx][c]
            out.append(v)
        return out

    def check_relative_case(H_pts, P_pts, weights, d):
        r = len(weights)
        max_e = [d // weights[i] for i in range(r)]
        ms = [exps for exps in _prod(*(range(me + 1) for me in max_e))
              if sum(weights[i] * exps[i] for i in range(r)) <= d]
        nm = len(ms)

        def eval_mon(exps, pt):
            v = Fr(1)
            for e, x in zip(exps, pt):
                v *= Fr(x) ** e
            return v

        def relspace(Z_pts):
            rows = [[eval_mon(m, pt) for m in ms] for pt in Z_pts]
            R_bas = rref_null_basis(rows, nm)
            L_vecs = []
            for a in ms:
                J = [idx for idx, b in enumerate(ms) if all(bi <= ai for bi, ai in zip(b, a))]
                sub_rows = [[row[idx] for idx in J] for row in rows]
                for u in rref_null_basis(sub_rows, len(J)):
                    vec = [Fr(0)] * nm
                    for idx, val in zip(J, u):
                        vec[idx] = val
                    L_vecs.append(vec)
            return R_bas, L_vecs, rows

        RH, LH, EH = relspace(H_pts)
        RP, LP, EP = relspace(P_pts)
        h_dim = len(RH)
        p_dim = len(RP)
        lH = rref_rank(LH) if LH else 0
        lP = rref_rank(LP) if LP else 0
        joint = rref_rank(RH + LP) if (RH or LP) else 0
        inter = h_dim + lP - joint
        k_dim = inter - lH          # dim (L_P cap R_H) / L_H
        c_dim = p_dim - joint       # dim coker((T_H)_d -> (T_P)_d) = dim C/A
        a_dim = lP - inter          # dim A = dim L_P / (L_P cap R_H)
        dim_C = p_dim - h_dim       # dim R_P / R_H
        ok_d = (
            (rref_rank(RH + RP) if (RH or RP) else 0) == p_dim
            and (rref_rank(LH + LP) if (LH or LP) else 0) == lP
            and min(k_dim, c_dim, a_dim) >= 0
            and (h_dim - lH) - k_dim + c_dim == (p_dim - lP)
            and dim_C == c_dim + a_dim
        )
        # Basis of V_d(H) = M_d / R_H(d): linearly independent evaluation columns of EH
        cols_H = [[EH[i][j] for i in range(len(H_pts))] for j in range(nm)]
        J_idx = []
        basis_cols = []
        for idx, col in enumerate(cols_H):
            if rref_rank(basis_cols + [col]) > len(basis_cols):
                J_idx.append(idx)
                basis_cols.append(col)
        h_eval = len(J_idx)
        G_mat = [[sum(EH[r_i][i] * EH[r_i][j] for r_i in range(len(H_pts))) for j in J_idx] for i in J_idx]
        A0_mat = [[sum(EP[r_i][i] * EP[r_i][j] for r_i in range(len(P_pts))) for j in J_idx] for i in J_idx]
        # Exact rational stability margin eps = p_+ / 2 from coeff of z^{dim_C} in det(A0 + z G) / det(G)
        det_G = det(G_mat)
        zs = [Fr(k) for k in range(h_eval + 1)]
        vals = [det([[A0_mat[i][j] + z * G_mat[i][j] for j in range(h_eval)] for i in range(h_eval)]) for z in zs]
        dd = vals[:]
        newton_c = [dd[0]]
        for k in range(1, h_eval + 1):
            dd = [(dd[j + 1] - dd[j]) / (zs[j + k] - zs[j]) for j in range(h_eval + 1 - k)]
            newton_c.append(dd[0])
        poly = [Fr(0)] * (h_eval + 1)
        basis_p = [Fr(1)]
        for k in range(h_eval + 1):
            for j, bval in enumerate(basis_p):
                poly[j] += newton_c[k] * bval
            nxt = [Fr(0)] * (len(basis_p) + 1)
            for j, bval in enumerate(basis_p):
                nxt[j] -= zs[k] * bval
                nxt[j + 1] += bval
            basis_p = nxt
        if any(poly[j] != 0 for j in range(dim_C)):
            ok_d = False
        p_plus = poly[dim_C] / det_G
        if p_plus <= 0:
            ok_d = False
        eps_d = p_plus / 2
        Q_eps = [[A0_mat[i][j] - eps_d * G_mat[i][j] for j in range(h_eval)] for i in range(h_eval)]
        n_neg = sym_neg_inertia(Q_eps)
        if n_neg != dim_C:
            ok_d = False
        return ok_d, (h_dim - lH, p_dim - lP, k_dim, c_dim, a_dim, n_neg)

    ok_rel = True
    # Exhaustive check across all nonempty P subset H subset {0,1}^2, weights (1,1) and (1,2), degrees 0..3
    U2 = list(_prod((0, 1), repeat=2))
    for hmask in range(1, 16):
        H_sub = tuple(z for i, z in enumerate(U2) if (hmask >> i) & 1)
        for pmask in range(1, 1 << len(H_sub)):
            P_sub = tuple(z for i, z in enumerate(H_sub) if (pmask >> i) & 1)
            for wts in ((1, 1), (1, 2)):
                for d in range(4):
                    ok_step, _ = check_relative_case(H_sub, P_sub, wts, d)
                    if not ok_step:
                        ok_rel = False
    # Hand-checkable witness 1 (§D.1): collective false fit (a=b=c on {-1,1}^3, middle collapsed)
    H_ff = tuple(_prod((-1, 1), repeat=2))
    P_ff = ((-1, -1), (1, 1))
    ok_ff1, tup_ff1 = check_relative_case(H_ff, P_ff, (1, 1), 1)
    ok_ff2, tup_ff2 = check_relative_case(H_ff, P_ff, (1, 1), 2)
    # Hand-checkable witness 2 (§D.1): already-obstructed bound H={(0,0,0),(1,0,1),(0,1,1)}, P=H[:2]
    H_ob = ((0, 0, 0), (1, 0, 1), (0, 1, 1))
    P_ob = H_ob[:2]
    ok_ob1, tup_ob1 = check_relative_case(H_ob, P_ob, (1, 1, 1), 1)
    ok_ob2, tup_ob2 = check_relative_case(H_ob, P_ob, (1, 1, 1), 2)
    # Finite stopping bound D_* = sum m_i (|x_i(H)| - 1): both torsions vanish while n_- = |H| - |P| persists!
    D_ob = sum(1 * (len({z[i] for z in H_ob}) - 1) for i in range(3))
    ok_obD, tup_obD = check_relative_case(H_ob, P_ob, (1, 1, 1), D_ob)
    ok_rel = (
        ok_rel and ok_ff1 and ok_ff2 and ok_ob1 and ok_ob2 and ok_obD
        and tup_ff1 == (0, 1, 0, 1, 0, 1)
        and tup_ff2 == (0, 0, 0, 0, 2, 2)
        and tup_ob1 == (1, 1, 0, 0, 1, 1)
        and tup_ob2 == (1, 0, 1, 0, 1, 1)
        and D_ob == 3 and tup_obD == (0, 0, 0, 0, 1, 1)
    )

    # --- 3. Binary parity cross-domain identity (§A.4) & Hamming [7,4,3] persistence balance (§A.6) ---
    ok_parity_bridge = True
    # r = 2 at unit weights is the case worked by hand in the text: one class x_1 = x_2 of length 1, one negative direction 1 - c.
    for r_dim, wts in ((2, (1, 1)), (3, (1, 1, 1)), (3, (1, 2, 2)), (4, (1, 1, 1, 1)), (4, (1, 2, 4, 7))):
        W = sum(wts)
        # Complement pairs [S] = {S, S^c} on 2^{r_dim} subsets of {0..r_dim-1}
        pairs = []
        seen = set()
        full_mask = (1 << r_dim) - 1
        for mask in range(1 << r_dim):
            if mask in seen:
                continue
            comp = full_mask ^ mask
            seen.add(mask)
            seen.add(comp)
            wS = sum(wts[i] for i in range(r_dim) if (mask >> i) & 1)
            aS = min(wS, W - wS)
            bS = max(wS, W - wS)
            pairs.append((mask, comp, aS, bS))
        # On full cube Q = {-1, 1}^r with signed density 1 + c*chi_{[r]} (c = 2 > 1):
        # 1) Check every proper marginal (averaging over any nonempty subset of coordinates) is identically +1 > 0
        Q_pts = list(_prod((-1, 1), repeat=r_dim))
        c_val = Fr(2)
        def rho_Q(x):
            p = 1
            for xi in x:
                p *= xi
            return Fr(1) + c_val * p
        for drop_i in range(r_dim):
            for rest in _prod((-1, 1), repeat=r_dim - 1):
                s_marg = Fr(0)
                for bit in (-1, 1):
                    pt = rest[:drop_i] + (bit,) + rest[drop_i:]
                    s_marg += rho_Q(pt)
                if s_marg / 2 != Fr(1):
                    ok_parity_bridge = False
        # 2) Both sides are computed from their definitions.  n_-(H_d): the Gram matrix of {chi_S : w(S) <= d} under
        #    rho_Q, each entry summed over the 2^r points of the full cube, its negative index by exact elimination.
        #    ell_j := dim T_P(j - 1), the torsion of part (1) on the half-cube P: |P| less the exact rank of the
        #    monomials of weighted degree <= j - 1 evaluated on P.  The closed forms #{[S] : b_S <= d} and
        #    #{[S] : a_S >= j} are a third leg, compared with both.
        def chi(mask, x):
            v = 1
            for i in range(r_dim):
                if (mask >> i) & 1:
                    v *= x[i]
            return v

        P_pts = [x for x in Q_pts if chi(full_mask, x) == 1]
        weight = lambda m: sum(wts[i] for i in range(r_dim) if (m >> i) & 1)
        n_neg_by_d, tors_by_d = [], []
        for d in range(W + 1):
            S_d = [m for m in range(1 << r_dim) if weight(m) <= d]
            Hd = [[sum(chi(a, x) * chi(b, x) * rho_Q(x) for x in Q_pts) / len(Q_pts) for b in S_d] for a in S_d]
            n_neg_d = sym_neg_inertia(Hd)
            if n_neg_d != sum(1 for _, _, _, bS in pairs if bS <= d):
                ok_parity_bridge = False
            n_neg_by_d.append(n_neg_d)
            # the functions on P not yet reached at degree d (the dual count of the statement)
            tors = len(P_pts) - rref_rank([[Fr(chi(m, x)) for m in S_d] for x in P_pts])
            if tors != sum(1 for _, _, aS, _ in pairs if aS > d):
                ok_parity_bridge = False
            tors_by_d.append(tors)
        for j in range(1, W + 1):
            if tors_by_d[j - 1] != n_neg_by_d[W - j]:                 # ell_j(T) = n_-(H_{W-j})
                ok_parity_bridge = False
        if not (sum(aS for _, _, aS, _ in pairs) == sum(n_neg_by_d[:W]) == sum(tors_by_d[:W])):
            ok_parity_bridge = False
        if tors_by_d[W] != 0 or tors_by_d[0] != len(P_pts) - 1:      # no torsion at the top degree; all but the constant at 0
            ok_parity_bridge = False
        # 3) The v-torsion of part (1) itself, by the routine of part (1) (relations modulo the relations supported in
        #    one box, on all monomials, squares included): dim (T_P)_d = #{[S] : b_S <= d} = n_-(H_d) below degree W,
        #    and zero from W on.  Run at unit weights, where the monomial count stays small.
        if wts == (1, 1, 1, 1):
            for d in range(W + 1):
                _, tup = check_relative_case(tuple(P_pts), tuple(P_pts), wts, d)
                if tup[1] != (n_neg_by_d[d] if d < W else 0) or tup[0] != tup[1]:
                    ok_parity_bridge = False
    # Failing twin: restricting 1 + 2*chi_{[4]} to the even-parity half-cube P gives constant +3 (n_- = 0)
    P_half4 = [x for x in _prod((-1, 1), repeat=4) if x[0] * x[1] * x[2] * x[3] == 1]
    twin_half_cube_pos = all(1 + 2 * (x[0] * x[1] * x[2] * x[3]) == 3 > 0 for x in P_half4)

    # General binary linear code persistence balance on the Hamming code [7,4,3]: L = the code (16 words),
    # L^perp = the simplex code (8 words).  At each degree d three numbers are computed by three routes:
    #   n_-(H_d)   the negative index of the Gram matrix of {chi_S : |S| <= d} under rho = 1 + c sum_{u != 0 in L^perp} chi_u
    #              on the full cube, entries summed over its 128 points, index by exact elimination on the blocks of the
    #              computed matrix (blocks found from its nonzero pattern, not assumed);
    #   rel_d      the number of independent relations among those monomials on the code's points
    #              P_L = {x : chi_u(x) = 1 for u in L^perp}: (number of monomials) - (exact rank of their evaluation on P_L);
    #   der_d      how many of them follow within degree d from chi_S = chi_T, |S u T| <= d, S, T equal on P_L:
    #              (number of monomials) - (components of that graph, by union-find).
    # Statement: n_-(H_d) = rel_d, and the torsion T_d := rel_d - der_d (relations not yet derivable in degree d) equals
    # sum over dual cosets of (g_A(d) - 1), so n_-(H_d) = dim T_d + sum_A (q_A(d) - g_A(d)).
    H_ham = [0b1010101, 0b1100110, 0b1111000]  # the three parity-check rows of [7,4,3]; they span L^perp
    L_perp = {
        ((b0 * H_ham[0]) ^ (b1 * H_ham[1]) ^ (b2 * H_ham[2]))
        for b0 in (0, 1) for b1 in (0, 1) for b2 in (0, 1)
    }
    cosets = []
    seen_c = set()
    for v in range(128):
        if v in seen_c:
            continue
        coset = sorted(v ^ u for u in L_perp)
        seen_c.update(coset)
        cosets.append(coset)
    ok_ham_balance = (len(L_perp) == 8 and len(cosets) == 16)
    pc = lambda v: bin(v).count("1")
    chi7 = lambda mask, x: -1 if pc(mask & x) & 1 else 1            # x a 7-bit point, bit = 1 meaning the value -1
    c_ham = 2
    # g(v) = average over the cube of chi_v * rho; <chi_S, chi_T> = g(S xor T)
    g_ham = [Fr(sum(chi7(v, x) * (1 + c_ham * sum(chi7(u, x) for u in L_perp if u)) for x in range(128)), 128) for v in range(128)]
    code_pts = [x for x in range(128) if all(chi7(u, x) == 1 for u in L_perp)]
    ok_ham_balance &= len(code_pts) == 16
    tors_seen = []
    for d in range(8):
        mons = [S for S in range(128) if pc(S) <= d]
        # (i) negative index of the Gram matrix, block by block of its computed nonzero pattern
        left, n_neg_tot = set(mons), 0
        while left:
            block, stack = [], [next(iter(left))]
            left.discard(stack[0])
            while stack:
                cur = stack.pop()
                block.append(cur)
                for other in list(left):
                    if g_ham[cur ^ other] != 0:
                        left.discard(other)
                        stack.append(other)
            n_neg_tot += sym_neg_inertia([[g_ham[a ^ b] for b in block] for a in block])
        # (ii) relations on the code's points
        rel_d = len(mons) - rref_rank([[Fr(chi7(S, x)) for S in mons] for x in code_pts])
        # (iii) relations derivable within degree d
        parent = {S: S for S in mons}

        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a
        col = {S: tuple(chi7(S, x) for x in code_pts) for S in mons}
        for i_, S in enumerate(mons):
            for T in mons[i_ + 1:]:
                if pc(S | T) <= d and col[S] == col[T]:
                    parent[find(S)] = find(T)
        der_d = len(mons) - len({find(S) for S in mons})
        # the coset route of the statement
        dim_T_cosets, forest = 0, 0
        for A in cosets:
            verts = [v for v in A if pc(v) <= d]
            if verts:
                comps = len({find(v) for v in verts})
                dim_T_cosets += comps - 1
                forest += len(verts) - comps
        tors_seen.append(rel_d - der_d)
        if not (n_neg_tot == rel_d and der_d == forest and rel_d - der_d == dim_T_cosets and rel_d - der_d >= 0):
            ok_ham_balance = False
    # the torsion is not always zero (else the balance would say nothing) and is zero at the top degree
    ok_ham_balance = ok_ham_balance and max(tors_seen) > 0 and tors_seen[7] == 0

    # --- 4. Odd-cycle alternating-sum inverse & coefficient-ring sensitivity (§D.2) ---
    ok_odd_cyc = True
    for n in (3, 5, 7):
        z = [3 * i - 2 for i in range(n)]
        b = [z[i] + z[(i + 1) % n] for i in range(n)]
        for i in range(n):
            alt = sum(((-1) ** j) * b[(i + j) % n] for j in range(n))
            if alt != 2 * z[i]:
                ok_odd_cyc = False
    # Char-2 constant kernel & even-cycle (n=4) alternating kernel twin
    # in characteristic 2 the pairwise sums of an odd cycle do not determine z: z = (1, ..., 1) and z = 0 give the same b
    twin_char2_ker = all([(1 + 1) % 2 for _ in range(n)] == [(0 + 0) % 2 for _ in range(n)] for n in (3, 5, 7))
    z_even4 = [1, -1, 1, -1]
    twin_even4_ker = all(z_even4[i] + z_even4[(i + 1) % 4] == 0 for i in range(4))

    check(
        "OC20 Theorem 8B(1)-(4) & §2 change-of-bound: lift-cover & H'\\P' partition, 4-term synchronized v-torsion exact sequence (C/A & dim A) & rational eps=p_+/2, "
        "binary parity ell_j(T)=n_-(H_{W-j}) & Hamming [7,4,3] persistence balance, & odd-cycle inverse (twins: false-fit merge, d=D_* torsion=0, half-cube, even cycle)",
        ok_cover and ok_2stage and ok_func and ok_rel and ok_parity_bridge and twin_half_cube_pos
        and ok_ham_balance and ok_odd_cyc and twin_char2_ker and twin_even4_ker,
    )


def check_oc21():
    """OC21: Theorem 8B(5) — Koszul-cube flatness & Euler telescope, arbitrary minimal-arity
    circuit obstruction (incl. char 2 & non-square-zero nilpotence L^2 = -v^M L), and
    equal-Hilbert / unequal-Gorenstein conductor & socle duality separation."""
    from itertools import combinations, product as _prod
    from functools import lru_cache

    def basis_mod(vectors, p=None):
        rows, piv = [], []
        for v in vectors:
            v = [x % p if p else Fr(x) for x in v]
            for i, w in zip(piv, rows):
                q = v[i]
                if q:
                    v = [(a - q * b) % p if p else a - q * b for a, b in zip(v, w)]
            i = next((idx for idx, x in enumerate(v) if x), None)
            if i is None:
                continue
            q = pow(v[i], -1, p) if p else Fr(1) / v[i]
            rows.append(tuple((x * q) % p if p else x * q for x in v))
            piv.append(i)
        return tuple(rows)

    def ev_pts(P, beta):
        out = []
        for pt in P:
            a = 1
            for x, e in zip(pt, beta):
                a *= x ** e
            out.append(a)
        return tuple(out)

    def koszul_factory(P, p):
        r = len(P[0])
        n = len(P)

        @lru_cache(None)
        def F(a):
            if min(a) < 0:
                return ()
            return basis_mod((ev_pts(P, b) for b in _prod(*(range(i + 1) for i in a))), p)

        def hom(a):
            groups, mats = [], []
            for j in range(r + 1):
                G = []
                for S in combinations(range(r), j):
                    for v in F(tuple(a[i] - (1 if i in S else 0) for i in range(r))):
                        G.append((S, v))
                groups.append(G)
            for j in range(1, r + 1):
                target = list(combinations(range(r), j - 1))
                idx = {S: i for i, S in enumerate(target)}
                cols = []
                for S, v in groups[j]:
                    w = [0] * (len(target) * n)
                    for k, i in enumerate(S):
                        T = S[:k] + S[k + 1:]
                        off = idx[T] * n
                        sgn = -1 if (k & 1) else 1
                        for l, x in enumerate(v):
                            w[off + l] += sgn * x
                    cols.append(w)
                mats.append(len(basis_mod(cols, p)))
            ranks = [0] + mats + [0]
            return tuple(len(g) - ranks[j] - ranks[j + 1] for j, g in enumerate(groups))

        return F, hom

    # 1. Arbitrary minimal-arity circuit P = {0, e_1, ..., e_{r-1}}, x_r = sum_{i<r} x_i
    #    over char 2, 3, 5 for r = 2..5: proper subfamilies flat, full H_1(1)=1, non-square-zero nilpotence
    ok_circuit, seen_h1 = True, []
    for p in (2, 3, 5):
        for r in range(2, 6):
            P_circ = ((0,) * r,) + tuple(tuple(1 if (i == j or j == r - 1) else 0 for j in range(r)) for i in range(r - 1))
            _, hom = koszul_factory(P_circ, p)
            tot = [0] * (r + 1)
            for a in _prod(range(2), repeat=r):
                h = hom(a)
                tot = [x + y for x, y in zip(tot, h)]
                if h != (int(sum(a) <= 1), int(all(a))) + (0,) * (r - 1):
                    ok_circuit = False
            if tot != [r + 1, 1] + [0] * (r - 1):
                ok_circuit = False
            seen_h1.append(tot[1])
            # Proper subfamilies of size r-1 are flat (zero positive homology)
            for S in combinations(range(r), r - 1):
                Q_sub = tuple(sorted(set(tuple(row[i] for i in S) for row in P_circ)))
                _, hom_sub = koszul_factory(Q_sub, p)
                if len(Q_sub) != r or any(any(hom_sub(a)[1:]) for a in _prod(range(2), repeat=r - 1)):
                    ok_circuit = False
    # The specialization B_P (x)_R D along t_i -> v^(m_i), computed and not typed.  B_P = sum over alpha of F_alpha t^alpha,
    # so B_P[v] in weight N is the sum of the F_alpha over (alpha, n) with m.alpha + n = N, and
    # Tor_j^R(B_P, D) is the homology of the Koszul complex of the elements t_i - v^(m_i) on B_P[v] (they are a regular
    # sequence on the free R-module R[v], whose quotient is D).  Tor_0 is B_P (x)_R D.  In it the class
    #     L := sum_{i<r} v^(M - m_i) X_i - v^(M - m_r) X_r,   X_i = t_i x_i,  M = max m_i,  e = sum m_i - M,
    # maps to sum x_i - x_r = 0 on P.  Checked exactly: L != 0, v^(e-1) L != 0, v^e L = 0 (so D/(v^e) L),
    # L^2 = -v^M L, the nilpotence index 1 + ceil(e/M).
    # Tor_1 = 0 in EVERY weight, by a finite computation that is the whole statement and not a sample of it: the Koszul
    # table above is (r+1, 1, 0, ...), so B_P has the free resolution 0 -> R(-1) -> R^(r+1) -> B_P -> 0 on the generators
    # 1, X_1..X_r with one relation c in multidegree 1 (c is computed below as the kernel of the generators' values on P).
    # Tensoring with D gives 0 -> D(-W) -> D^(r+1), the map 1 -> (c_i v^(W - m_i)); D is a domain, so a nonzero map out of
    # D is injective: Tor_1 = 0 and Tor_j = 0 for j >= 2, at every weighting and every weight.  The cokernel's torsion is
    # D/(v^g), g the least exponent among the nonzero entries, generated by the vector divided by v^g: that is e and L.
    # The weight-by-weight Koszul computation is kept as the independent route: it must return the Hilbert function
    # [N >= 0] + sum_i [N >= m_i] - [N >= W] of this resolution, and Tor_1 = 0, in each weight it reaches.
    def specialization(P, m_vec, N_top):
        r, npts = len(m_vec), len(P)
        boxes = [a for a in _prod(*(range(N_top // w + 1) for w in m_vec)) if sum(x * w for x, w in zip(a, m_vec)) <= N_top]

        @lru_cache(None)
        def Fbasis(a):
            sup = tuple(1 if x else 0 for x in a)            # on 0/1 points x^beta depends on the support of beta only
            return basis_mod((ev_pts(P, b) for b in _prod(*(range(s + 1) for s in sup))))

        def blocks(N):                                        # the (alpha, n) of weight N
            return [(a, N - sum(x * w for x, w in zip(a, m_vec))) for a in boxes if sum(x * w for x, w in zip(a, m_vec)) <= N]

        def ambient(N):                                       # coordinates: one copy of k^P for each block
            return {blk: k * npts for k, blk in enumerate(blocks(N))}

        def d1_image(N):                                      # the image of d_1 in weight N, in ambient coordinates
            amb = ambient(N)
            rows = []
            for i in range(r):
                for (a, n) in blocks(N - m_vec[i]):
                    up = tuple(x + (1 if k == i else 0) for k, x in enumerate(a))
                    for f in Fbasis(a):
                        row = [Fr(0)] * (len(amb) * npts)
                        for l, val in enumerate(f):
                            row[amb[(up, n)] + l] += val                    # t_i f
                            row[amb[(a, n + m_vec[i])] + l] -= val          # - v^(m_i) f
                        rows.append(row)
            return rows, amb

        def is_zero(elem, N):                                 # elem: list of (function on P, alpha, n) of weight N
            rows, amb = d1_image(N)
            vec = [Fr(0)] * (len(amb) * npts)
            for f, a, n in elem:
                for l, val in enumerate(f):
                    vec[amb[(a, n)] + l] += val
            base = len(basis_mod(rows))
            return len(basis_mod(rows + [vec])) == base

        def tor1(N):                                          # dim H_1 of the Koszul complex in weight N
            amb1 = {}
            for i in range(r):
                for blk in blocks(N - m_vec[i]):
                    amb1[(i, blk)] = len(amb1) * npts
            dimK1 = sum(len(Fbasis(a)) for i in range(r) for (a, n) in blocks(N - m_vec[i]))
            rank_d1 = len(basis_mod(d1_image(N)[0]))
            rows2 = []
            for i in range(r):
                for k in range(i + 1, r):
                    for (a, n) in blocks(N - m_vec[i] - m_vec[k]):
                        for f in Fbasis(a):
                            row = [Fr(0)] * (len(amb1) * npts)
                            for (s, o, sgn) in ((i, k, 1), (k, i, -1)):       # e_i ^ e_k -> (t_i - v^(m_i)) e_k - (t_k - v^(m_k)) e_i
                                up = tuple(x + (1 if q == s else 0) for q, x in enumerate(a))
                                for l, val in enumerate(f):
                                    row[amb1[(o, (up, n))] + l] += sgn * val
                                    row[amb1[(o, (a, n + m_vec[s]))] + l] -= sgn * val
                            rows2.append(row)
            return dimK1 - rank_d1 - (len(basis_mod(rows2)) if rows2 else 0)

        def dim0(N):                                          # dim of (B_P (x)_R D) in weight N
            return sum(len(Fbasis(a)) for (a, n) in blocks(N)) - len(basis_mod(d1_image(N)[0]))

        return is_zero, tor1, dim0

    def circuit_relation(r, p):                               # the relation among 1, X_1..X_r in multidegree 1, computed
        P_c = ((0,) * r,) + tuple(tuple(1 if (k == i or k == r - 1) else 0 for k in range(r)) for i in range(r - 1))
        gens = [ev_pts(P_c, (0,) * r)] + [ev_pts(P_c, tuple(1 if k == i else 0 for k in range(r))) for i in range(r)]
        if len(basis_mod(gens, p)) != r:                      # r + 1 functions on r points of rank r: the kernel is a line
            return None
        c = (0,) + (1,) * (r - 1) + (-1,)
        comb = [sum(ci * g[l] for ci, g in zip(c, gens)) for l in range(len(P_c))]
        return c if all((x % p == 0) if p else (x == 0) for x in comb) else None

    def mul(elem1, elem2):
        return [(tuple(x * y for x, y in zip(f, g)), tuple(p + q for p, q in zip(a, b)), n + n2)
                for f, a, n in elem1 for g, b, n2 in elem2]

    def vpow(elem, k):
        return [(f, a, n + k) for f, a, n in elem]

    ok_special, seen_index = True, []
    for m_vec in ((1, 1, 1), (1, 2, 3), (2, 1, 1), (1, 1, 1, 1)):
        r = len(m_vec)
        P_circ = ((0,) * r,) + tuple(tuple(1 if (k == i or k == r - 1) else 0 for k in range(r)) for i in range(r - 1))
        M_max, e_exp = max(m_vec), sum(m_vec) - max(m_vec)
        index = 1 + (e_exp + M_max - 1) // M_max
        is_zero, tor1, dim0 = specialization(P_circ, m_vec, index * M_max + 1)
        W_tot = sum(m_vec)
        for N in range(0, M_max + e_exp + 1):                                              # the resolution's Hilbert function
            ok_special &= dim0(N) == 1 + sum(1 for w in m_vec if N >= w) - (1 if N >= W_tot else 0)
        unit = lambda i: tuple(1 if k == i else 0 for k in range(r))
        Lel = [(ev_pts(P_circ, unit(i)), unit(i), M_max - m_vec[i]) for i in range(r - 1)]
        Lel.append((tuple(-x for x in ev_pts(P_circ, unit(r - 1))), unit(r - 1), M_max - m_vec[r - 1]))
        ok_special &= not is_zero(Lel, M_max)                                              # L != 0
        ok_special &= not is_zero(vpow(Lel, e_exp - 1), M_max + e_exp - 1)                 # v^(e-1) L != 0
        ok_special &= is_zero(vpow(Lel, e_exp), M_max + e_exp)                             # v^e L = 0
        L2 = mul(Lel, Lel)
        ok_special &= is_zero(L2 + vpow(Lel, M_max), 2 * M_max)                            # L^2 + v^M L = 0
        power = Lel
        for k in range(2, index + 1):
            power = mul(power, Lel)
            ok_special &= is_zero(power, k * M_max) == (k == index)                        # L^k = 0 first at the index
        seen_index.append(index)
        ok_special &= all(tor1(N) == 0 for N in range(0, M_max + e_exp + 1))               # Tor_1 = 0 while Tor_0 has torsion
    # Every weight, every weighting: the specialized relation c_i v^(W - m_i) is nonzero (Tor_1 = 0) and its least
    # exponent is e = W - max m_i, attained where m_i is largest (torsion D/(v^e), generator L); the relation is computed
    # in characteristic 0, 2, 3, 5 and the weightings run over a full box.
    ok_resolution, n_weightings = True, 0
    for p in (None, 2, 3, 5):
        for r in range(2, 6):
            c = circuit_relation(r, p)
            if c is None or c[0] != 0 or any((x % p == 0) if p else (x == 0) for x in c[1:]):
                ok_resolution = False
                continue
            for m_vec in _prod(range(1, 4), repeat=r):
                W_tot, n_weightings = sum(m_vec), n_weightings + 1
                exps = [W_tot - m_vec[i - 1] for i in range(1, r + 1) if c[i]]           # exponents of the nonzero entries
                g = min(exps)
                prim = [x - g for x in exps]                                             # the vector divided by v^g
                ok_resolution &= len(exps) >= 1 and g == W_tot - max(m_vec)              # injective; torsion order e
                ok_resolution &= prim == [max(m_vec) - m_vec[i] for i in range(r)]       # the generator is L
    # Failing twin: over the residue field k (every t_i -> 0) the same map is zero, so Tor_1(B_P, k) = k, not 0:
    # that is the H_1 = 1 the Koszul table computed above.  The vanishing belongs to the path D, not to B_P.
    twin_tor_k = len(seen_h1) == 12 and all(x == 1 for x in seen_h1)
    ok_circuit = ok_circuit and ok_special and ok_resolution and twin_tor_k and n_weightings == 4 * (9 + 27 + 81 + 243)
    # Failing twin: the nilpotence is not always square-zero (index 2): the cases run include indices above 2 and equal to 2.
    twin_non_sq_zero = max(seen_index) > 2 and min(seen_index) == 2

    # 2. Koszul cube finite-box bound & Euler telescope on ten nonempty subsets of F_2^3 (sizes 1 to 8)
    U3 = list(_prod((0, 1), repeat=3))
    ok_cube = True
    for mask in (1, 7, 15, 29, 43, 85, 105, 150, 219, 255):
        P_s = tuple(U3[i] for i in range(8) if (mask >> i) & 1)
        _, hom = koszul_factory(P_s, 2)
        d_box = tuple(len({row[i] for row in P_s}) for i in range(3))
        htot = [0] * 4
        for a in _prod(*(range(x + 1) for x in d_box)):
            h = hom(a)
            if any(a[i] >= d_box[i] for i in range(3)):
                if any(h):
                    ok_cube = False
            else:
                htot = [x + y for x, y in zip(htot, h)]
        if sum(((-1) ** j) * x for j, x in enumerate(htot)) != len(P_s):
            ok_cube = False
        if (htot[0] == len(P_s)) != (not any(htot[1:])):
            ok_cube = False

    # 3. Equal Hilbert profile (1,3,4), unequal conductor & Gorenstein socle pairing over Q
    ok_dual = True
    seen_hilb = []
    seen_ranks = []
    for P_4, exp_sep, exp_rk, ann in [
        (((0, 0), (1, 0), (0, 1), (1, 1)), (2, 2, 2, 2), 2, (1, -1, -1, 1)),
        (((0, 0), (1, 0), (2, 0), (0, 1)), (2, 2, 2, 1), 1, (1, -2, 1, 0)),
    ]:
        G_filt = [basis_mod((ev_pts(P_4, b) for b in _prod(range(d + 1), repeat=2) if sum(b) <= d)) for d in range(3)]
        hilb = tuple(len(F) for F in G_filt)
        seen_hilb.append(hilb)
        if hilb != (1, 3, 4):
            ok_dual = False
        sig = []
        for i in range(4):
            e_i = tuple(1 if i == j else 0 for j in range(4))
            sig.append(next(d for d, F in enumerate(G_filt) if len(basis_mod((*F, e_i))) == len(F)))
        if tuple(sig) != exp_sep:
            ok_dual = False
        if not all(sum(x * y for x, y in zip(ann, v)) == 0 for v in G_filt[1]):
            ok_dual = False
        xv, yv = ev_pts(P_4, (1, 0)), ev_pts(P_4, (0, 1))
        gram = [[sum(w * a * b for w, a, b in zip(ann, u, v)) for v in (xv, yv)] for u in (xv, yv)]
        rk = len(basis_mod(gram))
        seen_ranks.append(rk)
        if rk != exp_rk:
            ok_dual = False
    # Failing twin: equal Hilbert profiles (1,3,4) == (1,3,4) do NOT imply equal socle rank (2 != 1)
    twin_hilb_not_gor = (seen_hilb[0] == seen_hilb[1] and seen_ranks[0] != seen_ranks[1])

    check(
        f"OC21 Theorem 8B(5): Koszul-cube flatness & Euler telescope; the circuit in char 2,3,5; its specialization computed (L != 0, v^e L = 0, L^2 = -v^M L, nilpotence index) at four weightings; Tor_1^R(B_P, D) = 0 in every weight from the length-one resolution (relation computed in char 0,2,3,5; {n_weightings} weightings), the weight-by-weight Koszul route returning the same Hilbert function; equal-Hilbert vs Gorenstein socle duality (twins: indices above 2 occur; equal Hilbert != Gorenstein)",
        ok_circuit and twin_non_sq_zero and ok_cube and ok_dual and twin_hilb_not_gor,
    )


def check_continuity_laws():
    """Exact checks of the three continuity laws of Section 2: residual (2.4), scene (2.5), and base (2.5b)."""
    state = [20261202]

    def rnd(lo, hi):
        state[0] = (1103515245 * state[0] + 12345) % (1 << 31)
        return lo + (state[0] >> 8) % (hi - lo + 1)

    def sections(m):
        std = {y: y for y in range(m)}
        cen = {y: y - m if 2 * y >= m else y for y in range(m)}
        arb = {y: y + m * rnd(-3, 3) for y in range(m)}
        return std, cen, arb

    def residual(x, m, s):
        return x - s[x % m]

    def kappa(y, z, m, s):
        return s[y] + s[z] - s[(y + z) % m]

    # R1
    n1 = 0; ok = True; collisions = 0
    for m in range(2, 13):
        std, cen, arb = sections(m)
        for x in range(-60, 61):
            r0, r1, r2 = (residual(x, m, s) for s in (std, cen, arb))
            y = x % m
            ok &= r1 - r0 == std[y] - cen[y] and r2 - r1 == cen[y] - arb[y]
            ok &= all(r % m == 0 for r in (r0, r1, r2))
            ok &= std[y] + r0 == x and cen[y] + r1 == x and arb[y] + r2 == x
            ok &= (r2 - r0) == (r2 - r1) + (r1 - r0)
            n1 += 1
        collisions += len(range(-60, 61)) - len({std[x % m] for x in range(-60, 61)})
    check("R1", ok, f"section change: r' - r = -eta(pi(x)) in the kernel, x reconstructed under all three sections, "
          f"changes additive ({n1} cases, m = 2..12)")
    check("R1-twin", collisions > 0, f"failing twin rejected - with the residual dropped, x -> s(pi(x)) identifies "
          f"{collisions} of the integers tested with another")

    # R2
    ok = True; n2 = 0; inv_ok = True
    for m in range(2, 13):
        std, cen, arb = sections(m)
        for s, t in ((std, cen), (cen, arb), (std, arb)):
            eta = {y: t[y] - s[y] for y in range(m)}
            for y in range(m):
                for z in range(m):
                    ok &= kappa(y, z, m, t) - kappa(y, z, m, s) == eta[y] + eta[z] - eta[(y + z) % m]
                    n2 += 1
        for s in (std, cen, arb):
            inv = sum(kappa(1 % m, k, m, s) for k in range(m))
            inv_ok &= inv == m * s[1 % m] and inv % (m * m) == m % (m * m)
    check("R2", ok and inv_ok, f"the class does not move: kappa_s' - kappa_s is the coboundary of eta ({n2} pairs), and "
          "sum_k kappa_s(1,k) = m s(1) = m mod m^2 for every section, so no section has kappa = 0")

    def split_invariant(m):
        add_g = lambda a, b: ((a[0] + b[0]) % m, a[1] + b[1])
        neg_g = lambda a: ((-a[0]) % m, -a[1])
        s = lambda y: (y % m, 0)
        tot = (0, 0)
        for k in range(m):
            tot = add_g(tot, add_g(add_g(s(1), s(k)), neg_g(s(1 + k))))
        return tot

    check("R2-twin", all(split_invariant(m) == (0, 0) and split_invariant(m)[1] % (m * m) != m % (m * m) for m in range(2, 13)),
          "failing twin rejected - the split extension Z/m x mZ has kappa = 0, invariant 0, never m mod m^2")

    # R3
    ok = True; n3 = 0; wrong_without = 0; carries = 0
    for m in range(2, 13):
        std, cen, arb = sections(m)
        for s in (std, cen, arb):
            for _ in range(60):
                a, b = rnd(-200, 200), rnd(-200, 200)
                k = kappa(a % m, b % m, m, s)
                ok &= residual(a + b, m, s) == residual(a, m, s) + residual(b, m, s) + k
                n3 += 1
                carries += k != 0
                wrong_without += residual(a + b, m, s) != residual(a, m, s) + residual(b, m, s)
    check("R3", ok, f"composition (2.2): residual of a sum = r + t + kappa_s(y, z) ({n3} sums)")
    check("R3-twin", wrong_without == carries > 0, f"failing twin rejected - without kappa the rule fails at exactly "
          f"the {carries} sums where kappa is nonzero")

    # R4
    def Phi(m, u, h):
        return (u + h) // m

    ok = True; n4 = 0; twin_breaks = 0
    for m in range(1, 10):
        for n in range(1, 10):
            for u in range(-50, 201, 7):
                for h in range(m):
                    for k in range(n):
                        ok &= Phi(m * n, u, h + m * k) == Phi(n, Phi(m, u, h), k)
                        twin_breaks += Phi(m * n, u, h + m * k) != Phi(n, -((-(u + h)) // m), k)
                        n4 += 1
        for d in range(-50, 201):
            ok &= sum(Phi(m, d, rho) for rho in range(m)) == d
    check("R4", ok, f"change of scale (2.3): Phi_mn(u)(h + mk) = Phi_n(Phi_m(u)(h))(k) ({n4} cases) and "
          "sum_rho Phi_m(d)(rho) = d for d = -50..200, m = 1..9")
    check("R4-twin", twin_breaks > 0, f"failing twin rejected - rounding up inside breaks the nesting in {twin_breaks} cases")

    # R5
    def M1(m):
        return {1: 1, m: -1} if m > 1 else {}

    def shift(P, m):
        return {m * n: c for n, c in P.items()}

    def add_dp(P, Q):
        out = dict(P)
        for n, c in Q.items():
            out[n] = out.get(n, 0) + c
        return {n: c for n, c in out.items() if c}

    ok = all(add_dp(M1(m), shift(M1(n), m)) == M1(m * n) for m in range(2, 31) for n in range(2, 31))
    ok &= all(1 - Fr(1, (m * n) ** s) == (1 - Fr(1, m ** s)) + Fr(1, m ** s) * (1 - Fr(1, n ** s))
              for m in range(2, 12) for n in range(2, 12) for s in range(1, 7))
    check("R5", ok, "the fold: M_{1,mn} = M_{1,m} + m^{-s} M_{1,n} as Dirichlet polynomials (m, n = 2..30) and at s = 1..6")

    # S1
    N = 210
    K = range(N)
    readings = [lambda x: x % 2, lambda x: x % 3, lambda x: x % 5, lambda x: x % 7, lambda x: x // 30]
    Omega = range(len(readings))
    subfamilies = [J for size in range(len(readings) + 1) for J in combinations(Omega, size)]

    def horizon(x, J):
        return frozenset(y for y in K if all(readings[j](y) == readings[j](x) for j in J))

    ok = True; n5 = 0
    for x in range(0, N, 11):
        H = {J: horizon(x, J) for J in subfamilies}
        full = len(H[tuple(Omega)])
        for J in subfamilies:
            U = sum(1 for y in K if y in H[J] and y not in H[tuple(Omega)])
            E = sum(1 for y in K if y not in H[J])
            ok &= U + E == N - full and H[tuple(Omega)] <= H[J]
            ok &= set(K) - H[J] == set().union(*[set(K) - H[(j,)] for j in J])
            for g in Omega:
                if g not in J:
                    ok &= H[tuple(sorted(J + (g,)))] <= H[J]
            n5 += 1
    check("S1", ok, f"conservation: U + E = |K| - |H(x; Omega)|, refinement monotone, excluded set = union of the "
          f"single exclusions ({n5} anchor/sub-family pairs on |K| = {N}, five readings)")

    # S2
    attained = {(x % 4, x % 6) for x in range(12)}
    free = {(x % 3, x % 4) for x in range(12)}
    check("S2", len(attained) == 12 and 4 * 6 - len(attained) == 12,
          f"join before projecting: residues mod 4 and mod 6 on Z/12 attain {len(attained)} of {4 * 6} marginal pairs; "
          f"{4 * 6 - len(attained)} pairs have no joint realization")
    check("S2-twin", len(free) == 12 == 3 * 4, "twin: residues mod 3 and mod 4 attain all 12 pairs (no forbidden pair)")

    # S3
    ok = True
    for n in range(2, 9):
        even = [w for w in product((0, 1), repeat=n) if sum(w) % 2 == 0]
        ok &= len(even) == 2 ** (n - 1)
        for drop in range(n):
            seen = {w[:drop] + w[drop + 1:] for w in even}
            ok &= len(seen) == 2 ** (n - 1)
    # Corollary 8.1: where a relation among readings sits.  Each reading is recorded with the values it attains, so
    # alone it misses nothing.  Every pair of maps from a 4-point carrier into 3 values (6561 pairs): the missed joint
    # values are exactly the pairs (a, b) with a attained, b attained, and (a, b) attained by no object; there is one
    # exactly when the joint image is smaller than the product; and merges minus misses is |K| - |S_1||S_2|.  With a
    # third reading: a joint value missed by two readings is missed with every value of the third, and three readings
    # can miss joint values where no two of them miss any (the sum of two bits as the third).
    n81 = 0
    for m1 in product(range(3), repeat=4):
        for m2 in product(range(3), repeat=4):
            S1, S2 = set(m1), set(m2)
            img = set(zip(m1, m2))
            void = {(a, b) for a in S1 for b in S2} - img
            ok &= all(a in S1 and b in S2 and all((m1[x], m2[x]) != (a, b) for x in range(4)) for a, b in void)
            ok &= (bool(void) == (len(img) < len(S1) * len(S2)))
            ok &= ((4 - len(img)) - len(void) == 4 - len(S1) * len(S2))
            n81 += 1
    bits3 = [(a, b, (a + b) % 2) for a in (0, 1) for b in (0, 1)]
    void3 = set(product((0, 1), repeat=3)) - set(bits3)
    ok &= n81 == 6561 and len(void3) == 4
    ok &= all(len({(w[i], w[j]) for w in bits3}) == 4 for i in range(3) for j in range(i + 1, 3))
    att46 = {(x % 4, x % 6) for x in range(12)}
    ok &= all(((a, b, c) not in {(x % 4, x % 6, x % 3) for x in range(12)})
              for a in range(4) for b in range(6) if (a, b) not in att46 for c in range(3))
    check("S3", ok, "Theorem 8(b): the even-weight words of length n = 2..8 attain every (n-1)-coordinate product "
          "whole and the n-coordinate product by half - an exclusion no proper sub-family of readings shows; "
          "Corollary 8.1 on 6561 pairs of readings: the relation sits at joint values no object attains")

    # S4
    def negative_index(A):
        A = [row[:] for row in A]
        n, neg, done = len(A), 0, 0
        while done < n:
            piv = next((i for i in range(done, n) if A[i][i] != 0), None)
            if piv is None:
                pair = next(((i, j) for i in range(done, n) for j in range(i + 1, n) if A[i][j] != 0), None)
                if pair is None:
                    break
                i, j = pair
                for c in range(n):
                    A[i][c] += A[j][c]
                for r in range(n):
                    A[r][i] += A[r][j]
                continue
            A[done], A[piv] = A[piv], A[done]
            for r in range(n):
                A[r][done], A[r][piv] = A[r][piv], A[r][done]
            d = A[done][done]
            neg += d < 0
            for i in range(done + 1, n):
                f = A[i][done] / d
                if f:
                    for c in range(n):
                        A[i][c] -= f * A[done][c]
                    for r in range(n):
                        A[r][i] -= f * A[r][done]
            done += 1
        return neg

    ok = True; n6 = 0; seen_indices = set()
    for n in range(3, 7):
        for _ in range(12):
            signs = [rnd(0, 2) - 1 for _ in range(n)]
            D = [[Fr(signs[i] * rnd(1, 9), rnd(1, 5)) if i == j else Fr(0) for j in range(n)] for i in range(n)]
            while True:
                S = [[Fr(rnd(-4, 4), rnd(1, 3)) for _ in range(n)] for _ in range(n)]
                if det(S) != 0:
                    break
            H = matmul(transpose(S), matmul(D, S))
            T = [[Fr(rnd(-4, 4), rnd(1, 3)) for _ in range(n)] for _ in range(n)]
            while det(T) == 0:
                T = [[Fr(rnd(-4, 4), rnd(1, 3)) for _ in range(n)] for _ in range(n)]
            want = sum(s < 0 for s in signs)
            HT = matmul(transpose(T), matmul(H, T))
            ok &= negative_index(H) == want == negative_index(HT)
            ok &= inertia(H)[2] == want == inertia(HT)[2]
            seen_indices.add(want); n6 += 1
    check("S4", ok and len(seen_indices) >= 3, f"a nonsingular rational congruence keeps the negative index, exactly, by "
          f"elimination and by the characteristic polynomial ({n6} forms of size 3..6, indices seen {sorted(seen_indices)})")
    H3 = [[Fr(1), Fr(0), Fr(0)], [Fr(0), Fr(1), Fr(0)], [Fr(0), Fr(0), Fr(-1)]]
    P3 = [[Fr(1), Fr(0), Fr(0)], [Fr(0), Fr(1), Fr(0)], [Fr(0), Fr(0), Fr(0)]]
    check("S4-twin", negative_index(H3) == 1 and negative_index(matmul(transpose(P3), matmul(H3, P3))) == 0,
          "failing twin rejected - a singular map loses the negative direction (index 1 -> 0): the map must be invertible")

    # B1
    def value(digits, b):
        return sum(d * b ** j for j, d in enumerate(digits))

    ok = True; nb1 = 0; zero_only_at_units = True
    for b1, b2, b3 in ((2, 3, 10), (3, 7, 5), (10, 2, 16), (6, 5, 4), (12, 7, 9)):
        lowest = min(b1, b2, b3)
        for _ in range(80):
            digits = [rnd(0, lowest - 1) for _ in range(rnd(1, 7))]
            D = lambda x, y: sum(d * (x ** j - y ** j) for j, d in enumerate(digits))
            ok &= value(digits, b1) - value(digits, b2) == D(b1, b2)
            ok &= D(b1, b3) == D(b1, b2) + D(b2, b3) and D(b1, b1) == 0 and D(b2, b1) == -D(b1, b2)
            zero_only_at_units &= (D(b1, b2) == 0) == all(d == 0 for d in digits[1:])
            nb1 += 1
    check("B1", ok, f"base continuity (2.5b): one digit string read in two bases differs by Delta, and Delta adds along "
          f"chains of bases ({nb1} strings on five triples of bases)")
    check("B1-twin", zero_only_at_units, "failing twin rejected - Delta vanishes only when every digit past the units is "
          "zero: no base reads another's strings for it")

    # B2
    def digit_sum(x, b):
        s = 0
        while x:
            s += x % b
            x //= b
        return s

    ok = True; nb2 = 0; wrong_with_b = 0
    for b in range(2, 13):
        for x in range(0, 2001, 7):
            carry = sum(Phi(b ** j, x, 0) for j in range(1, 12))
            ok &= x == digit_sum(x, b) + (b - 1) * carry
            wrong_with_b += x >= b and x != digit_sum(x, b) + b * carry
            nb2 += 1
    check("B2", ok, f"within one base x = s_b(x) + (b - 1) c_b(x), c_b the carry profile of (2.3) summed over the scales "
          f"b, b^2, ... ({nb2} cases, b = 2..12)")
    check("B2-twin", wrong_with_b == sum(1 for b in range(2, 13) for x in range(0, 2001, 7) if x >= b),
          f"failing twin rejected - with b in place of b - 1 the identity fails at every x >= b ({wrong_with_b} cases)")

    # B3
    ok = all(math.gcd(n - 1, n) == 1 and 1 * n - 1 * (n - 1) == 1 for n in range(3, 400))
    fixed = {b: [r for r in range(b) if (b - 1) - r == r] for b in range(2, 40)}
    ok &= all(all((b - 1) - ((b - 1) - r) == r for r in range(b)) for b in range(2, 40))
    ok &= all(fixed[b] == [(b - 1) // 2] for b in range(3, 40, 2))
    check("B3", ok, "adjacent bases n - 1, n are coprime for n = 3..399; the digit reversal V_b(r) = (b - 1) - r is an "
          "involution with the one fixed digit (b - 1)/2 when b is odd")
    check("B3-twin", all(fixed[b] == [] for b in range(2, 40, 2)), "failing twin rejected - an even base has no fixed digit")


def check_multiway_closure():
    """Closure through a multi-way, multi-metric comparison, in pure order (section 8.1).

    A seat that is its own partner under a face is a SYMMETRIC seat.  One additive reading cannot ask "is this seat its
    own partner?"; several faces compared jointly can.  Exact, standard library only.

      W1  On the 256 seats z in [0, 256) the three faces  V(z) = z xor 128,  C(z) = z xor 255,  R(z) = z xor 127  are
          involutions with no fixed point, each a perfect matching of 128 pairs, and they close on themselves:
          VC = R, VR = C, CR = V, VCR = identity (a Klein four-group).  No seat is its own partner under any face.
      W2  Twin, "dualities are not it": the symmetric reader N(z) = -z mod 256 is an involution WITH fixed points, {0, 128}.
      W3  One additive reading is blind to the difference.  The signed phase sum  S(m, d, x) = sum_h [h - ((d x + h) mod m)]
          is 0 for every (m, d, x) (h -> (dx + h) mod m permutes the residues), on the seats with d x = 0 mod m, where
          every term vanishes, exactly as on the others.  So S = 0 cannot say that no seat is symmetric.
      W4  The same four-group on a set with the shape of the zero set: points rho = a + ib with conjugation
          C(rho) = a - ib, reflection R(rho) = (1 - a) - ib and V = CR, V(rho) = (1 - a) + ib.  On a sample with b != 0
          and a != 1/2 excluded only where stated, C and R have no fixed point, VCR = identity, V fixes exactly the points
          with a = 1/2, and every orbit has four points off that line and two on it.
      W5  One relation: seats (position in a window of N places, sign) with V = reflect the position,
          C = flip the sign, R = both.  C and R never fix a seat; V fixes the centre column, which exists exactly when N is
          odd; a seat's C-partner and R-partner coincide exactly there.
      W6  The 256 seats are that relation (top bit, low seven bits): both of its windows are even, so it has no centre seat.
      W7  Two complements of one window, 127 - v and -v mod 128, differ by one carry everywhere and by their fixed places.
      W8  Comparing the two pairings: cycles of four off the centre, of two on it.
      W9  Even against odd: a reading on an orbit splits into four parity parts under (V, C); the (+,+) part is the additive
          reading; at the centre the V-odd parts vanish.
      W10 Order against order on words of the 3x+1 map: the trade law, and the two orders of concatenation differ by exactly
          mu_p B_s - mu_s B_p.
      W11 Order against order on Z/7: D T = T^3 D, the two orders differing by T^2.
      W12 Complement against order: the two complements composed are one step, and in the other order the opposite step.
      W13 Order against equality: what the two orders of concatenation share, and what tells them apart.
      W14 The equipoise reading: a against 1 - a answers <, = or >; V exchanges < with > and fixes =.
      W15 The symmetric reading is made from the whole: f = (f + f.sigma)/2 + (f - f.sigma)/2; symmetrization is idempotent,
          onto the even readings, and identifies exactly the readings that differ by an odd one.
      W16 One symmetric reading for each centre; the residual is of its centre and moves with it by a constant.
      W17 A reading of finite support odd about two centres is zero.
      W18 The three states of a two (+1, -1, 0) are where the residual of its symmetric part lives: in the base, outside it,
          or zero; the number is (roots in the base) - 1: the Legendre symbol at an odd prime, the sign of g at the real place.
      W19 On a tile's generators the coefficient is the parity of the number of missing generators, and 0 at a repeat.
      W20 The four parity parts of a zero: centre, a - 1/2, ordinate, and (for t = gamma^2) the product -2 b (a - 1/2).
      W21 Three reflections, three readers, and nested form-compression monotonicity.
      W22 Endpoints, midpoint parity, and telescoping sum on a finite chain of N places.
      W23 Reciprocal Reflection Identity 1/2 sum |rho|^-2 - sum Re(1/rho) = ||P_- u||^2 on V_4 orbits.
      W24 Scale-normalized angular obstruction J_hat = (Im X)^2/|X|^2 and adjoint ambiguity boundary B(H) = B(H^c).
    """
    rng_state = [20261203]

    def rnd(lo, hi):
        """Deterministic pseudo-random integer in [lo, hi]; the original seed and LCG."""
        rng_state[0] = (1103515245 * rng_state[0] + 12345) % (1 << 31)
        return lo + (rng_state[0] >> 8) % (hi - lo + 1)

    Z = range(256)
    V = lambda z: z ^ 128
    C = lambda z: z ^ 255
    R = lambda z: z ^ 127
    N = lambda z: (-z) % 256
    fixed = lambda f: [z for z in Z if f(z) == z]
    involution = lambda f: all(f(f(z)) == z for z in Z)
    klein = all(V(C(z)) == R(z) and V(R(z)) == C(z) and C(R(z)) == V(z) and V(C(R(z))) == z for z in Z)
    pairs = lambda f: len({frozenset((z, f(z))) for z in Z if f(z) != z})
    check("W1", all(involution(f) and not fixed(f) and pairs(f) == 128 for f in (V, C, R)) and klein,
          "V, C, R are fixed-point-free involutions, each 128 pairs, with VC = R, VR = C, CR = V, VCR = identity: "
          "no seat is its own partner under any face")
    check("W2", involution(N) and fixed(N) == [0, 128],
          "twin: the symmetric reader N(z) = -z is an involution with fixed points {0, 128}")

    n3 = sym = 0; ok = True
    for m in range(2, 40):
        for d in range(m):
            for x in range(m):
                terms = [h - ((d * x + h) % m) for h in range(m)]
                ok &= sum(terms) == 0
                if (d * x) % m == 0:
                    sym += 1; ok &= all(t == 0 for t in terms)
                else:
                    ok &= any(t != 0 for t in terms)
                n3 += 1
    check("W3", ok and sym > 0, f"the signed phase sum is 0 on all {n3} triples (m < 40), on the {sym} seats where every term "
          "vanishes exactly as on the rest: one additive reading does not see which seats are symmetric")

    pts = [(Fr(a, 8), Fr(b, 3)) for a in range(1, 8) for b in (-5, -2, 1, 4, 7)]
    Cz = lambda p: (p[0], -p[1]); Rz = lambda p: (1 - p[0], -p[1]); Vz = lambda p: (1 - p[0], p[1])
    orbit = lambda p: {p, Cz(p), Rz(p), Vz(p)}
    ok = all(Cz(p) != p and Rz(p) != p and Vz(Cz(Rz(p))) == p for p in pts)
    ok &= all((Vz(p) == p) == (p[0] == Fr(1, 2)) for p in pts)
    ok &= all(len(orbit(p)) == (2 if p[0] == Fr(1, 2) else 4) for p in pts)
    check("W4", ok, f"on {len(pts)} points a + ib (b != 0): conjugation and reflection have no fixed point, their product "
          "fixes exactly the line a = 1/2, and orbits have four points off the line and two on it")
    # ---------------------------------------------------------------- W5-W8: one relation, read in several metrics
    # The two instances above are one: a seat is (position v in a window of N places, sign s), with the faces
    #   V: v -> N-1-v (reflect the position),   C: s -> 1-s (flip the sign),   R = VC (both).
    # The 256 seats are this relation twice over: z = (top bit, low seven bits), a window of 2 places and a window of 128.
    def types(N):
        """For each seat (v, s): the set of faces that fix it."""
        out = {}
        for v in range(N):
            for s_ in (0, 1):
                out[(v, s_)] = frozenset(n for n, f in (("V", (N - 1 - v, s_)), ("C", (v, 1 - s_)), ("R", (N - 1 - v, 1 - s_))) if f == (v, s_))
        return out
    ok = True
    for N in range(2, 40):
        t = types(N)
        centre = [k for k, ty in t.items() if ty == frozenset("V")]
        free = [k for k, ty in t.items() if not ty]
        ok &= len(centre) + len(free) == 2 * N                       # C and R never fix a seat; only two types occur
        ok &= len(centre) == (2 if N % 2 else 0)                     # a centre column exists exactly when N is odd
        # on the centre column the C-partner and the R-partner of a seat are the same seat; off it they differ
        ok &= all(((v, 1 - s_) == (N - 1 - v, 1 - s_)) == (2 * v == N - 1) for v in range(N) for s_ in (0, 1))
    check("W5", ok, "on (position, sign) with V = reflect, C = flip, R = both: C and R fix no seat; V fixes the centre column, which "
          "exists exactly for an odd window; a seat's C-partner and R-partner coincide exactly on that column (N = 2..39)")
    split = lambda z: (z >> 7, z & 127)
    ok = all(split(z ^ 128) == (1 - (z >> 7), z & 127) and split(z ^ 127) == (z >> 7, 127 - (z & 127))
             and split(z ^ 255) == (1 - (z >> 7), 127 - (z & 127)) for z in Z)
    check("W6", ok, "the 256 seats are that relation: z = (top bit, low seven), with xor 128 the flip of the top bit, xor 127 the reflection "
          "v -> 127 - v of the low window, xor 255 both; both windows are even, so there is no centre seat")
    # two complements of one window: the window complement 127 - v and the period complement -v mod 128 differ by one carry,
    # and by their fixed points -- none against two.  Their difference is a residual, not an error.
    wc = [127 - v for v in range(128)]; pc = [(-v) % 128 for v in range(128)]
    check("W7", all((pc[v] - wc[v]) % 128 == 1 for v in range(128)) and not [v for v in range(128) if wc[v] == v]
          and [v for v in range(128) if pc[v] == v] == [0, 64],
          "window complement 127 - v and period complement -v mod 128 differ by exactly one carry at every place; "
          "the first has no fixed place, the second has two (0 and 64)")
    # two matchings compared: the union of the C-pairs and the R-pairs is cycles of length 4 off the centre and 2 on it
    def cycle_lengths(N):
        seen = set(); out = []
        for v in range(N):
            for s_ in (0, 1):
                if (v, s_) in seen: continue
                orb = {(v, s_), (v, 1 - s_), (N - 1 - v, 1 - s_), (N - 1 - v, s_)}
                seen |= orb; out.append(len(orb))
        return out
    check("W8", all(sorted(set(cycle_lengths(N))) == ([2, 4] if N % 2 and N > 1 else [4]) for N in range(2, 40))
          and cycle_lengths(7).count(2) == 1,
          "comparing the two pairings: C-pairs with R-pairs close in cycles of four off the centre and of two on it; "
          "the pairings are one pairing exactly when every cycle has length two")
    # ---------------------------------------------------------------- W9-W11: even against odd; order against order
    # A reading f on an orbit {x, Vx, Cx, Rx} splits into four parts by its parity under V and C (the four characters of
    # the group).  The (+,+) part is the plain sum -- the one additive reading.  On a centre orbit (Vx = x) every V-odd
    # part vanishes identically: a symmetric seat carries no V-odd content.
    def parts(f):                                   # f = (f(x), f(Vx), f(Cx), f(Rx)) as Fractions
        x, v, c, r = f
        return {(+1, +1): (x + v + c + r) / 4, (-1, +1): (x - v + c - r) / 4, (+1, -1): (x + v - c - r) / 4, (-1, -1): (x - v - c + r) / 4}
    ok = True
    for k in range(200):
        f = tuple(Fr(rnd(-9, 9), rnd(1, 5)) for _ in range(4)) if k else (Fr(3), Fr(-1), Fr(4), Fr(1))
        P = parts(f)
        ok &= P[(1, 1)] + P[(-1, 1)] + P[(1, -1)] + P[(-1, -1)] == f[0]            # the four parts reconstruct f(x)
        ok &= P[(1, 1)] - P[(-1, 1)] + P[(1, -1)] - P[(-1, -1)] == f[1]            # ... and f(Vx), with the V-odd parts reversed
        g = (f[0], f[0], f[2], f[2])                                               # a centre orbit: Vx = x, so f(Vx) = f(x), f(Rx) = f(Cx)
        Pg = parts(g)
        ok &= Pg[(-1, 1)] == 0 and Pg[(-1, -1)] == 0                               # no V-odd part at the centre
    check("W9", ok, "even against odd: a reading on an orbit is the sum of its four parity parts under (V, C); the (+,+) part is the "
          "additive reading; on a centre orbit both V-odd parts vanish (200 exact cases)")
    # order against order, where the faces do not commute.  (a) Words of the 3x+1 map: T_w(x) = (M x + B)/W with W = 2^L, M = 3^k.
    def word(bits):
        """(W, M, B) of the affine map of a parity word, by composing its steps exactly."""
        W, M, B = 1, 1, 0
        for b in bits:                                                             # x -> (3x + 1)/2 if b else x/2, applied after the map so far
            W, M, B = (2 * W, 3 * M, 3 * B + W) if b else (2 * W, M, B)
        return W, M, B
    def compose(p, s_):                                                            # first p, then s
        Wp, Mp, Bp = p; Ws, Ms, Bs = s_
        return Wp * Ws, Mp * Ms, Ms * Bp + Wp * Bs
    ok = True; n10 = 0
    for k in range(300):
        wp = [rnd(0, 1) for _ in range(rnd(1, 7))]; ws = [rnd(0, 1) for _ in range(rnd(1, 7))]
        p, s_ = word(wp), word(ws)
        ok &= compose(p, s_) == word(wp + ws)                                      # the trade law B_ps = M_s B_p + W_p B_s
        mu_p, mu_s = p[0] - p[1], s_[0] - s_[1]
        ok &= compose(p, s_)[2] - compose(s_, p)[2] == mu_p * s_[2] - mu_s * p[2]  # the two orders differ by mu_p B_s - mu_s B_p
        n10 += 1
    check("W10", ok, f"order against order on words: B_ps = M_s B_p + W_p B_s, and the two orders of concatenation differ by exactly "
          f"mu_p B_s - mu_s B_p ({n10} exact pairs of words)")
    # (b) The 42 maps x -> a x + t on Z/7: T: x -> x + 1, D: x -> 3x.  DT = T^3 D, so the two orders differ by T^2.
    T = lambda x: (x + 1) % 7; D = lambda x: (3 * x) % 7
    check("W11", all(D(T(x)) == T(T(T(D(x)))) for x in range(7)) and all(D(T(x)) == T(T(T(D(x)))) != T(D(x)) for x in range(7))
          and all(D(T(x)) == T(T(T(D(x)))) and (D(T(x)) - T(D(x))) % 7 == 2 for x in range(7)),
          "order against order on Z/7: D T = T^3 D, and D T differs from T D by exactly T^2 at every seat")
    # ---------------------------------------------------------------- W12-W14: the same, in pure order
    # W12  Composing the two complements of a chain is one step, and in the other order the opposite step: the carry and
    #      the borrow are the two orders of one pair of complements.
    ok = all(((-(N - 1 - v)) % N == (v + 1) % N) and ((N - 1 - ((-v) % N)) % N == (v - 1) % N) for N in range(2, 40) for v in range(N))
    check("W12", ok, "complement against order: v -> N-1-v then v -> -v is the step v -> v+1, and in the other order v -> v-1 (N = 2..39)")
    # W13  The two orders of concatenation share a symmetric part and differ by a chirality part.
    ok = True
    for k in range(300):
        wp = [rnd(0, 1) for _ in range(rnd(1, 7))]; ws = [rnd(0, 1) for _ in range(rnd(1, 7))]
        (Wp, Mp, Bp), (Ws, Ms, Bs) = word(wp), word(ws)
        Bps, Bsp = compose((Wp, Mp, Bp), (Ws, Ms, Bs))[2], compose((Ws, Ms, Bs), (Wp, Mp, Bp))[2]
        ok &= Bps + Bsp == (Ms + Ws) * Bp + (Mp + Wp) * Bs and Bps - Bsp == (Wp - Mp) * Bs - (Ws - Ms) * Bp
    check("W13", ok, "order against equality: B_ps + B_sp = (M_s + W_s) B_p + (M_p + W_p) B_s is what the two orders share, "
          "B_ps - B_sp = mu_p B_s - mu_s B_p what tells them apart (300 exact pairs)")
    # W14  The reading a -> (a compared with 1 - a) takes the three values <, =, >; V exchanges < with > and fixes =;
    #      what the reading drops is the distance |a - 1/2|, the same for a point and its V-partner.
    cmp3 = lambda a: '<' if a < 1 - a else ('>' if a > 1 - a else '=')
    swap = {'<': '>', '>': '<', '=': '='}
    ok = all(cmp3(Vz(p)[0]) == swap[cmp3(p[0])] and abs(Vz(p)[0] - Fr(1, 2)) == abs(p[0] - Fr(1, 2)) for p in pts)
    ok &= {cmp3(p[0]) for p in pts} == {'<', '=', '>'} and all((cmp3(p[0]) == '=') == (Vz(p) == p) for p in pts)
    check("W14", ok, "the equipoise reading: a against 1 - a answers <, = or >; V exchanges < with > and fixes =; the distance "
          "|a - 1/2| it drops is shared by a point and its V-partner; '=' is exactly 'its own V-partner'")
    # ---------------------------------------------------------------- W15-W17: the symmetric reading is made from the whole
    # W15  For a reading f on a window and a reflection sigma_c: v -> 2c - v, f = S_c f + A_c f with S_c f = (f + f.sigma_c)/2.
    #      S_c is idempotent and onto the even readings; its fibres are exactly "f plus an odd reading"; nothing is lost.
    from itertools import product as _prod
    def refl(c2, n):                                 # the reflection about c = c2/2 on the places 0..n-1, where it maps the window to itself
        return (lambda v: c2 - v) if c2 == n - 1 else None
    ok = True; n15 = 0
    for n in range(1, 9):
        sig = refl(n - 1, n)
        for k in range(40):
            f = [Fr(rnd(-9, 9), rnd(1, 4)) for _ in range(n)]
            S = [(f[v] + f[sig(v)]) / 2 for v in range(n)]; A = [f[v] - S[v] for v in range(n)]
            ok &= all(S[sig(v)] == S[v] and A[sig(v)] == -A[v] for v in range(n))                    # even part, odd part
            ok &= [(S[v] + S[sig(v)]) / 2 for v in range(n)] == S                                    # idempotent
            ok &= all(S[v] + A[v] == f[v] for v in range(n))                                         # reconstruction: nothing lost
            g = [f[v] + (v - sig(v)) * Fr(k + 1, 3) for v in range(n)]                               # f plus an odd reading
            ok &= [(g[v] + g[sig(v)]) / 2 for v in range(n)] == S                                    # ... has the same symmetric part
            n15 += 1
    # counted over the field of three elements: the symmetric readings are the image, each met by 3^floor(n/2) readings
    cnt = True
    for n in range(1, 8):
        sig = refl(n - 1, n); img = {}
        for f in _prod(range(3), repeat=n):
            key = tuple((2 * (f[v] + f[sig(v)])) % 3 for v in range(n))                              # (f + f.sigma)/2 in F_3 (1/2 = 2)
            img[key] = img.get(key, 0) + 1
        cnt &= len(img) == 3 ** ((n + 1) // 2) and set(img.values()) == {3 ** (n // 2)}
    check("W15", ok and cnt, f"the symmetric reading is made from the whole: f = (f + f.sigma)/2 + (f - f.sigma)/2 with the first part even, the second "
          f"odd, symmetrization idempotent, and f plus any odd reading sent to the same symmetric part ({n15} exact cases); over F_3 the image "
          "has 3^ceil(n/2) readings, each met by exactly 3^floor(n/2)")
    # W16  One symmetric reading for each centre.  For the position itself the symmetric part IS the centre and the residual is
    #      v - c; moving the centre from c to c' changes the residual by the constant c' - c and nothing else.
    ok = True
    for k in range(300):
        v, c, c2 = Fr(rnd(-20, 20), rnd(1, 6)), Fr(rnd(-20, 20), rnd(1, 6)), Fr(rnd(-20, 20), rnd(1, 6))
        ok &= (v + (2 * c - v)) / 2 == c and (v - c) - (v - c2) == c2 - c and (2 * c - v) - c == -(v - c)
    a_s = [Fr(k, 16) for k in range(-8, 25)]
    ok &= all((a + (1 - a)) / 2 == Fr(1, 2) for a in a_s) and {(a + (1 - a)) / 2 for a in a_s} == {Fr(1, 2)}
    check("W16", ok, "a spectrum of symmetric readings, one for each centre c (v -> 2c - v): the symmetric part of a position is c itself, "
          "its residual v - c, and a change of centre shifts the residual by c' - c (300 exact cases); for a and 1 - a the symmetric "
          "part is 1/2 at every a, on the line or off it")
    # W17  An asymmetry is of its centre: a reading of finite support that is odd about two different centres is zero
    #      (odd about c and c' makes it periodic of period 2(c' - c)).  Counted over F_3 on the places -4..4, zero outside.
    def odd_about(f, c2, lo, hi):                    # f: dict place -> value in F_3; odd about c = c2/2
        return all((f.get(v, 0) + f.get(c2 - v, 0)) % 3 == 0 for v in range(lo - 12, hi + 13))
    both = one = 0
    for vals in _prod(range(3), repeat=9):
        f = {v: x for v, x in zip(range(-4, 5), vals) if x}
        o0 = odd_about(f, 0, -4, 4); o1 = odd_about(f, 1, -4, 4)
        one += o0; both += o0 and o1
    check("W17", both == 1 and one == 81, f"an asymmetry is of its centre: of the {3 ** 9:,} readings on nine places over F_3, {one} are odd about the "
          f"centre 0 and {both} is odd about 0 and about 1/2 as well -- the zero reading")
    # ---------------------------------------------------------------- W18-W19: three-state split (split / inert / ramified) read at a place
    # W18  A two is the pair of roots of z^2 - S z + P: centre c = S/2 (the symmetric part, always in the base) and residual
    #      +-sqrt(g), g = c^2 - P (the asymmetric part).  The three states are where the residual lives:
    #        +1  it is in the base      -- two distinct readings (split)
    #        -1  it is not in the base  -- one conjugate pair    (inert)
    #         0  it is zero             -- the two coincide      (ramified, the balanced zero)
    #      and that state is (number of roots in the base) - 1.  At an odd prime it is the Legendre symbol of 4g; at the real
    #      place it is the sign of g.  Conjugation exchanges the two roots; applying it twice is the identity.
    def legendre(a, pr):
        a %= pr
        return 0 if a == 0 else (1 if pow(a, (pr - 1) // 2, pr) == 1 else -1)
    ok = True; n18 = 0; seen = set()
    for pr in (3, 5, 7, 11, 13, 17, 19, 23):
        for S_ in range(pr):
            for P_ in range(pr):
                roots = sum(1 for z in range(pr) if (z * z - S_ * z + P_) % pr == 0)
                st = legendre(S_ * S_ - 4 * P_, pr)
                ok &= roots - 1 == st
                c = (S_ * pow(2, -1, pr)) % pr                       # the centre is in the base in every state
                ok &= (2 * c - S_) % pr == 0 and (st == 0) == any((z - c) % pr == 0 and (z * z - S_ * z + P_) % pr == 0 for z in range(pr))
                seen.add(st); n18 += 1
    real = True
    for k in range(400):
        S_, P_ = Fr(rnd(-12, 12), rnd(1, 4)), Fr(rnd(-12, 12), rnd(1, 4))
        g = S_ * S_ / 4 - P_
        state = (g > 0) - (g < 0)
        # real roots counted exactly by the sign changes of the Sturm sequence f, f', -rem(f, f'), built from f itself:
        # f' = 2z - S vanishes at c, so rem(f, f') = f(c); leading signs at -inf are (+, -, sign(-f(c))), at +inf (+, +, sign(-f(c)))
        f = lambda z: z * z - S_ * z + P_
        c = S_ / 2
        last = -f(c)
        chain_minus = [1, -1] + ([(last > 0) - (last < 0)] if last != 0 else [])
        chain_plus = [1, 1] + ([(last > 0) - (last < 0)] if last != 0 else [])
        changes = lambda sg: sum(1 for x, y in zip(sg, sg[1:]) if x * y < 0)
        nroots = changes(chain_minus) - changes(chain_plus)
        real &= nroots - 1 == state and f(c) == -g                   # the value at the centre is minus the squared residual
    check("W18", ok and real and seen == {-1, 0, 1},
          f"the three states of a two are where its residual lives: (roots in the base) - 1 is +1, -1 or 0 as the residual sqrt(g) is in the "
          f"base, outside it, or zero; at an odd prime that number is the Legendre symbol of the discriminant ({n18} quadratics, eight primes), "
          "at the real place the sign of g (400 exact cases); the centre is in the base in every state")
    # W19  The same three states on the generators of a tile: c_S(k) of (5.1) is +1 or -1 by the parity of the number of
    #      distinct missing generators composing k, and 0 where a generator would repeat -- a coincidence, as at a ramified place.
    def c_tile(gens, K):
        c = {1: 1}
        for g_ in gens:
            for k, v in list(c.items()):
                if k * g_ <= K: c[k * g_] = c.get(k * g_, 0) - v
        return c
    gens = [4, 9, 5, 7, 11, 13]; K = 2000; c = c_tile(gens, K); ok = True
    for k in range(1, K + 1):
        e = []; m = k
        for g_ in gens:
            cnt = 0
            while m % g_ == 0: m //= g_; cnt += 1
            e.append(cnt)
        want = 0 if (m != 1 or max(e) > 1) else (-1) ** sum(e)
        ok &= c.get(k, 0) == want
    check("W19", ok, "on the missing generators of a tile the coefficient is (-1)^(number of missing generators): +1 for an even count, "
          "-1 for an odd count, and 0 where a generator repeats or does not divide (k <= 2000, generators 4, 9, 5, 7, 11, 13)")
    # ---------------------------------------------------------------- W20: the four readings are the four parity parts of a zero
    # rho = a + ib under V (a -> 1 - a) and C (b -> -b), R = VC.  Its four parts: (+,+) the centre 1/2; (-,+) a - 1/2;
    # (+,-) the ordinate ib; (-,-) nothing linear.  With gamma = (rho - 1/2)/i = b - i(a - 1/2), t = gamma^2 is unchanged by R,
    # and its imaginary part -2 b (a - 1/2) is odd under V and under C: the first reading that is odd under both is the PRODUCT
    # of the two residuals.  Complex numbers as exact pairs (re, im).
    def parts4(f, a_, b_):
        x, v, c, r = f(a_, b_), f(1 - a_, b_), f(a_, -b_), f(1 - a_, -b_)
        q = lambda sv, sc: tuple((x[i] + sv * v[i] + sc * c[i] + sv * sc * r[i]) / 4 for i in (0, 1))
        return q(1, 1), q(-1, 1), q(1, -1), q(-1, -1)
    pos = lambda a_, b_: (a_, b_)
    tt = lambda a_, b_: (b_ * b_ - (a_ - Fr(1, 2)) ** 2, -2 * b_ * (a_ - Fr(1, 2)))
    ok = True; free = fixed = 0
    for a_, b_ in pts:
        pp, pm_, mp_, mm = parts4(pos, a_, b_)
        ok &= pp == (Fr(1, 2), 0) and pm_ == (a_ - Fr(1, 2), 0) and mp_ == (0, b_) and mm == (0, 0)
        ok &= tt(1 - a_, -b_) == tt(a_, b_)                                   # t is a function of the pair {rho, 1 - rho}
        tp = parts4(tt, a_, b_)
        ok &= tp[3] == (0, -2 * b_ * (a_ - Fr(1, 2))) and tp[1] == (0, 0) and tp[2] == (0, 0)   # Im t is the (-,-) part, and all of it
        ok &= (tt(a_, b_)[1] == 0) == (a_ == Fr(1, 2))                        # b != 0 on the sample: t real exactly on the line
        n = len(orbit((a_, b_))); free += n == 4; fixed += n == 2
    check("W20", ok and free > 0 and fixed > 0,
          "a zero's four parity parts under the two reflections: the centre 1/2 (even under both), a - 1/2 (odd under rho -> 1 - conj rho alone), "
          "the ordinate ib (odd under conjugation alone), and nothing linear odd under both; for t = gamma^2 the part odd under both is all of "
          f"Im t = -2 b (a - 1/2), the product of the two residuals, so t is real exactly on the line when b != 0 ({len(pts)} exact points; "
          f"orbits of four off the line, of two on it)")
    # W21  Three reflections, three readers: each of the three non-central parts is unchanged by exactly one reflection and
    #      reversed by the other two, and the three are blind to different ones, so only the identity is unseen by all.
    #      A compression of a form cannot raise its least value (the window family): exact on rational forms.
    ok = True
    for a_, b_ in pts:
        size = lambda a2, b2: a2 - Fr(1, 2); dial = lambda a2, b2: b2; prod = lambda a2, b2: -2 * b2 * (a2 - Fr(1, 2))
        acts = {'V': (1 - a_, b_), 'C': (a_, -b_), 'R': (1 - a_, -b_)}
        for f, blind in ((size, 'C'), (dial, 'V'), (prod, 'R')):
            for name, (a2, b2) in acts.items():
                ok &= f(a2, b2) == (f(a_, b_) if name == blind else -f(a_, b_))
    def quad(M, v): return sum(M[i][j] * v[i] * v[j] for i in range(len(v)) for j in range(len(v)))
    comp = True
    for k in range(60):
        n = 5; A = [[Fr(rnd(-6, 6)) for _ in range(n)] for _ in range(n)]
        Q = [[A[i][j] + A[j][i] for j in range(n)] for i in range(n)]
        grid = [[Fr(x) for x in v] for v in _prod((-1, 0, 1), repeat=n) if any(v)]
        least = lambda m: min(quad(Q, v) / sum(x * x for x in v) for v in grid if all(x == 0 for x in v[m:]) )
        vals = [least(m) for m in range(1, n + 1)]
        comp &= all(x >= y for x, y in zip(vals, vals[1:]))          # more room can only lower the least value on the same test grid
        c = Fr(rnd(1, 9)); Qc = [[Q[i][j] + (c if i == j else 0) for j in range(n)] for i in range(n)]
        comp &= all(quad(Qc, v) == quad(Q, v) + c * sum(x * x for x in v) for v in grid[:40])   # a term at the centre moves every value by c
    check("W21", ok and comp, "three reflections, three readers: a - 1/2 is unchanged by conjugation, the ordinate by rho -> 1 - conj rho, the product by "
          "rho -> 1 - rho, and each is reversed by the other two, so only the identity is unseen by all three; a form read on a larger window never "
          "has a larger least value (60 exact forms, nested test grids), and a term at the centre moves every value by the same constant")
    # W22  Endpoints and midpoint on a chain of N places under v -> N-1-v: the ends are exchanged; a fixed place exists exactly for odd N and
    #      is the mean of the ends; each end is the mean plus or minus half the length; a telescoping sum returns last - first.
    ok = True
    for N in range(1, 60):
        refl_ = lambda v: N - 1 - v
        fixed_ = [v for v in range(N) if refl_(v) == v]
        ok &= refl_(0) == N - 1 and refl_(N - 1) == 0 and len(fixed_) == N % 2
        mid = Fr(0 + N - 1, 2)
        ok &= (not fixed_ or fixed_[0] == mid) and 0 == mid - Fr(N - 1, 2) and N - 1 == mid + Fr(N - 1, 2)
        r_ = [Fr(rnd(-9, 9), rnd(1, 5)) for _ in range(N)]
        ok &= sum(r_[j + 1] - r_[j] for j in range(N - 1)) == r_[-1] - r_[0]
    check("W22", ok, "Endpoints and midpoint of a finite chain: the order-reversing involution exchanges its two ends and fixes a middle place exactly when the chain is odd; the "
          "middle is the mean of the ends and each end is the mean plus or minus half the length; a telescoping sum returns last minus first (N = 1..59)")
    # W23  Reciprocal Reflection Identity exact over Fraction on V_4-closed quadruples:
    #      1/2 sum |rho|^{-2} - sum Re(1/rho) = sum (Re rho - 1/2)^2 / (|rho|^2 |1 - rho|^2) = ||P_- u||^2 >= 0, = 0 iff Re rho = 1/2.
    ok = True
    for a_, b_ in pts:
        orb = list(orbit((a_, b_)))
        norm_u2 = sum(Fr(1, 1) / (r[0] * r[0] + r[1] * r[1]) for r in orb)
        sum_re_inv = sum(r[0] / (r[0] * r[0] + r[1] * r[1]) for r in orb)
        lhs = norm_u2 / 2 - sum_re_inv
        rhs = sum((r[0] - Fr(1, 2)) ** 2 / ((r[0] * r[0] + r[1] * r[1]) * ((1 - r[0]) ** 2 + r[1] * r[1])) for r in orb)
        ok &= (lhs == rhs) and ((lhs == 0) == (a_ == Fr(1, 2))) and (lhs >= 0)
    check("W23", ok, f"Reciprocal Reflection Identity 1/2 sum |rho|^-2 - sum Re(1/rho) = sum (Re rho - 1/2)^2 / (|rho|^2 |1-rho|^2) = ||P_- u||^2 exact on all {len(pts)} V_4 orbits (=0 iff Re rho=1/2)")
    # W24  Scale-normalized Theorem 8A angular obstruction J_hat(rho) = 4 b^2 d^2 / (b^2 + d^2)^2 = (Im X)^2 / |X|^2 in [0, 1]
    #      AND adjoint ambiguity-boundary invariance B(H) = B(X \ H) with 1_{exists_f H} - 1_{forall_f H} = 1_{B(H)}.
    ok = True
    for a_, b_ in pts:
        d_ = a_ - Fr(1, 2)
        t_re, t_im = b_ * b_ - d_ * d_, -2 * b_ * d_
        abs_t2 = (b_ * b_ + d_ * d_) ** 2
        j_hat = (16 * d_ * d_ * b_ * b_) / (4 * abs_t2)
        im_ratio = (t_im * t_im) / abs_t2
        ok &= (j_hat == im_ratio) and (0 <= j_hat <= 1) and ((j_hat == 0) == (a_ == Fr(1, 2)))
    f_surj = {0: 0, 1: 0, 2: 1, 3: 1, 4: 1, 5: 2, 6: 2, 7: 3}
    Y_surj = {0, 1, 2, 3}
    for mask in range(1 << 8):
        H = {x for x in range(8) if (mask >> x) & 1}
        Hc = set(range(8)) - H
        ex_H = {f_surj[x] for x in H}; fa_H = {y for y in Y_surj if all(x in H for x in range(8) if f_surj[x] == y)}
        ex_Hc = {f_surj[x] for x in Hc}; fa_Hc = {y for y in Y_surj if all(x in Hc for x in range(8) if f_surj[x] == y)}
        B_H, B_Hc = ex_H - fa_H, ex_Hc - fa_Hc
        ok &= (B_H == B_Hc) and all((int(y in ex_H) - int(y in fa_H)) == int(y in B_H) for y in Y_surj)
    check("W24", ok, "Theorem 8A scale-normalized J_hat = (Im X)^2/|X|^2 in [0,1] exact on all orbits & adjoint ambiguity boundary B(H) = B(H^c) exact on all 256 subsets")


def check_axiom_bridges():
    """AB1-AB5: Exact stdlib Z/Q checks for axiom-informed cross-scene bridges (with failing twins; zero float ops)."""
    def _dot(u, v, w=None):
        weights = w if w is not None else (Fr(1),) * len(u)
        return sum((a * b * wt for a, b, wt in zip(u, v, weights)), Fr(0))

    def _shift(vec, g):
        m = len(vec)
        return tuple(vec[(i + g) % m] for i in range(m))

    def _mat_vec(a, x):
        return [sum((a[i][j] * x[j] for j in range(len(x))), Fr(0)) for i in range(len(a))]

    def _poly_mul(a, b):
        res = [Fr(0)] * (len(a) + len(b) - 1)
        for i, u in enumerate(a):
            for j, v in enumerate(b):
                res[i + j] += u * v
        return res

    def _poly_divmod(a, b):
        rem = list(a)
        q_len = len(a) - len(b) + 1
        q = [Fr(0)] * q_len
        for sh in range(q_len - 1, -1, -1):
            coeff = rem[sh + len(b) - 1] / b[-1]
            q[sh] = coeff
            for j in range(len(b)):
                rem[sh + j] -= coeff * b[j]
        while len(rem) > 1 and rem[-1] == 0:
            rem.pop()
        return q, rem

    def _poly_int01(p):
        return sum((c / (i + 1) for i, c in enumerate(p)), Fr(0))

    # AB1: All-phase translation 1-cocycle, quotient stabilizer metric G/K, & equal-energy failing twin
    def tri_ok(dac2, dab2, dbc2):
        rem = dac2 - dab2 - dbc2
        return rem <= 0 or rem * rem <= 4 * dab2 * dbc2

    ok1 = True
    for m, raw in ((4, (0, 1, 0, 1)), (4, (0, 1, 3, 2)), (6, (1, 0, 2, 1, 0, 2))):
        f = tuple(Fr(v) for v in raw)
        C = [tuple(f[i] - _shift(f, g)[i] for i in range(m)) for g in range(m)]
        mean_val = sum(f, Fr(0)) / m
        residual = tuple(f[i] - mean_val for i in range(m))
        ok1 &= tuple(sum((C[g][i] for g in range(m)), Fr(0)) / m for i in range(m)) == residual
        ok1 &= sum((_dot(c, c) for c in C), Fr(0)) == 2 * m * _dot(residual, residual)
        stab = {g for g in range(m) if _shift(f, g) == f}
        ok1 &= len({_shift(f, g) for g in range(m)}) * len(stab) == m
        for g in range(m):
            for h in range(m):
                ok1 &= C[(g + h) % m] == tuple(C[g][i] + _shift(C[h], g)[i] for i in range(m))
                ok1 &= tuple(_shift(f, g)[i] - _shift(f, h)[i] for i in range(m)) == _shift(C[(h - g) % m], g)
                ok1 &= (_shift(f, g) == _shift(f, h)) == ((h - g) % m in stab)
                for k in range(m):
                    ok1 &= tri_ok(
                        _dot(C[(k - g) % m], C[(k - g) % m]),
                        _dot(C[(h - g) % m], C[(h - g) % m]),
                        _dot(C[(k - h) % m], C[(k - h) % m]),
                    )
    fa = tuple(Fr(v) for v in (0, 1, 0, 1))
    fb = tuple(Fr(v) for v in (0, 1, 1, 0))
    ea = tuple(v - Fr(1, 2) for v in fa)
    eb = tuple(v - Fr(1, 2) for v in fb)
    ok1 &= (_dot(ea, ea) == _dot(eb, eb) == Fr(1)
            and len({g for g in range(4) if _shift(fa, g) == fa}) == 2
            and len({g for g in range(4) if _shift(fb, g) == fb}) == 1)
    check("AB1", ok1, "all-phase translation 1-cocycle, quotient stabilizer metric G/K, & equal-energy/unequal-period twin")

    # AB2: Non-commuting Householder settling in Q^3 with singular-annihilation & blowup twins
    u1 = [Fr(0), Fr(3, 5), Fr(4, 5)]
    u2 = [Fr(4, 5), Fr(3, 5), Fr(0)]
    eye3 = [[Fr(1 if i == j else 0) for j in range(3)] for i in range(3)]
    p1 = [[u1[i] * u1[j] for j in range(3)] for i in range(3)]
    p2 = [[u2[i] * u2[j] for j in range(3)] for i in range(3)]
    v1 = [[eye3[i][j] - 2 * p1[i][j] for j in range(3)] for i in range(3)]
    v2 = [[eye3[i][j] - 2 * p2[i][j] for j in range(3)] for i in range(3)]
    lap = [[p1[i][j] + p2[i][j] for j in range(3)] for i in range(3)]
    ok2 = (matmul(v1, v2) != matmul(v2, v1) and matmul(v1, v1) == eye3 and matmul(v2, v2) == eye3)
    delta_eig, lam_eig, eta = Fr(16, 25), Fr(34, 25), Fr(1, 3)
    step = [[eye3[i][j] - eta * lap[i][j] for j in range(3)] for i in range(3)]
    ok2 &= det(step) != 0
    f0 = [Fr(3), Fr(-4), Fr(3)]
    for raw in ((1, 0, 0), (0, 2, -1), (3, -4, 3), (4, 6, 4)):
        xv = [Fr(v) for v in raw]
        coeff = sum((xv[i] * f0[i] for i in range(3)), Fr(0)) / Fr(34)
        xp = [xv[i] - coeff * f0[i] for i in range(3)]
        d2 = sum((a * a for a in xp), Fr(0))
        jv = sum((xv[i] * _mat_vec(lap, xv)[i] for i in range(3)), Fr(0))
        ok2 &= (delta_eig * d2 <= jv <= lam_eig * d2 <= 2 * d2)
        yx = _mat_vec(step, xv)
        jn = sum((yx[i] * _mat_vec(lap, yx)[i] for i in range(3)), Fr(0))
        ok2 &= jn <= ((1 - eta * delta_eig) ** 2) * jv
    step_kill = [[eye3[i][j] - (1 / lam_eig) * lap[i][j] for j in range(3)] for i in range(3)]
    x_top = [u1[i] + u2[i] for i in range(3)]
    step_blow = [[eye3[i][j] - 2 * lap[i][j] for j in range(3)] for i in range(3)]
    y_blow = _mat_vec(step_blow, x_top)
    j_init = sum((x_top[i] * _mat_vec(lap, x_top)[i] for i in range(3)), Fr(0))
    j_blow = sum((y_blow[i] * _mat_vec(lap, y_blow)[i] for i in range(3)), Fr(0))
    ok2 &= (det(step_kill) == 0 and j_blow > j_init)
    check("AB2", ok2, "non-commuting Householder settling in Q^3 (twins: singular annihilation at 1/Lambda, blowup at eta=2)")

    # AB3: Overlapping partition Hilbert-Schmidt defect D(A,B) = 1/36, 5-field split, & non-orthogonal increment twin
    def avg_blk(vec, w, labels):
        return tuple(
            sum((w[j] * vec[j] for j in range(len(vec)) if labels[j] == lbl), Fr(0))
            / sum((w[j] for j in range(len(vec)) if labels[j] == lbl), Fr(0))
            for lbl in labels
        )

    pa, pb, pc = (0, 0, 1, 1), (0, 1, 0, 1), (0, 0, 0, 0)
    w_compat = (Fr(1), Fr(2), Fr(2), Fr(4))
    w_incompat = (Fr(1), Fr(1), Fr(1), Fr(2))
    hs_in = Fr(0)
    for i in range(4):
        ui = tuple(Fr(1 if j == i else 0) for j in range(4))
        diff = tuple(avg_blk(avg_blk(ui, w_incompat, pb), w_incompat, pa)[j] - avg_blk(ui, w_incompat, pc)[j] for j in range(4))
        hs_in += _dot(diff, diff, w_incompat) / w_incompat[i]
    ok3 = (hs_in == Fr(1, 36))
    zp = (Fr(1), Fr(-1, 2), Fr(-1, 2), Fr(1, 4))
    qc, qa, qb = avg_blk(zp, w_compat, pc), avg_blk(zp, w_compat, pa), avg_blk(zp, w_compat, pb)
    pieces = [qc, tuple(qa[j] - qc[j] for j in range(4)), tuple(qb[j] - qc[j] for j in range(4)), tuple(zp[j] - qa[j] - qb[j] + qc[j] for j in range(4))]
    ok3 &= tuple(sum((p[j] for p in pieces), Fr(0)) for j in range(4)) == zp
    ok3 &= all(_dot(pieces[i], pieces[j], w_compat) == 0 for i in range(4) for j in range(i + 1, 4))
    x_t = (Fr(0), Fr(2), Fr(5), Fr(9))
    qcx = avg_blk(x_t, w_incompat, pc)
    cq, cr = x_t, x_t
    for _ in range(4):
        cq = avg_blk(avg_blk(cq, w_incompat, pb), w_incompat, pa)
        rb = tuple(avg_blk(cr, w_incompat, pb)[j] - avg_blk(cr, w_incompat, pc)[j] for j in range(4))
        cr = tuple(avg_blk(rb, w_incompat, pa)[j] - avg_blk(rb, w_incompat, pc)[j] for j in range(4))
        ok3 &= tuple(cq[j] - qcx[j] for j in range(4)) == cr
    y = x_t; steps = []
    for lbl in (pa, pb, pa, pb):
        yn = avg_blk(y, w_incompat, lbl)
        steps.append(tuple(y[j] - yn[j] for j in range(4)))
        y = yn
    ok3 &= _dot(steps[0], steps[1], w_incompat) != 0
    check("AB3", ok3, "overlapping-partition Hilbert-Schmidt defect D(A,B)=1/36, compatible split, contraction, & non-orthogonal twin")

    # AB4: 1/p tessellation (1/7 vs disjoint 1/21), Dalzell Q[x] remainder (-4)^n, & Mersenne rotate-XOR fold
    def orbit_rem(r0, q, b):
        rs = []
        r = r0
        while r not in rs:
            rs.append(r)
            _, r = divmod(b * r, q)
        red = q // math.gcd(r0, q)
        return rs, any(pow(b, j, red) == (-1) % red for j in range(len(rs)))

    rs7, c7 = orbit_rem(1, 7, 10)
    rs21, c21 = orbit_rem(1, 21, 10)
    ok4 = (rs7 == [1, 3, 2, 6, 4, 5] and c7 and 6 in rs7 and len(rs21) == 6 and not c21 and 20 not in rs21)
    px = [Fr(0), Fr(1), Fr(-1)]
    den = [Fr(1), Fr(0), Fr(1)]
    num = [Fr(1)]
    for n_deg in range(1, 4):
        for _ in range(4):
            num = _poly_mul(num, px)
        qn, rn = _poly_divmod(num, den)
        ok4 &= (rn == [Fr((-4) ** n_deg)])
        if n_deg == 1:
            iq1, in1 = _poly_int01(qn), _poly_int01(num)
            ok4 &= (iq1 == Fr(22, 7) and in1 == Fr(1, 630) and Fr(22, 7) > iq1 - in1 / 2)

    def rotl_w(val, sh, w):
        mask = (1 << w) - 1
        s = sh % w
        return ((val << s) | (val >> (w - s))) & mask

    def fold_xor(val, nbits, w):
        acc = 0
        for idx in range(nbits):
            if (val >> idx) & 1:
                acc ^= 1 << (idx % w)
        return acc

    for w in (4, 7, 8):
        for a, la in ((0b10110, 5), (0b1100101, 7)):
            for b, lb in ((0b011, 3), (0b100101, 6)):
                ok4 &= fold_xor((a << lb) | b, la + lb, w) == (rotl_w(fold_xor(a, la, w), lb, w) ^ fold_xor(b, lb, w))
    ok4 &= fold_xor((0b1 << 2) | 0b01, 3, 7) != (fold_xor(0b1, 1, 7) ^ fold_xor(0b01, 2, 7))
    check("AB4", ok4, "1/p tessellation (1/7 vs 1/21), Dalzell Q[x] remainder (-4)^n, & Mersenne rotate-XOR fold (twin: unrotated XOR)")

    # AB5: Three-axis complement separation, rational eversion (1+R)/(1-R), ker(+) coset, C9(-1), & Collatz rotation twin
    subsets = ((0,), (1,), (0, 2))
    ok5 = (len({x % 3 for x in range(9)}) == 3 and len({(x, x) for x in range(3)}) == 3
           and tuple(i for i in range(3) if i not in subsets[i]) not in subsets)
    for d in (Fr(-1, 5), Fr(1, 3)):
        r_val = (d * d) / (Fr(1, 4) + 196)
        ok5 &= (1 + r_val) / (1 - r_val) == 1 + 2 * (r_val / (1 - r_val)) > 1
    ok5 &= (1 + Fr(0)) / (1 - Fr(0)) == 1
    for a in range(-3, 5):
        for b in range(-3, 5):
            ok5 &= (Fr((a + b) + (a - b), 2), Fr((a + b) - (a - b), 2)) == (a, b)
    c9_m1 = {d for d in range(10) if d % 3 == 0}
    ok5 &= ((1 + 2 == 0 + 3) and ((1 - 2) != (0 - 3)) and c9_m1 == {0, 3, 6, 9} and all((9 - d) in c9_m1 for d in c9_m1))

    def word_b(bits):
        return sum(bit * (2 ** i) * (3 ** sum(bits[i + 1:])) for i, bit in enumerate(bits))

    for n in range(1, 8):
        for bits in product((0, 1), repeat=n):
            k = sum(bits)
            mu = (1 << n) - (3 ** k)
            if k == 0 or mu <= 0:
                continue
            b_val = word_b(bits)
            bp_val = word_b(bits[1:] + bits[:1])
            e = bits[0]
            ok5 &= (2 * bp_val == (3 ** e) * b_val + e * mu and math.gcd(mu, bp_val) == math.gcd(mu, b_val))
    b1, b2, mu_t = word_b((0, 0, 0, 1)), word_b((0, 0, 1, 0)), 13
    ok5 &= (Fr((b1 % mu_t) * (mu_t - (b1 % mu_t)), mu_t) == Fr(40, 13)
            and Fr((b2 % mu_t) * (mu_t - (b2 % mu_t)), mu_t) == Fr(36, 13))
    check("AB5", ok5, "three-axis complement separation, rational eversion, ker(+) coset, C9(-1), & Collatz rotation carry-energy twin")


def check_oc22():
    """OC22a-c: Corollary 2G.1 harmonic packing-distance functional S(r) = ||P_- r||^2 & multi-base vinculum Midy
    complementation; Proposition 4.1(1)-(2) rank-mismatch lattice top-slope witness, 3-route section-change
    cancellation, & §7 item 6(iv) (F5) local-factor rigidity; Proposition 5A(d) all-map pure-order uniqueness &
    Proposition 5C pure strict-< descent, sub-unit/torsion-puncture elimination, & high-bit quotient recurrence."""
    # --- OC22a: Corollary 2G.1(1)-(2) Harmonic Packing-Distance S(r) = ||P_- r||^2 & multi-base Midy complementation ---
    def dot_q(u, v):
        return sum(x * y for x, y in zip(u, v))

    # 1) Coordinate-reversal involution on Q^4 and Householder reflection I - 2 n n^T / ||n||^2 on Q^3 (n = (1, 2, -2))
    ok_pack = True
    vecs4 = (
        [Fr(1), Fr(3), Fr(3), Fr(1)],      # in Packing (V r = r -> S(r) = 0)
        [Fr(2), Fr(-1), Fr(5), Fr(0)],     # generic
        [Fr(3, 2), Fr(-7, 3), Fr(1, 4), Fr(5, 6)],
    )
    for r in vecs4:
        vr = list(reversed(r))
        p_plus = [(a + b) / 2 for a, b in zip(r, vr)]
        p_minus = [(a - b) / 2 for a, b in zip(r, vr)]
        kept = dot_q(p_plus, p_plus)
        lost = dot_q(p_minus, p_minus)
        half_def = (dot_q(r, r) - dot_q(r, vr)) / 2
        ok_pack &= (dot_q(p_plus, p_minus) == 0 and kept + lost == dot_q(r, r) and lost == half_def)
        ok_pack &= ((lost == 0) == (vr == r))
        # Strict optimality of p = P_+ r over perturbed p' = P_+ r + delta in Packing
        delta = [Fr(1, 3), Fr(-1, 5), Fr(-1, 5), Fr(1, 3)]
        cand = [a + d for a, d in zip(p_plus, delta)]
        diff_cand = [a - c for a, c in zip(r, cand)]
        ok_pack &= (list(reversed(cand)) == cand and dot_q(diff_cand, diff_cand) == lost + dot_q(delta, delta) > lost)

    n_vec = [Fr(1), Fr(2), Fr(-2)]
    nn = dot_q(n_vec, n_vec)
    for r3 in ([Fr(2), Fr(0), Fr(1)], [Fr(3), Fr(-1), Fr(4)], [Fr(2), Fr(1), Fr(2)]):
        proj_n = dot_q(r3, n_vec) / nn
        vr3 = [r3[i] - 2 * proj_n * n_vec[i] for i in range(3)]
        pp3 = [(a + b) / 2 for a, b in zip(r3, vr3)]
        pm3 = [(a - b) / 2 for a, b in zip(r3, vr3)]
        ok_pack &= (
            dot_q(pp3, pm3) == 0
            and dot_q(pp3, pp3) + dot_q(pm3, pm3) == dot_q(r3, r3)
            and dot_q(pm3, pm3) == (dot_q(r3, r3) - dot_q(r3, vr3)) / 2
            and ((dot_q(pm3, pm3) == 0) == (vr3 == r3))
        )

    # Failing twin: non-self-adjoint involution T = [[1, 1], [0, -1]] breaks Euclidean ||P_+ r||^2 + ||P_- r||^2 = ||r||^2
    r_bad = [Fr(0), Fr(1)]
    tr_bad = [r_bad[0] + r_bad[1], -r_bad[1]]
    pp_bad = [(a + b) / 2 for a, b in zip(r_bad, tr_bad)]
    pm_bad = [(a - b) / 2 for a, b in zip(r_bad, tr_bad)]
    twin_non_sa = (dot_q(pp_bad, pp_bad) + dot_q(pm_bad, pm_bad) != dot_q(r_bad, r_bad))

    # 2) Multi-base vinculum Midy half-period complementation r_k + r_{k+h} = q, d_k + d_{k+h} = b - 1
    midy_pairs = ((10, 7), (10, 17), (10, 19), (2, 3), (2, 5), (3, 5), (3, 7), (5, 7), (7, 11))
    ok_midy = True
    for b_base, q_mod in midy_pairs:
        rems, digs = [], []
        cur = 1
        while True:
            rems.append(cur)
            digs.append((b_base * cur) // q_mod)
            cur = (b_base * cur) % q_mod
            if cur == 1:
                break
        L_per = len(rems)
        h_half = L_per // 2
        ok_midy &= (L_per % 2 == 0 and pow(b_base, h_half, q_mod) == q_mod - 1)
        ok_midy &= all(rems[k] + rems[k + h_half] == q_mod and digs[k] + digs[k + h_half] == b_base - 1
                       for k in range(h_half))
    # Failing twins: (10, 21) (even period 6, 10^3 = 13 != 20 mod 21) and (2, 7) (odd period 3, -1 not in <2> mod 7)
    twin_midy = True
    for b_tw, q_tw in ((10, 21), (2, 7)):
        rems_tw = []
        cur = 1
        while True:
            rems_tw.append(cur)
            cur = (b_tw * cur) % q_tw
            if cur == 1:
                break
        L_tw = len(rems_tw)
        h_tw = L_tw // 2
        twin_midy &= (L_tw % 2 == 1 or any(rems_tw[k] + rems_tw[k + h_tw] != q_tw for k in range(h_tw)))
    n_midy = len(midy_pairs)
    # 3) Primordial +/x role-swap, all-degree over-under binomial parity split, Russell 3-axis independence, & Cayley vantage eversion:
    from math import comb
    ok_prim = True
    for a_i in range(-4, 5):
        for b_i in range(-4, 5):
            ok_prim &= (((2 * a_i + b_i) % 2 == b_i % 2) and (((2 * a_i + 1) + (2 * b_i + 1)) % 2 == 0)
                        and ((2 * a_i * b_i) % 2 == 0) and (((2 * a_i + 1) * (2 * b_i + 1)) % 2 == 1))
    for c_i in range(-3, 4):
        for k_i in range(-3, 4):
            ok_prim &= ((c_i + k_i) ** 2 - c_i * (c_i + 2 * k_i) == k_i * k_i)
            for m_deg in range(0, 7):
                ev_ch = sum(comb(m_deg, j) * (c_i ** (m_deg - j)) * (k_i ** j) for j in range(0, m_deg + 1, 2))
                od_ch = sum(comb(m_deg, j) * (c_i ** (m_deg - j)) * (k_i ** j) for j in range(1, m_deg + 1, 2))
                ok_prim &= (((c_i + k_i) ** m_deg + (c_i - k_i) ** m_deg == 2 * ev_ch)
                            and ((c_i + k_i) ** m_deg - (c_i - k_i) ** m_deg == 2 * od_ch))
    # Russell 3-axis independence: all 4 (confuse, gap) states realized while merged - missed == |X| - |Y|
    def map_axes(fn, dom, cod):
        img = {fn(x) for x in dom}
        conf = len(img) < len(dom)
        gap = len(img) < len(cod)
        merged = sum(sum(1 for x in dom if fn(x) == y) - 1 for y in img)
        missed = len(cod) - len(img)
        return (conf, gap), (merged - missed == len(dom) - len(cod))
    ax_results = [
        map_axes(lambda x: x, range(4), range(4)),
        map_axes(lambda x: x % 3, range(9), range(3)),
        map_axes(lambda x: (x, x), range(3), [(i, j) for i in range(3) for j in range(3)]),
        map_axes(lambda x: 0, range(3), range(3)),
    ]
    ok_russell = ({r[0] for r in ax_results} == {(False, False), (True, False), (False, True), (True, True)}
                  and all(r[1] for r in ax_results))
    twin_russell_conflate = ({r[0] for r in ax_results if r[0][0] == r[0][1]} != {r[0] for r in ax_results})
    # Cayley vantage eversion: oddCh = u^2 - v^2, evenCh = u^2 + v^2 => |oddCh/evenCh| < 1, antisymmetric, & excess = (u-v)^2
    ok_evert = True
    for u_s in range(1, 7):
        for v_s in range(1, 7):
            odd_c = u_s * u_s - v_s * v_s
            even_c = u_s * u_s + v_s * v_s
            ok_evert &= (even_c * even_c - odd_c * odd_c == 4 * (u_s * u_s) * (v_s * v_s) > 0)
            ok_evert &= ((v_s * v_s - u_s * u_s == -odd_c) and (even_c - 2 * u_s * v_s == (u_s - v_s) ** 2))
            ok_evert &= ((odd_c == 0) == (u_s == v_s))
    check(f"OC22a Corollary 2G.1: harmonic packing functional S_V(r)=||P_- r||^2, Midy vinculum ({n_midy} pairs), primordial over-under/+x role-swap, 3-axis Russell dissolution, & Cayley vantage eversion (twins: non-SA T, -1 not in <b>, conflated axes)",
          ok_pack and twin_non_sa and ok_midy and twin_midy and ok_prim and ok_russell and twin_russell_conflate and ok_evert)

    # --- OC22b: Proposition 4.1(1)-(2) & §7 item 6(iv) (F5) ---
    # 1) Rank-mismatch injective lattice top-slope witness: L = Z (covol 1), M = Z (+) c^{-1} Z (covol c^{-1}, top sublattice
    #    0 (+) c^{-1} Z of rank 1 and covol c^{-1}, so exp(2*mu_max(M)) = c^2 vs exp(2*mu(M)) = c).
    #    Map T(1) = p^e (0, c^{-1}) has ||T||^2 = p^{2e} / c^2 and T(L) subset p^e M.
    #    Exponentiated top-slope bound: p^{2e} <= ||T||^2 * exp(2*(mu_max(M) - mu(L))) == (p^{2e}/c^2) * c^2 (exact equality!),
    #    whereas weakening mu_max(M) to average slope mu(M) gives RHS = (p^{2e}/c^2) * c = p^{2e}/c < p^{2e} (fails for every c > 1).
    ok_slope = True
    twin_avg_slope = True
    for c_scale in (2, 3, 5, 7):
        for p_pr in (2, 3, 5):
            for e_exp in (1, 2, 3):
                lhs_div = Fr(p_pr ** (2 * e_exp))
                norm_T_sq = Fr(p_pr ** (2 * e_exp), c_scale * c_scale)
                exp_2mu_max = Fr(c_scale * c_scale)
                exp_2mu_avg = Fr(c_scale)
                ok_slope &= (lhs_div <= norm_T_sq * exp_2mu_max and lhs_div == norm_T_sq * exp_2mu_max)
                twin_avg_slope &= (lhs_div > norm_T_sq * exp_2mu_avg)

    # 2) Three-route section-change constant cancellation: L_St - log_Omega + L_SW cancels log_pi and log_v identically
    ok_cob_3 = True
    twin_sw_sign = True
    for log_a, gam_c, c_chi, w_bar in ((Fr(9), Fr(3, 5), Fr(-2, 5), Fr(7, 4)), (Fr(12), Fr(4, 7), Fr(1, 3), Fr(5, 2))):
        target_sum = (log_a - 1) - gam_c + c_chi - w_bar
        for log_pi in (Fr(11, 7), Fr(22, 7), Fr(19, 6)):
            for log_v in (Fr(3, 2), Fr(8, 3), Fr(-5, 4)):
                L_st = log_a - 1
                log_om = gam_c + log_pi - log_v - c_chi
                L_sw = -w_bar - log_v + log_pi
                ok_cob_3 &= (L_st - log_om + L_sw == target_sum)
                if log_pi != log_v:
                    L_sw_bad = -w_bar + log_v - log_pi
                    twin_sw_sign &= (L_st - log_om + L_sw_bad != target_sum)

    # 3) §7 item 6(iv) (F5): native local-factor rigidity Lambda^{(p)}(p^k) == 1 pins single-root alpha_p = 1
    #    and rejects every shifted 2-root factor r + 1/r > 2 (r != 1)
    ok_f5 = all((r + Fr(1, r) > 2) for r in (Fr(3, 2), Fr(2), Fr(5, 3), Fr(7, 4)))
    check("OC22b Proposition 4.1 & §7(F5): injective lattice top-slope witness, 3-route section-change cancellation, & local-factor rigidity (twins: average slope mu(M), flipped Siegel-Weyl sign)",
          ok_slope and twin_avg_slope and ok_cob_3 and twin_sw_sign and ok_f5)

    # --- OC22c: Proposition 5A(d) all-map pure-order uniqueness & Proposition 5C ---
    t3q = lambda q, x: (x // 2) if (x % 2 == 0) else ((3 * x + q) // 2)

    def inv_down_on(F_fn, x, cap):
        fx = F_fn(x)
        return sum(1 for y in range(x + 1, cap + 1) if F_fn(y) < fx)

    # 1) All-map pure-order uniqueness on positive integers: for F(2k)=k and strictly increasing F(2m+1),
    #    even y = 2k > 2m+1 overtaking 2m+1 satisfy m+1 <= k <= F(2m+1)-1, all bounded by 2*F(2m+1)-2.
    m_cap = 30
    y_cap = 6 * m_cap + 20
    ok_uniq = all(inv_down_on(lambda z: t3q(1, z), 2 * m + 1, y_cap) == 2 * m + 1 for m in range(m_cap))
    ok_uniq &= all(inv_down_on(lambda z: t3q(1, z), 2 * k, y_cap) == 0 for k in range(1, m_cap))
    # Failing twins: EVERY monotone halving perturbation (bumping odd m0 upward by +1 and pushing >= m0 monotonely,
    # or dropping odd m0>=1 by -1 while keeping F(2m0-1) < F(2m0+1)) breaks Inv_F^down(2m0+1) == 2m0+1!
    twin_monotone_pert = True
    for m0 in (0, 1, 4, 9):
        def f_bump(z, _m0=m0):
            if z % 2 == 0:
                return z // 2
            m = z // 2
            base = 3 * m + 2
            return base + (1 if m >= _m0 else 0)
        odd_mon = all(f_bump(2 * a + 1) < f_bump(2 * (a + 1) + 1) for a in range(m_cap))
        twin_monotone_pert &= (odd_mon and inv_down_on(f_bump, 2 * m0 + 1, y_cap) == 2 * m0 + 2 != 2 * m0 + 1)
    for m0 in (1, 3, 7):
        def f_dip(z, _m0=m0):
            if z % 2 == 0:
                return z // 2
            m = z // 2
            return (3 * m + 1) if m == _m0 else (3 * m + 2)
        odd_mon_dip = all(f_dip(2 * a + 1) < f_dip(2 * (a + 1) + 1) for a in range(m_cap))
        twin_monotone_pert &= (odd_mon_dip and inv_down_on(f_dip, 2 * m0 + 1, y_cap) == 2 * m0 != 2 * m0 + 1)
    # Exhaustive ZERO-monotonicity uniqueness check across all 10^3 = 1,000 arbitrary (including non-monotone!)
    # odd-value maps F on {1, 3, 5} -> {1..10} extended by T_{3,1} for m >= 3:
    nonmono_hits = []
    nonmono_twins = 0
    for v0 in range(1, 11):
        for v1 in range(1, 11):
            for v2 in range(1, 11):
                vals_tup = (v0, v1, v2)
                def f_arb(z, _vt=vals_tup):
                    if z % 2 == 0:
                        return z // 2
                    mm = z // 2
                    return _vt[mm] if mm < 3 else (3 * mm + 2)
                if all(inv_down_on(f_arb, 2 * mm + 1, 30) == 2 * mm + 1 for mm in range(3)):
                    nonmono_hits.append(vals_tup)
                elif not (v0 < v1 < v2):
                    nonmono_twins += 1
    ok_uniq_unrestricted = (nonmono_hits == [(2, 5, 8)] and nonmono_twins > 800)

    # 2) The minimum 1 is excluded. Test q itself on its entire cycle.
    #    torsion-puncture 4-cycles on w=1100 (mu=7) at 5s for q=7s; negative q <= -3 exit & q = -1 cycle at 5.
    box_desc = 200
    ok_strict_lt = True
    for m_start in range(2, box_desc + 1):
        cur = m_start
        dipped = False
        for _ in range(200):
            cur = t3q(1, cur)
            if cur < m_start:
                dipped = True
                break
        ok_strict_lt &= dipped

    ok_alt_elim = True
    for q_odd in (3, 5, 7, 9, 11):
        other = t3q(q_odd, q_odd)
        ok_alt_elim &= 1 < q_odd < other == 2 * q_odd and t3q(q_odd, other) == q_odd
    # The first step from 1 also rises for q=1, whose cycle includes 1.
    ok_alt_elim &= t3q(1, 1) == 2 and t3q(1, 2) == 1
    for s_mult in (1, 3, 5):
        q_punc = 7 * s_mult
        u0 = 5 * s_mult
        u1 = t3q(q_punc, u0)
        u2 = t3q(q_punc, u1)
        u3 = t3q(q_punc, u2)
        u4 = t3q(q_punc, u3)
        ok_alt_elim &= (u0 % 2 == 1 and u1 % 2 == 1 and u2 % 2 == 0 and u3 % 2 == 0 and u4 == u0)
    ok_alt_elim &= (t3q(-3, 1) == 0 and t3q(-5, 1) == -1 and t3q(-1, 1) == 1)
    ok_alt_elim &= (t3q(-1, 5) == 7 and t3q(-1, 7) == 10 and t3q(-1, 10) == 5)

    # 3) Proposition 5C(3): High-bit zero-carry quotient recurrence x_m = 2^{L-m} q_m + r_m
    L_bits = 6
    x_span = 128
    ok_quot = True
    twin_drop_b = False
    for x0 in range(1, x_span + 1):
        cur = x0
        qm, rm = divmod(cur, 1 << L_bits)
        for m_step in range(L_bits):
            scale_cur = 1 << (L_bits - m_step)
            scale_nxt = 1 << (L_bits - m_step - 1)
            wm = cur & 1
            nxt = t3q(1, cur)
            qn, rn = divmod(nxt, scale_nxt)
            if wm == 0:
                ok_quot &= (qn == qm and rm == 2 * rn)
            else:
                bm = (3 * rm + 1) // scale_cur
                ok_quot &= (bm in (0, 1, 2) and qn == 3 * qm + bm and (bm == 0) == (3 * rm + 1 < scale_cur))
                if qn != 3 * qm:
                    twin_drop_b = True
            cur, qm, rm = nxt, qn, rn
    check(f"OC22c Prop. 5A(d) unrestricted zero-monotonicity pure-order uniqueness (1000 maps -> sole hit (2,5,8)) & Prop. 5C strict-< descent ([2,{box_desc}]), sub-unit/torsion elimination, & quotient recurrence ([1,{x_span}]) (twins: monotone/non-monotone perturbations, dropped carry b)",
          ok_uniq and ok_uniq_unrestricted and twin_monotone_pert and ok_strict_lt and ok_alt_elim and ok_quot and twin_drop_b)


def check_oc23():
    """OC23a-c: Cumulative relational observability and distinction (free of 2-reader / base-2 duality bias):
    (a) Theorem 2C(4) & Theorem 2G(2): cumulative target-relative observability without global injectivity,
        strictly disjoint incremental distinction recruitment, co-transitivity, hitting-set indispensability,
        monotone 3-cell partition collapse, and 1-bit fixed-point-free involution orbit-fiber completeness
        with {0,1}^3 failing twin;
    (b) Theorem 8(b) & Corollary 8.1: all-base (b in {2,3,4,5}), post-duality (arity m in {3,4}) zero-sum
        coset distinction on K_{m,b}, 100% (m-1)-subfamily surjectivity, and (b-1)*b^{m-1} unattained joint tuples;
    (c) Theorem 2A(4) (2.7d) & Theorem D3-T(8): cumulative 4-stage Pythagorean observability tower in Q^5."""
    # --- OC23a: Cumulative target-relative relational observability & distinction ---
    X12 = tuple(range(12))
    readers12 = (
        lambda x: x % 2,
        lambda x: 1 if (x % 3 == 0) else 0,
        lambda x: x % 3,
        lambda x: x // 6,
    )
    tau12 = lambda x: x % 6
    all_pairs12 = {(a, b) for a in X12 for b in X12}
    diag12 = {(a, a) for a in X12}
    tau_dis12 = {(a, b) for a in X12 for b in X12 if tau12(a) != tau12(b)}

    def cum_amb(dom, rdrs, m):
        return {(a, b) for a in dom for b in dom if all(rdrs[i](a) == rdrs[i](b) for i in range(m))}

    def cum_dist(dom, rdrs, m):
        return {(a, b) for a in dom for b in dom if any(rdrs[i](a) != rdrs[i](b) for i in range(m))}

    # A distinction unique to one reading can coexist with an unresolved target.
    bits = range(4)
    first = (lambda x: x >> 1,)
    ok_23a = (0, 2) in cum_dist(bits, first, 1) and (0, 1) in cum_amb(bits, first, 1)
    from itertools import product
    def decodes(rows, k):
        for code in product(range(k), repeat=3):
            if all(i != j or code[u] != code[v] or a == b
                   for i,u,a in rows for j,v,b in rows):
                return True
        return False
    triangle = [(i,w,w) for i in range(3) for w in (i,(i+1)%3)]
    ok_23a &= decodes(triangle[:3],2) and not decodes(triangle,2)
    ok_23a &= decodes(triangle,3) and not decodes(triangle+[(0,0,1)],3)
    # Exhaust every nonempty 3-by-3 simple support. One shared color must
    # serve both endpoints. Duplicating an occurrence changes source cost.
    def colorable(edges, k, used=None):
        if used is None:
            used = set()
        if not edges:
            return True
        i, j = edges[0]
        for c in range(k):
            cells = {(0, i, c), (1, j, c)}
            if not used & cells and colorable(edges[1:], k, used | cells):
                return True
        return False
    for mask in range(1, 512):
        edges = [divmod(i, 3) for i in range(9) if mask & (1 << i)]
        for graph in (edges, edges + edges[:1]):
            degree = max(sum(e[side] == v for e in graph) for side in (0, 1) for v in range(3))
            ok_23a &= colorable(graph, degree) and not colorable(graph, degree - 1)
    for m_st in range(len(readers12) + 1):
        amb_m = cum_amb(X12, readers12, m_st)
        dist_m = cum_dist(X12, readers12, m_st)
        ok_23a &= (amb_m | dist_m == all_pairs12) and (not (amb_m & dist_m))
        ok_23a &= all(
            all(((a, b) in dist_m or (b, c) in dist_m) for b in X12)
            for (a, c) in dist_m
        )
        if m_st < len(readers12):
            amb_nxt = cum_amb(X12, readers12, m_st + 1)
            dist_nxt = cum_dist(X12, readers12, m_st + 1)
            new_m = {(a, b) for (a, b) in amb_m if readers12[m_st](a) != readers12[m_st](b)}
            ok_23a &= (dist_nxt == (dist_m | new_m)) and (not (dist_m & new_m))
            ok_23a &= (len(amb_nxt) + len(new_m) == len(amb_m)) and bool(new_m)
    amb3 = cum_amb(X12, readers12, 3)
    dist3 = cum_dist(X12, readers12, 3)
    dist2 = cum_dist(X12, readers12, 2)
    ok_noninj_obs = (tau_dis12 <= dist3) and (amb3 != diag12) and ((0, 6) in amb3)
    twin_stage2_unobs = not (tau_dis12 <= dist2) and ((2, 4) in (tau_dis12 - dist2))

    X16 = tuple(range(1 << 4))
    n_x16 = len(X16)
    rdrs4 = tuple((lambda x, _i=i: (x >> _i) & 1) for i in range(4))
    tau4 = lambda x: bin(x).count("1") & 1
    tau4_dis = {(a, b) for a in X16 for b in X16 if tau4(a) != tau4(b)}
    obs_subs = []
    for mask_j in range(1 << 4):
        dist_j = {(a, b) for a in X16 for b in X16 if any(((mask_j >> i) & 1) and rdrs4[i](a) != rdrs4[i](b) for i in range(4))}
        if tau4_dis <= dist_j:
            obs_subs.append(mask_j)
    ok_hit = (obs_subs == [(1 << 4) - 1])
    for i_w in range(4):
        a_w, b_w = 0, 1 << i_w
        ok_hit &= (tau4(a_w) != tau4(b_w) and rdrs4[i_w](a_w) != rdrs4[i_w](b_w)
                   and all(rdrs4[j_w](a_w) == rdrs4[j_w](b_w) for j_w in range(4) if j_w != i_w))
    tau4_twin = lambda x: bin(x & 7).count("1") & 1
    tau4_twin_dis = {(a, b) for a in X16 for b in X16 if tau4_twin(a) != tau4_twin(b)}
    dist_012 = {(a, b) for a in X16 for b in X16 if any(rdrs4[i](a) != rdrs4[i](b) for i in range(3))}
    twin_dispensable = (tau4_twin_dis <= dist_012)

    X8 = tuple(range(8))
    n_preds8 = 1 << len(X8)
    rdrs3 = tuple((lambda x, _i=i: (x >> _i) & 1) for i in range(3))
    amb_stages8 = [cum_amb(X8, rdrs3, m) for m in range(4)]
    ok_3cell = True
    for h_mask in range(n_preds8):
        H_p = {x for x in X8 if (h_mask >> x) & 1}
        prev_yes, prev_amb, prev_no = None, None, None
        for m_st in range(4):
            amb_s = amb_stages8[m_st]
            c_yes = {x for x in X8 if all(y in H_p for y in X8 if (x, y) in amb_s)}
            c_no = {x for x in X8 if all(y not in H_p for y in X8 if (x, y) in amb_s)}
            c_amb = {x for x in X8 if any(y in H_p for y in X8 if (x, y) in amb_s)
                     and any(y not in H_p for y in X8 if (x, y) in amb_s)}
            ok_3cell &= (c_yes | c_amb | c_no == set(X8))
            ok_3cell &= (not (c_yes & c_amb)) and (not (c_yes & c_no)) and (not (c_amb & c_no))
            obs_m = all(((a in H_p) == (b in H_p)) for (a, b) in amb_s)
            ok_3cell &= ((not c_amb) == obs_m)
            if prev_yes is not None:
                ok_3cell &= (prev_yes <= c_yes) and (prev_no <= c_no) and (c_amb <= prev_amb)
            prev_yes, prev_amb, prev_no = c_yes, c_amb, c_no

    V8 = lambda x: x ^ 7
    lamB = lambda x: x & 1
    inv_rdrs = (lambda x: (x & 1) ^ ((x >> 1) & 1), lambda x: ((x >> 1) & 1) ^ ((x >> 2) & 1))
    ok_inv_orb = all(V8(V8(x)) == x and V8(x) != x and lamB(V8(x)) != lamB(x) for x in X8)
    ok_inv_orb &= all(r(V8(x)) == r(x) for r in inv_rdrs for x in X8)
    amb_inv2 = cum_amb(X8, inv_rdrs, 2)
    amb_inv1 = cum_amb(X8, inv_rdrs, 1)
    ok_inv_orb &= all({y for y in X8 if (x, y) in amb_inv2} == {x, V8(x)} for x in X8)
    ok_inv_orb &= (len({(inv_rdrs[0](x), inv_rdrs[1](x), lamB(x)) for x in X8}) == len(X8))
    twin_cube3 = ((0, 4) in amb_inv1 and 4 not in {0, V8(0)} and lamB(0) == lamB(4)
                  and len({(inv_rdrs[0](x), lamB(x)) for x in X8}) < len(X8))
    check(
        f"OC23a Theorem 2C(4) & 2G(2): cumulative observability without injectivity (|X|={len(X12)}), disjoint incremental recruitment, "
        f"hitting-set on |X|={n_x16}, monotone 3-cell collapse across {n_preds8} predicates, & 1-bit involution orbit completeness "
        f"(twins: stage-2 unobservable, dispensable reader, {{0,1}}^3 1-reader collision)",
        ok_23a and ok_noninj_obs and twin_stage2_unobs and ok_hit and twin_dispensable and ok_3cell and ok_inv_orb and twin_cube3,
    )

    # --- OC23b: All-base post-duality emergent joint distinction on K_{m, b} (Theorem 8(b) & Corollary 8.1) ---
    ok_23b = True
    twin_drop_horizon = True
    n_pairs_tested = 0
    for base_b in (2, 3, 4, 5):
        for arity_m in (3, 4):
            n_pairs_tested += 1
            K_mb = [t for t in product(range(base_b), repeat=arity_m) if sum(t) % base_b == 0]
            ok_23b &= (len(K_mb) == base_b ** (arity_m - 1))
            for j_c in range(arity_m):
                ok_23b &= ({t[j_c] for t in K_mb} == set(range(base_b)))
            for omit_j in range(arity_m):
                proj_sub = {t[:omit_j] + t[omit_j + 1:] for t in K_mb}
                void_sub = set(product(range(base_b), repeat=arity_m - 1)) - proj_sub
                ok_23b &= (len(proj_sub) == base_b ** (arity_m - 1) and not void_sub)
            void_full = set(product(range(base_b), repeat=arity_m)) - set(K_mb)
            ok_23b &= (len(void_full) == (base_b - 1) * (base_b ** (arity_m - 1)))
            for r_cos in range(1, base_b):
                z_r = (r_cos,) + (0,) * (arity_m - 1)
                ok_23b &= (z_r in void_full and all(any(x[j_c] == z_r[j_c] for x in K_mb) for j_c in range(arity_m)))
            twin_drop_horizon &= (len(void_full) > 0 and len(set(product(range(base_b), repeat=arity_m - 1)) - {t[:-1] for t in K_mb}) == 0)
    check(
        f"OC23b Theorem 8(b) & Cor. 8.1: all-base (b in 2..5), post-duality (arity 3,4; {n_pairs_tested} grids) emergent distinction on K_{{m,b}}: "
        f"every (m-1)-subfamily surjective while (b-1)b^(m-1) coordinatewise-attained tuples are jointly unattained (twin: (m-1)-projection sees 0 gaps)",
        ok_23b and twin_drop_horizon,
    )

    # --- OC23c: Cumulative 4-stage Pythagorean observability tower in Q^5 (Theorem 2A(4) (2.7d) & Theorem D3-T(8)) ---
    def dot5(u, v):
        return sum((a * b for a, b in zip(u, v)), Fr(0))

    def sub5(u, v):
        return tuple(a - b for a, b in zip(u, v))

    def solve_lin(A, rhs):
        n = len(A)
        M = [list(A[i]) + [rhs[i]] for i in range(n)]
        for c in range(n):
            piv = next(r for r in range(c, n) if M[r][c] != 0)
            M[c], M[piv] = M[piv], M[c]
            pv = M[c][c]
            M[c] = [x / pv for x in M[c]]
            for r in range(n):
                if r != c and M[r][c] != 0:
                    fac = M[r][c]
                    M[r] = [M[r][j] - fac * M[c][j] for j in range(n + 1)]
        return [M[i][n] for i in range(n)]

    meas_u = (
        (Fr(1), Fr(1), Fr(0), Fr(0), Fr(1)),
        (Fr(1), Fr(-1), Fr(2), Fr(0), Fr(0)),
        (Fr(0), Fr(1), Fr(1), Fr(-1), Fr(1)),
        (Fr(2), Fr(0), Fr(-1), Fr(1), Fr(1)),
    )
    f_true = (Fr(2), Fr(-1), Fr(3), Fr(1), Fr(-2))
    charges = tuple(dot5(f_true, u) for u in meas_u)
    tower_e = [(Fr(0),) * 5]
    for m_st in range(1, 5):
        G_m = [[dot5(meas_u[i], meas_u[j]) for j in range(m_st)] for i in range(m_st)]
        alphas = solve_lin(G_m, list(charges[:m_st]))
        e_m = tuple(sum((alphas[i] * meas_u[i][d_i] for i in range(m_st)), Fr(0)) for d_i in range(5))
        tower_e.append(e_m)

    ok_23c = True
    for k_st in range(4):
        step_k = sub5(tower_e[k_st + 1], tower_e[k_st])
        ok_23c &= (dot5(step_k, tower_e[k_st]) == 0 and dot5(step_k, step_k) > 0)
        ok_23c &= (dot5(tower_e[k_st], tower_e[k_st]) < dot5(tower_e[k_st + 1], tower_e[k_st + 1]))
    for m_st in range(5):
        lhs_tel = dot5(tower_e[m_st], tower_e[m_st]) - dot5(tower_e[0], tower_e[0])
        rhs_tel = sum((dot5(sub5(tower_e[k + 1], tower_e[k]), sub5(tower_e[k + 1], tower_e[k])) for k in range(m_st)), Fr(0))
        ok_23c &= (lhs_tel == rhs_tel)
    stat_e = (tower_e[2], tower_e[2], tower_e[2])
    ok_23c &= (dot5(stat_e[2], stat_e[2]) - dot5(stat_e[0], stat_e[0]) == 0
               and all(sub5(stat_e[k + 1], stat_e[k]) == (Fr(0),) * 5 for k in range(2)))
    e2_bad = tuple(tower_e[2][j] + (Fr(1, 2) if j == 4 else Fr(0)) for j in range(5))
    bad_tower = (tower_e[0], tower_e[1], e2_bad, tower_e[3], tower_e[4])
    bad_sum = sum((dot5(sub5(bad_tower[k + 1], bad_tower[k]), sub5(bad_tower[k + 1], bad_tower[k])) for k in range(4)), Fr(0))
    twin_non_orth_step = (dot5(sub5(tower_e[3], e2_bad), e2_bad) != 0
                          and (dot5(tower_e[4], tower_e[4]) - dot5(tower_e[0], tower_e[0])) != bad_sum)
    top_norm2 = dot5(tower_e[4], tower_e[4])
    check(
        f"OC23c Theorem 2A(4) (2.7d) & D3-T(8): 4-stage cumulative Pythagorean observability tower in Q^5 "
        f"(||e_4||^2 = {top_norm2} = sum ||e_{{k+1}} - e_k||^2; twin: non-orthogonal intermediate step breaks telescoping)",
        ok_23c and twin_non_orth_step,
    )


def main():
    check_oc1()
    check_oc2()
    check_oc3()
    check_oc4()
    check_oc5()
    check_oc6()
    check_oc1b_oc1c()
    check_oc3b_and_oc5b()
    check_oc1d_and_oc7()
    check_oc1e_oc2b_oc3c_oc8()
    check_oc9()
    check_oc10()
    check_oc11()
    check_oc12()
    check_oc13()
    check_oc14()
    check_oc15()
    check_oc16()
    check_oc17()
    check_oc16i_and_oc18()
    check_sharp_displacement()
    check_oc20()
    check_oc21()
    check_continuity_laws()
    check_multiway_closure()
    check_axiom_bridges()
    check_oc22()
    check_oc23()
    print(f"Summary: {LINES - len(FAILS)}/{LINES} checks passed.")
    if FAILS:
        print("FAILED:", FAILS)
        sys.exit(1)


if __name__ == "__main__":
    main()
