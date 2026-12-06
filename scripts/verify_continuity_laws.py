#!/usr/bin/env python3
"""Exact checks (standard library only) of the two continuity laws of Section 2 item 6, each with a failing twin.

RESIDUAL CONTINUITY -- a residual is carried, never dropped or set to zero.
  R1  Section change.  For pi: Z -> Z/m and two sections s, s' (eta = s' - s):  r' - r = -eta(pi(x)) lies in the
      kernel mZ, x = s(pi(x)) + r = s'(pi(x)) + r' both hold, and for three sections the changes add.
      Twin: forgetting r, the map x -> s(pi(x)) identifies distinct integers.
  R2  The class does not move.  kappa_{s'} - kappa_s is the coboundary of eta; and  sum_{k<m} kappa_s(1, k) = m*s(1)
      is congruent to m modulo m^2 for EVERY section, so no section has kappa = 0 (the class is never trivial).
      Twin: the split extension Z/m x mZ has kappa = 0 and invariant 0.
  R3  Composition (2.2).  The residual of a sum is r + t + kappa_s(y, z).   Twin: without kappa it is wrong
      exactly at the carries.
  R4  Change of scale (2.3).  Phi_{mn}(u)(h + mk) = Phi_n(Phi_m(u)(h))(k)  and  sum_{rho<m} Phi_m(d)(rho) = d.
      Twin: nesting in the other order of rounding (ceiling inside) breaks the identity.
  R5  The fold.  M_{1,mn} = M_{1,m} + m^{-s} M_{1,n}  as an identity of Dirichlet polynomials, M_{1,m} = 1 - m^{-s}.

SCENE CONTINUITY -- the carrier and all its readings are held together; exclusions only accumulate.
  S1  Conservation.  On a finite carrier with five readings, at every anchor x and every sub-family J:
      U(x; J) + E(x; J) = |K| - |H(x; Omega)|; J inside J' gives H(x; J') inside H(x; J); and the excluded set of J
      is the union of the single readings' excluded sets (so the order of reading does not matter).
  S2  Join before projecting.  Residues mod 4 and mod 6 on Z/12 attain 12 of the 24 marginal pairs: 12 pairs are
      admissible one reading at a time and have no joint realization.   Twin: mod 3 and mod 4 attain all 12.
  S3  An incompatibility invisible to every proper sub-family (Theorem 8(b)): the even-weight words of length n
      attain the whole product on every n - 1 coordinates and half of it on all n.
  S4  A named map that preserves and reflects.  A nonsingular rational congruence S^T H S has the negative index of
      H (Sylvester), exactly.   Twin: a singular S loses a negative direction, so invertibility is needed.

Everything is integer or rational arithmetic; no floating point, no random module (a fixed linear congruential
generator supplies the test data, so every run is the same run).
"""
from fractions import Fraction as Fr
from itertools import combinations, product

if not __debug__:
    raise SystemExit("refusing to run under python -O")

res = []
def check(tag, cond, msg):
    """Print one PASS/FAIL line and remember the outcome."""
    print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}")
    res.append(bool(cond))

_state = 20261202
def rnd(lo, hi):
    """Deterministic pseudo-random integer in [lo, hi] (a fixed LCG; the same sequence on every run)."""
    global _state
    _state = (1103515245 * _state + 12345) % (1 << 31)
    return lo + (_state >> 8) % (hi - lo + 1)

# ------------------------------------------------------------------ sections of pi: Z -> Z/m
def sections(m):
    """Three sections of Z -> Z/m: the standard one [0, m), the centred one, and an arbitrary lift y + m*c(y)."""
    std = {y: y for y in range(m)}
    cen = {y: y - m if 2 * y >= m else y for y in range(m)}
    arb = {y: y + m * rnd(-3, 3) for y in range(m)}
    return std, cen, arb

def residual(x, m, s):
    """The fiber residual r = x - s(pi(x)), an element of the kernel mZ."""
    return x - s[x % m]

def kappa(y, z, m, s):
    """The 2-cocycle of the section: kappa_s(y, z) = s(y) + s(z) - s(y + z)."""
    return s[y] + s[z] - s[(y + z) % m]

# ------------------------------------------------------------------ R1
n1 = 0; ok = True; collisions = 0
for m in range(2, 13):
    std, cen, arb = sections(m)
    for x in range(-60, 61):
        r0, r1, r2 = (residual(x, m, s) for s in (std, cen, arb))
        y = x % m
        ok &= r1 - r0 == std[y] - cen[y] and r2 - r1 == cen[y] - arb[y]      # r' - r = -eta(pi(x))
        ok &= all(r % m == 0 for r in (r0, r1, r2))                          # each residual is in the kernel
        ok &= std[y] + r0 == x and cen[y] + r1 == x and arb[y] + r2 == x     # nothing is lost
        ok &= (r2 - r0) == (r2 - r1) + (r1 - r0)                             # the changes add
        n1 += 1
    collisions += len(range(-60, 61)) - len({std[x % m] for x in range(-60, 61)})
check("R1", ok, f"section change: r' - r = -eta(pi(x)) in the kernel, x reconstructed under all three sections, "
      f"changes additive ({n1} cases, m = 2..12)")
check("R1-twin", collisions > 0, f"failing twin rejected - with the residual dropped, x -> s(pi(x)) identifies "
      f"{collisions} of the integers tested with another")

# ------------------------------------------------------------------ R2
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
        inv = sum(kappa(1 % m, k, m, s) for k in range(m))    # telescopes to m * s(1)
        inv_ok &= inv == m * s[1 % m] and inv % (m * m) == m % (m * m)
check("R2", ok and inv_ok, f"the class does not move: kappa_s' - kappa_s is the coboundary of eta ({n2} pairs), and "
      "sum_k kappa_s(1,k) = m s(1) = m mod m^2 for every section, so no section has kappa = 0")
check("R2-twin", all((m * 0) % (m * m) != m % (m * m) for m in range(2, 13)),
      "failing twin rejected - the split extension Z/m x mZ has kappa = 0, invariant 0, never m mod m^2")

# ------------------------------------------------------------------ R3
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

# ------------------------------------------------------------------ R4
def Phi(m, u, h):
    """The integer section profile Phi_m(u)(h) = floor((u + h) / m)."""
    return (u + h) // m

ok = True; n4 = 0; twin_breaks = 0
for m in range(1, 10):
    for n in range(1, 10):
        for u in range(-50, 201, 7):
            for h in range(m):
                for k in range(n):
                    ok &= Phi(m * n, u, h + m * k) == Phi(n, Phi(m, u, h), k)
                    twin_breaks += Phi(m * n, u, h + m * k) != Phi(n, -((-(u + h)) // m), k)   # ceiling inside
                    n4 += 1
    for d in range(-50, 201):
        ok &= sum(Phi(m, d, rho) for rho in range(m)) == d                    # the total is conserved
check("R4", ok, f"change of scale (2.3): Phi_mn(u)(h + mk) = Phi_n(Phi_m(u)(h))(k) ({n4} cases) and "
      "sum_rho Phi_m(d)(rho) = d for d = -50..200, m = 1..9")
check("R4-twin", twin_breaks > 0, f"failing twin rejected - rounding up inside breaks the nesting in {twin_breaks} cases")

# ------------------------------------------------------------------ R5
def M1(m):
    """The nondivisible factor M_{1,m}(s) = 1 - m^{-s} as a Dirichlet polynomial {n: coefficient of n^{-s}}."""
    return {1: 1, m: -1} if m > 1 else {}

def shift(P, m):
    """Multiply a Dirichlet polynomial by m^{-s}."""
    return {m * n: c for n, c in P.items()}

def add(P, Q):
    """Sum of two Dirichlet polynomials, zero coefficients removed."""
    out = dict(P)
    for n, c in Q.items():
        out[n] = out.get(n, 0) + c
    return {n: c for n, c in out.items() if c}

ok = all(add(M1(m), shift(M1(n), m)) == M1(m * n) for m in range(2, 31) for n in range(2, 31))
ok &= all(1 - Fr(1, (m * n) ** s) == (1 - Fr(1, m ** s)) + Fr(1, m ** s) * (1 - Fr(1, n ** s))
          for m in range(2, 12) for n in range(2, 12) for s in range(1, 7))
check("R5", ok, "the fold: M_{1,mn} = M_{1,m} + m^{-s} M_{1,n} as Dirichlet polynomials (m, n = 2..30) and at s = 1..6")

# ------------------------------------------------------------------ S1
N = 210
K = range(N)
readings = [lambda x: x % 2, lambda x: x % 3, lambda x: x % 5, lambda x: x % 7, lambda x: x // 30]
Omega = range(len(readings))
subfamilies = [J for size in range(len(readings) + 1) for J in combinations(Omega, size)]

def horizon(x, J):
    """H(x; J): the elements every reading in J reads as it reads x."""
    return frozenset(y for y in K if all(readings[j](y) == readings[j](x) for j in J))

ok = True; n5 = 0
for x in range(0, N, 11):
    H = {J: horizon(x, J) for J in subfamilies}
    full = len(H[tuple(Omega)])
    for J in subfamilies:
        U, E = len(H[J]) - full, N - len(H[J])
        ok &= U + E == N - full                                              # conservation
        ok &= set(K) - H[J] == set().union(*[set(K) - H[(j,)] for j in J])   # exclusions are a union
        for g in Omega:
            if g not in J:
                ok &= H[tuple(sorted(J + (g,)))] <= H[J]                     # refinement only excludes
        n5 += 1
check("S1", ok, f"conservation: U + E = |K| - |H(x; Omega)|, refinement monotone, excluded set = union of the "
      f"single exclusions ({n5} anchor/sub-family pairs on |K| = {N}, five readings)")

# ------------------------------------------------------------------ S2
attained = {(x % 4, x % 6) for x in range(12)}
free = {(x % 3, x % 4) for x in range(12)}
check("S2", len(attained) == 12 and 4 * 6 - len(attained) == 12,
      "join before projecting: residues mod 4 and mod 6 on Z/12 attain 12 of 24 marginal pairs; "
      "12 pairs have no joint realization")
check("S2-twin", len(free) == 12 == 3 * 4, "twin: residues mod 3 and mod 4 attain all 12 pairs (no forbidden pair)")

# ------------------------------------------------------------------ S3
ok = True
for n in range(2, 9):
    even = [w for w in product((0, 1), repeat=n) if sum(w) % 2 == 0]
    ok &= len(even) == 2 ** (n - 1)                                          # half of the whole product
    for drop in range(n):
        seen = {w[:drop] + w[drop + 1:] for w in even}
        ok &= len(seen) == 2 ** (n - 1)                                      # all of every (n-1)-product
check("S3", ok, "Theorem 8(b): the even-weight words of length n = 2..8 attain every (n-1)-coordinate product "
      "whole and the n-coordinate product by half - an exclusion no proper sub-family of readings shows")

# ------------------------------------------------------------------ S4
def negative_index(A):
    """Number of negative squares of a rational symmetric matrix, by exact symmetric elimination (Lagrange)."""
    A = [row[:] for row in A]
    n, neg, done = len(A), 0, 0
    while done < n:
        piv = next((i for i in range(done, n) if A[i][i] != 0), None)
        if piv is None:
            # every remaining diagonal entry is 0: add column/row j to i where A[i][j] != 0, making A[i][i] = 2A[i][j]
            pair = next(((i, j) for i in range(done, n) for j in range(i + 1, n) if A[i][j] != 0), None)
            if pair is None:
                break                                                        # the rest is the zero form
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

def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]

def transpose(A):
    return [list(r) for r in zip(*A)]

def det(A):
    """Exact determinant by fraction elimination (used only to confirm S is nonsingular)."""
    A = [row[:] for row in A]; n = len(A); d = Fr(1)
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None:
            return Fr(0)
        if p != c:
            A[c], A[p] = A[p], A[c]; d = -d
        d *= A[c][c]
        for r in range(c + 1, n):
            f = A[r][c] / A[c][c]
            for k in range(c, n):
                A[r][k] -= f * A[c][k]
    return d

ok = True; n6 = 0; seen_indices = set()
for n in range(3, 7):
    for trial in range(12):
        signs = [rnd(0, 2) - 1 for _ in range(n)]                            # a diagonal form with known signs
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
        ok &= negative_index(H) == want == negative_index(matmul(transpose(T), matmul(H, T)))
        seen_indices.add(want); n6 += 1
check("S4", ok and len(seen_indices) >= 3, f"a nonsingular rational congruence keeps the negative index, exactly "
      f"({n6} forms of size 3..6, indices seen {sorted(seen_indices)})")
H3 = [[Fr(1), Fr(0), Fr(0)], [Fr(0), Fr(1), Fr(0)], [Fr(0), Fr(0), Fr(-1)]]
P3 = [[Fr(1), Fr(0), Fr(0)], [Fr(0), Fr(1), Fr(0)], [Fr(0), Fr(0), Fr(0)]]
check("S4-twin", negative_index(H3) == 1 and negative_index(matmul(transpose(P3), matmul(H3, P3))) == 0,
      "failing twin rejected - a singular map loses the negative direction (index 1 -> 0): the map must be invertible")

print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)
