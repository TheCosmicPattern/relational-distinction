#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Companion examples for sections 4 to 6B, one check for each statement, grouped by subject.

  W  parity words of 3x+q (section 6): the offset bound and where it is attained, the exchange law, descent at
     scope 2, the phase and scope moves and the modulus to which they commute (the alignment lattice), the
     complement x -> -1-x.
  I  the index of a measure read from its Hankel forms (Theorem N, section 5.3): a conjugate pair's block, the
     supremum of the negative index and the order at which it is reached, shifts, the punctured tower,
     interlacing; the inertia of a signed perturbation (Theorem 6, section 6B) and a Jacobi matrix cut at one
     site (section 5.4), which the remark closing section 5.2 names together as Schur complements
     S = D - B^T A^-1 B; the pin calculus.
  P  the loop phase of a 3 x 3 Gram matrix: the determinant, the threshold 22/27, the magnitude 1/2 below
     which every phase is admissible, invariance of the loop product, a nonzero multiplier beside a positive Gram.
  L  the first Laguerre inequality does not give real zeros (section 5.2A; two examples); the Hermite unfolding
     of a multiple heat zero, the meeting-time envelope and the cross term of two clusters (section 5.5).
  T  the inverse of a tile's missing-generator product: nonnegative coefficients, its support, the transport of
     positivity it gives at the level of Hankel matrices (Theorem A), and what breaks when one piece is changed.
     (The lift on its native carrier is L1 to L5 of verify_obstruction_transfer_exact.py.)
  Z  the pole structure of the function F(s) of section 1, and a valuation bound for a compositional inverse,
     attained exactly at the exponents p^2j.

Exact rational arithmetic throughout, on the one exact algebra (verify_obstruction_transfer_exact.py), except
I11, Z1 and Z2 (mpmath at 50 digits) and L5 (floating point); those say so in their lines.
Refuses to run under python -O.

Run:  python3 scripts/developments.py
"""
from fractions import Fraction as Fr
from itertools import product
from math import comb, gcd, log
import os
import sys

if not __debug__:
    raise SystemExit("developments.py: refusing to run under python -O")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_obstruction_transfer_exact import (  # noqa: E402  (the one exact algebra)
    G, charpoly, det, inertia, inverse_coeffs as inverse_by_recursion, lcg, matmul, polymul, rand_mat, rank, solve,
    transpose, vp)
import mpmath as mp  # noqa: E402

mp.mp.dps = 50
RESULTS = []


def check(tag, cond, msg):
    RESULTS.append(bool(cond))
    print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}")


def note(tag, msg):        # a remark with no check behind it: printed, never counted
    print(f"[NOTE] {tag}: {msg}")


# ======================================================================================
# W.  Parity words of 3x + q
# ======================================================================================
def offset(bits):
    """C_w = sum over odd steps i of 2^i 3^(number of odd steps after i): the offset of the word at q = 1."""
    return sum(2 ** i * 3 ** sum(bits[i + 1:]) for i in range(len(bits)) if bits[i])


def word_BMW(bits, q):
    """(B, M, W) of the word: x -> (M x + B) / W along it."""
    M = W = 1
    B = 0
    for e in bits:
        B = 3 ** e * B + W * q * e
        M *= 3 ** e
        W *= 2
    return B, M, W


bad_bound = bad_scope2 = 0
max_by_k = {}
for L in range(1, 15):
    W = 2 ** L
    for bits in product((0, 1), repeat=L):
        k = sum(bits)
        mu = W - 3 ** k
        c = offset(bits)
        bad_bound += c > 3 ** L - 2 ** L
        max_by_k[(L, k)] = max(max_by_k.get((L, k), 0), c)
        if mu > 0:                                   # contracting word
            u2 = (c * pow(mu % (W * W), -1, W * W)) % (W * W)      # least residue with mu u2 = c (mod W^2)
            t2, rem = divmod(mu * u2 - c, W * W)
            bad_scope2 += rem != 0 or t2 < 0 or (c % mu != 0 and t2 < 1)
check("W1", bad_bound == 0,
      "C_w <= 3^L - 2^L for every parity word of length L <= 14; since 3^L < 4^L = W^2, C_w < W^2 always")
check("W2", bad_scope2 == 0,
      "for every contracting word at q = 1, t_2 >= 0, and t_2 >= 1 unless mu divides C_w (a cycle): descent at scope 2")
check("W3", all(max_by_k[(L, L)] == 3 ** L - 2 ** L for L in range(1, 15))
      and all(max_by_k[(L, k)] < 3 ** L - 2 ** L for L in range(2, 15) for k in range(L) if 2 ** L > 3 ** k),
      "the bound is attained only by the all-odd word, which is expanding (mu < 0); every contracting word is strictly below it")
check("W4", all(max_by_k[(L, k)] == 2 ** (L - k) * (3 ** k - 2 ** k) for L in range(1, 15) for k in range(L + 1)),
      "the largest C_w among words with exactly k odd steps is 2^(L-k) (3^k - 2^k), attained with the odd steps last")
# The exchange law behind W4: moving one odd step past the even step after it ("10" -> "01" at places i, i+1, with h odd
# steps beyond) raises the offset by exactly 2^i 3^h.  Every word of length 3..9 and every such place.
trades = bad_trade = 0
for L in range(3, 10):
    for bits in product((0, 1), repeat=L):
        for i in range(L - 1):
            if bits[i] == 1 and bits[i + 1] == 0:
                moved = bits[:i] + (0, 1) + bits[i + 2:]
                trades += 1
                bad_trade += offset(moved) - offset(bits) != 2 ** i * 3 ** sum(bits[i + 2:])
check("W5", bad_trade == 0 and trades > 0,
      f"exchanging 10 -> 01 at places i, i+1 raises C_w by 2^i 3^h, h the odd steps beyond ({trades} exchanges, lengths 3..9); "
      "each exchange raises the offset, so odd-steps-last is the maximum (W4)")
badq = cyc_q = cyc_bad = 0
for L in range(2, 13):
    W = 2 ** L
    for bits in product((0, 1), repeat=L):
        k = sum(bits)
        mu = W - 3 ** k
        if mu <= 0 or k == 0:
            continue
        c = offset(bits)
        inv = pow(mu % (W * W), -1, W * W)
        for q in range(1, 2 ** k + 1, 2):            # odd forcings q <= 2^k
            t2 = (mu * ((q * c * inv) % (W * W)) - q * c) // (W * W)
            if (q * c) % mu:
                badq += t2 < 1
            else:                                    # an integer fixed point: a cycle of 3x + q
                cyc_q += 1
                cyc_bad += t2 != 0
check("W6", badq == 0 and cyc_q > 0 and cyc_bad == 0,
      f"for odd forcings 1 <= q <= 2^k, t_2 >= 1 exactly when mu does not divide q C_w; the {cyc_q} cases where it does are "
      "cycles of 3x + q, with t_2 = 0 (for example 11100 at q = 5)")
check("W7", all(c_max < 4 ** L for (L, _k), c_max in max_by_k.items()),
      "W^r > C_w already at r = 2, for every word at q = 1")

bad_field = period_ok = period_tot = 0
for L in range(2, 10):
    for bits in product((0, 1), repeat=L):
        B, M, W = word_BMW(bits, 1)
        mu = W - M
        if mu <= 1:
            continue
        d = mu // gcd(mu, B)
        if d > 1 and gcd(W, d) == 1:
            order, x = 1, W % d                      # multiplicative order of W mod d
            while x != 1 and order <= d:
                x = (x * W) % d
                order += 1
            r0 = (B // gcd(mu, B)) % d               # the repeating block of B / mu in base W, by long division
            rr, per = (r0 * W) % d, 1
            while rr != r0:
                rr = (rr * W) % d
                per += 1
            period_ok += x == 1 and per == order
            period_tot += 1
        rot = bits[1:] + bits[:1]                    # the start pin moved one stage
        Br, _, _ = word_BMW(rot, 1)
        bad_field += 2 * Br != 3 ** bits[0] * B + mu * bits[0]
        bad_field += gcd(B, mu) != gcd(Br, mu)
check("W8", bad_field == 0,
      "moving the start pin one stage carries the check by a unit: 2 B_w' = a_0 B_w + mu b_0, and gcd(B, mu) does not change")
check("W9", period_tot > 0 and period_ok == period_tot,
      f"the period of the scope residual is the order of W modulo d = mu / gcd(mu, B), which is the length of the repeating "
      f"block of B / mu written in base W ({period_tot} words)")
bad_comm = comm_tot = edge_tot = edge_diff = edge_law = 0
for L in range(2, 8):
    for bits in product((0, 1), repeat=L):
        B, M, W = word_BMW(bits, 1)
        mu = W - M
        if mu <= 1:
            continue
        a0, t = 3 ** bits[0], (-B) % mu
        if gcd(2 * W, mu) == 1:                      # both moves invertible modulo mu
            phase = lambda v: (pow(2, -1, mu) * a0 * v) % mu
            scope = lambda v: (pow(W, -1, mu) * v) % mu
            comm_tot += 1
            bad_comm += scope(phase(t)) != phase(scope(t))
        # The edge.  On B itself the phase move is affine, B -> 2^-1 (a_0 B + mu b_0); it is linear, and so commutes with
        # the scope move, only because the modulus is mu, which removes the offset.  To the modulus mu + 2 the two orders
        # differ by exactly 2^-1 mu b_0 (W^-1 - 1), computed here from the two composites.
        if bits[0]:
            n = mu + 2
            i2, iW = pow(2, -1, n), pow(W, -1, n)
            P = lambda v: (i2 * (3 * v + mu)) % n
            S = lambda v: (iW * v) % n
            diff = (S(P(B)) - P(S(B))) % n
            edge_tot += 1
            edge_diff += diff != 0
            edge_law += diff == (i2 * mu * (iW - 1)) % n
check("W10", bad_comm == 0 and comm_tot > 0 and edge_tot > 0 and edge_law == edge_tot and edge_diff > 0,
      f"the phase move (multiply by 2^-1 3^e0) and the scope move (multiply by W^-1) commute modulo mu ({comm_tot} words); "
      f"to the modulus mu + 2 the phase move keeps its offset and the two orders differ by 2^-1 mu (W^-1 - 1) in all "
      f"{edge_tot} cases, nonzero in {edge_diff}")
note("W9", "the repeating block is the repetend of section 6A (1/7 in base 10 is the same object)")
note("W10", "phase and scope are two commuting moves on one residue, an abelian lattice of rank two whose invariant is the reduced "
            "denominator; the heat plane (time, place) and the spectral plane (shift, order) are the manuscript's other two such pairs")
fixed = {m: [x for x in range(m) if (-1 - x) % m == x] for m in range(1, 201)}
check("W11", all(fixed[m] == [(m - 1) // 2] for m in range(1, 201, 2)) and all(fixed[m] == [] for m in range(2, 201, 2)),
      "the complement x -> -1-x has exactly one fixed residue modulo odd m, (m-1)/2, and none modulo even m (m = 1..200)")
comp = lambda x: -1 - x
defect = lambda q, x: (3 * comp(x) + q) - comp(3 * x + q)      # T(N(x)) - N(T(x)) for T(x) = 3x + q
xs = range(-40, 41)
check("W12", all(defect(1, x) == 0 for x in xs)
      and all(len({defect(q, x) for x in xs}) == 1 and defect(q, 0) == 2 * (q - 1) != 0 for q in range(3, 60, 2))
      and all((defect(q, 7) % m == 0) == ((2 * (q - 1)) % m == 0) for q in range(1, 60, 2) for m in range(1, 40))
      and defect(5, 0) % 3 != 0 and defect(5, 0) % 8 == 0,
      "the complement commutes with x -> 3x + q exactly at q = 1; at odd q != 1 the defect is the constant 2(q-1), "
      "which vanishes modulo m exactly when m divides 2(q-1) (q = 5: not modulo 3, yes modulo 8)")


# ======================================================================================
# I.  The index of a measure, read from its Hankel forms
# ======================================================================================
def shifted_hankel(m, N, s=0):
    """H_N^(s) = (m_{s+i+j})."""
    return [[m[s + i + j] for j in range(N)] for i in range(N)]


def n_minus(H):
    return inertia(H)[2]


def pairsum(p, q, kmax):
    """s_k = z^k + conj(z)^k for the roots of x^2 - p x + q (p = 2 Re z, q = |z|^2): rational, by recurrence."""
    s = [Fr(2), Fr(p)]
    for _ in range(2, kmax + 1):
        s.append(p * s[-1] - q * s[-2])
    return s[:kmax + 1]


def real_moments(reals, pairs, kmax):
    """Moments of real atoms (location, weight) together with conjugate pairs (p, q) of weight 1 each."""
    m = [sum(Fr(w) * Fr(v) ** k for v, w in reals) for k in range(kmax + 1)]
    for p, q in pairs:
        for k, sk in enumerate(pairsum(p, q, kmax)):
            m[k] += sk
    return m


# The block of a conjugate pair is derived from the pair's own form w u^2 + conj(w) conj(u)^2 (w = a + ib the weight,
# u = x + iy), in Gaussian rationals; it is not written down and compared with itself.
def pair_form(a, b, x, y):
    w, u = G(a, b), G(x, y)
    v = w * u * u + w.conj() * u.conj() * u.conj()
    assert v.b == 0
    return v.a


bad_blk = n_blk = 0
for a, b in [(1, 0), (2, 3), (-1, 4), (Fr(1, 2), Fr(3, 2)), (0, 5), (-3, -2)]:
    a, b = Fr(a), Fr(b)
    blk = [[2 * a, -2 * b], [-2 * b, -2 * a]]
    for x, y in product([Fr(-2), Fr(-1, 3), Fr(0), Fr(1), Fr(5, 2)], repeat=2):
        n_blk += 1
        bad_blk += pair_form(a, b, x, y) != blk[0][0] * x * x + 2 * blk[0][1] * x * y + blk[1][1] * y * y
    bad_blk += not (det(blk) == -4 * (a * a + b * b) < 0 and blk[0][0] + blk[1][1] == 0 and inertia(blk) == (1, 0, 1))
edge_zero = all(pair_form(0, 0, x, y) == 0 for x, y in product([Fr(-1), Fr(2)], repeat=2))        # w = 0: rank 0
edge_real = all(pair_form(3, 7, x, 0) == 6 * x * x for x in (Fr(-2), Fr(1, 2), Fr(4)))            # y = 0: rank 1, sign of a
check("I1", bad_blk == 0 and n_blk == 150 and edge_zero and edge_real,
      "a nonreal conjugate pair's form is the block [[2a, -2b], [-2b, -2a]] (150 exact evaluations): trace 0, determinant "
      "-4|w|^2 < 0 (eigenvalues +-2|w|), so exactly one negative and one positive direction for each pair, wherever it sits; edge: w = 0 gives "
      "rank 0 and a real atom gives rank 1 with the sign of a")
sup_cases = [   # (real atoms as (location, weight), pairs, number of atoms = rank, predicted negative index)
    ([(2, 1), (3, 1)], [(2, 2)], 4, 1),                    # two positive atoms and the pair 1 +- i
    ([(2, 1), (3, 1), (5, -1)], [], 3, 1),                 # one atom of negative weight
    ([(2, 1), (5, 1)], [(2, 2), (4, 5)], 6, 2),            # two positive atoms and the pairs 1 +- i, 2 +- i
]
bad_sup = bad_sat = 0
reached = []
for reals, pairs, rk, pred in sup_cases:
    m = real_moments(reals, pairs, 2 * rk + 4)
    seq = [n_minus(shifted_hankel(m, N)) for N in range(1, rk + 1)]
    bad_sup += max(seq) != pred
    reached.append(next(N for N, v in enumerate(seq, 1) if v == pred))
    # at the order of the rank the form is nonsingular with the full index; one order further it is singular, with
    # the same index and one null direction
    bad_sat += inertia(shifted_hankel(m, rk)) != (rk - pred, 0, pred) or inertia(shifted_hankel(m, rk + 1)) != (rk - pred, 1, pred)
check("I2", bad_sup == 0,
      "sup over N of the negative index of H_N = (atoms of negative weight) + (conjugate pairs): one pair gives 1, one "
      "negative atom gives 1, two pairs give 2 (exact inertia at every order up to the rank)")
note("I2", "the index is a property of the measure and not of an order; for the native measure the Riemann hypothesis is the statement that it is 0")
check("I3", bad_sat == 0,
      f"the index is complete at the order of the rank and the next order is singular with the same index and one null "
      f"direction; the orders at which the supremum is first reached are {reached}")
note("I3", "how far up the orders 1..rank each negative direction first appears is what the manuscript calls the postponement of cavitation")
m_neg_loc = real_moments([(2, 1), (3, 1), (-1, 1)], [], 14)        # positive weight at a negative location
m_neg_wt = real_moments([(1, -1), (2, 1), (5, 1)], [], 14)         # negative weight at a positive location
m_pair = real_moments([(2, 1), (3, 1)], [(2, 2)], 14)
check("I4", inertia(shifted_hankel(m_neg_loc, 3, 0)) == (3, 0, 0) and n_minus(shifted_hankel(m_neg_loc, 3, 1)) == 1
      and n_minus(shifted_hankel(m_neg_wt, 3, 0)) == 1 and n_minus(shifted_hankel(m_neg_wt, 3, 1)) == 1
      and n_minus(shifted_hankel(m_pair, 4, 0)) == 1 and n_minus(shifted_hankel(m_pair, 4, 1)) == 1,
      "a shift by one multiplies each weight by its location: it turns a positive atom at a negative location into a "
      "negative direction (0 -> 1), and leaves the index of a negative weight at a positive location (1) and of a "
      "conjugate pair (1) as they were")
# The shifted tower is built from the atoms as V^T diag(w z^(s+2)) V, never from the moment list the puncture reads.
atoms = [(Fr(2), Fr(1)), (Fr(3), Fr(1)), (Fr(5), Fr(1)), (Fr(7), Fr(1))]
m_at = real_moments(atoms, [], 20)
vdv = lambda N, s: [[sum(w * z ** (s + i + j) for z, w in atoms) for j in range(N)] for i in range(N)]
puncture = lambda H: [row[1:] for row in H[1:]]
bad_punc = n_punc = odd_is_puncture = 0
for s in range(3):
    for N in range(1, 6):
        B = puncture(shifted_hankel(m_at, N + 1, s))
        n_punc += 1
        bad_punc += vdv(N, s + 2) != B
        odd_is_puncture += vdv(N, s + 1) == B
toeplitz = lambda N: [[m_at[abs(i - j)] for j in range(N)] for i in range(N)]
check("I5", bad_punc == 0 and n_punc == 15 and odd_is_puncture == 0 and all(puncture(toeplitz(N + 1)) == toeplitz(N) for N in range(1, 6)),
      "H_N^(s+2), built from the atoms, is H_(N+1)^(s) with row and column 0 removed (15 cases): the second tower is the "
      "first with one coordinate dropped; edge: the shift by one is never the punctured block, and a Toeplitz matrix is "
      "fixed by the puncture with no shift at all")
note("I5", "the puncture is the [N+1] -> [N] puncture of the Hamming code of section 6A, and the interlacing below is the spectral "
           "form of its syndrome law s_a + s_b = (a+b)p: one law, drop a coordinate, in both")
m4 = real_moments([(2, 1), (5, 1)], [(2, 2), (4, 5)], 24)
seq4 = [n_minus(shifted_hankel(m4, N)) for N in range(1, 8)]
check("I6", all(n_minus(shifted_hankel(m4, N + 1)) - 1 <= n_minus(shifted_hankel(m4, N, 2)) <= n_minus(shifted_hankel(m4, N + 1))
                for N in range(1, 7)) and max(seq4) == 2,
      "interlacing under the puncture: n_-(H_(N+1)) - 1 <= n_-(H_N^(2)) <= n_-(H_(N+1)), N = 1..6, on a measure with two pairs")
check("I7", all(0 <= y - x <= 1 for x, y in zip(seq4, seq4[1:])) and seq4[-1] == 2,
      f"so the index climbs to its supremum by steps of at most one: {seq4} for N = 1..7")

# The inertia of a signed perturbation (Theorem 6, section 6B): for H positive definite,
#   n_-(H - V V^T) = #{eigenvalues of V^T H^-1 V above 1}  and  n_0(H - V V^T) = #{eigenvalues equal to 1},
# read exactly as the inertia of I - V^T H^-1 V.  Three scales of V, so the index takes more than one value.
gen = lcg(7)
A6 = rand_mat(gen, 6)
Hp = [[x + (6 if i == j else 0) for j, x in enumerate(row)] for i, row in enumerate(matmul(A6, transpose(A6)))]
V0 = [[Fr(next(gen) % 9 - 4, next(gen) % 3 + 1) for _ in range(3)] for _ in range(6)]
seen, bad_pert, twin_pert = set(), 0, 0
for scale in (Fr(1, 2), Fr(1), Fr(3)):
    V = [[scale * x for x in row] for row in V0]
    Hm = [[Hp[i][j] - sum(V[i][k] * V[j][k] for k in range(3)) for j in range(6)] for i in range(6)]
    HinvV = transpose([solve(Hp, [V[i][k] for i in range(6)]) for k in range(3)])
    M3 = matmul(transpose(V), HinvV)
    small = inertia([[(1 if i == j else 0) - M3[i][j] for j in range(3)] for i in range(3)])
    big = inertia(Hm)
    bad_pert += big[2] != small[2] or big[1] != small[1]
    twin_pert += big[2] != inertia(M3)[0]            # the twin: eigenvalues above 0 in place of above 1
    seen.add(big[2])
check("I8", inertia(Hp) == (6, 0, 0) and bad_pert == 0 and len(seen) > 1 and twin_pert > 0,
      f"n_-(H - V V^T) = number of eigenvalues of V^T H^-1 V above 1, and likewise for the null count (exact inertia, "
      f"three scales of V, indices {sorted(seen)}); the twin that counts eigenvalues above 0 fails")

# A Jacobi matrix cut at one site n (section 5.4):  <e_n, (z - J)^-1 e_n> = 1 / D_n(z),
#   D_n(z) = z - b_n - beta_(n-1)^2 g_L(z) - beta_n^2 g_R(z),
# g_L, g_R the boundary entries of the resolvents of the two pieces; and, counting eigenvalues above a,
#   N_J(a) = N_L(a) + N_R(a) + [D_n(a) < 0].
b_diag = [Fr(0), Fr(3, 10), Fr(-1, 4), Fr(-9, 10), Fr(-1, 2), Fr(-1), Fr(1, 20)]
beta = [Fr(4, 3), Fr(13, 10), Fr(1), Fr(4, 5), Fr(7, 9), Fr(3, 4)]
size, site = 7, 3
J = [[b_diag[i] if i == j else (beta[min(i, j)] if abs(i - j) == 1 else Fr(0)) for j in range(size)] for i in range(size)]
JL = [row[:site] for row in J[:site]]
JR = [row[site + 1:] for row in J[site + 1:]]
shift = lambda M, z: [[(z if i == j else 0) - M[i][j] for j in range(len(M))] for i in range(len(M))]
unit = lambda n, k: [Fr(int(i == k)) for i in range(n)]


def D_site(z):
    gL = solve(shift(JL, z), unit(site, site - 1))[site - 1]
    gR = solve(shift(JR, z), unit(size - site - 1, 0))[0]
    return z - b_diag[site] - beta[site - 1] ** 2 * gL - beta[site] ** 2 * gR


zs = [Fr(23, 10), Fr(-31, 10), Fr(7, 2), Fr(1, 3)]
check("I9", all(solve(shift(J, z), unit(size, site))[site] == 1 / D_site(z) for z in zs),
      f"<e_n, (z - J)^-1 e_n> = 1 / D_n(z) exactly, at {len(zs)} rational z (a 7 x 7 Jacobi matrix cut at site 3)")
above = lambda M, a: inertia(shift(M, a))[2]                 # a - M has a negative direction for each eigenvalue above a
levels = [Fr(k, 4) + Fr(1, 97) for k in range(-12, 13)]
counts = [(above(J, a), above(JL, a) + above(JR, a), D_site(a) < 0) for a in levels]
check("I10", all(nj == parts + int(neg) for nj, parts, neg in counts) and {neg for _, _, neg in counts} == {True, False},
      f"N_J(a) = N_L(a) + N_R(a) + [D_n(a) < 0] at {len(levels)} levels a, with the last term taking both values")
# The residue of 1 / D_n at a simple eigenvalue is the squared component of its eigenvector at the site.  The residue is
# chi_L(lambda) chi_R(lambda) / chi_J'(lambda) from the three exact characteristic polynomials; the eigenvector is mpmath's.
poly_at = lambda c, x: sum(mp.mpf(ck.numerator) / ck.denominator * x ** (len(c) - 1 - k) for k, ck in enumerate(c))
cJ, cL, cR = charpoly(J), charpoly(JL), charpoly(JR)
dJ = [ck * (len(cJ) - 1 - k) for k, ck in enumerate(cJ[:-1])]
E, Qv = mp.eigsy(mp.matrix([[mp.mpf(x.numerator) / x.denominator for x in row] for row in J]))
res_err = max(abs(poly_at(cL, E[k]) * poly_at(cR, E[k]) / poly_at(dJ, E[k]) - Qv[site, k] ** 2) for k in range(size))
check("I11", res_err < mp.mpf(10) ** -30 and abs(sum(Qv[site, k] ** 2 for k in range(size)) - 1) < mp.mpf(10) ** -40,
      f"the residue of 1 / D_n at each eigenvalue is the squared eigenvector component at the site (mpmath, 50 digits; "
      f"largest difference over the 7 eigenvalues {mp.nstr(res_err, 3)}); the residues sum to 1")


# The pin calculus: J_a P = (X - a) P on polynomials of degree below N.  J_a - J_b = (b - a) I, and the
# joint map (P, Q) -> J_a P + J_b Q has rank N + 1, so its kernel has dimension N - 1.
def mult_by_X_minus(a, N):
    M = [[Fr(0)] * N for _ in range(N + 1)]
    for j in range(N):
        M[j + 1][j] += 1
        M[j][j] -= a
    return M


pin_a, pin_b = Fr(3, 10), Fr(-17, 10)
ranks = {N: rank([ra + rb for ra, rb in zip(mult_by_X_minus(pin_a, N), mult_by_X_minus(pin_b, N))]) for N in (1, 2, 3, 5, 8)}
diff5 = [[x - y for x, y in zip(ra, rb)] for ra, rb in zip(mult_by_X_minus(pin_a, 5), mult_by_X_minus(pin_b, 5))]
check("I12", all(r == N + 1 for N, r in ranks.items())
      and diff5 == [[(pin_b - pin_a) if i == j else Fr(0) for j in range(5)] for i in range(6)]
      and rank([ra + rb for ra, rb in zip(mult_by_X_minus(pin_a, 5), mult_by_X_minus(pin_a, 5))]) == 5,
      f"two pins a != b: J_a - J_b = (b - a) I, and the joint map has rank N + 1 (kernel N - 1) for N = 1, 2, 3, 5, 8; "
      "twin: with the two pins equal the rank is N")


# ======================================================================================
# P.  The loop phase of a 3 x 3 Gram matrix
# ======================================================================================
def gram_det(a, b, c):
    """det of the Hermitian [[1, a, conj c], [conj a, 1, b], [c, conj b, 1]], in Gaussian rationals."""
    one = G(1)
    M = [[one, a, c.conj()], [a.conj(), one, b], [c, b.conj(), one]]
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


entries = [G(Fr(1, 2), Fr(1, 3)), G(Fr(-2, 5), Fr(1, 4)), G(0, Fr(3, 4)), G(Fr(3, 5), 0), G(Fr(-1, 7), Fr(-5, 8))]
bad_g = 0
for a, b, c in product(entries, repeat=3):
    lhs, loop = gram_det(a, b, c), a * b * c
    bad_g += lhs.b != 0 or lhs.a != 1 - a.n2() - b.n2() - c.n2() + 2 * loop.a
check("P1", bad_g == 0,
      "det G = 1 - |a|^2 - |b|^2 - |c|^2 + 2 Re(abc) (125 exact cases): the magnitudes do not decide the sign, and the "
      "phases enter only through the loop product abc")
note("P1", "abc is the holonomy of the loop 1 -> 2 -> 3 -> 1: what decides positivity is the relation the three attain together")
dmin = lambda r: 1 - 3 * r * r - 2 * r ** 3                       # the determinant at equal magnitudes r and loop phase pi
r34 = Fr(3, 4)
check("P2", 1 - r34 ** 2 == Fr(7, 16) and (3 * r34 ** 2 - 1) / (2 * r34 ** 3) == Fr(22, 27)
      and inertia([[Fr(1) if i == j else -r34 for j in range(3)] for i in range(3)]) == (2, 0, 1),
      "at |a| = |b| = |c| = 3/4 every 2 x 2 minor is 7/16 > 0, yet det >= 0 only when cos(arg abc) >= 22/27; at loop "
      "phase pi the form has inertia (2, 0, 1)")
grid = [Fr(i, 20) for i in range(21)]
check("P3", all(dmin(r) == (1 + r) ** 2 * (1 - 2 * r) for r in grid) and all((dmin(r) >= 0) == (r <= Fr(1, 2)) for r in grid)
      and dmin(Fr(51, 100)) < 0 and dmin(Fr(4, 7)) == Fr(-121, 343) and Fr(4, 7) ** 2 < Fr(1, 3),
      "the minimum over the loop phase is (1 + r)^2 (1 - 2r): every phase is admissible exactly when r <= 1/2; "
      "r = 51/100 already fails, and 1/sqrt 3 (where the threshold for cos crosses 0) is not the boundary: at "
      "r = 4/7 < 1/sqrt 3 the determinant is -121/343")
I2, PX, PZ = [[1, 0], [0, 1]], [[0, 1], [1, 0]], [[1, 0], [0, -1]]
XZ, ZX = matmul(PX, PZ), matmul(PZ, PX)
basis = [I2, PX, PZ, XZ]
hs_gram = [[sum(A[i][j] * B[i][j] for i in range(2) for j in range(2)) for B in basis] for A in basis]
check("P4", XZ == [[-x for x in row] for row in ZX] and hs_gram == [[2 * int(i == j) for j in range(4)] for i in range(4)],
      "the Pauli matrices X, Z represent (Z/2)^2 with a nonzero multiplier (XZ = -ZX), and the Hilbert-Schmidt Gram of "
      "{1, X, Z, XZ} is 2I: a nonzero class and a positive Gram hold together")
note("P4", "so a class that can only be displaced, never removed, is not thereby incompatible with positivity: the alternative "
           "'repairs or displaces' of section 6B does not collapse to one side")
ph = [G(Fr(3, 5), Fr(4, 5)), G(Fr(5, 13), Fr(-12, 13)), G(Fr(-8, 17), Fr(15, 17))]          # three unit phases
bad_gauge = 0
for a, b, c in product(entries[:3], repeat=3):
    a2, b2, c2 = a * ph[0] * ph[1].conj(), b * ph[1] * ph[2].conj(), c * ph[2] * ph[0].conj()
    p, p2 = a * b * c, a2 * b2 * c2
    bad_gauge += (p.a, p.b) != (p2.a, p2.b)
check("P5", bad_gauge == 0 and all(g.n2() == 1 for g in ph),
      "rephasing the three vectors changes a, b, c and leaves the loop product abc as it was (27 exact cases)")


# ======================================================================================
# L.  Laguerre, Hermite, and two heat-flow statements
# ======================================================================================
pderiv = lambda p: [k * p[k] for k in range(1, len(p))] or [Fr(0)]
peval = lambda p, x: sum(c * x ** k for k, c in enumerate(p))
padd = lambda p, q, s=1: [(p[k] if k < len(p) else 0) + s * (q[k] if k < len(q) else 0) for k in range(max(len(p), len(q)))]


def prem(a, b):
    a = [Fr(x) for x in a]
    while len(a) >= len(b) and any(a):
        f, sh = a[-1] / b[-1], len(a) - len(b)
        for i, y in enumerate(b):
            a[i + sh] -= f * y
        while len(a) > 1 and a[-1] == 0:
            a.pop()
    return a


def pgcd(a, b):
    a, b = [Fr(x) for x in a], [Fr(x) for x in b]
    while any(b):
        a, b = b, prem(a, b)
    return a


def real_roots(p):
    """Number of distinct real roots, by Sturm's theorem (exact)."""
    ch = [[Fr(x) for x in p], [Fr(x) for x in pderiv(p)]]
    while len(ch[-1]) > 1:
        r = prem(ch[-2], ch[-1])
        if not any(r):
            break
        ch.append([-x for x in r])
    changes = lambda s: (lambda t: sum(1 for u, v in zip(t, t[1:]) if u * v < 0))([x for x in s if x != 0])
    return changes([q[-1] * (-1) ** (len(q) - 1) for q in ch]) - changes([q[-1] for q in ch])


def laguerre(p):
    """The polynomial p'^2 - p p''."""
    d1 = pderiv(p)
    return padd(polymul(d1, d1), polymul(p, pderiv(d1)), -1)


cubic = [Fr(0), Fr(1), Fr(0), Fr(1)]                             # x (x^2 + 1)
check("L1", laguerre(cubic) == [1, 0, 0, 0, 3] and real_roots(cubic) == 1,
      "P = x(x^2 + 1): P'^2 - P P'' = 3x^4 + 1 > 0 on the whole line, and P has one real zero and the nonreal pair +-i: "
      "the first Laguerre inequality does not give real zeros")
sextic = polymul(polymul([Fr(-1), Fr(0), Fr(1)], [Fr(2), Fr(-2), Fr(1)]), [Fr(2), Fr(2), Fr(1)])   # (x^2-1)((x-1)^2+1)((x+1)^2+1)
lag6 = laguerre(sextic)
squarefree = len(pgcd(sextic, pderiv(sextic))) == 1               # then Sturm's distinct count is the full count
check("L2", squarefree and real_roots(sextic) == 2 and len(sextic) - 1 - real_roots(sextic) == 4,
      "F = (x^2 - 1)((x - 1)^2 + 1)((x + 1)^2 + 1), the product of two translates of x(x^2 + 1): 2 real and 4 nonreal zeros")
def product_laguerre(f, g):
    """L(fg) = g² L(f) + f² L(g)."""
    return padd(polymul(polymul(g, g), laguerre(f)), polymul(polymul(f, f), laguerre(g)))


def shifted(p, a):
    return [sum(c * comb(j, k) * a**(j-k) for j, c in enumerate(p) if j >= k)
            for k in range(len(p))]


def family_check(m):
    p = [Fr(0), Fr(1)]
    for j in range(1, m + 1):
        p = polymul(p, [Fr(4**j), Fr(0), Fr(1)])
    q = laguerre(p)
    a, b = shifted(p, -1), shifted(p, 1)
    even = polymul(a, b)
    # The analytic margin is proved in Prop. 5.5.4; these are exact controls.
    return (real_roots(p) == 1 and peval(q, Fr(0)) > 0
            and all(x*x*peval(q, x) >= peval(p, x)**2/12
                    for x in (Fr(1, 3), Fr(1), Fr(2), Fr(3), Fr(8), Fr(21)))
            and all(c == 0 for c in even[1::2])
            and laguerre(even) == product_laguerre(a, b)
            and real_roots(even) == 2)


check("L3", real_roots(lag6) == 0 and peval(lag6, Fr(0)) > 0
      and lag6 == product_laguerre(shifted(cubic, -1), shifted(cubic, 1))
      and all(family_check(m) for m in range(1, 5)),
      "strict Laguerre positivity can conceal arbitrarily many nonreal zeros, with one simple real zero "
      "or two in the even polynomial scene; exact product identities and root counts supplement the analytic margin")
note("L3", "the Laguerre inequalities of higher order and the orders at which a Hankel form first shows a pair (I3, I7) "
           "are two readings of one concealment: the first inequality is the first level of a hierarchy, and a pair it does "
           "not see is seen at a later level; pairing the two hierarchies index for index is not done here")


def hermite(m, t):
    """Physicists' H_m(t)."""
    h0, h1 = 1, 2 * t
    if m == 0:
        return h0
    for n in range(2, m + 1):
        h0, h1 = h1, 2 * t * h1 - 2 * (n - 1) * h0
    return h1


check("L4", all(hermite(2, Fr(y, 2)) == Fr(y) ** 2 - 2 for y in range(-4, 5)) and hermite(3, Fr(0)) == 0 and hermite(2, Fr(0)) != 0,
      "an m-fold heat zero unfolds locally as H_m(y/2): m = 2 gives y^2 - 2 (two zeros leaving the fold), and H_3 keeps a "
      "zero at the centre while H_2 does not")
note("L4", "odd multiplicity keeps a central real branch; even multiplicity splits wholly into pairs")
meet = lambda R, g0: g0 / 2 if R == 0 else -log(1 - 2 * R * g0) / (4 * R)
env = [meet(R, 1.0) for R in (0.0, 0.05, 0.2, 0.36)]
check("L5", all(x <= y for x, y in zip(env, env[1:])) and abs(env[0] - 0.5) < 1e-12 and abs(meet(1e-9, 1.0) - 0.5) < 1e-6,
      f"the meeting time s*(R) = -log(1 - 2 R g0) / (4R), with s*(0) = g0/2 as its limit, increases with the surrounding "
      f"repulsion R ({env[1]:.3f} at R = 0.05, {env[3]:.3f} at R = 0.36; floating point), so R_- <= R <= R_+ brackets it")
clA, clB = [Fr(13, 10), Fr(27, 10), Fr(-1, 2)], [Fr(101, 10), Fr(57, 5)]
cross = sum(a / (a - b) + b / (b - a) for a in clA for b in clB)
cross_twin = sum(a / (a - b) - b / (b - a) for a in clA for b in clB)
check("L6", cross == len(clA) * len(clB) and cross_twin != len(clA) * len(clB),
      f"the cross term of two clusters: sum over a in A, b in B of a/(a-b) + b/(b-a) = |A||B| = {cross} exactly; with the "
      f"sign flipped each term is (a+b)/(a-b) and the sum is {float(cross_twin):.4f}")


# ======================================================================================
# T.  The inverse of a tile's missing-generator product
# ======================================================================================
def product_coeffs(gens, K):
    """Dirichlet coefficients c(k), k <= K, of prod over g of (1 - g^-s)."""
    c = {1: 1}
    for g in gens:
        nc = dict(c)
        for k, v in c.items():
            if k * g <= K:
                nc[k * g] = nc.get(k * g, 0) - v
        c = nc
    return c


def ways_coeffs(gens, K):
    """Dirichlet coefficients d(k), k <= K, of prod over g of 1 / (1 - g^-s): the ways to write k as a product of generators."""
    d = {1: 1}
    for g in gens:
        nd = {}
        for k, v in d.items():
            kk = k
            while kk <= K:
                nd[kk] = nd.get(kk, 0) + v
                kk *= g
        d = nd
    return d


def convolution_is_delta(c, d, K):
    return all(sum(c.get(m, 0) * d.get(k // m, 0) for m in range(1, k + 1) if k % m == 0) == int(k == 1) for k in range(1, K + 1))


is_prime = lambda n: n >= 2 and all(n % r for r in range(2, int(n ** 0.5) + 1))
K_T = 200
outside = lambda S, K: [q for q in range(2, K + 1) if is_prime(q) and q not in S]
gens_sq = [p * p for p in (2, 3, 5)] + outside({2, 3, 5}, K_T)       # square-free tile {2, 3, 5}: generators p^2 and primes outside
c_sq, d_sq = product_coeffs(gens_sq, K_T), ways_coeffs(gens_sq, K_T)
c_rec, d_rec = inverse_by_recursion((), (2, 3, 5), K_T)       # the other route: the Dirichlet inverse by its recursion
check("T1", set(c_sq.values()) <= {-1, 0, 1} and -1 in c_sq.values() and all(v > 0 for v in d_sq.values())
      and convolution_is_delta(c_sq, d_sq, K_T)
      and all(c_sq.get(k, 0) == c_rec[k] and d_sq.get(k, 0) == d_rec[k] for k in range(1, K_T + 1)),
      "the missing-generator product of the square-free tile {2, 3, 5} has coefficients in {-1, 0, 1}; its inverse has "
      "nonnegative coefficients d(k), and c * d = delta exactly (k <= 200); d counted as the ways to write k as a product "
      "of generators agrees with d computed as the Dirichlet inverse by recursion")
check("T2", {k for k in range(1, K_T + 1) if all(vp(k, p) % 2 == 0 for p in (2, 3, 5))} == set(d_sq)
      and {4, 9, 36, 49} <= set(d_sq) and not ({2, 3, 8, 30} & set(d_sq)),
      "the support of d is the set of k with v_2, v_3, v_5 all even, primes outside the tile free (it is not the set coprime "
      "to 30: 4, 9, 36 are in it); positivity of the tile's measure at an ordinate would therefore ask for the whole family "
      "k * gamma, d(k) > 0, at once")
note("T2", "this is a weaker thing to exclude than 'no integer multiple of gamma is an ordinate': one missing k * gamma with d(k) > 0 closes the tile")
K_S = 60
full_23 = set(ways_coeffs(outside({2, 3}, K_S), K_S))              # full Euler tile {2, 3}: generators are the primes outside
sq_23 = set(ways_coeffs([4, 9] + outside({2, 3}, K_S), K_S))
check("T3", full_23 == {k for k in range(1, K_S + 1) if vp(k, 2) == 0 == vp(k, 3)} and len(full_23) == 20
      and sq_23 == {k for k in range(1, K_S + 1) if vp(k, 2) % 2 == 0 and vp(k, 3) % 2 == 0} and full_23 < sq_23
      and {4, 9, 36} <= sq_23 - full_23 and not ({2, 3, 8} & sq_23),
      f"the rule by tile type, against the support computed from the product (k <= 60): a full Euler factor at p gives "
      f"v_p = 0, a square-free factor gives v_p even; {len(full_23)} places for the full tile {{2, 3}}, {len(sq_23)} for the "
      "square-free one, which adds 4, 9, 36; 2, 3, 8 are in neither")
progression = {1 + 6 * n for n in range(10)}
check("T4", progression <= full_23 and progression <= sq_23 and not (progression & {2 * k for k in range(40)}) and 55 in progression,
      "the progression 1 + nQ, Q = 6 the product of the tile primes, n < 10, lies in both supports (v_2 = v_3 = 0 on it)")
gens_A, K_A = [2, 3], 3 ** 6
c_A, d_A = product_coeffs(gens_A, K_A), ways_coeffs(gens_A, K_A)
check("T5", all(v >= 0 for v in d_A.values()) and convolution_is_delta(c_A, d_A, K_A // max(gens_A)),
      "Theorem A, the arithmetic core: for C(s) = (1 - 2^-s)(1 - 3^-s), the inverse has d(k) >= 0 on the semigroup "
      f"generated by 2 and 3, and c * d = delta exactly (k <= {K_A // max(gens_A)}, below the truncation at {K_A})")
# With b_m = C(2m+2) a_m this is, entry by entry, the matrix identity
#     H_N(a) = sum over k of d(k) k^-2 D_k H_N(b) D_k,   (D_k)_ii = k^-2i,
# a nonnegative combination of congruences: positivity of every H_N(b) gives positivity of every H_N(a), with no
# assumption on the zeros.  (That positivity of the native tower is the Riemann hypothesis is Theorem R in section 5.3;
# the unconditional step along a vertical progression is Lemma A.0 in section 5.1.)
atoms_b = [(Fr(1), Fr(1, 3)), (Fr(2), Fr(1, 4)), (Fr(1), Fr(1, 9))]
N_A = 5
b_mom = [sum(w * t ** m for w, t in atoms_b) for m in range(2 * N_A)]


def transported(dcoef, flip=None):
    H = [[Fr(0)] * N_A for _ in range(N_A)]
    for k, dk in dcoef.items():
        s = -1 if k == flip else 1
        for i in range(N_A):
            for j in range(N_A):
                H[i][j] += s * Fr(dk, k ** (2 + 2 * i + 2 * j)) * b_mom[i + j]
    return H


in_A, in_b = inertia(transported(d_A)), inertia([[b_mom[i + j] for j in range(N_A)] for i in range(N_A)])
check("T6", in_b[2] == 0 and in_A[2] == 0,
      f"so a positive H_N(b) is carried to a positive H_N(a): H_5(b), from three atoms, has inertia {in_b}, and the "
      f"transported form has inertia {in_A} (exact); the sum over k fills the two null directions")
d_mut = dict(d_A)
d_mut[6] += 1
check("T7", not convolution_is_delta(c_A, d_mut, 6),
      "changed: with one inverse coefficient altered, c * d is no longer delta (the inverse is unique)")
check("T8", not ({6, 12} & full_23) and not ({6, 12} & set(ways_coeffs([2] + outside({2, 3}, K_S), K_S)))
      and {6, 12} <= set(ways_coeffs([2, 3] + outside({2, 3}, K_S), K_S)),
      "changed: 6 and 12 are outside the full tile's support, stay outside when the generator 2 alone is put back "
      "(3 is still missing), and enter when both are")
check("T9", inertia(transported(d_A, flip=1))[2] > 0,
      "changed: with the sign of the k = 1 term reversed the transported form has a negative direction: the nonnegativity "
      "of d is what carries positivity")
note("T9", "the lift on its native carrier (rank, the order-by-order transfer, an injected off-line pair, a signed multiplier) "
           "is L1 to L5 of scripts/verify_obstruction_transfer_exact.py, in the core run")


# ======================================================================================
# Z.  A pole structure and a valuation bound
# ======================================================================================
# F(s) = -zeta'(s) / (s (s - 1) zeta(s)) - 1/(s - 1)^2 + (1 + gamma)/(s - 1): removable at s = 1, simple pole at s = 0 with
# residue log 2 pi.  A pole of any order at 1 would make (s - 1) F(s) tend to a nonzero value or grow.
def F_pole(s):
    return -mp.zeta(s, derivative=1) / (s * (s - 1) * mp.zeta(s)) - 1 / (s - 1) ** 2 + (1 + mp.euler) / (s - 1)


eps = [mp.mpf(10) ** -k for k in (4, 6, 8, 10)]
at_one = [F_pole(1 + e) for e in eps]
check("Z1", abs(eps[-1] * at_one[-1]) < 1e-6 and abs(at_one[-1] - at_one[-2]) < 1e-6,
      f"F is holomorphic at s = 1: (s - 1) F(s) -> 0 and F(1 + e) settles, F(1) = {mp.nstr(at_one[-1], 10)} (mpmath, 50 digits)")
res0 = mp.mpf(10) ** -8 * F_pole(mp.mpf(10) ** -8)
check("Z2", abs(res0 - mp.log(2 * mp.pi)) < 1e-6,
      f"F has a simple pole at s = 0 with residue log 2 pi: s F(s) = {mp.nstr(res0, 10)} at s = 1e-8, log 2 pi = {mp.nstr(mp.log(2 * mp.pi), 10)}")


# U is the compositional inverse of l(X) = X + sum over j >= 1 of X^(p^2j) / p^j.  Then v_p([z^a] U) >= -(a - 1)/(p^2 - 1).
def U_coeffs(p, A):
    u = [Fr(0)] * (A + 1)
    u[1] = Fr(1)

    def power(coef, e):
        res = [Fr(0)] * (A + 1)
        res[0] = Fr(1)
        for _ in range(e):
            new = [Fr(0)] * (A + 1)
            for i in range(A + 1):
                if res[i]:
                    for j in range(1, A + 1 - i):
                        if coef[j]:
                            new[i + j] += res[i] * coef[j]
            res = new
        return res

    for k in range(2, A + 1):
        acc, j = u[k], 1
        while p ** (2 * j) <= k:
            acc += power(u, p ** (2 * j))[k] / Fr(p ** j)
            j += 1
        u[k] = -acc
    return u


def v_p(fr, p):
    num, den, v = fr.numerator, fr.denominator, 0
    while num % p == 0:
        v += 1
        num //= p
    while den % p == 0:
        v -= 1
        den //= p
    return v


for tag, p, A in (("Z3", 2, 16), ("Z4", 3, 27)):
    u = U_coeffs(p, A)
    nonzero = [a for a in range(1, A + 1) if u[a] != 0]
    slack = [v_p(u[a], p) + Fr(a - 1, p * p - 1) for a in nonzero]
    check(tag, all(s >= 0 for s in slack) and min(slack) == 0 and any(v_p(u[a], p) < 0 for a in nonzero),
          f"p = {p}: v_p([z^a] U) >= -(a - 1)/(p^2 - 1) for a <= {A} ({len(nonzero)} nonzero coefficients), with equality "
          f"at a = {[a for a, s in zip(nonzero, slack) if s == 0]}")

print(f"\n{sum(RESULTS)}/{len(RESULTS)} checks passed (exact rational arithmetic; I11, Z1, Z2 in mpmath at 50 digits, L5 in floating point)")
raise SystemExit(0 if all(RESULTS) else "a check FAILED")   # not an assert: python -O must not turn a failure into success
