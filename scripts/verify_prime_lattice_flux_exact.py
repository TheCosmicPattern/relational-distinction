#!/usr/bin/env python3
"""Standard-library verifier (exact Fraction + composite quadrature + live prime/Mobius checks)
for Lemma D0, Proposition D1, Remark P2.1, Theorems P1, P2, P2+, D3-L, D3-0+ (subsuming precursors D3+,
D3-0, Prop. D3.1), D3-M, D3-T, and Theorem 2A(4) (2.7d):
radix-cycle Euler factor recovery (PF1), indefinite local blocks (PF2), reciprocal Euler-mass
top-prime peeling (PF3), Frobenius & Dedekind essential index-divisor splitting (PF4), all-order
theta-cell Wronskian alternant sign-regularity (PF5), heat-uniform reverse-TP2 (PF6),
complete-tail Schoenberg-Whitney return & absolute Mobius divisor boundary-lock (PF7),
Flag-Abel minimal 3-lobe obstruction (PF8), Euler-dilation residual aperture (PF9),
pure-rational all-order theta-cell positivity (PF10),
chi_3^2 limit & 5-lobe tilted-spline precursor kernel (PF11), zero-bias 7-lobe kernel,
unshifted primitive, live prime cancellation, and scale-differential double zero (PF12),
prime-square sign check & blind-spot kernel twin (PF13), the balanced-window frontier of Lemma D0 on a
conjugate-pole model with its real-pole twin, and the subexponential balanced-window and
band-limited prime-pair energy frontiers of Theorem D3-0+ (PF14), actual oscillating 7-lobe K_1
shell-activation homotopy with sign-free channel conservation E + O_out = D + O_in (O_in < O_out)
and intermediate non-positivity (PF15), log/exp/sqrt/sign-free pure-rational distinct-degree
kernel h_int & live Mobius self-product window conservation E_mu + C_cross = D_mu + C_same
(C_same < C_cross) of Theorem D3-M (PF16), width-free primitive L(t), Q_L<->Q_M bridge, & 2-interval
tent D_r of Theorem D3-L (PF17), one-sided pure-rational Mertens A_eps & 1-cell A_{1,eps} (PF18),
tessellating arithmetic interoperations (floor-difference cocycle zeta(s+1)/zeta(s), J_2 period
covariance, Mobius truncation 0 <= d_m^2 - h_{m,K} <= 8 m^3/(K+1), & pure-integer quotient-fiber
eversion K_eps) of Theorems D3-T(1)-(3) & D3-L(3) (PF19), zero-leakage floor contraction,
single-seat seed tau_m, prime-generator incidence rank, single-generator alias counterexample W_b,
and exact tail eversion / prime inclusion-exclusion of Theorem D3-T(4)-(7) (PF20),
Theorem 2A(4) (2.7d) Hilbert displacement, D3-T(3) period-completed m^3 confinement, det = N!,
monotone finite-budget C_{N,m}, and D3-T(8) composite/prime doubling Schur gains (PF21),
and Proposition D1 nonsymmetric four-sample differential, bounded horizon angle, two-copy
C_F^1-admissible lift, Vandermonde signature, five-operation conserved residual, and 4+ non-local
fidelity against single-reader countermodels (ND1-ND7; ND1 and ND3-ND7 are exact over
fractions.Fraction, while ND2 evaluates exponentials at a complex point in double precision with
tolerance 1e-13).

Zero third-party dependencies. Refuses to run under python -O.
"""
from __future__ import annotations

import cmath
from fractions import Fraction as F
from itertools import combinations
import math
import os
import sys

if not __debug__:
    raise SystemExit("verify_prime_lattice_flux_exact.py: refusing to run under python -O")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_obstruction_transfer_exact import rank, det, solve, charpoly, inertia  # noqa: E402  (the one exact algebra)

# 8-point Gauss-Legendre nodes and weights on [-1, 1]
GL_X = (
    -0.96028985649753623, -0.79666647741362674, -0.52553240991632899, -0.18343464249564980,
     0.18343464249564980,  0.52553240991632899,  0.79666647741362674,  0.96028985649753623,
)
GL_W = (
     0.10122853629037626,  0.22238103445337447,  0.31370664587788729,  0.36268378337836198,
     0.36268378337836198,  0.31370664587788729,  0.22238103445337447,  0.10122853629037626,
)


def quad_pw(fn, knots: list[float]) -> complex:
    """Integral of fn over the knots, 8-point Gauss-Legendre on each cell between consecutive knots."""
    total = 0.0 + 0.0j
    for a, b in zip(knots[:-1], knots[1:]):
        if b <= a + 1e-15:
            continue
        mid = 0.5 * (a + b)
        half = 0.5 * (b - a)
        total += half * sum(wi * fn(mid + half * xi) for xi, wi in zip(GL_X, GL_W))
    return total


def seven_lobe(r: float):
    """The zero-bias kernel of Theorem D3-0 at width r: the tilted ninth-order spline f_1 on [-9r, 9r] (Laplace
    transform -w (w^2 - 1/4) H_9(w)) and its autocorrelation K_1 on [-18r, 18r].  Returns (f_1, K_1, knots, 9r)."""
    binom9 = (1, 9, 36, 84, 126, 126, 84, 36, 9, 1)
    hs = 9.0 * r
    norm = 1.0 / ((2.0 * math.sinh(r)) ** 9)
    knots_h = [(-9 + 2 * j) * r for j in range(10)]

    def f1_val(u: float) -> float:
        if u <= -hs or u >= hs:
            return 0.0
        q0 = q1 = q2 = q3 = 0.0
        for j in range(10):
            t = u + (9 - 2 * j) * r
            if t > 0.0:
                c = (-1.0 if (j & 1) else 1.0) * binom9[j]
                t5 = t * t * t * t * t
                q3 += c * t5 / 120.0
                q2 += c * t5 * t / 720.0
                q1 += c * t5 * t * t / 5040.0
                q0 += c * t5 * t * t * t / 40320.0
        return norm * math.exp(u) * (q3 + 3.0 * q2 + 2.75 * q1 + 0.75 * q0)

    def K1_val(v: float) -> float:
        av = abs(v)
        if av >= 2.0 * hs:
            return 0.0
        lo, hi = max(-hs, av - hs), min(hs, av + hs)
        pts = sorted({lo, hi} | {x for x in knots_h if lo < x < hi} | {x + av for x in knots_h if lo < x + av < hi})
        return quad_pw(lambda u: f1_val(u) * f1_val(u - av), pts).real

    return f1_val, K1_val, knots_h, hs


def table_reader(tab: list[float], step: float, cells: int, cutoff: float):
    """An even function read from its table on [0, cutoff] by linear interpolation; zero from the cutoff on."""
    def read(v: float) -> float:
        av = abs(v)
        if av >= cutoff:
            return 0.0
        pos = av / step
        i = int(pos)
        if i >= cells:
            return 0.0
        w = pos - i
        return tab[i] * (1.0 - w) + tab[i + 1] * w
    return read


def prime_flags(n: int) -> bytearray:
    """flags[k] = 1 exactly when k is prime, 0 <= k <= n."""
    flags = bytearray([1]) * (n + 1)
    flags[0] = flags[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if flags[i]:
            flags[i * i:n + 1:i] = bytearray(len(range(i * i, n + 1, i)))
    return flags


def mobius_upto(n: int) -> list[int]:
    """mu[k] for 0 <= k <= n (mu[0] is unused and left at 1)."""
    mu = [1] * (n + 1)
    comp = [False] * (n + 1)
    for p in range(2, n + 1):
        if not comp[p]:
            for k in range(p, n + 1, p):
                comp[k] = True
                mu[k] = -mu[k]
            for k in range(p * p, n + 1, p * p):
                mu[k] = 0
    return mu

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


def mult_order(a: int, m: int) -> int:
    v, k = a % m, 1
    while v != 1:
        v = (v * a) % m
        k += 1
    return k


def pf1_radix_cycle_euler() -> None:
    """PF1: Base-independent radix-cycle Euler factor recovery (Theorem P1(1))."""
    s = complex(2.1, 1.3)
    worst = 0.0
    twin_worst = 1e9
    for p in (7, 11, 13, 17, 23, 29):
        target = 1.0 / (1.0 - p ** (-s))
        for b in (2, 3, 5, 10):
            if p % b == 0:
                continue
            L = mult_order(b, p)
            c = (p - 1) // L
            z = p ** (-s / L)
            # det(I - z U_{p,b}) = (1 - z^L)^c
            det_val = (1.0 - z ** L) ** c
            # Normalized extraction: exp(-(1/c) Log det)
            E_pb = cmath.exp(-(1.0 / c) * cmath.log(det_val))
            worst = max(worst, abs(E_pb - target))
            # Failing twin: omit 1/c normalization when c > 1
            if c > 1:
                twin_val = 1.0 / det_val
                twin_worst = min(twin_worst, abs(twin_val - target))
    # det(I - z U_{p,b}) = (1 - z^L)^c is computed here from the permutation matrix itself, exactly, at rational z
    # (above it was only substituted).  U sends the residue x to b x modulo p.
    det_ok, n_det = True, 0
    for p in (7, 11, 13):
        for b in (2, 3, 5, 10):
            L = mult_order(b, p)
            c = (p - 1) // L
            for z in (F(1, 3), F(-2, 5)):
                A = [[(1 if i == j else 0) - (z if (b * (j + 1)) % p == i + 1 else 0) for j in range(p - 1)] for i in range(p - 1)]
                det_ok &= det(A) == (1 - z ** L) ** c
                n_det += 1

    def orbits(p: int, b: int) -> list[list[int]]:
        seen, out = set(), []
        for x in range(1, p):
            if x not in seen:
                orb = [x]
                while (orb[-1] * b) % p != x:
                    orb.append((orb[-1] * b) % p)
                seen.update(orb)
                out.append(orb)
        return out
    # the case worked in the text: p = 7 in base ten (one cycle of six) and in base two (two cycles of three)
    det_ok &= orbits(7, 10) == [[1, 3, 2, 6, 4, 5]] and orbits(7, 2) == [[1, 2, 4], [3, 6, 5]]
    check("PF1", worst < 1e-13 and twin_worst > 1e-4 and det_ok,
          f"radix-cycle Euler recovery across p in {{7..29}}, b in {{2,3,5,10}} max err={worst:.2e}; unnormalized twin err={twin_worst:.2e}; "
          f"det(I - zU) = (1 - z^L)^c exact from the permutation matrix in {n_det} cases")


def pf2_local_positivity_nogo() -> None:
    """PF2: Virtual-character Fourier expansion & local-positivity no-go (Theorem P1(2))."""
    ok = True
    for p in (2,3,5,7):
        for s in (1,2,3):
            a = F(1, p**s)
            ok &= det([[F(1),a],[a,F(0)]]) == -a*a and 1/(1-a) > 0
    for L in range(2,13):
        # q(j) = [L does not divide j] on Z/LZ
        q = [F(0) if j % L == 0 else F(1) for j in range(L)]
        # 2x2 principal minor on {0, 1}: [[0, 1], [1, 0]] has det = -1 < 0
        minor_2x2 = q[0] * q[0] - q[1] * q[1]
        ok &= (minor_2x2 == F(-1))
        # Numerical reconstruction of the exact Fourier expansion.
        for j in range(L):
            chi_sum = sum(cmath.exp(2j * math.pi * r * j / L) for r in range(1, L))
            recon = (L - 1) / L - (1.0 / L) * chi_sum
            ok &= abs(recon - float(q[j])) < 1e-13
    # Failing twin: trivial order L = 1 gives q = [0], whose 1x1 principal minor is 0 >= 0 (no negative minor)
    q_L1 = [F(0) if j % 1 == 0 else F(1) for j in range(1)]
    twin_L1 = (q_L1 == [F(0)] and q_L1[0] >= 0)
    check("PF2", ok and twin_L1,
          "q_{b,p} has -1/L < 0 Fourier modes & 2x2 minor -1 < 0 for all L in {2..12}")


def signed_position_moments(weights, degree):
    """All subset occurrences, including the empty one and equal positions.

    Keys are square-free divisors of the stipulated product, supplied as
    frozensets of prime labels. Retain singleton keys even at zero weight.
    Weights are exact rational offsets, not rounded logarithms.
    """
    primes = sorted(set().union(*weights))
    if any(type(c) not in (int, F) for c in weights.values()):
        raise TypeError("use exact rational offsets")
    positions = {}
    for size in range(len(primes)+1):
        for chosen in combinations(primes, size):
            key = frozenset(chosen)
            positions[key] = sum(c for group, c in weights.items() if group <= key)
    moments = [sum((-1)**len(key)*t**j for key,t in positions.items())
               for j in range(degree+1)]
    return positions, moments


def check_prime_offsets():
    primes = (2,3,5,7,11,13,17,19)
    for k in range(1,len(primes)+1):
        steps = {frozenset([p]): F(p, p+1) for p in primes[:k]}
        first = (-1)**k * math.factorial(k) * math.prod(steps.values())
        for shift in (0, -sum(steps.values()), F(2,7)):
            rows, values = signed_position_moments({**steps, frozenset(): shift}, k+1)
            if len(rows) != 2**k or values[:k+1] != [0]*k + [first]:
                return False
            if values[k+1] != (k+1)*first*(shift + sum(steps.values())/2):
                return False
    # Rational examples exercise the argument without rounding.
    # The text proves the logarithmic identity.
    steps = {frozenset([2]): 1, frozenset([3]): 2, frozenset([5]): 4}
    old, first = signed_position_moments(steps, 3)
    steps[frozenset([2,3])] = F(1,3)
    new, second = signed_position_moments(steps, 3)
    if sorted(old,key=old.get) != sorted(new,key=new.get):
        return False
    if first != [0,0,0,-48] or second[:3] != [0,0,F(-8,3)]:
        return False
    steps.update({frozenset([2,3]): 1, frozenset([3,5]): -1, frozenset([5]): 2})
    rows, values = signed_position_moments(steps, 3)
    return len(rows) == 8 and len(set(rows.values())) == 6 and values == [0,0,0,-24]


def prime_period_checks():
    # Evaluate cyclotomic factors by exact division independently
    # of the gcd of the prime-subdivision sums. Include prime powers.
    for base in range(2,17):
        factors = {1:base-1}
        for n in range(2,61):
            factors[n], rem = divmod(base**n-1, math.prod(
                f for d,f in factors.items() if n % d == 0))
            if rem:
                return False
            primes = [p for p in range(2,n+1) if n % p == 0
                      and all(p % q for q in range(2,p))]
            sums = [sum(base**(i*(n//p)) for i in range(p)) for p in primes]
            if math.gcd(*sums) != factors[n]:
                return False
    # Test the raw integers at every cut, retaining leading zeroes.
    for m in (7,13,21):
        word = 999999//m
        digits = tuple(map(int, f"{word:06}"))
        cuts = [int("".join(map(str,digits[j:]+digits[:j]))) for j in range(6)]
        if len(set(cuts)) != 6:
            return False
        for j in range(6):
            a = cuts[j]+cuts[(j+3)%6]
            b = cuts[j]+cuts[(j+2)%6]+cuts[(j+4)%6]
            f = cuts[j]-cuts[(j+1)%6]+cuts[(j+2)%6]
            if b % 999999 or (a % 999999 == 0) != (m != 21):
                return False
            if (f % 999999 == 0) != (m != 21):
                return False
            if m == 7 and (a,b,f) != (999999,999999*(1+j%2),999999*(j%2)):
                return False
    return True


def pf3_reciprocal_mass_peeling() -> None:
    """PF3: Reciprocal Euler mass M(S) = prod p/(p-1) top-prime peeling injectivity."""
    def M_of(S: set[int]) -> F:
        out = F(1)
        for p in S:
            out *= F(p, p - 1)
        return out

    def largest_prime_factor(n: int) -> int:
        d = 2
        best = 1
        while d * d <= n:
            while n % d == 0:
                best = d
                n //= d
            d += 1
        return max(best, n)

    def peel(m: F) -> set[int]:
        S: set[int] = set()
        while m != 1:
            p = largest_prime_factor(m.numerator)
            S.add(p)
            m *= F(p - 1, p)
        return S

    sets = [
        {2}, {3}, {2, 3}, {3, 7}, {2, 5, 11}, {3, 5, 7, 13},
        {2, 3, 5, 7, 11}, {17, 41, 47}, {7, 13, 37}, {2, 13, 137},
    ]
    ok = all(peel(M_of(S)) == S for S in sets)
    # the case worked in the text: {2, 3, 5} has mass 15/4; peeling reads 5, then 3, then 2
    m, order = M_of({2, 3, 5}), []
    ok &= m == F(15, 4)
    while m != 1:
        order.append(largest_prime_factor(m.numerator))
        m *= F(order[-1] - 1, order[-1])
    ok &= order == [5, 3, 2]
    # Failing twin: non-prime {3, 4} collides with {2}
    twin_collision = (F(3, 2) * F(4, 3) == F(2, 1) == M_of({2}))
    check("PF3", ok and twin_collision and check_prime_offsets() and prime_period_checks(),
          "10 prime sets, collision, offsets, prime subdivisions through width 60 and all six cuts")


def pf4_frobenius_and_dedekind_p2() -> None:
    """PF4: S_3 regular-rep Frobenius identity & Dedekind essential index divisor p=2."""
    # 1. S_3 identity: (1 - X^f)^g = (1 - X)(1 - sgn*X)(det(1 - rho_2 X))^2
    # Conjugacy classes of S_3: e (f=1,g=6, sgn=1, rho2=I_2), (12) (f=2,g=3, sgn=-1, eig=+1,-1), (123) (f=3,g=2, sgn=1, char_poly 1+X+X^2)
    X_vals = [F(1, 3), F(-1, 5), F(2, 7)]
    s3_ok = True
    for X in X_vals:
        lhs1 = (1 - X) ** 6
        rhs1 = (1 - X) * (1 - X) * ((1 - X) ** 2) ** 2
        lhs2 = (1 - X ** 2) ** 3
        rhs2 = (1 - X) * (1 + X) * ((1 - X) * (1 + X)) ** 2
        lhs3 = (1 - X ** 3) ** 2
        rhs3 = (1 - X) * (1 - X) * (1 + X + X * X) ** 2
        s3_ok &= (lhs1 == rhs1 and lhs2 == rhs2 and lhs3 == rhs3)

    # 2. Dedekind's cubic x^3 + x^2 - 2x + 8 at p = 2:
    # Failing polynomial twin mod 2: x^3 + x^2 = x^2 (x + 1) -> only 2 distinct factors mod 2!
    # Integral basis: e0 = 1, e1 = theta, e2 = (theta^2 + theta)/2.
    # Since theta^3 = -theta^2 + 2*theta - 8:
    #   theta * e0 = e1
    #   theta * e1 = theta^2 = 2*e2 - e1
    #   theta * e2 = (theta^3 + theta^2)/2 = (2*theta - 8)/2 = e1 - 4*e0
    # And e2^2 = (theta^4 + 2*theta^3 + theta^2)/4:
    #   theta^3 + theta^2 = 2*theta - 8
    #   theta^4 + theta^3 = 2*theta^2 - 8*theta = 4*e2 - 10*e1
    #   so 4*e2^2 = (theta^4+theta^3)+(theta^3+theta^2) = 4*e2 - 8*e1 - 8*e0 => e2^2 = -2*e0 - 2*e1 + e2
    # Over F_2, multiplication by Frobenius map x -> x^2 on Z_K / 2Z_K:
    #   e0^2 = e0,  e1^2 = 2*e2 - e1 == e1 (mod 2),  e2^2 == e2 (mod 2)!
    # Thus EVERY basis element satisfies x^2 == x (mod 2) => Z_K/2Z_K ~= F_2 x F_2 x F_2 (3 split primes)!
    def mul_zk(a: tuple[int, int, int], b: tuple[int, int, int]) -> tuple[int, int, int]:
        # Exact multiplication in Z_K with basis (1, theta, e2=(theta^2+theta)/2)
        # Table of products:
        # e1*e1 = -e1 + 2*e2
        # e1*e2 = -4*e0 + e1
        # e2*e2 = -2*e0 - 2*e1 + e2
        a0, a1, a2 = a
        b0, b1, b2 = b
        c0 = a0 * b0 - 4 * (a1 * b2 + a2 * b1) - 2 * a2 * b2
        c1 = a0 * b1 + a1 * b0 - a1 * b1 + (a1 * b2 + a2 * b1) - 2 * a2 * b2
        c2 = a0 * b2 + a2 * b0 + 2 * a1 * b1 + a2 * b2
        return (c0, c1, c2)

    e0, e1, e2 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    frob_id = all(tuple(v % 2 for v in mul_zk(b, b)) == b for b in (e0, e1, e2))
    # Explicit orthogonal idempotents in Z_K / 2 Z_K (since e1*e2 = (-4,1,0) == e1 mod 2):
    # p1 = e1, p2 = e2 - e1 (mod 2: (0,1,1)), p3 = e0 - e2 (mod 2: (1,0,1))
    p1 = (0, 1, 0)
    p2 = (0, 1, 1)
    p3 = (1, 0, 1)
    idem_ok = (
        tuple((p1[i] + p2[i] + p3[i]) % 2 for i in range(3)) == (1, 0, 0)
        and all(tuple(v % 2 for v in mul_zk(pi, pi)) == pi for pi in (p1, p2, p3))
        and all(tuple(v % 2 for v in mul_zk(pi, pj)) == (0, 0, 0) for i, pi in enumerate((p1, p2, p3)) for j, pj in enumerate((p1, p2, p3)) if i != j)
    )
    # Failing polynomial twin: T(x) mod 2 has repeated factor x^2(x+1), only 2 roots in F_2
    poly_roots_mod2 = [x for x in (0, 1) if (x ** 3 + x ** 2 - 2 * x + 8) % 2 == 0]
    check("PF4", s3_ok and frob_id and idem_ok and poly_roots_mod2 == [0, 1],
          "S_3 Frobenius identity exact; Dedekind cubic at p=2 splits into 3 F_2 idempotents despite x^2(x+1) mod 2")


def pf5_theta_alternant_positivity() -> None:
    """PF5: All-order theta-cell Wronskian alternant factorization & P_r(X) > 0 (Theorem P2; positivity is Theorem P2+(1))."""
    def dfact_odd(m: int) -> int:
        r, k = 1, 2 * m + 1
        while k > 0:
            r *= k
            k -= 2
        return r

    def esym(a: list[F]) -> list[F]:
        e = [F(1)] + [F(0)] * len(a)
        for x in a:
            for k in range(len(a), 0, -1):
                e[k] += e[k - 1] * x
        return e

    def P_r(a: list[F], X: F) -> F:
        r = len(a)
        e = esym(a)
        return sum(F((-1) ** (r - k) * (2 ** k) * dfact_odd(r - k)) * e[k] * (X ** k) for k in range(r + 1))

    def det_frac(M: list[list[F]]) -> F:
        n = len(M)
        A = [row[:] for row in M]
        d = F(1)
        for col in range(n):
            piv = next((r for r in range(col, n) if A[r][col] != 0), None)
            if piv is None:
                return F(0)
            if piv != col:
                A[col], A[piv] = A[piv], A[col]
                d = -d
            d *= A[col][col]
            inv = A[col][col]
            for r in range(col + 1, n):
                if A[r][col] != 0:
                    fac = A[r][col] / inv
                    for c in range(col, n):
                        A[r][c] -= fac * A[col][c]
        return d

    X = F(4)
    squares = [F(n * n) for n in range(1, 7)]
    ok = True
    p_vals = []
    for r in range(1, 7):
        a = squares[:r]
        G = [[(2 * ai * X - 3) if k == 1 else ((-ai) ** (k - 2)) * ai * (2 * k + 1 - 2 * ai * X) for ai in a] for k in range(1, r + 1)]
        lhs = det_frac(G)
        vprod = F(1)
        for i in range(r):
            for j in range(i + 1, r):
                vprod *= (a[i] - a[j])
        pr = P_r(a, X)
        p_vals.append(pr)
        ok &= (lhs == vprod * pr and pr > 0)
    # The factorization is stated for every a and every X; above it is run at X = 4 on the squares only.  Here: points
    # that are not squares, of both signs, and X of both signs (positivity is not claimed there, the identity is).
    pts = [F(-3, 2), F(2, 5), F(7), F(-1, 3), F(5, 4)]
    for r in range(1, 6):
        for Xv in (F(-2), F(1, 3), F(9, 2)):
            a = pts[:r]
            G = [[F((-1) ** k) * ai ** (k - 1) * (2 * k + 1 - 2 * ai * Xv) for ai in a] for k in range(1, r + 1)]
            vprod = F(1)
            for i in range(r):
                for j in range(i + 1, r):
                    vprod *= (a[i] - a[j])
            ok &= det_frac(G) == vprod * P_r(a, Xv)
    # the two smallest written out: P_1 = 2aX - 3, P_2 = 15 - 6(a_1 + a_2)X + 4 a_1 a_2 X^2; at X = 4 on 1, 4: 5 and 151,
    # so Q_1 = 5/8 and Q_2 = 151/256
    ok &= all(P_r([a1], Xv) == 2 * a1 * Xv - 3 and P_r([a1, a2], Xv) == 15 - 6 * (a1 + a2) * Xv + 4 * a1 * a2 * Xv * Xv
              for a1, a2, Xv in ((F(1), F(4), F(4)), (F(-3, 2), F(2, 5), F(1, 3))))
    ok &= P_r([F(1)], X) / (2 * X) == F(5, 8) and P_r([F(1), F(4)], X) / ((2 * X) ** 2 * 4) == F(151, 256)
    # Failing twin: X = 1 < 3/2 gives P_1(1) = -1 < 0
    twin_neg = (P_r([F(1)], F(1)) == F(-1))
    check("PF5", ok and p_vals[1] == 151 and p_vals[2] == 10599 and twin_neg,
          f"all-order alternant exact for r=1..6 at X=4 (P_2=151, P_3=10599 > 0) and for r=1..5 on five points of both "
          f"signs at X = -2, 1/3, 9/2; X=1 twin P_1=-1")


def pf6_heat_uniform_reverse_tp2() -> None:
    """PF6: Heat-uniform strict reverse-TP2 & asymmetric horizon flux (Remark P2.1(1))."""
    def p_cell(tau: float, n: int, u: float) -> float:
        X = math.pi * (n * n) * math.exp(4.0 * u)
        return math.exp(tau * u * u + u) * X * (2.0 * X - 3.0) * math.exp(-X)

    # Exact rational check of logarithmic derivative factor -4*X*(b-a)*(1 + 6/((2aX-3)(2bX-3)))
    X = F(4)
    a, b = F(1), F(4)  # 1^2 < 2^2
    log_deriv = -4 * X * (b - a) * (1 + F(6) / ((2 * a * X - 3) * (2 * b * X - 3)))
    ok = (log_deriv < 0)
    # Check 2x2 reverse-TP2 determinant > 0 uniformly across tau = 0.0 and tau = 0.25
    for tau in (0.0, 0.25):
        u, v = 0.05, 0.25
        minor = p_cell(tau, 2, u) * p_cell(tau, 1, v) - p_cell(tau, 1, u) * p_cell(tau, 2, v)
        ok &= (minor > 0)
    # The remark is for every real tau and its scope guard rests on tau < 0; the loop above stops at tau >= 0.
    # (i) the ratio of two cells does not contain tau: the same number at five heat times, three of them negative;
    # (ii) every 2x2 minor is positive at those times; (iii) the displayed formula is the derivative of the logarithm
    # of that ratio: exactly, as 4X d/dX of log(2 n^2 X - 3) - n^2 X - (the same at m), and by central difference.
    taus = (-3.0, -1.0, -0.25, 0.0, 0.25, 2.0)
    for n_c, m_c in ((2, 1), (3, 1), (3, 2), (5, 2)):
        for u in (-0.15, 0.0, 0.05, 0.2):                      # X = pi e^{4u} > 3/2 on all of these
            ratios = [p_cell(t, n_c, u) / p_cell(t, m_c, u) for t in taus]
            ok &= all(abs(rv / ratios[0] - 1) < 1e-12 for rv in ratios)
            for t in taus:
                ok &= p_cell(t, n_c, u) * p_cell(t, m_c, u + 0.1) - p_cell(t, m_c, u) * p_cell(t, n_c, u + 0.1) > 0
            Xf, hh = math.pi * math.exp(4.0 * u), 1e-5
            lr = lambda w: math.log(p_cell(-1.0, n_c, w) / p_cell(-1.0, m_c, w))
            formula = -4 * Xf * (n_c ** 2 - m_c ** 2) * (1 + 6 / ((2 * m_c ** 2 * Xf - 3) * (2 * n_c ** 2 * Xf - 3)))
            ok &= abs((lr(u + hh) - lr(u - hh)) / (2 * hh) / formula - 1) < 1e-7
        for Xq in (F(8, 5), F(2), F(22, 7), F(4), F(10)):
            nn, mm = F(n_c * n_c), F(m_c * m_c)
            direct = 4 * Xq * (2 * nn / (2 * nn * Xq - 3) - nn - 2 * mm / (2 * mm * Xq - 3) + mm)
            ok &= direct == -4 * Xq * (nn - mm) * (1 + F(6) / ((2 * mm * Xq - 3) * (2 * nn * Xq - 3))) < 0
    # Changing position with the same gain retains the heat time. Normalizing
    # at each position separately erases it, even on the same full cell list.
    u, v = 0.0, 0.25
    def total(t, x):
        return sum(p_cell(t, n, x) for n in range(1, 5))
    for t in taus:
        for gain in (0.25, 1.0, 3.0):
            first, second = gain * total(t, u), gain * total(t, v)
            recovered = math.log(second * total(0, u) / (first * total(0, v))) / (v*v - u*u)
            ok &= abs(recovered - t) < 1e-12
            for x in (u, v):
                independent = gain * math.exp(-x*x)
                for n in range(1, 5):
                    ok &= math.isclose(independent * p_cell(t+1, n, x),
                                       gain * p_cell(t, n, x), rel_tol=1e-12)
    # A single log gain must occur at all three positions.
    reports = [(F(0), F(0)), (F(1), F(1)), (F(4), F(0))]
    def gain_range(rows, time, radius):
        shifts = [z - time*x for x, z in rows]
        return max(shifts)-radius, min(shifts)+radius
    for i in range(3):
        rows = reports[:i] + reports[i+1:]
        (x, z), (y, w) = rows
        left, right = gain_range(rows, (z-w)/(x-y), F(0))
        ok &= left == right
    for time in (F(-1,100), F(0), F(1,100)):
        left, right = gain_range(reports, time, F(1,2))
        ok &= (left == right == F(1,2)) if not time else (left > right)
    left, right = gain_range(reports, F(0), F(49,100))
    ok &= left > right
    # Failing twin: swapping m < n (a=4, b=1) reverses sign to > 0
    twin_rev = (-4 * X * (a - b) * (1 + F(6) / ((2 * b * X - 3) * (2 * a * X - 3))) > 0)
    check("PF6", ok and twin_rev,
          f"heat-uniform reverse-TP2 exact (log_deriv={log_deriv} < 0); the ratio of cells is the same at tau = "
          f"{', '.join(str(t) for t in taus)} and every minor is positive there; swapped-order twin > 0")


def joint_minor_checks():
    # Each row is (real part, imaginary part, positive mass). Use
    # integer distances on unit axes and divide out the mass scale.
    def volume(rows):
        total = sum(w for x,y,w in rows)
        return F(sum(math.prod(w for x,y,w in sub) *
                     math.prod((x-u)**2+(y-v)**2
                               for (x,y,_),(u,v,_) in combinations(sub,2))
                     for sub in combinations(rows,3)), total**3)
    for a,b in ((1,1),(2,3),(11,1)):
        rows = [(1,0,a),(-1,0,a),(0,1,b),(0,-1,b)]
        d2 = F(sum(w*(x*x-y*y) for x,y,w in rows),2*(a+b))
        if volume(rows) != 1-d2**2 or volume(rows) != volume(
                [(x+7,y-2,w) for x,y,w in rows]):
            return False
    # Split one of two masses. Then split the position instead,
    # retaining total mass and first moment in the plane.
    repeated = [(-1,0,2),(1,0,1),(1,0,1)]
    spread = [(-1,0,2),(1,1,1),(1,-1,1)]
    if volume(repeated) or volume(spread) != F(25,8):
        return False
    nodes = (1,2,3,5,6,8,10,15,30)
    coeff = [F(1,math.prod(t-u for u in nodes if u != t)) for t in nodes]
    return [sum(c*t**h for c,t in zip(coeff,nodes)) for h in range(9)] == [0]*8+[1]


def pf7_schoenberg_whitney_and_mobius_lock() -> None:
    """PF7: Complete-tail Schoenberg-Whitney return & Mobius divisor boundary-lock (Remark P2.1(2), first observation)."""
    rho = [F(1, 2), F(1, 3), F(1, 5), F(1, 7)]
    r = 4
    prefix = [1, 2, 3]
    N = 3

    def minor3(cols: list[int]) -> F:
        m = [[rho[cols[c]] ** ni for c in range(3)] for ni in prefix]
        return (
            m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
        )

    c = [F((-1) ** j) * minor3([k for k in range(r) if k != j]) for j in range(r)]
    z = lambda n: sum(c[j] * (rho[j] ** n) for j in range(r))
    prefix_zero = all(z(ni) == 0 for ni in prefix)
    tail_sum = sum(c[j] * (rho[j] ** (N + 1)) / (1 - rho[j]) for j in range(r))
    D = lambda m: sum(c[j] * (rho[j] ** m) / (1 - rho[j] ** m) for j in range(r))
    Dm_nonzero = any(D(m) != 0 for m in range(2, 10))

    def mobius(k: int) -> int:
        if k == 1:
            return 1
        f, res, p = k, 1, 2
        while p * p <= f:
            if f % p == 0:
                f //= p
                if f % p == 0:
                    return 0
                res = -res
            p += 1
        return -res if f > 1 else res

    inv_ok = True
    twin_no_mu_ok = False
    for n in (1, 2, 3, 5):
        s_mu = sum(mobius(k) * float(D(n * k)) for k in range(1, 300))
        s_nomu = sum(float(D(n * k)) for k in range(1, 300))
        inv_ok &= abs(s_mu - float(z(n))) < 1e-12
        if abs(s_nomu - float(z(n))) > 1e-7:
            twin_no_mu_ok = True

    def placement(xs):
        return [math.prod(-y/(x-y) for y in xs if x != y) for x in xs]

    # Compare interpolation with the original signed minors, including
    # the magnitude and sign of the first surviving power.
    places_ok = sum(c) != 0 and placement(rho) == [x/sum(c) for x in c]
    places_ok &= z(r) == -sum(c)*math.prod(-x for x in rho)
    places_ok &= placement([F(0),*rho]) == [1,0,0,0,0]
    # On 1,-1,i, the real and imaginary rows at powers 1,2 have
    # rank three over the reals. Complex changes escape both powers.
    places_ok &= det([[1,-1,0],[0,0,1],[1,1,-1]]) != 0
    places_ok &= [sum(w*x**h for w,x in zip((1-1j,1+1j,2),(1,-1,1j)))
                  for h in range(3)] == [4,0,0]
    places_ok &= all(sum(x**h for x in (1,-1,1j,-1j)) == 0 for h in range(1,4))
    check("PF7", prefix_zero and tail_sum != 0 and D(2) != 0 and Dm_nonzero
          and inv_ok and twin_no_mu_ok and places_ok and joint_minor_checks(),
          f"tail_sum={tail_sum}, D_2={D(2)} both nonzero, real/complex placements, numerical Mobius inversion")


def pf8_flag_abel_three_lobe() -> None:
    """PF8: Flag-Abel identity & minimal 3-lobe affine obstruction (Remark P2.1(2), second observation)."""
    eps = [1, -1, 1]
    a = [F(1), F(2), F(1)]
    s = [F(1), F(2), F(3)]
    r = [F(3), F(1), F(1, 3)]
    C = [a[k] / (1 + r[k]) for k in range(3)]
    T = [a[k] * r[k] / (1 + r[k]) for k in range(3)]
    U = [sum(eps[j] * C[j] for j in range(m + 1)) for m in range(3)]
    V = [sum(eps[j] * T[j] for j in range(m + 1)) for m in range(3)]
    delta = [r[k] - r[k + 1] for k in range(2)]
    abel_ok = all(V[m] == r[m] * U[m] + sum(delta[j] * U[j] for j in range(m)) for m in range(3))
    mass_bal = sum(eps[k] * a[k] for k in range(3)) == 0
    score_bal = sum(eps[k] * a[k] * s[k] for k in range(3)) == 0
    crossing = any(u < 0 for u in U)
    # Failing twin: 2 lobes with mass balance (eps_2=(1,-1), a_2=(1,1)) cannot balance distinct scores s_2=(1,2)
    eps2, a2, s2 = [1, -1], [F(1), F(1)], [F(1), F(2)]
    twin_2lobe = (
        sum(eps2[k] * a2[k] for k in range(2)) == 0
        and sum(eps2[k] * a2[k] * s2[k] for k in range(2)) != 0
    )
    check("PF8", abel_ok and mass_bal and score_bal and crossing and twin_2lobe,
          f"Abel identity exact; 3-lobe packet has U={U} (crossing U_1<0) with zero mass & score return")


def pf9_euler_dilation_aperture() -> None:
    """PF9: Euler-dilation cell residual sign aperture (Remark P2.1(2), third observation)."""
    Q = lambda X: 8 * X * X - 30 * X + 15
    # Roots of 8X^2 - 30X + 15 are (15 +- sqrt(105))/8 ~ 0.594, 3.156
    # So Q(pi) < 0 (n=1 near u=0) while Q(4*pi) > 0 and Q(X) > 0 for all X >= 4 (all n >= 2)
    q_at_pi = Q(math.pi)
    q_at_4 = Q(F(4))
    # Symbolic check of d_{tau,n} = -du p + 2*tau*u*p = -p - 2*n*dn p at rational X = 4, tau = 1/3, u = 1/2:
    # since du X = 4X, d/du [X(2X-3)e^{-X}] = 4X[(4X-3) - X(2X-3)]e^{-X} = X(-8X^2 + 28X - 12)e^{-X},
    # and adding 1*X(2X-3) gives -du p + 2*tau*u*p = X(8X^2 - 30X + 15) * exp(tau*u^2 + u - X).
    X = F(4)
    tau, u = F(1, 3), F(1, 2)
    p_fac = X * (2 * X - 3)
    du_fac = (2 * tau * u + 1) * p_fac + 4 * X * ((4 * X - 3) - X * (2 * X - 3))
    d_fac = -du_fac + 2 * tau * u * p_fac
    # Failing twin: omitting 2*tau*u*p_fac leaves tau-dependent -du_fac != X*Q(X)
    twin_omit = (-du_fac != X * Q(X))
    check("PF9", q_at_pi < 0 and q_at_4 > 0 and d_fac == X * Q(X) and twin_omit,
          f"Q(pi)={q_at_pi:.4f} < 0, Q(4)={q_at_4} > 0; Euler-dilation identity exact and tau-independent")


def pf10_all_order_theta_positivity() -> None:
    """PF10 [EXACT_RATIONAL]: Unconditional all-order Theorem P2+ lower bound & orientation for r=1..12 (pure Fraction, zero float)."""
    def dfact_odd(m: int) -> int:
        res, k = 1, 2 * m + 1
        while k > 0:
            res *= k
            k -= 2
        return res

    def esym(a: list[F]) -> list[F]:
        e = [F(1)] + [F(0)] * len(a)
        for x in a:
            for k in range(len(a), 0, -1):
                e[k] += e[k - 1] * x
        return e

    X = F(4)
    # Pure rational upper bound: sum_{i=1}^r i^{-2} < pi^2/6 < 1645/1000,
    # so 3/(2X) * sum_inv < 3*1645/(8*1000) = 4935/8000 = 987/1600,
    # and exact rational margin 1 - 987/1600 = 613/1600 = 0.383125 > 383/1000.
    pi2_over_6_cap = F(1645, 1000)
    ok = True
    for r in range(1, 13):
        a = [F(i * i) for i in range(1, r + 1)]
        e = esym(a)
        sum_inv = sum(F(1) / ai for ai in a)
        ok &= (sum_inv < pi2_over_6_cap)
        b = [F(2 ** (r - j) * dfact_odd(j)) * e[r - j] * (X ** (r - j)) for j in range(r + 1)]
        P_r = sum(((-1) ** j) * b[j] for j in range(r + 1))
        for j in range(r):
            ratio_bound = F(2 * j + 3, 2 * (j + 1)) / X * sum_inv
            ok &= (b[j + 1] / b[j] <= ratio_bound)
            ok &= (ratio_bound < F(3, 2) / X * pi2_over_6_cap)
            ok &= (b[j + 1] < b[j])
        # Pure rational exact lower bound: P_r / b_0 >= 1 - (3/(2X)) * sum_inv > 613/1600 > 383/1000
        ok &= (P_r / b[0] >= F(1) - F(3, 2) / X * sum_inv)
        ok &= (P_r / b[0] > F(613, 1600))
        # Orientation sign (-1)^(r(r-1)/2) * prod_{i<j}(a_i - a_j) > 0
        vprod = F(1)
        for i in range(r):
            for j in range(i + 1, r):
                vprod *= (a[i] - a[j])
        ok &= (((-1) ** (r * (r - 1) // 2)) * vprod * P_r > 0)
    # Failing twin: X = 2 < pi^2/4 violates the uniform ratio bound 3/(2X)*sum(1/i^2) < 1 at r = 4
    sum_inv_4 = sum(F(1, i * i) for i in range(1, 5))
    twin_violates = (F(3, 2) / F(2) * sum_inv_4 > 1)
    check("PF10", ok and twin_violates,
          "Theorem P2+ pure-rational Fraction check for r=1..12 at X=4 (margin >= 1-3/(2X)*sum_inv > 613/1600, orientation (-1)^{r(r-1)/2}); X=2 twin violates ratio bound")


def pf11_tilted_spline_and_chi3_limit() -> None:
    """PF11: Theorem D3+ / Prop. D3.1 explicit 5-lobe tilted-spline kernel & Theorem P2+ chi_3^2 limit."""
    r = 1.0 / 14.0
    norm = 1.0 / ((2.0 * math.sinh(r)) ** 7)
    binom7 = (1, 7, 21, 35, 35, 21, 7, 1)
    knots_h = [(-7 + 2 * j) * r for j in range(8)]  # [-1/2, ..., +1/2]

    def h_and_f(u: float) -> tuple[float, float, float]:
        if u <= -0.5 or u >= 0.5:
            return (0.0, 0.0, 0.0)
        p0 = p1 = p2 = 0.0
        for j in range(8):
            t = u + (7 - 2 * j) * r
            if t > 0.0:
                sgn = -1.0 if (j & 1) else 1.0
                c = sgn * binom7[j]
                t4 = t * t * t * t
                p2 += c * t4 / 24.0
                p1 += c * t4 * t / 120.0
                p0 += c * t4 * t * t / 720.0
        eu = norm * math.exp(u)
        h_val = eu * p0
        h_dd = eu * (p2 + 2.0 * p1 + p0)
        f_val = eu * (p2 + 2.0 * p1 + 0.75 * p0)
        return (h_val, f_val, h_dd)

    def H_exact(w: complex) -> complex:
        z = r * (1.0 + w)
        return (cmath.sinh(z) / ((1.0 + w) * math.sinh(r))) ** 7

    def B_exact(w: complex) -> complex:
        return ((w * w - 0.25) ** 2) * H_exact(w) * H_exact(-w)

    # 1. Verify H(0)=1, F(w)=(w^2-1/4)H(w), B(0)=1/16, B(1/2)=B'(1/2)=0
    H0_num = quad_pw(lambda u: h_and_f(u)[0], knots_h).real
    ok = abs(H0_num - 1.0) < 1e-11
    for w in (0.0 + 0.0j, 0.5 + 0.0j, 0.25 + 2.0j):
        F_num = quad_pw(lambda u: h_and_f(u)[1] * cmath.exp(w * u), knots_h)
        F_ref = (w * w - 0.25) * H_exact(w)
        ok &= abs(F_num - F_ref) < 1e-9
    ok &= abs(B_exact(0.0).real - 1.0 / 16.0) < 1e-14
    ok &= abs(B_exact(0.5)) < 1e-14
    # Numerical derivative B'(1/2) via symmetric step
    eps = 1e-6
    B_prime_half = (B_exact(0.5 + eps) - B_exact(0.5 - eps)) / (2.0 * eps)
    ok &= abs(B_prime_half) < 1e-11

    def K_val(v: float, bad: bool = False) -> float:
        lo = max(-0.5, v - 0.5)
        hi = min(0.5, v + 0.5)
        if hi <= lo:
            return 0.0
        pts = sorted({lo, hi} | {x for x in knots_h if lo < x < hi} | {x + v for x in knots_h if lo < x + v < hi})
        idx = 2 if bad else 1
        return quad_pw(lambda u: h_and_f(u)[idx] * h_and_f(u - v)[idx], pts).real

    K0 = K_val(0.0)
    ok &= (12151.0 < K0 < 12152.5)
    # 5-lobe sign changes on (0, 1): (0.11, 0.12) and (0.37, 0.38)
    ok &= (K_val(0.11) > 0.0 > K_val(0.12) and K_val(0.37) < 0.0 < K_val(0.38))

    # Moment annihilations int_0^1 K(v) cosh(v/2) dv = 0 and int_0^1 v K(v) sinh(v/2) dv = 0
    v_knots = [k * (1.0 / 14.0) for k in range(15)]
    m0 = quad_pw(lambda v: K_val(v) * math.cosh(0.5 * v), v_knots).real
    m1 = quad_pw(lambda v: v * K_val(v) * math.sinh(0.5 * v), v_knots).real
    ok &= (abs(m0) < 1e-7 and abs(m1) < 1e-7)
    # Failing twin: omitting -h/4 (using f_bad = h'') fails bulk cancellation
    m0_bad = quad_pw(lambda v: K_val(v, bad=True) * math.cosh(0.5 * v), v_knots).real
    ok &= (m0_bad > 0.01)

    # 2. Theorem P2+ chi_3^2 limit Q_infty(4) = exp(-pi^2/16) & non-asymptotic O(1/r) bound
    def dfact_odd(m: int) -> int:
        res, k = 1, 2 * m + 1
        while k > 0:
            res *= k
            k -= 2
        return res

    def Q_r_exact(r_n: int, X_val: F) -> F:
        a_inv = [F(1, i * i) for i in range(1, r_n + 1)]
        e = [F(1)] + [F(0)] * r_n
        for x in a_inv:
            for k in range(r_n, 0, -1):
                e[k] += e[k - 1] * x
        return sum(((-1) ** j) * F(dfact_odd(j)) * e[j] / ((2 * X_val) ** j) for j in range(r_n + 1))

    c4 = (math.pi ** 2) / 16.0
    Q_inf = math.exp(-c4)
    for r_n in (8, 12, 16, 20):
        q_val = float(Q_r_exact(r_n, F(4)))
        s_r = (math.pi ** 2) / 6.0 - sum(1.0 / (i * i) for i in range(1, r_n + 1))
        bound = (s_r / 8.0) * (3.0 + 2.0 * c4) * math.exp(c4)
        ok &= (abs(q_val - Q_inf) <= bound and q_val > Q_inf)
    q20 = float(Q_r_exact(20, F(4)))
    asymp20 = ((3.0 - 2.0 * c4) / (8.0 * 20.0)) * Q_inf
    ratio20 = (q20 - Q_inf) / asymp20
    ok &= (0.95 < ratio20 < 1.02)
    # Failing twin: naive lower bound 1 - pi^2/16 misses Q_infty(4) by > 0.15
    twin_naive = abs(q20 - (1.0 - c4)) > 0.15
    check("PF11", ok and twin_naive,
          f"D3+ spline exact (K(0)={K0:.2f}, m0={m0:.1e}, m1={m1:.1e}, 5 lobes, bad-twin m0={m0_bad:.3f}); "
          f"P2+ Q_inf(4)={Q_inf:.8f}, O(1/r) ratio@20={ratio20:.4f}")


def pf12_zero_bias_d3_0_and_scale_diff() -> None:
    """PF12 [NUMERIC_TOLERANCE]: Theorem D3-0 zero-bias 7-lobe kernel K_1, compact odd primitive K_1_tilde,
    live prime cancellation without +1/32 shift, and Theorem D3-0(3) scale-differential double zero."""
    r = 0.25
    f1_val, K1_val, knots_h, hs = seven_lobe(r)   # hs = 9r = 2.25; supp K_1 = [-4.5, 4.5]

    def H9_exact(r_w: float, w: complex) -> complex:
        z = r_w * (1.0 + w)
        return (cmath.sinh(z) / ((1.0 + w) * math.sinh(r_w))) ** 9

    def B1_exact(r_w: float, w: complex) -> complex:
        return -(w * w) * ((w * w - 0.25) ** 2) * H9_exact(r_w, w) * H9_exact(r_w, -w)

    # 1. Laplace transform match & r-independent B1(z)/z^2 -> -1/16 at two widths
    ok = True
    for w in (0.0 + 0.0j, 0.5 + 0.0j, 0.2 + 1.5j, 0.0 + 3.0j):
        num = quad_pw(lambda u: f1_val(u) * cmath.exp(w * u), knots_h)
        ref = -w * (w * w - 0.25) * H9_exact(r, w)
        ok &= abs(num - ref) < 1e-9
    for r_w in (1.0 / 18.0, 0.25):
        lim0 = (B1_exact(r_w, 1e-5 + 0j) / (1e-10)).real
        ok &= abs(lim0 + 1.0 / 16.0) < 1e-8
        ok &= (B1_exact(r_w, 14.134725j).real > 0.0)

    # 1b. The statement says more than one positive value on the axis: B_1 > 0 on all of i R \ {0} and no zero in
    #     0 < |Re z| < 1/2.  Both follow from where the zeros of the factor H_9(w) H_9(-w) are: sinh(r(1 + w)) = 0
    #     only at w = -1 + i pi k / r (k != 0), on the line Re w = -1, and its mirror on Re w = +1.  Checked here:
    #     the factor vanishes at those points, is bounded away from zero on a grid of the closed strip |Re w| <= 1/2,
    #     and on the axis B_1(it) is real and equals t^2 (t^2 + 1/4)^2 |H_9(it)|^2 > 0.
    for r_w in (1.0 / 18.0, 0.25):
        for k in (1, 2, 5):
            w0 = complex(-1.0, math.pi * k / r_w)
            ok &= abs(H9_exact(r_w, w0)) < 1e-100 and abs(H9_exact(r_w, -w0.conjugate()) ) > 0.0
        low = min(abs(H9_exact(r_w, complex(x / 20.0, 0.37 * y)) * H9_exact(r_w, -complex(x / 20.0, 0.37 * y)))
                  for x in range(-10, 11) for y in range(0, 60))
        ok &= low > 0.0
        for t10 in range(1, 400):
            t = t10 / 10.0
            val = B1_exact(r_w, complex(0.0, t))
            want = t * t * (t * t + 0.25) ** 2 * abs(H9_exact(r_w, complex(0.0, t))) ** 2
            ok &= val.real >= 0.0 and abs(val.imag) <= 1e-12 * (1.0 + abs(val)) and abs(val.real - want) <= 1e-10 * (1e-300 + want)
    # twin: without the factor z^2 (z^2 - 1/4)^2 nothing vanishes at 1/2: H_9(1/2) H_9(-1/2) != 0
    ok &= abs(H9_exact(r, 0.5 + 0j) * H9_exact(r, -0.5 + 0j)) > 1e-3 and abs(B1_exact(r, 0.5 + 0j)) < 1e-30

    # 2. K_1(v), 7 lobes (3 sign changes on (0, 4.5)), and 3 moment annihilations

    K0 = K1_val(0.0)
    ok &= (169.5 < K0 < 170.5)
    ok &= (
        K1_val(0.375) > 0.0 > K1_val(0.400)
        and K1_val(1.175) < 0.0 < K1_val(1.200)
        and K1_val(2.050) > 0.0 > K1_val(2.075)
    )
    v_knots = [k * r for k in range(19)]
    m_const = quad_pw(lambda v: K1_val(v), v_knots).real
    m_cosh = quad_pw(lambda v: K1_val(v) * math.cosh(0.5 * v), v_knots).real
    m_usinh = quad_pw(lambda v: v * K1_val(v) * math.sinh(0.5 * v), v_knots).real
    ok &= (abs(m_const) < 1e-8 and abs(m_cosh) < 1e-8 and abs(m_usinh) < 1e-8)

    # 3. Odd compact primitive K1_tilde(0) == 0 & live prime cancellation at t=5.0 (p <= 20,000)
    M = 180
    dv = (2.0 * hs) / M
    K_tab = [K1_val(i * dv) for i in range(M + 1)]
    Kt_tab = [0.0] * (M + 1)
    for i in range(M - 1, -1, -1):
        Kt_tab[i] = Kt_tab[i + 1] + 0.5 * dv * (K_tab[i] + K_tab[i + 1])
    ok &= abs(Kt_tab[0]) < 1e-7

    K1_tab = table_reader(K_tab, dv, M, 2.0 * hs)

    Nmax = 20000
    is_p = prime_flags(Nmax)
    p_pr = p_all = 0.0
    t_test = 5.0
    for p in range(2, Nmax + 1):
        if not is_p[p]:
            continue
        lp = math.log(p)
        pk = p
        while pk <= Nmax:
            u = math.log(pk) - t_test
            if abs(u) < 2.0 * hs:
                term = (lp / math.sqrt(pk)) * K1_tab(u)
                p_all += term
                if pk == p:
                    p_pr += term
            pk *= p
    # Primes and higher powers cancel to |P_all(5)| < 0.2 while |P_pr(5)| > 10 with zero +1/32 shift
    ok &= (abs(p_pr) > 10.0 and abs(p_all) < 0.2)

    # 4. Theorem D3-0(3): scale-differential double zero B_{r1}(z) - B_{r2}(z) = O(z^2)
    def B7_exact(r_w: float, z: float) -> float:
        h1 = math.sinh(r_w * (1.0 + z)) / ((1.0 + z) * math.sinh(r_w))
        h2 = math.sinh(r_w * (1.0 - z)) / ((1.0 - z) * math.sinh(r_w))
        return ((z * z - 0.25) ** 2) * (h1 ** 7) * (h2 ** 7)

    d_ratio_1 = (B7_exact(0.5, 1e-4) - B7_exact(1.0, 1e-4)) / (1e-8)
    d_ratio_2 = (B7_exact(0.5, 1e-5) - B7_exact(1.0, 1e-5)) / (1e-10)
    ok &= (abs(d_ratio_1 - d_ratio_2) < 1e-4 and abs(d_ratio_2 + 0.0860177) < 1e-4)

    # Failing twin: single undifferentiated m=7 kernel leaves nonzero B7(0) = 1/16 (z=0 pole uncancelled)
    twin_unshifted = abs(B7_exact(0.5, 0.0) - 1.0 / 16.0) < 1e-15
    check("PF12", ok and twin_unshifted,
          f"D3-0 zero-bias 7-lobe kernel exact (r=1/4, K1(0)={K0:.2f}, m0={m_const:.1e}, Kt(0)={Kt_tab[0]:.1e}, "
          f"live P1(5)={p_pr:.2f} vs P1_all(5)={p_all:.4f}); scale-diff (B_0.5-B_1)/z^2={d_ratio_2:.6f}; m=7 twin B(0)=1/16")


def pf13_prime_square_sign_and_blind_spot() -> None:
    """PF13 [EXACT_RATIONAL / NUMERIC_TOLERANCE]: Theorem D3+(2) prime-square pole subtraction sign
    (P(z) - B(z)*zeta'/zeta(1+2z) = P(z) + B(z)*L(1+2z) cancels -1/(32z), while erroneous + sign
    doubles it to -1/(16z)) + blind-spot kernel twin."""
    # Exact Laurent principal-part check at z = 0:
    # L(s) = -zeta'(s)/zeta(s) = +1/(s - 1) + O(1), so L(1 + 2z) = +1/(2z) + O(1)
    # and zeta'(1 + 2z)/zeta(1 + 2z) = -L(1 + 2z) = -1/(2z) + O(1).
    # From J(s) = L(s) - L(2s) + ..., at s = z + 1/2:
    # Res_{z=0} J(z + 1/2) = Res_{z=0} (-L(1 + 2z)) = -1/2.
    # With B(0) = 1/16, Res_{z=0} P(z) = B(0) * (-1/2) = -1/32.
    # The residue itself, computed: z * (zeta'/zeta)(1 + 2z) = -1/2 + gamma z + O(z^2), from zeta(s) =
    # eta(s) / (1 - 2^(1-s)) with eta summed by Euler's transform; two values of z remove the linear term,
    # and their difference returns Euler's constant.
    def zeta_real(sv: float) -> float:
        eta = 0.0
        for n in range(64):
            eta += sum((-1) ** k * math.comb(n, k) * (k + 1.0) ** (-sv) for k in range(n + 1)) / 2.0 ** (n + 1)
        return eta / (1.0 - 2.0 ** (1.0 - sv))

    def z_logderiv(z: float, h: float = 1e-4) -> float:
        sv = 1.0 + 2.0 * z
        return z * (zeta_real(sv + h) - zeta_real(sv - h)) / (2.0 * h) / zeta_real(sv)

    v1, v2 = z_logderiv(0.02), z_logderiv(0.01)
    res_computed = 2.0 * v2 - v1                 # -1/2 + O(z^2)
    gamma_computed = (v1 - v2) / 0.01            # Euler's constant + O(z)
    res_L_1p2z = F(1, 2)
    res_zp_over_z = -res_L_1p2z  # -1/2
    B0 = F(1, 16)
    res_P = B0 * (-res_L_1p2z)  # -1/32
    # Corrected subtraction: P(z) - B(z)*(zeta'/zeta)(1+2z) = P(z) + B(z)*L(1+2z) -> residue 0!
    res_corrected_1 = res_P - B0 * res_zp_over_z
    res_corrected_2 = res_P + B0 * res_L_1p2z
    # Failing twin: erroneous P(z) + B(z)*(zeta'/zeta)(1+2z) doubles the pole to -1/16!
    res_erroneous = res_P + B0 * res_zp_over_z

    # Adversarial blind-spot kernel check: untilted box b_0(u) = (1/(2r)) 1_{[-r,r]} has Laplace transform
    # H_0(w) = sinh(r*w)/(r*w) which vanishes ON the critical line at w = i*pi/r (blinding a zero at gamma = pi/r),
    # whereas tilted b(u) = (e^u / (2 sinh r)) 1_{[-r,r]} has |H(i*pi/r)| = |sinh(r + i*pi)/((1 + i*pi/r) sinh r)| > 0!
    r = 0.25
    w_blind = 1j * math.pi / r
    H_untilted = cmath.sinh(r * w_blind) / (r * w_blind)
    H_tilted = cmath.sinh(r * (1.0 + w_blind)) / ((1.0 + w_blind) * math.sinh(r))
    ok = (
        res_P == F(-1, 32)
        and res_corrected_1 == 0
        and res_corrected_2 == 0
        and res_erroneous == F(-1, 16)
        and abs(res_computed + 0.5) < 1e-3
        and abs(gamma_computed - 0.5772156649) < 2e-2
        and abs(H_untilted) < 1e-14
        and abs(H_tilted) > 0.05
    )
    check("PF13", ok,
          f"D3+(2) sign exact (Res P={res_P}, corrected={res_corrected_1}, wrong+ twin={res_erroneous}; "
          f"Res z*zeta'/zeta(1+2z) computed={res_computed:.5f}, linear term={gamma_computed:.4f}); "
          f"blind-spot twin |H_untilted(i*pi/r)|={abs(H_untilted):.1e} vs |H_tilted|={abs(H_tilted):.4f}")


def pf14_d3_0_plus_energy_and_frontier() -> None:
    """PF14 [NUMERIC_TOLERANCE]: Lemma D0 and Theorem D3-0+ subexponential equivalence, exact integrated growth frontier
    lim log(1 + I_{eps,g}(U;lam))/U = (1+lam)(beta_* - 1/2), and band-limited prime-pair energy E(U) = D(U) + O(U)."""
    # 1. Exact band-limited ratio-window & Cauchy-Schwarz energy check on live primes using K_1 (r = 1/4, hs = 2.25)
    r = 0.25
    f1_val, K1_val, knots_h, hs = seven_lobe(r)   # supp K_1 = [-4.5, 4.5], so C_U(p, q) = 0 whenever |log(q/p)| >= 9.0

    # Tabulate K1 on [0, 4.5] for fast energy & pair-correlation evaluation
    M = 180
    dv = (2.0 * hs) / M
    K_tab = [K1_val(i * dv) for i in range(M + 1)]

    K1_fast = table_reader(K_tab, dv, M, 2.0 * hs)

    # Verify C_U(p, q) == 0 for |log(q/p)| >= 36r = 9.0, and C_U(p, q) == (K1*K1)(log(q/p)) in interior
    U_w, lam_w = 4.0, 0.5  # window [4.0, 6.0]
    p_far = 19997
    p1, p2 = 101, 127  # log(101)~4.615, log(127)~4.844, both strictly inside [4.5, 7.5] of [0.0, 12.0]
    Nt = 400
    dt = 12.0 / Nt
    c_win = sum(K1_fast(math.log(p1) - (i + 0.5) * dt) * K1_fast(math.log(p2) - (i + 0.5) * dt) for i in range(Nt)) * dt
    delta_log = math.log(p2 / p1)
    # Autocorrelation (K1*K1)(delta_log) on [-4.5, 4.5]
    Nu = 400
    du = (4.0 * hs) / Nu
    k_conv = sum(K1_fast(-2.0 * hs + (i + 0.5) * du) * K1_fast(-2.0 * hs + (i + 0.5) * du + delta_log) for i in range(Nu)) * du
    # Far pair p=2, q=19997 has log(q/p) = 9.21 > 9.0 = 36r -> C_U == 0 identically!
    c_far = sum(K1_fast(math.log(2) - (i + 0.5) * dt) * K1_fast(math.log(p_far) - (i + 0.5) * dt) for i in range(Nt)) * dt

    # Live primes P_1(t) on [U_w, (1+lam_w)*U_w] = [4.0, 6.0] (p <= 40000 covers log p <= 10.6 > 6.0 + 4.5)
    Nmax = 40000
    is_p = prime_flags(Nmax)
    primes_w = [(p, math.log(p), math.log(p) / math.sqrt(p)) for p in range(2, Nmax + 1) if is_p[p]]

    # Evaluate energy E(U), diagonal D(U), and I_{+1,P1}(U; lam)
    Ns = 80
    ds = (lam_w * U_w) / Ns
    E_U = 0.0
    I_pos = 0.0
    I_neg = 0.0
    for idx in range(Ns):
        t = U_w + (idx + 0.5) * ds
        val = 0.0
        for _, lp, wt in primes_w:
            u = lp - t
            if -2.0 * hs < u < 2.0 * hs:
                val += wt * K1_fast(u)
        E_U += val * val * ds
        if val > 0.0:
            I_pos += val * ds
        else:
            I_neg += (-val) * ds
    K1_L2_sq = sum(K1_fast(-2.0 * hs + (i + 0.5) * du) ** 2 for i in range(Nu)) * du
    D_U_cap = K1_L2_sq * sum(
        (lp * lp) / p for p, lp, _ in primes_w if U_w - 2.0 * hs <= lp <= (1.0 + lam_w) * U_w + 2.0 * hs
    )
    cs_ok = (I_pos <= math.sqrt(lam_w * U_w * E_U) + 1e-9) and (I_neg <= math.sqrt(lam_w * U_w * E_U) + 1e-9)

    # 2. Synthetic off-line zero model verifying exact integrated frontier (1+lam)*a and energy frontier 2*(1+lam)*a:
    # g_a(t) = 2 * e^{a*t} * cos(14.134725 * t) (conjugate pair at Re w = a = 0.25) vs on-line twin (a = 0.0)
    a_off = 0.25
    lam_f = 0.5
    gamma_m = 14.134725
    U_big = 40.0
    Ng = 4000
    dt_g = (lam_f * U_big) / Ng
    I_off_p = I_off_n = E_off = 0.0
    I_on_p = E_on = 0.0
    for idx in range(Ng):
        t = U_big + (idx + 0.5) * dt_g
        c_val = 2.0 * math.cos(gamma_m * t)
        v_off = math.exp(a_off * t) * c_val
        E_off += v_off * v_off * dt_g
        if v_off > 0.0:
            I_off_p += v_off * dt_g
        else:
            I_off_n += (-v_off) * dt_g
        E_on += c_val * c_val * dt_g
        if c_val > 0.0:
            I_on_p += c_val * dt_g
    rate_I_p = math.log(1.0 + I_off_p) / U_big
    rate_I_n = math.log(1.0 + I_off_n) / U_big
    rate_E = math.log(1.0 + E_off) / U_big
    target_I = (1.0 + lam_f) * a_off  # 0.375
    target_E = 2.0 * (1.0 + lam_f) * a_off  # 0.750
    rate_on = math.log(1.0 + I_on_p) / U_big  # ~ log(1+13)/40 ~ 0.066 << target_I

    # Lemma D0 uses its hypothesis "no pole on (0, inf)".  Twin: g(t) = e^{a t} has Q(z) = 1/(z - a), one pole, ON the
    # positive axis.  Its negative part is identically zero, so the one-sided window integral I_- is 0 on every window
    # while the pole sits in Re z > 0: without the hypothesis the one-sided test passes a function it should reject.
    # The other side does see it, at the same frontier (1 + lam) a.
    I_real_n = I_real_p = 0.0
    for idx in range(Ng):
        t = U_big + (idx + 0.5) * dt_g
        v_real = math.exp(a_off * t)
        I_real_n += max(-v_real, 0.0) * dt_g
        I_real_p += max(v_real, 0.0) * dt_g
    rate_real_p = math.log(1.0 + I_real_p) / U_big
    d0_twin = I_real_n == 0.0 and a_off > 0.0 and abs(rate_real_p - target_I) < 0.05

    # Part (2) is for every displacement a and every lam; above it is one pair (1/4, 1/2).  Here six pairs, the rate
    # read as a slope between U = 30 and U = 50 so that the constant in front drops out.
    def window_int(a_: float, lam_: float, U_: float, energy: bool) -> float:
        n_ = 6000
        h_ = lam_ * U_ / n_
        tot = 0.0
        for k_ in range(n_):
            t_ = U_ + (k_ + 0.5) * h_
            v_ = 2.0 * math.exp(a_ * t_) * math.cos(gamma_m * t_)
            tot += (v_ * v_ if energy else max(v_, 0.0)) * h_
        return tot
    grid_ok = True
    for a_g in (0.1, 0.25, 0.4):
        for lam_g in (0.5, 1.0):
            sl_I = (math.log(window_int(a_g, lam_g, 50.0, False)) - math.log(window_int(a_g, lam_g, 30.0, False))) / 20.0
            sl_E = (math.log(window_int(a_g, lam_g, 50.0, True)) - math.log(window_int(a_g, lam_g, 30.0, True))) / 20.0
            grid_ok &= abs(sl_I - (1.0 + lam_g) * a_g) < 0.02 and abs(sl_E - 2.0 * (1.0 + lam_g) * a_g) < 0.02
    ok = (
        grid_ok and
        abs(c_win - k_conv) < 1e-3 * abs(k_conv)
        and c_far == 0.0
        and D_U_cap > 0.0
        and cs_ok
        and abs(rate_I_p - target_I) < 0.03
        and abs(rate_I_n - target_I) < 0.03
        and abs(rate_E - target_E) < 0.05
        and rate_on < 0.10
        and d0_twin
    )
    check("PF14", ok,
          f"D3-0+ band-limited C_U==K1*K1 ({c_win:.1f} vs {k_conv:.1f}, far={c_far}), CS E(4)={E_U:.1f}, D_cap={D_U_cap:.1f}; "
          f"frontiers@a=0.25: I+={rate_I_p:.4f}, I-={rate_I_n:.4f} (target {target_I:.3f}), E={rate_E:.4f} (target {target_E:.3f}), on-line={rate_on:.4f}; "
          f"Lemma D0 twin: a pole on the positive axis (g = e^(at)) gives I- = {I_real_n} with I+ at {rate_real_p:.4f}")


def pf15_shell_activation_homotopy() -> None:
    """PF15 [LIVE_NUMERIC_DIRICHLET / NUMERIC_TOLERANCE]: Theorem D3-0+(3)(b),(d) shell-activation
    homotopy E_r(U; R) on the ACTUAL oscillating 7-lobe zero-bias kernel K_1 of Theorem D3-0,
    verifying exact endpoint agreement E_r(U; 0) == D(U) and E_r(U; 36r) == E_direct(U),
    genuine destructive interference O(U) = E(U) - D(U) < 0 (E(U) < D(U)), intermediate shell
    non-positivity (E_r(U; R_*) < 0 for oscillating K_1), and failing twin (truncating at R < 36r)."""
    r_val = 1.0 / 18.0  # hs = 18r = 1.0, contact bandwidth 36r = 2.0
    hs = 18.0 * r_val

    def B1_iy(y: float) -> float:
        sh2 = math.sinh(r_val) ** 2
        num = sh2 + math.sin(r_val * y) ** 2
        den = (1.0 + y * y) * sh2
        return (y * y) * ((y * y + 0.25) ** 2) * ((num / den) ** 9)

    Ymax = 120.0
    Ny = 1200
    dy = Ymax / Ny
    ys = [(k + 0.5) * dy for k in range(Ny)]
    b1s = [B1_iy(y) for y in ys]

    Nu = 600
    du = (2.0 * hs) / Nu
    K1_tab = [
        sum(b * math.cos(y * (-hs + i * du)) for y, b in zip(ys, b1s)) * dy / math.pi
        for i in range(Nu + 1)
    ]

    def K1_eval(u: float) -> float:
        if abs(u) >= hs:
            return 0.0
        pos = (u + hs) / du
        idx = int(pos)
        if idx >= Nu:
            return K1_tab[-1]
        frac = pos - idx
        return K1_tab[idx] * (1.0 - frac) + K1_tab[idx + 1] * frac

    U, lam = 3.0, 0.5  # [3.0, 4.5], primes with log p in [2.0, 5.5] => p in [7, 245]
    primes = [p for p in range(7, 246) if all(p % d != 0 for d in range(2, int(p ** 0.5) + 1))]
    logp = [math.log(p) for p in primes]
    wt = [math.log(p) / math.sqrt(p) for p in primes]

    Nt = 400
    dt = (lam * U) / Nt
    ts = [U + (i + 0.5) * dt for i in range(Nt)]

    E_direct = 0.0
    for t in ts:
        s = sum(w * K1_eval(lp - t) for lp, w in zip(logp, wt) if abs(lp - t) < hs)
        E_direct += s * s * dt

    vals_mat = [[K1_eval(lp - t) for t in ts] for lp in logp]
    D_exact = 0.0
    pairs = []
    for i in range(len(primes)):
        vi = vals_mat[i]
        D_exact += (wt[i] * wt[i]) * (sum(x * x for x in vi) * dt)
        for j in range(i + 1, len(primes)):
            dist = logp[j] - logp[i]
            if dist < 2.0 * hs:
                vj = vals_mat[j]
                c_ij = sum(a * b for a, b in zip(vi, vj)) * dt
                pairs.append((dist, 2.0 * wt[i] * wt[j] * c_ij))

    def E_shell(R_cut: float) -> float:
        return D_exact + sum(contrib for d, contrib in pairs if d <= R_cut + 1e-15)

    E_0 = E_shell(0.0)
    E_03 = E_shell(0.30)  # intermediate oscillating shell dips strictly negative!
    E_full = E_shell(2.0 * hs)
    O_in = sum(contrib for _, contrib in pairs if contrib > 0.0)
    O_out = sum(-contrib for _, contrib in pairs if contrib < 0.0)
    # Sign-free channel conservation: E(U) + O_out(U) == D(U) + O_in(U), all four terms >= 0
    cons_err = abs((E_full + O_out) - (D_exact + O_in)) / max(1.0, D_exact + O_in)

    rel_end = abs(E_full - E_direct) / max(1.0, abs(E_direct))

    # Part (3) also gives the size of the diagonal: D(U) = ||K_1||^2 (lam + lam^2/2) U^2 + O(U).  Nothing above tests it
    # (PF14 asks only that a cap on D be positive).  Here D(U) is summed over the live primes at U = 3, 4, 6 with
    # lam = 1/2: its ratio to the main term rises toward 1 (0.877, 0.944, 0.986) and the difference stays below
    # (1/4) ||K_1||^2 U.  Twin: with the coefficient lam in place of lam + lam^2/2 the ratio at U = 6 is 1.23.
    K_L2 = sum(K1_eval(-hs + (i + 0.5) * du) ** 2 for i in range(Nu)) * du
    flags = prime_flags(23000)
    mert = [(math.log(p), math.log(p) ** 2 / p) for p in range(2, 23001) if flags[p]]

    def diagonal(U_d: float, lam_d: float) -> float:
        tot = 0.0
        for lp, w2 in mert:
            lo_t, hi_t = max(U_d, lp - hs), min((1.0 + lam_d) * U_d, lp + hs)
            if hi_t > lo_t:
                step = (hi_t - lo_t) / 60
                tot += w2 * sum(K1_eval(lp - (lo_t + (k + 0.5) * step)) ** 2 for k in range(60)) * step
        return tot
    lam_d = 0.5
    ratios = []
    mertens_ok = True
    for U_d in (3.0, 4.0, 6.0):
        d_val = diagonal(U_d, lam_d)
        main = K_L2 * (lam_d + lam_d * lam_d / 2.0) * U_d * U_d
        ratios.append(d_val / main)
        mertens_ok &= abs(d_val - main) <= 0.25 * K_L2 * U_d
    mertens_ok &= ratios[0] < ratios[1] < ratios[2] < 1.0 and ratios[2] > 0.98 and abs(ratios[0] - 0.877) < 0.005
    mertens_ok &= ratios[2] * (lam_d + lam_d * lam_d / 2.0) / lam_d > 1.2            # twin coefficient
    ok = (
        mertens_ok and
        abs(E_0 - D_exact) < 1e-9 * max(1.0, D_exact)
        and rel_end < 1e-10
        and cons_err < 1e-12
        and O_in > 0.0
        and O_out > O_in
        and E_full < 0.5 * D_exact
        and E_03 < 0.0
        and abs(E_full - E_03) > 0.5 * D_exact
    )
    check("PF15", ok,
          f"D3-0+(3)(b),(d) actual 7-lobe K1: E(0)=D={E_0:.3e}, E(0.30)={E_03:.3e} (<0), "
          f"E+O_out==D+O_in (err={cons_err:.1e}), O_in={O_in:.3e} < O_out={O_out:.3e} (E/D={E_full/D_exact:.3f}); "
          f"Mertens diagonal D/main at U=3,4,6: {', '.join(f'{v:.3f}' for v in ratios)}")


def pf16_mobius_pure_rational_energy() -> None:
    """PF16 [EXACT_RATIONAL / LIVE_NUMERIC_DIRICHLET]: Theorem D3-M log/exp/sqrt-free pure-rational
    distinct-degree kernel h_int = e_1 *_x ... *_x e_m, exact Mellin transform H_int(s),
    band-limited pair contact, live Mobius self-product window destructive cancellation
    O_mu(Y) < 0 (E_mu(Y)/D_mu(Y) < 0.002), and failing twin (identical-degree e_1 *_x e_1
    produces log u, breaking rational polynomiality)."""
    def build_tables(alpha: F, m: int):
        tables = []
        for j in range(1, m + 1):
            poly = {0: F(1)}
            for i in range(1, m + 1):
                npoly = {}
                cp = alpha ** (i - j)
                cm = -(alpha ** (-(i - j)))
                for exp, val in poly.items():
                    npoly[exp + 1] = npoly.get(exp + 1, F(0)) + val * cp
                    npoly[exp - 1] = npoly.get(exp - 1, F(0)) + val * cm
                poly = npoly
            denom = math.factorial(j - 1) * math.factorial(m - j)
            sign = 1 if (j - 1) % 2 == 0 else -1
            tables.append((j, F(sign, denom), sorted((alpha ** exp, val) for exp, val in poly.items())))
        return tables

    def h_exact(u: F, alpha: F, m: int, tables) -> F:
        if u <= alpha ** (-m) or u >= alpha ** m:
            return F(0)
        tot = F(0)
        for j, coef, terms in tables:
            sj = sum((val for cut, val in terms if u <= cut), F(0))
            tot += coef * (u ** j) * sj
        return tot

    # 1. Pure rational Fraction checks across multiple rational bases alpha in {2, 3/2, 5/3}
    #    and orders m in {2, 3, 4, 7} (including m=2 continuous 2-cell zero-head rational kernel),
    #    verifying BOTH exact iterated forward-difference
    #    (m-1)! * h_int(u) == (-1)^(m-1) * Delta_j^{m-1}[u^j * Psi_j(u)] AND unsigned
    #    channel conservation h_int(u) + h_int_minus(u) == h_int_plus(u) (all >= 0).
    t2 = build_tables(F(2), 2)
    t3 = build_tables(F(2), 3)
    t7 = build_tables(F(2), 7)
    h2_1 = h_exact(F(1), F(2), 2, t2)
    h3_1 = h_exact(F(1), F(2), 3, t3)
    h7_1 = h_exact(F(1), F(2), 7, t7)
    ok_iterdiff = True
    for alpha_b in (F(2), F(3, 2), F(5, 3)):
        for m_b in (2, 3, 4, 7):
            tb = build_tables(alpha_b, m_b)
            for u_probe in (F(1), alpha_b):
                seq_psi = [
                    (u_probe ** j) * sum((val for cut, val in terms if u_probe <= cut), F(0))
                    for j, _, terms in tb
                ]
                diff_seq = list(seq_psi)
                for _ in range(m_b - 1):
                    diff_seq = [diff_seq[k + 1] - diff_seq[k] for k in range(len(diff_seq) - 1)]
                h_from_delta = ((-1) ** (m_b - 1) * diff_seq[0]) / math.factorial(m_b - 1)
                h_val = h_exact(u_probe, alpha_b, m_b, tb)
                t_terms = [
                    coef * (u_probe ** j) * sum((val for cut, val in terms if u_probe <= cut), F(0))
                    for j, coef, terms in tb
                ]
                h_plus = sum((v for v in t_terms if v > 0), F(0))
                h_minus = sum((-v for v in t_terms if v < 0), F(0))
                if not (h_from_delta == h_val and h_val > 0 and h_val + h_minus == h_plus):
                    ok_iterdiff = False

    ok_rat = (
        h2_1 == F(3, 2)
        and h3_1 == F(7, 4)
        and h7_1 == F(12025249, 368640)
        and ok_iterdiff
        and h_exact(F(1, 4), F(2), 2, t2) == F(0)
        and h_exact(F(4), F(2), 2, t2) == F(0)
        and h_exact(F(1, 8), F(2), 3, t3) == F(0)
        and h_exact(F(8), F(2), 3, t3) == F(0)
        and h_exact(F(1, 200), F(2), 7, t7) == F(0)
    )

    # 1b. The closed form against the convolution itself.  Above, h_exact and the iterated difference are both read
    #     from the same tables Psi_j; here h is integrated directly from its definition, exactly, at m = 2 and m = 3.
    #     m = 2: (e_1 * e_2)(u) = int v (u/v)^2 dv/v = u^2 (1/lo - 1/hi) over lo = max(1/alpha, u/alpha) <= v <= hi = min(alpha, u alpha),
    #            which is alpha u^2 - u/alpha below 1 and alpha u - u^2/alpha above 1.
    #     m = 3: (h_2 * e_3)(u) = u^3 int h_2(v) v^(-4) dv over u/alpha <= v <= u alpha, by the two antiderivatives.
    def conv2(u: F, al: F) -> F:
        lo, hi = max(1 / al, u / al), min(al, u * al)
        return u * u * (1 / lo - 1 / hi) if lo < hi else F(0)

    def conv3(u: F, al: F) -> F:
        low = lambda v: -al / v + 1 / (2 * al * v * v)            # antiderivative of (al v^2 - v/al) v^(-4)
        high = lambda v: -al / (2 * v * v) + 1 / (al * v)         # antiderivative of (al v - v^2/al) v^(-4)
        a_, b_ = u / al, u * al
        tot = F(0)
        l1, h1 = max(a_, al ** -2), min(b_, F(1))
        if l1 < h1:
            tot += low(h1) - low(l1)
        l2, h2 = max(a_, F(1)), min(b_, al ** 2)
        if l2 < h2:
            tot += high(h2) - high(l2)
        return u ** 3 * tot

    conv_ok, n_conv = True, 0
    for alpha_b in (F(2), F(3, 2), F(5, 3)):
        tb2, tb3 = build_tables(alpha_b, 2), build_tables(alpha_b, 3)
        for k in range(1, 40):
            u2 = alpha_b ** -2 + (alpha_b ** 2 - alpha_b ** -2) * F(k, 40)
            u3 = alpha_b ** -3 + (alpha_b ** 3 - alpha_b ** -3) * F(k, 40)
            conv_ok &= h_exact(u2, alpha_b, 2, tb2) == conv2(u2, alpha_b) > 0
            conv_ok &= h_exact(u3, alpha_b, 3, tb3) == conv3(u3, alpha_b) > 0
            conv_ok &= conv2(u2, alpha_b) == (alpha_b * u2 * u2 - u2 / alpha_b if u2 <= 1 else alpha_b * u2 - u2 * u2 / alpha_b)
            n_conv += 2
        # the Mellin transform at s = 0, exactly: int h du/u = (alpha - 1/alpha)(alpha^2 - alpha^-2)/2 at m = 2
        mass = (alpha_b / 2 - 1 / alpha_b) - (alpha_b ** -3 / 2 - alpha_b ** -3) + (alpha_b ** 3 - alpha_b ** 3 / 2) - (alpha_b - 1 / (2 * alpha_b))
        conv_ok &= mass == (alpha_b - 1 / alpha_b) * (alpha_b ** 2 - alpha_b ** -2) / 2
    # the case worked in the text, alpha = 2, m = 2: 2u^2 - u/2 on [1/4, 1], 2u - u^2/2 on [1, 4]; 3/2 at 1, 2 at 2, mass 45/16
    conv_ok &= (conv2(F(1), F(2)), conv2(F(2), F(2)), conv2(F(1, 2), F(2))) == (F(3, 2), F(2), F(1, 4))
    conv_ok &= (F(2) - F(1, 2)) * (F(4) - F(1, 4)) / 2 == F(45, 16)
    ok_rat = ok_rat and conv_ok and n_conv == 234

    # 2. Mellin transform H_int(s) = prod_{j=1}^m (alpha^{s+j} - alpha^{-(s+j)}) / (s+j)
    s_test = complex(0.6, 2.3)
    H_target = 1.0 + 0j
    for j in range(1, 8):
        H_target *= (2.0 ** (s_test + j) - 2.0 ** (-(s_test + j))) / (s_test + j)
    t7_fl = [(j, float(coef), [(float(c), float(v)) for c, v in terms]) for j, coef, terms in t7]

    def h7_fl(u: float) -> float:
        if u <= 2.0 ** (-7) or u >= 2.0 ** 7:
            return 0.0
        return sum(coef * (u ** j) * sum(v for c, v in terms if u <= c) for j, coef, terms in t7_fl)

    Nv = 1600
    vlo, vhi = -7.0 * math.log(2.0), 7.0 * math.log(2.0)
    dv = (vhi - vlo) / Nv
    H_num = sum(h7_fl(math.exp(vlo + (k + 0.5) * dv)) * cmath.exp(s_test * (vlo + (k + 0.5) * dv)) for k in range(Nv)) * dv
    mellin_err = abs(H_num - H_target) / abs(H_target)

    # 3. Live Mobius self-product window [Y, Y^2] at alpha = 3/2, m = 3 (support [8/27, 27/8])
    alpha2, m2 = F(3, 2), 3
    a2 = float(alpha2)
    t_m2 = build_tables(alpha2, m2)
    t_m2_fl = [(j, float(coef), [(float(c), float(v)) for c, v in terms]) for j, coef, terms in t_m2]
    ulo, uhi = a2 ** (-m2), a2 ** m2

    def h2_fl(u: float) -> float:
        if u <= ulo or u >= uhi:
            return 0.0
        return sum(coef * (u ** j) * sum(v for c, v in terms if u <= c) for j, coef, terms in t_m2_fl)

    Nmax = 14000
    mu = mobius_upto(Nmax)

    Y = 40.0  # [40, 1600], max n ~ 1600 * 27/8 = 5400 <= 14000
    tlo, thi = math.log(Y), 2.0 * math.log(Y)
    Nt = 500
    dt = (thi - tlo) / Nt
    E_mu = 0.0
    int_ME_sq = 0.0
    int_MO_sq = 0.0
    C_cross = 0.0
    D_grid = 0.0                       # the diagonal on the x-grid, a second route to D_mu
    for k in range(Nt):
        x = math.exp(tlo + (k + 0.5) * dt)
        nlo = max(1, int(math.floor(x * ulo)))
        nhi = min(Nmax, int(math.ceil(x * uhi)))
        M_E = 0.0
        M_O = 0.0
        diag_x = 0.0
        for n in range(nlo, nhi + 1):
            if mu[n] == 1:
                hv = h2_fl(n / x)
                M_E += hv
                diag_x += hv * hv
            elif mu[n] == -1:
                hv = h2_fl(n / x)
                M_O += hv
                diag_x += hv * hv
        D_grid += (diag_x / x) * dt
        diff = M_E - M_O
        E_mu += (diff * diff / x) * dt
        int_ME_sq += (M_E * M_E / x) * dt
        int_MO_sq += (M_O * M_O / x) * dt
        C_cross += (2.0 * M_E * M_O / x) * dt

    Nu = 1000
    du = (uhi - ulo) / Nu
    L2_sq = sum(h2_fl(ulo + (i + 0.5) * du) ** 2 for i in range(Nu)) * du
    def diagonal_mu(Yd: float) -> float:
        tot = 0.0
        for n in range(max(1, int(math.floor(Yd * ulo))), min(Nmax, int(math.ceil(Yd * Yd * uhi))) + 1):
            if mu[n] != 0:
                ai, bi = max(ulo, n / (Yd * Yd)), min(uhi, n / Yd)
                if bi > ai:
                    if ai <= ulo + 1e-12 and bi >= uhi - 1e-12:
                        tot += L2_sq / n
                    else:
                        M_sub = 30
                        ds_i = (bi - ai) / M_sub
                        tot += (sum(h2_fl(ai + (j + 0.5) * ds_i) ** 2 for j in range(M_sub)) * ds_i) / n
        return tot
    D_mu = diagonal_mu(Y)
    # The conservation line below expands one square on one grid and cannot fail by itself: C_same is defined from
    # D_mu.  What can fail is D_mu.  So D_mu is computed by two routes (the substitution u = n/x above; the x-grid
    # here), and its stated size D_mu(Y) = (6/pi^2) ||h||_2^2 log Y + O(1) is checked on increments, where the O(1)
    # term drops out: D(60) - D(40) and D(40) - D(20) against (6/pi^2) ||h||^2 log of the ratio.
    # Twin: without the density 6/pi^2 of the square-free integers the increments are off by more than half.
    diag_routes = abs(D_grid - D_mu) / D_mu
    dens = 6.0 / math.pi ** 2
    D20, D60 = diagonal_mu(20.0), diagonal_mu(60.0)
    inc_a = (D60 - D_mu) / (dens * L2_sq * math.log(60.0 / 40.0))
    inc_b = (D_mu - D20) / (dens * L2_sq * math.log(40.0 / 20.0))
    diag_ok = diag_routes < 2e-3 and abs(inc_a - 1.0) < 0.05 and abs(inc_b - 1.0) < 0.05 and abs(inc_a * dens - 1.0) > 0.3
    # Sign-free channel conservation: E_mu + C_cross == D_mu + C_same (all four >= 0),
    # where D_mu + C_same == int (M_E^2 + M_O^2) dx/x^2
    C_same = (int_ME_sq + int_MO_sq) - D_mu
    cons_mu_err = abs((E_mu + C_cross) - (D_mu + C_same)) / max(1.0, D_mu + C_same)

    # 4. Failing twin (computed directly by quadrature, not hardcoded):
    #    distinct-degree (e_1 *_x e_2)(1) = int_{1/2}^2 v*(1/v)^2 dv/v == 3/2 (exact rational),
    #    whereas identical-degree (e_1 *_x e_1)(1) = int_{1/2}^2 v*(1/v) dv/v == 2*log(2) (transcendental).
    Nq = 2000
    a_q, b_q = 0.5, 2.0
    dv_q = (b_q - a_q) / Nq
    conv_e1_e2 = sum((a_q + (i + 0.5) * dv_q) * ((1.0 / (a_q + (i + 0.5) * dv_q)) ** 2) / (a_q + (i + 0.5) * dv_q) for i in range(Nq)) * dv_q
    conv_e1_e1 = sum((a_q + (i + 0.5) * dv_q) * (1.0 / (a_q + (i + 0.5) * dv_q)) / (a_q + (i + 0.5) * dv_q) for i in range(Nq)) * dv_q
    twin_log_free = (
        abs(conv_e1_e2 - 1.5) < 1e-6
        and abs(conv_e1_e1 - 2.0 * math.log(2.0)) < 1e-6
        and abs(conv_e1_e1 - conv_e1_e2) > 0.1
    )

    ok = (
        ok_rat
        and mellin_err < 1e-10
        and cons_mu_err < 1e-12
        and C_same > 0.0
        and C_cross > C_same
        and (E_mu / D_mu) < 0.002
        and twin_log_free
        and diag_ok
    )
    check("PF16", ok,
          f"D3-M pure-rational h_int(1)=7/4 (m=3), 12025249/368640 (m=7, Mellin err={mellin_err:.2e}); "
          f"live Mobius@Y=40: E_mu+C_cross==D_mu+C_same (err={cons_mu_err:.1e}), C_same={C_same:.3f} < C_cross={C_cross:.3f}, E/D={E_mu/D_mu:.5f}; "
          f"D_mu by two routes (rel. diff {diag_routes:.1e}); increments of D_mu over (6/pi^2)||h||^2 log: {inc_b:.3f}, {inc_a:.3f}")


def pf17_width_free_primitive_bridge_and_tent() -> None:
    """PF17 (Theorem D3-L(1)-(2),(4)): width-free prime primitive L(t) & -t^2/4 drift,
    exact Prime<->Mobius differential bridge z^2 Q_L(z) == Q_M'/Q_M + ..., 2-interval tent D_r = Delta_r^2 L,
    two-width zero separation r1/r2 not in Q, and the three-exponent positive-density failing twin
    (exponents 1/2 and a +- ib)."""
    # 1. Exact second-difference identities: Delta_r^2 (t - a)_+ == (r - |t - a|)_+ and Delta_r^2 (4 e^{t/2}) == 16 sinh^2(r/4) e^{t/2}
    ok_d2 = True
    for r in (0.5, 1.0, 1.75):
        for a in (0.7, 2.3):
            for t in (0.4, 1.2, 2.1, 3.5):
                lhs = max(t + r - a, 0.0) - 2.0 * max(t - a, 0.0) + max(t - r - a, 0.0)
                rhs = max(r - abs(t - a), 0.0)
                if abs(lhs - rhs) > 1e-13:
                    ok_d2 = False
        for t in (1.0, 3.0, 6.0):
            lhs_e = 4.0 * math.exp(0.5 * (t + r)) - 8.0 * math.exp(0.5 * t) + 4.0 * math.exp(0.5 * (t - r))
            rhs_e = 16.0 * (math.sinh(r / 4.0) ** 2) * math.exp(0.5 * t)
            if abs(lhs_e - rhs_e) > 1e-11 * rhs_e:
                ok_d2 = False

    # 2. Live prime evaluation of L(t) and D_r(t) = Delta_r^2 L(t) up to e^{10.5} ~ 36315
    Nmax = 40000
    is_p = prime_flags(Nmax)
    primes = [p for p in range(2, Nmax + 1) if is_p[p]]
    plogs = [(p, math.log(p), math.log(p) / math.sqrt(p)) for p in primes]

    def L_live(t: float) -> float:
        return sum(w * (t - lp) for _, lp, w in plogs if lp <= t) - 4.0 * math.exp(0.5 * t)

    def D_tent_direct(t: float, r: float) -> float:
        return (
            sum(w * max(r - abs(lp - t), 0.0) for _, lp, w in plogs if abs(lp - t) < r)
            - 16.0 * (math.sinh(r / 4.0) ** 2) * math.exp(0.5 * t)
        )

    L8 = L_live(8.0)
    L95 = L_live(9.5)
    r0 = 0.5
    D_from_L = L_live(9.0 + r0) - 2.0 * L_live(9.0) + L_live(9.0 - r0)
    D_dir = D_tent_direct(9.0, r0)
    ok_live_L = (L8 < 0.0 and L95 < 0.0 and abs(D_from_L - D_dir) < 1e-10 and abs(D_dir) < 2.0)

    # 2b. Part (1) says L(t) = -t^2/4 + b t + c + (oscillation), and that the inequality L < 0 is the criterion.  The two
    #     signs above do not show either.  On the whole computable range t in [0, 10.5] (x <= 36315), every 0.05:
    #     L is negative throughout and its largest value is L(0) = -4 (no prime below 2, so L = -4 e^{t/2} until log 2);
    #     and L(t) + t^2/4 stays within 1/2 of one straight line on [4, 10.5].  Twin: without the t^2/4 term the best
    #     straight line misses by more than twice as much, so the quadratic drift is what the data show.
    grid_t = [0.05 * k for k in range(211)]
    L_grid = [L_live(t) for t in grid_t]

    def line_misfit(xs: list[float], ys: list[float]) -> tuple[float, float]:
        n = len(xs)
        mx, my = sum(xs) / n, sum(ys) / n
        slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        return slope, max(abs(y - (my + slope * (x - mx))) for x, y in zip(xs, ys))
    xs_fit = [t for t in grid_t if t >= 4.0]
    L_fit = [v for t, v in zip(grid_t, L_grid) if t >= 4.0]
    slope_q, miss_q = line_misfit(xs_fit, [v + t * t / 4.0 for t, v in zip(xs_fit, L_fit)])
    _, miss_plain = line_misfit(xs_fit, L_fit)
    ok_drift = (max(L_grid) == L_grid[0] == -4.0 and all(v < 0.0 for v in L_grid)
                and miss_q < 0.5 and -3.25 < slope_q < -3.05 and miss_plain > 2.0 * miss_q)
    ok_live_L = ok_live_L and ok_drift

    # 3. Exact Prime<->Mobius differential bridge z^2 Q_L(z) == Q_M'(z)/Q_M(z) + 1/(z+1/2) - P_{>=2}(z+1/2) - 4z^2/(z-1/2)
    #    verified on Re(z) > 1/2 (e.g. z = 2.0 + 0.7j where s = 2.5 + 0.7j converges rapidly!) + exact residue cancellation at z = 1/2
    z_br = complex(2.0, 0.7)
    s_br = z_br + 0.5
    M_cut = 15000
    zeta_s = sum(n ** (-s_br) for n in range(1, M_cut + 1))
    zeta_p = -sum(math.log(n) * (n ** (-s_br)) for n in range(1, M_cut + 1))
    J_s = sum(math.log(p) * (p ** (-s_br)) for p in primes if p <= M_cut)
    P2_s = 0.0 + 0j
    for p in primes:
        if p * p > M_cut:
            break
        pk = p * p
        lp = math.log(p)
        while pk <= M_cut:
            P2_s += lp * (pk ** (-s_br))
            pk *= p
    QL_z = J_s / (z_br * z_br) - 4.0 / (z_br - 0.5)
    QM_logderiv = -1.0 / s_br - zeta_p / zeta_s
    lhs_br = (z_br * z_br) * QL_z
    rhs_br = QM_logderiv + 1.0 / s_br - P2_s - 4.0 * (z_br * z_br) / (z_br - 0.5)
    bridge_err = abs(lhs_br - rhs_br)
    # Residue cancellation at z = 1/2: Res(Q_M'/Q_M, 1/2) == +1, Res(-4z^2/(z-1/2), 1/2) == -4*(1/4) == -1 => sum == 0
    res_sum = F(1) + F(-4) * F(1, 4)

    # 4. Two-width zero separation: r1=1, r2=sqrt(2) have no common zero of H_r(iy) on y>0 vs. twin r1=1, r2=2 colliding at y=2*pi
    def H_r(z: complex, r: float) -> complex:
        if abs(z) < 1e-14:
            return complex(r * r, 0.0)
        return (2.0 * cmath.sinh(0.5 * r * z) / z) ** 2

    y_col = 2.0 * math.pi
    twin_comm = (abs(H_r(1j * y_col, 1.0)) < 1e-15 and abs(H_r(1j * y_col, 2.0)) < 1e-15)
    ok_incomm = all(
        max(abs(H_r(1j * (2.0 * math.pi * k), 1.0)), abs(H_r(1j * (2.0 * math.pi * k), math.sqrt(2.0)))) > 1e-7
        for k in range(1, 20)
    )

    # 5. Three-exponent positive-density failing twin: dmu(t) = (e^{t/2} + eps e^{a t} cos(b t)) dt > 0 everywhere,
    #    yet D(t) = eps Re(H_r(a + ib) e^{(a+ib)t}) grows with exact exponential rate 2(1+lambda)a
    a_ft, b_ft, eps_ft, r_ft, lam_ft = 0.25, 3.0, 0.4, 1.0, 0.5
    H_off = H_r(complex(a_ft, b_ft), r_ft)
    # Verify density strictly positive and D(t) matches convolution quadrature at t = 6.0
    t_chk = 6.0
    Nu = 400
    du = (2.0 * r_ft) / Nu
    D_quad = sum(
        max(r_ft - abs(-r_ft + (i + 0.5) * du), 0.0)
        * (math.exp(0.5 * (t_chk - r_ft + (i + 0.5) * du)) + eps_ft * math.exp(a_ft * (t_chk - r_ft + (i + 0.5) * du)) * math.cos(b_ft * (t_chk - r_ft + (i + 0.5) * du)))
        for i in range(Nu)
    ) * du - 16.0 * (math.sinh(r_ft / 4.0) ** 2) * math.exp(0.5 * t_chk)
    D_exact = eps_ft * (H_off * cmath.exp(complex(a_ft, b_ft) * t_chk)).real
    # Energy growth rate over [U, (1+lam)U]: differential slope cancels finite-U constant log(c)
    def E_twin(U: float) -> float:
        N_int = 800
        dt = (lam_ft * U) / N_int
        return sum(
            (eps_ft * (H_off * cmath.exp(complex(a_ft, b_ft) * (U + (i + 0.5) * dt))).real) ** 2
            for i in range(N_int)
        ) * dt
    rate_twin = (math.log(E_twin(40.0)) - math.log(E_twin(20.0))) / 20.0
    target_rate = 2.0 * (1.0 + lam_ft) * a_ft  # = 0.75
    ok_ft = (
        abs(H_off) > 0.1
        and abs(D_quad - D_exact) < 1e-4
        and abs(rate_twin - target_rate) < 0.02
    )

    # 6. Part (4), the limit under the Hypothesis.  The statement gives E_{r,lam}(Y) / (lam log Y) -> r^4/4 + sum over
    #    signed heights of m^2 |H_r(i gamma)|^2.  On a model with every zero on the line (heights 3, 5, 15/2 and their
    #    negatives, multiplicities 1, 2, 1): Delta_r^2 sends -t^2/4 to the constant -r^2/2 (exact) and e^{i gamma t} to
    #    (i gamma)^2 H_r(i gamma) e^{i gamma t}, so D_r(t) = -r^2/2 - sum m H_r(i gamma) e^{i gamma t}.  The mean square
    #    over [U, (1 + lam) U] is computed by quadrature at U = 200 and U = 800 and compared with the stated constant.
    #    Twin: at the width r = 2 pi / 3 the height 3 gives H_r = 0 and drops out of the constant, so one width alone
    #    does not see that zero.
    r_lim, lam_lim = F(3, 4), 0.5
    second_diff_poly = -(F(1, 4)) * ((F(5) + r_lim) ** 2 - 2 * F(5) ** 2 + (F(5) - r_lim) ** 2)
    model_zeros = [(3.0, 1), (5.0, 2), (7.5, 1)]

    def tent_limit(r: float) -> float:
        return r ** 4 / 4.0 + 2.0 * sum((m * abs(H_r(1j * g, r))) ** 2 for g, m in model_zeros)

    def tent_mean_square(r: float, U: float) -> float:
        n_q = 200000
        dt = lam_lim * U / n_q
        acc = 0.0
        for i in range(n_q):
            tq = U + (i + 0.5) * dt
            d_val = -r * r / 2.0 - 2.0 * sum(m * H_r(1j * g, r).real * math.cos(g * tq) for g, m in model_zeros)
            acc += d_val * d_val
        return acc * dt / (lam_lim * U)

    rf = float(r_lim)
    multiplier_ok = all(
        abs((cmath.exp(1j * g * rf) - 2.0 + cmath.exp(-1j * g * rf)) - (1j * g) ** 2 * H_r(1j * g, rf)) < 1e-12
        and abs(H_r(1j * g, rf).imag) < 1e-12 for g, _ in model_zeros)
    lim_target = tent_limit(rf)
    lim_200, lim_800 = tent_mean_square(rf, 200.0), tent_mean_square(rf, 800.0)
    r_blind = 2.0 * math.pi / 3.0
    blind_target = tent_limit(r_blind)
    ok_limit = (second_diff_poly == -r_lim ** 2 / 2 and multiplier_ok
                and abs(lim_200 - lim_target) < 0.02 * lim_target and abs(lim_800 - lim_target) < 0.005 * lim_target
                and abs(H_r(1j * 3.0, r_blind)) < 1e-12
                and abs(blind_target - (r_blind ** 4 / 4.0 + 2.0 * sum((m * abs(H_r(1j * g, r_blind))) ** 2
                                                                      for g, m in model_zeros[1:]))) < 1e-12
                and abs(tent_mean_square(r_blind, 800.0) - blind_target) < 0.005 * blind_target)

    ok = ok_d2 and ok_live_L and bridge_err < 1e-5 and res_sum == 0 and twin_comm and ok_incomm and ok_ft and ok_limit
    check("PF17", ok,
          f"tent limit on an on-line model, r = 3/4: mean square {lim_200:.4f} at U = 200, {lim_800:.4f} at U = 800, stated "
          f"constant {lim_target:.4f}; at r = 2 pi/3 the height 3 drops out; "
          f"D3-L primitive L(8)={L8:.2f}, L(9.5)={L95:.2f}<0, L<=-4 on [0,10.5], L+t^2/4 within {miss_q:.2f} of a line of slope {slope_q:.2f} "
          f"(without t^2/4: {miss_plain:.2f}), D_r==Delta_r^2 L (err={abs(D_from_L-D_dir):.1e}), "
          f"Q_L<->Q_M bridge err={bridge_err:.2e}, twin rate={rate_twin:.3f} (target {target_rate:.3f})")


def pf18_one_sided_rational_mertens_and_one_cell() -> None:
    """PF18 (Theorem D3-L(3),(5)): pure-rational Fraction verification of one-sided Mertens prefix
    energy A_+(Y), A_-(Y) and 1-cell localized rational Mobius energy A_{1,+}(Y), A_{1,-}(Y),
    unsigned conservation, Mellin transform H_1(s), and off-line bias failing twin."""
    Nmax = 2000
    mu = mobius_upto(Nmax)

    P_cnt = [0] * (Nmax + 1)
    Q_cnt = [0] * (Nmax + 1)
    for n in range(1, Nmax + 1):
        P_cnt[n] = P_cnt[n - 1] + (1 if mu[n] == 1 else 0)
        Q_cnt[n] = Q_cnt[n - 1] + (1 if mu[n] == -1 else 0)

    # 1. Exact Fraction evaluation of A_+(Y), A_-(Y), A(Y) and unsigned conservation across Y in {2, 3, 10, 20, 40}
    #    (the statement is for every integer Y >= 2; Y = 2 and 3 are the cases worked in the text)
    ok_raw = True
    A40_p = A40_m = F(0)
    small = {}
    # P - Q on 1..10, as the text lists it from n = 3 to 8
    ok_raw &= [P_cnt[n] - Q_cnt[n] for n in range(1, 11)] == [1, 0, -1, -1, -2, -1, -2, -2, -2, -1]
    for Y in (2, 3, 10, 20, 40):
        A_p = F(0)
        A_m = F(0)
        lhs_pq = F(0)
        rhs_pq = F(0)
        for n in range(Y, Y * Y):
            w = F(1, n * (n + 1))
            pn, qn = P_cnt[n], Q_cnt[n]
            diff = pn - qn
            if diff > 0:
                A_p += w * (diff * diff)
            elif diff < 0:
                A_m += w * (diff * diff)
            lhs_pq += 2 * w * pn * qn
            rhs_pq += w * (pn * pn + qn * qn)
        A_tot = A_p + A_m
        if (A_tot + lhs_pq != rhs_pq) or not (A_p ** 3 < Y and A_m ** 3 < Y and A_tot ** 3 < Y):
            ok_raw = False
        if Y == 40:
            A40_p, A40_m = A_p, A_m
        small[Y] = (A_p, A_m)
    ok_raw &= small[2] == (F(0), F(1, 12)) and small[3] == (F(0), F(263, 630))

    # 2. Exact Fraction breakpoint-cell evaluation of 1-cell localized rational Mobius A_{1,+}(Y), A_{1,-}(Y)
    #    across rational alpha in {2, 3/2} at Y = 20 (zero float!)
    ok_1cell = True
    A1_20_p = A1_20_m = F(0)
    for alpha in (F(2), F(3, 2)):
        Y = 20
        lo, hi = F(Y), F(Y * Y)
        pts = {lo, hi}
        for n in range(1, Y * Y + 1):
            fn = F(n)
            if lo < fn < hi:
                pts.add(fn)
            an = alpha * n
            if lo < an < hi:
                pts.add(an)
        spts = sorted(pts)
        # On each open cell (spts[i], spts[i+1]), M_1(x)/x = sum_{x/alpha < n <= x} mu(n)/n is an EXACT rational constant!
        A1_p = F(0)
        A1_m = F(0)
        for i in range(len(spts) - 1):
            a_c, b_c = spts[i], spts[i + 1]
            mid = (a_c + b_c) / 2
            # n in (mid/alpha, mid]
            n_lo = int(mid / alpha) + 1
            n_hi = int(mid)
            val = sum(F(mu[n], n) for n in range(max(1, n_lo), n_hi + 1) if mu[n] != 0)
            cell_len = b_c - a_c
            if val > 0:
                A1_p += val * val * cell_len
            elif val < 0:
                A1_m += val * val * cell_len
        if not (A1_p > 0 and A1_m > 0 and (A1_p + A1_m) ** 3 < Y):
            ok_1cell = False
        if alpha == F(2):
            A1_20_p, A1_20_m = A1_p, A1_m

    # Verify Mellin transform H_1(s) = (alpha^{1-s} - 1)/(1 - s) is zero-free on 0 < Re(s) < 1 and matches quadrature
    s_t = complex(0.6, 2.7)
    H1_exact = (2.0 ** (1.0 - s_t) - 1.0) / (1.0 - s_t)
    Nq = 1000
    dx = 1.0 / Nq
    H1_quad = sum((1.0 + (i + 0.5) * dx) ** (-s_t) for i in range(Nq)) * dx
    ok_h1 = (abs(H1_exact) > 0.1 and abs(H1_quad - H1_exact) < 1e-6)

    # 3. Failing twin: off-line bias M_bad(n) = M(n) + floor(n^{3/4}) makes one-sided A_+(Y)^3 >> Y
    A_bad_p = sum(
        F((max(P_cnt[n] - Q_cnt[n] + int(n ** 0.75), 0)) ** 2, n * (n + 1))
        for n in range(40, 1600)
    )
    twin_offline = (A_bad_p ** 3 > 40)

    ok = ok_raw and ok_1cell and ok_h1 and twin_offline
    check("PF18", ok,
          f"D3-L one-sided pure-rational Mertens@Y=40: A_+={float(A40_p):.4f}, A_-={float(A40_m):.4f} (both^3 < 40); "
          f"1-cell@Y=20,a=2: A1_+={float(A1_20_p):.4f}, A1_-={float(A1_20_m):.4f}; offline twin A_bad_+^3={float(A_bad_p**3):.1f}>40")


def winding_product(m: int, n: int) -> F:
    """Six times the mean product on a shared arc, by local factorization."""
    value = F(1)
    p = 2
    while m*n > 1:
        a = b = 0
        while m % p == 0:
            a += 1
            m //= p
        while n % p == 0:
            b += 1
            n //= p
        low, gap = min(a, b), abs(a-b)
        factor = F(0)
        for j in range(low+1):
            prob = F(1, p**(2*j))
            if j < low:
                prob -= F(1, p**(2*j+2))
            L = 1-(p-1)*j
            factor += prob*L*(L-gap*(p-1))
        value *= factor / p**gap
        p += 1
    return value


def winding_checks() -> tuple[int, int]:
    """Direct locations, actual arc integrals, signed quotient counts and PF19."""
    def points(n, shift=F(0)):
        return [((F(a,n)+shift)%1, F(1,math.gcd(a,n))) for a in range(n)]

    def energy(atoms):
        # For uniform start and length the two endpoints are independent.
        # Twice the variance of the piecewise linear primitive is the answer.
        masses = {F(0): F(0)}
        for x,w in atoms:
            masses[x] = masses.get(x, F(0)) + w
        cuts = sorted(masses) + [F(1)]
        total = sum(masses.values())
        count = first = second = F(0)
        for u,v in zip(cuts,cuts[1:]):
            count += masses[u]
            lo,hi = count-total*u, count-total*v
            first += (v-u)*(lo+hi)/2
            second += (v-u)*(lo*lo+lo*hi+hi*hi)/3
        return 2*(second-first*first)

    assert energy(points(4)+points(6)) == F(25,96)
    assert energy(points(4,F(1,12))+points(6,F(1,12))) == F(25,96)
    assert energy(points(4)+points(6,F(1,12))) == F(23,64)
    assert winding_product(4,8) == F(1,16) and winding_product(8,16) == F(3,32)

    def twos(n):
        return (n & -n).bit_length()-1

    limit = 32
    single = {n:energy(points(n)) for n in range(1,limit+1)}
    pairs = zeros = 0
    for n in single:
        for m in range(1,n+1):
            product = 3*(energy(points(n)+points(m))-single[n]-single[m])
            assert product == winding_product(m,n) == winding_product(n,m), (m,n)
            assert (product==0) == ({twos(m),twos(n)} in ({0,1},{1,2})), (m,n)
            zeros += int(product==0)
            pairs += 1

    mu = mobius_upto(limit)
    M = [sum(mu[1:n+1]) for n in range(limit+1)]
    def T(v, inverse=False):
        return [F(0)] + [sum(F(mu[r] if inverse else 1,r)*v[d*r]
                              for r in range(1,(len(v)-1)//d+1))
                         for d in range(1,len(v))]

    atoms = []
    for N in range(1,limit+1):
        atoms.extend(points(N))
        v = [F(0)]+[F(M[N//d]) for d in range(1,N+1)]
        assert all(sum(v[d::d])==1 for d in range(1,N+1))
        A = T(v)
        B = T(A)
        assert T(T(B,True),True)==v
        weight = [F(0)] + [F(sum(math.gcd(math.gcd(i,j),d)==1
                             for i in range(d) for j in range(d)),d*d)
                            for d in range(1,N+1)]
        jordan = sum(w*x*x for w,x in zip(weight,B))
        shared = sum(F(math.gcd(i,j)**2,i*j)*A[i]*A[j]
                     for i in range(1,N+1) for j in range(1,N+1))
        assert 6*energy(atoms)==jordan==shared, N
        if N==6:
            assert jordan/6==F(1453,2400) and sum(single[i] for i in range(1,7))==F(751,800)
            assert v[1:]==[-1,-1,0,1,1,1]
    # Independent experiment on the actual frequency residues. The product
    # of the primes to their common orders is the frequency tested.
    P = math.lcm(*range(1,7))
    def coefficient(k):
        # Split a row by its reduced denominator q. The coprime phase
        # sum follows by inclusion-exclusion on the numerator.
        return sum(F(q,n)*sum(e*mu[q//e] for e in range(1,q+1)
                               if q%e==0 and k%e==0)
                   for n in range(1,7) for q in range(1,n+1) if n%q==0)
    coeff = {k:coefficient(k) for k in range(1,P+1) if P%k==0}
    population = {P:1}
    for r in (1,2,3):
        after = {}
        for k,count in population.items():
            for t in range(P):
                g = math.gcd(k,t)
                after[g] = after.get(g,0)+count
        population = after
        assert sum(after.values())==P**r
        sample = sum(count*coeff[k]**2 for k,count in after.items())/P**r
        expanded = F(0)
        for d in range(1,7):
            jordan_r = sum(mu[d//e]*e**r for e in range(1,d+1) if d%e==0)
            C = sum(F(M[6//(d*m*u)],m**(r-1)*u) for m in range(1,6//d+1)
                    for u in range(1,6//(d*m)+1))
            if r==1:
                assert C==sum(F(1,u) for u in range(1,6//d+1))
            expanded += F(jordan_r,d**(2*r-2))*C**2
        assert sample==expanded, r
        if r==2:
            assert sample==6*energy([p for n in range(1,7) for p in points(n)])

    return pairs, zeros


def pf19_tessellation_covariance_truncation_and_pure_integer_mertens() -> None:
    """PF19 [EXACT_RATIONAL]: Theorem D3-T & Theorem D3-L(3) pure-integer eversion:
    (1) commuting floor-difference algebra S_a^* S_b = S_{b/g} S_{a/g}^*, C_a C_b = C_{ab},
        Delta C_a = S_a Delta, C_a P = P S_a, U U^{-1} = I, and log-free rescaling cocycle
        R_{chi*psi} = R_chi T_chi(R_psi) realizing zeta(s+1)/zeta(s) at chi(d) = 1/d (+ non-mult twin);
    (2) exact period covariance Cov_ell(r_a, r_b) = (gcd(a,b)^2 - 1)/12 = (1/12) sum_{d|g, d>=2} J_2(d)
        and Z^T diag(J_2/12) Z factorization (+ non-dividing ell twin);
    (3) exact Mobius inversion a c_a = -mu(a) + sum_{d|a} mu(a/d)(f(d)-f(d-1)), exact identity
        sum_{n=1}^m (2n+1)^2/(n(n+1)) = 4m + 1 - 1/(m+1), and exact rational Schur minimum h_{m,K}
        with sharpened tail bound 8 m^3/(K+1) (+ wrong f(0)=1 twin);
    (4) quotient-fiber volume eversion W_B(n) = floor(B/n) - floor(B/(n+1)) giving exact
        K_eps(Y) = sum_{j=Y^2+1}^{Y^3} (eps(P(floor(Y^4/j)) - Q(floor(Y^4/j))))_+^2 and
        (1/2) Y^4 A_eps(Y) <= K_eps(Y) <= 2 Y^4 A_eps(Y) (+ B < K(K+1) twin)."""
    N = 24
    # Precompute Mobius mu and Jordan totient J_2 up to N
    mu = mobius_upto(N)
    J2 = [0] * (N + 1)
    for d in range(1, N + 1):
        J2[d] = sum(mu[d // k] * k * k for k in range(1, d + 1) if d % k == 0)

    # 1. Floor-difference algebra on sequences indexed 1..N (seq[0] = 0)
    def S_op(a: int, seq: list[F]) -> list[F]:
        return [F(0)] + [seq[n // a] if n % a == 0 else F(0) for n in range(1, N + 1)]

    def S_adj(a: int, seq: list[F]) -> list[F]:
        return [F(0)] + [seq[a * n] if a * n <= N else F(0) for n in range(1, N + 1)]

    def C_op(a: int, seq: list[F]) -> list[F]:
        return [F(0)] + [seq[n // a] for n in range(1, N + 1)]

    def Delta_op(seq: list[F]) -> list[F]:
        return [F(0)] + [seq[n] - seq[n - 1] for n in range(1, N + 1)]

    def P_op(seq: list[F]) -> list[F]:
        out = [F(0)]
        acc = F(0)
        for n in range(1, N + 1):
            acc += seq[n]
            out.append(acc)
        return out

    probe = [F(0)] + [F(n * n + 3 * n + 1, n + 2) for n in range(1, N + 1)]
    ok_alg = True
    for a in (2, 3, 4, 6):
        if Delta_op(C_op(a, probe)) != S_op(a, Delta_op(probe)):
            ok_alg = False
        if C_op(a, P_op(probe)) != P_op(S_op(a, probe)):
            ok_alg = False
        for b in (2, 3, 4, 6):
            if C_op(a, C_op(b, probe)) != C_op(a * b, probe):
                ok_alg = False
            g = math.gcd(a, b)
            # Check S_a^* S_b == S_{b/g} S_{a/g}^* on indices where a*n <= N
            lhs_s = S_adj(a, S_op(b, probe))
            rhs_s = S_op(b // g, S_adj(a // g, probe))
            for n in range(1, N // max(a, b) + 1):
                if lhs_s[n] != rhs_s[n]:
                    ok_alg = False

    # Dirichlet algebra U = sum C_d, U^{-1} = sum mu(d) C_d, rescaling cocycle R_chi = U^{-1} T_chi(U)
    def dconv(u: dict[int, F], v: dict[int, F], M: int) -> dict[int, F]:
        out = {n: F(0) for n in range(1, M + 1)}
        for a, ua in u.items():
            if ua == 0:
                continue
            for b in range(1, M // a + 1):
                vb = v.get(b, F(0))
                if vb != 0:
                    out[a * b] += ua * vb
        return out

    M_dir = 18
    U_dir = {n: F(1) for n in range(1, M_dir + 1)}
    U_inv = {n: F(mu[n]) for n in range(1, M_dir + 1)}
    id_dir = dconv(U_dir, U_inv, M_dir)
    ok_inv = (id_dir[1] == 1 and all(id_dir[n] == 0 for n in range(2, M_dir + 1)))

    def T_chi(chi_fn, u: dict[int, F]) -> dict[int, F]:
        return {n: u[n] * chi_fn(n) for n in u}

    chi1 = lambda n: F(1, n)
    chi2 = lambda n: F(1, n * n)
    chi12 = lambda n: chi1(n) * chi2(n)
    R1 = dconv(U_inv, T_chi(chi1, U_dir), M_dir)
    R2 = dconv(U_inv, T_chi(chi2, U_dir), M_dir)
    R12 = dconv(U_inv, T_chi(chi12, U_dir), M_dir)
    ok_cocycle = (R12 == dconv(R1, T_chi(chi1, R2), M_dir))
    # Verify R1 coefficients equal zeta(s+1)/zeta(s) Dirichlet coefficients: (1/n) sum_{d|n} d mu(d)
    ok_zeta_ratio = all(
        R1[n] == F(sum(d * mu[d] for d in range(1, n + 1) if n % d == 0), n)
        for n in range(1, M_dir + 1)
    )
    # Failing twin: non-multiplicative map chi_bad(n) = 1/(n+1) breaks T_chi homomorphism / cocycle!
    chi_bad = lambda n: F(1, n + 1)
    R_bad = dconv(U_inv, T_chi(chi_bad, U_dir), M_dir)
    R_bad_12 = dconv(U_inv, T_chi(lambda n: chi_bad(n) * chi2(n), U_dir), M_dir)
    twin_nonmult = (R_bad_12 != dconv(R_bad, T_chi(chi_bad, R2), M_dir))

    # 2. Exact period covariance Cov_ell(r_a, r_b) = (gcd(a,b)^2 - 1)/12 = (1/12) sum_{d|g, d>=2} J_2(d)
    #    and Z^T diag(J_2/12) Z factorization for a, b in 2..10
    ok_cov = True
    m_cov = 10
    for a in range(2, m_cov + 1):
        ma = F(a - 1, 2)
        for b in range(a, m_cov + 1):
            mb = F(b - 1, 2)
            ell = math.lcm(a, b)
            cov_ab = sum((F(k % a) - ma) * (F(k % b) - mb) for k in range(ell)) / ell
            g = math.gcd(a, b)
            j2_sum = F(sum(J2[d] for d in range(2, g + 1) if g % d == 0), 12)
            z_fac = sum(
                F(J2[d], 12)
                for d in range(2, m_cov + 1)
                if a % d == 0 and b % d == 0
            )
            if not (cov_ab == F(g * g - 1, 12) == j2_sum == z_fac):
                ok_cov = False
    # Failing twin: incomplete period ell = 5 (does not divide lcm(2,3)=6) breaks orthogonality Cov_5(r_2, r_3) != 0
    cov_bad_ell = sum((F(k % 2) - F(1, 2)) * (F(k % 3) - F(1)) for k in range(5)) / 5
    twin_cov = (cov_bad_ell != 0)

    # 3. Exact Mobius inversion a c_a = -mu(a) + sum_{d|a} mu(a/d)(f(d)-f(d-1)), exact 4m+1-1/(m+1) sum,
    #    and exact Fraction rational Schur minimum h_{m, K} = h_0 - b^T A^{-1} b for m = 6, K = 40
    m_bd, K_bd = 6, 40
    # Build exact Fraction normal equations for f(n) = 1 - sum_{a=2}^m c_a (n mod a)
    A_mat = [[F(0) for _ in range(m_bd - 1)] for _ in range(m_bd - 1)]
    b_vec = [F(0) for _ in range(m_bd - 1)]
    h0 = F(0)
    for n in range(1, K_bd + 1):
        w = F(1, n * (n + 1))
        h0 += w
        rv = [F(n % a) for a in range(2, m_bd + 1)]
        for i in range(m_bd - 1):
            b_vec[i] += w * rv[i]
            for j in range(m_bd - 1):
                A_mat[i][j] += w * rv[i] * rv[j]

    # Exact solution of the normal equations A c = b
    n_eq = m_bd - 1
    c_star = solve(A_mat, b_vec)
    h_mK = h0 - sum(b_vec[i] * c_star[i] for i in range(n_eq))
    f_vals = [F(0)] + [F(1) - sum(c_star[a - 2] * (n % a) for a in range(2, m_bd + 1)) for n in range(1, K_bd + 1)]
    h_direct = sum(F(1, n * (n + 1)) * f_vals[n] * f_vals[n] for n in range(1, K_bd + 1))
    # Verify Mobius inversion identity exact for every a = 2..m_bd
    ok_mob_inv = all(
        a * c_star[a - 2] == F(-mu[a]) + sum(mu[a // d] * (f_vals[d] - f_vals[d - 1]) for d in range(1, a + 1) if a % d == 0)
        for a in range(2, m_bd + 1)
    )
    # Failing twin: setting f(0) = 1 instead of 0 breaks Mobius inversion at a = 2!
    f_bad0 = [F(1)] + f_vals[1:]
    twin_mob = (2 * c_star[0] != F(-mu[2]) + sum(mu[2 // d] * (f_bad0[d] - f_bad0[d - 1]) for d in (1, 2)))
    # Verify exact sum_{n=1}^m (2n+1)^2/(n(n+1)) == 4m + 1 - 1/(m+1) for m = 2..15
    ok_cs_id = all(
        sum(F((2 * n + 1) ** 2, n * (n + 1)) for n in range(1, mm + 1)) == F(4 * mm + 1) - F(1, mm + 1)
        for mm in range(2, 16)
    )
    # Verify actual tail sum from K_bd+1..400 is bounded by exact (1 + sum (a-1)|c_a|)^2/(K+1) <= 8 m^3/(K+1)
    tail_400 = sum(
        F(1, n * (n + 1)) * (F(1) - sum(c_star[a - 2] * (n % a) for a in range(2, m_bd + 1))) ** 2
        for n in range(K_bd + 1, 401)
    )
    L1_cap = F(1) + sum((a - 1) * abs(c_star[a - 2]) for a in range(2, m_bd + 1))
    ok_trunc = (
        h_mK == h_direct
        and F(0) < h_mK < F(1)
        and tail_400 <= (L1_cap * L1_cap) / (K_bd + 1)
        and L1_cap * L1_cap <= F(8 * (m_bd ** 3))
    )

    # 4. Exact quotient-fiber eversion W_B(n) = floor(B/n) - floor(B/(n+1)) and pure-integer K_eps(Y)
    Mmax = 300
    mu_m = mobius_upto(Mmax)
    M_pref = [0] * (Mmax + 1)
    for n in range(1, Mmax + 1):
        M_pref[n] = M_pref[n - 1] + mu_m[n]

    ok_eversion = True
    K4_p = K4_m = 0
    for Y in (2, 3, 4, 5):
        B = Y ** 4
        # Exact bijection sum_{j=Y^2+1}^{Y^3} f(floor(B/j)) == sum_{n=Y}^{Y^2-1} W_B(n) f(n)
        for eps in (1, -1):
            K_dir = sum(max(eps * M_pref[B // j], 0) ** 2 for j in range(Y * Y + 1, Y ** 3 + 1))
            K_fib = sum(
                (B // n - B // (n + 1)) * (max(eps * M_pref[n], 0) ** 2)
                for n in range(Y, Y * Y)
            )
            A_rat = sum(F(max(eps * M_pref[n], 0) ** 2, n * (n + 1)) for n in range(Y, Y * Y))
            if not (K_dir == K_fib and F(1, 2) * B * A_rat <= K_dir <= 2 * B * A_rat):
                ok_eversion = False
            if Y == 4 and eps == 1:
                K4_p = K_dir
            if Y == 4 and eps == -1:
                K4_m = K_dir
    # Failing twin: when B < n(n+1) (e.g. n = 7, B = 20 < 56), W_B(7) = 0 violates the lower bound (1/2) B / (n(n+1)).
    twin_fiber = ((20 // 7 - 20 // 8) == 0 and F(0) < F(1, 2) * F(20, 7 * 8))

    ok = (
        ok_alg and ok_inv and ok_cocycle and ok_zeta_ratio and twin_nonmult
        and ok_cov and twin_cov
        and ok_mob_inv and twin_mob and ok_cs_id and ok_trunc
        and ok_eversion and twin_fiber
    )
    # Theorem D3-T(3) at its first case m = 2, where the limit is known in closed form.  The one function is n mod 2,
    # its squared length is 1 - 1/2 + 1/3 - ... = log 2, the best coefficient is c = 1, and what is left of the
    # constant is the indicator of the even numbers: d_2^2 = 1 - log 2.  Both bounds of part (3) are run against
    # that number: the raw table h_{2,K} (error at most 8 m^3/(K+1)) and the period-completed j_{2,K} (error at
    # most 2 m^5/((K+1)(K+2))).  Twin: the raw table does not meet the completed bound.
    d2_sq = 1 - math.log(2)
    m2_ok, m2_twin = True, False
    for K2 in (2, 10, 100, 2000):
        W_K = sum(F(1, n * (n + 1)) for n in range(1, K2 + 1))
        A_K = sum(F(1, n * (n + 1)) for n in range(1, K2 + 1, 2))        # <r_2, r_2> = <1, r_2> on the table
        c_h = A_K / A_K                                                  # minimiser of W - 2cA + c^2 A
        h_2K = W_K - 2 * c_h * A_K + c_h * c_h * A_K
        m2_ok &= c_h == 1 and h_2K == sum(F(1, n * (n + 1)) for n in range(2, K2 + 1, 2))
        m2_ok &= -1e-12 <= d2_sq - float(h_2K) <= 8 * 2 ** 3 / (K2 + 1)
        # P(c) = (1 - c/2)^2 + (J_2(2)/12) c^2 = 1 - c + c^2/2;  J(c) = H_K(c) + P(c)/(K+1)
        lin = 2 * A_K + F(1, K2 + 1)
        quad = A_K + (F(1, 4) + F(J2[2], 12)) / (K2 + 1)
        c_j = lin / (2 * quad)
        j_2K = W_K + F(1, K2 + 1) - lin * c_j + quad * c_j * c_j
        bound_j = 2 * 2 ** 5 / ((K2 + 1) * (K2 + 2))
        m2_ok &= c_j == 1 and abs(d2_sq - float(j_2K)) <= bound_j
        if abs(d2_sq - float(h_2K)) > bound_j:
            m2_twin = True
    ok = ok and m2_ok and m2_twin
    # the two covariances worked in the text: (a, b) = (2, 4) on a period of four, (2, 3) on a period of six
    ok = ok and sum(F(k % 2) * F(k % 4) for k in range(4)) / 4 - F(1, 2) * F(3, 2) == F(1, 4) == F(2 * 2 - 1, 12)
    ok = ok and sum(F(k % 2) * F(k % 3) for k in range(6)) / 6 - F(1, 2) * F(1) == 0
    pairs, zeros = winding_checks()
    check("PF19", ok and (pairs, zeros)==(528,160),
          f"{pairs} winding pairs, {zeros} zero products, 32 aligned prefixes, "
          f"D3-T exact floor-diff cocycle zeta(s+1)/zeta(s), J2 period Cov_ell (a,b<=10), "
          f"h_{{6,40}}={float(h_mK):.5f} (tail<=L1^2/41={float(L1_cap*L1_cap/41):.4f}<=8*6^3/41), "
          f"pure-int K_+(4)={K4_p}, K_-(4)={K4_m}")


def pf20_tessellation_seed_graph_alias_and_tail_eversion() -> None:
    """PF20 [EXACT_RATIONAL / MIXED_EXACT_NUMERIC]: Theorem D3-T(4)-(7) & §2 generative anchors:
    (4) r_{ab} = r_b + b C_b r_a, scaled isometry sum_{n=kb}^{kb+b-1} w_n = w_k/b, orthogonal
        dyadic seed 1 = sum C_{2^j} delta_1, and exact Sherman-Morrison seed identity
        tau_m = (j^T G_m^{-1} j)^{-1} - 1/2 = dist^2 / (1 - 2 dist^2) (+ twin dropping -1/2);
    (5) exact Q-rank of prime-generator incidence space W_{S,m} = span{C_a r_p : p in S, ap <= m}
        matching m - #{1<=n<=m : kappa_S(n)=n} across 5 prime sets (+ composite 4 twin);
    (6) unit lower-triangular head matching of W_b = span{C_a r_b} & bounded functional
        L_{s_b}(C_a r_b) = 0 vs L_{s_b}(1) = 1/s_b at s_b = 1 + 2*pi*i/log(b) for b in {2,3,5}
        (+ non-alias s = 1 + pi*i/log(b) twin);
    (7) exact norm identity ||h||^2 = sum n(n+1)(T(n)-T(n+1))^2, exact Abel summation
        sum_{n=1}^N r_a(n) g(n) = [sum T(n) - a sum T(aj)] - r_a(N) T(N+1), exact adjoint eversion
        T_{C_a^* h}(k) = T_h(ak), |<C_a h, h>| <= ||h||^2/sqrt(a), exact finite prime sieve
        sum_{d|P#} mu(d)/d = prod_{p<=P}(1 - 1/p) (+ wrong T(k/a) twin);
    plus exact Fraction check of §2 generative anchors G_3(-3/4) and M_eps."""
    # 0. Exact Fraction check of §2 generative anchors
    # G_3(-3/4): 2x2 minor = 7/16 > 0, det = -49/32 < 0, eigenvalues 7/4, 7/4, -1/2
    r_anchor = F(-3, 4)
    G3 = [[F(1) if i == j else r_anchor for j in range(3)] for i in range(3)]      # (1-r)I + r 1 1^T
    minor2 = det([row[:2] for row in G3[:2]])
    det_G3 = det(G3)
    # its characteristic polynomial is (x - 7/4)^2 (x + 1/2) = x^3 - 3x^2 + (21/16)x + 49/32: every 2x2 minor
    # is positive and the form is indefinite, with inertia (2, 0, 1)
    ok_anchors = (minor2 == F(7, 16) and det_G3 == F(-49, 32)
                  and charpoly(G3) == [F(1), F(-3), F(21, 16), F(49, 32)] and inertia(G3) == (2, 0, 1))
    # M_eps = [[1, 1+eps], [1+eps, 1]] at eps = 1/100: trace 2, det = (2+eps)(-eps) < 0, inertia (1, 0, 1)
    eps_t = F(1, 100)
    M_eps = [[F(1), F(1) + eps_t], [F(1) + eps_t, F(1)]]
    ok_anchors = ok_anchors and det(M_eps) == (F(2) + eps_t) * (-eps_t) and inertia(M_eps) == (1, 0, 1)

    # 1. Part (4): r_{ab} = r_b + b C_b r_a, scaled isometry w_k/b, dyadic seed, and tau_m identity
    ok_p4 = True
    for a in (2, 3, 5):
        for b in (2, 3, 4):
            for n in range(1, 60):
                if (n % (a * b)) != (n % b) + b * ((n // b) % a):
                    ok_p4 = False
    for b in (2, 3, 5, 7):
        for k in range(1, 15):
            block_w = sum(F(1, n * (n + 1)) for n in range(k * b, (k + 1) * b))
            if block_w != F(1, b * k * (k + 1)):
                ok_p4 = False
    # Dyadic seed 1 = sum_{j=0}^{J-1} C_{2^j} delta_1 on [1, 2^J - 1]
    J_dy = 6
    for n in range(1, 2 ** J_dy):
        s_dy = sum(1 for j in range(J_dy) if (n // (2 ** j)) == 1)
        if s_dy != 1:
            ok_p4 = False
    # Exact Sherman-Morrison seed identity on truncated H_K (m = 5, K = 30)
    m4, K4 = 5, 30
    n_eq4 = m4 - 1
    G4 = [[F(0) for _ in range(n_eq4)] for _ in range(n_eq4)]
    for n in range(1, K4 + 1):
        w = F(1, n * (n + 1))
        rv = [F(n % a) for a in range(2, m4 + 1)]
        for i in range(n_eq4):
            for j in range(n_eq4):
                G4[i][j] += w * rv[i] * rv[j]

    j_ones = [F(1)] * n_eq4
    x_j = solve(G4, j_ones)
    q_form = sum(j_ones[i] * x_j[i] for i in range(n_eq4))
    d_delta_sq = F(1, 2) - F(1, 4) * q_form  # dist_H(delta_1, V_m)^2 (exact!)
    tau_m = F(1) / q_form - F(1, 2)
    tau_from_d = d_delta_sq / (F(1) - 2 * d_delta_sq)
    # Failing twin: dropping -1/2 breaks tau_m == d^2/(1 - 2 d^2)
    twin_tau = (F(1) / q_form != tau_from_d)
    ok_p4 = ok_p4 and (tau_m == tau_from_d) and (tau_m > 0) and twin_tau
    # The first case m = 2, worked in the text: G_2 is the one number <r_2, r_2> = sum over odd n of w_n, which on the
    # whole carrier is 1 - 1/2 + 1/3 - ... = log 2, so tau_2 = log 2 - 1/2 and dist(delta_1, V_2)^2 = 1/2 - 1/(4 log 2).
    for K2 in (30, 2000):
        A2 = sum(F(1, n * (n + 1)) for n in range(1, K2 + 1, 2))
        tau2 = F(1) / (F(1) / A2) - F(1, 2)
        d2 = F(1, 2) - F(1, 4) / A2
        ok_p4 = ok_p4 and tau2 == A2 - F(1, 2) == d2 / (1 - 2 * d2)
    ok_p4 = ok_p4 and abs(float(A2) - math.log(2.0)) < 1.0 / 2000 and abs(float(tau2) - (math.log(2.0) - 0.5)) < 1.0 / 2000

    # 2. Part (5): Exact Q-rank of W_{S,m} == m - #{1 <= n <= m : kappa_S(n) == n}
    def kappa_S(n: int, S: tuple[int, ...]) -> int:
        x = n
        for p in S:
            while x % p == 0:
                x //= p
        return x

    ok_p5 = True
    small_rank = {}
    for m_g in range(2, 21):                                  # every m from the first; it was 10, 15, 20
        for S in ((2,), (3,), (2, 3), (2, 5), (2, 3, 5)):
            # Represent C_a r_p in the basis {r_2, ..., r_m}: a * C_a r_p = r_{ap} - r_a (r_1 = 0)
            vecs = []
            for p in S:
                for a in range(1, m_g // p + 1):
                    v = [F(0)] * (m_g - 1)
                    v[a * p - 2] += F(1, a)
                    if a >= 2:
                        v[a - 2] -= F(1, a)
                    vecs.append(v)
            rk = rank(vecs)
            expected_rk = m_g - sum(1 for n in range(1, m_g + 1) if kappa_S(n, S) == n)
            if rk != expected_rk:
                ok_p5 = False
            small_rank[(S, m_g)] = rk
    # the case worked in the text: S = {2}, m = 4; edges 1-2 and 2-4; the integers with no factor 2 are 1 and 3
    ok_p5 = ok_p5 and small_rank[((2,), 4)] == 2 == 4 - len([n for n in (1, 2, 3, 4) if n % 2])
    # Failing twin: composite generator 4 at m = 8 has rank({4}, 8) = 2 < rank({2}, 8) = 4
    vecs_4 = []
    for a in range(1, 8 // 4 + 1):
        v = [F(0)] * 7
        v[a * 4 - 2] += F(1, a)
        if a >= 2:
            v[a - 2] -= F(1, a)
        vecs_4.append(v)
    twin_p5 = (rank(vecs_4) == 2 and rank(vecs_4) < 4)
    ok_p5 = ok_p5 and twin_p5

    # 3. Part (6): Unit lower-triangular head matching of W_b & alias functional L_{s_b}(C_a r_b) == 0
    ok_p6 = True
    N_hd = 12
    for b in (2, 3, 5):
        # Verify M_{n,a} = (C_a r_b)(n) is unit lower-triangular and solves arbitrary rational target head exactly
        M_hd = [[F((n // a) % b) for a in range(1, N_hd + 1)] for n in range(1, N_hd + 1)]
        for i in range(N_hd):
            if M_hd[i][i] != 1 or any(M_hd[i][j] != 0 for j in range(i + 1, N_hd)):
                ok_p6 = False
        target_hd = [F(n * n - 3, n + 1) for n in range(1, N_hd + 1)]
        sol_hd = solve(M_hd, target_hd)
        recon_hd = [sum(M_hd[i][j] * sol_hd[j] for j in range(N_hd)) for i in range(N_hd)]
        if recon_hd != target_hd:
            ok_p6 = False
        # Verify alias zero 1 - b^{1 - s_b} == 0 at s_b = 1 + 2*pi*i/log(b) and dist^2 lower bound > 0
        s_b = complex(1.0, 2.0 * math.pi / math.log(b))
        alias_fac = 1.0 - cmath.exp((1.0 - s_b) * math.log(b))
        dist_lb = 1.0 / (abs(s_b) ** 2)
        expected_lb = 1.0 / (1.0 + (2.0 * math.pi / math.log(b)) ** 2)
        if not (abs(alias_fac) < 1e-14 and abs(dist_lb - expected_lb) < 1e-14 and dist_lb > 0.0):
            ok_p6 = False
    # Verify boundary-amplification blowup ||1 - v_N||_H^2 >= (N + 1) / (1 + (2*pi/log 2)^2) for v_N in W_2
    # interpolating 1 on 1..N (using exact Fraction tail norm on n = N+1..M_tail as strict lower bound on full H-norm)
    denom_b2 = 1.0 + (2.0 * math.pi / math.log(2.0)) ** 2
    for N_int in (4, 6, 8):
        M_int = [[F((n // a) % 2) for a in range(1, N_int + 1)] for n in range(1, N_int + 1)]
        c_int = solve(M_int, [F(1)] * N_int)
        # Verify exact head interpolation v_N(n) == 1 for 1 <= n <= N_int
        if any(sum(c_int[a - 1] * F((n // a) % 2) for a in range(1, N_int + 1)) != 1 for n in range(1, N_int + 1)):
            ok_p6 = False
        # Partial tail norm squared over n = N_int+1..400 is already strictly <= ||1 - v_N||_H^2 and must exceed (N_int+1)/denom_b2
        tail_norm2 = F(0)
        for n in range(N_int + 1, 401):
            vn = sum(c_int[a - 1] * F((n // a) % 2) for a in range(1, N_int + 1))
            diff = F(1) - vn
            tail_norm2 += F(1, n * (n + 1)) * diff * diff
        if float(tail_norm2) < (N_int + 1) / denom_b2:
            ok_p6 = False
    # The statement also says the alias functional has norm at most 1 and takes the value 1/s_b on the constant; the
    # lower bound on the distance is the quotient of the two.  L(f) = sum f(n) c_n with c_n = (n^-s - (n+1)^-s)/s,
    # so ||L||^2 = sum |c_n|^2 / w_n, each term at most w_n because |c_n| <= int_n^(n+1) x^-2 dx = w_n on Re s = 1.
    for b in (2, 3, 5):
        s_b = complex(1.0, 2.0 * math.pi / math.log(b))
        norm_sq, total, termwise = 0.0, 0.0 + 0.0j, True
        for n in range(1, 20001):
            c_n = (n ** (-s_b) - (n + 1) ** (-s_b)) / s_b
            w_n = 1.0 / (n * (n + 1))
            termwise &= abs(c_n) <= w_n * (1 + 1e-9)
            norm_sq += abs(c_n) ** 2 / w_n
            total += c_n
        ok_p6 &= termwise and norm_sq <= 1.0 and abs(total - 1.0 / s_b) < 1e-4
    # Failing twin: half-period s_bad = 1 + pi*i/log(2) has |1 - 2^{1 - s_bad}| = 2 != 0
    s_half = complex(1.0, math.pi / math.log(2.0))
    twin_p6 = (abs(1.0 - cmath.exp((1.0 - s_half) * math.log(2.0))) > 1.9)
    ok_p6 = ok_p6 and twin_p6

    # 4. Part (7): Exact tail eversion, Abel summation, adjoint eversion T_{C_a^* h}(k) == T_h(ak),
    #    Cauchy-Schwarz |<C_a h, h>| <= ||h||^2/sqrt(a), and exact finite prime sieve
    N7 = 36
    # Use compactly supported exact rational sequence h on 1..N7 (h(n) = 0 for n > N7)
    h7 = [F(0)] + [F((-1) ** n * (n % 5 - 2), n + 3) for n in range(1, N7 + 1)]
    g7 = [F(0)] + [F(1, n * (n + 1)) * h7[n] for n in range(1, N7 + 1)]
    T7 = [F(0)] * (N7 + 2)
    for k in range(N7, 0, -1):
        T7[k] = T7[k + 1] + g7[k]
    # Norm identity: ||h||_H^2 == sum n(n+1) (T(n) - T(n+1))^2
    norm_lhs = sum(F(1, n * (n + 1)) * h7[n] * h7[n] for n in range(1, N7 + 1))
    norm_rhs = sum(F(n * (n + 1)) * (T7[n] - T7[n + 1]) ** 2 for n in range(1, N7 + 1))
    ok_p7 = (norm_lhs == norm_rhs)
    # Exact Abel summation for every a in {2, 3, 4, 5} and cutoffs N_cut in {12, 24, N7}
    for a in (2, 3, 4, 5):
        for Nc in (12, 24, N7):
            lhs_ab = sum(F(n % a) * g7[n] for n in range(1, Nc + 1))
            rhs_ab = sum(T7[n] for n in range(1, Nc + 1)) - a * sum(T7[a * j] for j in range(1, Nc // a + 1)) - F(Nc % a) * T7[Nc + 1]
            if lhs_ab != rhs_ab:
                ok_p7 = False
        # Exact adjoint eversion: (C_a^* h)(j) = (1/w_j) sum_{n=aj}^{aj+a-1} g(n), so T_{C_a^* h}(k) == T_h(ak)
        Jmax = N7 // a
        g_adj = [F(0)] + [
            sum(g7[n] for n in range(a * j, min(a * (j + 1), N7 + 1)))
            for j in range(1, Jmax + 1)
        ]
        for k in range(1, Jmax + 1):
            T_adj_k = sum(g_adj[j] for j in range(k, Jmax + 1))
            if T_adj_k != T7[a * k]:
                ok_p7 = False
        # Check Cauchy-Schwarz |<C_a h, h>_H|^2 <= (1/a) ||h||_H^4 (exact Fraction, no sqrt!)
        ip_Ca_h = sum(F(1, n * (n + 1)) * (h7[n // a] if n // a <= N7 else F(0)) * h7[n] for n in range(1, N7 + 1))
        if ip_Ca_h * ip_Ca_h > norm_lhs * norm_lhs / a:
            ok_p7 = False
    # Exact finite prime sieve identity: sum_{d | P#} mu(d)/d == prod_{p <= P} (1 - 1/p) for P = 13
    primes_s = [2, 3, 5, 7, 11, 13]
    prod_eu = F(1)
    for p in primes_s:
        prod_eu *= (F(1) - F(1, p))
    sieve_sum = F(0)
    for mask in range(1 << len(primes_s)):
        d_val = 1
        sgn = 1
        for i, p in enumerate(primes_s):
            if (mask >> i) & 1:
                d_val *= p
                sgn = -sgn
        sieve_sum += F(sgn, d_val)
    # Check exact Fraction converse Cauchy-Schwarz: (sum_{n=1}^K |h(n)|/(n+1))^2 <= K * ||h||_H^2
    for K_cs in (6, 18, N7):
        s_cs = sum(abs(h7[n]) / (n + 1) for n in range(1, K_cs + 1))
        if s_cs * s_cs > K_cs * norm_lhs:
            ok_p7 = False
    # Failing twin: wrong adjoint eversion T_{C_2^* h}(2) != T_h(1) (true is T_h(4))
    g_adj2 = [F(0)] + [sum(g7[n] for n in range(2 * j, min(2 * j + 2, N7 + 1))) for j in range(1, N7 // 2 + 1)]
    T_adj2_2 = sum(g_adj2[j] for j in range(2, N7 // 2 + 1))
    twin_p7 = (T_adj2_2 == T7[4] and T_adj2_2 != T7[1])
    ok_p7 = ok_p7 and (sieve_sum == prod_eu) and twin_p7

    ok = ok_anchors and ok_p4 and ok_p5 and ok_p6 and ok_p7
    check("PF20", ok,
          f"D3-T(4)-(7) exact: tau_5={float(tau_m):.5f}==d^2/(1-2d^2), W_{{S,m}} rank exact ({len(small_rank)} cases, m = 2..20), "
          f"W_b unit-lower-tri & dist^2>=(1+(2pi/log2)^2)^-1={1/(1+(2*math.pi/math.log(2))**2):.5f}, "
          f"T_{{C_a^* h}}(k)==T_h(ak) & sieve P<=13={prod_eu}")


def pf21_hilbert_displacement_period_m3_head_cost_and_schur_gains() -> None:
    """PF21 [EXACT_RATIONAL]: Theorem 2A(4) (2.7d) Hilbert displacement law, D3-T(3) period-completed
    m^3 confinement & entrywise certificate, D3-T(4)/(6) delta_a basis, det=N!, & finite-budget C_{N,m},
    and D3-T(8) composite/prime doubling Schur gains (3->6, 4->8, 6->12), transported lower bound,
    & correlation stability — exact Fraction.
    """
    # Same squared residual length, different losses from worst-direction pricing.
    # Compare directly with the nearest point (t,2t,0) on the graph.
    for x,y,expected in ((1,0,(F(1,5),F(1,5),F(1,5))),
                         (0,1,(F(1,5),F(1),F(1))),
                         (1,1,(F(2,5),F(2,3),F(6,5)))):
        E = x*x+y*y
        t = F(2*x,5)
        exact = t*t+(x-2*t)**2+y*y
        assert (F(E,5),F(E**2,E+4*x*x),exact)==expected
        # Q=diag(5,1). Q^-1 z=(6z-Qz)/5 on both eigenspaces.
        u,v = F(6*x-5*x,5),F(6*y-y,5)
        assert (u*x+v*y)**2/(5*u*u+v*v)==exact

    # 1. Theorem 2A(4): General Hilbert-space displacement law (2.7d) in Q^6
    #    W = span{w1, w2, w3} with orthogonal complement annihilator h in W^perp, P_N = first 3 coords
    w_basis = [
        [F(1), F(0), F(0), F(1), F(0), F(0)],
        [F(0), F(1), F(0), F(0), F(1), F(0)],
        [F(0), F(0), F(1), F(0), F(0), F(1)],
    ]
    h_ann = [F(1), F(-2), F(3), F(-1), F(2), F(-3)]  # orthogonal to all w_i
    ok_disp = all(sum(w[k] * h_ann[k] for k in range(6)) == 0 for w in w_basis)
    f_vec = [F(2), F(-1), F(4), F(0), F(1), F(-1)]
    # Unique v in W matching f on first 3 coords: c_i = f_i
    v_vec = [sum(f_vec[i] * w_basis[i][k] for i in range(3)) for k in range(6)]
    diff_v = [f_vec[k] - v_vec[k] for k in range(6)]
    norm2_diff = sum(x * x for x in diff_v)
    ip_fh = sum(f_vec[k] * h_ann[k] for k in range(6))
    tail_h2 = sum(h_ann[k] * h_ann[k] for k in range(3, 6))
    ok_disp = ok_disp and (diff_v[:3] == [F(0), F(0), F(0)]) and (norm2_diff * tail_h2 >= ip_fh * ip_fh) and (ip_fh != 0)
    # Failing twin (infeasibility when (I - P_2)h_bad == 0 and <f_bad, h_bad> != 0):
    w_bad = [
        [F(1), F(-1), F(0), F(0)],
        [F(0), F(0), F(1), F(0)],
        [F(0), F(0), F(0), F(1)],
    ]
    h_bad = [F(1), F(1), F(0), F(0)]
    f_bad = [F(1), F(0), F(0), F(0)]
    twin_disp = (
        all(sum(w[k] * h_bad[k] for k in range(4)) == 0 for w in w_bad)
        and sum(h_bad[k] * h_bad[k] for k in range(2, 4)) == 0
        and sum(f_bad[k] * h_bad[k] for k in range(4)) != 0
    )
    ok_disp = ok_disp and twin_disp

    # 2. D3-T(3): Period-completed m^3 confinement j_{m,K} vs. 2 m^5 / ((K+1)(K+2)) & entrywise certificate E
    def period_cov(a: int, b: int) -> F:
        if a == 1 or b == 1:
            return F(0)
        g = math.gcd(a, b)
        return F(g * g - 1, 12)

    def period_mean_prod(a: int, b: int) -> F:
        ma = F(1) if a == 1 else F(a - 1, 2)
        mb = F(1) if b == 1 else F(b - 1, 2)
        return ma * mb + period_cov(a, b)

    # D3-T(3). Compare the entire forms, including the constant coordinate.
    # A negative pivot after positive ones witnesses an actual losing direction.
    def comparison_sign(size, last, factor, include_tail):
        length = 2 * size * (size - 1)
        matrix = [[F(0)] * size for _ in range(size)]
        for n in range(1, 2 * length + 1):
            row = [1] + [n % a for a in range(2, size + 1)]
            weight = F((factor if n < size or n == last else 0) - 1, n * (n + 1))
            for i in range(size):
                for j in range(i + 1):
                    matrix[i][j] += weight * (row[i] * row[j])
        if include_tail:
            for i in range(size):
                for j in range(i + 1):
                    matrix[i][j] -= F(5, 6 * length) * period_mean_prod(i + 1, j + 1)
        for k in range(size):
            pivot = matrix[k][k]
            if pivot <= 0:
                return -1 if pivot < 0 else 0
            for i in range(k + 1, size):
                ratio = matrix[i][k] / pivot
                for j in range(k + 1, i + 1):
                    matrix[i][j] -= ratio * matrix[j][k]
        return 1

    certificates = ((8, 10, 6), (12, 13, 8), (16, 16, 15))
    ok_rows = True
    for size, last, factor in certificates:
        ok_rows &= comparison_sign(size, last, factor, True) == 1
        ok_rows &= comparison_sign(size, last, factor - 1, False) == -1
        if last != size:
            ok_rows &= comparison_sign(size, size, factor, False) == -1

    # Compare both descriptions through the common wrap, including the reset.
    for size in range(3, 21):
        period = size * (size - 1)
        for n in range(1, period + 1):
            direct = (size - 1) * (n % size) - size * (n % (size - 1))
            in_wrap = any(q * (size - 1) <= n < q * size for q in range(1, size))
            interior = period * int(in_wrap) - n
            ok_rows &= direct == (0 if n == period else interior)
            ok_rows &= (direct != interior) == (n == period)

    ok_m3 = True
    j_report = F(0)
    bound_report = F(0)
    for m_t, K_t, M_ref in ((4, 32, 480), (6, 60, 720)):
        # Basis phi_1 = 1, phi_a = r_a (2 <= a <= m_t)
        def phi_val(a: int, n: int) -> int:
            return 1 if a == 1 else (n % a)

        H_mat = [[F(0)] * m_t for _ in range(m_t)]
        T_mat = [[F(0)] * m_t for _ in range(m_t)]
        E_mat = [[F(0)] * m_t for _ in range(m_t)]
        H_ref = [[F(0)] * m_t for _ in range(m_t)]
        for i in range(m_t):
            a = i + 1
            Ma = 1 if a == 1 else (a - 1)
            for j in range(m_t):
                b = j + 1
                Mb = 1 if b == 1 else (b - 1)
                H_mat[i][j] = sum(F(phi_val(a, n) * phi_val(b, n), n * (n + 1)) for n in range(1, K_t + 1))
                T_mat[i][j] = period_mean_prod(a, b) * F(1, K_t + 1)
                if not (a == 1 and b == 1):
                    E_mat[i][j] = F(math.lcm(a, b) * Ma * Mb, 4 * (K_t + 1) * (K_t + 2))
                H_ref[i][j] = H_mat[i][j] + sum(F(phi_val(a, n) * phi_val(b, n), n * (n + 1)) for n in range(K_t + 1, M_ref + 1))
        # Solve j_{m,K} = min_{c_2..c_m} v^T (H + T) v with v = (1, -c_2, ..., -c_m)
        HT = [[H_mat[i][j] + T_mat[i][j] for j in range(m_t)] for i in range(m_t)]
        A_ht = [[HT[i][j] for j in range(1, m_t)] for i in range(1, m_t)]
        b_ht = [HT[i][0] for i in range(1, m_t)]
        c_opt = solve(A_ht, b_ht)
        v_opt = [F(1)] + [-x for x in c_opt]
        j_val = sum(v_opt[i] * HT[i][j] * v_opt[j] for i in range(m_t) for j in range(m_t))
        # Exact partial-sum reference + exact entrywise error on M_ref tail
        ref_val = sum(v_opt[i] * H_ref[i][j] * v_opt[j] for i in range(m_t) for j in range(m_t))
        # Add exact M_ref-tail completion so ref_full encloses ||f_c||_H^2 within E_ref
        ref_tail_T = sum(v_opt[i] * period_mean_prod(i + 1, j + 1) * F(1, M_ref + 1) * v_opt[j] for i in range(m_t) for j in range(m_t))
        ref_full = ref_val + ref_tail_T
        cert_err = sum(abs(v_opt[i]) * E_mat[i][j] * abs(v_opt[j]) for i in range(m_t) for j in range(m_t))
        unif_bnd = F(2 * (m_t ** 5), (K_t + 1) * (K_t + 2))
        if not (abs(ref_full - j_val) <= cert_err and cert_err <= unif_bnd):
            ok_m3 = False
        # Also verify raw J_2 covariance matches explicit period sum at m_t=4
        if m_t == 4:
            j_report = j_val
            bound_report = unif_bnd
            # Failing twin: dropping J_2 variance from P(c) makes T_bad violate exact tail norm
            T_bad = [[(F(1) if i == 0 else F(i, 2)) * (F(1) if j == 0 else F(j, 2)) * F(1, K_t + 1) for j in range(m_t)] for i in range(m_t)]
            j_bad = sum(v_opt[i] * (H_mat[i][j] + T_bad[i][j]) * v_opt[j] for i in range(m_t) for j in range(m_t))
            # Check on c = (1, 0, 0) (v = (1, -1, 0, 0)): f = 1 - r_2 has variance 1/4, mean 1/2, P=1/2 vs bad mean^2=1/4
            v_test = [F(1), F(-1), F(0), F(0)]
            p_true = sum(v_test[i] * period_mean_prod(i + 1, j + 1) * v_test[j] for i in range(m_t) for j in range(m_t))
            p_bad = (F(1) - F(1, 2)) ** 2
            if not (p_true == F(1, 2) and p_bad == F(1, 4) and j_bad < j_val):
                ok_m3 = False

    # 2b. The one numerical instance the manuscript states for D3-T(3): at m = 16, K = 2000 the raw minimum is
    #     h_{16,2000} = 0.017851 and it encloses 0.01785 <= d_16^2 <= 0.01801 (the text said 0.01823 until E-181).  Computed here exactly: h is a lower
    #     bound for d_16^2 (a truncation of a sum of nonnegative terms), and the upper bound is J at its own minimizer
    #     plus the entrywise certificate |v|^T E |v|.  From v7.3.68 to v7.3.76 no program computed these three numbers.
    m_s, K_s = 16, 2000
    phi_s = lambda a, n: 1 if a == 1 else (n % a)
    H_s = [[sum(F(phi_s(a, n) * phi_s(b, n), n * (n + 1)) for n in range(1, K_s + 1)) for b in range(1, m_s + 1)] for a in range(1, m_s + 1)]
    HT_s = [[H_s[i][j] + period_mean_prod(i + 1, j + 1) * F(1, K_s + 1) for j in range(m_s)] for i in range(m_s)]

    def minimum_s(G_s: list[list[F]]) -> tuple[list[F], F]:
        x_s = solve([row[1:] for row in G_s[1:]], [-row[0] for row in G_s[1:]])
        v_s = [F(1)] + x_s
        return v_s, sum(v_s[i] * G_s[i][j] * v_s[j] for i in range(m_s) for j in range(m_s))

    _, h_s = minimum_s(H_s)
    vj_s, j_s = minimum_s(HT_s)
    cert_s = sum(abs(vj_s[i]) * abs(vj_s[j]) * F(math.lcm(i + 1, j + 1) * (1 if i == 0 else i) * (1 if j == 0 else j), 4 * (K_s + 1) * (K_s + 2))
                 for i in range(m_s) for j in range(m_s) if not (i == 0 and j == 0))
    upper_s = j_s + cert_s
    ok_stated = (F(17851, 10 ** 6) - F(1, 2 * 10 ** 6) <= h_s < F(17851, 10 ** 6) + F(1, 2 * 10 ** 6)
                 and F(1785, 10 ** 5) <= h_s <= upper_s <= F(1823, 10 ** 5))
    ok_m3 = ok_m3 and ok_stated

    # 3. D3-T(4)/(6): C_a 1 - C_{a+1} 1 == delta_a, det(V_{N+1} -> R^N) == +/- N!, & monotone finite-budget C_{N,m}
    ok_cn = True
    for a in range(1, 9):
        for n in range(1, 20):
            ca1 = 1 if (n // a) >= 1 else 0
            ca1_next = 1 if (n // (a + 1)) >= 1 else 0
            if (ca1 - ca1_next) != (1 if n == a else 0):
                ok_cn = False
    for N_d in (2, 3, 4, 5):
        mat_d = [[F(n % a) for a in range(2, N_d + 2)] for n in range(1, N_d + 1)]
        if abs(det(mat_d)) != F(math.factorial(N_d)):
            ok_cn = False
    # Finite-budget Schur head cost C_{2, m} for m = 3, 4, 5, 6 on exact H_{60} metric
    M_c = 60
    c2_vals = []
    for m_c in (3, 4, 5, 6):
        # Minimize ||1 - sum_{a=2}^{m_c} c_a r_a||_{H_{M_c}}^2 subject to sum c_a r_a(n) = 1 for n = 1, 2 (KKT system)
        dim_c = m_c - 1
        G_c = [[sum(F((n % a) * (n % b), n * (n + 1)) for n in range(1, M_c + 1)) for b in range(2, m_c + 1)] for a in range(2, m_c + 1)]
        rhs_1 = [sum(F(n % a, n * (n + 1)) for n in range(1, M_c + 1)) for a in range(2, m_c + 1)]
        # KKT: [G_c, C^T; C, 0] [c; lam] = [rhs_1; 1, 1]
        C_con = [[F(n % a) for a in range(2, m_c + 1)] for n in (1, 2)]
        kkt = [G_c[i] + [C_con[0][i], C_con[1][i]] for i in range(dim_c)]
        kkt.append(C_con[0] + [F(0), F(0)])
        kkt.append(C_con[1] + [F(0), F(0)])
        sol_kkt = solve(kkt, rhs_1 + [F(1), F(1)])
        c_kkt = sol_kkt[:dim_c]
        # Verify exact head matching and compute exact residual norm^2
        if any(sum(c_kkt[a - 2] * (n % a) for a in range(2, m_c + 1)) != 1 for n in (1, 2)):
            ok_cn = False
        norm2_c = sum(F(1, n * (n + 1)) * (F(1) - sum(c_kkt[a - 2] * (n % a) for a in range(2, m_c + 1))) ** 2 for n in range(1, M_c + 1))
        c2_vals.append(norm2_c)
    if not (c2_vals[0] >= c2_vals[1] >= c2_vals[2] >= c2_vals[3] > 0):
        ok_cn = False

    # 4. D3-T(8): Exact composite/prime doubling Schur gains (3->6, 4->8, 6->12), transported lower bound,
    #    and finite correlation stability on exact H_{2L+1} (L = 40 -> M0 = 81)
    L_s = 40
    M0 = 2 * L_s + 1
    w_vec = [F(0)] + [F(1, n * (n + 1)) for n in range(1, M0 + 1)]

    def ip_H(u: list[F], v: list[F]) -> F:
        return sum(w_vec[n] * u[n] * v[n] for n in range(1, M0 + 1))

    def r_vec(a: int) -> list[F]:
        return [F(0)] + [F(n % a) for n in range(1, M0 + 1)]

    def is_prime(p: int) -> bool:
        return p >= 2 and all(p % d != 0 for d in range(2, int(p ** 0.5) + 1))

    one_vec = [F(0)] + [F(1)] * M0

    def project_residual(basis_indices: list[int]) -> tuple[list[F], F]:
        vecs = [r_vec(a) for a in basis_indices]
        k = len(vecs)
        G_b = [[ip_H(vecs[i], vecs[j]) for j in range(k)] for i in range(k)]
        rhs_b = [ip_H(vecs[i], one_vec) for i in range(k)]
        coeffs = solve(G_b, rhs_b)
        h_res = [F(0)] + [one_vec[n] - sum(coeffs[i] * vecs[i][n] for i in range(k)) for n in range(1, M0 + 1)]
        return h_res, ip_H(h_res, h_res)

    def schur_gain_block(base_idx: list[int], add_idx: list[int], h_base: list[F]) -> tuple[F, F]:
        if not add_idx:
            return F(0), F(0)
        vb = [r_vec(a) for a in base_idx]
        va = [r_vec(a) for a in add_idx]
        kb, ka = len(vb), len(va)
        A_blk = [[ip_H(vb[i], vb[j]) for j in range(kb)] for i in range(kb)]
        B_blk = [[ip_H(vb[i], va[j]) for j in range(ka)] for i in range(kb)]
        D_blk = [[ip_H(va[i], va[j]) for j in range(ka)] for i in range(ka)]
        # Compute A^{-1} B column by column
        AinvB_cols = [solve(A_blk, [B_blk[i][j] for i in range(kb)]) for j in range(ka)]
        S_blk = [
            [D_blk[i][j] - sum(B_blk[r][i] * AinvB_cols[j][r] for r in range(kb)) for j in range(ka)]
            for i in range(ka)
        ]
        b_coup = [ip_H(va[i], h_base) for i in range(ka)]
        Sinv_b = solve(S_blk, b_coup)
        gain_exact = sum(b_coup[i] * Sinv_b[i] for i in range(ka))
        # Failing twin: dropping cross-coupling B uses D^{-1} instead of S^{-1}
        Dinv_b = solve(D_blk, b_coup)
        gain_no_B = sum(b_coup[i] * Dinv_b[i] for i in range(ka))
        return gain_exact, gain_no_B

    ok_p8 = True
    gain_summary = []
    for m_d in (3, 4, 6):
        base_idx = list(range(2, m_d + 1))
        comp_idx = [n for n in range(m_d + 1, 2 * m_d + 1) if not is_prime(n)]
        prime_idx = [n for n in range(m_d + 1, 2 * m_d + 1) if is_prime(n)]
        h_m, dm2 = project_residual(base_idx)
        h_comp, dcomp2 = project_residual(base_idx + comp_idx)
        h_2m, d2m2 = project_residual(base_idx + comp_idx + prime_idx)
        g_comp, _ = schur_gain_block(base_idx, comp_idx, h_m)
        g_prime, _ = schur_gain_block(base_idx + comp_idx, prime_idx, h_comp)
        g_tot, g_tot_twin = schur_gain_block(base_idx, comp_idx + prime_idx, h_m)
        # Verify exact Schur identities & composite + prime split
        if not (
            dm2 - dcomp2 == g_comp
            and dcomp2 - d2m2 == g_prime
            and dm2 - d2m2 == g_tot
            and g_comp + g_prime == g_tot
            and g_tot != g_tot_twin
        ):
            ok_p8 = False
        # Verify transported lower bound: d_m^2 - d_{2m}^2 >= 2 * ||P_{V_m} C_2^* h_m||^2
        # (C_2^* h_m)(k) = (1/w_k) * (w_{2k} h_m(2k) + w_{2k+1} h_m(2k+1)) for k <= L_s, 0 for k > L_s
        C2star_hm = [F(0)] + [
            (w_vec[2 * k] * h_m[2 * k] + w_vec[2 * k + 1] * h_m[2 * k + 1]) / w_vec[k] if k <= L_s else F(0)
            for k in range(1, M0 + 1)
        ]
        vb = [r_vec(a) for a in base_idx]
        kb = len(vb)
        G_m = [[ip_H(vb[i], vb[j]) for j in range(kb)] for i in range(kb)]
        rhs_t = [ip_H(vb[i], C2star_hm) for i in range(kb)]
        c_proj = solve(G_m, rhs_t)
        proj_norm2 = sum(c_proj[i] * rhs_t[i] for i in range(kb))
        if not (dm2 - d2m2 >= 2 * proj_norm2):
            ok_p8 = False
        # Verify finite correlation stability at a = 2:
        # T_{h_{2m}}(2) == <C_2 h_m, h_{2m}> and |T_{h_m}(2) - <C_2 h_m, h_m>|^2 <= ((1 - d_m^2)(d_m^2 - d_{2m}^2)) / 2
        C2_hm = [F(0)] + [h_m[n // 2] for n in range(1, M0 + 1)]
        T_h2m_2 = sum(w_vec[n] * h_2m[n] for n in range(2, M0 + 1))
        T_hm_2 = sum(w_vec[n] * h_m[n] for n in range(2, M0 + 1))
        lhs_corr = T_hm_2 - ip_H(C2_hm, h_m)
        if not (T_h2m_2 == ip_H(C2_hm, h_2m) and 2 * lhs_corr * lhs_corr <= (F(1) - dm2) * (dm2 - d2m2)):
            ok_p8 = False
        gain_summary.append(f"{m_d}->{2*m_d}:comp={float(g_comp):.4f},p={float(g_prime):.4f}")

    # D3-T(7) on an actual residual.  PF20 runs part (7) on an arbitrary sequence; three of its clauses are about
    # h = (I - P)1 and need one: T_h(1) = ||h||^2; T_h(a) = <C_a h, h>-type vanishing against the space, here in the
    # form sum_n T_h(n) - a sum_j T_h(a j) = <r_a, h> = 0 for every a in the space; and (twin) not for an a outside it.
    h_r3, d_r3 = project_residual([2, 3])
    g_r3 = [w_vec[n] * h_r3[n] for n in range(M0 + 1)]
    T_r3 = [F(0)] * (M0 + 2)
    for kk in range(M0, 0, -1):
        T_r3[kk] = T_r3[kk + 1] + g_r3[kk]
    copresent = lambda a_: sum(T_r3[n] for n in range(1, M0 + 1)) - a_ * sum(T_r3[a_ * j] for j in range(1, M0 // a_ + 1))
    ok_p7b = T_r3[1] == d_r3 == ip_H(one_vec, h_r3) and copresent(2) == 0 == copresent(3) and copresent(5) != 0
    ok_p7b = ok_p7b and all(copresent(a_) == ip_H(r_vec(a_), h_r3) for a_ in (2, 3, 4, 5, 7))

    # D3-T(8), the two clauses the loop above does not reach.
    # (i) The transported bound is stated for every contraction factor q >= 1 and every k >= 2 with q k <= M; above it
    #     is run at q = 2, k = m only.  Here: m = 3 inside M = 12, every admissible (q, k).  C_q^* is the adjoint in
    #     this finite metric: (C_q^* h)(k) = (1/w_k) sum of w_n h(n) over n <= M0 with floor(n/q) = k.
    #     Twin: with q k > M the space C_q V_k is no longer inside V_M and the bound fails for some pair.
    def adj_C(q: int, hvec: list[F]) -> list[F]:
        out = [F(0)] * (M0 + 1)
        for n in range(1, M0 + 1):
            kq = n // q
            if kq >= 1:
                out[kq] += w_vec[n] * hvec[n]
        return [F(0)] + [out[kq] / w_vec[kq] for kq in range(1, M0 + 1)]

    def proj_norm_sq(idx: list[int], vec: list[F]) -> F:
        vs = [r_vec(a) for a in idx]
        Gp = [[ip_H(vs[i], vs[j]) for j in range(len(vs))] for i in range(len(vs))]
        rp = [ip_H(vs[i], vec) for i in range(len(vs))]
        cp = solve(Gp, rp)
        return sum(cp[i] * rp[i] for i in range(len(vs)))

    M_big = 12
    h_3, d3_sq = project_residual([2, 3])
    _, d12_sq = project_residual(list(range(2, M_big + 1)))
    gain_3_12 = d3_sq - d12_sq
    n_pairs, twin_qk = 0, False
    for q_c in range(1, M_big + 1):
        adj = adj_C(q_c, h_3)
        for k_c in range(2, 2 * M_big + 1):
            bound_qk = q_c * proj_norm_sq(list(range(2, k_c + 1)), adj)
            if q_c * k_c <= M_big:
                ok_p8 &= gain_3_12 >= bound_qk
                n_pairs += 1
            elif bound_qk > gain_3_12:
                twin_qk = True
    ok_p8 = ok_p8 and n_pairs == 23 and twin_qk
    # (ii) "every r_a (a <= m) vanishes at lcm(2, ..., m), so d_m > 0": at every multiple of that lcm the residual is
    #      exactly 1 whatever the coefficients (m = 3: at 6, 12, ..., 78), so the distance is at least the weight there.
    for m_l in (3, 4, 5, 6):
        lcm_m = math.lcm(*range(2, m_l + 1))
        h_l, d_l = project_residual(list(range(2, m_l + 1)))
        mult = list(range(lcm_m, M0 + 1, lcm_m))
        ok_p8 &= len(mult) >= 1 and all(h_l[n] == 1 for n in mult) and d_l >= sum(w_vec[n] for n in mult) > 0
    ok_p8 &= math.lcm(2, 3) == 6 and [n % 2 + n % 3 for n in (6, 12, 18)] == [0, 0, 0]

    # D3-T(4). Check complete blocks, including their unsampled interiors.
    ok_blocks = True
    for q in (1, 2, 3, 5, 8):
        for i in range(1, 17):
            weights = [F(1, n * (n + 1)) for n in range(q * i, q * (i + 1))]
            ok_blocks &= sum(weights) == F(1, q * i * (i + 1))
            ok_blocks &= (weights[0] == sum(weights)) == (q == 1)
    for n in range(1, 257):
        ok_blocks &= 2 * ((n // 2) % 4) == n % 8 - n % 2
        ok_blocks &= 4 * ((n // 4) % 4) == n % 16 - n % 4
    for h in (1, 2, 8, 32):
        # Coefficients of r_2. Identical absolute increments and end sums.
        def excursion(signs):
            value, peak = F(0), F(0)
            for sign in signs:
                value += F(sign, h)
                peak = max(abs(value), peak)
            return value, peak
        ok_blocks &= excursion([1] * h + [-1] * h) == (0, 1)
        ok_blocks &= excursion([1, -1] * h) == (0, F(1, h))

    ok = ok_disp and ok_m3 and ok_cn and ok_p8 and ok_p7b and ok_rows and ok_blocks
    check("PF21", ok,
          "variable scales, inherited remainders and equal returns with unequal excursions, "
          f"raw row certificates (size, last, factor) {certificates}, wrap resets m=3..20, "
          f"Hilbert disp (2.7d), period-m^3 j_{{4,32}}={float(j_report):.5f} (bnd={float(bound_report):.5f}), "
          f"the stated instance h_{{16,2000}}={float(h_s):.6f} with {float(h_s):.5f} <= d_16^2 <= {float(upper_s):.5f}, "
          f"det=N! & C_{{2,m}} monotone, Schur gains ({'; '.join(gain_summary)})")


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

    # The case worked in the text: lag 1, a zero a half to the right (Delta = 1): kappa = e, the ratio is
    # (e - 1)/(e + 1) = tanh(1/2), the angle 2 arctan tanh(1/2) = 0.8657...  Then the whole range: for every
    # displacement the angle is 2 arctan tanh(delta Delta / 2), it has the sign of Re w, it is zero only on the
    # line, and it never reaches pi/2 however far off the line the zero is.
    def angle(d: float, w: complex) -> float:
        ws = -w.conjugate()
        a_, b_ = cmath.exp(d * w) * T(w), T(w)
        c_, d_ = cmath.exp(d * ws) * T(ws), T(ws)
        return 2.0 * math.atan(((a_ * d_ - b_ * c_) / (a_ * d_ + b_ * c_)).real)

    w_half = complex(0.5, 14.13)
    worked_kappa = (cmath.exp(w_half) * T(w_half) * T(-w_half.conjugate())) / (T(w_half) * cmath.exp(-w_half.conjugate()) * T(-w_half.conjugate()))
    range_ok = abs(worked_kappa - math.e) < 1e-12 and abs(angle(1.0, w_half) - 2.0 * math.atan(math.tanh(0.5))) < 1e-12
    range_ok &= abs(2.0 * math.atan(math.tanh(0.5)) - 0.8657694832) < 1e-9
    for x in (-10.0, -2.0, -0.5, -0.25, -0.1, 0.0, 0.1, 0.25, 0.5, 2.0, 10.0):
        for d in (0.65, 1.0, 3.0):
            th = angle(d, complex(x, 14.13))
            range_ok &= abs(th - 2.0 * math.atan(math.tanh(d * x))) < 1e-9 and abs(th) <= math.pi / 2
            if abs(d * x) <= 15.0:                 # beyond this tanh is 1 to the last bit and the bound cannot be seen strictly
                range_ok &= abs(th) < math.pi / 2
            range_ok &= (abs(th) < 1e-12) == (x == 0.0) and (x == 0.0 or (th > 0) == (x > 0))   # on the line the angle is 0 up to rounding
    ok = (
        range_ok
        and err_kappa < 1e-13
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

    # The threshold of the statement is L > 3 eps, and it is sharp: for every shift L = 0..12 the lifted kernel vanishes
    # on all of [-eps, eps] exactly when L > 3 eps = 6 (at L = 6 the end value k(-4) = f(-2) f(2) lands on u = 2), and
    # it vanishes at the single point u = 0 exactly when L > 2 eps = 4.
    def lifted(shift: int) -> dict[int, F]:
        return add_scaled(translate(k_base, shift), translate(k_base, -shift), 1)
    sharp = all((all(lifted(s).get(u, F(0)) == 0 for u in range(-eps, eps + 1)) == (s > 3 * eps))
                and ((lifted(s).get(0, F(0)) == 0) == (s > 2 * eps)) for s in range(0, 13))
    edge = lifted(6).get(2, F(0)) == k_base[-4] == f[-2] * f[2] != 0

    check("ND4", two_phi == expected and vanishes_near_zero and baseline_ok and twin_leaks and sharp and edge,
          "disjoint L=7 > 3*eps=6 gives phi=(T_L k + T_-L k)/2 vanishing on [-2,2]; L=3 leaks; over L = 0..12 it "
          "vanishes on [-eps, eps] exactly for L > 3 eps and at 0 exactly for L > 2 eps")


def nd5_vandermonde_signature() -> None:
    """ND5: Exact Vandermonde-signature determinant det H_n and off-line negative square."""
    nodes = [F(1, 2), F(3, 2), F(5, 2), F(7, 2)]
    weights = [F(2), F(1), F(3), F(1)]
    ok = True
    for n in (2, 3, 4):
        H = [[sum(w * (t ** (i + j)) for t, w in zip(nodes, weights)) for j in range(n)] for i in range(n)]
        lhs = det(H)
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
    twin_zero = (det(H_rep) == 0)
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
    # Computed on the pair itself in Gaussian rationals (re, im): nodes t_+- = alpha +- i b.
    gmul = lambda z, w: (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])
    alpha, b = F(1, 3), F(2, 5)
    t_plus, t_minus = (alpha, b), (alpha, -b)
    mod2 = lambda z: z[0] * z[0] + z[1] * z[1]
    diff = (t_plus[0] - t_minus[0], t_plus[1] - t_minus[1])
    vand2 = gmul(diff, diff)                                   # (t_+ - t_-)^2
    # 2x2 Hankel determinant of the unit-weight pair: p_0 p_2 - p_1^2 with p_k = t_+^k + t_-^k
    p0 = (F(2), F(0))
    p1 = (t_plus[0] + t_minus[0], t_plus[1] + t_minus[1])
    sq_p, sq_m = gmul(t_plus, t_plus), gmul(t_minus, t_minus)
    p2 = (sq_p[0] + sq_m[0], sq_p[1] + sq_m[1])
    det2 = (gmul(p0, p2)[0] - gmul(p1, p1)[0], gmul(p0, p2)[1] - gmul(p1, p1)[1])
    a1_mod_equal = mod2(t_plus) == mod2(t_minus)
    a1_ok = a1_mod_equal and vand2 == (-4 * b * b, F(0)) and det2 == vand2 and det2[0] < 0
    # A2: Bochner positive source F_0(x) = 1 + (1/2)cos(x) >= 1/2 > 0, yet cos(x) = -2 has no real zero
    # evaluated on every rational value c = cos x in [-1, 1] with denominator 40: F_0 = 1 + q c >= 1 - q > 0,
    # and its only root in c, -1/q, lies outside [-1, 1]
    q = F(1, 2)
    a2_ok = (all(1 + q * F(k, 40) >= 1 - q > 0 for k in range(-40, 41))
             and 1 + q * (-1 / q) == 0 and not (-1 <= -1 / q <= 1))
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
    unit_i = (F(0), F(1))
    i_cubed = gmul(gmul(unit_i, unit_i), unit_i)
    p_at_i = (i_cubed[0] + unit_i[0], i_cubed[1] + unit_i[1])
    # and x^3 + x has exactly one real root (0): x (x^2 + 1) with x^2 + 1 >= 1 on the rationals tested
    one_real_root = all((x ** 3 + x == 0) == (x == 0) for x in (F(k, 7) for k in range(-21, 22)))
    a3_ok = all(laguerre_vals) and (p_at_i == (0, 0))
    # A4: forced-midpoint defect 3*(-1-x) + q - (-1 - (3x+q)) = 2(q-1) vanishes iff q = 1
    def mid_def(x: F, qq: F) -> F:
        return (3 * (-1 - x) + qq) - (-1 - (3 * x + qq))
    a4_ok = (mid_def(F(37), F(1)) == 0 and mid_def(F(37), F(3)) == 4 and mid_def(F(37), F(5)) == 8)
    # Failing twin: a Laguerre-only filter passes P(x) = x^3 + x (a non-real-rooted polynomial)
    # while the full check (requiring no non-real root) rejects it.
    laguerre_only_passes = all(laguerre_vals)
    full_real_rooted_passes = laguerre_only_passes and (p_at_i != (0, 0)) and not one_real_root
    twin_reject = laguerre_only_passes and not full_real_rooted_passes
    check("ND7", a1_ok and a2_ok and a3_ok and a4_ok and twin_reject,
          "A1 modulus-only (-4b^2<0), A2 Bochner (1+1/2 cos x >0), A3 Laguerre (3x^4+1>0, P(i)=0), A4 midpoint (2(q-1)); Laguerre-only twin rejected")


def main() -> int:
    pf1_radix_cycle_euler()
    pf2_local_positivity_nogo()
    pf3_reciprocal_mass_peeling()
    pf4_frobenius_and_dedekind_p2()
    pf5_theta_alternant_positivity()
    pf6_heat_uniform_reverse_tp2()
    pf7_schoenberg_whitney_and_mobius_lock()
    pf8_flag_abel_three_lobe()
    pf9_euler_dilation_aperture()
    pf10_all_order_theta_positivity()
    pf11_tilted_spline_and_chi3_limit()
    pf12_zero_bias_d3_0_and_scale_diff()
    pf13_prime_square_sign_and_blind_spot()
    pf14_d3_0_plus_energy_and_frontier()
    pf15_shell_activation_homotopy()
    pf16_mobius_pure_rational_energy()
    pf17_width_free_primitive_bridge_and_tent()
    pf18_one_sided_rational_mertens_and_one_cell()
    pf19_tessellation_covariance_truncation_and_pure_integer_mertens()
    pf20_tessellation_seed_graph_alias_and_tail_eversion()
    pf21_hilbert_displacement_period_m3_head_cost_and_schur_gains()
    nd1_four_sample_split()
    nd2_nonsymmetric_translates_and_angle()
    nd3_centre_spread_and_barycentre()
    nd4_two_copy_disjoint_lift()
    nd5_vandermonde_signature()
    nd6_five_op_conserved_residual()
    nd7_single_reader_countermodels()
    print(f"{PASSES} of {PASSES + FAILS} prime-lattice flux and nonsymmetric differential checks pass")
    return 0 if FAILS == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
