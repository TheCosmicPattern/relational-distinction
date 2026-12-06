#!/usr/bin/env python3
"""The tile towers' failure orders, ENCLOSED: interval arithmetic from the theta kernel to the sign of every pivot.

What the other staircase scripts compute at stated precision (rh_staircase_N40.py, staircase_tiles_independent.py,
verify_theorem4_joined.py) is here enclosed.  Every number is an interval that provably contains the true value:

  1. Moments of the kernel.  K(t) = sum_n (4 pi^2 n^4 e^(4.5t) - 6 pi n^2 e^(2.5t)) exp(-pi n^2 e^(2t)) is even and analytic
     in |Im t| < pi/4.  E_k = integral_0^inf K(t) t^(2k) dt is enclosed by the trapezoid sum h (f(0)/2 + sum_j f(jh)) with
     three error terms, each bounded explicitly and added to the interval:
       (a) the theta series cut at n_0: the remainder is at most 1.001 times the first omitted term (ratio < 16 e^(-5 pi));
       (b) the sum cut at T: beyond it the terms decay faster than a geometric series, bounded in closed form;
       (c) the rule itself: for f analytic in the strip |Im t| <= d with integral |f(x + ib)| dx <= M on every line,
           |h sum_Z f(jh) - integral f| <= 2M / (e^(2 pi d / h) - 1)      (the classical bound for the trapezoid rule),
           and M is bounded from |K(x + ib)| <= A e^(4.5x) exp(-pi cos(2d) e^(2x)) for x >= 0 (evenness gives x < 0),
           e^(2x) >= 1 + 2x + 2x^2, and Gaussian moments.
  2. Newton's identities turn E_k / ((2k)! E_0) into the power sums p_n = sum over zeros of gamma^(-2n).
  3. zeta(2n) = |B_2n| (2 pi)^(2n) / (2 (2n)!) exactly (Bernoulli numbers as fractions); the tile multipliers follow.
  4. Each tile's Hankel tower is eliminated in intervals.  A pivot interval strictly above 0 is a positive pivot; strictly
     below 0, a negative one.  So "positive through N - 1, negative at N" is proved, not observed -- for the true moments,
     whatever the zeros are.  A pivot interval containing 0 is reported as undecided and fails the run.

What this rests on: the three error bounds as derived above, and mpmath's interval arithmetic (outward rounding of +, -, *, /,
exp, cos, sqrt, pi).  Nothing else: no zero is located, no carrier is assumed, no number is compared with a tolerance.

Controls: the native tower (zeta itself) must be enclosed positive through the same order; p_1 must agree with
xi''(1/2) / 2 xi(1/2) evaluated independently to 10^-40; a twin with the multiplier of another tile must give another order.

    python3 verify_tile_orders_enclosed.py            every tile of section 5's table through order 40 (700 digits; under a minute)
    python3 verify_tile_orders_enclosed.py --all      through order 68 (1600 digits): adds the orders 47/46 and 56/56 and the
                                                      positivity of full Euler {2,3,5,7} through 68
"""
import sys
import time
from fractions import Fraction

import mpmath as mp
from mpmath import iv

if not __debug__:
    raise SystemExit("verify_tile_orders_enclosed.py: refusing to run under python -O")

ALL = "--all" in sys.argv
DPS, HINV, NMAX = (1600, 1300, 68) if ALL else (700, 600, 40)
iv.dps = DPS
mp.mp.dps = DPS
D_STRIP = iv.mpf("0.6")                 # half-width of the strip used in the trapezoid bound (pi/4 = 0.785...)
T_CUT = 5
REQ = 2 * NMAX + 3                      # moment orders needed
res = []


def ok(tag, c, msg):
    print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(bool(c))


def lo(z): return mp.make_mpf(z._mpi_[0])          # the ends of an interval as ordinary numbers (for printing and comparing)
def hi(z): return mp.make_mpf(z._mpi_[1])


def pm(e):
    """The interval [-e, e] for a nonnegative bound e (an iv number: its upper end is used)."""
    return iv.mpf([-e.b, e.b])


def kernel_moments():
    h = iv.mpf(1) / HINV
    pi = iv.pi
    E = [iv.mpf(0)] * (REQ + 1)
    cut_digits = DPS + 40
    worst_series = mp.mpf(0)
    for j in range(T_CUT * HINV + 1):
        t = j * h
        e2 = iv.exp(2 * t); e25 = iv.exp(iv.mpf("2.5") * t); e45 = iv.exp(iv.mpf("4.5") * t)
        q = iv.exp(-pi * e2)                                   # exp(-pi n^2 e^(2t)) = q^(n^2)
        s = iv.mpf(0); n = 1; qn2 = q; step = q * q * q        # q^(n^2), and q^(2n+1) to reach the next square
        q2 = q * q
        while True:
            term_abs = (4 * pi ** 2 * n ** 4 * e45 + 6 * pi * n * n * e25) * qn2
            if term_abs.b < mp.mpf(10) ** -cut_digits and n > 1:
                s += pm(term_abs * iv.mpf("1.001"))            # (a): the whole remainder from this term on
                worst_series = max(worst_series, hi(term_abs))
                break
            s += (4 * pi ** 2 * n ** 4 * e45 - 6 * pi * n * n * e25) * qn2
            qn2 = qn2 * step; step = step * q2; n += 1
        w = h / 2 if j == 0 else h
        term = s * w; t2 = t * t
        if j == 0:
            E[0] += term
        else:
            for k in range(REQ + 1):
                E[k] += term
                term = term * t2
    # (b) the points beyond T: |f(x)| <= A1 e^(4.5x) exp(-pi e^(2x)) x^(2k) with e^(2x) >= e^(2T)(1 + 2(x - T)), x^(2k) <= T^(2k) e^(2k(x-T)/T)
    T = iv.mpf(T_CUT)
    r1 = iv.exp(-pi)
    A1 = 4 * pi ** 2 * (1 + 11 * r1 + 11 * r1 ** 2 + r1 ** 3) / (1 - r1) ** 5 + 6 * pi * (1 + r1) / (1 - r1) ** 3
    # (c) the rule: constants of the strip bound
    c = iv.cos(2 * D_STRIP)
    r0 = iv.exp(-pi * c)
    A = 4 * pi ** 2 * (1 + 11 * r0 + 11 * r0 ** 2 + r0 ** 3) / (1 - r0) ** 5 + 6 * pi * (1 + r0) / (1 - r0) ** 3
    a = 2 * pi * c; beta = iv.mpf("4.5") - a; x0 = beta / (2 * a)
    front = 2 * A * iv.exp(-pi * c + beta * beta / (4 * a))
    s_ = 2 * x0 * x0 + D_STRIP * D_STRIP
    rule = iv.exp(2 * pi * D_STRIP * HINV) - 1
    worst_rule = worst_tail = mp.mpf(0)
    for k in range(REQ + 1):
        gam_half = iv.sqrt(pi) * iv.mpf(Fraction(mp.factorial(2 * k).__int__(), 4 ** k * mp.factorial(k).__int__()).numerator) \
            / Fraction(mp.factorial(2 * k).__int__(), 4 ** k * mp.factorial(k).__int__()).denominator      # Gamma(k + 1/2)
        if k == 0:
            M = front * iv.sqrt(pi / a)
        else:
            M = front * iv.mpf(2) ** (k - 1) * (iv.mpf(2) ** k * gam_half / (a ** k * iv.sqrt(a)) + s_ ** k * iv.sqrt(pi / a))
        e_rule = M / rule                                      # half-line share of 2M / (e^(2 pi d / h) - 1)
        lam = 2 * pi * iv.exp(2 * T) - iv.mpf("4.5") - iv.mpf(2 * k) / T
        e_tail = h * A1 * iv.exp(iv.mpf("4.5") * T - pi * iv.exp(2 * T)) * T ** (2 * k) / (iv.exp(lam * h) - 1)
        E[k] += pm(e_rule) + pm(e_tail)
        worst_rule = max(worst_rule, hi(e_rule / abs(E[k]))); worst_tail = max(worst_tail, hi(e_tail / abs(E[k])))
    return E, worst_series, worst_rule, worst_tail


def power_sums(E):
    co = [E[o] / (iv.mpf(int(mp.factorial(2 * o))) * E[0]) for o in range(REQ + 1)]
    p = []
    for o in range(REQ):
        prior = iv.mpf(0)
        for i in range(o):
            prior += (-1) ** i * p[i] * co[o - i]
        p.append((-1) ** o * ((o + 1) * co[o + 1] - prior))
    return p                                                   # p[o] = sum gamma^(-2(o+1))


def zeta_even(n):
    """zeta(2n), enclosed: |B_2n| (2 pi)^(2n) / (2 (2n)!)."""
    num, den = mp.bernfrac(2 * n)
    return iv.mpf(abs(int(num))) * (2 * iv.pi) ** (2 * n) / (iv.mpf(int(den)) * 2 * iv.mpf(int(mp.factorial(2 * n))))


def pivots(seq, N):
    """Interval elimination of the Hankel matrix (seq[i + j]).  Returns (first order with a pivot strictly below 0 or None,
    order at which a pivot interval contained 0 or None, relative width of the last pivot read)."""
    M = [[seq[r + c_] for c_ in range(N)] for r in range(N)]
    for k in range(N):
        piv = M[k][k]
        width = (hi(piv) - lo(piv)) / max(abs(lo(piv)), abs(hi(piv)))
        if piv.b < 0:
            return k + 1, None, width
        if not piv.a > 0:
            return None, k + 1, width
        row = M[k]
        for i in range(k + 1, N):
            f = row[i] / piv
            ri = M[i]
            for j in range(i, N):
                ri[j] = ri[j] - f * row[j]
    return None, None, width


def main():
    t0 = time.time()
    E, ws, wr, wt = kernel_moments()
    p = power_sums(E)
    relw = max((hi(x) - lo(x)) / lo(x) for x in p)
    print(f"{DPS} digits, step 1/{HINV}, strip half-width {mp.nstr(hi(D_STRIP), 3)}: error terms relative to the moment -- series cut {mp.nstr(ws, 3)} (absolute), "
          f"rule {mp.nstr(wr, 3)}, tail {mp.nstr(wt, 3)}; widest power sum {mp.nstr(relw, 3)} (relative)   [{time.time() - t0:.0f} s]")
    # control: p_1 contains xi''(1/2) / (2 xi(1/2)), computed without the kernel
    with mp.workdps(60):
        xi = lambda z: z * (z - 1) / 2 * mp.pi ** (-z / 2) * mp.gamma(z / 2) * mp.zeta(z)
        p1 = mp.diff(xi, mp.mpf(1) / 2, 2) / (2 * xi(mp.mpf(1) / 2))
        inside = abs(p1 - lo(p[0])) < mp.mpf(10) ** -40 and lo(p[0]) <= hi(p[0])
    ok("Z0", inside and relw < mp.mpf(10) ** -(DPS // 2),
       f"p_1 = sum gamma^-2 enclosed as {mp.nstr(lo(p[0]), 25)}... (width {mp.nstr(hi(p[0]) - lo(p[0]), 3)}); xi''(1/2)/2xi(1/2) = {mp.nstr(p1, 25)}")
    four_pi2 = 4 * iv.pi ** 2
    zt = [None] + [zeta_even(n) for n in range(1, REQ + 1)]
    m = [None] + [four_pi2 ** n * p[n - 1] for n in range(1, REQ + 1)]            # m_n = sum X_j^n, X = (2 pi / gamma)^2
    def mult(kind, S, n):
        f = iv.mpf(1)
        if kind == "none":
            return f
        if kind == "single":
            return 1 - iv.mpf(S[0]) ** (-2 * n)
        eu, sq = (S if kind == "mixed" else (S, []) if kind == "euler" else ([], S))       # (full-Euler primes, square-free primes)
        for q_ in eu:
            f = f / (1 - iv.mpf(q_) ** (-2 * n))
        for q_ in sq:
            f = f * (1 + iv.mpf(q_) ** (-2 * n))
        return f / zt[n]
    def order(kind, S, s, N):
        seq = [m[n + 1 + s] * mult(kind, S, n + 1 + s) for n in range(2 * N - 1)]
        return pivots(seq, N)
    # the native tower: enclosed positive through NMAX in both columns
    nat = [order("none", [], s, NMAX) for s in (0, 1)]
    ok("Z1", all(r[0] is None and r[1] is None for r in nat),
       f"the native towers (zeta itself) are enclosed positive through order {NMAX} in both columns (last pivot's relative width {mp.nstr(max(r[2] for r in nat), 3)})")
    P = None                                                    # "positive through NMAX"
    # every row of section 5's table: (label, kind, primes, {column: first negative order, or None for positive through NMAX})
    table = [("S = {} (full complement 1/zeta)", "euler", [], {0: 7, 1: 7}),
             ("S = {2} full Euler", "euler", [2], {0: 16, 1: 16}), ("S = {2} square-free", "sqfree", [2], {0: 16, 1: 15}),
             ("A: square-free {2,3}", "sqfree", [2, 3], {0: 26, 1: 26}), ("square-free {2,3,5}", "sqfree", [2, 3, 5], {0: 26, 1: 26}),
             ("D: square-free(2) * Euler{3,5}", "mixed", ([3, 5], [2]), {0: 26, 1: 26}),
             ("B: Euler(2) * square-free(3)", "mixed", ([2], [3]), {0: 34, 1: 33}), ("full Euler {2,3}", "euler", [2, 3], {0: 34, 1: 33}),
             ("C: Euler(2) * square-free{3,5}", "mixed", ([2], [3, 5]), {0: 56, 1: 56} if ALL else {0: P, 1: P}),
             ("full Euler {2,3,5}", "euler", [2, 3, 5], {0: 56, 1: 56} if ALL else {0: P, 1: P}),
             ("full Euler {2,3,5,7}", "euler", [2, 3, 5, 7], {0: P, 1: P})]
    if ALL:
        table.insert(8, ("single factor 1 - 6^(-2n)", "single", [6], {0: 47, 1: 46}))
    got = {}
    for label, kind, S, want in table:
        cells = []
        for s in (0, 1):
            neg, undec, width = order(kind, S, s, NMAX)
            got[(label, s)] = neg
            good = undec is None and neg == want[s]
            cells.append(f"column {s}: " + (f"positive through {NMAX}" if neg is None and undec is None else
                                              f"UNDECIDED at {undec}" if undec is not None else f"positive through {neg - 1}, negative at {neg}")
                         + f" (width {mp.nstr(width, 2)})")
            res.append(good)
            if not good:
                cells[-1] += f"  <-- FAIL, section 5 has {want[s]}"
        print(f"[{'PASS' if all(res[-2:]) else 'FAIL'}] {label:38s} " + "; ".join(cells))
    ok("Z2", got[("A: square-free {2,3}", 0)] != got[("S = {2} square-free", 0)],
       "twin: the multiplier of another tile gives another order (the enclosure reads the tile, not the method)")
    print(f"{sum(res)} of {len(res)} lines pass; every PASS above is an enclosure, not a measurement   [{time.time() - t0:.0f} s]")
    raise SystemExit(0 if all(res) else 1)


if __name__ == "__main__":
    main()
