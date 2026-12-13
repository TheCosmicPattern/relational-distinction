#!/usr/bin/env python3
"""The chain of the whole (section 5.4): one stored chain, sixteen groups of readings of it.

Manuscript: Proposition 5.4.1 and Theorems 5.4.2-5.4.5 (the Stieltjes-Jacobi chain; bond flux; reversals = ordinates
below; the reciprocal flux is the logarithmic derivative of Xi).

Footing of the readings: every ordinate gamma_j real.  Put x_j = 2 pi / gamma_j and

    tau = sum_j (x_j^2 / 2) (delta_{x_j} + delta_{-x_j})          (symmetric under t -> -t).

Its orthonormal polynomials satisfy  t P_n = beta_(n+1) P_(n+1) + beta_n P_(n-1),  beta_n^2 = h_n / h_(n-1), with
h_0, h_1, ... the pivots of the two Hankel towers of the moments m_n = sum_j x_j^(2n) taken alternately (tower 0:
weight X, tower 1: weight X^2, X = t^2).  A probe a is a unit atom removed at height T = 2 pi / a, with K ordinates
below T.  Along the chain

    f_n = a beta_n P_n(a) P_(n-1)(a)      bond flux            f_n + f_(n+1) = a^2 P_n(a)^2     site population
    q_n = sum_(k<=n) f_k                  staircase value      n* = first n with q_n >= 1       the step
    f_n < 0                               a reversal: a sign change of the waveform P_(n-1)(a) -> P_n(a).

The site law holds because sum_(k<n) (-1)^k P_k(a)^2 = K_n(a, -a) = (-1)^(n-1) beta_n P_n(a) P_(n-1)(a) / a
(Christoffel-Darboux at the pair a, -a).  The reading is kept whole, with no two-class label: every bond flux, every
reversal, the step, the order at which the other tower fails, the two tower sizes with their balanced share and
zero-sum residual, and the same step under each index form (order, degree, tower sizes, reversals before, attained
rank = order - reversals).

The chain is stored once, in whole_chain_1300_70.json: h_0 and beta_n^2 (n <= 139) to 700 digits, the first 25
moments, and the Hankel-tower step of each integer probe c = 2..8.  Group rebuild regenerates it from the theta
kernel (no zero is located) and compares every stored digit.

    python3 chain.py               every group (about eight minutes)
    python3 chain.py controls      one group:
        chain        the coefficients; the footing moment from zeta; the chain as a Stieltjes fraction          A, P
        controls     the chain returns the ordinates; the flux sum returns the Hankel value                    B
        probes       the integer probes a = x_1 / c; one step under every index form                           C, G
        sturm        reversals counted against ordinates over a grid; the step against the turning order       D, F
        exceptions   where the two towers do not fail at consecutive orders                                    E
        reciprocal   the reciprocal fluxes sum to -(T/2) Xi'/Xi; Casoratian; determinant; critical points       H
        cutoff       Xi = prefix + tail of the theta sum: the split, its kernel form, the first cell           I, N
        average      the prefix/tail ratio as a positive average in heat time; the tail's positivity           W
        stretches    where the step precedes the last reversal; the exceptional intervals; Gauss weights       K, J
        toeplitz     the size-one Toeplitz reading of the same removed atom                                    L
        weights      one truncation under Gauss weights and under unit weights                                 M
        timing       each transition of the waveform in its slot between two paces of the potential            T
        halves       the sign on the object chain and on the relation chain, exact, on three atom sets
        digits       section 6A: a digit of 1/p as a lift defect; the square-class displacement and h(-p)      O
        hankel       the same staircase q_n by the Hankel route, at the same 308 places; the two routes' steps agree  S
        rebuild      the stored chain regenerated from the theta kernel (--write to write it)

What the groups share is defined once, above them: the loader of the stored chain, the three-term recurrence of both
kinds, the reading (fluxes, staircase, reversals, step), one double-precision pass along the chain, the Sturm
counts, the ordinates, Xi and Xi'/Xi from zeta, and the theta cell in the variable of T.  The exact determinant and
the exact display of a rational are abscissa.py's.  The
moments of the zeta measure come from tiles.py (the theta kernel by the trapezoid rule; Newton's identities).

Needs mpmath.  Each check prints [PASS] or [FAIL]; the exit code is nonzero if any line failed.
"""
import cmath
import json
import math
import os
import sys
import time
from fractions import Fraction as Fr

import mpmath as mp

import tiles
from abscissa import det_exact, shown
from heat_plane import HERE, Lines, cell_weight, stored, theta_cell, xi

if not __debug__:
    raise SystemExit("chain.py: refusing to run under python -O")

CACHE = "whole_chain_1300_70.json"
BUILD_DPS, BUILD_NMAX = 1300, 70
TWO_PI_F = 6.283185307179586
BIG = 2.0 ** 465                         # double-precision rescaling by a power of two: exact, so nothing is rounded by it


# ----------------------------------------------------------------------------------------------- shared: the chain

class Chain:
    """The stored chain read at `digits` significant digits.  Lists are indexed from 1: beta[n], bsq[n] = beta_n^2."""

    def __init__(self, digits):
        data = stored(CACHE)
        mp.mp.dps = digits
        self.h0 = mp.mpf(data["h0"])
        self.bsq = [None] + [mp.mpf(v) for v in data["b"]]
        self.NB = len(self.bsq) - 1
        self.beta = [None] + [mp.sqrt(v) for v in self.bsq[1:]]
        self.P0 = 1 / mp.sqrt(self.h0)
        self.bf = [None] + [float(v) for v in self.beta[1:]]
        self.b2 = [None] + [v * v for v in self.bf[1:]]
        self.P0f = float(self.P0)
        self.moments = data["moments"]
        self.tower_step = {int(c): n for c, n in data["tower_step"].items()}

    def P_seq(self, a, upto, beta=None):
        """P_0(a) .. P_upto(a); `beta` replaces the chain's coefficients (twins and edges perturb one of them)."""
        b = beta or self.beta
        P = [self.P0, a * self.P0 / b[1]]
        for n in range(1, upto):
            P.append((a * P[n] - b[n] * P[n - 1]) / b[n + 1])
        return P

    def Q_seq(self, a, upto, beta=None):
        """Second-kind polynomials: the same recurrence from Q_0 = 0, Q_1 = sqrt(h_0) / beta_1."""
        b = beta or self.beta
        Q = [mp.mpf(0), mp.sqrt(self.h0) / b[1]]
        for n in range(1, upto):
            Q.append((a * Q[n] - b[n] * Q[n - 1]) / b[n + 1])
        return Q

    def reading(self, a, beta=None):
        """(P, fluxes f, staircase q, orders of the reversals, step n*) at probe a, through order NB."""
        b = beta or self.beta
        NB = self.NB
        P = self.P_seq(a, NB, b)
        f = [None] + [a * b[n] * P[n] * P[n - 1] for n in range(1, NB + 1)]
        q = [mp.mpf(0)]
        for n in range(1, NB + 1):
            q.append(q[-1] + f[n])
        rev = [n for n in range(1, NB + 1) if f[n] < 0]
        nstar = next((n for n in range(1, NB + 1) if q[n] >= 1), None)
        return P, f, q, rev, nstar

    def forward(self, a):
        """One double-precision pass through order NB: (n*, whether q_(n*+1) >= 1, f_(n*+1), orders of the reversals).
        The second and third are None when n* is None or n* = NB."""
        bf, NB = self.bf, self.NB
        Pm = self.P0f
        Pn = a * Pm / bf[1]
        q = a * bf[1] * Pn * Pm
        nstar = 1 if q >= 1.0 else None
        nxt = fnx = None
        rev = []
        for n in range(1, NB):
            Pnext = (a * Pn - bf[n] * Pm) / bf[n + 1]
            f = a * bf[n + 1] * Pnext * Pn
            if f < 0:
                rev.append(n + 1)
            if nstar == n:
                nxt, fnx = (q + f >= 1.0), f
            q += f
            if nstar is None and q >= 1.0:
                nstar = n + 1
            Pm, Pn = Pn, Pnext
            if abs(Pn) > BIG:                       # P and the staircase are rescaled together
                Pm /= BIG; Pn /= BIG
                q = 2.0 if nstar is not None else q / BIG / BIG
        return nstar, nxt, fnx, rev

    def count_above(self, a, n):
        """Sign changes of P_0(a) .. P_n(a) = zeros of P_n above a (Sturm), at working precision."""
        P = self.P_seq(a, n)
        cnt, prev = 0, P[0]
        for k in range(1, n + 1):
            if P[k] * prev < 0:
                cnt += 1
            if P[k] != 0:
                prev = P[k]
        return cnt

    def count_above_f(self, a, n):
        """The same count in double precision (normalised start; only signs are read)."""
        bf = self.bf
        Pm, Pn, cnt = 1.0, a / bf[1], 0
        for k in range(1, n):
            Pnext = (a * Pn - bf[k] * Pm) / bf[k + 1]
            if (Pnext > 0) != (Pn > 0):
                cnt += 1
            Pm, Pn = Pn, Pnext
            if abs(Pn) > BIG:
                Pm /= BIG; Pn /= BIG
        return cnt

    def kth_zero(self, n, k, top, iters=190):
        """The k-th zero of P_n from above, by bisection on the Sturm count over (0, top)."""
        lo, hi = mp.mpf(0), top
        for _ in range(iters):
            mid = (lo + hi) / 2
            if self.count_above(mid, n) >= k:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2

    def tail_count(self, a, n, b2=None):
        """Eigenvalues above a of the chain beyond site n (sites n+1 .. NB): transitions of the waveform restarted there."""
        b2 = b2 or self.b2
        if n + 1 > self.NB:
            return 0
        p = a
        cnt = 1 if p < 0 else 0
        for i in range(n + 2, self.NB + 1):
            p = a - b2[i] / p if p != 0 else -1e300
            if p < 0:
                cnt += 1
        return cnt

    def tail_top(self, n, j, b2=None):
        """The j-th largest eigenvalue of the chain beyond site n, by bisection on tail_count over (0, 1)."""
        lo, hi = 0.0, 1.0
        for _ in range(46):
            mid = (lo + hi) / 2
            if self.tail_count(mid, n, b2) >= j:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2


def heights(count):
    """[None, gamma_1, ..., gamma_count] at the working precision."""
    return [None] + [mp.zetazero(j).imag for j in range(1, count + 1)]


def a_of(gam, K, r):
    """Probe in the K-th gap of heights: T = gamma_K + r (gamma_(K+1) - gamma_K); K = 0 is below gamma_1."""
    lo = gam[K] if K >= 1 else mp.mpf(0)
    return 2 * mp.pi / (lo + r * (gam[K + 1] - lo))


def probe_f(low, width, r):
    """The same probe in double precision."""
    return TWO_PI_F / (low + r * width)


def xi_of(T):
    """Xi(T) = xi(1/2 + iT), from zeta."""
    return mp.re(xi(mp.mpf("0.5") + 1j * T))


def xi_logder(T):
    """Xi'(T) / Xi(T), from zeta, zeta' and digamma."""
    s = mp.mpf("0.5") + 1j * T
    v = 1 / s + 1 / (s - 1) - mp.log(mp.pi) / 2 + mp.digamma(s / 2) / 2 + mp.zeta(s, derivative=1) / mp.zeta(s)
    return (1j * v).real


def cell(n, u):
    """The n-th theta cell in the variable of T: Xi(T) = 2 int_0^inf sum_n cell(n, u) cos(Tu) du.
    It is twice heat_plane.py's cell at u / 2 (x = 2T there)."""
    return 2 * theta_cell(n, u / 2)


def transforms(fun, T, umax, rule, der=True):
    """(A, A') for A(T) = 2 int_0^umax fun(u) cos(Tu) du, panels of a quarter period."""
    pts = [mp.mpf(0)]
    step = mp.pi / T / 2 if T > 0 else umax
    while pts[-1] + step < umax:
        pts.append(pts[-1] + step)
    pts.append(umax)
    A = 2 * rule(lambda u: fun(u) * mp.cos(T * u), pts)
    dA = -2 * rule(lambda u: u * fun(u) * mp.sin(T * u), pts) if der else None
    return A, dA


# ----------------------------------------------------------------------------------------------- group: chain

def group_chain():
    """A. The coefficients, and the footing moment by a second route: h_0 = m_1 = sum_j x_j^2 = -2 pi^2 Xi''(0) / Xi(0)
    from zeta, against the m_1 the chain was built from (theta moments).  The full sum of beta_n^2 equals m_1 exactly
    when every zero is simple; in general h_0 - sum beta_n^2 = sum_j (m_j - 1) x_j^2, m_j the multiplicity.  A1b checks
    that exactly on finite atom sets of the same form: with distinct atoms the full chain has sum beta_n^2 = h_0 (Bessel
    with equality); with a double atom the chain is one atom shorter and the difference is that atom's x^2.
    Recorded, not rechecked by this file: a 1300-digit and a 1700-digit build of the chain agreed in all 700 stored
    digits at every n.  Group rebuild regenerates the chain at 1300 digits.
    P. The coefficients are Stieltjes continued-fraction coefficients, beta_k^2 = 4 pi^2 alpha_k, with alpha_k those of
    Phi = F'/F computed from the Taylor jet of Xi at 0; the square of the chain on the even sites is the Jacobi matrix
    of one tower, on the odd sites that of the shifted tower."""
    q = Lines()
    digits = 70
    c = Chain(digits); NB, beta, bsq = c.NB, c.beta, c.bsq
    x1 = 2 * mp.pi / mp.zetazero(1).imag
    print("A. The chain of the whole (beta_n; zero diagonal)")
    print("   n : beta_n            n : beta_n            n : beta_n")
    rows = [n for n in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 19, 20, 39, 40, 59, 60, 79, 80, 99, 100, 119, 120, 137, 138, 139) if n <= NB]
    for i in range(0, len(rows), 3):
        print("   " + "   ".join(f"{n:3d} : {mp.nstr(beta[n], 12):<15s}" for n in rows[i:i + 3]))
    dec = sum(1 for n in range(2, NB + 1) if beta[n] < beta[n - 1])
    ks = [k for k in (5, 20, 35, 50, 65) if 2 * k <= NB]
    print(f"   beta_n < beta_(n-1) at {dec} of {NB - 1} places; beta_(2k)/beta_(2k-1) at k = {', '.join(str(k) for k in ks)}: "
          + ", ".join(mp.nstr(beta[2 * k] / beta[2 * k - 1], 6) for k in ks))
    m1 = mp.mpf(c.moments[0]); sb = mp.fsum(bsq[1:])
    print(f"   sum_(n<={NB}) beta_n^2 = {mp.nstr(sb, 12)}; m_1 = sum_j X_j = {mp.nstr(m1, 12)}")

    def chain_exact(xs):
        """h_0 and beta_n^2 of the even measure with atoms +-x (weight x^2/2 each), exact; stops at a zero pivot."""
        mom = lambda k: sum(x ** (k + 2) for x in xs) if k % 2 == 0 else Fr(0)
        dets = [Fr(1)]
        for n in range(1, 2 * len(xs) + 2):
            d = det_exact([[mom(i + j) for j in range(n)] for i in range(n)])
            if d == 0:
                break
            dets.append(d)
        h = [dets[n + 1] / dets[n] for n in range(len(dets) - 1)]
        return h[0], [h[n] / h[n - 1] for n in range(1, len(h))]
    xs = [Fr(1), Fr(1, 2), Fr(1, 3), Fr(2, 7)]
    h0s, bs = chain_exact(xs)
    xd = [Fr(1, 2), Fr(1, 2), Fr(1, 3), Fr(2, 7)]                 # a double atom
    h0d, bd = chain_exact(xd)
    q.ok("A1b", sum(bs) == h0s and len(bs) == 2 * len(xs) - 1 and h0d - sum(bd) == xd[0] ** 2 and len(bd) == 2 * (len(xs) - 1) - 1,
         f"domain: {len(xs)} distinct atoms (exact) -> full chain of {len(bs)} coefficients with sum beta^2 = h_0 = {h0s} exactly; "
         f"edge: a double atom -> chain of {len(bd)} with h_0 - sum beta^2 = {h0d - sum(bd)} = x_1^2 (the excess sum (m_j - 1) x_j^2); "
         f"the stored chain ({NB} coefficients) is a truncation: m_1 - sum_(n<={NB}) beta_n^2 = {mp.nstr(m1 - sb, 6)} > 0")
    mp.mp.dps = 40
    m1_zeta = -2 * mp.pi ** 2 * mp.diff(xi_of, 0, 2) / xi_of(0)
    mp.mp.dps = digits
    rel = abs(m1 - m1_zeta) / m1
    q.ok("A1", rel < mp.mpf(10) ** -30 and abs(c.h0 / m1 - 1) < mp.mpf(10) ** (5 - digits),
         f"h_0 = m_1 of the chain's moments = {mp.nstr(m1, 15)} equals -2 pi^2 Xi''(0)/Xi(0) = 4 pi^2 sum 1/gamma^2 from zeta (rel. diff {mp.nstr(rel, 3)})")
    q.ok("A1-twin", abs(m1 - (m1_zeta - x1 ** 2)) / m1 > mp.mpf(10) ** 6 * rel,
         f"failing twin rejected - the same sum with gamma_1 left out misses m_1 by {mp.nstr(x1 ** 2 / m1, 4)} (relative)")

    print("P. The chain's coefficients are the Stieltjes continued-fraction coefficients of Phi = F'/F, from the Taylor jet of Xi")
    mp.mp.dps = 80
    tay = mp.taylor(xi_of, mp.mpf(0), 8)                          # Xi(t) = sum tay[k] t^k near 0
    cF = [(-1) ** n * tay[2 * n] / tay[0] for n in range(5)]      # F(x) = sum c_n x^n with F(-t^2) = Xi(t)/Xi(0)
    phi = []
    for n in range(4):                                            # F' = Phi F
        phi.append((n + 1) * cF[n + 1] - mp.fsum(phi[k] * cF[n - k] for k in range(n)))
    mu = [(-1) ** n * phi[n] for n in range(4)]                   # Phi = sum (-1)^n mu_n x^n
    q10, q11, q12 = mu[1] / mu[0], mu[2] / mu[1], mu[3] / mu[2]
    e10, e11 = q11 - q10, q12 - q11
    alpha = [None, q10, e10, q11 * e11 / e10]                     # alpha_1 = q_(1,0), alpha_2 = e_(1,0), alpha_3 = q_(2,0)
    mp.mp.dps = 60
    four = 4 * mp.pi ** 2
    dev = max(abs(four * alpha[k] / bsq[k] - 1) for k in (1, 2, 3))
    q.ok("P1", dev < mp.mpf(10) ** -20 and abs(four * mu[0] / c.h0 - 1) < mp.mpf(10) ** -20,
         f"beta_k^2 = 4 pi^2 alpha_k for k = 1, 2, 3 with alpha from the zeta-side Taylor jet of Xi at 0 (largest relative deviation {mp.nstr(dev, 3)}); "
         f"h_0 = 4 pi^2 mu_0; alpha_1, alpha_2, alpha_3 = {mp.nstr(alpha[1], 8)}, {mp.nstr(alpha[2], 8)}, {mp.nstr(alpha[3], 8)}")
    m = 4; tol = mp.mpf(10) ** -50
    J = mp.zeros(2 * m, 2 * m)
    for k in range(1, 2 * m):
        J[k - 1, k] = J[k, k - 1] = beta[k]
    J2 = J * J
    good = abs(J2[0, 0] - bsq[1]) < tol
    for k in range(1, m):
        good = good and abs(J2[2 * k, 2 * k] - (bsq[2 * k] + bsq[2 * k + 1])) < tol
        good = good and abs(J2[2 * k - 2, 2 * k] ** 2 - bsq[2 * k - 1] * bsq[2 * k]) < tol
    odd_ok = all(abs(J2[2 * k + 1, 2 * k + 1] - (bsq[2 * k + 1] + (bsq[2 * k + 2] if 2 * k + 2 < 2 * m else 0))) < tol for k in range(m))
    q.ok("P2", good and odd_ok and all(abs(J2[i, j]) < tol for i in range(2 * m) for j in range(2 * m) if (i + j) % 2 == 1),
         "the square of the zero-diagonal chain splits over even and odd sites; on the even sites it is the Jacobi matrix of one tower "
         "(diagonal alpha_1, alpha_(2k) + alpha_(2k+1); couplings squared alpha_(2k-1) alpha_(2k)), on the odd sites that of the shifted tower")
    return q.res


# ----------------------------------------------------------------------------------------------- group: controls

def group_controls():
    """B. The chain returns the ordinates (zeros of P_n against x_k = 2 pi / gamma_k); the flux sum returns the Hankel
    value Y^(1+s) u^T H^-1 u computed from the moments (Christoffel-Darboux); the site law f_n + f_(n+1) = a^2 P_n^2.
    B3-twin: the same comparison with one chain coefficient perturbed must be rejected."""
    q = Lines()
    digits = 70
    c = Chain(digits); NB = c.NB
    gam = heights(30); x = [None] + [2 * mp.pi / g for g in gam[1:]]
    print("B. Controls: the chain returns the ordinates; the flux sum returns the Hankel value")
    worst = None; res = mp.mpf(10) ** -45
    for (n, k) in [(20, 1), (40, 1), (40, 3), (80, 5), (NB, 10), (NB, 20), (NB, 30)]:
        z = c.kth_zero(n, k, x[1] * mp.mpf("1.01"))
        d = x[k] - z
        print(f"   zero {k:2d} of P_{n:<3d}: x_{k} - zero = {mp.nstr(d, 6):>14s}   (2 pi / zero = {mp.nstr(2 * mp.pi / z, 16)}, gamma_{k} = {mp.nstr(gam[k], 16)})")
        if (n, k) == (NB, 10):
            worst = abs(d)
        q.ok(f"B1[{n},{k}]", d > -res, f"zero {k} of P_{n} is not above x_{k} (resolution {mp.nstr(res, 2)})")
    q.ok("B2", worst is not None and worst < mp.mpf(10) ** -12,
         f"the 10th zero of P_{NB} returns gamma_10 to {mp.nstr(worst, 3)} in x (control: a wrong chain gives a different number)")
    Yc = x[1] ** 2 / 4; a = mp.sqrt(Yc)
    P, f, qv, rev, nstar = c.reading(a)
    mp.mp.dps = 260
    momh = [None] + [mp.mpf(v) for v in c.moments]
    Ych = (2 * mp.pi / mp.zetazero(1).imag) ** 2 / 4
    direct = {}
    size = 6
    for s in (0, 1):
        H = mp.matrix(size, size)
        for i in range(size):
            for j in range(size):
                H[i, j] = momh[i + j + 1 + s]
        u = mp.matrix([Ych ** i for i in range(size)])
        sol = mp.lu_solve(H, u)
        direct[2 * size - 1 + s] = Ych ** (1 + s) * mp.fsum(u[i] * sol[i] for i in range(size))
    mp.mp.dps = digits
    tolB = mp.mpf(10) ** -40
    for n in sorted(direct):
        rel = abs(qv[n] - direct[n]) / abs(direct[n])
        q.ok(f"B3[n={n}]", rel < tolB, f"sum of fluxes = Y^(1+s) u^T H^-1 u from the moments (rel. diff {mp.nstr(rel, 3)})")
    bump = mp.mpf(10) ** -25; bt = c.beta[:]; bt[3] = mp.sqrt(c.bsq[3] * (1 + bump))
    qt = c.reading(a, bt)[2]
    relt = min(abs(qt[n] - direct[n]) / abs(direct[n]) for n in sorted(direct))
    q.ok("B3-twin", relt > tolB, f"failing twin rejected - with beta_3^2 perturbed by {mp.nstr(bump, 2)} the flux sum misses the Hankel value by {mp.nstr(relt, 3)} (relative)")
    # B4.  Domain: the site law holds through every order at which no pivot vanishes.  Edge: a vanishing pivot.  With
    # beta_5^2 scaled by eps the law still holds, but the population at site 5 grows as 1/eps (P_5 ~ 1/beta_5); at
    # eps = 0 the recurrence cannot pass bond 5.
    site = lambda PP, ff, upto: max(abs(ff[n] + ff[n + 1] - Yc * PP[n] ** 2) / (Yc * PP[n] ** 2) for n in range(1, upto))
    rel = site(P, f, NB)
    pops = {}; eps = (mp.mpf(10) ** -10, mp.mpf(10) ** -20); at = 5
    for e in eps:
        bt = c.beta[:]; bt[at] = mp.sqrt(c.bsq[at] * e)
        Pe, fe = c.reading(a, bt)[:2]
        pops[e] = (Yc * Pe[at] ** 2, site(Pe, fe, 30))
    ratio = pops[eps[1]][0] / pops[eps[0]][0]; predicted = eps[0] / eps[1]
    bt = c.beta[:]; bt[at] = mp.mpf(0)
    try:
        c.P_seq(a, 10, bt); stops = False
    except ZeroDivisionError:
        stops = True
    q.ok("B4", rel < mp.mpf(10) ** -50 and max(v[1] for v in pops.values()) < mp.mpf(10) ** -50 and abs(ratio / predicted - 1) < mp.mpf(10) ** -6 and stops,
         f"domain: f_n + f_(n+1) = a^2 P_n(a)^2 at all {NB - 1} sites (max rel. dev. {mp.nstr(rel, 3)}); edge: with pivot beta_{at}^2 scaled by {mp.nstr(eps[0], 2)} and {mp.nstr(eps[1], 2)} "
         f"the law still holds while the site-{at} population grows by {mp.nstr(ratio, 8)} (predicted {mp.nstr(predicted, 2)}), and at beta_{at} = 0 the recurrence stops")
    return q.res


# ----------------------------------------------------------------------------------------------- group: probes

def group_probes():
    """C. Integer probes a = x_1 / c (the first missing integer c): the chain's step against the Hankel-tower route (the
    step stored with the chain, computed from the single-factor towers by group rebuild); reversals = ordinates below.
    G. The same step under every index form: order, degree, tower sizes, reversals before, attained rank."""
    q = Lines()
    c = Chain(70); NB = c.NB; NG = 33
    gam = heights(NG); x1 = 2 * mp.pi / gam[1]
    known = c.tower_step
    print("C. Integer probes a = x_1 / c (first missing integer c)")
    cs = range(2, 8)
    q.ok("C0", set(known) >= set(cs) and all(known[k] < known[k + 1] for k in cs[:-1]),
         f"the Hankel-tower route gives a step for each c = {cs[0]}..{cs[-1]}, increasing with c: {[known[k] for k in cs]}")
    rec = {}
    for k in range(2, 9):
        a = x1 / k; T = k * gam[1]
        K = sum(1 for j in range(1, NG + 1) if gam[j] < T)
        if K >= NG:
            print(f"   c = {k}: height {mp.nstr(T, 8)} is above gamma_{NG}; not read")
            continue
        P, f, qv, rev, nstar = c.reading(a)
        rec[k] = (K, rev, nstar)
        if nstar is None:
            print(f"   c = {k}: K = {K}; no step through order {NB}; reversals so far {len(rev)}")
            continue
        z_at = sum(1 for n in rev if n <= nstar)
        nxt = qv[nstar + 1] >= 1 if nstar + 1 <= NB else None
        print(f"   c = {k}: K = {K:2d}  n* = {nstar:3d}  q_n* = {mp.nstr(qv[nstar], 8)}  q_(n*+1) = "
              f"{mp.nstr(qv[nstar + 1], 8) if nstar + 1 <= NB else 'n/a'}  reversals: {len(rev)} in all, {z_at} before the step, last at {rev[-1] if rev else '-'}")
        if k in known:
            q.ok(f"C1[c={k}]", nstar == known[k], f"step {nstar} equals the Hankel-tower value {known[k]}")
            q.ok(f"C2[c={k}]", len(rev) == K, f"number of reversals {len(rev)} = number of ordinates below c*gamma_1 = {K}")
            q.ok(f"C3[c={k}]", nxt is True, "the other tower fails at the next order")
    print("G. One step under every index form; u + h = m*c_h + rho_h kept whole")
    print("    c   K   order n*  degree n*-1  towers (N_1, N_0) = Phi_2(n*+1)  reversals before/after  rank + rev = n*")
    read = [(k,) + rec[k] for k in sorted(rec) if rec[k][2] is not None]
    for k, K, rev, nstar in read:
        before = sum(1 for n in rev if n <= nstar)
        N1, N0 = (nstar + 1) // 2, (nstar + 2) // 2
        print(f"   {k:2d}  {K:2d}    {nstar:4d}       {nstar - 1:4d}            ({N1:2d}, {N0:2d})                   "
              f"{before:2d} / {K - before:2d}            {nstar - before:3d} + {before:2d} = {nstar}")
        print(f"[RECORD] G1[c={k}]: tower sizes ({N1}, {N0}) -- not a check: ((n*+1)//2, (n*+2)//2) is integer division of n*, balanced by construction")
    print("   parity of the same step under each form (O = odd, E = even):")
    print("    c   order n*   degree   tower N_0   tower N_1   reversals before   attained rank")
    for k, K, rev, nstar in read:
        before = sum(1 for n in rev if n <= nstar)
        vals = [nstar, nstar - 1, (nstar + 2) // 2, (nstar + 1) // 2, before, nstar - before]
        print(f"   {k:2d}      " + "          ".join("O" if v % 2 else "E" for v in vals))
    return q.res


# ----------------------------------------------------------------------------------------------- group: sturm

def group_sturm():
    """D. By Sturm the number of reversals through order n is the number of zeros of P_n above a, which tends to the
    number of atoms above a, the ordinates below T: counted at every place of a grid of gaps and positions; the upward
    share f_n / (a^2 P_(n-1)^2) of every bond kept as a histogram (every state, no two-class label).
    F. The step against the chain's own turning order and rotation count, at mid-gap places."""
    q = Lines()
    c = Chain(70); NB, beta, bsq = c.NB, c.beta, c.bsq
    gam = heights(33)
    RS = ["0.002", "0.01", "0.05", "0.15", "0.30", "0.50", "0.70", "0.85", "0.95", "0.99", "0.998"]
    gaps = range(3, 31); places = len(gaps) * len(RS)
    print(f"D. Reversals counted against ordinates ({len(gaps)} gaps x {len(RS)} places, K = {gaps[0]} .. {gaps[-1]})")
    tot_rev = tot_K = 0
    bad_count, late, nonconsec = [], [], []
    pending_hist, digit, grid = {}, {0: 0, 1: 0}, {}
    edges = (mp.mpf(0), mp.mpf("0.5"), mp.mpf("0.9"), mp.mpf("0.99"))
    share = [0] * 6
    for K in gaps:
        for rs in RS:
            a = a_of(gam, K, mp.mpf(rs))
            P, f, qv, rev, nstar = c.reading(a)
            grid[(K, rs)] = (nstar, len(rev))
            tot_rev += len(rev); tot_K += K
            if len(rev) != K:
                bad_count.append((K, rs, len(rev)))
            if nstar is None:
                continue
            digit[nstar % 2] += 1
            pend = K - sum(1 for n in rev if n <= nstar)
            pending_hist[pend] = pending_hist.get(pend, 0) + 1
            if rev and rev[-1] > nstar:
                late.append((K, rs, nstar, rev[-1]))
            if nstar + 1 <= NB and not qv[nstar + 1] >= 1:
                nonconsec.append((K, rs, nstar))
            for n in range(2, NB + 1):
                th = f[n] / (a * a * P[n - 1] ** 2)          # share of site n-1 sent up through bond n
                share[5 if th > 1 else 4 if th >= edges[3] else sum(1 for e in edges if th >= e)] += 1
    print(f"   reversals through order {NB}: {tot_rev}; sum of K over the {places} places: {tot_K}")
    q.ok("D1", not bad_count, f"at every place the number of reversals equals K (exceptions: {bad_count[:4]})")
    q.ok("D2", not nonconsec, f"the two towers fail at consecutive orders at every one of the {places} grid places (exceptions: {nonconsec[:4]}); "
         "not universal -- group exceptions records the exceptional intervals between grid places")
    print(f"   step digit by order n*: ODD {digit[1]}, EVEN {digit[0]}")
    print("   reversals still to come when the step occurs (count of places): " + ", ".join(f"{k}: {v}" for k, v in sorted(pending_hist.items())))
    if late:
        w = max(late, key=lambda t: mp.mpf(t[3]) / t[2])
        print(f"   places with a reversal after the step: {len(late)}; latest relative to the step: K = {w[0]}, r = {w[1]}, n* = {w[2]}, last reversal at {w[3]}")
    tot = sum(share)
    print("   upward share f_n / (a^2 P_(n-1)^2) over all places and orders (every state kept):")
    for lab, cnt in zip(["below 0 (reversal)", "0 to 0.5", "0.5 to 0.9", "0.9 to 0.99", "0.99 to 1", "above 1"], share):
        print(f"      {lab:<20s} {cnt:6d}  ({100.0 * cnt / tot:5.1f}%)")

    print("F. The step against the chain's own turning order and rotation count (mid-gap places)")

    def rotation_count(a):
        tot = mp.mpf(0)
        for n in range(1, NB - 1):
            cs = (a * a - bsq[n + 1] - beta[n] * beta[n + 2]) / (2 * beta[n + 1] * mp.sqrt(beta[n] * beta[n + 2]))
            tot += mp.mpf(0) if cs >= 1 else mp.pi if cs <= -1 else mp.acos(cs)
        return tot / (2 * mp.pi)

    def turning(a):
        n_t = 1
        for n in range(1, NB):
            if beta[n] + beta[n + 1] > a:
                n_t = n + 1
        return n_t
    print("    K   r     n*  turning  n*/turning  reversals  rotation count  theta(T)/pi + 1/2   difference")
    ratios, diffs = [], []
    mids = [(K, rs) for K in range(3, 31, 3) for rs in ("0.15", "0.50", "0.85")]
    for K, rs in mids:
        a = a_of(gam, K, mp.mpf(rs)); T = 2 * mp.pi / a
        nstar, nrev = grid[(K, rs)]
        nt = turning(a); rc = rotation_count(a)
        smooth = mp.siegeltheta(T) / mp.pi + mp.mpf("0.5")
        ratios.append(mp.mpf(nstar) / nt); diffs.append(rc - smooth)
        print(f"   {K:2d}  {rs}  {nstar:3d}   {nt:3d}     {mp.nstr(mp.mpf(nstar) / nt, 5):>7s}     {nrev:3d}      {mp.nstr(rc, 7):>9s}"
              f"        {mp.nstr(smooth, 7):>9s}       {mp.nstr(rc - smooth, 3):>8s}")
    print(f"   n*/turning lies between {mp.nstr(min(ratios), 5)} and {mp.nstr(max(ratios), 5)} at these {len(mids)} places")
    print(f"   rotation count minus (theta(T)/pi + 1/2) lies between {mp.nstr(min(diffs), 3)} and {mp.nstr(max(diffs), 3)}")
    return q.res


# ----------------------------------------------------------------------------------------------- group: exceptions

def group_exceptions():
    """E. The two towers do not always fail at consecutive orders.  A double-precision sweep of every gap finds the
    candidates; each is confirmed at 70 digits.  The exceptions are the places where a zero of the chain passes the probe
    exactly at order n* + 1 with q_n* - 1 smaller than that flux; there the other tower fails at n* + 3."""
    q = Lines()
    digits = 70
    c = Chain(digits); NB = c.NB
    gam = heights(33)
    print("E. Search for exceptions to consecutive failure")
    G = 3000; gaps = range(0, 31)
    viol, jumps = [], []
    tested = nosteps = 0
    for K in gaps:
        prev = None
        for i in range(G):
            r = (i + 0.5) / G
            if K == 0:
                r = 0.2 + 0.8 * r
            n, good, fn, _ = c.forward(float(a_of(gam, K, mp.mpf(r))))
            if n is None or n >= NB:
                nosteps += 1; prev = None
                continue
            tested += 1
            if not good:
                viol.append((K, r, n, fn))
            if prev is not None and abs(n - prev) > 1:
                jumps.append((K, r, prev, n))
            prev = n
    print(f"   double-precision sweep: {tested} places in gaps K = {gaps[0]} .. {gaps[-1]} ({G} per gap), {nosteps} without a step through order {NB - 1}")
    print(f"   candidate exceptions: {len(viol)}; places where n* changes by more than one between neighbours: {len(jumps)}")
    confirmed = []
    for (K, r, n, fn) in viol:
        P, f, qv, rev, nstar = c.reading(a_of(gam, K, mp.mpf(r)))
        if nstar is not None and nstar + 1 <= NB and qv[nstar] >= 1 and qv[nstar + 1] < 1:
            second = next((n2 for n2 in range(nstar + 1, NB + 1, 2) if qv[n2] >= 1), None)
            confirmed.append((K, r, nstar, second, (nstar + 1) in rev, sum(1 for n2 in rev if n2 <= nstar + 1)))
    print(f"   confirmed at {digits} digits: {len(confirmed)} of {tested} places ({100.0 * len(confirmed) / tested:.3f}%)")
    clusters = {}
    for rec in confirmed:
        clusters.setdefault((rec[0], rec[2]), []).append(rec)
    print("    K   n*   r from      r to      places  other tower fails at  zero crossing at n*+1  towers (N_1,N_0)  residual")
    for (K, ns), recs in sorted(clusters.items()):
        rl, rh = min(t[1] for t in recs), max(t[1] for t in recs)
        seconds = sorted(set(t[3] for t in recs)); sec = seconds[0]
        zi = sorted(set(t[5] for t in recs))
        N0, N1 = ((ns + 1) // 2, sec // 2) if ns % 2 else ((sec + 1) // 2, ns // 2)
        bal = ((N0 + N1) // 2, (N0 + N1 + 1) // 2)
        print(f"   {K:2d}  {ns:3d}  {rl:.6f}  {rh:.6f}   {len(recs):3d}        {seconds}            "
              f"{'zero ' + str(zi) + ' of ' + str(K) if all(t[4] for t in recs) else 'NO'}        ({N1}, {N0})       ({N1 - bal[0]:+d}, {N0 - bal[1]:+d})")
    q.ok("E2", all(t[4] for t in confirmed), "every exception has a zero of the chain crossing the probe at order n* + 1")
    q.ok("E3", all(t[3] == t[2] + 3 for t in confirmed), "in every exception the other tower fails at order n* + 3")
    print("   places where n* changes by more than one between neighbouring sweep points (K, r, n* before, n* after):")
    print("      " + "; ".join(f"({K}, {r:.4f}, {u}, {v})" for (K, r, u, v) in jumps))
    edge_viol = []; edge_tested = 0; near = range(3, 25)
    for K in range(1, 31):
        for j in near:
            for rr in (mp.mpf(10) ** (-j), 1 - mp.mpf(10) ** (-j)):
                P, f, qv, rev, nstar = c.reading(a_of(gam, K, rr))
                if nstar is None or nstar + 1 > NB:
                    continue
                edge_tested += 1
                if qv[nstar + 1] < 1:
                    edge_viol.append((K, mp.nstr(rr, 6), nstar))
    print(f"   near the ordinates (relative distance 1e-{near[0]} .. 1e-{near[-1]}, both sides, K = 1 .. 30): {edge_tested} places with a step, exceptions {len(edge_viol)} {edge_viol[:4]}")
    found = len(confirmed) + len(edge_viol)
    # E1 is a record, not a test (either outcome is reported); the tests on the exceptions are E2 and E3.
    if found == 0:
        print(f"[RECORD] E1: no exception to consecutive failure in {tested + edge_tested} places")
    else:
        print(f"[RECORD] E1: consecutive failure is NOT universal: {found} confirmed exceptions (listed above)")
    return q.res


# ----------------------------------------------------------------------------------------------- group: reciprocal

def group_reciprocal():
    """H. With Q_n the second-kind polynomials, beta_n (P_(n-1) Q_n - P_n Q_(n-1)) = 1, so
        sum_(k<=n) 1/f_k = Q_n(a) / (a P_n(a))  ->  (1/a) Integral dtau(t)/(a - t) = -(T/2) Xi'(T)/Xi(T),   T = 2 pi / a.
    The same bonds: summed, the staircase value; reciprocals summed, the logarithmic derivative of Xi; signs counted,
    the number of ordinates below T."""
    q = Lines()
    c = Chain(700); NB, beta, bsq = c.NB, c.beta, c.bsq
    digits = 70
    mp.mp.dps = digits
    gam = heights(31)
    print("H. Sum of reciprocal bond fluxes against -(T/2) Xi'(T)/Xi(T)")
    print(f"    K    r      T          sum_(n<={NB}) 1/f_n     -(T/2) Xi'/Xi          difference   last term 1/f_{NB}")
    worstH = mp.mpf(0); worstTw = None
    HF = 3                                  # declared before the run: the difference may be at most HF times the last retained term
    shift = mp.mpf(10) ** -6; low_gaps = 9
    for (K, rs) in [(0, "0.35"), (0, "0.70"), (1, "0.50"), (2, "0.50"), (3, "0.50"), (5, "0.30"), (6, "0.50"), (9, "0.50"),
                    (12, "0.50"), (14, "0.50"), (14, "0.7055")]:
        a = a_of(gam, K, mp.mpf(rs)); T = 2 * mp.pi / a
        f = c.reading(a)[1]
        lhs = mp.fsum(1 / f[n] for n in range(1, NB + 1))
        rhs = -(T / 2) * xi_logder(T)
        d = abs(lhs - rhs); last = abs(1 / f[NB])
        print(f"   {K:2d}  {rs:>6s}  {mp.nstr(T, 9):>9s}   {mp.nstr(lhs, 15):>20s}  {mp.nstr(rhs, 15):>20s}   {mp.nstr(d, 3):>9s}   {mp.nstr(last, 3):>9s}")
        if K <= low_gaps:
            worstH = max(worstH, d / (abs(rhs) + 1))
            T2 = T * (1 + shift)                                # twin: the same sum against Xi'/Xi at a moved height
            tw = abs(lhs + (T2 / 2) * xi_logder(T2)) / (abs(rhs) + 1)
            worstTw = tw if worstTw is None else min(worstTw, tw)
        floor = mp.mpf(10) ** (10 - digits) * (1 + abs(rhs))    # working-precision floor (sums of size up to 10^9)
        gov = "the last retained term" if HF * last > floor else "working precision (the tail is below it)"
        q.ok(f"H1[K={K},r={rs}]", d <= max(HF * last, floor),
             f"difference {mp.nstr(d, 3)} within {HF} x last term {mp.nstr(last, 3)} or the precision floor {mp.nstr(floor, 2)}; governed by {gov}")
    q.ok("H2", worstH < mp.mpf(10) ** (10 - digits), f"for K <= {low_gaps} the two sides agree to {mp.nstr(worstH, 3)} (relative; working precision {digits} digits)")
    q.ok("H2-twin", worstTw > mp.mpf(10) ** 3 * worstH, f"failing twin rejected - against Xi'/Xi read at a height moved by {mp.nstr(shift, 2)} the same sums miss by at least {mp.nstr(worstTw, 3)} (relative)")
    # H3.  Domain: the Casoratian is 1 through every order at which no pivot vanishes, whatever the probe.  Edge: a
    # vanishing pivot.  With beta_7^2 scaled by eps it still reads 1, but the bracket P_6 Q_7 - P_7 Q_6 = 1/beta_7 grows as
    # eps^(-1/2); at eps = 0 the recurrence cannot pass bond 7.  (400 digits: the products are of size 1e60 and more.)
    mp.mp.dps = 400
    a = a_of(gam, 6, mp.mpf("0.5"))
    casor = lambda P, Q, bt, upto: max(abs(bt[n] * (P[n - 1] * Q[n] - P[n] * Q[n - 1]) - 1) for n in range(1, upto))
    w = casor(c.P_seq(a, NB), c.Q_seq(a, NB), beta, NB + 1)
    at = 7; upto = 20; brk = {}; eps = (mp.mpf(10) ** -20, mp.mpf(10) ** -40)
    for e in eps:
        bt = beta[:]; bt[at] = beta[at] * mp.sqrt(e)
        Pq, Qq = c.P_seq(a, upto, bt), c.Q_seq(a, upto, bt)
        brk[e] = (Pq[at - 1] * Qq[at] - Pq[at] * Qq[at - 1], casor(Pq, Qq, bt, upto))
    grow = brk[eps[1]][0] / brk[eps[0]][0]; predicted = mp.sqrt(eps[0] / eps[1])
    try:
        bt = beta[:]; bt[at] = mp.mpf(0); c.P_seq(a, upto, bt); passes_zero = True
    except ZeroDivisionError:
        passes_zero = False
    tolH = mp.mpf(10) ** -200
    q.ok("H3", w < tolH and max(v[1] for v in brk.values()) < tolH and abs(grow / predicted - 1) < mp.mpf(10) ** -6 and not passes_zero,
         f"domain: the Casoratian beta_n (P_(n-1) Q_n - P_n Q_(n-1)) = 1 at all {NB} bonds of the chain (max deviation {mp.nstr(w, 3)}); "
         f"edge: with pivot beta_{at}^2 scaled by {mp.nstr(eps[0], 2)} and {mp.nstr(eps[1], 2)} it still reads 1, while the bracket at bond {at} grows by {mp.nstr(grow, 8)} "
         f"(predicted {mp.nstr(predicted, 2)}, the ratio of eps^(-1/2)) and at beta_{at} = 0 the recurrence stops (division by the pivot)")
    mp.mp.dps = digits
    # gap 0: no reversal, and the Cauchy-Schwarz bound n* <= ceil(sqrt(L))
    bad0, rows0 = [], []
    parts = 20
    for i in range(1, parts):
        T = gam[1] * mp.mpf(i) / parts
        rev, nstar = c.reading(2 * mp.pi / T)[3:]
        bound = int(mp.ceil(mp.sqrt(-(T / 2) * xi_logder(T))))
        rows0.append((mp.nstr(T, 5), nstar, bound))
        if rev or nstar is None or nstar > bound:
            bad0.append((mp.nstr(T, 5), nstar, bound, len(rev)))
    print("   below gamma_1 (T, step, ceil(sqrt(L))): " + ", ".join(f"({t}, {n}, {b})" for t, n, b in rows0[::3]))
    q.ok("H4", not bad0, f"below gamma_1 there is no reversal and the step is at most ceil(sqrt(-(T/2) Xi'/Xi)) (exceptions {bad0[:3]})")
    # determinant form: det(I - z J_n) against Xi(T)/Xi(0), z = T / (2 pi); the truncation misses z^2 (m_1 - sum beta^2) to leading order
    worst5 = mp.mpf(0); rows5 = []
    delta = c.h0 - mp.fsum(bsq[1:NB + 1])
    for Tn in (2, 5, 10):
        z = mp.mpf(Tn) / (2 * mp.pi)
        dm, dn = mp.mpf(1), mp.mpf(1)
        for n in range(2, NB + 2):
            dm, dn = dn, dn - z * z * bsq[n - 1] * dm
        lg = mp.log(dn / (xi_of(mp.mpf(Tn)) / xi_of(mp.mpf(0))))
        rows5.append((Tn, mp.nstr(lg, 8), mp.nstr(z * z * delta, 8)))
        worst5 = max(worst5, abs(lg - z * z * delta) / (z * z * delta))
    print(f"   det(I - (T/2pi) J_{NB + 1}) against Xi(T)/Xi(0): (T, log of the ratio, (T/2pi)^2 (m_1 - sum beta_n^2)): " + ", ".join(str(r) for r in rows5))
    q.ok("H5", worst5 < mp.mpf("0.002"),
         f"the truncated chain determinant equals Xi(T)/Xi(0) times exp of the missing trace term, within {mp.nstr(worst5, 2)} of that term")
    # critical points of Xi: zero of the reciprocal-flux sum; position of the lowest step
    print("   critical point of Xi in each gap (Xi' = 0, r_c) against the places where the step is lowest:")
    print("    K   r_c      step at r_c   lowest step   r-range of the lowest step")
    inside = 0; rowsC = []; fine = 200; gaps = range(1, 31); margin = mp.mpf("0.02")
    for K in gaps:
        wd = gam[K + 1] - gam[K]
        Tc = mp.findroot(xi_logder, (gam[K] + wd * margin, gam[K + 1] - wd * margin), solver="anderson", tol=mp.mpf(10) ** -25)
        rc = (Tc - gam[K]) / wd
        nc = c.reading(2 * mp.pi / Tc)[4]
        best = lo = hi = None
        for i in range(1, fine):
            r = i / float(fine)
            n = c.forward(float(a_of(gam, K, mp.mpf(r))))[0] or NB
            if best is None or n < best:
                best, lo, hi = n, r, r
            elif n == best:
                hi = r
        rowsC.append((K, float(rc), nc, best, lo, hi))
        if lo - 0.006 <= float(rc) <= hi + 0.006:
            inside += 1
    for (K, rc, nc, best, lo, hi) in rowsC:
        if K in (1, 2, 3, 5, 8, 12, 14, 18, 21, 25, 28, 30):
            print(f"   {K:2d}  {rc:.4f}     {nc:4d}        {best:4d}        {lo:.3f} .. {hi:.3f}")
    dd = [nc - best for (K, rc, nc, best, lo, hi) in rowsC]
    print(f"   r_c lies between {min(t[1] for t in rowsC):.3f} and {max(t[1] for t in rowsC):.3f}; it is inside the r-range of the lowest step in {inside} of {len(gaps)} gaps;")
    print(f"   step at r_c minus lowest step: 0 in {dd.count(0)} gaps, 1 in {dd.count(1)}, 2 in {dd.count(2)}, more in {sum(1 for v in dd if v > 2)}")
    return q.res


# ----------------------------------------------------------------------------------------------- group: cutoff

def group_cutoff():
    """I. Arithmetic cutoff.  Xi = A_N + B_N, the prefix n <= N and the tail n > N of the theta sum:
        Xi'/Xi = A_N'/A_N + W_N/(A_N Xi),   W_N = A_N B_N' - A_N' B_N = 4 Int Int_(u<v) Delta_N(u,v) k_T(u,v) du dv,
        Delta_N(u,v) = T_N(u) C_N(v) - C_N(u) T_N(v) > 0,   k_T(u,v) = v cos(Tu) sin(Tv) - u sin(Tu) cos(Tv).
    N. The first cell and its tail: B_1(T) is positive at every T tested; hence A_1(gamma) < 0 at every ordinate tested and
    sign Xi'(gamma) = -sign W_1(gamma).  The two parts use two quadrature rules (adaptive tanh-sinh; Gauss-Legendre).
    The premise, in this variable at heat time 0: the cells n >= 2 fall and are convex on u >= 0, and the first cell
    rises at 0 (group average certifies the convexity)."""
    q = Lines()
    mp.mp.dps = 70
    gam = heights(30)
    mp.mp.dps = 30
    print("I. Arithmetic cutoff of the theta sum: prefix/tail flux in T and its kernel form")
    umax = mp.mpf("2.0"); ncell = 12
    pre = lambda N: (lambda u: mp.fsum(cell(n, u) for n in range(1, N + 1)))
    tail = lambda N: (lambda u: mp.fsum(cell(n, u) for n in range(N + 1, ncell + 1)))
    tr = lambda fun, T: transforms(fun, T, umax, mp.quad)
    mid = lambda j: (gam[j] + gam[j + 1]) / 2
    for (N, T) in [(1, mp.mpf(3)), (1, mid(3)), (2, mid(3)), (3, mid(6))]:
        T = mp.mpf(T)
        A, dA = tr(pre(N), T); B, dB = tr(tail(N), T)
        Xi = xi_of(T); W = A * dB - dA * B
        lhs = dA / A + W / (A * (A + B)); rhs = xi_logder(T)
        q.ok(f"I1[N={N},T={mp.nstr(T, 6)}]", abs(A + B - Xi) < mp.mpf(10) ** -20 * (1 + abs(Xi)) and abs((dA + dB) / (A + B) - rhs) < mp.mpf(10) ** -14 * (1 + abs(rhs)),
             f"A_N + B_N = Xi and (A_N' + B_N')/(A_N + B_N) = Xi'/Xi from zeta; prefix share A_N/Xi = {mp.nstr(A / (A + B), 8)}, W_N = {mp.nstr(W, 6)}")
        print(f"[RECORD] I1w[N={N}]: Xi'/Xi - (A_N'/A_N + W_N/(A_N Xi)) = {mp.nstr(abs(lhs - (dA + dB) / (A + B)), 3)} -- not a check: a rearrangement "
              "of the same four numbers, valid wherever A_N != 0; its edge is I1w below")
    # I1w.  Domain: A_N != 0 (the rows above).  Edge: a zero of the prefix A_1, found by bisection below gamma_1.  At
    # T0 +- delta each term A_1'/A_1 and W_1/(A_1 Xi) blows up like 1/delta, with opposite signs, while their sum stays
    # Xi'/Xi: the split is singular there, the reading of Xi'/Xi is not.
    lo, hi = mp.mpf(14), mp.mpf(15); top = hi
    s_lo = tr(pre(1), lo)[0] > 0
    for _ in range(60):
        m = (lo + hi) / 2
        if (tr(pre(1), m)[0] > 0) == s_lo:
            lo = m
        else:
            hi = m
    T0 = (lo + hi) / 2
    rows = []; deltas = (mp.mpf("1e-3"), mp.mpf("1e-6"))
    for dl in deltas:
        for T in (T0 - dl, T0 + dl):
            A, dA = tr(pre(1), T); B, dB = tr(tail(1), T)
            t1, t2 = dA / A, (A * dB - dA * B) / (A * (A + B))
            rows.append((dl, t1, t2, abs(t1 + t2 - (dA + dB) / (A + B))))
    q.ok("I1w", s_lo != (tr(pre(1), top)[0] > 0) and T0 < gam[1]
         and all(t1 * t2 < 0 and abs(abs(t1) * dl - 1) < mp.mpf("0.01") and rs < mp.mpf(10) ** -15 for dl, t1, t2, rs in rows),
         f"domain: wherever A_1 != 0 the split Xi'/Xi = A_1'/A_1 + W_1/(A_1 Xi) holds (rows above); edge: A_1 has a zero at T0 = {mp.nstr(T0, 10)} (below gamma_1 = {mp.nstr(gam[1], 8)}); "
         f"at T0 +- {mp.nstr(deltas[0], 2)} the two terms are {mp.nstr(rows[0][1], 5)} and {mp.nstr(rows[0][2], 5)}, at T0 +- {mp.nstr(deltas[1], 2)} {mp.nstr(rows[2][1], 5)} and {mp.nstr(rows[2][2], 5)} "
         "(each ~ 1/delta, opposite signs) while their sum stays Xi'/Xi to 1e-15: the split is singular there, the reading is not")
    # kernel form at small T (two-dimensional quadrature), N = 1
    mp.mp.dps = 15
    T = mp.mpf(3); C1, T1 = pre(1), tail(1)
    A, dA = tr(C1, T); B, dB = tr(T1, T)
    W = A * dB - dA * B
    Delta = lambda u, v: T1(u) * C1(v) - C1(u) * T1(v)
    kern = lambda u, v: v * mp.cos(T * u) * mp.sin(T * v) - u * mp.sin(T * u) * mp.cos(T * v)
    U2 = mp.mpf("1.5")
    W2 = 4 * mp.quad(lambda u: mp.quad(lambda s: Delta(u, u + s) * kern(u, u + s), [0, (U2 - u) / 2, U2 - u]), [0, U2 / 3, 2 * U2 / 3, U2])
    q.ok("I2", abs(W - W2) < mp.mpf(10) ** -8 * abs(W), f"W_1(3) = 4 Int Int_(u<v) Delta_1 k_T: {mp.nstr(W, 10)} against {mp.nstr(W2, 10)}")
    pairs = [(mp.mpf(i) / 20, mp.mpf(j) / 20) for i in range(0, 20) for j in range(i + 1, 21)]
    mind = min(Delta(u, v) for u, v in pairs)
    q.ok("I3", mind > 0, f"Delta_1(u,v) > 0 on a grid of {len(pairs)} pairs u < v <= 1; least value {mp.nstr(mind, 3)}")

    def dcell(n, u):
        e = mp.exp(u / 2); X = mp.pi * n * n * e ** 4
        base = 2 * cell_weight(n, e ** 5, e ** 9)
        dbase = 2 * cell_weight(n, mp.mpf(5) / 2 * e ** 5, mp.mpf(9) / 2 * e ** 9)       # d/du: the weight is linear in (e^5, e^9)
        return (dbase - 2 * X * base) * mp.exp(-X)
    u1, v1 = mp.mpf("0.2"), mp.mpf("0.6")
    FN = lambda s: C1(s) * mp.fsum(dcell(n, s) for n in range(2, ncell + 1)) - dcell(1, s) * T1(s)
    rhsD = -C1(u1) * C1(v1) * mp.quad(lambda s: FN(s) / C1(s) ** 2, [u1, v1])
    q.ok("I4", abs(Delta(u1, v1) - rhsD) < mp.mpf(10) ** -10 * abs(rhsD) and FN(mp.mpf("0.4")) < 0,
         f"Delta_N(u,v) = -C_N(u) C_N(v) Int_u^v F_N/C_N^2 with F_N < 0: {mp.nstr(Delta(u1, v1), 8)} against {mp.nstr(rhsD, 8)}")

    print("N. Xi = A_1 + B_1: the tail is positive, so the first cell is negative at every ordinate")
    mp.mp.dps = 22
    umax = mp.mpf("1.7"); ncell = 7              # cells n >= 8 are below exp(-64 pi) on u >= 0
    first = lambda u: cell(1, u)
    rest = lambda u: mp.fsum(cell(n, u) for n in range(2, ncell + 1))
    trg = lambda fun, T, der=False: transforms(fun, T, umax, mp.quadgl, der)
    grid = [mp.mpf(k) for k in range(1, 61)]
    Bg = [trg(rest, T)[0] for T in grid]; Ag = [trg(first, T)[0] for T in grid]
    q.ok("N1", min(Bg) > 0, f"B_1(T) > 0 at T = {int(grid[0])}, {int(grid[1])}, ..., {int(grid[-1])} (heat time 0); least value {mp.nstr(min(Bg), 5)} at T = {int(grid[Bg.index(min(Bg))])}")
    changes = lambda vals: sum(1 for i in range(len(vals) - 1) if vals[i] * vals[i + 1] < 0)
    chg, chw = changes(Ag), changes([a + b for a, b in zip(Ag, Bg)])
    q.ok("N1c", chg > 0 and chw > 0 and Ag[0] > 0,
         f"control: on the same grid A_1 changes sign {chg} times and A_1 + B_1 changes sign {chw} times (positivity is not built into the quadrature)")
    last = len(gam) - 1
    rowsN = [(trg(first, gam[j])[0], trg(rest, gam[j])[0]) for j in range(1, last + 1)]
    q.ok("N2", all(B > 0 and A < 0 and abs(A + B) < mp.mpf(10) ** -15 for A, B in rowsN),
         f"at gamma_1 .. gamma_{last}: B_1 > 0, A_1 < 0, A_1 + B_1 = 0 (largest |A_1 + B_1| = {mp.nstr(max(abs(A + B) for A, B in rowsN), 3)})")
    mp.mp.dps = 30
    dxi = [None] + [mp.diff(xi_of, gam[j]) for j in range(1, last + 1)]
    mp.mp.dps = 22
    good = True; both = range(1, 7)
    for j in both:
        A, dA = trg(first, gam[j], True); B, dB = trg(rest, gam[j], True)
        W = A * dB - dA * B
        good = good and abs(dA + dB - dxi[j]) < mp.mpf(10) ** -8 * abs(dxi[j]) and abs(W / A - dxi[j]) < mp.mpf(10) ** -8 * abs(dxi[j])
    q.ok("N3", good and all((dxi[j] < 0) == (j % 2 == 1) for j in range(1, last + 1)),
         f"Xi'(gamma_j) = W_1/A_1 = A_1' + B_1' against the zeta side at j = {both[0]}..{both[-1]}; sign Xi'(gamma_j) = (-1)^j at j = 1..{last} (zeta side), "
         "so with A_1 < 0: sign W_1(gamma_j) = (-1)^(j+1)")
    us = [mp.mpf(k) / 50 for k in range(0, 76)]; some = (2, 3, 4, 5)
    conv = all(mp.diff(lambda u: cell(n, u), u0, 1) < 0 and mp.diff(lambda u: cell(n, u), u0, 2) > 0 for n in some for u0 in us)
    rise = mp.diff(lambda u: cell(1, u), mp.mpf(0), 1)
    closed = -8 * mp.pi ** 2 + 30 * mp.pi - 15
    q.ok("N4", conv and rise > 0 and closed > 0,
         f"cells n = {some[0]}..{some[-1]} fall and are convex at {len(us)} points u in [0, {mp.nstr(us[-1], 3)}]; the first cell rises at u = 0 (slope {mp.nstr(rise, 6)}; -8 pi^2 + 30 pi - 15 = {mp.nstr(closed, 6)})")
    return q.res


# ----------------------------------------------------------------------------------------------- group: average

def group_average():
    """W. The prefix/tail flux in heat time.  F_tau(x) = 2 int_0^inf exp(tau u^2) Phi(u) cos(xu) du; C = cell n = 1,
    T = cells n >= 2, w = F / T, and K = T^2 w' = T F' - F T' = -(C T' - C' T) = -W at heat time 0 (printed as a
    record: with F = C + T it is an identity, not a check).  Since F_(tau-d) = G_d * F_tau, and the same for T, w at
    the earlier heat time is an average of w at the later one with weights G_d(x - y) T_tau(y), positive because T
    is (W2b: half-line Polya, the convexity certified by interval arithmetic).  W3, control: the kernel taken toward
    the other side of heat time fails.  The range of w over the first ordinates is printed beside these.  Here the
    kernel is heat_plane.py's theta cell."""
    q = Lines()
    mp.mp.dps = 25
    nmax = 7
    PRE, TAIL, ALL = [1], list(range(2, nmax + 1)), list(range(1, nmax + 1))

    def tr(ns, tau, x, d=0):
        f = lambda u: mp.e ** (tau * u * u) * sum(theta_cell(n, u) for n in ns) * (mp.cos(x * u) if d == 0 else -u * mp.sin(x * u))
        return 2 * mp.quadgl(f, mp.linspace(0, 1.6, 9))
    x = mp.mpf(20)
    C, C1, T, T1 = tr(PRE, 0, x), tr(PRE, 0, x, 1), tr(TAIL, 0, x), tr(TAIL, 0, x, 1)
    K, W = T * (C1 + T1) - (C + T) * T1, C * T1 - C1 * T
    print(f"[RECORD] W1: K = {mp.nstr(K, 12)}, W = {mp.nstr(W, 12)} at x = {mp.nstr(x, 3)} (K + W = {mp.nstr(K + W, 3)}) -- not a check: with F = C + T, "
          "T F' - F T' = -(C T' - C' T) is algebra on the same four numbers; it reads as T^2 w' only where T != 0 (that edge is not computed here)")
    d = mp.mpf("0.02"); half_width = 3; ends = 13
    G = lambda z: mp.e ** (-z * z / (4 * d)) / mp.sqrt(4 * mp.pi * d)
    errs, tpos = [], True
    for x in [mp.mpf(18), mp.mpf("28.2695"), mp.mpf(33)]:
        ys = mp.linspace(x - half_width, x + half_width, ends)
        num = mp.quadgl(lambda y: G(x - y) * tr(ALL, d, y), ys)
        den = mp.quadgl(lambda y: G(x - y) * tr(TAIL, d, y), ys)
        F0, T0 = tr(ALL, 0, x), tr(TAIL, 0, x)
        errs.append(abs(num / den - F0 / T0) / max(abs(F0 / T0), mp.mpf(10) ** -30))
        tpos = tpos and T0 > 0 and all(tr(TAIL, d, y) > 0 for y in ys)
        print(f"   x = {mp.nstr(x, 7)}: w_0 = {mp.nstr(F0 / T0, 10)}, average of w_d = {mp.nstr(num / den, 10)}, T_0 = {mp.nstr(T0, 6)}")
    q.ok("W2", max(errs) < mp.mpf(10) ** -8 and tpos, f"w_0(x) = int G_d(x-y) T_d(y) w_d(y) dy / int G_d(x-y) T_d(y) dy with T_d > 0 at the {ends} panel ends of each y-quadrature (sampled, not certified between them) and T_0 > 0 at x; largest relative gap {mp.nstr(max(errs), 3)}")
    # W2b: the positivity of T_d as a theorem, not a sample.  T_d(x) = 2 int_0^inf g(u) cos(xu) du with g = exp(d u^2) S,
    # S = sum_(n>=2) cell(n, u).  Half-line Polya: if g is convex on [0, inf) and tends to 0 it decreases, and
    # int_0^inf g cos(xu) du = (1/x) int_0^inf (-g') sin(xu) du, the sine transform of a decreasing positive function:
    # positive.  The second derivative is written out by hand.  With cell(n, u) = P_n(u) X_n(u),
    #   P_n = A e^(9u) - B e^(5u),  X_n = exp(-c e^(4u)),  A = 2 pi^2 n^4,  B = 3 pi n^2,  c = pi n^2,   X_n' = -4c e^(4u) X_n:
    #   cell' = (P' - 4c e^(4u) P) X,   cell'' = (P'' - 8c e^(4u) P' + (16 c^2 e^(8u) - 16 c e^(4u)) P) X,
    #   g'' = e^(d u^2) ((2d + 4 d^2 u^2) S + 4 d u S' + S'').
    # Each cell's factor X_n is pulled out of its three terms, so that on an interval its relative width multiplies one
    # bracket instead of being paired against itself across terms of opposite sign.  Every operation is an interval
    # operation (mpmath.iv): a positive lower end on a cell is a proof for the whole cell.  The formula is first checked
    # against mpmath's numerical second derivative of the kernel.  Edge: the prefix cell rises at u = 0, so the criterion
    # does not apply to the whole F, which has zeros.
    iv = mp.iv; iv.dps = 30

    def g2(U, dd, ar):
        out = 0
        e4, e5, e9 = ar.exp(4 * U), ar.exp(5 * U), ar.exp(9 * U)
        for n in TAIL:
            c = ar.pi * n ** 2
            P0, P1, P2 = (cell_weight(n, k5 * e5, k9 * e9, ar.pi) for k5, k9 in ((1, 1), (5, 9), (25, 81)))     # P, P', P''
            d1 = P1 - 4 * c * e4 * P0
            d2 = P2 - 8 * c * e4 * P1 + (16 * c ** 2 * e4 ** 2 - 16 * c * e4) * P0
            out += ((2 * dd + 4 * dd ** 2 * U ** 2) * P0 + 4 * dd * U * d1 + d2) * ar.exp(-c * e4)
        return ar.exp(dd * U ** 2) * out
    for dd in (mp.mpf(0), d):
        for p in (mp.mpf("0.05"), mp.mpf("0.4"), mp.mpf("1.1")):
            num = mp.diff(lambda u: mp.e ** (dd * u * u) * sum(theta_cell(n, u) for n in TAIL), p, 2)
            if abs(g2(p, dd, mp) - num) > mp.mpf(10) ** -12 * max(1, abs(num)):
                raise SystemExit(f"W2b: hand-derived g'' disagrees with mpmath's numerical g'' at u = {p}, d = {dd}")
    cells, span = 3000, 3                       # beyond u = 3 every term is below exp(-4 pi e^12)
    cert = [sum(1 for k in range(cells) if not g2(iv.mpf([mp.mpf(span) * k / cells, mp.mpf(span) * (k + 1) / cells]), dd, iv).a > 0)
            for dd in (iv.mpf(0), iv.mpf(1) / 50)]
    rise1 = mp.diff(lambda u: theta_cell(1, u), 0)
    q.ok("W2b", cert == [0, 0] and rise1 > 0,
         f"domain: the tail cells times exp(d u^2) are convex on [0, {span}] (g'' > 0 certified on all {cells} interval cells at d = 0 and d = {mp.nstr(d, 2)}; uncertified {cert}), "
         f"so T_d > 0 for every x by the half-line Polya argument; edge: the prefix cell rises at u = 0 (g'(0) = {mp.nstr(rise1, 6)}), and the whole F, which has zeros, is outside the criterion")
    x = mp.mpf(18); ys = mp.linspace(x - half_width, x + half_width, ends)
    num = mp.quadgl(lambda y: G(x - y) * tr(ALL, 0, y), ys); Fd = tr(ALL, d, x)
    q.ok("W3", abs(num - Fd) > mp.mpf(10) ** -3 * abs(Fd), f"control: G_d * F_0 is not F_d (ratio {mp.nstr(num / Fd, 8)})")
    vals = [tr(ALL, 0, mp.mpf(t)) / tr(TAIL, 0, mp.mpf(t)) for t in mp.linspace(10, 40, 61)]
    print("   w = F/T on [10, 40]: min", mp.nstr(min(vals), 6), "max", mp.nstr(max(vals), 6))
    return q.res


# ----------------------------------------------------------------------------------------------- group: stretches

def group_stretches():
    """K. Stretches of a gap where the step comes before the last reversal, their ends, and the exceptional intervals at
    those ends (located in double precision, confirmed at 70 digits).
    J. Gauss weights.  At a zero z of P_n the three values q_(n-1), q_n, q_(n+1) coincide and equal
    (unit weight z^2/2) / (Gauss weight of the node).  Census over every node of every P_n: the nodes whose Gauss weight
    is below the unit weight are the K-th zeros in transit through a stretch."""
    q = Lines()
    c = Chain(700); NB, beta = c.NB, c.beta
    digits = 70
    mp.mp.dps = digits
    NG = 40
    gam = heights(NG); x = [None] + [2 * mp.pi / g for g in gam[1:]]; xf = [None] + [float(v) for v in x[1:]]
    print("K. Stretches where the step comes before the last reversal; their ends; the exceptional intervals", flush=True)

    def read(a, K):
        """(n*, order of the K-th reversal or None, whether the other tower fails next)."""
        nstar, nxt, _, rev = c.forward(a)
        return nstar, (rev[K - 1] if 1 <= K <= len(rev) else None), nxt

    def pending(a, K):
        n, chi, _ = read(a, K)
        return None if n is None else K >= 1 and (chi is None or chi > n)

    def bisect(pred, lo, hi, iters=60):
        plo = pred(lo)
        for _ in range(iters):
            m = (lo + hi) / 2
            if pred(m) == plo:
                lo = m
            else:
                hi = m
        return lo, hi
    GS = 4000; inner_points = 40
    stretch_rows, intervals = [], []
    for K in range(1, 37):
        w = float(gam[K + 1] - gam[K]); g0 = float(gam[K])
        rs = sorted(set([(i + 0.5) / GS for i in range(GS)] + [10 ** (-j / 4.0) for j in range(8, 41)] + [1 - 10 ** (-j / 4.0) for j in range(8, 41)]))
        af = lambda r: probe_f(g0, w, r)
        vals = [(r, p) for r, p in ((r, pending(af(r), K)) for r in rs) if p is not None]
        if not vals:
            continue
        runs = []; start = None
        for i, (r, p) in enumerate(vals):
            if p and start is None:
                start = i
            if (not p) and start is not None:
                runs.append((start, i - 1)); start = None
        if start is not None:
            runs.append((start, len(vals) - 1))
        for (i0, i1) in runs:
            lo_open, hi_open = i0 == 0, i1 == len(vals) - 1
            ends = []
            for side, (ia, ib) in (("low", (i0 - 1, i0)), ("high", (i1, i1 + 1))):
                if (side == "low" and lo_open) or (side == "high" and hi_open):
                    ends.append((side, None))
                    continue
                lo, hi = bisect(lambda r: pending(af(r), K), vals[ia][0], vals[ib][0])
                exc = lambda r: 0 < r < 1 and read(af(r), K)[2] is False
                first, direction = (hi, 1.0) if side == "low" else (lo, -1.0)
                d = max(4 * (hi - lo), 1e-10)
                if not exc(first + direction * d):
                    ends.append((side, (first, first)))
                    continue
                while exc(first + direction * d * 1.3) and d < 0.5:
                    d *= 1.3
                r_end = bisect(exc, first + direction * d, first + direction * d * 1.3)[0]
                ra, rb = min(first, r_end), max(first, r_end)
                inner = all(exc(ra + (rb - ra) * (j + 0.5) / inner_points) for j in range(inner_points))
                P, f, qv, rev, nstar = c.reading(a_of(gam, K, mp.mpf((ra + rb) / 2)))
                second = next((n2 for n2 in range(nstar + 1, NB + 1, 2) if qv[n2] >= 1), None)
                confirmed = inner and qv[nstar] >= 1 and qv[nstar + 1] < 1
                intervals.append((K, ra, rb, (rb - ra) * w, nstar, second, confirmed, (nstar + 1) in rev, sum(1 for n2 in rev if n2 <= nstar + 1), side))
                ends.append((side, (ra, rb)))
            stretch_rows.append((K, w, vals[i0][0], vals[i1][0], lo_open, hi_open, ends))
    print("   stretches (K, gap width, r from .. to; an end marked 'ordinate' was still inside the stretch at the last sweep point):")
    for (K, w, r0, r1, lo_open, hi_open, ends) in stretch_rows:
        print(f"      K = {K:2d}  width {w:.3f}   r = {'ordinate' if lo_open else format(r0, '.5f')} .. {'ordinate' if hi_open else format(r1, '.5f')}")
    print(f"   exceptional intervals (K, r from, r to, length in height units, n*, other tower at, confirmed at {digits} digits):")
    for (K, ra, rb, hl, nstar, second, conf, cross, zi, side) in intervals:
        print(f"      K = {K:2d}  r = {ra:.7f} .. {rb:.7f}   length {hl:.3e}   n* = {nstar:3d}   other tower {second}   {'yes' if conf else 'NO'}"
              f"   crossing at n*+1 is zero {zi} of {K}: {'yes' if cross else 'NO'}")
    q.ok("K1", len(intervals) > 0 and all(t[6] for t in intervals) and all(t[7] for t in intervals), f"{len(intervals)} intervals located (the check requires at least one); every located interval is confirmed at {digits} digits and has the zero crossing at order n* + 1")
    q.ok("K2", any(t[5] is not None for t in intervals) and all(t[5] is None or t[5] == t[4] + 3 for t in intervals), f"{sum(t[5] is not None for t in intervals)} intervals with order n* + 3 within reach (at least one required); in every located interval the other tower fails at n* + 3 (where order n* + 3 is within reach)")
    q.ok("K3", len(intervals) > 0 and all(t[8] == t[0] for t in intervals), "the crossing zero is always the last one (the K-th)")
    closed_ends = sum(1 for row in stretch_rows for (side, e) in row[6] if e is not None)
    with_int = sum(1 for row in stretch_rows for (side, e) in row[6] if e is not None and e[1] > e[0])
    q.ok("K4", closed_ends == with_int, f"every stretch end that is not an ordinate carries an exceptional interval ({with_int} of {closed_ends})")
    upto = 33
    tot_h = float(gam[upto + 1] - gam[1]); tot_len = sum(t[3] for t in intervals if t[0] <= upto)
    print(f"   total length of the exceptional intervals in gaps 1 .. {upto}: {tot_len:.4e} in height, out of {tot_h:.2f} (gamma_1 .. gamma_{upto + 1}): fraction {tot_len / tot_h:.3e}")
    print("   length of each interval over the gap width: " + ", ".join(f"K={t[0]} {t[9]} {t[3] / float(gam[t[0] + 1] - gam[t[0]]):.2e}" for t in intervals))
    print("   towards the lower ordinate (r = 1e-3 .. 1e-24): reversals still to come at the step")
    for K in sorted(set(row[0] for row in stretch_rows if row[4])):
        seq = []
        for j in (3, 6, 9, 12, 16, 20, 24):
            rev, nstar = c.reading(a_of(gam, K, mp.mpf(10) ** (-j)))[3:]
            if nstar is None:
                seq.append(f"1e-{j}: no step through {NB}")
            elif len(rev) < K:
                seq.append(f"1e-{j}: n*={nstar}, K-th reversal beyond {NB}")
            else:
                seq.append(f"1e-{j}: n*={nstar}, last {rev[-1]}")
        print(f"      K = {K:2d}: " + "; ".join(seq))

    print("J. Every Gauss node of every P_n: unit weight over Gauss weight (below 1 = the node carries more than a unit atom)", flush=True)

    def node_value(n, z0, dps):
        """Refine the zero of P_n near z0 and return (zero, (z^2/2) sum_(k<n) P_k^2) at the given precision."""
        mp.mp.dps = dps
        z = mp.mpf(z0); tol = mp.mpf(10) ** (-(dps - 12))
        for _ in range(40):
            Pm, Pn = c.P0, z * c.P0 / beta[1]
            dPm, dPn = mp.mpf(0), c.P0 / beta[1]
            for k in range(1, n):
                Pnext = (z * Pn - beta[k] * Pm) / beta[k + 1]
                dPnext = (Pn + z * dPn - beta[k] * dPm) / beta[k + 1]
                Pm, Pn, dPm, dPn = Pn, Pnext, dPn, dPnext
            step = Pn / dPn
            z -= step
            if abs(step) < tol * abs(z):
                break
        P = c.P_seq(z, max(n - 1, 1))
        return z, z * z * mp.fsum(v * v for v in P[:n]) / 2
    first_dps, second_dps, third_dps = 60, 220, 660
    total = below = 0
    pending_nodes = []
    tj = time.time()
    for n in range(2, NB + 1):
        for k in range(1, n // 2 + 1):
            lo, hi = 0.0, xf[1] * 1.0001
            for _ in range(58):
                m = (lo + hi) / 2
                if c.count_above_f(m, n) >= k:
                    lo = m
                else:
                    hi = m
            z0 = (lo + hi) / 2
            z, val = node_value(n, z0, first_dps)
            total += 1
            if 1 - val > mp.mpf(10) ** -35:
                below += 1
            else:
                pending_nodes.append((n, k, z0))
    mp.mp.dps = digits
    print(f"   nodes: {total} (n = 2 .. {NB}); certified below the unit level at {first_dps} digits: {below}; re-read at {second_dps} / {third_dps} digits: {len(pending_nodes)}   [{time.time() - tj:.0f}s]", flush=True)
    tj = time.time()
    hug_below = hug_above = undecided = 0
    closest = None
    under = []                                  # (n, k, K of the gap, r, value)
    for (n, k, z0) in pending_nodes:
        z, val = node_value(n, z0, second_dps)
        mp.mp.dps = digits
        if min(abs(z - x[j]) / x[j] for j in range(1, NG + 1)) < mp.mpf(10) ** -25:
            z, val = node_value(n, z, third_dps)
            d = 1 - val
            if abs(d) < mp.mpf(10) ** -610:
                undecided += 1
            elif d > 0:
                hug_below += 1
                if closest is None or d < closest[0]:
                    closest = (d, n, k)
            else:
                hug_above += 1
            mp.mp.dps = digits
            continue
        if val < 1:
            below += 1
        else:
            Kg = sum(1 for j in range(1, NG + 1) if xf[j] > float(z))          # atoms above z
            r = float((2 * mp.pi / z - gam[Kg]) / (gam[Kg + 1] - gam[Kg])) if 1 <= Kg < NG else None
            under.append((n, k, Kg, r, float(val)))
    print(f"   nodes hugging an atom (within 1e-25): below the unit level {hug_below}, above {hug_above}, undecided {undecided}   [{time.time() - tj:.0f}s]")
    if closest:
        print(f"   closest certified approach to the unit level from below: 1 - value = {mp.nstr(closest[0], 3)} at n = {closest[1]}, zero {closest[2]}")
    print(f"   nodes whose Gauss weight is below the unit weight: {len(under)} of {total}")
    bygap = {}
    for (n, k, Kg, r, val) in under:
        bygap.setdefault(Kg, []).append((n, k, r, val))
    for Kg in sorted(bygap):
        L = bygap[Kg]
        print(f"      K = {Kg:2d}: {len(L):3d} nodes, n = {min(t[0] for t in L)} .. {max(t[0] for t in L)}, zero index {sorted(set(t[1] for t in L))},"
              f" r = {min(t[2] for t in L):.4f} .. {max(t[2] for t in L):.4f}, value up to {max(t[3] for t in L):.4f}")
    stretch_gaps = set(row[0] for row in stretch_rows)
    q.ok("J1", hug_above == 0 and undecided == 0, "no node hugging an atom has Gauss weight below the unit weight")
    q.ok("J2", len(bygap) > 0 and set(bygap) <= stretch_gaps, f"{len(bygap)} gaps carry under-unit nodes (at least one required); every under-unit node sits in a stretch (gaps with such nodes {sorted(bygap)}; gaps with stretches {sorted(stretch_gaps)})")
    q.ok("J3", len(bygap) > 0 and all(t[1] == Kg for Kg in bygap for t in bygap[Kg]), "every under-unit node is the K-th zero, in transit to the atom just above it")
    law = []
    for Kg in sorted(bygap):
        ups = [t for t in intervals if t[0] == Kg and t[9] == "high"]
        los = [t for t in intervals if t[0] == Kg and t[9] == "low"]
        if ups and los:
            want = list(range(ups[0][4] + 1, los[0][4] + 1))
            law.append((Kg, want == sorted(t[0] for t in bygap[Kg]), ups[0][4], los[0][4], len(bygap[Kg])))
    print("   stretch by stretch (K, n* at the upper end, n* at the lower end, under-unit nodes): " + ", ".join(f"({Kg}, {u}, {l}, {n})" for (Kg, good, u, l, n) in law))
    q.ok("J4", law and all(t[1] for t in law), "in each stretch the under-unit nodes are the K-th zeros of P_n for n from (n* at the upper end) + 1 to (n* at the lower end)")
    return q.res


# ----------------------------------------------------------------------------------------------- group: toeplitz

def group_toeplitz():
    """L. A second instrument on the same removed atom: coefficient k of prod_j (1 + X_j z) / (1 + Y z) is (-Y)^k times
    the k-th Taylor partial sum of Xi(T)/Xi(0) in T^2.  Its first negative order k* has the parity opposite to the count
    of ordinates below T."""
    q = Lines()
    c = Chain(70)
    NG = 40
    gam = heights(NG)
    print("L. First negative coefficient of prod_j (1 + X_j z) / (1 + Y z)  (size-one Toeplitz reading of the same removed atom)", flush=True)
    mp.mp.dps = 400
    KM = 2 * 80 + 3
    Mth = tiles.phi_moments(KM)[0]
    mp.mp.dps = 120
    four = 4 * mp.pi ** 2
    el = [mp.mpf(1)] + [four ** k * Mth[k] / (mp.factorial(2 * k) * Mth[0]) for k in range(1, KM + 1)]

    def step(T):
        Y = four / T ** 2
        ep = mp.mpf(1); first = None; signs = []
        for k in range(1, KM + 1):
            ep = el[k] - Y * ep
            signs.append(ep > 0)
            if first is None and ep < 0:
                first = k
        return first, signs
    rows = []; parity_ok = alt_ok = True; cs = (2, 3, 4, 5)
    for k_ in cs:
        T = k_ * gam[1]
        K = sum(1 for j in range(1, NG + 1) if gam[j] < T)
        k, signs = step(T)
        rows.append((k_, K, k))
        parity_ok = parity_ok and k is not None and (k - K) % 2 == 1
        tail = signs[k - 1:]
        alt_ok = alt_ok and all(tail[i] != tail[i + 1] for i in range(len(tail) - 1))
    mids = []
    for K in range(1, 21):
        k = step((gam[K] + gam[K + 1]) / 2)[0]
        mids.append((K, k))
        parity_ok = parity_ok and k is not None and (k - K) % 2 == 1
    print("   c, K, first negative order k*: " + ", ".join(f"({a}, {K}, {k})" for a, K, k in rows) + f"   (Hankel steps {', '.join(str(c.tower_step[a]) for a in cs)})")
    print("   mid-gap (K, k*): " + ", ".join(f"({K},{k})" for K, k in mids))
    gap = 14
    g14 = [step(gam[gap] + mp.mpf(i) / 10 * (gam[gap + 1] - gam[gap]))[0] for i in range(1, 10)]
    print(f"   across gap {gap} (r = 0.1 .. 0.9): {g14}")
    q.ok("L1", parity_ok, "k* - K is odd at every place read: the first negative order has the parity opposite to the count of ordinates below")
    q.ok("L2", alt_ok, "after k* the signs alternate strictly")
    q.ok("L3", all(g14[i] <= g14[i + 1] for i in range(len(g14) - 1)), f"across gap {gap} the first negative order only rises with the height (no dip inside the gap)")
    return q.res


# ----------------------------------------------------------------------------------------------- group: weights

def group_weights():
    """M. Two readings of one truncation J_n:
        site form   sum_(k<=n) 1/f_k = Q_n/(a P_n) = sum over positive nodes  2 w_k / (a^2 - z_k^2)   (Gauss weights w_k)
        trace form  -(T/2) D_n'(T)/D_n(T)          = sum over positive nodes  z_k^2 / (a^2 - z_k^2)   (unit weights z_k^2/2)
    with D_n(T) = det(I - (T/2pi) J_n).  Total masses: sum 2 w_k = h_0 at every order, sum z_k^2 = sum_(k<n) beta_k^2, so
    sum (2 w_k - z_k^2) = h_0 - sum_(k<n) beta_k^2: the unresolved tail sum_(k>=n) beta_k^2 plus the excess multiplicity
    sum_j (m_j - 1) x_j^2, the second term zero exactly when every zero is simple (exact: verify_chain_identities_exact.py, M1 and M2)."""
    q = Lines()
    c = Chain(60); beta, bsq, h0 = c.beta, c.bsq, c.h0
    gam = heights(4)
    print("M. One truncation, two weightings of its nodes (site form: Gauss weights; trace form: unit weights)")
    orders = (20, 40, 80, 120, 140)
    tails = {n: h0 - mp.fsum(bsq[k] for k in range(1, n)) for n in orders}
    seq = [tails[n] for n in orders]
    q.ok("M1", all(v > 0 for v in seq) and all(seq[i] > seq[i + 1] for i in range(len(seq) - 1)),
         "tail h_0 - sum_(k<n) beta_k^2 positive and falling: " + ", ".join(f"n={n}: {mp.nstr(tails[n], 6)}" for n in orders))
    sizes = (10, 20, 40, 80); tol = mp.mpf(10) ** -40
    for T in (mp.mpf(5), (gam[3] + gam[4]) / 2):
        a = 2 * mp.pi / T
        lim = -(T / 2) * xi_logder(T)
        rows = []; good = True
        for n in sizes:
            J = mp.zeros(n, n)
            for k in range(1, n):
                J[k - 1, k] = J[k, k - 1] = beta[k]
            E, Qm = mp.eigsy(J)
            zs = [E[i] for i in range(n) if E[i] > 0]
            ws = [h0 * Qm[0, i] ** 2 for i in range(n) if E[i] > 0]
            site_rec = c.Q_seq(a, n)[n] / (a * c.P_seq(a, n)[n])
            site = mp.fsum(2 * w / (a * a - z * z) for w, z in zip(ws, zs))
            trace = mp.fsum(z * z / (a * a - z * z) for z in zs)
            tail = h0 - mp.fsum(bsq[k] for k in range(1, n))
            good = good and abs(mp.fsum(2 * w for w in ws) - h0) < tol and abs(mp.fsum(z * z for z in zs) - (h0 - tail)) < tol \
                and abs(site - site_rec) < mp.mpf(10) ** -30 * (1 + abs(site))
            above = sum(1 for w, z in zip(ws, zs) if 2 * w - z * z > tol * z * z)
            below = sum(1 for w, z in zip(ws, zs) if 2 * w - z * z < -tol * z * z)
            rows.append((n, site - lim, trace - lim, tail, above, below, len(zs) - above - below))
        q.ok(f"M2[T={mp.nstr(T, 6)}]", good,
             f"sum 2w_k = h_0, sum z_k^2 = sum_(k<n) beta_k^2, Q_n/(a P_n) = sum 2w_k/(a^2 - z_k^2) at n = {', '.join(str(n) for n in sizes)}")
        for (n, ds, dt, tail, above, below, unres) in rows:
            print(f"   n={n:3d}: site - limit = {mp.nstr(ds, 5):>13}   trace - limit = {mp.nstr(dt, 5):>13}   "
                  f"excess sum(2w - z^2) = tail = {mp.nstr(tail, 6)}   nodes above/below unit weight {above}/{below}, "
                  f"within {mp.nstr(tol, 2)} of it (atom-hugging, not decided at {mp.mp.dps} digits) {unres}")
    return q.res


# ----------------------------------------------------------------------------------------------- group: timing

def group_timing():
    """T. Timing of the transitions of the waveform, read at the paces of the potential.  At a probe a and an order n,
    three counts are read off the one waveform and the one potential:
        z_n = transitions (sign changes) of the forward waveform P_0(a), ..., P_n(a)                          (head)
        t_n = transitions of the waveform restarted at site n+1 = eigenvalues above a of the chain beyond n   (tail)
        g_n = 1 if the remaining reciprocal flux sum_(k>n) 1/f_k(a) is negative, else 0                       (site)
        K = z_n + g_n + t_n   at every order n
    (removing site n interlaces the spectrum; the remaining reciprocal flux is <delta_n,(a-J)^-1 delta_n> / (a P_n(a)^2)).
    So the k-th transition falls between the order at which the potential beyond can no longer hold K-k+1 transitions and
    the order at which it can no longer hold K-k, at the first order there with g = 0.  The pace orders are properties
    of the potential alone (the eigenvalues of the tails); the place inside the slot is the site bit.  The last
    transition, the step and the exceptional intervals are read from the same record."""
    q = Lines()
    t0 = time.time()
    c = Chain(120); NB, beta, bf, b2 = c.NB, c.beta, c.bf, c.b2
    mp.mp.dps = 60
    NG = 40
    gam = heights(NG); gf = [None] + [float(g) for g in gam[1:]]
    JMAX = 38
    NTOP = 125          # orders used for statements about the tail (the stored chain ends at NB)
    LAM = [[c.tail_top(n, j) for j in range(1, min(JMAX, (NB - n) // 2) + 1)] for n in range(0, NB)]
    print(f"pace table built: eigenvalues of every tail (sites n+1 .. {NB}), n = 0 .. {NB - 1}   [{time.time() - t0:.0f}s]", flush=True)

    def t_of(a, n):
        cnt = 0
        for v in (LAM[n] if n < NB else []):
            if v > a:
                cnt += 1
            else:
                break
        return cnt
    af = lambda K, r: probe_f(gf[K] if K >= 1 else 0.0, gf[K + 1] - (gf[K] if K >= 1 else 0.0), r)

    print("T1. K = (transitions so far) + (site bit) + (transitions the potential beyond can still hold)")
    bad = []; tested = 0; gbits = {0: 0, 1: 0}
    ctl_tested = ctl_bad = rule_tested = rule_bad = 0
    orders = 100; floor = mp.mpf(10) ** -25
    for K in range(1, 21):
        for rs in ("0.1", "0.3", "0.5", "0.7", "0.9"):
            am = 2 * mp.pi / (gam[K] + mp.mpf(rs) * (gam[K + 1] - gam[K]))
            a = float(am)
            L = -(mp.pi / am) * xi_logder(2 * mp.pi / am)
            f = c.reading(am)[1]
            rem = [mp.mpf(0)] * (NB + 2)                    # rem[n] = sum_(k>n) 1/f_k, k <= NB
            for n in range(NB - 1, -1, -1):
                rem[n] = rem[n + 1] + 1 / f[n + 1]
            R = qv = mp.mpf(0); z = 0; nstar = None
            for n in range(1, orders + 1):
                R += 1 / f[n]; qv += f[n]
                if nstar is None and qv >= 1:
                    nstar = n
                if f[n] < 0:
                    z += 1
                g = 1 if rem[n] < 0 else 0
                t = t_of(a, n)
                tested += 1; gbits[g] += 1
                if z + g + t != K:
                    bad.append((K, rs, n, z, g, t))
                if abs(R - L) > floor:                       # control: the same bit from the logarithmic derivative of Xi
                    ctl_tested += 1
                    if (1 if R > L else 0) != g:
                        ctl_bad += 1
            if nstar is not None and nstar <= orders and t_of(a, nstar) == 0:
                zs = sum(1 for n in range(1, nstar + 1) if f[n] < 0)
                Rs = mp.fsum(1 / f[n] for n in range(1, nstar + 1))
                rule_tested += 1
                if (zs < K) != (Rs > L):
                    rule_bad += 1
    print(f"   places x orders tested: {tested}; site bit 0 at {gbits[0]}, 1 at {gbits[1]}")
    q.ok("T1", not bad, f"the three counts add to K at every order (exceptions: {bad[:4]})")
    q.ok("T1b", ctl_bad == 0, f"the site bit read from -(T/2) Xi'/Xi agrees with the one read from the chain ({ctl_tested} orders where the difference exceeds {mp.nstr(floor, 2)})")
    q.ok("T1c", rule_bad == 0 and rule_tested > 50,
         f"at the step: a transition is still to come exactly when the reciprocal flux gathered so far exceeds -(T/2) Xi'/Xi ({rule_tested} places)")

    print("T2. Pace curve: the largest probe value a at which the potential beyond site n still holds one transition")
    print("     n    top of the tail    beta_(n+1)+beta_(n+2)   ratio     height 2 pi / top")
    rat = []
    for n in (0, 5, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120):
        top = LAM[n][0]; est = bf[n + 1] + bf[n + 2]
        rat.append(top / est)
        print(f"   {n:4d}    {top:.8f}        {est:.8f}          {top / est:.4f}     {TWO_PI_F / top:9.4f}")
    # T2.  Domain: by Cauchy interlacing the top eigenvalue of the tail cannot rise when a site is removed, and with every
    # off-diagonal beta != 0 it strictly falls; second route for the pace values: the top eigenvalue of the tail matrix by
    # dense symmetric eigensolution against the Sturm-count bisection.  Edge: a vanishing off-diagonal -- with
    # beta_(n0+2) = 0 the site n0+1 decouples and the pace stops falling there: top(n0) = top(n0+1).
    drops = [LAM[n][0] - LAM[n + 1][0] for n in range(0, NTOP)]
    dense = []; dense_at = (100, 110, 120)
    with mp.workdps(30):
        for n in dense_at:
            size = NB - n
            Jm = mp.matrix(size, size)
            for i in range(size - 1):
                Jm[i, i + 1] = Jm[i + 1, i] = mp.mpf(bf[n + 2 + i])
            dense.append(float(abs(max(mp.eigsy(Jm, eigvals_only=True)) - LAM[n][0])))
    n0 = 40
    b2z = b2[:]; b2z[n0 + 2] = 0.0
    t0z, t1z = c.tail_top(n0, 1, b2z), c.tail_top(n0 + 1, 1, b2z)
    q.ok("T2", min(drops) > 0 and max(dense) < 1e-12 and abs(t0z - t1z) < 1e-13 and drops[n0] > 1e-6,
         f"domain: the pace curve (top of the tail beyond site n) strictly falls for n = 0 .. {NTOP} (least drop {min(drops):.2e}); the bisection pace values "
         f"agree with dense eigensolutions of the tail at n = {', '.join(str(n) for n in dense_at)} to {max(dense):.1e}; edge: with beta_{n0 + 2} = 0 the pace at n = {n0}, {n0 + 1} is "
         f"{t0z:.10f}, {t1z:.10f} -- equal (it stops falling where the chain decouples), against a drop of {drops[n0]:.2e} on the true chain")
    print(f"   top of the tail over the local band edge beta_(n+1)+beta_(n+2): between {min(rat):.4f} and {max(rat):.4f} at these orders")

    print("T3. The k-th transition falls between two consecutive pace orders of the potential")
    slot_bad = []; delay_hist = {}; slot_len = {}; frac_bins = [0] * 5; ntr = 0
    per = 40
    for K in range(1, 31):
        for i in range(1, per):
            a = af(K, i / float(per))
            nstar, nxt, _, trans = c.forward(a)
            if len(trans) < K:
                continue
            tn = [t_of(a, n) for n in range(0, NTOP + 1)]
            for k in range(1, K + 1):
                chi = trans[k - 1]
                if chi > NTOP:
                    continue
                lo = next((n for n in range(0, NTOP + 1) if tn[n] <= K - k), None)       # potential can no longer hold K-k+1
                hi = next((n for n in range(0, NTOP + 1) if tn[n] <= K - k - 1), None)   # ... can no longer hold K-k
                if lo is None:
                    continue
                ntr += 1
                if chi < lo or (hi is not None and chi > hi):
                    slot_bad.append((K, i / float(per), k, chi, lo, hi))
                delay_hist[chi - lo] = delay_hist.get(chi - lo, 0) + 1
                if hi is not None and hi > lo:
                    slot_len[hi - lo] = slot_len.get(hi - lo, 0) + 1
                    frac_bins[min(4, int((chi - lo) / (hi - lo) * 5))] += 1
    print(f"   transitions read: {ntr}")
    q.ok("T3", ntr > 0 and not slot_bad, f"{ntr} transitions read (at least one required); every transition lies in its slot (exceptions: {slot_bad[:3]})")
    print("   orders between the pace being reached and the transition: " + ", ".join(f"{d}: {n}" for d, n in sorted(delay_hist.items())[:12]))
    print("   place inside the slot (fifths, from the pace order): " + ", ".join(str(n) for n in frac_bins))
    print("   slot lengths (orders): " + ", ".join(f"{d}: {n}" for d, n in sorted(slot_len.items())[:14]))

    print("T4. When the potential's last pace is reached: is a transition still to come, and where does the step fall")
    GS = 1000; gaps = range(1, 34)
    late_tot = tot = pend = pend_not_late = exc = exc_rule_bad = 0
    per_gap = {}; step_minus_pace = {}; late_delay = {}; stretch_gaps = set()
    for K in gaps:
        lt = cnt = 0
        for i in range(GS):
            a = af(K, (i + 0.5) / GS)
            nstar, nxt, _, trans = c.forward(a)
            if nstar is None or len(trans) < K or nstar > NTOP:
                continue
            nT = next((n for n in range(0, NTOP + 1) if t_of(a, n) == 0), None)
            if nT is None:
                continue
            late = sum(1 for o in trans if o <= nT) < K
            cnt += 1; tot += 1
            if late:
                lt += 1; late_tot += 1
                d = trans[K - 1] - nT
                late_delay[d] = late_delay.get(d, 0) + 1
            step_minus_pace[nstar - nT] = step_minus_pace.get(nstar - nT, 0) + 1
            if trans[K - 1] > nstar:
                pend += 1; stretch_gaps.add(K)
                if not late:
                    pend_not_late += 1
            if nxt is False:
                exc += 1
                if trans[K - 1] != nstar + 1:
                    exc_rule_bad += 1
        per_gap[K] = (lt, cnt)
    print(f"   places read: {tot} (gaps {gaps[0]} .. {gaps[-1]}, {GS} per gap)")
    print(f"   a transition still to come when the last pace is reached: {late_tot} places = {100.0 * late_tot / tot:.2f}%")
    print("   per gap, in percent: " + ", ".join(f"{K}:{100.0 * lt / cnt:.0f}" for K, (lt, cnt) in sorted(per_gap.items()) if cnt))
    print("   orders from the last pace to that transition: " + ", ".join(f"{d}: {n}" for d, n in sorted(late_delay.items())[:16]))
    print("   step minus last pace order: " + ", ".join(f"{d}: {n}" for d, n in sorted(step_minus_pace.items())))
    print(f"   step before the last transition: {pend} places, in gaps {sorted(stretch_gaps)}; exceptional places: {exc}")
    q.ok("T4a", pend > 0 and pend_not_late == 0, f"{pend} places where the step comes before the last transition (at least one required); wherever the step comes before the last transition, that transition was still to come when the last pace was reached")
    q.ok("T4b", exc > 0 and exc_rule_bad == 0, f"{exc} exceptional places (at least one required); at every exceptional place the last transition is at order n* + 1")
    print(f"   the step falls between {min(step_minus_pace)} and {max(step_minus_pace)} orders after the last pace order (it can come before it)")

    print("T5. Timing record for a = x_1 / c: pace orders of the potential, then the transition orders of the waveform")
    for k_ in (2, 3, 4, 5):
        T = k_ * gf[1]
        K = sum(1 for j in range(1, NG + 1) if gf[j] < T)
        a = TWO_PI_F / T
        nstar, nxt, _, trans = c.forward(a)
        tn = [t_of(a, n) for n in range(0, NTOP + 1)]
        paces = [next((n for n in range(0, NTOP + 1) if tn[n] <= K - k), None) for k in range(1, K + 1)]
        print(f"   c = {k_}, K = {K}, step {nstar}")
        print(f"      pace orders  (potential beyond can no longer hold K-k+1): {paces}")
        print(f"      transitions  (k-th sign change of the waveform):          {trans}")
    return q.res


# ----------------------------------------------------------------------------------------------- group: halves

def group_halves():
    """The sign read on the object chain (odd, even sites: products q_k e_k) and on the relation chain (even, odd sites:
    e_k q_(k+1)).  Atoms t_j (= x_j^2), moments c_k = sum t_j^(k+1).  Exact arithmetic: a conjugate pair of atoms is
    handled in Q(i) as pairs of Fractions; its moments come out real, so the Hankel determinants and the qd quantities
    q_k, e_k are exact rationals and their signs are decided without rounding."""
    q = Lines()
    gmul = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def gpow(z, k):
        out = (Fr(1), Fr(0))
        for _ in range(k):
            out = gmul(out, z)
        return out

    def qd(atoms):
        n = len(atoms)
        cm = []
        for k in range(2 * n + 1):
            re = im = Fr(0)
            for t in atoms:
                v = gpow(t, k + 1)
                re += v[0]; im += v[1]
            assert im == 0, "a conjugation-closed set of atoms has real moments"
            cm.append(re)
        H = lambda s, m: Fr(1) if m == 0 else det_exact([[cm[i + j + s] for j in range(m)] for i in range(m)])
        qs = [H(1, k) * H(0, k - 1) / (H(0, k) * H(1, k - 1)) for k in range(1, n + 1)]
        es = [H(0, k + 1) * H(1, k - 1) / (H(0, k) * H(1, k)) for k in range(1, n)]
        return qs, es

    R = Fr
    pair = (Fr(1, 3), Fr(1, 7))                                   # 1/3 + i/7
    cases = [("all t > 0 (x real)", [R(1), R(1, 2), R(1, 3), R(1, 5)], True, True),
             ("one t < 0 (x imaginary)", [R(1), R(1, 2), R(1, 3), -R(1, 5)], False, True),
             ("a conjugate pair in t", [R(1), R(1, 2), pair, (pair[0], -pair[1])], False, False)]
    for name, atoms, want_obj, want_rel in cases:
        qs, es = qd([t if isinstance(t, tuple) else (t, Fr(0)) for t in atoms])
        obj = all(qs[k] * es[k] > 0 for k in range(len(es)))          # tower with weights t
        rel = all(es[k] * qs[k + 1] > 0 for k in range(len(es)))      # tower with weights t^2
        q.ok(name, obj == want_obj and rel == want_rel, f"object chain q_k e_k > 0: {obj}; relation chain e_k q_(k+1) > 0: {rel}")
        print("      q =", [shown(v) for v in qs], " e =", [shown(v) for v in es])
    return q.res


# ----------------------------------------------------------------------------------------------- group: digits

def group_digits():
    """O (section 6A).  A digit of 1/p in base b is the lift defect (b r_t - r_(t+1)) / p of the remainder orbit, with its
    character twist; the balanced displacement z of the two square classes equals (1 - chi(2)) h(-p) / 2 for primes
    p = 3 mod 4, so the witness polynomial T^2 - 81 at (p, b, d) = (419, 10, 209) is T^2 - h(-419)^2, and z = 0 exactly
    when p = 7 mod 8.  This group reads no chain."""
    q = Lines()
    print("O. Digits as lift defects; the character twist; the square-class displacement and h(-p)")

    def prim_root(p):
        fac = set(); m = p - 1; d = 2
        while d * d <= m:
            while m % d == 0:
                fac.add(d); m //= d
            d += 1
        if m > 1:
            fac.add(m)
        g = 2
        while any(pow(g, (p - 1) // f, p) == 1 for f in fac):
            g += 1
        return g

    def twist(p, b, wrong=False):
        g = prim_root(p)
        ind = {pow(g, e, p): e for e in range(p - 1)}
        r = [1]
        while (b * r[-1]) % p != 1:
            r.append((b * r[-1]) % p)
        L = len(r)
        d = [(b * r[t] - r[(t + 1) % L]) // p for t in range(L)]
        digits_ok = all(0 <= v < b for v in d) and all((b * r[t]) // p == d[t] for t in range(L))
        worst = 0.0
        for k in range(p - 1):
            chi = lambda y: cmath.exp(2j * math.pi * k * ind[y % p] / (p - 1))
            lhs = sum(d[t] * chi(r[t]).conjugate() for t in range(L))
            fac = (b - 1) if wrong else (b - chi(b))
            worst = max(worst, abs(lhs - fac / p * sum(r[t] * chi(r[t]).conjugate() for t in range(L))))
        return digits_ok, worst, L
    cases = [(7, 10), (17, 10), (19, 10), (23, 10), (13, 10), (41, 10), (7, 2), (31, 2), (97, 10)]
    res = [twist(p, b) for p, b in cases]
    q.ok("O1", all(dg and w < 1e-8 for dg, w, _ in res),
         "digit d_t = (b r_t - r_(t+1))/p (the lift defect of the remainder orbit) and sum_t d_t conj(chi)(r_t) = ((b - chi(b))/p) sum_t r_t conj(chi)(r_t), every character, "
         + ", ".join(f"({p},{b}; L={L})" for (p, b), (_, _, L) in zip(cases, res)))
    wp, wb = 23, 10
    bad = twist(wp, wb, wrong=True)[1]
    q.ok("O1c", bad > 1e-3, f"control: with b - 1 in place of b - chi(b) the identity fails at ({wp},{wb}) by {bad:.3f}")

    def class_number(p):
        D = -p; h = 0; a = 1
        while 3 * a * a <= -D:
            for bq in range(-a + 1, a + 1):
                num = bq * bq - D
                if num % (4 * a) == 0:
                    cq = num // (4 * a)
                    if cq > a or (cq == a and bq >= 0):
                        h += 1
            a += 1
        return h

    def z_square_class(p):
        tot = sum((y if 2 * y < p else y - p) for y in {(y * y) % p for y in range(1, p)})
        if tot % p:
            raise SystemExit(f"chain.py: square-class sum not divisible by p = {p}")
        return tot // p
    is_prime = lambda n: n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
    lo, hi = 7, 600
    ps = [p for p in range(lo, hi) if is_prime(p) and p % 4 == 3]
    rows = [(p, z_square_class(p), class_number(p), 1 if pow(2, (p - 1) // 2, p) == 1 else -1) for p in ps]
    q.ok("O2", all(z == (1 - c2) * h // 2 for (_, z, h, c2) in rows),
         f"balanced displacement on the two square classes: z = (1 - chi(2)) h(-p)/2 at all {len(ps)} primes p = 3 mod 4, {lo} <= p < {hi} (h from reduced forms)")
    q.ok("O2c", not all(z == (2 - c2) * h // 2 for (_, z, h, c2) in rows), "control: (2 - chi(2)) h/2 in place of (1 - chi(2)) h/2 fails")
    wit_p, wit_b, wit_d, wit_const = 419, 10, 209, 81
    zw = [r for r in rows if r[0] == wit_p][0]
    q.ok("O3", zw[1] ** 2 == wit_const and zw[1] == zw[2] and all((z == 0) == (p % 8 == 7) for (p, z, _, _) in rows),
         f"p = {wit_p}: z = {zw[1]} = h(-{wit_p}) = {zw[2]}, so the witness T^2 - {wit_const} at ({wit_p}, {wit_b}, {wit_d}) is T^2 - h(-{wit_p})^2; z = 0 exactly at p = 7 mod 8")
    Lw = twist(wit_p, wit_b)[2]
    q.ok("O4", Lw % wit_d == 0 and Lw in (wit_d, 2 * wit_d), f"ord_{wit_p}({wit_b}) = {Lw}, a multiple of d = {wit_d}, so K = <{wit_b}^(L/{wit_d})> is the group of squares")
    return q.res


# ----------------------------------------------------------------------------------------------- group: hankel

def group_hankel():
    """S. The staircase by the Hankel route.  For the zeta measure nu_1 = sum_j delta_(X_j) and a unit atom removed at Y:
    tower s (s = 0, 1) of size k has Hankel entries m_(i+j+1+s), top moment order n = 2k - 1 + s, and by the rank-one
    identity det H_k(nu_1 - delta_Y) = det H_k(nu_1) (1 - q), q = Y^(1+s) u^T H_k^-1 u, u_i = Y^i.  So the two towers are
    one sequence q_n indexed by the top moment order, and the step is the first n with q_n >= 1.  This is the q_n of the
    chain (the sum of the bond fluxes) computed without the chain, from the moments at 1000 digits through order 128; S9
    compares the two routes' steps place by place.  Read here: whether the interlaced sequence q_1, q_2, ... is
    non-decreasing (both towers together), and where it is not; the step at the integer probes with the q values
    around the crossing; the step across every gap between consecutive ordinates; the step in height coordinates
    (the ordinate reached, divided by c gamma_1); and the approach to an ordinate, with the removed atom placed just
    below the atom of the twelfth ordinate."""
    q = Lines()
    t0 = time.time()
    dps, nmax = 1000, 64
    m = tiles.zeta_moments(nmax, dps)[0]
    four_pi2 = 4 * mp.pi ** 2
    top = 2 * nmax

    def ldl(s):
        """Unit lower L and diagonal D with H = L D L^T, H[i][j] = m[i+j+1+s]."""
        A = [[m[i + j + 1 + s] for j in range(nmax)] for i in range(nmax)]
        L = [[mp.mpf(0)] * nmax for _ in range(nmax)]
        D = [mp.mpf(0)] * nmax
        for k in range(nmax):
            D[k] = A[k][k]
            if not D[k] > 0:
                raise SystemExit(f"chain.py hankel: nonpositive pivot at order {k + 1} of tower {s}; raise the precision")
            L[k][k] = mp.mpf(1)
            for i in range(k + 1, nmax):
                f = A[i][k] / D[k]
                L[i][k] = f
                row_i, row_k = A[i], A[k]
                for j in range(k, nmax):
                    row_i[j] -= f * row_k[j]
        return L, D
    LD = [ldl(0), ldl(1)]

    def q_sequence(Y):
        """q[n] for n = 1 .. 2 nmax: cumulative Christoffel sums of both towers, interlaced."""
        out = [None] * (top + 1)
        for s in (0, 1):
            L, D = LD[s]
            u = [mp.mpf(1)]
            for _ in range(nmax - 1):
                u.append(u[-1] * Y)
            y = [mp.mpf(0)] * nmax
            acc = mp.mpf(0); w = Y ** (1 + s)
            for i in range(nmax):
                v = u[i] - mp.fsum(L[i][j] * y[j] for j in range(i))
                y[i] = v
                acc += v * v / D[i]
                out[2 * (i + 1) - 1 + s] = w * acc
        return out
    step = lambda qs: next((n for n in range(1, top + 1) if qs[n] >= 1), None)
    reversals = lambda qs: [n for n in range(1, top) if qs[n + 1] < qs[n]]
    mp.mp.dps = 60
    Z = [mp.zetazero(j).imag for j in range(1, top + 12)]
    mp.mp.dps = dps
    g1 = +Z[0]
    X1 = four_pi2 / g1 ** 2
    print(f"dps={dps} nmax={nmax}  moments and factorisations ready in {time.time() - t0:.1f}s")

    print("B. integers c: step n* (first top moment order with q >= 1), tower sizes floor((n*+2-s)/2), and q around the crossing")
    cs = range(2, 8)
    tot_viol = 0; int_steps = []
    for k in cs:
        qs = q_sequence(X1 / k ** 2)
        n = step(qs); int_steps.append(n)
        tot_viol += len(reversals(qs))
        K = sum(1 for g in Z if g < k * g1)
        around = ", ".join(f"q_{j}={mp.nstr(qs[j], 7)}" for j in range(n - 2, n + 2))
        print(f"  c={k}: K={K:2d}  n*={n:3d}  sizes s=0: {(n + 2) // 2}, s=1: {(n + 1) // 2}  (sum - 1 = {(n + 2) // 2 + (n + 1) // 2 - 1})  |  {around}")

    RS = ["0.002", "0.01", "0.05", "0.15", "0.30", "0.50", "0.70", "0.85", "0.95", "0.99", "0.998"]
    gaps = range(3, 31); mid = RS.index("0.50")
    print("C. the step for a unit atom removed at Y = X_1/c^2, c*gamma_1 at relative position r in the gap (gamma_K, gamma_(K+1))")
    print("   K : gap in c            : n* at r = " + " ".join(RS) + "   | min")
    profile = {}; gapstat = {}; late = npos = 0; latest = mp.mpf(0)
    for K in gaps:
        lo, hi = Z[K - 1], Z[K]
        row = []
        for rs in RS:
            T = lo + mp.mpf(rs) * (hi - lo)
            qs = q_sequence(X1 / (T / g1) ** 2)
            viol = reversals(qs); tot_viol += len(viol)
            row.append(step(qs))
            n_odd = next((n for n in range(1, top + 1, 2) if qs[n] >= 1), None)       # tower s = 0
            n_even = next((n for n in range(2, top + 1, 2) if qs[n] >= 1), None)      # tower s = 1
            if n_odd is None or n_even is None:
                continue
            npos += 1
            gapstat[n_odd - n_even] = gapstat.get(n_odd - n_even, 0) + 1
            if viol:
                latest = max(latest, mp.mpf(viol[-1]) / min(n_odd, n_even))
                if viol[-1] >= min(n_odd, n_even) - 1:
                    late += 1
        profile[K] = row
        known = [v for v in row if v is not None]
        print(f"  {K:2d} : c in ({mp.nstr(lo / g1, 6)}, {mp.nstr(hi / g1, 6)}) : " + " ".join(("%4d" % v) if v is not None else "  > " for v in row) + f"   | {min(known) if known else '>'}")
    print(f"A. interlaced monotonicity: q_(n+1) < q_n occurred {tot_viol} times over all positions computed (n up to {top})")
    print(f"A2. over {npos} positions: (first failing order of tower 0) - (first failing order of tower 1) takes the values {dict(sorted(gapstat.items()))}")
    print(f"    last order at which q_(n+1) < q_n, as a fraction of n*: at most {mp.nstr(latest, 4)}; positions where it reaches n* - 1: {late}")
    print("D. mid-gap step read in heights: J = floor(n*/2) ordinates lie below the height reached; gamma_J/(c gamma_1), gamma_(J+1)/(c gamma_1)")
    lows, highs = [], []
    for K in gaps:
        n = profile[K][mid]
        if n is None:
            continue
        T = Z[K - 1] + mp.mpf(RS[mid]) * (Z[K] - Z[K - 1]); J = n // 2
        lows.append(Z[J - 1] / T); highs.append(Z[J] / T)
        print(f"  K={K:2d}  n*={n:3d}  n*/K={float(n) / K:5.2f}   J={J:2d}  gamma_J/T={mp.nstr(lows[-1], 5)}  gamma_(J+1)/T={mp.nstr(highs[-1], 5)}")

    c = Chain(70)
    mp.mp.dps = dps
    stored_steps = [c.tower_step[k] for k in cs]
    q.ok("S1", int_steps == stored_steps, f"step n* at c = {cs[0]}..{cs[-1]}: {int_steps}, the steps stored with the chain (there from the towers of the single-factor measures)")
    sizes = [tiles.ORDERS[("single", k)] for k in cs]
    q.ok("S2", all(((n + 2) // 2, (n + 1) // 2) == t for n, t in zip(int_steps, sizes)),
         "the two tower sizes are floor((n*+2-s)/2), the modulus-2 profile of the one number n*: " + ", ".join(f"{a}/{b}" for a, b in sizes) + " (the tile table's single-factor rows); N0 + N1 - 1 = n*")
    q.ok("S3", set(gapstat) <= {-1, 1} and npos == len(gaps) * len(RS),
         f"at all {npos} positions the two towers first fail at consecutive orders (tower 0 first: {gapstat.get(-1, 0)}, tower 1 first: {gapstat.get(1, 0)})")
    q.ok("S3-control", tot_viol > 0,
         f"the interlaced sequence q_n itself is NOT monotone ({tot_viol} reversals; the last one as late as {mp.nstr(latest, 4)} n*): S3 is a measured fact, not a consequence of monotonicity")
    q.ok("S4", all(row[0] > min(row) and row[-1] > min(row) for row in profile.values()),
         f"in each of the {len(gaps)} gaps the step is lowest inside the gap and higher at both ends (towards either neighbouring ordinate)")
    mids = {K: profile[K][mid] for K in profile}
    drops = [(13, 14), (20, 21), (24, 25), (27, 28)]
    q.ok("S5", all(mids[b] < mids[a] for a, b in drops),
         "the mid-gap step is not a function of K: " + ";  ".join(f"K = {a}, {b}: {mids[a]}, {mids[b]}" for a, b in drops) + " (wide gaps low, narrow gaps high)")
    widths = {K: (Z[K] - Z[K - 1]) / g1 for K in profile}
    wide = [d for d in drops if d != (20, 21)]
    q.ok("S5b", all(widths[b] > 2 * widths[a] for a, b in wide),
         "those drops are at gaps more than twice as wide as their predecessor: widths in c  " + "; ".join(f"{a}: {mp.nstr(widths[a], 3)}, {b}: {mp.nstr(widths[b], 3)}" for a, b in wide))
    q.ok("S6", min(lows) > mp.mpf("1.3") and max(highs) < mp.mpf("1.7"),
         f"Observed: in heights the mid-gap step reaches ordinates between {mp.nstr(min(lows), 4)} and {mp.nstr(max(highs), 4)} times the removed atom's height for every K = {gaps[0]}..{gaps[-1]} (band recorded from this run); mean of the interval centres {mp.nstr(mp.fsum((a + b) / 2 for a, b in zip(lows, highs)) / len(lows), 4)}")
    first, last = (3, 4), (28, 29, 30)
    q.ok("S6-control", max(mp.mpf(mids[K]) / K for K in first) > 4.3 and max(mp.mpf(mids[K]) / K for K in last) < 3.7,
         f"the same steps divided by the count K fall from above 4.3 (K = {first[0]}, {first[1]}) to below 3.7 (K = {last[0]}..{last[-1]}): the drift belongs to the count, which is curved in height")
    at = 12; X_at = four_pi2 / Z[at - 1] ** 2
    approach = [(d, step(q_sequence(X_at * (1 - mp.mpf(10) ** (-d))))) for d in (2, 4, 8, 16, 32)]      # d = 1 would put the atom in the next gap
    incs = [approach[i + 1][1] - approach[i][1] for i in range(len(approach) - 1) if approach[i][1] is not None and approach[i + 1][1] is not None]
    q.ok("S7", all(v is not None for _, v in approach[:4]) and all(v > 0 for v in incs),
         f"towards an ordinate the step keeps rising, slowly: Y = X_{at} (1 - 10^-d), d = {', '.join(str(d) for d, _ in approach)} gives n* = "
         + ", ".join(str(v) if v is not None else f"> {top}" for _, v in approach) + " (on the ordinate itself there is no step: the largest admissible mass there is the atom's own)")
    near = (4, 6, 7); rel = {}; above = {}
    for k in near:
        K = sum(1 for g in Z if g < k * g1)
        rel[k] = (k * g1 - Z[K - 1]) / (Z[K] - Z[K - 1]); above[k] = (int_steps[k - cs[0]], mids[K])
    q.ok("S8", all(rel[k] < mp.mpf("0.05") for k in near) and above[4][0] - above[4][1] >= 4 and above[6][0] - above[6][1] >= 6 and above[7][0] - above[7][1] >= 4,
         f"c = {', '.join(str(k) for k in near)} sit at relative positions {', '.join(mp.nstr(rel[k], 2) for k in near)} of their gaps, next to the lower ordinate; their steps "
         f"{', '.join(str(above[k][0]) for k in near)} stand {', '.join(str(above[k][0] - above[k][1]) for k in near)} above the mid-gap steps {', '.join(str(above[k][1]) for k in near)}")
    # S9: the chain's step at the same places (group sturm reads them from the stored chain at 70 digits)
    mp.mp.dps = 70
    gam = [None] + [+g for g in Z[:gaps[-1] + 1]]
    differ = []; both = 0
    for K in gaps:
        for i, rs in enumerate(RS):
            by_chain = c.reading(a_of(gam, K, mp.mpf(rs)))[4]
            if profile[K][i] is None or by_chain is None:
                continue
            both += 1
            if by_chain != profile[K][i]:
                differ.append((K, rs, profile[K][i], by_chain))
    q.ok("S9", both > 0 and not differ, f"two routes, one step: at the {both} places where both reach a step, the Hankel route (moments, 1000 digits) and the chain (stored coefficients, 70 digits) give the same n* (differences: {differ[:3]})")
    return q.res


# ----------------------------------------------------------------------------------------------- group: rebuild

def group_rebuild(write=False):
    """The stored chain regenerated from the theta kernel alone: moments by the trapezoid rule and Newton's identities
    (tiles.py), pivots of the two Hankel towers taken alternately, and the Hankel-tower step of each
    integer probe c = 2..8 from the towers of the measure with the factor (1 - c^-2n) (tower s first fails at size N_s;
    the moment order of that failure is 2 N_s - 1 + s, and the step is the lesser of the two).  Every stored digit must be
    reproduced.  With write=True the file is written."""
    q = Lines()
    t0 = time.time()
    m, p, h, nodes = tiles.zeta_moments(BUILD_NMAX, BUILD_DPS)
    piv = {}
    for s in (0, 1):
        N, pv = tiles.jump(m, s, BUILD_NMAX)
        if N is not None:
            raise SystemExit(f"tower {s} of the whole is not positive at size {N}: the footing or the precision failed")
        piv[s] = pv
    hseq = [piv[s][k] for k in range(BUILD_NMAX) for s in (0, 1)]
    b = [hseq[n] / hseq[n - 1] for n in range(1, len(hseq))]
    tower_step = {}
    for c in range(2, 9):
        orders = [2 * N - 1 + s for s in (0, 1) for N in [tiles.tile_order(m, ("single", c), s, BUILD_NMAX)[0]] if N is not None]
        if orders:
            tower_step[str(c)] = min(orders)
    b_digits, m_digits = 700, 220
    new = {"dps": BUILD_DPS, "nmax": BUILD_NMAX, "h0": mp.nstr(hseq[0], b_digits), "b": [mp.nstr(v, b_digits) for v in b],
           "moments": [mp.nstr(m[n], m_digits) for n in range(1, 26)], "tower_step": tower_step}
    print(f"chain rebuilt at {BUILD_DPS} digits from {nodes} kernel nodes in {time.time() - t0:.0f}s; smallest pivot {mp.nstr(min(hseq), 3)}")
    path = os.path.join(HERE, CACHE)
    if os.path.exists(path):
        old = stored(CACHE)
        rel = lambda u, v: max(abs(mp.mpf(a_) / mp.mpf(c_) - 1) for a_, c_ in zip(u, v))
        d_b = rel([old["h0"]] + old["b"], [new["h0"]] + new["b"]); d_m = rel(old["moments"], new["moments"])
        q.ok(CACHE, len(old["b"]) == 2 * BUILD_NMAX - 1 and d_b < mp.mpf(10) ** (3 - b_digits) and d_m < mp.mpf(10) ** (3 - m_digits) and old["tower_step"] == tower_step,
             f"h_0 and {len(old['b'])} coefficients reproduced to {mp.nstr(d_b, 2)} (relative; {b_digits} digits stored), {len(old['moments'])} moments to {mp.nstr(d_m, 2)} ({m_digits} digits stored); tower steps {tower_step}")
    elif not write:
        raise SystemExit("chain.py rebuild: no stored chain to compare (pass --write to generate)")
    if write:
        json.dump(new, open(path, "w"))
        print(f"   written: {CACHE}")
    return q.res


GROUPS = {"chain": group_chain, "controls": group_controls, "probes": group_probes, "sturm": group_sturm,
          "exceptions": group_exceptions, "reciprocal": group_reciprocal, "cutoff": group_cutoff, "average": group_average,
          "stretches": group_stretches, "toeplitz": group_toeplitz, "weights": group_weights, "timing": group_timing,
          "halves": group_halves, "digits": group_digits, "hankel": group_hankel, "rebuild": group_rebuild}


def main(argv):
    write = "--write" in argv
    names = [a for a in argv if a != "--write"] or list(GROUPS)
    unknown = [a for a in names if a not in GROUPS]
    if unknown or (write and names != ["rebuild"]):
        print(f"usage: chain.py [{' | '.join(GROUPS)}]   or   chain.py rebuild --write   (got: {' '.join(argv)!r})")
        return 2
    t0 = time.time()
    res = []
    for name in names:
        print(f"--- {name}", flush=True)
        res += GROUPS[name](True) if write else GROUPS[name]()
    print(f"{sum(res)} of {len(res)} lines pass; time {time.time() - t0:.0f}s")
    return 0 if write or (res and all(res)) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
