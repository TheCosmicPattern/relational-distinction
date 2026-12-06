#!/usr/bin/env python3
"""Theorem 4, situational form (section 5): a certified failure order from the extremal witness of the whole tile.

Theorem 4's Chebyshev witness bounds every atom below a cut by one uniform envelope, so its degree is an upper
estimate (8, 18, 30, 38, 64 against the observed 7, 16, 26, 34, 56).  Here nothing is treated uniformly that can be
read in its own place.  The tile's form is the signed measure

    nu_S = sum_k c_S(k) sum_j (2 X_j / k^2) delta_{X_j / k^2},      X_j = 4 pi^2 / gamma_j^2,

every atom carrying its own sign c_S(k) (the generator-parity weights of (5.1)).  The witness is

    P = X^l * Q,    Q = the most negative direction of the form  Q -> integral (X^l Q)^2 d nu_S  over the explicit atoms,

so Q weighs each explicit atom exactly where it sits (the Christoffel kernel of the whole signed scene), and the
factor X^l is spent only where the reading is blind: near 0, where infinitely many atoms (the zeros beyond the
first NZ, and every dilate X_j/k^2 below X_NZ) accumulate.  Their total positive mass is bounded exactly, and P^2
is bounded there by interval arithmetic.  The order is certified when

    lambda_min (explicit atoms)  +  (omitted positive mass) * sup_{0 <= x <= X_NZ} P(x)^2   <  0,

which makes the tile's Hankel form of that order indefinite.  Omitted negative atoms are dropped (they only help).
Sum_j 1/gamma_j^2 comes from (log xi)''(1/2) on the positive carrier, as in Theorem 4.  A computation at 60 digits
with interval enclosures for the sup; the eigenvector itself is computed, not enclosed -- but any vector gives a
valid certificate once the inequality holds for it, so the eigen-solver's accuracy does not enter the proof.

Twin: one order fewer admits no such certificate (the explicit form is positive there); with the staircase's
observed positivity below the order, the certified bound is the exact failure order at these rows.  Needs mpmath.
"""
import sys

try:
    import mpmath as mp
except ImportError:
    print("SKIP: mpmath not installed")
    sys.exit(1 if "--strict" in sys.argv else 0)
if not __debug__:
    sys.exit("refusing to run under python -O")

mp.mp.dps = 60
iv = mp.iv
iv.dps = 60

NZ = 200 if "--zeros" in sys.argv and "200" in sys.argv else 100   # zeros read explicitly (--zeros 200: ~5 min more)
KMAX = 300     # dilates k read explicitly (every k > KMAX is bounded, its atoms lie below X_1/KMAX^2 < X_NZ)

# (m_min, tile generators, order to certify, l, observed order).  The generators are the missing generators of (5.1).
ROWS = [
    (2, "all primes", 7, 1, 7),          # S = empty: c_S(k) = mu(k)
    (3, "primes except 2", 16, 3, 16),   # S = {2}, full Euler
]
if NZ == 200:                            # with 200 zeros the blind region shrinks enough for the B tile
    ROWS.append((5, "B: 9 and primes >= 5", 34, 6, 34))

gam = [mp.im(mp.zetazero(j)) for j in range(1, NZ + 1)]
X = [4 * mp.pi ** 2 / (g * g) for g in gam]
W = [2 * x for x in X]                                    # native weights 2 X_j
FLOOR = X[NZ - 1]                                         # below here the reading is blind
log_xi = lambda s: mp.log(mp.mpf("0.5") * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s))
S_INV2 = mp.diff(log_xi, mp.mpf("0.5"), 2) / 2            # sum over gamma > 0 of 1/gamma^2
TOT = 8 * mp.pi ** 2 * S_INV2                             # sum_j 2 X_j, all zeros
REM = TOT - mp.fsum(W)                                    # the same over j > NZ


def primes(n):
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = [False] * len(sieve[i * i::i])
    return [i for i in range(n + 1) if sieve[i]]


GENERATORS = {"all primes": primes(KMAX), "primes except 2": [p for p in primes(KMAX) if p != 2],
              "B: 9 and primes >= 5": [9] + [p for p in primes(KMAX) if p >= 5]}   # Euler(2) * sqfree(3)


def tile_coefficients(gens):
    """c_S(k) for prod over generators g of (1 - g^{-s}) = sum_k c_S(k) k^{-s}, k <= KMAX."""
    c = {1: 1}
    for g in gens:
        for k, v in list(c.items()):
            if k * g <= KMAX:
                c[k * g] = c.get(k * g, 0) - v
    return {k: v for k, v in c.items() if v}


def certify(m, gens, N, l):
    """Return (lambda_min over the explicit atoms, bound on everything omitted) for the witness X^l Q, deg < N."""
    nq = N - l
    sc = X[0] / m ** 2                                    # measure x in units of Y_- so x^(2l) stays of size 1
    # Orthonormal polynomials for the explicit native atoms, weighted by (x/sc)^(2l): the basis in which the native
    # part of the form is the identity (Stieltjes / Lanczos procedure).
    wl = [W[j] * (X[j] / sc) ** (2 * l) for j in range(NZ)]
    h0 = mp.fsum(wl)
    prev, cur, A, B = [mp.mpf(0)] * NZ, [1 / mp.sqrt(h0)] * NZ, [], [mp.mpf(0)]
    for _ in range(nq):
        a = mp.fsum(wl[j] * X[j] * cur[j] ** 2 for j in range(NZ))
        nxt = [(X[j] - a) * cur[j] - B[-1] * prev[j] for j in range(NZ)]
        b = mp.sqrt(mp.fsum(wl[j] * nxt[j] ** 2 for j in range(NZ)))
        A.append(a)
        B.append(b)
        prev, cur = cur, [v / b for v in nxt]

    def basis(x):
        vals, before = [1 / mp.sqrt(h0)], mp.mpf(0)
        for n in range(nq - 1):
            vals, before = vals + [((x - A[n]) * vals[-1] - B[n] * before) / B[n + 1]], vals[-1]
        return vals

    # The form on the explicit atoms: identity (native atoms) plus every dilated atom with its own sign.
    form = mp.eye(nq)
    omitted = REM                                         # native atoms beyond NZ, all below FLOOR
    for k, ck in tile_coefficients(gens).items():
        if k == 1:
            continue
        for j in range(NZ):
            x, w = X[j] / k ** 2, ck * W[j] / k ** 2
            if x < FLOOR:                                 # blind region: bounded below, not evaluated
                omitted += w if ck > 0 else 0
                continue
            v, ww = basis(x), w * (x / sc) ** (2 * l)
            for a in range(nq):
                for b in range(a, nq):
                    form[a, b] += ww * v[a] * v[b]
        if ck > 0:
            omitted += REM / k ** 2                       # the native tail, dilated by k
    omitted += TOT / KMAX                                 # all k > KMAX: mass <= TOT * sum_{k>KMAX} 1/k^2
    for a in range(nq):
        for b in range(a):
            form[a, b] = form[b, a]
    E, V = mp.eigsy(form)
    i = min(range(nq), key=lambda t: E[t])
    vec = [V[r, i] for r in range(nq)]

    # Interval-enclosed Rayleigh quotient vec^T form vec / vec^T vec (upper endpoint bounds lambda_min rigorously)
    num_iv = iv.mpf(0)
    for a in range(nq):
        va = iv.mpf(vec[a])
        for b in range(nq):
            num_iv += va * iv.mpf(form[a, b]) * iv.mpf(vec[b])
    den_iv = sum((iv.mpf(c) ** 2 for c in vec), iv.mpf(0))
    lam_upper = mp.mpf((num_iv / den_iv).b)

    # sup of Q^2 on [0, FLOOR], enclosed by interval arithmetic on 100 pieces; P^2 <= (FLOOR/sc)^(2l) * Q^2 there.
    sup = mp.mpf(0)
    for t in range(100):
        xv = iv.mpf([FLOOR * t / 100, FLOOR * (t + 1) / 100])
        vals, before = [iv.mpf(1) / iv.sqrt(iv.mpf(h0))], iv.mpf(0)
        for n in range(nq - 1):
            vals, before = vals + [((xv - iv.mpf(A[n])) * vals[-1] - iv.mpf(B[n]) * before) / iv.mpf(B[n + 1])], vals[-1]
        q = sum((u * iv.mpf(c) for u, c in zip(vals, vec)), iv.mpf(0))
        sup = max(sup, mp.mpf(abs(q).b) ** 2)
    return lam_upper, omitted * sup * (FLOOR / sc) ** (2 * l)


ok = []
for m, gname, N, l, obs in ROWS:
    lam, bound = certify(m, GENERATORS[gname], N, l)
    lam0, _ = certify(m, GENERATORS[gname], N - 1, 0)     # twin: one order fewer, plain kernel
    good = lam + bound < 0 and N == obs
    print(f"[{'PASS' if good else 'FAIL'}] m_min={m}: order {N} certified with l={l}: "
          f"lambda {mp.nstr(lam, 4)} + omitted {mp.nstr(bound, 3)} < 0 (observed {obs})")
    twin = lam0 > 0
    print(f"[{'PASS' if twin else 'FAIL'}] twin m_min={m}: at order {N - 1} the explicit form is positive "
          f"(lambda {mp.nstr(lam0, 4)}), so no certificate of this kind exists there")
    ok += [good, twin]
print(f"\n{sum(ok)} of {len(ok)} checks pass.")
sys.exit(0 if all(ok) else 1)
