#!/usr/bin/env python3
"""Independent recomputation of the tile staircase, extended to the first missing integers 6 and 7.

Nothing here imports the other staircase scripts. Method:
  Xi(t) = 2 * int_0^inf Phi(u) cos(t u) du,  Phi(u) = 2 sum_n (2 pi^2 n^4 e^{9u/2} - 3 pi n^2 e^{5u/2}) exp(-pi n^2 e^{2u})
  => Xi(t)/Xi(0) = sum_k (-1)^k e_k t^{2k},  e_k = M_k / ((2k)! M_0),  M_k = int_0^inf Phi(u) u^{2k} du,
     and e_k is the k-th elementary symmetric function of y_j = gamma_j^{-2} (footing: all gamma_j real).
  Newton's identities give the power sums p_n = sum_j gamma_j^{-2n}; moments m_n = (4 pi^2)^n p_n = sum_j X_j^n.
  A tile with coefficients c_k (measure sum_k c_k nu_1(k^2 X)) has moments m_n * c(n), c(n) = sum_k c_k k^{-2n}.
  Hankel matrix with shift s in {0,1}: H[i][j] = m_{i+j+1+s} c(i+j+1+s); jump = first size with a non-positive pivot.

Run:  python3 (with mpmath) -B staircase_tiles_independent.py [dps] [nmax]
Prints only; writes nothing.
"""
import sys
import time
import mpmath as mp

DPS = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 1000
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 64
mp.mp.dps = DPS
KMAX = 2 * NMAX + 3  # highest moment order needed is 2*NMAX + 1


def phi_moments(kmax):
    """M_k = int_0^inf Phi(u) u^{2k} du by the trapezoid rule (Phi is even and analytic in |Im u| < pi/4)."""
    ln10 = mp.log(10)
    h = mp.mpf("4.9") / (ln10 * DPS * mp.mpf("1.2"))
    target = (DPS + 60) * ln10  # exponent beyond which terms are below working precision
    two_pi2 = 2 * mp.pi ** 2
    three_pi = 3 * mp.pi
    M = [mp.mpf(0)] * (kmax + 1)
    j = 0
    while True:
        u = j * h
        e2u = mp.exp(2 * u)
        if mp.pi * e2u > target + 300:  # even the n = 1 term is negligible, including the u^{2k} growth
            break
        e_half = mp.exp(u / 2)
        e5 = e_half ** 5
        e9 = e_half ** 9
        s = mp.mpf(0)
        n = 1
        while True:
            a = mp.pi * n * n * e2u
            if a > target + 300:
                break
            s += (two_pi2 * n ** 4 * e9 - three_pi * n * n * e5) * mp.exp(-a)
            n += 1
        phi = 2 * s
        w = h / 2 if j == 0 else h
        u2 = u * u
        term = phi * w
        if j == 0:
            M[0] += term
        else:
            for k in range(kmax + 1):
                M[k] += term
                term *= u2
        j += 1
    return M, h, j


def power_sums(M, kmax):
    e = [mp.mpf(1)] + [M[k] / (mp.factorial(2 * k) * M[0]) for k in range(1, kmax + 1)]
    p = [mp.mpf(0)] * (kmax + 1)
    for k in range(1, kmax + 1):
        acc = mp.mpf(0)
        for i in range(1, k):
            acc += (-1) ** (i - 1) * e[i] * p[k - i]
        acc += (-1) ** (k - 1) * k * e[k]
        p[k] = acc
    return p


def jump(mom, s, nmax):
    """First size N at which the Hankel matrix H[i][j] = mom[i+j+1+s] has a non-positive pivot."""
    n = nmax
    A = [[mom[i + j + 1 + s] for j in range(n)] for i in range(n)]
    piv = []
    for k in range(n):
        d = A[k][k]
        piv.append(d)
        if d <= 0:
            return k + 1, piv
        for i in range(k + 1, n):
            f = A[i][k] / d
            if f != 0:
                row_i = A[i]
                row_k = A[k]
                for j in range(k, n):
                    row_i[j] -= f * row_k[j]
    return None, piv


def tile_factor(kind, S, n):
    """c(n) for the tile: multiplier M_S(2n)/zeta(2n)."""
    z = mp.zeta(2 * n)
    if kind == "euler":
        f = mp.mpf(1)
        for p in S:
            f *= 1 - mp.mpf(p) ** (-2 * n)
        return 1 / (z * f)
    if kind == "squarefree":
        f = mp.mpf(1)
        for p in S:
            f *= 1 + mp.mpf(p) ** (-2 * n)
        return f / z
    if kind == "mixed":  # S = (euler_primes, squarefree_primes)
        f = mp.mpf(1)
        for p in S[0]:
            f /= 1 - mp.mpf(p) ** (-2 * n)
        for p in S[1]:
            f *= 1 + mp.mpf(p) ** (-2 * n)
        return f / z
    if kind == "single":  # (1 - m^{-2n}), S = [m]
        return 1 - mp.mpf(S[0]) ** (-2 * n)
    if kind == "none":
        return mp.mpf(1)
    raise ValueError(kind)


def main():
    t0 = time.time()
    M, h, nodes = phi_moments(KMAX)
    p = power_sums(M, KMAX)
    four_pi2 = 4 * mp.pi ** 2
    m = [mp.mpf(0)] + [four_pi2 ** n * p[n] for n in range(1, KMAX + 1)]
    print(f"dps={DPS} nmax={NMAX} trapezoid h={mp.nstr(h, 6)} nodes={nodes} time={time.time() - t0:.1f}s")
    # Controls, each compared with an independent route (not with a constant typed in here); a mismatch stops the run.
    #   p_1 = sum gamma^-2 = xi''(1/2) / (2 xi(1/2)), from Xi(t) = Xi(0) prod (1 - t^2/gamma^2): computed from zeta itself.
    #   p_2 must lie in the bracket the located zeros give it (the bracket of the manuscript's joined form of Theorem 4).
    #   gamma_1, read off the theta moments as (p_{K-1}/p_K)^(1/2), against the first zero located on the line.
    xi = lambda z: z * (z - 1) / 2 * mp.pi ** (-z / 2) * mp.gamma(z / 2) * mp.zeta(z)
    with mp.workdps(40):
        p1_ind = mp.diff(xi, mp.mpf(1) / 2, 2) / (2 * xi(mp.mpf(1) / 2))
        gam = [mp.im(mp.zetazero(j)) for j in range(1, 31)]
        lo2 = mp.fsum(g ** -4 for g in gam); hi2 = lo2 + gam[-1] ** -2 * (p1_ind - mp.fsum(g ** -2 for g in gam))
    g1 = (p[KMAX - 1] / p[KMAX]) ** mp.mpf("0.5")
    c1 = abs(p[1] - p1_ind) < mp.mpf("1e-15"); c2 = lo2 < p[2] <= hi2; c3 = abs(g1 - gam[0]) < mp.mpf("1e-12")
    print("control p_1 = sum gamma^-2      =", mp.nstr(p[1], 16), "| from xi''/2xi at 1/2:", mp.nstr(p1_ind, 16), "|", "ok" if c1 else "MISMATCH")
    print("control p_2 = sum gamma^-4      =", mp.nstr(p[2], 12), "| zero-list bracket (", mp.nstr(lo2, 12), ",", mp.nstr(hi2, 12), "] |", "ok" if c2 else "MISMATCH")
    print("control gamma_1 from p_{K-1}/p_K =", mp.nstr(g1, 20), "| first zero:", mp.nstr(gam[0], 20), "|", "ok" if c3 else "MISMATCH")
    if not (c1 and c2 and c3):
        raise SystemExit("a control disagrees with its independent route")
    rows = [
        ("no tile (zeta itself, must stay positive)", "none", []),
        ("S = {} full complement 1/zeta", "euler", []),
        ("S = {2} full Euler", "euler", [2]),
        ("S = {2} square-free", "squarefree", [2]),
        ("S = {2,3} square-free", "squarefree", [2, 3]),
        ("S = {2,3,5} square-free", "squarefree", [2, 3, 5]),
        ("S = {2,3} full Euler", "euler", [2, 3]),
        ("S = {2,3,5} full Euler", "euler", [2, 3, 5]),
        ("Euler(2) * squarefree(3)       [case B]", "mixed", ([2], [3])),
        ("Euler(2) * squarefree{3,5}     [case C]", "mixed", ([2], [3, 5])),
        ("squarefree(2) * Euler{3,5}     [case D]", "mixed", ([3, 5], [2])),
        ("S = {2,3,5,7} full Euler", "euler", [2, 3, 5, 7]),
        ("single factor 1 - 2^-2n", "single", [2]),
        ("single factor 1 - 3^-2n", "single", [3]),
        ("single factor 1 - 4^-2n", "single", [4]),
        ("single factor 1 - 5^-2n", "single", [5]),
        ("single factor 1 - 6^-2n", "single", [6]),
        ("single factor 1 - 7^-2n", "single", [7]),
    ]
    for label, kind, S in rows:
        c = [mp.mpf(0)] + [tile_factor(kind, S, n) for n in range(1, KMAX + 1)]
        mom = [m[n] * c[n] for n in range(KMAX + 1)]
        out = []
        for s in (0, 1):
            N, piv = jump(mom, s, NMAX)
            if N is None:
                out.append(f"s={s}: positive through N={NMAX} (last pivot {mp.nstr(piv[-1], 4)})")
            else:
                out.append(f"s={s}: N={N} (pivot {mp.nstr(piv[-1], 4)})")
        print(f"{label:45s} | " + " | ".join(out))
    print(f"total time {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
