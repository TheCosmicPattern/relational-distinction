#!/usr/bin/env python3
"""Hankel towers of the zeta measure and where they first fail: finite prime tiles (section 5.1) by six routes, and
the towers of F_tau by column (section 5.5).

Manuscript: Theorem 4 (a certified upper bound for the failing order), Lemma A.0 (vertical progression mean),
Theorems A and A+ (every fixed finite tile fails at a finite order), and the tile table of section 5.1.

A tile keeps finitely many primes of the Euler product.  With coefficients c_k its measure is sum_k c_k nu_1(k^2 X),
nu_1 the zeta measure, so its moments are m_n c(n): m_n = sum_j X_j^n, X_j = 4 pi^2 / gamma_j^2, are the moments of the
zeta measure and c(n) = sum_k c_k k^(-2n) is the tile's multiplier at s = 2n.  Column s
(s = 0, 1) is the Hankel matrix H[i][j] = m_(i+j+1+s) c(i+j+1+s); the tile's order in that column is the first size
at which a pivot is not positive.  The table ORDERS below is section 5.1's; every group reads it and none retypes it.

    python3 tiles.py              every group
    python3 tiles.py orders       one group:
        orders     eighteen tiles from the theta kernel at 1000 digits (no zero is located); three controls
        steps      eight tiles at 320 digits with two trapezoid steps: the orders do not move with the step
        enclosed   the table by interval arithmetic from the kernel to the sign of every pivot (--all: through order 68)
        bound      Theorem 4: the two-parameter family of test polynomials and the shifted Chebyshev form
        witness    Theorem 4, situational form: the extremal witness of the whole signed tile (--zeros 200: one more row)
        ratio      Theorem 4, joined form: the order as the first sign change of one scale-free ratio (--all: two more rows)
        columns    section 5.5: first failing order of the shifted towers of F_tau, by column (--mid, --deep, --deepest)
        progression  Lemma A.0 (sections 5.1 and 6C): block mean of zeta and Dirichlet L(s, chi) along vertical progressions (N = 400)

What the groups share is defined once, above them: a tile and its multiplier; the table of orders; the theta kernel's
even moments by the trapezoid rule and Newton's identities (the interval version beside it, for group enclosed);
the pivots of a Hankel tower; the located zeros with the total mass sum_j 2 X_j from (log xi)''(1/2); and the
orthonormal polynomials of the located atoms.

Needs mpmath.  Each check prints [PASS] or [FAIL]; the exit code is nonzero if any line failed.
"""
import sys
import time
from fractions import Fraction

import mpmath as mp
from mpmath import iv

from heat_plane import Lines, cell_weight, xi

if not __debug__:
    raise SystemExit("tiles.py: refusing to run under python -O")


# ----------------------------------------------------------------------------------------------- shared: tiles

# A tile is (full-Euler primes, square-free primes): multiplier prod_E (1 - p^-s)^-1 prod_Q (1 + q^-s) / zeta(s).
# ("single", m) is the one factor 1 - m^-s (a unit atom removed at scale m), and None is zeta itself (multiplier 1).
EMPTY = ((), ())
ORDERS = {                                   # section 5.1: first failing order in column 0, column 1
    EMPTY: (7, 7),
    ((2,), ()): (16, 16), ((), (2,)): (16, 15),
    ((), (2, 3)): (26, 26), ((), (2, 3, 5)): (26, 26), ((3, 5), (2,)): (26, 26),
    ((2,), (3,)): (34, 33), ((2, 3), ()): (34, 33),
    ((2,), (3, 5)): (56, 56), ((2, 3, 5), ()): (56, 56),
    ((2, 3, 5, 7), ()): (92, 91),            # beyond the orders computed here (verify_arb_certified.py)
    ("single", 2): (7, 7), ("single", 3): (16, 16), ("single", 4): (26, 26), ("single", 5): (34, 33),
    ("single", 6): (47, 46), ("single", 7): (56, 56),
}
BY_VOID = {2: EMPTY, 3: ((2,), ()), 4: ((), (2, 3)), 5: ((2,), (3,)), 6: ("single", 6), 7: ((2, 3, 5), ()),
           11: ((2, 3, 5, 7), ())}           # a tile whose first missing integer is m_min


def observed(m_min):
    """The order in column 0 of the tile with first missing integer m_min."""
    return ORDERS[BY_VOID[m_min]][0]


def expected(tile, s, through):
    """The table's order in column s, or None when it lies beyond `through` (the tower is positive that far)."""
    n = ORDERS[tile][s]
    return n if n <= through else None


def name(tile):
    if tile is None:
        return "no tile (zeta itself)"
    if tile[0] == "single":
        return f"single factor 1 - {tile[1]}^-2n"
    eu, sq = tile
    parts = ([f"Euler{{{','.join(map(str, eu))}}}"] if eu else []) + ([f"square-free{{{','.join(map(str, sq))}}}"] if sq else [])
    return " * ".join(parts) if parts else "S = {} (full complement 1/zeta)"


def multiplier(tile, n, ar=mp, zeta=None):
    """c(n), the tile's multiplier at s = 2n, in the arithmetic `ar` (mpmath.mp, or mpmath.iv with an enclosed zeta)."""
    if tile is None:
        return ar.mpf(1)
    if tile[0] == "single":
        return 1 - ar.mpf(tile[1]) ** (-2 * n)
    f = ar.mpf(1)
    for p in tile[0]:
        f = f / (1 - ar.mpf(p) ** (-2 * n))
    for p in tile[1]:
        f = f * (1 + ar.mpf(p) ** (-2 * n))
    return f / (zeta(n) if zeta else zeta_even(n))


_ZETA = {}


def zeta_even(n):
    """zeta(2n) at the working precision, computed once for each (n, precision)."""
    key = (n, mp.mp.dps)
    if key not in _ZETA:
        _ZETA[key] = mp.zeta(2 * n)
    return _ZETA[key]


def tile_factor(kind, S, n):
    """The same multiplier under the names the chain's builder uses (kind in euler, squarefree, mixed, single, none)."""
    tile = {"none": None, "single": ("single", S[0]) if S else None, "euler": (tuple(S), ()), "squarefree": ((), tuple(S)),
            "mixed": tuple(map(tuple, S)) if kind == "mixed" else None}[kind]
    return multiplier(tile, n)


# ----------------------------------------------------------------------------------------------- shared: the kernel

def phi_values(dps=None, step=None, top=None, limit=None):
    """Trapezoid nodes for integrals against Phi on [0, inf) (Phi is even and analytic in |Im u| < pi/4):
        Phi(u) = 2 sum_n (2 pi^2 n^4 e^(9u/2) - 3 pi n^2 e^(5u/2)) exp(-pi n^2 e^(2u)),    Xi(t) = 2 int_0^inf Phi(u) cos(tu) du.
    Defaults: the step 4.9 / (1.2 dps ln 10), nodes until even the n = 1 term is below the working precision, and the
    n-sum cut at the same level.  A fixed `step`, `top` and `limit` (cut of the exponent) give a second route.
    Returns (step, [(u, Phi(u) * weight)])."""
    dps = dps or mp.mp.dps
    ln10 = mp.log(10)
    h = mp.mpf(step) if step else mp.mpf("4.9") / (ln10 * dps * mp.mpf("1.2"))
    target = (dps + 60) * ln10 + 300
    limit = target if limit is None else limit
    last = None if top is None else int(mp.mpf(top) / h)
    nodes = []
    j = 0
    while True:
        u = j * h
        e2u = mp.exp(2 * u)
        if (last is None and mp.pi * e2u > target) or (last is not None and j > last):
            break
        e_half = mp.exp(u / 2)
        e5, e9 = e_half ** 5, e_half ** 9
        s = mp.mpf(0)
        n = 1
        while mp.pi * n * n * e2u <= limit:
            s += cell_weight(n, e5, e9) * mp.exp(-mp.pi * n * n * e2u)
            n += 1
        nodes.append((u, 2 * s * (h / 2 if j == 0 else h)))
        j += 1
    return h, nodes


def even_moments(nodes, kmax, heat=None):
    """M_k = int_0^inf exp(heat u^2) Phi(u) u^(2k) du, k = 0..kmax, on the given nodes (heat = None: no factor)."""
    M = [mp.mpf(0)] * (kmax + 1)
    for u, term in nodes:
        u2 = u * u
        if heat is not None:
            term = term * mp.exp(heat * u2)
        if u == 0:
            M[0] += term
        else:
            for k in range(kmax + 1):
                M[k] += term
                term *= u2
    return M


def phi_moments(kmax, dps=None, step=None, top=None, limit=None):
    """The even moments of Phi by the trapezoid rule: (M, step, number of nodes)."""
    h, nodes = phi_values(dps, step, top, limit)
    return even_moments(nodes, kmax), h, len(nodes)


def power_sums(M, kmax):
    """Newton's identities: p[n] = sum_j gamma_j^(-2n), n = 1..kmax, from e_k = M_k / ((2k)! M_0)."""
    e = [mp.mpf(1)] + [M[k] / (mp.factorial(2 * k) * M[0]) for k in range(1, kmax + 1)]
    p = [mp.mpf(0)] * (kmax + 1)
    for k in range(1, kmax + 1):
        acc = mp.mpf(0)
        for i in range(1, k):
            acc += (-1) ** (i - 1) * e[i] * p[k - i]
        p[k] = acc + (-1) ** (k - 1) * k * e[k]
    return p


def zeta_moments(nmax, dps, **route):
    """m[n] = sum_j X_j^n = (4 pi^2)^n p_n for n = 1 .. 2 nmax + 3 (m[0] unused), with the step and the node count."""
    mp.mp.dps = dps
    kmax = 2 * nmax + 3
    M, h, nodes = phi_moments(kmax, dps, **route)
    p = power_sums(M, kmax)
    return [mp.mpf(0)] + [(4 * mp.pi ** 2) ** n * p[n] for n in range(1, kmax + 1)], p, h, nodes


def jump(mom, s, nmax):
    """First size N at which the Hankel matrix H[i][j] = mom[i+j+1+s] has a non-positive pivot (None: positive through
    nmax), and the pivots read."""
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
                row_i, row_k = A[i], A[k]
                for j in range(k, n):
                    row_i[j] -= f * row_k[j]
    return None, piv


def tile_order(m, tile, s, nmax):
    kmax = len(m) - 1
    return jump([m[n] * multiplier(tile, n) if n else mp.mpf(0) for n in range(kmax + 1)], s, nmax)


# ----------------------------------------------------------------------------------------------- shared: located zeros

def scene(count):
    """The first `count` ordinates, their atoms X_j, the total mass sum_j 2 X_j over ALL zeros (from (log xi)''(1/2),
    on the positive carrier) and the mass beyond the listed ones."""
    gam = [mp.im(mp.zetazero(j)) for j in range(1, count + 1)]
    X = [4 * mp.pi ** 2 / (g * g) for g in gam]
    S = mp.diff(lambda s: mp.log(xi(s)), mp.mpf("0.5"), 2) / 2          # sum over gamma > 0 of 1 / gamma^2
    partial = mp.fsum(1 / (g * g) for g in gam)
    assert S > partial
    return gam, X, 8 * mp.pi ** 2 * S, 8 * mp.pi ** 2 * (S - partial)


def stieltjes(X, weights, count):
    """Recurrence coefficients (h_0, alpha_0.., norm_1..) of the orthonormal polynomials of sum_j w_j delta_(X_j)."""
    n = len(X)
    h0 = mp.fsum(weights)
    prev, cur, alphas, norms = [mp.mpf(0)] * n, [1 / mp.sqrt(h0)] * n, [], [mp.mpf(0)]
    for _ in range(count):
        a = mp.fsum(weights[j] * X[j] * cur[j] ** 2 for j in range(n))
        nxt = [(X[j] - a) * cur[j] - norms[-1] * prev[j] for j in range(n)]
        b = mp.sqrt(mp.fsum(weights[j] * nxt[j] ** 2 for j in range(n)))
        alphas.append(a); norms.append(b)
        prev, cur = cur, [v / b for v in nxt]
    return h0, alphas, norms


def t4_setting(gam, X, m, r):
    """Theorem 4's setting for first missing integer m and r extra roots: (k_+, Y_-, K, K + r, X_1/k_+^2, a_r)."""
    kp = m * (m + 1); Y = X[0] / m ** 2
    K = sum(1 for g in gam if g < m * gam[0])
    xs = X[0] / kp ** 2
    return kp, Y, K, K + r, xs, max(X[K + r], xs)


def t4_certify(gam, X, TOT, REM, m, r, l, naive=False):
    """Least Chebyshev degree M_* at which the test polynomial X^l T_M(2X/a_r - 1) prod_(i<=K+r)(X - X_i) makes the tile
    form negative, with the secondary term bounded through max(X_i, X_1/k_+^2): (K, degree bound, M_*, margin, u).
    naive=True uses X_i alone there, which is not a bound once X_1/k_+^2 > 2 X_i; it is kept only so that the two can
    be compared (group bound, T4-secondary)."""
    count = len(X)
    kp, Y, K, n, xs, a = t4_setting(gam, X, m, r)
    assert a < Y
    lhs = 2 * Y ** (1 + 2 * l) * mp.fprod((Y - X[i]) ** 2 for i in range(n))
    c1 = mp.fsum(2 * X[j] ** (1 + 2 * l) * mp.fprod((X[j] - X[i]) ** 2 for i in range(n)) for j in range(n, count))
    crem = REM * X[count - 1] ** (2 * l) * mp.fprod(X[i] ** 2 for i in range(n))
    csec = TOT * X[0] ** (2 * l) * mp.fprod((X[i] if naive else max(X[i], xs)) ** 2 for i in range(n)) / ((1 + 4 * l) * mp.mpf(kp - 1) ** (1 + 4 * l))
    C = c1 + crem + csec
    u = 2 * Y / a - 1
    M = 0
    while lhs * mp.chebyt(M, u) ** 2 <= C:
        M += 1
    return K, n + l + M + 1, M, lhs * mp.chebyt(M, u) ** 2 / C, u


T4_BASELINE = {2: 10, 3: 29, 4: 39, 5: 63, 6: 77, 7: 99}        # Theorem 4 as first stated (r = l = 0)


# ----------------------------------------------------------------------------------------------- group: orders

def group_orders():
    """The tile table from the theta kernel alone, at 1000 digits through order 64.  Xi(t)/Xi(0) = sum_k (-1)^k e_k t^(2k)
    with e_k the k-th elementary symmetric function of gamma_j^-2 (footing: every gamma_j real), so Newton's identities
    give the power sums and the moments with no zero located.  Controls, each against an independent route: p_1 from
    xi''(1/2) / (2 xi(1/2)); p_2 inside the bracket the located zeros give it; gamma_1 read off as (p_(K-1)/p_K)^(1/2)."""
    q = Lines()
    t0 = time.time()
    dps, nmax = 1000, 64
    m, p, h, nodes = zeta_moments(nmax, dps)
    kmax = len(m) - 1
    print(f"dps={dps} nmax={nmax} trapezoid h={mp.nstr(h, 6)} nodes={nodes} time={time.time() - t0:.1f}s")
    with mp.workdps(40):
        p1 = mp.diff(xi, mp.mpf(1) / 2, 2) / (2 * xi(mp.mpf(1) / 2))
        gam = [mp.im(mp.zetazero(j)) for j in range(1, 31)]
        lo2 = mp.fsum(g ** -4 for g in gam); hi2 = lo2 + gam[-1] ** -2 * (p1 - mp.fsum(g ** -2 for g in gam))
    g1 = (p[kmax - 1] / p[kmax]) ** mp.mpf("0.5")
    q.ok("control p_1", abs(p[1] - p1) < mp.mpf("1e-15"), f"sum gamma^-2 = {mp.nstr(p[1], 16)} from the kernel; {mp.nstr(p1, 16)} from xi''/2xi at 1/2")
    q.ok("control p_2", lo2 < p[2] <= hi2, f"sum gamma^-4 = {mp.nstr(p[2], 12)} lies in the bracket of {len(gam)} located zeros ({mp.nstr(lo2, 12)}, {mp.nstr(hi2, 12)}]")
    q.ok("control gamma_1", abs(g1 - gam[0]) < mp.mpf("1e-12"), f"gamma_1 from p_(K-1)/p_K = {mp.nstr(g1, 20)}; the first located zero is {mp.nstr(gam[0], 20)}")
    rows = [None, EMPTY, ((2,), ()), ((), (2,)), ((), (2, 3)), ((), (2, 3, 5)), ((2, 3), ()), ((2, 3, 5), ()), ((2,), (3,)),
            ((2,), (3, 5)), ((3, 5), (2,)), ((2, 3, 5, 7), ())] + [("single", k) for k in range(2, 8)]
    for tile in rows:
        cells, good = [], True
        for s in (0, 1):
            N, piv = tile_order(m, tile, s, nmax)
            want = None if tile is None else expected(tile, s, nmax)
            good = good and N == want
            cells.append(f"s={s}: " + (f"positive through N={nmax}" if N is None else f"N={N}") + f" (pivot {mp.nstr(piv[-1], 4)})")
        q.ok(name(tile), good, " | ".join(cells) + ("" if tile is None else f"; table {ORDERS[tile][0]}/{ORDERS[tile][1]}"))
    print(f"total time {time.time() - t0:.1f}s")
    return q.res


# ----------------------------------------------------------------------------------------------- group: steps

def group_steps():
    """The same orders at 320 digits through order 40 with a fixed trapezoid step, then again with a second step: every
    order is reproduced and the two sets of moments agree far below the smallest failing pivot.  A computation at stated
    precision, not an enclosure (group enclosed is the enclosure).  Beside each order: K, the number of ordinates below
    m_min gamma_1, and the order less 2K.  A scaling order ~ 2K + O(1) is suggested by these rows and is not asserted:
    the difference is printed.  The first missing integer m_min is read
    on the tile, not on its primes: the square-free tile on {2, 3, 5} still lacks 4 = 2^2, so its m_min is 4 and its
    orders are those of the square-free tile on {2, 3}; the full Euler tile on {2, 3, 5} has m_min = 7."""
    q = Lines()
    dps, nmax = 320, 40
    route = lambda step: zeta_moments(nmax, dps, step=step, top="6.0", limit=800)[0]
    steps = ("0.0065", "0.005")
    m, m2 = route(steps[0]), route(steps[1])
    native = [tile_order(m, None, s, nmax) for s in (0, 1)]
    q.ok("native", all(N is None for N, _ in native), f"zeta itself: both columns positive through N = {nmax} (last pivots {', '.join(mp.nstr(piv[-1], 3) for _, piv in native)})")
    tiles = [EMPTY, ((), (2,)), ((2,), ()), ((), (2, 3)), ((2, 3), ()), ((), (2, 3, 5)), ((2, 3, 5), ())]
    void = {EMPTY: 2, ((), (2,)): 3, ((2,), ()): 3, ((), (2, 3)): 4, ((2, 3), ()): 5, ((), (2, 3, 5)): 4, ((2, 3, 5), ()): 7}
    with mp.workdps(30):
        gam = [mp.im(mp.zetazero(j)) for j in range(1, 40)]
    smallest = None; same = True
    for tile in tiles:
        K = sum(1 for g in gam if g < void[tile] * gam[0])
        cells, good = [], True
        for s in (0, 1):
            N, piv = tile_order(m, tile, s, nmax)
            N2 = tile_order(m2, tile, s, nmax)[0]
            good = good and N == expected(tile, s, nmax); same = same and N == N2
            if N is not None:
                smallest = abs(piv[-1]) if smallest is None else min(smallest, abs(piv[-1]))
            cells.append(f"s={s}: N_jump = {N} (pivot {mp.nstr(piv[-1], 4)}" + (f"; N - 2K = {N - 2 * K})" if N is not None else ")"))
        q.ok(name(tile), good, f"m_min = {void[tile]}, K = {K}: " + "; ".join(cells))
    worst = max(abs(a - b) / abs(a) for a, b in zip(m[1:], m2[1:]))
    q.ok("quadrature", same and worst < mp.mpf(10) ** -200, f"steps {steps[0]} and {steps[1]}: every order reproduced; largest relative moment difference {mp.nstr(worst, 3)}; smallest failing pivot {mp.nstr(smallest, 3)}")
    return q.res


# ----------------------------------------------------------------------------------------------- group: enclosed

def group_enclosed(deep=False):
    """The tile table ENCLOSED: interval arithmetic from the theta kernel to the sign of every pivot.  What groups orders,
    steps and ratio compute at stated precision is here enclosed: every number is an interval that provably contains
    the true value.

      1. Moments of the kernel.  K(t) = sum_n (4 pi^2 n^4 e^(4.5t) - 6 pi n^2 e^(2.5t)) exp(-pi n^2 e^(2t)) is even and
         analytic in |Im t| < pi/4.  E_k = integral_0^inf K(t) t^(2k) dt is enclosed by the trapezoid sum with three error
         terms, each bounded explicitly and added to the interval:
           (a) the theta series cut at n_0: the remainder is at most 1.001 times the first omitted term (ratio < 16 e^(-5 pi));
           (b) the sum cut at T: beyond it the terms decay faster than a geometric series, bounded in closed form;
           (c) the rule itself: for f analytic in the strip |Im t| <= d with integral |f(x + ib)| dx <= M on every line,
               |h sum_Z f(jh) - integral f| <= 2M / (e^(2 pi d / h) - 1) (the classical bound for the trapezoid rule), and M
           is bounded from |K(x + ib)| <= A e^(4.5x) exp(-pi cos(2d) e^(2x)) for x >= 0 (evenness gives x < 0),
           e^(2x) >= 1 + 2x + 2x^2, and Gaussian moments.
      2. Newton's identities turn E_k / ((2k)! E_0) into the power sums.
      3. zeta(2n) = |B_2n| (2 pi)^(2n) / (2 (2n)!) exactly (Bernoulli numbers as fractions); the multipliers follow.
      4. Each tile's Hankel tower is eliminated in intervals.  A pivot interval strictly above 0 is a positive pivot;
         strictly below 0, a negative one.  So "positive through N - 1, negative at N" is proved, not observed, whatever
         the zeros are.  A pivot interval containing 0 is reported as undecided and fails the run.

    It rests on the three error bounds and on mpmath's interval arithmetic (outward rounding of +, -, *, /, exp, cos,
    sqrt, pi), and on nothing else: no zero is located, no carrier is assumed, no number is compared with a tolerance.
    Controls: the native tower (zeta itself) must be enclosed positive through the same order; p_1 must agree with
    xi''(1/2) / (2 xi(1/2)) evaluated independently; a twin with the multiplier of another tile must give another order.  Default: order 40 at 700 digits.  deep: order 68 at 1600 digits."""
    q = Lines()
    t0 = time.time()
    dps, hinv, nmax = (1600, 1300, 68) if deep else (700, 600, 40)
    iv.dps = dps; mp.mp.dps = dps
    strip = iv.mpf("0.6")                    # half-width of the strip used in the trapezoid bound (pi / 4 = 0.785...)
    t_cut = 5
    req = 2 * nmax + 3
    lo = lambda z: mp.make_mpf(z._mpi_[0])
    hi = lambda z: mp.make_mpf(z._mpi_[1])
    pm = lambda e: iv.mpf([-e.b, e.b])       # the interval [-e, e] for a nonnegative bound e

    h = iv.mpf(1) / hinv
    pi = iv.pi
    E = [iv.mpf(0)] * (req + 1)
    worst_series = mp.mpf(0)
    for j in range(t_cut * hinv + 1):
        t = j * h
        e2 = iv.exp(2 * t); e25 = iv.exp(iv.mpf("2.5") * t); e45 = iv.exp(iv.mpf("4.5") * t)
        qq = iv.exp(-pi * e2)                                  # exp(-pi n^2 e^(2t)) = qq^(n^2)
        s = iv.mpf(0); n = 1; qn2 = qq; up = qq * qq * qq       # qq^(n^2), and qq^(2n+1) to reach the next square
        q2 = qq * qq
        while True:
            term_abs = 2 * cell_weight(n, -e25, e45, pi) * qn2
            if term_abs.b < mp.mpf(10) ** -(dps + 40) and n > 1:
                s += pm(term_abs * iv.mpf("1.001"))            # (a): the whole remainder from this term on
                worst_series = max(worst_series, hi(term_abs))
                break
            s += 2 * cell_weight(n, e25, e45, pi) * qn2
            qn2 = qn2 * up; up = up * q2; n += 1
        term = s * (h / 2 if j == 0 else h); t2 = t * t
        if j == 0:
            E[0] += term
        else:
            for k in range(req + 1):
                E[k] += term
                term = term * t2
    # (b) beyond T: |f(x)| <= A1 e^(4.5x) exp(-pi e^(2x)) x^(2k), e^(2x) >= e^(2T)(1 + 2(x - T)), x^(2k) <= T^(2k) e^(2k(x-T)/T)
    T = iv.mpf(t_cut)
    r1 = iv.exp(-pi)
    A1 = 4 * pi ** 2 * (1 + 11 * r1 + 11 * r1 ** 2 + r1 ** 3) / (1 - r1) ** 5 + 6 * pi * (1 + r1) / (1 - r1) ** 3
    # (c) the rule: constants of the strip bound
    c = iv.cos(2 * strip)
    r0 = iv.exp(-pi * c)
    A = 4 * pi ** 2 * (1 + 11 * r0 + 11 * r0 ** 2 + r0 ** 3) / (1 - r0) ** 5 + 6 * pi * (1 + r0) / (1 - r0) ** 3
    a = 2 * pi * c; beta = iv.mpf("4.5") - a; x0 = beta / (2 * a)
    front = 2 * A * iv.exp(-pi * c + beta * beta / (4 * a))
    s_ = 2 * x0 * x0 + strip * strip
    rule = iv.exp(2 * pi * strip * hinv) - 1
    worst_rule = worst_tail = mp.mpf(0)
    for k in range(req + 1):
        half = Fraction(int(mp.factorial(2 * k)), 4 ** k * int(mp.factorial(k)))              # Gamma(k + 1/2) / sqrt(pi)
        gam_half = iv.sqrt(pi) * iv.mpf(half.numerator) / half.denominator
        if k == 0:
            M = front * iv.sqrt(pi / a)
        else:
            M = front * iv.mpf(2) ** (k - 1) * (iv.mpf(2) ** k * gam_half / (a ** k * iv.sqrt(a)) + s_ ** k * iv.sqrt(pi / a))
        e_rule = M / rule                                      # half-line share of 2M / (e^(2 pi d / h) - 1)
        lam = 2 * pi * iv.exp(2 * T) - iv.mpf("4.5") - iv.mpf(2 * k) / T
        e_tail = h * A1 * iv.exp(iv.mpf("4.5") * T - pi * iv.exp(2 * T)) * T ** (2 * k) / (iv.exp(lam * h) - 1)
        E[k] += pm(e_rule) + pm(e_tail)
        worst_rule = max(worst_rule, hi(e_rule / abs(E[k]))); worst_tail = max(worst_tail, hi(e_tail / abs(E[k])))
    co = [E[o] / (iv.mpf(int(mp.factorial(2 * o))) * E[0]) for o in range(req + 1)]
    p = []                                                     # p[o] = sum gamma^(-2(o+1)), Newton's identities in intervals
    for o in range(req):
        prior = iv.mpf(0)
        for i in range(o):
            prior += (-1) ** i * p[i] * co[o - i]
        p.append((-1) ** o * ((o + 1) * co[o + 1] - prior))
    relw = max((hi(v) - lo(v)) / lo(v) for v in p)
    print(f"{dps} digits, step 1/{hinv}, strip half-width {mp.nstr(hi(strip), 3)}: error terms relative to the moment -- series cut {mp.nstr(worst_series, 3)} (absolute), "
          f"rule {mp.nstr(worst_rule, 3)}, tail {mp.nstr(worst_tail, 3)}; widest power sum {mp.nstr(relw, 3)} (relative)   [{time.time() - t0:.0f} s]")
    # Evaluate the independent numerical control more precisely than the interval endpoints.
    with mp.workdps(dps + 60):
        p1 = mp.diff(xi, mp.mpf(1) / 2, 2) / (2 * xi(mp.mpf(1) / 2))
        inside = lo(p[0]) <= p1 <= hi(p[0])
    q.ok("Z0", inside and relw < mp.mpf(10) ** -(dps // 2),
         f"p_1 = sum gamma^-2 enclosed as {mp.nstr(lo(p[0]), 25)}... (width {mp.nstr(hi(p[0]) - lo(p[0]), 3)}); xi''(1/2)/2xi(1/2) = {mp.nstr(p1, 25)}")

    def zeta_enclosed(n):                                      # zeta(2n) enclosed: |B_2n| (2 pi)^(2n) / (2 (2n)!)
        num, den = mp.bernfrac(2 * n)
        return iv.mpf(abs(int(num))) * (2 * iv.pi) ** (2 * n) / (iv.mpf(int(den)) * 2 * iv.mpf(int(mp.factorial(2 * n))))
    zt = [None] + [zeta_enclosed(n) for n in range(1, req + 1)]
    m = [None] + [(4 * iv.pi ** 2) ** n * p[n - 1] for n in range(1, req + 1)]

    def order(tile, s):
        """(first order with a pivot strictly below 0 or None, order at which a pivot interval contained 0 or None,
        relative width of the last pivot read)."""
        seq = [m[n + 1 + s] * multiplier(tile, n + 1 + s, iv, lambda k: zt[k]) for n in range(2 * nmax - 1)]
        Mx = [[seq[r + c_] for c_ in range(nmax)] for r in range(nmax)]
        for k in range(nmax):
            piv = Mx[k][k]
            scale = max(abs(lo(piv)), abs(hi(piv)))
            if scale == 0:  # An exact zero has no relative scale and cannot be a positive pivot.
                return None, k + 1, mp.nan
            width = (hi(piv) - lo(piv)) / scale
            if piv.b < 0:
                return k + 1, None, width
            if not piv.a > 0:
                return None, k + 1, width
            row = Mx[k]
            for i in range(k + 1, nmax):
                f = row[i] / piv
                ri = Mx[i]
                for j in range(i, nmax):
                    ri[j] = ri[j] - f * row[j]
        return None, None, width
    nat = [order(None, s) for s in (0, 1)]
    q.ok("Z1", all(r[0] is None and r[1] is None for r in nat),
         f"the native towers (zeta itself) are enclosed positive through order {nmax} in both columns (last pivot's relative width {mp.nstr(max(r[2] for r in nat), 3)})")
    table = [EMPTY, ((2,), ()), ((), (2,)), ((), (2, 3)), ((), (2, 3, 5)), ((3, 5), (2,)), ((2,), (3,)), ((2, 3), ()),
             ((2,), (3, 5)), ((2, 3, 5), ()), ((2, 3, 5, 7), ())]
    if deep:
        table.insert(8, ("single", 6))
    got = {}
    for tile in table:
        cells, good = [], True
        for s in (0, 1):
            neg, undec, width = order(tile, s)
            got[(tile, s)] = neg
            want = expected(tile, s, nmax)
            fine = undec is None and neg == want
            good = good and fine
            cells.append(f"column {s}: " + (f"positive through {nmax}" if neg is None and undec is None else
                                              f"UNDECIDED at {undec}" if undec is not None else f"positive through {neg - 1}, negative at {neg}")
                         + f" (width {mp.nstr(width, 2)})" + ("" if fine else f"  <-- the table has {ORDERS[tile][s]}"))
        q.ok(name(tile), good, "; ".join(cells))
    q.ok("Z2", got[(((), (2, 3)), 0)] != got[(((), (2,)), 0)],
         "twin: the multiplier of another tile gives another order (the enclosure reads the tile, not the method)")
    print(f"every PASS above is an enclosure, not a measurement   [{time.time() - t0:.0f} s]")
    return q.res


# ----------------------------------------------------------------------------------------------- group: bound

def group_bound():
    """Theorem 4: the two-parameter family of test polynomials and the shifted [b, a_r] Chebyshev form, at 50 digits.

        P_(K,r,l,M)(X) = X^l T_M(2X/a_r - 1) prod_(i<=K+r) (X - X_i),   a_r = max(X_(K+r+1), X_1/k_+^2) < Y_- = X_1/m^2,

    with k_+ = m(m+1).  Its quadratic form on the tile tower is negative once

        2 Y^(1+2l) prod_(i<=K+r)(Y - X_i)^2 T_M(2Y/a_r - 1)^2
            >  sum_(j>K+r) 2 X_j^(1+2l) prod_(i<=K+r)(X_j - X_i)^2                                  (k = 1, listed zeros)
             + (sum_(j>100) 2X_j) X_100^(2l) prod_(i<=K+r) X_i^2                                    (k = 1, the rest)
             + (sum_j 2X_j) X_1^(2l) prod_(i<=K+r) max(X_i, X_1/k_+^2)^2 / ((1+4l)(k_+-1)^(1+4l))   (k >= k_+)

    on the native positive carrier.  The degree bound is N_jump <= K + r + l + M_* + 1.  The baseline r = l = 0 is
    Theorem 4 as first stated (the twin: verify_all.py B12).  The secondary bound uses max(X_i, x) because
    (X_i - x)^2 <= X_i^2 fails once x > 2 X_i; T4-secondary runs the form with X_i alone beside it, reports the rows
    at which that form is not a bound, and requires the same degree at every row.  Twins: one order fewer is not
    certified at any row; with the k = 1 tail dropped the inequality would certify K + 1, below the observed order.  sum_j 1/gamma_j^2 is read from (log xi)''(1/2), on the
    positive carrier.  A computation at stated precision with the margin printed, not an interval enclosure."""
    q = Lines()
    mp.mp.dps = 50
    count = 100
    gam, X, TOT, REM = scene(count)

    setting = lambda m, r: t4_setting(gam, X, m, r)
    certify = lambda m, r, l: t4_certify(gam, X, TOT, REM, m, r, l)
    base = dict(T4_BASELINE)
    got = {m: certify(m, 0, 0)[1] for m in base}
    q.ok("T4-base", got == base, f"r=l=0 returns {got} (the 2,3,4,5,7 entries are verify_all.py B12's)")
    far = 11
    base[far] = certify(far, 0, 0)[1]
    ROWS = [(2, 0, 1, 9), (3, 1, 1, 19), (4, 2, 2, 31), (5, 1, 6, 39), (6, 3, 8, 54), (7, 4, 11, 66), (far, 1, 49, 134)]
    below = []
    for m, r, l, want in ROWS:
        K, N, M, margin, u = certify(m, r, l)
        obs = observed(m)
        q.ok(f"T4-m{m}", N == want and obs <= N and margin > 1, f"m_min={m}: K={K}, r={r}, l={l}, M*={M}, N_jump <= {N} (observed {obs}); "
             f"margin {mp.nstr(margin, 4)}; baseline {base[m]}")
        below.append(margin * (mp.chebyt(M - 1, u) / mp.chebyt(M, u)) ** 2)
    crossed = [m for m, r, l, _ in ROWS if any(setting(m, r)[4] > 2 * X[i] for i in range(setting(m, r)[3]))]
    same = all(t4_certify(gam, X, TOT, REM, m, r, l, naive=True)[1] == want for m, r, l, want in ROWS)
    q.ok("T4-secondary", same, "the form with X_i alone in the secondary term returns the same degree as the form with max(X_i, X_1/k_+^2) at every row; "
         f"rows at which X_i alone is not a bound (X_1/k_+^2 > 2 X_i for some i <= K + r): {crossed if crossed else 'none'}")
    q.ok("T4-twin-a", all(b <= 1 for b in below), "one order fewer fails the inequality at every row (margins " + ", ".join(mp.nstr(b, 3) for b in below) + ")")

    def no_tail(m):
        kp, Y, K, n, xs, a = setting(m, 0)
        lhs = 2 * Y * mp.fprod((Y - X[i]) ** 2 for i in range(K)); M = 0
        while lhs * mp.chebyt(M, 2 * Y / X[K] - 1) ** 2 <= 0:
            M += 1
        return K + M + 1
    at = 7
    q.ok("T4-twin-b", no_tail(at) < observed(at), f"without the k=1 tail the bound at m={at} would read {no_tail(at)} < observed {observed(at)}: the tail term is load-bearing")

    # shifted interval [b, a_r]: the exact quadratic cap (l^2 - M^2) x^2 - l^2 (a+b) x + l^2 a b = 0 bounds
    # x^l |T_M((2x - a - b)/(a - b))| on [0, b]
    def cap(l, M, a, b):
        if l == 0:
            return abs(mp.chebyt(M, -(a + b) / (a - b)))
        A = mp.mpf(l * l - M * M); B = -mp.mpf(l * l) * (a + b); C = mp.mpf(l * l) * a * b
        if A == 0:
            cands = [-C / B] if 0 < -C / B < b else []
        else:
            disc = B * B - 4 * A * C
            cands = [] if disc <= 0 else [r for r in ((-B - mp.sqrt(disc)) / (2 * A), (-B + mp.sqrt(disc)) / (2 * A)) if 0 < r < b]
        best = b ** l
        for xs in cands:
            best = max(best, xs ** l * mp.exp(M * mp.acosh(-(2 * xs - a - b) / (a - b))))
        return best

    def shifted(m, r, l, M, b_frac):
        kp, Y, K, n, xs, a = setting(m, r)
        b = a * mp.mpf(b_frac)
        assert 0 < b < a < Y
        T = lambda x: mp.chebyt(M, (2 * x - (a + b)) / (a - b))
        lhs = 2 * Y ** (1 + 2 * l) * mp.fprod((Y - X[i]) ** 2 for i in range(n)) * T(Y) ** 2
        c1 = mp.fsum(2 * X[j] ** (1 + 2 * l) * T(X[j]) ** 2 * mp.fprod((X[j] - X[i]) ** 2 for i in range(n)) for j in range(n, count))
        c0 = cap(l, M, a, b)
        crem = REM * max(X[count - 1] ** l, c0) ** 2 * mp.fprod(X[i] ** 2 for i in range(n))
        csec = TOT * max(xs ** l, c0) ** 2 * mp.fprod(max(X[i], xs) ** 2 for i in range(n)) / mp.mpf(kp - 1)
        return n + l + M + 1, lhs / (c1 + crem + csec)
    SHIFTED = [(2, 0, 1, 3, "0.05", 8), (3, 1, 2, 7, "0.05", 18), (4, 2, 3, 12, "0.05", 30), (5, 1, 6, 13, "0.1", 38),
               (6, 2, 8, 19, "0.1", 53), (7, 4, 12, 18, "0.15", 64), (far, 1, 51, 20, "0.4", 128)]
    fine, shown = True, []
    for m, r, l, M, bf, want in SHIFTED:
        N, mg = shifted(m, r, l, M, bf)
        fine = fine and N == want and observed(m) <= N and mg > 1
        shown.append(f"{m}:{N}")
    q.ok("T4-shifted", fine, "shifted [b, a_r] Chebyshev tightens bounds to " + ", ".join(shown) + f" ({mp.mp.dps} dps)")
    m, r, l, M, bf, _ = SHIFTED[-1]
    mg = shifted(m, r, l, M - 1, bf)[1]
    q.ok("T4-shifted-twin", mg <= 1, f"shifted [b, a_r] twin at m_min={m} with M-1={M - 1} fails inequality (margin {mp.nstr(mg, 4)} <= 1)")
    return q.res


# ----------------------------------------------------------------------------------------------- group: witness

def group_witness(more_zeros=False):
    """Theorem 4, situational form: a certified failure order from the extremal witness of the whole tile.

    Theorem 4's Chebyshev witness bounds every atom below a cut by one uniform envelope, so its degree is an upper
    estimate (8, 18, 30, 38, 64 where 7, 16, 26, 34, 56 are observed).  Here nothing is treated uniformly that can be
    read in its own place.  The tile's form is the signed measure

        nu_S = sum_k c_S(k) sum_j (2 X_j / k^2) delta_(X_j / k^2),

    every atom carrying its own sign c_S(k) (the generator-parity weights of (5.1)).  The witness is P = X^l Q with Q the
    most negative direction of Q -> integral (X^l Q)^2 d nu_S over the explicit atoms, so Q weighs each explicit atom
    exactly where it sits (the Christoffel kernel of the whole signed scene), and the factor X^l is spent only where
    the reading is blind: near 0, where infinitely many atoms accumulate (the zeros beyond the listed ones, and every
    dilate X_j / k^2 below the last listed atom).  Their total positive mass is bounded exactly and P^2 is bounded
    there by interval arithmetic.  The order is certified when

        lambda_min (explicit atoms)  +  (omitted positive mass) * sup_(0 <= x <= X_NZ) P(x)^2   <  0.

    That inequality makes the tile's Hankel form of that order indefinite.  Omitted negative atoms are dropped (they
    only help).  sum_j 1/gamma_j^2 comes from (log xi)''(1/2) on the positive carrier, as in Theorem 4.  The sup is
    enclosed by interval arithmetic; the eigenvector is computed, not enclosed, but any vector gives a valid
    certificate once the inequality holds for it, so the eigen-solver's accuracy does not enter the proof.  Twin: one
    order lower, the same upper-bound calculation with the plain kernel does not certify negativity. The explicit
    part alone can already be negative. The enclosed group checks the sign of the full form independently."""
    q = Lines()
    mp.mp.dps = 60; iv.dps = 60
    count = 200 if more_zeros else 100       # zeros read explicitly
    kmax = 300                               # dilates read explicitly (every k > kmax is bounded: its atoms lie below X_1/kmax^2)
    gam, X, TOT, REM = scene(count)
    W = [2 * x for x in X]
    floor = X[count - 1]                     # below here the reading is blind
    sieve = [True] * (kmax + 1); sieve[0] = sieve[1] = False
    for i in range(2, int(kmax ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = [False] * len(sieve[i * i::i])
    primes = [i for i in range(kmax + 1) if sieve[i]]
    # (m_min, the missing generators of (5.1), l)
    ROWS = [(2, primes, 1), (3, [p for p in primes if p != 2], 3)]
    if more_zeros:                           # with 200 zeros the blind region shrinks enough for Euler(2) * square-free(3)
        ROWS.append((5, [9] + [p for p in primes if p >= 5], 6))

    def coefficients(gens):                  # c_S(k) for prod over generators g of (1 - g^-s) = sum_k c_S(k) k^-s, k <= kmax
        c = {1: 1}
        for g in gens:
            for k, v in list(c.items()):
                if k * g <= kmax:
                    c[k * g] = c.get(k * g, 0) - v
        return {k: v for k, v in c.items() if v}

    def certify(m, gens, N, l):
        """(upper end of lambda_min over the explicit atoms, bound on everything omitted) for the witness X^l Q, deg < N."""
        nq = N - l
        sc = X[0] / m ** 2                   # measure x in units of Y_- so x^(2l) stays of size 1
        h0, A, B = stieltjes(X, [W[j] * (X[j] / sc) ** (2 * l) for j in range(count)], nq)

        def basis(x, ar=mp):
            vals, before = [ar.mpf(1) / ar.sqrt(ar.mpf(h0))], ar.mpf(0)
            for n in range(nq - 1):
                vals, before = vals + [((x - ar.mpf(A[n])) * vals[-1] - ar.mpf(B[n]) * before) / ar.mpf(B[n + 1])], vals[-1]
            return vals
        form = mp.eye(nq)                    # identity (native atoms) plus every dilated atom with its own sign
        omitted = REM                        # native atoms beyond the listed ones, all below the floor
        for k, ck in coefficients(gens).items():
            if k == 1:
                continue
            for j in range(count):
                x, w = X[j] / k ** 2, ck * W[j] / k ** 2
                if x < floor:                # blind region: bounded below, not evaluated
                    omitted += w if ck > 0 else 0
                    continue
                v, ww = basis(x), w * (x / sc) ** (2 * l)
                for a in range(nq):
                    for b in range(a, nq):
                        form[a, b] += ww * v[a] * v[b]
            if ck > 0:
                omitted += REM / k ** 2      # the native tail, dilated by k
        omitted += TOT / kmax                # all k > kmax: mass <= TOT * sum_(k>kmax) 1/k^2
        for a in range(nq):
            for b in range(a):
                form[a, b] = form[b, a]
        Ev, V = mp.eigsy(form)
        i = min(range(nq), key=lambda t: Ev[t])
        vec = [V[r, i] for r in range(nq)]
        num = iv.mpf(0)                      # interval-enclosed Rayleigh quotient: its upper end bounds lambda_min
        for a in range(nq):
            va = iv.mpf(vec[a])
            for b in range(nq):
                num += va * iv.mpf(form[a, b]) * iv.mpf(vec[b])
        lam_upper = mp.mpf((num / sum((iv.mpf(c) ** 2 for c in vec), iv.mpf(0))).b)
        sup = mp.mpf(0); pieces = 100        # sup of Q^2 on [0, floor], enclosed piece by piece
        for t in range(pieces):
            vals = basis(iv.mpf([floor * t / pieces, floor * (t + 1) / pieces]), iv)
            sup = max(sup, mp.mpf(abs(sum((u * iv.mpf(c) for u, c in zip(vals, vec)), iv.mpf(0))).b) ** 2)
        return lam_upper, omitted * sup * (floor / sc) ** (2 * l)
    for m, gens, l in ROWS:
        N = observed(m)
        lam, bound = certify(m, gens, N, l)
        lam0, bound0 = certify(m, gens, N - 1, 0)
        q.ok(f"m_min={m}", lam + bound < 0, f"order {N} certified with l={l}: lambda {mp.nstr(lam, 4)} + omitted {mp.nstr(bound, 3)} < 0 (observed {N})")
        q.ok(f"twin m_min={m}", lam0 + bound0 >= 0,
             f"order {N - 1}, plain witness: quotient {mp.nstr(lam0, 4)}, omitted bound {mp.nstr(bound0, 4)}; "
             f"upper bound {mp.nstr(lam0 + bound0, 4)} (negativity requires a negative upper bound)")
    return q.res


# ----------------------------------------------------------------------------------------------- group: ratio

def group_ratio(deep=False):
    """Theorem 4, joined form: the tile's failure order read as one number, with no remainder.  Two readings of the zeros
    are joined, each supplying what the other cannot:
      * the THETA JET reads the whole measure at once: sigma_n = sum over zeros of gamma^(-2n) from the kernel's moments;
        no zero is located, and the infinite tail of zeros near X = 0 is included exactly.  It gives every moment of
        the native measure and, times the tile's multiplier, of the tile's signed measure;
      * the ZERO LIST reads the scene in place: the first 100 zeros give an orthonormal basis adapted to where the atoms
        sit.  The list only chooses the basis; any basis of polynomials of degree < N gives the same answer.
    The number read is rho_N(tile) = min over real P of degree < N of integral P^2 d nu_tile / integral P^2 d nu_native,
    the least eigenvalue of G_native^(-1/2) G_tile G_native^(-1/2).  The tile's Hankel form of order N has a negative
    direction exactly when rho_N < 0, so the order is the first N with rho_N < 0, and rho_N is of ordinary size (the
    Hankel pivots themselves are as small as they are only because of the monomial basis).
    Each of the following is a check: SANDWICH (every jet power sum bracketed by the zero list with a rigorous tail,
    partial_n < sigma_n < partial_n + gamma_(NZ+1)^(-2(n-1)) (sigma_1 - partial_1): theta quadrature against located zeros);
    MONOTONE (rho_N nonincreasing across the change); BASIS-FREE (a second basis, 60 zeros, agrees); WEYL (with the jet
    recomputed at higher precision and another step, rho_N moves by at most (|dG_tile| + |rho| |dG_native|) /
    lambda_min(G_native), far below |rho_N|; the printed sign margin is |rho| divided by that bound).  LOEWNER:
    rho_N = 1 - (largest eigenvalue of the dilation defect relative to G_native), the collective guard of Theorem
    6(iii), measured; for one removed atom it is 1 - K_N(Y_-).  Checked at every row: rho_N > 0 one order below the
    table's order and rho_N < 0 at it; and the native Gram matrix is positive definite (its Cholesky factor exists),
    the control that the jet moments are sound.  Default: m_min = 2..5 at 320 digits; deep: 6, 7 at 700."""
    q = Lines()
    dps, step, step_b = (700, "0.0032", "0.0027") if deep else (320, "0.0065", "0.0041")
    mp.mp.dps = dps
    count = 100                              # zeros used for the basis only
    voids = [2, 3, 4, 5] + ([6, 7] if deep else [])
    n_max = max(observed(m) for m in voids) + 1          # one order past the change, for the monotonicity check
    need = 2 * n_max + 1

    def jet(step, digits):
        mp.mp.dps = digits
        kmax = need + 1
        p = power_sums(phi_moments(kmax, digits, step=step, top=6, limit=2.4 * dps + 50)[0], kmax)
        mp.mp.dps = dps
        return p[1:need + 1]                 # sigma_1 .. sigma_need
    sig = jet(step, dps)
    gam = [mp.im(mp.zetazero(j)) for j in range(1, count + 1)]
    X = [4 * mp.pi ** 2 / (g * g) for g in gam]
    W = [2 * x for x in X]

    def ratio(m, N, X, W, sig, sig2=None):
        tile = BY_VOID[m]
        scale = X[0] / m ** 2                # measure x in units of Y_-, so numbers stay of size 1
        h0, alphas, norms = stieltjes(X, W, N - 1)
        prev_poly, polys = [mp.mpf(0)], [[1 / mp.sqrt(h0)]]      # coefficient lists in y = x / scale
        for k in range(N - 1):
            cur, new = polys[-1], [mp.mpf(0)] * (len(polys[-1]) + 1)
            for i, c in enumerate(cur):      # (x - alpha) * cur, with x = scale * y
                new[i + 1] += scale * c
                new[i] -= alphas[k] * c
            for i, c in enumerate(prev_poly):
                new[i] -= norms[k] * c
            polys.append([c / norms[k + 1] for c in new])
            prev_poly = cur

        def grams(s):
            native = [2 * (4 * mp.pi ** 2) ** (n + 1) * s[n] / scale ** n for n in range(2 * N - 1)]
            tiled = [multiplier(tile, n + 1) * native[n] for n in range(2 * N - 1)]
            out = []
            for mom in (native, tiled):
                G = mp.matrix(N, N)
                for a in range(N):
                    for b in range(a, N):
                        G[a, b] = G[b, a] = mp.fsum(polys[a][i] * polys[b][j] * mom[i + j] for i in range(len(polys[a])) for j in range(len(polys[b])))
                out.append(G)
            return out
        Gn, Gt = grams(sig)
        L_inv = mp.cholesky(Gn) ** -1        # exists iff the native form is positive definite
        Mx = L_inv * Gt * L_inv.T
        for a in range(N):
            for b in range(a):
                Mx[a, b] = Mx[b, a]
        rho = min(mp.eigsy(Mx, eigvals_only=True))
        if sig2 is None:
            return rho
        Gn2, Gt2 = grams(sig2)
        return rho, (mp.mnorm(Gt2 - Gt, "f") + abs(rho) * mp.mnorm(Gn2 - Gn, "f")) / min(mp.eigsy(Gn, eigvals_only=True))
    partial = mp.fsum(1 / g ** 2 for g in gam)
    q.ok("control", partial < sig[0] < partial + mp.mpf("0.004"), f"jet sigma_1 = {mp.nstr(sig[0], 12)} against {mp.nstr(partial, 8)} from {count} zeros")
    tail1 = sig[0] - partial
    worst = mp.mpf(0); sand = True; upto = 20
    for n in range(1, upto + 1):
        part = mp.fsum(g ** (-2 * n) for g in gam)
        upper = part + gam[-1] ** (-2 * (n - 1)) * tail1
        sand = sand and part < sig[n - 1] <= upper
        worst = max(worst, (upper - part) / part)
        narrow = (upper - part) / part
    q.ok("sandwich", sand, f"sigma_1..sigma_{upto} from the jet lie inside the zero-list bracket (relative width at most {mp.nstr(worst, 3)}, down to {mp.nstr(narrow, 3)} at n = {upto})")
    sig_b = jet(step_b, dps + 60)            # a second, independent jet for the Weyl bound
    second = 60
    for m in voids:
        obs = observed(m)
        below = ratio(m, obs - 1, X, W, sig)
        at, weyl = ratio(m, obs, X, W, sig, sig_b)
        after = ratio(m, obs + 1, X, W, sig) if obs + 1 <= n_max else at
        other = ratio(m, obs, X[:second], W[:second], sig)
        q.ok(f"m_min={m}", below > 0 > at, f"rho_{obs - 1} = {mp.nstr(below, 5)} > 0 > rho_{obs} = {mp.nstr(at, 5)}  -- N_jump = {obs}, read with no remainder")
        q.ok(f"  structure m_min={m}", below >= at >= after and abs(other - at) < mp.mpf(10) ** -20 and weyl * 10 ** 6 < abs(at),
             f"nonincreasing across the change ({mp.nstr(below, 3)}, {mp.nstr(at, 3)}, {mp.nstr(after, 3)}); second basis agrees to {mp.nstr(abs(other - at), 2)}; "
             f"Weyl bound {mp.nstr(weyl, 2)}, sign margin {mp.nstr(abs(at) / weyl, 2)}")
    return q.res


# ----------------------------------------------------------------------------------------------- group: columns

# section 5.5's rows, "First failing order by column"
COLUMN_TABLE = {
    "-1.5": [25, 25, 24, 24, 24, 23, 23, 22, 22, 21, 21, 21, 20, 20, 20, 20, 19, 19, 19, 19, 18],
    "-2": [19, 19, 18, 18, 17, 17, 17, 16, 16, 16, 15, 15, 15, 14, 14, 14, 14, 13, 13, 13, 13],
    "-3": [18, 17, 17, 16, 16, 16, 15, 15, 14, 14, 14, 13, 13, 13, 13, 12, 12, 12, 12, 12, 12],
    "-4": [11, 10, 10, 9, 9, 9, 8, 8, 8, 7, 7, 7, 7, 6, 6, 6, 6, 6, 6, 6, 6],
    "-6": [9, 8, 8, 7, 7, 7, 6, 6, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5],
    "-8": [8, 8, 7, 7, 7, 6, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5],
    "-12": [8, 8, 7, 7, 6, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 4, 4, 4, 4],
}
COLUMN_DEEP = {"0": [None] * 7, "-0.5": [63, 62, 62, 61, 61, 60, 60], "-1": [51, 50, 50, 49, 49, 48, 48],
               "-1.25": [45, 44, 44, 43, 43, 42, 42]}


def group_columns(depth=""):
    """First failing order of the shifted Hankel towers of F_tau, by column.
        F_tau(x) = 2 * integral_0^inf exp(tau u^2) Phi(u) cos(x u) du        (x = 2 gamma at tau = 0)
    From the theta kernel alone: the even moments of exp(tau u^2) Phi give the Taylor coefficients of F_tau in x^2;
    Newton's identities turn them into the power sums p_m = sum over zeros of gamma^(-2m); column s is the tower
    H_n^(s) = (p_(s+i+j+1)).  All towers are positive at every order exactly when every zero of F_tau is real.
    A computation at stated precision, not an enclosure.  What holds each printed order:
      (a) a second quadrature step (4/5 of the first) must reproduce every order, and the two moment lists must agree
          far below the smallest failing pivot (the pivot is read relative to its column's first pivot);
      (b) the control row tau = 0 must show no failure through the order read;
      (b') where no column fails through the order read, the last pivot must stand twenty digits above the agreement of
          the two moment lists (the floor of the run);
      (c) a twin that must fail to fail: with the heat factor reversed (tau = +1, which only moves zeros toward the axis)
          no column may fail.
    Default: rows tau = -2 .. -12, columns 0..20, 400 digits.  mid: adds tau = -1.5 at 800 digits.  deep: tau = 0, -0.5,
    -1, -1.25, columns 0..6, through order 72, 1600 digits.  deepest: columns 0, 1 through order 105, 2600 digits."""
    q = Lines()
    dps, taus, cols, N, expect, label = {
        "deepest": (2600, ["0", "-0.125", "-0.25", "-0.375", "-0.5"], [0, 1], 105, {"-0.5": COLUMN_DEEP["-0.5"][:2]}, "two columns through order 105"),
        "deep": (1600, ["0", "-0.5", "-1", "-1.25"], list(range(7)), 72, COLUMN_DEEP, "the rows nearer the origin"),
        "mid": (800, ["0", "-1.5", "-2"], list(range(21)), 30, COLUMN_TABLE, "the row tau = -1.5"),
        "": (400, ["0", "-2", "-3", "-4", "-6", "-8", "-12"], list(range(21)), 24, COLUMN_TABLE, "the rows tau = -2 .. -12"),
    }[depth]
    mp.mp.dps = dps
    t0 = time.time()
    h1 = mp.mpf("4.4") / (dps * mp.log(10)); h2 = h1 * 4 / 5
    kmax = 2 * N + max(cols) + 3
    cut = dps * mp.log(10) + 40
    rules = [phi_values(dps, step=h, top=6, limit=cut)[1] for h in (h1, h2)]
    sums = lambda nodes, tau: power_sums(even_moments(nodes, kmax, heat=mp.mpf(tau) / 4), kmax)     # exp(tau u^2), u = t / 2
    print(f"{label}: {dps} digits, quadrature steps {mp.nstr(h1, 4)} and {mp.nstr(h2, 4)}, orders through {N}, columns {cols[0]}..{cols[-1]}")
    for tau in taus:
        p1, p2 = sums(rules[0], tau), sums(rules[1], tau)
        agree = max(abs(a - b) / abs(a) for a, b in zip(p1[1:], p2[1:]))
        row, row2, smallest, last = [], [], None, None
        for s in cols:
            n, piv = jump(p1, s, N); n2 = jump(p2, s, N)[0]
            row.append(n); row2.append(n2)
            rel = abs(piv[-1] / piv[0])
            if n is not None:
                smallest = rel if smallest is None else min(smallest, rel)
            else:                                   # no failure through N: the last pivot must stand far above the floor
                last = rel if last is None else min(last, rel)
        held = row == row2 and all(v is None or agree < v * mp.mpf(10) ** -20 for v in (smallest, last))
        want = expect.get(tau)
        match = want is None or row == want[:len(row)]
        print(f"  tau = {tau:>6}: " + " ".join("-" if n is None else str(n) for n in row))
        q.ok(f"tau = {tau}", held and match, f"both steps give this row: {row == row2}; moments agree to {mp.nstr(agree, 3)}"
             f"{'' if smallest is None else ', smallest failing pivot (relative) ' + mp.nstr(smallest, 3)}"
             f"{'' if last is None else ', least pivot at order ' + str(N) + ' (relative) ' + mp.nstr(last, 3)}"
             f"{'' if want is None else '; the row printed in section 5: ' + str(match)}")
    low = min(N, 24); pt = sums(rules[0], "1")
    q.ok("twin", all(jump(pt, s, low)[0] is None for s in cols[:3]), f"at tau = +1 no column fails through order {low}")
    print(f"   ({time.time() - t0:.0f} s)")
    return q.res


def group_progression():
    """Lemma A.0 (sections 5.1 & 6C), measured at N = 400: block mean of zeta and Dirichlet L(s, chi) along a
    vertical progression tends to the resonant sum L with |L| >= 2 - sqrt 2.  Failing twin: the non-resonant limit 1
    misses on resonant progressions.  A measurement at 20 digits, not a proof."""
    q = Lines()
    mp.mp.dps = 20
    g1 = mp.im(mp.zetazero(1))
    N = 400
    half = mp.mpf(1) / 2
    cases = [
        ("Theorem A progression, Q = 2", 2 * g1, g1, mp.mpf(1)),
        ("resonant, m0 = 2, beta = 1", 2 * mp.pi / mp.log(2), mp.mpf(1), 1 / (1 - mp.power(2, -half - 1j))),
        ("resonant, m0 = 3, beta = 2", 2 * mp.pi / mp.log(3), mp.mpf(2), 1 / (1 - mp.power(3, -half - 2j))),
    ]
    for label, al, be, L in cases:
        A = mp.fsum(mp.zeta(half + 1j * (al * n + be)) for n in range(N, 2 * N)) / N
        good = abs(A - L) < mp.mpf("0.1") and abs(L) >= 2 - mp.sqrt(2) and abs(A) > half
        q.ok(label, good, f"A_{N} = {mp.nstr(A, 5)}, L = {mp.nstr(L, 5)}, |A - L| = {mp.nstr(abs(A - L), 9)}")
        if L != 1:
            twin = abs(A - 1) > mp.mpf("0.3")
            q.ok(f"twin ({label})", twin, f"the non-resonant limit 1 is off by {mp.nstr(abs(A - 1), 3)}")
    chi_cases = [
        ("chi_-4, generic progression", [0, 1, 0, -1], mp.mpf(7), mp.mpf(1), None),
        ("chi_-3, resonant at 2", [0, 1, -1], 2 * mp.pi / mp.log(2), mp.mpf(1), 2),
        ("complex character mod 5, resonant at 3", [0, 1, 1j, -1j, -1], 2 * mp.pi / mp.log(3), mp.mpf(2), 3),
        ("chi_-4, resonant at the ramified prime 2", [0, 1, 0, -1], 2 * mp.pi / mp.log(2), mp.mpf(1), 2),
        ("chi_-3, resonant at 2, beta = 0 (the bound attained)", [0, 1, -1], 2 * mp.pi / mp.log(2), mp.mpf(0), 2),
    ]
    for label, chi, al, be, m0 in chi_cases:
        A = mp.fsum(mp.dirichlet(half + 1j * (al * n + be), chi) for n in range(N, 2 * N)) / N
        L = 1 if m0 is None else 1 / (1 - chi[m0 % len(chi)] * mp.power(m0, -half - 1j * be))
        good = abs(A - L) < mp.mpf("0.1") and abs(L) >= 2 - mp.sqrt(2) - mp.mpf(10) ** -18
        if "bound attained" in label:
            good = good and abs(abs(L) - (2 - mp.sqrt(2))) < mp.mpf(10) ** -18
        q.ok(f"L(s, chi), {label}", good, f"A_{N} = {mp.nstr(A, 5)}, limit {mp.nstr(L, 5)}, |A - L| = {mp.nstr(abs(A - L), 9)}")
    return q.res


GROUPS = {"orders": group_orders, "steps": group_steps, "enclosed": group_enclosed, "bound": group_bound,
          "witness": group_witness, "ratio": group_ratio, "columns": group_columns, "progression": group_progression}


def main(argv):
    deep = "--all" in argv
    argv = list(argv)
    more = "--zeros" in argv
    if more:
        i = argv.index("--zeros")
        if argv[i + 1:i + 2] != ["200"]:
            print("usage: --zeros 200")
            return 2
        del argv[i:i + 2]
    depths = [a[2:] for a in argv if a in ("--mid", "--deep", "--deepest")]
    names = [a for a in argv if a in GROUPS] or list(GROUPS)
    unknown = [a for a in argv if a not in GROUPS and a not in ("--all", "--mid", "--deep", "--deepest")]
    if unknown or len(depths) > 1:
        print(f"usage: tiles.py [{' | '.join(GROUPS)}] [--all] [--zeros 200] [--mid | --deep | --deepest]   (got: {' '.join(argv)!r})")
        return 2
    t0 = time.time()
    res = []
    for g in names:
        print(f"--- {g}", flush=True)
        res += (GROUPS[g](deep) if g in ("enclosed", "ratio") else GROUPS[g](more) if g == "witness"
                else GROUPS[g](depths[0] if depths else "") if g == "columns" else GROUPS[g]())
    print(f"{sum(res)} of {len(res)} lines pass; time {time.time() - t0:.0f}s")
    return 0 if res and all(res) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
