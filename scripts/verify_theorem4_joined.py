#!/usr/bin/env python3
"""Theorem 4, joined form (section 5): the tile's failure order read as one number, with no remainder.

Two readings of the zeros are joined here, each supplying what the other cannot:

  * the THETA JET reads the whole measure at once.  sigma_n = sum over zeros of gamma^(-2n) comes from the Taylor
    coefficients of Xi, i.e. from moments of the theta kernel -- no zero is ever located, and the infinite tail of
    zeros near X = 0 is included exactly.  It gives every moment of the native measure and (times the tile's
    multiplier M_S(2n+2)/zeta(2n+2)) of the tile's signed measure.
  * the ZERO LIST reads the scene in place.  The first 100 zeros give an orthonormal basis adapted to where the
    atoms sit; written in that basis the two Gram matrices are compared directly.  The list only chooses the
    basis (a preconditioner): any basis of polynomials of degree < N gives the same answer below.

The number read is the least value of the ratio

    rho_N(tile) = min over real polynomials P of degree < N of   integral P^2 d nu_tile / integral P^2 d nu_native,

the smallest eigenvalue of G_native^(-1/2) G_tile G_native^(-1/2).  The tile's Hankel form of order N has a negative
direction exactly when rho_N < 0, so N_jump is the first N with rho_N < 0 -- and rho_N is a scale-free number of
ordinary size (the Hankel pivots themselves are 1e-19 ... 1e-277 only because of the monomial basis).

How the measurement is made trustworthy (each is a check below, not an assertion):
  * SANDWICH.  Every jet power sum is bracketed by the zero list with a rigorous tail bound,
        partial_n < sigma_n < partial_n + gamma_{NZ+1}^(-2(n-1)) * (sigma_1 - partial_1),
    two independent computations (theta quadrature against located zeros) agreeing to the width of the bracket.
  * MONOTONE.  rho_N is nonincreasing in N (the minimum runs over a growing space), so one sign change fixes the
    order; the script checks the monotonicity across the change.
  * BASIS-FREE.  rho_N is recomputed in a second basis (60 zeros instead of 100) and must agree.
  * WEYL.  With the jet recomputed at higher precision and a different quadrature step, the moments move by eps;
    by Weyl's inequality rho_N moves by at most (|dG_tile| + |rho| |dG_native|) / lambda_min(G_native), which must
    be far below |rho_N|.  The printed "sign margin" is |rho| divided by that bound.
  * LOEWNER.  rho_N = 1 - (largest eigenvalue of the dilation defect D_N = G_native - G_tile relative to G_native):
    the collective guard V^T H^-1 V <= I of Theorem 6(iii), measured.  For one removed atom it is 1 - K_N(Y_-).

Checked: rho_N > 0 at the order below the staircase's observed N_jump and rho_N < 0 at it, for every row; and the
native Gram matrix is positive definite (its Cholesky factor exists), the control that the jet moments are sound.
A computation at stated precision (theta moments by the trapezoid rule on an analytic integrand, as in
verify_all.py B10); the sign margins are of order 1e-2 .. 1e-1 against a working precision of 320 digits.
Needs mpmath.  Default: m_min = 2, 3, 4, 5 (under a minute on a current laptop).  --all adds m_min = 6, 7 at 700 digits (longer).
"""
import sys

try:
    import mpmath as mp
except ImportError:
    print("SKIP: mpmath not installed")
    sys.exit(1 if "--strict" in sys.argv else 0)
if not __debug__:
    sys.exit("refusing to run under python -O")

ALL = "--all" in sys.argv
DPS, STEP = (700, "0.0032") if ALL else (320, "0.0065")     # digits; trapezoid step for the theta moments
mp.mp.dps = DPS
NZ = 100                                                     # zeros used for the basis only

# (m_min, observed N_jump from the staircase of section 5, tile multiplier M_S(s)/zeta(s) as a function of s)
two, three, five, six = (mp.mpf(k) for k in (2, 3, 5, 6))
ROWS = [
    (2, 7, lambda s: 1 / mp.zeta(s)),                                              # S empty
    (3, 16, lambda s: 1 / ((1 - two ** -s) * mp.zeta(s))),                         # full Euler {2}
    (4, 26, lambda s: (1 + two ** -s) * (1 + three ** -s) / mp.zeta(s)),           # square-free {2,3}
    (5, 34, lambda s: (1 + three ** -s) / ((1 - two ** -s) * mp.zeta(s))),         # Euler(2) * sqfree(3)
]
if ALL:
    ROWS += [
        (6, 47, lambda s: 1 - six ** -s),                                          # the single factor 1 - 6^(-s)
        (7, 56, lambda s: 1 / ((1 - two ** -s) * (1 - three ** -s) * (1 - five ** -s) * mp.zeta(s))),  # Euler {2,3,5}
    ]
N_MAX = max(obs for _, obs, _ in ROWS) + 1               # one order past the change, for the monotonicity check


def jet_sigmas(count, step=STEP):
    """sigma_1 .. sigma_count, sigma_n = sum_{gamma > 0} gamma^(-2n), from the theta kernel alone.

    Xi(t) = integral Phi(u) cos(t u) du, so its Taylor coefficients in t^2 are the even moments of Phi; Newton's
    identities turn those coefficients into the power sums of the zeros.  Phi decays like exp(-pi e^(2u)), so the
    trapezoid rule on [0, 6] is exponentially accurate.
    """
    h, top = mp.mpf(step), mp.mpf(6)
    pts = [i * h for i in range(int(top / h) + 1)]
    phi = []
    for u in pts:
        e2, total = mp.exp(2 * u), mp.mpf(0)
        for n in range(1, 80):
            arg = mp.pi * n * n * e2
            if arg > 2.4 * DPS + 50:                         # further terms are below the working precision
                break
            total += (4 * mp.pi ** 2 * n ** 4 * mp.exp(mp.mpf("4.5") * u) - 6 * mp.pi * n * n * mp.exp(mp.mpf("2.5") * u)) * mp.exp(-arg)
        phi.append(total)
    squares, cur, even = [p * p for p in pts], list(phi), []
    for order in range(count + 2):
        even.append(2 * h * (cur[0] / 2 + mp.fsum(cur[1:])))
        cur = [c * q for c, q in zip(cur, squares)]
    coeff = [even[o] / (mp.factorial(2 * o) * even[0]) for o in range(count + 2)]
    sig = []
    for o in range(count):
        prior = mp.fsum((-1) ** i * sig[i] * coeff[o - i] for i in range(o))
        sig.append((-1) ** o * ((o + 1) * coeff[o + 1] - prior))
    return sig


def ratio(m, N, mult, X, W, sig, sig2=None):
    """rho_N for the tile with smallest void m: least eigenvalue of the tile form relative to the native form."""
    scale = X[0] / m ** 2                                    # measure x in units of Y_-, so numbers stay of size 1
    # Orthonormal polynomials of the first NZ native atoms (Stieltjes procedure), kept as coefficient lists in
    # y = x / scale.  This is the basis "adapted to the scene"; it changes conditioning, not the answer.
    NZ = len(X)                                              # the basis uses the atoms it is handed
    h0 = mp.fsum(W)
    prev_vals, vals = [mp.mpf(0)] * NZ, [1 / mp.sqrt(h0)] * NZ
    prev_poly, polys, beta = [mp.mpf(0)], [[1 / mp.sqrt(h0)]], mp.mpf(0)
    for _ in range(N - 1):
        alpha = mp.fsum(W[j] * X[j] * vals[j] ** 2 for j in range(NZ))
        nxt = [(X[j] - alpha) * vals[j] - beta * prev_vals[j] for j in range(NZ)]
        norm = mp.sqrt(mp.fsum(W[j] * nxt[j] ** 2 for j in range(NZ)))
        cur, new = polys[-1], [mp.mpf(0)] * (len(polys[-1]) + 1)
        for i, c in enumerate(cur):                          # (x - alpha) * cur, with x = scale * y
            new[i + 1] += scale * c
            new[i] -= alpha * c
        for i, c in enumerate(prev_poly):
            new[i] -= beta * c
        polys.append([c / norm for c in new])
        prev_poly, prev_vals, vals, beta = cur, vals, [v / norm for v in nxt], norm

    # Moments of the WHOLE native measure sum_j 2 X_j delta_{X_j}, from the jet, in y-units; the tile's are the
    # same times its multiplier (the Dirichlet-series identity behind (5.1)).
    native = [2 * (4 * mp.pi ** 2) ** (n + 1) * sig[n] / scale ** n for n in range(2 * N - 1)]
    tile = [mult(2 * n + 2) * native[n] for n in range(2 * N - 1)]

    def gram(mom):
        G = mp.matrix(N, N)
        for a in range(N):
            for b in range(a, N):
                G[a, b] = G[b, a] = mp.fsum(polys[a][i] * polys[b][j] * mom[i + j]
                                            for i in range(len(polys[a])) for j in range(len(polys[b])))
        return G

    Gn, Gt = gram(native), gram(tile)
    L_inv = mp.cholesky(Gn) ** -1                            # exists iff the native form is positive definite
    M = L_inv * Gt * L_inv.T
    for a in range(N):
        for b in range(a):
            M[a, b] = M[b, a]
    rho = min(mp.eigsy(M, eigvals_only=True))
    if sig2 is None:
        return rho
    # Weyl bound on how far rho can move when the moments move from sig to sig2 (an independent jet computation).
    native2 = [2 * (4 * mp.pi ** 2) ** (n + 1) * sig2[n] / scale ** n for n in range(2 * N - 1)]
    tile2 = [mult(2 * n + 2) * native2[n] for n in range(2 * N - 1)]
    dGn, dGt = gram(native2) - Gn, gram(tile2) - Gt
    lam_min = min(mp.eigsy(Gn, eigvals_only=True))
    bound = (mp.mnorm(dGt, "f") + abs(rho) * mp.mnorm(dGn, "f")) / lam_min
    return rho, bound


gam = [mp.im(mp.zetazero(j)) for j in range(1, NZ + 1)]
X = [4 * mp.pi ** 2 / (g * g) for g in gam]
W = [2 * x for x in X]
sig = jet_sigmas(2 * N_MAX + 1)
ok = []
# control: the jet's sigma_1 exceeds the partial sum over the listed zeros, and by the size of the tail
partial = mp.fsum(1 / g ** 2 for g in gam)
good = partial < sig[0] < partial + mp.mpf("0.004")
print(f"[{'PASS' if good else 'FAIL'}] control: jet sigma_1 = {mp.nstr(sig[0], 12)} against {mp.nstr(partial, 8)} from {NZ} zeros")
ok.append(good)
# SANDWICH: the jet against the zero list, with the tail bounded rigorously (all tail zeros lie above gamma_NZ).
tail1 = sig[0] - partial
worst = mp.mpf(0)
sand = True
for n in range(1, 21):
    part = mp.fsum(g ** (-2 * n) for g in gam)
    upper = part + gam[-1] ** (-2 * (n - 1)) * tail1
    sand &= part < sig[n - 1] <= upper
    worst = max(worst, (upper - part) / part)
print(f"[{'PASS' if sand else 'FAIL'}] sandwich: sigma_1..sigma_20 from the jet lie inside the zero-list bracket "
      f"(relative width at most {mp.nstr(worst, 3)}, down to {mp.nstr(gam[-1] ** -38 * tail1 / mp.fsum(g ** -40 for g in gam), 3)} at n = 20)")
ok.append(sand)

# A second, independent jet (more digits, different step) for the Weyl bound; a second basis (60 zeros).
mp.mp.dps = DPS + 60
sig_b = jet_sigmas(2 * N_MAX + 1, step="0.0041" if not ALL else "0.0027")
mp.mp.dps = DPS
X60, W60 = X[:60], W[:60]
for m, obs, mult in ROWS:
    below = ratio(m, obs - 1, mult, X, W, sig)
    at, weyl = ratio(m, obs, mult, X, W, sig, sig_b)
    after = ratio(m, obs + 1, mult, X, W, sig) if obs + 1 <= N_MAX else at
    other = ratio(m, obs, mult, X60, W60, sig)
    good = below > 0 > at
    print(f"[{'PASS' if good else 'FAIL'}] m_min={m}: rho_{obs - 1} = {mp.nstr(below, 5)} > 0 > rho_{obs} = {mp.nstr(at, 5)}"
          f"  -- N_jump = {obs}, read with no remainder")
    mono = below >= at >= after
    free = abs(other - at) < mp.mpf(10) ** -20
    sure = weyl * 10 ** 6 < abs(at)
    print(f"[{'PASS' if mono and free and sure else 'FAIL'}]   structure: nonincreasing across the change ({mp.nstr(below, 3)}, "
          f"{mp.nstr(at, 3)}, {mp.nstr(after, 3)}); second basis agrees to {mp.nstr(abs(other - at), 2)}; "
          f"Weyl bound {mp.nstr(weyl, 2)}, sign margin {mp.nstr(abs(at) / weyl, 2)}")
    ok += [good, mono and free and sure]
print(f"\n{sum(ok)} of {len(ok)} checks pass.")
sys.exit(0 if all(ok) else 1)
