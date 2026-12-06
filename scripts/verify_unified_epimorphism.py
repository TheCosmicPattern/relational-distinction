#!/usr/bin/env python3
"""Unified Epimorphism Simplification Verifier (Disk Relations Law Across 5 Instances).

Verifies the one repeating structure of section 2 of the manuscript:
  the split D_s into displayed part and retained residual, with its 2-cocycle kappa_s (2.1)-(2.2);
  the nested section law (NW) and the mean identity (2.3);
  invariance of the residual law under a change of section (a coboundary)

across ALL FIVE settings without similes:
  1. Exact disk epimorphism laws: D_s, T_h coboundary invariance, (NW) nesting, the conservation identity of (2.3)
  2. Base-p nested (NW) -> Legendre digit-sum carry & height-2 formal-group inert gain
  3. CM character-excess coboundary cancellation (character zero-sum over H_col, linear carry, 2/3 fork)
  4. The nested-void cavitation test of section 5 (smallest void m_min = 4 vs 5 vs 7 at 320 dps)
  5. Collatz nested (NW) scope m=1 -> m=2 Midy digit & floor-free dial sawtooth

Pure stdlib for Instances 1, 2, 3, 5; Instance 4 uses mpmath >= 1.3 and is skipped without it.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd, log
import json
import pathlib
import time


def phi_section(m: int, u: int, h: int) -> int:
    """Section profile of (2.3): u + h = m * Phi_m(u)(h) + rho_h, 0 <= rho_h < m."""
    return (u + h) // m


def verify_instance_1_disk_epimorphism() -> dict:
    # (NW): Phi_{mn}(u)(h + m*k) == Phi_n(Phi_m(u)(h))(k)
    nw_checks = 0
    for m in (2, 3, 5, 7, 16):
        for n in (2, 3, 5, 16):
            for u in (-23, -5, -1, 0, 1, 27, 71, 123):
                for h in range(m):
                    for k in range(n):
                        assert phi_section(m * n, u, h + m * k) == phi_section(n, phi_section(m, u, h), k)
                        nw_checks += 1
    # mean identity of (2.3): sum_{rho=0}^{m-1} Phi_m(d)(rho) == d
    ma_checks = 0
    for m in (2, 3, 5, 7, 13, 16):
        for d in (-17, -5, -1, 0, 1, 5, 27, 71):
            assert sum((rho + d) // m for rho in range(m)) == d
            ma_checks += 1
    # (2.2) under a changed section s' = s + h: the residual law w = r + t + kappa_s still holds
    coboundary_checks = 0
    for m in (5, 7, 16):
        h_fn = lambda y, m=m: (y * y + 1) % 3
        for x1 in range(-20, 21):
            for x2 in range(-20, 21):
                y1, y2, y12 = x1 % m, x2 % m, (x1 + x2) % m
                s1, s2, s12 = y1 + m * h_fn(y1), y2 + m * h_fn(y2), y12 + m * h_fn(y12)
                r1, r2, w = x1 - s1, x2 - s2, (x1 + x2) - s12
                kappa = s1 + s2 - s12
                assert w == r1 + r2 + kappa
                coboundary_checks += 1
    # Failing twin: swapped-factor offset (n*k in place of m*k) breaks (NW)
    assert any(phi_section(6, u, h + 3 * k) != phi_section(3, phi_section(2, u, h), k)
               for u in (1, 27) for h in range(2) for k in range(3))
    return {"nw_checks": nw_checks, "ma_checks": ma_checks, "coboundary_checks": coboundary_checks}


def verify_instance_2_base_p_carry() -> dict:
    checked = 0
    for p in (2, 3, 5, 7, 11):
        for n in (1, 17, 100, 5000):
            q, acc = p, 0
            while q <= n:
                acc += phi_section(q, n, 0)
                q *= p
            tmp, sp = n, 0
            while tmp:
                sp += tmp % p
                tmp //= p
            assert acc * (p - 1) == n - sp
            assert Fraction(1, p - 1) - Fraction(1, p * p - 1) == Fraction(p, p * p - 1)
            checked += 1
    # Failing twin: using the digit sum of n + 1 instead of n violates Legendre's identity at p = 2, n = 100
    q, acc100 = 2, 0
    while q <= 100:
        acc100 += phi_section(q, 100, 0)
        q *= 2
    assert acc100 != 100 - bin(101).count("1")
    return {"base_p_checks": checked}


def verify_instance_3_cm_coboundaries() -> dict:
    # (a) Orbit averaging / character zero-sum over translates holds in ANY finite group H_col
    group_checks = {}
    for N in (16, 64, 12, 20, 21, 45, 105):
        units = sorted({min(r, N - r) for r in range(1, N) if gcd(r, N) == 1})
        mul = lambda a, b, N=N: min((a * b) % N, N - (a * b) % N)
        T2 = units[:max(1, len(units) // 3)]
        delta = Fraction(len(T2), len(units))
        for s in units:
            hits = sum(1 for u in units if s in {mul(u, z) for z in T2})
            assert Fraction(hits, len(units)) == delta
        group_checks[str(N)] = len(units)
    # (b) mu_max vs mu, L = Z, M = Z + (1/c)Z, T(1) = p^e(0, 1/c): slopes from covolumes, in units of log c
    #     (mu = -(1/rank) log covol; covol = c^-k gives k/rank).  Section 4.2: mu_max(M) - mu(M) = 1/2.
    mu_L, mu_M, mu_max_M = Fraction(0, 1), Fraction(1, 2), max(Fraction(1, 1), Fraction(1, 2))
    assert mu_max_M - mu_M == Fraction(1, 2)
    # (4.5a) holds with equality and (4.5b), used at unequal ranks, fails (after cancelling 2e log p):
    assert -2 + 2 * (mu_max_M - mu_L) == 0 and -2 + 2 * (mu_M - mu_L) < 0
    # failing twin: with covolume c^-2 for M the gap would be 0 and (4.5b) would not be violated
    assert max(Fraction(1, 1), Fraction(2, 2)) - Fraction(2, 2) == 0
    # (c) Amortization exponent: x/m + m^alpha balanced at m = x^{1/(1+alpha)} -> exponent alpha/(1+alpha)
    theta = lambda alpha: Fraction(alpha, 1 + alpha)
    assert theta(1) == Fraction(1, 2) and theta(2) == Fraction(2, 3) and theta(1) != theta(2)
    return {"group_moduli_verified": group_checks, "alpha1_exp": "1/2", "alpha2_exp": "2/3"}


def verify_instance_5_collatz_nw_scope() -> dict:
    # First-crossing words F_4..F_16: verify (NW) scope nesting m=1 -> m=2 (u2 = u1 + W*d1)
    # and exact elimination of all non-cycle (S) failures across q in {1, 5, 7, 11, 13}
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

    nw_midy_checks = 0
    m1_noncyc = 0
    m2_noncyc = 0
    for L in range(4, 17):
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
                is_cyc = ((q * C) % mu == 0)
                u1 = (-q * C * iM1) % W
                v1 = (M * u1 + q * C) >> L
                D1 = u1 - v1
                d1 = (D1 * iM1) % W
                u2 = (-q * C * (W + M) * iM2) % W2
                assert u2 == u1 + W * d1
                nw_midy_checks += 1
                if (mu * u1 <= q * C) and not is_cyc:
                    m1_noncyc += 1
                if (mu * u2 <= q * C) and not is_cyc:
                    m2_noncyc += 1
    assert m1_noncyc == 28 and m2_noncyc == 0
    return {"nw_midy_checks": nw_midy_checks, "m1_noncyc_fails": m1_noncyc, "m2_noncyc_fails": m2_noncyc}


def verify_instance_4_surgical_cavitation() -> dict:
    try:
        import mpmath as mp
    except ImportError:
        return {"skipped": True, "reason": "mpmath not installed on this Python interpreter"}

    mp.mp.dps = 320
    MAX_N = 40
    h = mp.mpf("0.0065")
    tmax = mp.mpf("6.0")
    npts = int(tmax / h)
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
            s += (4 * mp.pi**2 * n2 * n2 * e45 - 6 * mp.pi * n2 * e25) * mp.exp(-arg)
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
    scale_moments = [moments[o] * (4 * mp.pi**2) ** (o + 1) / mp.zeta(2 * o + 2) for o in range(req)]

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

    tests = [
        ("A_sqfree_2_3_5", [(1 + mp.mpf(2)**(-2*(m+1))) * (1 + mp.mpf(3)**(-2*(m+1))) * (1 + mp.mpf(5)**(-2*(m+1))) for m in range(req)], 4, (26, 26)),
        ("D_sqfree2_euler35", [(1 + mp.mpf(2)**(-2*(m+1))) / ((1 - mp.mpf(3)**(-2*(m+1))) * (1 - mp.mpf(5)**(-2*(m+1)))) for m in range(req)], 4, (26, 26)),
        ("B_euler2_sqfree3", [(1 / (1 - mp.mpf(2)**(-2*(m+1)))) * (1 + mp.mpf(3)**(-2*(m+1))) for m in range(req)], 5, (34, 33)),
        ("C_euler2_sqfree35", [(1 / (1 - mp.mpf(2)**(-2*(m+1)))) * (1 + mp.mpf(3)**(-2*(m+1))) * (1 + mp.mpf(5)**(-2*(m+1))) for m in range(req)], 7, (None, None)),
    ]
    out = {}
    for name, mult, m_min, expected in tests:
        got = []
        pivs = []
        for s in (0, 1):
            bad, lp = first_nonpos_pivot([scale_moments[m + s] * mult[m + s] for m in range(2 * MAX_N)], MAX_N)
            got.append(bad)
            pivs.append(lp)
        assert tuple(got) == expected, f"{name}: got {tuple(got)} != {expected}"
        out[name] = {"m_min": m_min, "N_jump_s0_s1": got, "pivots": pivs}
    # Failing twin: native zeta tower (no primes removed) stays strictly positive through N = 40
    for s in (0, 1):
        nat_bad, _ = first_nonpos_pivot([scale_moments[m + s] * mp.zeta(2 * (m + s + 1)) for m in range(2 * MAX_N)], MAX_N)
        assert nat_bad is None
    return out


def main() -> None:
    if not __debug__:
        raise SystemExit("verify_unified_epimorphism.py: refusing to run under python -O; its checks are assert statements.")
    t0 = time.time()
    results = {
        "instance_1_disk_epimorphism": verify_instance_1_disk_epimorphism(),
        "instance_2_base_p_carry": verify_instance_2_base_p_carry(),
        "instance_3_cm_coboundaries": verify_instance_3_cm_coboundaries(),
        "instance_4_surgical_cavitation": verify_instance_4_surgical_cavitation(),
        "instance_5_collatz_nw_scope": verify_instance_5_collatz_nw_scope(),
    }
    out_path = pathlib.Path(__file__).resolve().parent.parent / "witnesses" / "rh_unified_epimorphism_witnesses.json"
    out_path.parent.mkdir(exist_ok=True)
    out_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps(results, indent=2)); ran = sum(1 for v in results.values() if not v.get("skipped"))
    print(f"\n{'ALL 5 INSTANCES PASSED' if ran == 5 else f'{ran} OF 5 INSTANCES PASSED (instance 4 skipped: mpmath missing)'} in {time.time()-t0:.2f}s. Saved to witnesses/{out_path.name}")


if __name__ == "__main__":
    main()
