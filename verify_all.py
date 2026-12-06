#!/usr/bin/env python3
"""Core verification suite (B1..B15; invoked by verify.py).

Runs B1..B9 and B13..B15 on the Python 3 standard library alone.  When mpmath >= 1.3 is importable it also
runs B10..B12: the 320-digit staircase for N = 2..40, the surgical tiles, and Theorem 4's Chebyshev bounds
(computed at 40 digits from 100 zeros, with the infinite tails bounded -- a computation, not an enclosure).

Some assertions here are identities that hold for every input (for example the cocycle relation of B8); they
check that the code implements the formula, and are not evidence for the formula.  Checks that could otherwise
pass vacuously carry a failing twin, marked `twin` in the code.

Writes provenance report to witnesses/verify_all_report.json.
"""

from __future__ import annotations

from fractions import Fraction
from math import exp, gcd, log, log2
import json
import pathlib
import subprocess
import sys
import time

if not __debug__:
    raise SystemExit("verify_all.py: refusing to run under python -O/-OO -- its checks are assert statements, which -O disables.")
if any(a != "--strict" for a in sys.argv[1:]):
    print("usage: verify_all.py [--strict]   (--strict: a skipped mpmath suite is a failure)")
    sys.exit(2)
STRICT = "--strict" in sys.argv[1:]

EULER = 0.57721566490153286
ROOT = pathlib.Path(__file__).resolve().parent


def primes_upto(n: int) -> list[int]:
    sv = bytearray([1]) * (n + 1)
    sv[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sv[i]:
            sv[i * i :: i] = bytearray(len(sv[i * i :: i]))
    return [i for i in range(n + 1) if sv[i]]


# ---------------------------------------------------------------------------
# B1: Theorem 1 constants (one-sided interval Landau criterion)
# ---------------------------------------------------------------------------
def check_B1() -> dict:
    eta = max(0.8 * exp(0.2), 1.2 * exp(-0.2))
    bound = log((1 + eta) / (2 * eta))
    c = 0.008
    sig_min = 2 + 2 / (exp(c) - 1)
    assert abs(eta - 0.982477) < 1e-5
    assert c < bound < 0.00888 and not (0.009 < bound)   # twin: c = 0.009 would exceed the log bound
    assert sig_min < 252
    return {"eta": round(eta, 6), "log_bound": round(bound, 6), "c": c, "sigma_min": round(sig_min, 3)}


# ---------------------------------------------------------------------------
# B2: Model Lemma 2 (height-2 formal group exact rationals p=2,3, a<=40)
# ---------------------------------------------------------------------------
def check_B2() -> dict:
    def val(fr: Fraction, p: int) -> int:
        if fr == 0:
            return 10 ** 9
        n, d, v = fr.numerator, fr.denominator, 0
        while n % p == 0:
            n //= p
            v += 1
        while d % p == 0:
            d //= p
            v -= 1
        return v

    def inverse_series(p: int, deg: int) -> list[Fraction]:
        U = [Fraction(0)] * (deg + 1)
        U[1] = Fraction(1)

        def mul(A, B):
            C = [Fraction(0)] * (deg + 1)
            for i, a in enumerate(A):
                if a:
                    for j, b in enumerate(B):
                        if i + j > deg:
                            break
                        if b:
                            C[i + j] += a * b
            return C

        def power(A, e):
            R = [Fraction(0)] * (deg + 1)
            R[0] = Fraction(1)
            base = A[:]
            while e:
                if e & 1:
                    R = mul(R, base)
                base = mul(base, base)
                e >>= 1
            return R

        for _ in range(deg):
            new = [Fraction(0)] * (deg + 1)
            new[1] = Fraction(1)
            j = 1
            while p ** (2 * j) <= deg:
                Pw = power(U, p ** (2 * j))
                for a in range(deg + 1):
                    new[a] -= Pw[a] / p ** j
                j += 1
            if new == U:
                break
            U = new
        return U

    fact = 1
    facts = [1]
    for i in range(1, 41):
        fact *= i
        facts.append(fact)

    worst = {}
    for p in (2, 3):
        U = inverse_series(p, 40)
        Dp = p * p - 1
        slack_min = 1e9
        for a in range(1, 41):
            if U[a] == 0:
                continue
            v = val(U[a], p)
            assert v * Dp >= -(a - 1)
            gain = v + val(Fraction(facts[a]), p)
            slack = gain - a * p / Dp
            assert slack >= -(1 + log(a) / log(p)) - 1e-12
            slack_min = min(slack_min, slack); assert gain < Fraction(a, p - 1)   # twin: the full Legendre mask a/(p-1) is never reached
        worst[str(p)] = round(slack_min, 4)
    return {"min_slack_p2_p3": worst}


# ---------------------------------------------------------------------------
# B3: Exact base-p Legendre digit-sum carry (4.1) & base-p periodic split
# ---------------------------------------------------------------------------
def check_B3(PR: list[int]) -> dict:
    def digsum(n: int, p: int) -> int:
        s = 0
        while n:
            s += n % p
            n //= p
        return s

    def sides(n0: int, n_digits: int) -> tuple[float, float]:
        lhs, rhs = 0.0, 0.0
        for p in PR:
            if p > n0:
                break
            q = p
            while q <= n0:
                lhs += log(p) * (n0 / q - n0 // q)
                q *= p
            tail = (n0 / q) * p / (p - 1)
            rhs += log(p) * (digsum(n_digits, p) / (p - 1) - tail)
        return lhs, rhs

    n0 = 5000
    lhs, rhs = sides(n0, n0)
    assert abs(lhs - rhs) < 1e-8                      # a floating comparison of an exact identity, at three n
    for n1 in (4999, 7919):
        l1, r1 = sides(n1, n1)
        assert abs(l1 - r1) < 1e-8
    lt, rt = sides(n0, n0 + 1)                        # failing twin: the digit sums of n0 + 1
    assert abs(lt - rt) > 1e-3
    for p in (2, 3, 5, 7, 11, 13):
        assert Fraction(1, p - 1) - Fraction(1, p * p - 1) == Fraction(p, p * p - 1)
        # Exact height-2 to height-1 valuation gain ratio: (p/(p^2-1)) / (p/(p-1)) == 1/(p+1)
        assert Fraction(p, p * p - 1) / Fraction(p, p - 1) == Fraction(1, p + 1)
    return {"n": n0, "carry_sum": round(lhs, 6), "ratio_to_n": round(lhs / n0, 6)}


# ---------------------------------------------------------------------------
# B4: Pure-Python 6-decimal verification of worked CM character-excess table (q=3, d=23, N=16)
# ---------------------------------------------------------------------------
def check_B4(PR: list[int]) -> dict:
    def legendre(a: int, P: int) -> int:
        a %= P
        return 0 if a == 0 else (1 if pow(a, (P - 1) // 2, P) == 1 else -1)

    def psi_digamma(x: float, N: int = 4000) -> float:
        s = sum(1.0 / (k + x) for k in range(N))
        t = N + x
        return log(t) - 1 / (2 * t) - 1 / (12 * t * t) + 1 / (120 * t ** 4) - s

    def stieltjes1(x: float, N: int = 4000) -> float:
        f = lambda t: log(t) / t
        s = sum(f(k + x) for k in range(N))
        t = N + x
        f1 = (1 - log(t)) / t ** 2
        f3 = (11 - 6 * log(t)) / t ** 4
        return s - 0.5 * log(t) ** 2 + 0.5 * f(t) - f1 / 12 + f3 / 720

    def c_chi(chi, D: int) -> float:
        L1 = sum(chi(a) * (-psi_digamma(a / D)) for a in range(1, D)) / D
        dL = -log(D) * L1 - sum(chi(a) * stieltjes1(a / D) for a in range(1, D)) / D
        return dL / L1

    chi3 = lambda r: legendre(r, 3)
    chi23 = lambda r: legendre(r, 23)
    chie = lambda r: chi3(r) * chi23(r)
    c3, c23, ce = c_chi(chi3, 3), c_chi(chi23, 23), c_chi(chie, 69)
    assert abs(c3 - 0.368282) < 2e-6
    assert abs(c23 + 0.422120948038) < 1e-9
    assert abs(ce - 0.056523) < 2e-6
    assert abs(c_chi(lambda r: legendre(r, 19), 19) - c23) > 1e-3   # failing twin: the character of conductor 19

    a_ord, b_w, small = 10000.0, 10.0, 0.05
    cols = [1, 3, 5, 7]
    col = lambda r: min(r % 16, 16 - (r % 16))

    def P_of(u_col: int) -> float:
        tot = 0.0
        for p in PR:
            if p in (2, 3):
                continue
            q = p
            while q <= 200000:
                coef = (1 - chi23(q)) * log(p)
                if coef:
                    v = (1 + chi3(q)) // 2
                    w = b_w if (v == 1 and col(q) == u_col) else small
                    t = a_ord / q - w
                    if t > 0:
                        tot += coef * t
                q *= p
        return tot

    M_main = a_ord * (log(a_ord) - 1 - EULER + c23 - (log(b_w) + 7 * log(small)) / 8)
    Ps = {u: P_of(u) for u in cols}
    exc = {u: Ps[u] - M_main for u in cols}
    mean_exc = sum(exc.values()) / 4

    def G_of(x: float, chi=None, cc=None) -> float:
        s = 0.0
        for p in PR:
            if p > x:
                break
            q = p
            while q <= x:
                s += log(p) * (chi(q) if chi else 1) * (x / q - 1)
                q *= p
        return s + cc * x if chi else s - x * log(x) + (1 + EULER) * x

    R = G_of(1000) + G_of(1000, chi3, c3) - G_of(1000, chi23, c23) - G_of(1000, chie, ce)
    dist = (b_w / 8) * R
    other = mean_exc - dist

    assert abs(Ps[1] - 95461.6156) < 5e-4
    assert abs(M_main - 95444.4636) < 5e-4
    for u, target in zip(cols, (17.1520, 368.2081, -129.2546, -204.6531)):
        assert abs(exc[u] - target) < 5e-4
    assert abs(mean_exc - 12.863118) < 2e-6
    assert abs(dist - 8.679631) < 2e-6
    assert abs(other - 4.183488) < 2e-6
    return {
        "P_1": round(Ps[1], 4),
        "M_main": round(M_main, 4),
        "mean_excess": round(mean_exc, 6),
        "dist": round(dist, 6),
        "other": round(other, 6),
    }


# ---------------------------------------------------------------------------
# B5: Finite-group orbit averaging across 7 moduli (cyclic & non-cyclic)
# ---------------------------------------------------------------------------
def check_B5() -> dict:
    res = {}
    for N in (16, 64, 12, 20, 21, 45, 105):
        units = sorted({min(r, N - r) for r in range(1, N) if gcd(r, N) == 1})
        mul = lambda a, b, N=N: min((a * b) % N, N - (a * b) % N)
        T2 = units[: max(1, len(units) // 3)]
        delta = Fraction(len(T2), len(units))
        for s in units:
            hits = sum(1 for u in units if s in {mul(u, z) for z in T2})
            assert Fraction(hits, len(units)) == delta
        res[str(N)] = len(units)
    # failing twin: on a set that is not a group (1..6 modulo 12, non-units included) the hit fractions are not constant
    bad = list(range(1, 7)); mulb = lambda a, b: min((a * b) % 12, 12 - (a * b) % 12)
    assert len({sum(1 for u in bad if s in {mulb(u, z) for z in bad[:2]}) for s in bad}) > 1
    return {"moduli_verified": res}


# ---------------------------------------------------------------------------
# B6: mu_max counterexample, linear-carry cancellation (4.6), & 2/3 vs 1/2 fork
# ---------------------------------------------------------------------------
def check_B6() -> dict:
    # A worked two-dimensional example in exact arithmetic, not a search: it exhibits one lattice pair on which
    # (4.5a) holds with equality and (4.5b), applied to unequal ranks, is violated.
    # Slopes are computed from covolumes, in units of log c (exact rationals):
    # mu(L) = -(1/rank) log covol(L), and covol = c^(-k) gives mu = (k/rank) log c.
    def slope(k: int, rank: int) -> Fraction:
        return Fraction(k, rank)

    mu_L = slope(0, 1)            # L = Z
    mu_M = slope(1, 2)            # M = Z + c^-1 Z, covolume 1/c
    mu_max_M = max(slope(1, 1), slope(0, 1), mu_M)   # sublattices c^-1 Z, Z, and M itself
    gap = mu_max_M - mu_M
    assert gap == Fraction(1, 2)                      # section 4.2: mu_max(M) - mu(M) = (1/2) log c
    # T(1) = p^e (0, c^-1): log||T||^2 = 2e log p - 2 log c, and T(L) lies in p^e M, so the
    # left side of (4.5) is 2e log p.  In units of log c, after cancelling 2e log p:
    norm_term = Fraction(-2)
    rhs_general = norm_term + 2 * (mu_max_M - mu_L)   # (4.5a)
    rhs_equal_rank = norm_term + 2 * (mu_M - mu_L)    # (4.5b), wrongly applied to unequal ranks
    assert rhs_general == 0                           # (4.5a) holds, with equality
    assert rhs_equal_rank < 0                         # (4.5b) is violated: the counterexample
    # failing twin: with the top slope replaced by mu(M) the general bound would fail too
    twin_rejected = not (norm_term + 2 * (mu_M - mu_L) >= 0)
    assert twin_rejected
    # the fork: balancing x/m + m^alpha at m = x^(1/(1+alpha)) gives theta = alpha/(1+alpha)
    theta = lambda alpha: Fraction(alpha, 1 + alpha)
    assert theta(1) == Fraction(1, 2) and theta(2) == Fraction(2, 3) and theta(2) != Fraction(1, 2)
    return {"mu_max_minus_mu_M_in_log_c": str(gap), "bound_4_5a_slack": str(rhs_general),
            "bound_4_5b_slack": str(rhs_equal_rank), "alpha1": str(theta(1)), "alpha2": str(theta(2))}


# ---------------------------------------------------------------------------
# B7: Dictionary (1.2) exact cancellation
# ---------------------------------------------------------------------------
def check_B7() -> dict:
    for s in (Fraction(3, 10), Fraction(3, 4), Fraction(5, 2), Fraction(7), Fraction(67, 5)):
        assert (1 / s + 1 / (s - 1)) - s / (s - 1) == 1 / s - 1 and (1 / s + 1 / (s - 1)) - s / (s - 1) != 1 / s + 1
    # The difference of the two sides has denominator s(s-1) and a numerator of degree at most 2, so vanishing at
    # five points proves the identity; this is a proof by evaluation, not a sample.
    return {"dictionary_rational_cancel": "exact at 5 rational points, which determines a numerator of degree <= 2: the identity is proved; the sign-flipped 1/s + 1 differs at each"}


# ---------------------------------------------------------------------------
# B8: Disk epimorphism continuation laws (D_s, T_h, kappa_s, (NW), the conservation identity of (2.3))
# ---------------------------------------------------------------------------
def check_B8() -> dict:
    phi = lambda m, u, h: (u + h) // m
    nw_checks = 0
    for m in (2, 3, 5, 7, 16):
        for n in (2, 3, 5, 16):
            for u in (-23, -5, -1, 0, 1, 27, 71, 123):
                for h in range(m):
                    for k in range(n):
                        assert phi(m * n, u, h + m * k) == phi(n, phi(m, u, h), k)
                        nw_checks += 1
    ma_checks = 0
    for m in (2, 3, 5, 7, 13, 16):
        for d in (-17, -5, -1, 0, 1, 5, 27, 71):
            assert sum(phi(m, d, rho) for rho in range(m)) == d
            ma_checks += 1
    cob_checks = 0
    for m in (5, 7, 16):
        h_fn = lambda y, m=m: (y * y + 1) % 3
        for x1 in range(-20, 21):
            for x2 in range(-20, 21):
                y1, y2, y12 = x1 % m, x2 % m, (x1 + x2) % m
                s1, s2, s12 = y1 + m * h_fn(y1), y2 + m * h_fn(y2), y12 + m * h_fn(y12)
                r1, r2, r12, kap = x1 - s1, x2 - s2, x1 + x2 - s12, s1 + s2 - s12
                # What can fail: the residuals and the cocycle must lie in the kernel mZ (true because s is a
                # section, s(y) = y mod m).  Given that, r12 = r1 + r2 + kappa is (2.2); without kappa the rule
                # holds exactly where kappa vanishes.
                assert r1 % m == 0 and r2 % m == 0 and r12 % m == 0 and kap % m == 0
                assert r12 == r1 + r2 + kap and (r12 == r1 + r2) == (kap == 0)
                cob_checks += 1
        # failing twin: a lift that is not a section (y -> y + 1) leaves the kernel
        assert any((x - (x % m + 1)) % m != 0 for x in range(-20, 21))
    # failing twins: (NW) with the offset n*k in place of m*k, and the mean identity summed over 1..m
    assert any(phi(6, u, h + 3 * k) != phi(3, phi(2, u, h), k) for u in (1, 27) for h in range(2) for k in range(3))
    assert any(sum(phi(m, d, rho) for rho in range(1, m + 1)) != d for m in (2, 3, 5) for d in (1, 5, 27))
    return {"nw_checks": nw_checks, "ma_checks": ma_checks, "coboundary_checks": cob_checks}


# ---------------------------------------------------------------------------
# B9: Theorem 5 — Unconditional Scope-2 Collatz (NW) continuation (F_4..F_18 & L<=1029)
# ---------------------------------------------------------------------------
def check_B9() -> dict:
    def fc_words(L: int):
        out = []

        def rec(j: int, k: int, C: int):
            if j == L:
                if (1 << L) > 3 ** k:
                    out.append((k, C))
                return
            if j + 1 == L or (1 << (j + 1)) < 3 ** (k + 1):
                rec(j + 1, k + 1, 3 * C + (1 << j))
            if j + 1 == L or (1 << (j + 1)) < 3 ** k:
                rec(j + 1, k, C)

        rec(0, 0, 0)
        return out

    checks, m1_noncyc, m2_noncyc = 0, 0, 0
    for L in range(4, 19):
        ws = fc_words(L)
        if not ws:
            continue
        k = ws[0][0]
        W, M = 1 << L, 3 ** k
        mu = W - M
        iM1 = pow(M, -1, W)
        W2, M2 = W * W, M * M
        iM2 = pow(M2, -1, W2)
        for _, C in ws:
            for q in (1, 5, 7, 11, 13):
                is_cyc = (q * C) % mu == 0
                u1 = (-q * C * iM1) % W
                v1 = (M * u1 + q * C) >> L
                D1 = u1 - v1
                d1 = (D1 * iM1) % W
                u2 = (-q * C * (W + M) * iM2) % W2
                v2 = (M2 * u2 + q * C * (W + M)) >> (2 * L)
                D2 = u2 - v2
                assert u2 == u1 + W * d1
                assert W * D2 == (W + M) * (D1 + mu * d1)
                # Log-free Pythagorean companion identity (Pi = W + M):
                assert (W * u1 - M * v1) ** 2 - (q * C) ** 2 == mu * (W + M) * D1 * (u1 + v1)
                assert (W * v1 - u1) - (W - 1) * u1 == -W * D1
                assert (W2 * v2 - u2) - (W2 - 1) * u2 == -W * (W + M) * (D1 + mu * d1)
                if q == 1 and not is_cyc:
                    assert D2 > 0
                if D1 <= 0 and not is_cyc:
                    m1_noncyc += 1
                if D2 <= 0 and not is_cyc:
                    m2_noncyc += 1
                checks += 1
    assert m1_noncyc == 28 and m2_noncyc == 0

    min_ratio = 1e99
    for k in range(2, 650):
        L = int(k * log2(3)) + 1
        if L < 4:
            continue
        mu = (1 << L) - 3 ** k
        assert 3 * mu > k
        min_ratio = min(min_ratio, 3 * mu / k)
    return {"exact_checks": checks, "m1_noncyc": m1_noncyc, "m2_noncyc": m2_noncyc, "min_3mu_over_k": round(min_ratio, 3)}


# ---------------------------------------------------------------------------
# B13: Three-state splitting, generator-parity tile factors & Collatz base balance
# ---------------------------------------------------------------------------
def check_B13() -> dict:
    # 1. Base-p alternating valuation split: p/(p^2-1) + 1/(p^2-1) = 1/(p-1)
    ps = primes_upto(100)
    for p in ps:
        assert Fraction(p, p * p - 1) + Fraction(1, p * p - 1) == Fraction(1, p - 1)

    # 2. Theorem 4 missing-generator parity factorization (first odd-parity negative & even-parity positive indices)
    tiles_info = {}
    for name, full_s, sq_s, exp_neg, exp_pos in (
        ("empty", set(), set(), 2, 6),
        ("Eu2", {2}, set(), 3, 15),
        ("sq235", set(), {2, 3, 5}, 4, 28),
        ("Eu2_sq3", {2}, {3}, 5, 35),
        ("Eu235", {2, 3, 5}, set(), 7, 77),
    ):
        gens = sorted([p * p for p in sq_s] + [p for p in ps if p not in full_s and p not in sq_s])
        c = {1: 1}
        for g in gens:
            if g > 120:
                continue
            nxt = dict(c)
            for k, v in c.items():
                if k * g <= 120:
                    nxt[k * g] = nxt.get(k * g, 0) - v
            c = {k: v for k, v in nxt.items() if v != 0}
        first_neg = min(k for k in c if k >= 2)
        first_pos = min(k for k, v in c.items() if k >= 2 and v > 0)
        assert c[first_neg] == -1 and first_neg == exp_neg and first_pos == exp_pos
        assert all(v in (-1, 1) for v in c.values())
        tiles_info[name] = [first_neg, first_pos]

    # 3. Three-state (split = +1, inert = -1, ramified = 0) quadratic filter at (q, d) = (3, 23)
    def chi_neg_d(d: int, p: int) -> int:
        if p == 2:
            return 1 if d % 8 == 7 else -1
        if d % p == 0:
            return 0
        r = pow((-d) % p, (p - 1) // 2, p)
        return -1 if r == p - 1 else r

    sel_3_23 = 0
    for p in primes_upto(500):
        c3, c23 = chi_neg_d(3, p), chi_neg_d(23, p)
        proj, idem4 = (1 + c3) * (1 - c23), (c3 * c3 + c3) * (c23 * c23 - c23)
        assert (proj == 4) == (c3 == 1 and c23 == -1) and (proj in (0, 4)) and idem4 == 4 * int(c3 == 1 and c23 == -1)
        sel_3_23 += (proj == 4)
    # The ramified state matters: at (q, d) = (3, 7) the naive product is 2 at the ramified prime 3,
    # where the exact idempotent of section 4A is 0 (failing twin for "naive product = filter").
    c3r, c7r = chi_neg_d(3, 3), chi_neg_d(7, 3)
    assert c3r == 0 and c7r == -1 and (1 + c3r) * (1 - c7r) == 2 and (c3r * c3r + c3r) * (c7r * c7r - c7r) == 0

    # 4. Collatz involution-complement odd step (~x = -1 - x) & negative cycle witness (mu = -139, x = -17)
    for x in range(-1024, 1025):
        t_comp = (x >> 1) if (x & 1) == 0 else (x - ((~x) >> 1))
        t_std = (3 * x + 1) // 2 if (x & 1) else x // 2
        assert t_comp == t_std
    # Expanding word (3^k > 2^L) exact q=1 negative cycle witness at prime |mu| = 139 (x = -17)
    x = -17
    W = M = 1
    C = 0
    for _ in range(11):
        r = x & 1
        if r:
            C = 3 * C + W
            M *= 3
        W *= 2
        x = (3 * x + 1) // 2 if r else x // 2
    assert x == -17 and W - M == -139 and C == 17 * 139
    return {"base_p_primes": len(ps), "tiles_first_neg_pos": tiles_info, "sel_3_23_primes_lt500": sel_3_23, "negative_cycle_mu": -139}


# ---------------------------------------------------------------------------
# B14: Constructive Detection & Scene-Completeness (Theorem 6, §6B) — runs the actual verifier
# ---------------------------------------------------------------------------
def check_B14() -> dict:
    script = ROOT / "scripts" / "verify_detection_scene.py"
    r = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=str(ROOT))
    assert r.returncode == 0, f"verify_detection_scene.py failed: {r.stderr}"
    assert "ALL DETECTION/SCENE CHECKS PASSED (D1-D4)." in r.stdout, r.stdout
    return {"script": script.name, "parts": "D1 net-weight<=>PSD+witness, D2 Loewner, D3 Chebyshev M*, D4 heat g'+4Rg=2", "status": "PASS"}


# ---------------------------------------------------------------------------
# B15: All-scope Collatz (NW) continuation (Theorem 5) — runs the actual verifier
# ---------------------------------------------------------------------------
def check_B15() -> dict:
    script = ROOT / "scripts" / "verify_allscope_collatz.py"
    r = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=str(ROOT))
    assert r.returncode == 0, f"verify_allscope_collatz.py failed: {r.stderr}"
    assert "896 (word,q,r) cases exact, 0 fail" in r.stdout, r.stdout
    return {"script": script.name, "cases": 896, "claims": "A-D", "status": "PASS"}


# ---------------------------------------------------------------------------
# B10..B12: High-precision mpmath suite (320 dps staircase, surgical cavitation, Theorem 4)
# ---------------------------------------------------------------------------
def check_B10_B12_mpmath() -> dict:
    try:
        import mpmath as mp
    except ImportError:
        return {"skipped": True, "reason": "mpmath is not importable in this Python interpreter (pip install mpmath)"}

    # --- 320-dps trapezoid moments up to MAX_N = 40 ---
    mp.mp.dps = 320
    MAX_N = 40
    h = mp.mpf("0.0065")
    npts = int(mp.mpf("6.0") / h)
    pts = [i * h for i in range(npts + 1)]
    kvals = []
    for t in pts:
        e2 = mp.exp(2 * t)
        e25 = mp.exp(mp.mpf("2.5") * t)
        e45 = mp.exp(mp.mpf("4.5") * t)
        s = mp.mpf(0)
        for n in range(1, 35):
            n2 = n * n
            arg = mp.pi * n2 * e2
            if arg > 800:
                break
            s += (4 * mp.pi ** 2 * n2 * n2 * e45 - 6 * mp.pi * n2 * e25) * mp.exp(-arg)
        kvals.append(s)
    req = 2 * MAX_N + 3
    p2 = [p * p for p in pts]
    cur = list(kvals)
    even_m = []
    for o in range(req + 1):
        tot = (mp.mpf("0.5") * cur[0] if o == 0 else mp.mpf(0)) + mp.fsum(cur[1:])
        even_m.append(2 * h * tot)
        if o < req:
            cur = [cur[i] * p2[i] for i in range(npts + 1)]
    coeffs = [even_m[o] / (mp.factorial(2 * o) * even_m[0]) for o in range(req + 1)]
    moments = []
    for o in range(req):
        prior = mp.fsum(((-1) ** idx) * moments[idx] * coeffs[o - idx] for idx in range(o))
        moments.append(((-1) ** o) * ((o + 1) * coeffs[o + 1] - prior))
    scale_moments = [moments[o] * (4 * mp.pi ** 2) ** (o + 1) / mp.zeta(2 * o + 2) for o in range(req)]

    def first_nonpos_pivot(seq, N):
        M = [[seq[r + c] for c in range(N)] for r in range(N)]
        for k in range(N):
            piv = M[k][k]
            if piv <= 0:
                return k + 1, float(piv)
            inv_p = 1 / piv
            row_k = M[k]
            for i in range(k + 1, N):
                f = row_k[i] * inv_p
                if f != 0:
                    row_i = M[i]
                    for j in range(i, N):
                        row_i[j] -= f * row_k[j]
        return None, float(M[N - 1][N - 1])

    # B10: Full staircase N=2..40
    for s in (0, 1):
        bad, _ = first_nonpos_pivot([scale_moments[m + s] * mp.zeta(2 * (m + s + 1)) for m in range(2 * MAX_N)], MAX_N)
        assert bad is None
    sq = {1: [mp.mpf(1)] * req}
    eu = {1: [mp.mpf(1)] * req}
    prev = 1
    for p in (2, 3, 5):
        sq[p] = [sq[prev][m] * (1 + mp.mpf(p) ** (-2 * (m + 1))) for m in range(req)]
        eu[p] = [eu[prev][m] / (1 - mp.mpf(p) ** (-2 * (m + 1))) for m in range(req)]
        prev = p

    expected_b10 = {
        (1, "sqfree", 0): 7, (1, "sqfree", 1): 7,
        (1, "full_Euler", 0): 7, (1, "full_Euler", 1): 7,
        (2, "sqfree", 0): 16, (2, "sqfree", 1): 15,
        (2, "full_Euler", 0): 16, (2, "full_Euler", 1): 16,
        (3, "sqfree", 0): 26, (3, "sqfree", 1): 26,
        (3, "full_Euler", 0): 34, (3, "full_Euler", 1): 33,
        (5, "sqfree", 0): 26, (5, "sqfree", 1): 26,
        (5, "full_Euler", 0): None, (5, "full_Euler", 1): None,
    }
    b10 = {}
    for stage in (1, 2, 3, 5):
        for mname, tbl in (("sqfree", sq), ("full_Euler", eu)):
            for s in (0, 1):
                bad, lp = first_nonpos_pivot([scale_moments[m + s] * tbl[stage][m + s] for m in range(2 * MAX_N)], MAX_N)
                assert bad == expected_b10[(stage, mname, s)]
                b10[f"S<={stage}_{mname}_s{s}"] = {"N_jump": bad, "pivot": lp}

    # B11: Surgical cavitation (A, D, B, C)
    surg_tests = [
        ("A_sqfree_2_3_5", [(1 + mp.mpf(2)**(-2*(m+1))) * (1 + mp.mpf(3)**(-2*(m+1))) * (1 + mp.mpf(5)**(-2*(m+1))) for m in range(req)], (26, 26)),
        ("D_sqfree2_euler35", [(1 + mp.mpf(2)**(-2*(m+1))) / ((1 - mp.mpf(3)**(-2*(m+1))) * (1 - mp.mpf(5)**(-2*(m+1)))) for m in range(req)], (26, 26)),
        ("B_euler2_sqfree3", [(1 / (1 - mp.mpf(2)**(-2*(m+1)))) * (1 + mp.mpf(3)**(-2*(m+1))) for m in range(req)], (34, 33)),
        ("C_euler2_sqfree35", [(1 / (1 - mp.mpf(2)**(-2*(m+1)))) * (1 + mp.mpf(3)**(-2*(m+1))) * (1 + mp.mpf(5)**(-2*(m+1))) for m in range(req)], (None, None)),
    ]
    b11 = {}
    for name, mult, exp_pair in surg_tests:
        got = []
        for s in (0, 1):
            bad, _ = first_nonpos_pivot([scale_moments[m + s] * mult[m + s] for m in range(2 * MAX_N)], MAX_N)
            got.append(bad)
        assert tuple(got) == exp_pair
        b11[name] = got

    # B12: Theorem 4 constructive Chebyshev cavitation upper bounds (all infinite secondary k terms included!)
    mp.mp.dps = 40
    gammas = [mp.im(mp.zetazero(j)) for j in range(1, 101)]
    Xs = [4 * mp.pi ** 2 / (g * g) for g in gammas]
    s100 = mp.fsum(1 / (g * g) for g in gammas)
    log_xi = lambda s: mp.log(mp.mpf("0.5") * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s))
    exact_sum_inv_g2 = mp.diff(log_xi, mp.mpf("0.5"), 2) / 2
    assert exact_sum_inv_g2 > s100
    sum_2X_all = 8 * mp.pi ** 2 * exact_sum_inv_g2
    rem_2X_100 = 8 * mp.pi ** 2 * (exact_sum_inv_g2 - s100)

    expected_b12 = {2: 10, 3: 29, 4: 39, 5: 63, 7: 99}
    b12 = {}
    for m_min in (2, 3, 4, 5, 7):
        Y = Xs[0] / (m_min * m_min)
        K = sum(1 for g in gammas if g < m_min * gammas[0])
        k_pos_min = m_min * (m_min + 1)
        a_tail = max(Xs[K], Xs[0] / (k_pos_min * k_pos_min))
        assert a_tail == Xs[K] < Y
        prod_Y = mp.mpf(1)
        prod_0 = mp.mpf(1)
        for i in range(K):
            prod_Y *= (Y - Xs[i])
            prod_0 *= Xs[i]
        neg_base = 2 * Y * prod_Y * prod_Y
        C_k1 = mp.mpf(0)
        for j in range(K, len(Xs)):
            pj = mp.mpf(1)
            for i in range(K):
                pj *= (Xs[j] - Xs[i])
            C_k1 += 2 * Xs[j] * pj * pj
        C_tot = C_k1 + rem_2X_100 * prod_0 * prod_0 + (mp.mpf(1) / (k_pos_min - 1)) * sum_2X_all * prod_0 * prod_0
        uY = 2 * Y / a_tail - 1
        M_star = next(M for M in range(150) if neg_base * mp.chebyt(M, uY) ** 2 > C_tot)
        upper_N = K + M_star + 1
        assert upper_N == expected_b12[m_min], f"m_min={m_min}: got {upper_N}"
        b12[str(m_min)] = {"K": K, "M_star": M_star, "strict_upper_N": upper_N}

    return {"B10_staircase_N40": b10, "B11_surgical_cavitation": b11, "B12_theorem4_chebyshev_bounds": b12}


def main() -> None:
    t0 = time.time()
    PR = primes_upto(200000)
    report = {
        "python": sys.executable,
        "B1_theorem1_constants": check_B1(),
        "B2_lemma2_exact_rationals": check_B2(),
        "B3_base_p_digit_carry": check_B3(PR),
        "B4_worked_cm_model_table": check_B4(PR),
        "B5_finite_group_orbit_control": check_B5(),
        "B6_mu_max_and_2_3_fork": check_B6(),
        "B7_dictionary_identity": check_B7(),
        "B8_disk_epimorphism_laws": check_B8(),
        "B9_collatz_scope2_theorem5": check_B9(),
        "B13_three_state_split_and_base_balance": check_B13(),
        "B14_detection_scene_theorem6": check_B14(),
        "B15_allscope_collatz_theorem5": check_B15(),
    }
    n_pure = sum(1 for k in report if k.startswith("B"))          # counted, not asserted in a string
    print(f"PURE-PYTHON SUITE (B1..B9, B13, B14, B15): {n_pure}/12 PASS")
    mp_res = check_B10_B12_mpmath()
    report["B10_B12_mpmath_320dps"] = mp_res
    report["strict"] = STRICT
    skipped = bool(mp_res.get("skipped"))
    if skipped:
        print(f"MPMATH SUITE (B10..B12): SKIPPED ({mp_res['reason']})")
    else:
        n_surg, n_bounds = len(mp_res["B11_surgical_cavitation"]), len(mp_res["B12_theorem4_chebyshev_bounds"])
        print(f"MPMATH SUITE (B10..B12): {len(mp_res)}/3 PASS (N=2..40 staircase, {n_surg}/4 surgical cavitation, {n_bounds}/5 Theorem 4 bounds)")

    out_path = ROOT / "witnesses" / "verify_all_report.json"
    out_path.parent.mkdir(exist_ok=True)          # a fresh clone of the published set has no witnesses/
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    if n_pure != 12 or (not skipped and (len(mp_res) != 3 or n_surg != 4 or n_bounds != 5)):
        print("A CHECK DID NOT RUN: counts above are short.")
        sys.exit(1)
    if STRICT and skipped:
        print("STRICT: FAIL -- the mpmath suite (B10..B12) was skipped; 12 of 15 checks executed.")
        sys.exit(1)
    print(f"{n_pure + (0 if skipped else len(mp_res))} of 15 checks passed" + (" (mpmath suite skipped)" if skipped else "") + f". ALL EXECUTED CHECKS PASSED in {time.time() - t0:.2f}s. Report saved to {out_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
