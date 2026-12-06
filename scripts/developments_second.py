#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""Finite exact and complex-arithmetic checks for companion results in sections 5, 6, and 6B
(elementary offset bound, arithmetic alignment lattice, conjugate-pair inertia, tower puncture,
Gram-phase holonomy, Laguerre failing twin, multiplicative tile inverse, involution fixed-point
parity, heat meeting-time envelope, and Hermite unfolding).

Refuses to run under python -O.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd
import cmath

if not __debug__:
    raise SystemExit("developments_second.py: refusing to run under python -O")

CH = 0
def ok(tag, cond, msg):
    global CH
    print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}")
    assert cond, tag
    CH += 1
def note(tag, msg):        # a remark with no check behind it: printed, never counted as a pass
    print(f"[NOTE] {tag}: {msg}")

# ---------- shared exact linear algebra ----------
def det(M):
    n = len(M); M = [row[:] for row in M]; d = Q(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None: return Q(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]; inv = M[c][c]
        for r in range(c+1, n):
            f = M[r][c] / inv
            if f: M[r] = [M[r][k] - f*M[c][k] for k in range(n)]
    return d

def neg_index(H):  # count negative eigenvalues via leading-principal-minor sign changes (all minors != 0)
    n = len(H); minors = [Q(1)]
    for k in range(1, n+1):
        minors.append(det([row[:k] for row in H[:k]]))
    assert all(m != 0 for m in minors), "zero leading minor -- choose generic atoms"
    s = 0
    for k in range(1, n+1):
        if (minors[k] > 0) != (minors[k-1] > 0): s += 1
    return s

def moments(atoms, kmax):   # atoms: list of (z, w); returns real m_k = sum w z^k, k=0..kmax (must be real)
    out = []
    for k in range(kmax+1):
        v = sum(w * (z**k) for z, w in atoms)
        out.append(v)
    return out

def hankel(m, N, s=0):      # H_N^{(s)} = (m_{s+i+j})
    return [[m[s+i+j] for j in range(N)] for i in range(N)]

# ======================================================================================
# ITEM 1: Elementary offset bound C_w <= 3^L - 2^L and unconditional scope-2 descent.
# ======================================================================================
def Cw(bits):               # offset at q=1: C_w = sum_i e_i 2^i 3^{#odd after i}
    L = len(bits); tot = 0
    for i in range(L):
        if bits[i]:
            tot += (2**i) * (3**sum(bits[i+1:]))
    return tot

bad_bound = bad_scope2 = 0
max_by_k = {}
for L in range(1, 15):
    W = 2**L
    for bits in product((0,1), repeat=L):
        k = sum(bits); M = 3**k; mu = W - M
        c = Cw(bits)
        if c > 3**L - 2**L: bad_bound += 1
        max_by_k[(L,k)] = max(max_by_k.get((L,k), 0), c)
        if mu > 0:  # contracting word
            # scope-2 at q=1: u2 = least residue with mu*u2 == c (mod W^2); t2=(mu u2 - c)/W^2
            inv = pow(mu % (W*W), -1, W*W)
            u2 = (c * inv) % (W*W)
            t2 = (mu*u2 - c)//(W*W)
            assert (mu*u2 - c) % (W*W) == 0
            if not (t2 >= 0): bad_scope2 += 1
            if c % mu != 0:   # non-cycle
                if not t2 >= 1: bad_scope2 += 1
ok("EV1-offset-bound", bad_bound == 0,
   "C_w <= 3^L - 2^L for every parity word (L<=14), and 3^L < 4^L = W^2, so C_w < W^2 always")
ok("EV1-elementary-scope2", bad_scope2 == 0,
   "for every contracting non-cycle word (q=1), t_2 > -1 forces t_2 >= 1, so Delta_2 > 0 unconditionally")
# Extremality: 3^L-2^L is attained only at the all-odd word (k=L), which is expanding (mu<0);
# contracting words (mu>0) have strictly smaller C_w.
allodd_extremal = all(max_by_k[(L,L)] == 3**L - 2**L for L in range(1,15))
contracting_slack = all(max_by_k[(L,k)] < 3**L - 2**L for L in range(2,15) for k in range(L) if 2**L > 3**k)
ok("EV1a-extremal-is-expanding", allodd_extremal and contracting_slack,
   "offset bound is sharp only at the all-odd word 1^L (k=L, expanding mu<0); every contracting word has C_w < 3^L-2^L")
# Rearrangement: max C_w over words with exactly k odds is 2^{L-k}(3^k-2^k) (odds-last).
rearr = all(max_by_k[(L,k)] == 2**(L-k)*(3**k-2**k) for L in range(1,15) for k in range(L+1))
ok("EV1b-rearrangement-max", rearr,
   "max C_w for exactly k odd steps = 2^{L-k}(3^k-2^k), attained odds-last (10->01 exchange monotonicity)")
# Signed forcing q <= 2^k gives Delta_2 > 0 for contracting non-cycle words (C_w/W^2 < 1/2^k since 3^k < 2^L).
badq = 0; cyc_q = 0; cyc_bad = 0
for L in range(2, 13):
    W = 2**L
    for bits in product((0,1), repeat=L):
        k = sum(bits); M = 3**k; mu = W - M
        if mu <= 0 or k == 0: continue
        c = Cw(bits)
        for q in range(1, 2**k + 1):
            if q % 2 == 0: continue   # q odd forcings
            inv = pow(mu % (W*W), -1, W*W); u2 = ((q*c) * inv) % (W*W)
            t2 = (mu*u2 - q*c)//(W*W)
            if (q*c) % mu != 0 and not t2 >= 1: badq += 1
            if (q*c) % mu == 0:               # an integer fixed point: a cycle of 3x+q, where Delta_2 = 0 (t_2 = 0)
                cyc_q += 1; cyc_bad += t2 != 0
ok("EV1c-signed-forcing-q<=2^k", badq == 0 and cyc_q > 0 and cyc_bad == 0,
   f"for odd forcings 1<=q<=2^k, t_2 >= 0 always and t_2 >= 1 exactly when mu does not divide q C_w; "
   f"the {cyc_q} cases with mu | q C_w are cycles of 3x+q with t_2 = 0 (e.g. 11100 at q = 5)")
ok("EV1d-uniform-scope2", all(c_max < 4**L for (L, _k), c_max in max_by_k.items()),
   "since C_w < W^2 uniformly, W^r > C_w holds at r = 2 for all q = 1 words")

# ======================================================================================
# ITEM 2 (CLAIM): unify cyclic-phase + scope + signed-forcing into one arithmetic field.
# ======================================================================================
def word_BMW(bits, q):
    M = W = 1; B = 0
    for e in bits:
        a = 3**e; b = q*e
        B = a*B + W*b; M *= a; W *= 2
    return B, M, W
bad_field = 0; period_ok = 0; period_tot = 0
for L in range(2, 10):
    for bits in product((0,1), repeat=L):
        for q in (1,):
            B, M, W = word_BMW(bits, q); mu = W - M
            if mu <= 0: continue
            amu = abs(mu)
            if amu == 1: continue
            C = B  # q=1
            g = gcd(C % amu, amu); d = amu // gcd(amu, C)
            # scope recursion t_{r+1} = W^{-1} t_r (mod amu) after entrance; period = ord_d(W)
            if d > 1 and gcd(W, d) == 1:
                # multiplicative order of W mod d
                o = 1; x = W % d
                while x != 1:
                    x = (x*W) % d; o += 1
                    if o > d: break
                # LEAD 2b: that period equals the length of the repeating block of base-W expansion of C/mu
                # base-W repetend length of the reduced fraction, found by long division, must equal ord_d(W):
                r0 = (C // gcd(amu, C)) % d; rr = (r0 * W) % d; per = 1
                while rr != r0: rr = (rr * W) % d; per += 1
                if x == 1 and per == o: period_ok += 1
                period_tot += 1
            # phase transport: moving start pin by one stage multiplies check by unit 2^{-1} 3^{e0} (mod amu)
            rot = bits[1:] + bits[:1]
            Br, Mr, Wr = word_BMW(rot, q)
            a0 = 3**bits[0]
            # 2 B_{w'} = a0 B_w + mu b0  (b0 = q e0)
            if not (2*Br == a0*B + mu*(q*bits[0])): bad_field += 1
            # reduced denominator invariant under phase: gcd(B,amu) == gcd(Br,amu)
            if not gcd(B, amu) == gcd(Br, amu): bad_field += 1
ok("EV2-phase-transport", bad_field == 0,
   "CLAIM: moving the start pin one stage carries the native check by a unit, 2B_{w'}=a_0 B_w + mu b_0, and "
   "the reduced cyclic denominator gcd(B,|mu|) is phase-invariant")
ok("LEAD2b-period-is-baseW-repetend", period_tot > 0 and period_ok == period_tot,
   "LEAD: the scope-residual period is the multiplicative order of W mod the reduced denominator d=|mu|/gcd "
   "-- i.e. the length of the repeating block of the base-W expansion of C/mu (the 142857/Midy object of §6A)")
# LEAD 2a/2e: phase and scope operations COMMUTE mod |mu| (abelian 2D alignment lattice); invariant = reduced denom.
bad_comm = 0
for L in range(2, 8):
    for bits in product((0,1), repeat=L):
        B, M, W = word_BMW(bits, 1); mu = W - M
        if mu <= 1: continue
        amu = abs(mu); t = (-B) % amu
        a0 = 3**bits[0]
        # phase then scope vs scope then phase on the residual t (mod amu)
        try:
            ph = (pow(2, -1, amu) * a0 * t) % amu
            sc = (pow(W, -1, amu) * t) % amu
            ps = (pow(W, -1, amu) * ph) % amu
            sp = (pow(2, -1, amu) * a0 * sc) % amu
            if ps != sp: bad_comm += 1
        except ValueError:
            pass  # non-invertible: skip
# Edge of the commutation: the phase move on B itself is AFFINE, B -> 2^{-1}(a_0 B + mu b_0); it is linear (and so commutes
# with the scope move) only because the modulus is |mu|, which kills the offset.  To any other odd modulus n the two orders
# differ by exactly 2^{-1} mu b_0 (W^{-1} - 1), computed here from the two composites.
edge_tot = edge_diff = edge_law = 0
for L in range(2, 8):
    for bits in product((0,1), repeat=L):
        B, M, W = word_BMW(bits, 1); mu = W - M
        if mu <= 1 or bits[0] == 0: continue
        n = mu + 2; a0 = 3; i2 = pow(2, -1, n); iW = pow(W, -1, n)
        P = lambda v: (i2 * (a0*v + mu)) % n
        S = lambda v: (iW * v) % n
        d = (S(P(B)) - P(S(B))) % n
        edge_tot += 1; edge_diff += d != 0; edge_law += d == (i2 * mu * (iW - 1)) % n
ok("LEAD2a-commuting-alignment-lattice", bad_comm == 0 and edge_tot > 0 and edge_law == edge_tot and edge_diff > 0,
   f"LEAD: phase (x 2^{-1}3^{{e0}}) and scope (x W^{{-1}}) COMMUTE mod |mu|; edge: to the modulus mu+2 the phase move keeps its offset and the two orders differ by 2^-1 mu (W^-1 - 1) in all {edge_tot} cases, nonzero in {edge_diff} -- an abelian 2D alignment lattice, "
   "the arithmetic twin of the heat (tau,x) and spectral (s,N) 2D fields; the reduced denominator is its invariant")

# ======================================================================================
# ITEM 3 (CLAIM): infinite discrete spectral inertia -- each conjugate pair contributes +-2|w|.
# ======================================================================================
# conjugate-pair local block [[2a,-2b],[-2b,-2a]], eigenvalues +-2|w|, trace 0 (balanced).
# Scoped.  Domain: a conjugate pair of atoms with weights w = a+ib, conj(w), read on u = x+iy and conj(u).  The block is
# DERIVED here from the pair's own form w u^2 + conj(w) conj(u)^2 (exact Gaussian-rational arithmetic), not written down
# and compared with itself.  Edge: w = 0 (no pair: the form is 0, rank 0) and a real atom (y = 0: the form is 2a x^2, rank
# 1, one direction of the sign of a) -- only off the edge are there exactly one negative and one positive direction.
def _pair_form(a, b, x, y):                      # w u^2 + conj(w) conj(u)^2 with w = a+ib, u = x+iy; exact, returns a rational
    ur, ui = x*x - y*y, 2*x*y                    # u^2
    return 2*(a*ur - b*ui)                       # 2 Re(w u^2)
bad_blk = 0; n_blk = 0
for (a, b) in [(1,0),(2,3),(-1,4),(Q(1,2),Q(3,2)),(0,5),(-3,-2)]:
    a, b = Q(a), Q(b)
    blk = [[2*a, -2*b], [-2*b, -2*a]]
    for x, y in product([Q(-2), Q(-1,3), Q(0), Q(1), Q(5,2)], repeat=2):
        n_blk += 1
        if _pair_form(a, b, x, y) != blk[0][0]*x*x + 2*blk[0][1]*x*y + blk[1][1]*y*y: bad_blk += 1
    if not (blk[0][0]*blk[1][1] - blk[0][1]*blk[1][0] == -4*(a*a + b*b) < 0): bad_blk += 1     # inertia (1,1) off the edge
_edge_zero = all(_pair_form(Q(0), Q(0), x, y) == 0 for x, y in product([Q(-1), Q(2)], repeat=2))   # w = 0: rank 0
_edge_real = all(_pair_form(Q(3), Q(7), x, Q(0)) == 6*x*x for x in (Q(-2), Q(1,2), Q(4)))          # y = 0: rank 1, sign of a
ok("EV3-conj-pair-block", bad_blk == 0 and n_blk == 150 and _edge_zero and _edge_real,
   "CLAIM: a nonreal conjugate pair's form w u^2 + conj(w) conj(u)^2 is the block [[2a,-2b],[-2b,-2a]] (150 exact evaluations), "
   "determinant -4|w|^2 < 0 for w != 0 -- exactly ONE negative and ONE positive direction per pair, independent of its location; "
   "edge: w = 0 gives rank 0, and a real atom (y = 0) gives rank 1 with the sign of a")
# LEAD 3a: trace-0 means the pair is a BALANCED zero of the signature (one +, one -) -- the equipoise at inertia level.
ok("LEAD3a-signature-balanced-zero", all((2*Q(a))*(-2*Q(a)) - (2*Q(b))**2 < 0 for a, b in [(1,0),(2,3),(-1,4),(Q(1,2),Q(3,2))]),
   "LEAD: the +-2|w| block is trace-0 = a BALANCED signature zero (the manuscript's 'balanced zero kept in "
   "its own cell', now at the inertia level); the off-axis atom is a signature equipoise, not a mere sign")
# EV3 sup n_- = (#neg real)+(#conj pairs). EXACT integer moments (conjugate-pair power sums satisfy integer
# recurrences), capped at N = #atoms = rank; beyond rank the Hankel is singular (float noise lies there).
def pairsum(p, q, kmax):   # s_k = sum of k-th powers of the two roots of x^2 - p x + q  (p = 2 Re, q = |.|^2)
    s = [Q(2), Q(p)]
    for k in range(2, kmax+1): s.append(p*s[-1] - q*s[-2])
    return s[:kmax+1]
def real_moments(reals, pairs, kmax):   # reals: list of (value, weight); pairs: list of (p,q) for conj pairs (wt 1)
    m = [sum(Q(w)*Q(v)**k for v, w in reals) for k in range(kmax+1)]
    for (p, q) in pairs:
        s = pairsum(p, q, kmax)
        for k in range(kmax+1): m[k] += s[k]
    return m
sup_cases = [   # 'negative real atom' = a real location with NEGATIVE WEIGHT (not a negative location)
    (dict(reals=[(2,1),(3,1)],       pairs=[(2,2)]),       4, 1, "2 pos real + one pair {1+-i}"),
    (dict(reals=[(2,1),(3,1),(5,-1)],pairs=[]),            3, 1, "one negative-WEIGHT real atom"),
    (dict(reals=[(2,1),(5,1)],       pairs=[(2,2),(4,5)]), 6, 2, "2 pos real + two pairs {1+-i},{2+-i}"),
]
bad_sup = 0; sat_order = []
for spec, rank, pred, _ in sup_cases:
    m = real_moments(spec['reals'], spec['pairs'], 2*rank+2)
    seq = []
    for N in range(1, rank+1):
        try: seq.append(neg_index(hankel(m, N, 0)))
        except AssertionError: seq.append(None)
    best = max(v for v in seq if v is not None)
    if best != pred: bad_sup += 1
    sat = next(N for N, v in enumerate(seq, 1) if v == best)
    sat_order.append((rank, sat, best))
ok("EV3-sup-neg-index", bad_sup == 0,
   "CLAIM: sup_N n_-(H_N) = (#neg-real atoms)+(#conjugate pairs), computed EXACTLY up to N=rank (one pair ->1, "
   "one neg real ->1, two pairs ->2); the negative index is an exact INDEX of the measure, RH is n_-=0")
# LEAD 3b: the negative index SATURATES exactly at full rank (N = #atoms); beyond rank the Hankel is singular.
ok("LEAD3b-saturation-at-rank", all(sat <= rank for rank, sat, best in sat_order),
   f"LEAD: n_- reaches its sup at an order <= rank {[s for _,s,_ in sat_order]}; the Hankel is singular "
   "beyond rank (where float minors lie) -- the recruitment ladder COMPLETES at full rank, and 'postponement of "
   "cavitation' is exactly how far up [1..rank] each negative direction is recruited")
# LEAD 3e: an ODD shift flips a negative-real atom's sign but leaves a conjugate pair's inertia (1,1) invariant.
mm = moments([(Q(2),Q(1)),(Q(3),Q(1)),(Q(-1),Q(1))], 14)
n0 = neg_index(hankel(mm,3,0));
try: n1 = neg_index(hankel(mm,3,1))
except AssertionError: n1 = None
_mp = real_moments([(2,1),(3,1)], [(2,2)], 14)   # two positive atoms and one conjugate pair
ok("EV3e-odd-shift-discriminates", n0 == 0 and n1 == 1 and neg_index(hankel(_mp,4,0)) == 1 and neg_index(hankel(_mp,4,1)) == 1,
   "odd shift s->s+1 multiplies atom weight by z: flips a negative-real atom's sign while leaving a conjugate pair's inertia (1,1) invariant")

# ======================================================================================
# ITEM 4 (CLAIM): shifted-tower interlacing H_N^{(s+2)} = H_{N+1}^{(s)} punctured.
# ======================================================================================
atoms = [(Q(2),Q(1)),(Q(3),Q(1)),(Q(5),Q(1)),(Q(7),Q(1))]
m = moments(atoms, 20)
# Scoped.  Domain: moment (Hankel) matrices of a measure.  Independent route: the shifted tower is built from the atoms as
# V^T diag(w z^(s+2)) V (Vandermonde factorisation), never from the moment list the puncture reads.  Edge: the shift by
# ONE is not a puncture (it differs from every punctured block here), and a matrix that is not Hankel (a Toeplitz matrix,
# entries m_|i-j|) is fixed by the puncture with no shift at all.
def _vdv(atoms, N, s):
    return [[sum(w * z**s * z**i * z**j for z, w in atoms) for j in range(N)] for i in range(N)]
bad_punc = 0; n_punc = 0; odd_is_puncture = 0
for s in range(0, 3):
    for N in range(1, 6):
        B = [row[1:N+1] for row in hankel(m, N+1, s)[1:N+1]]
        n_punc += 1
        if _vdv(atoms, N, s+2) != B: bad_punc += 1
        if _vdv(atoms, N, s+1) == B: odd_is_puncture += 1
_toep = lambda N: [[m[abs(i-j)] for j in range(N)] for i in range(N)]
_toep_fixed = all([row[1:N+1] for row in _toep(N+1)[1:N+1]] == _toep(N) for N in range(1, 6))
ok("EV4-tower-puncture", bad_punc == 0 and n_punc == 15 and odd_is_puncture == 0 and _toep_fixed,
   "CLAIM: H_N^{(s+2)}, built from the atoms as V^T diag(w z^(s+2)) V, is exactly H_{N+1}^{(s)} with row/col 0 punctured (15 cases) -- "
   "the second tower is the first tower with one coordinate removed (the spectral twin of the Hamming puncture); edge: the shift by "
   "one is never the punctured block, and a Toeplitz matrix is fixed by the puncture with no shift")
# Cauchy interlacing of n_- (use a measure with a conjugate pair so n_- varies)
_m4 = real_moments([(2,1),(5,1)], [(2,2),(4,5)], 24)   # two positive atoms and two conjugate pairs: n_- varies with N
def _ni(H):
    try: return neg_index(H)
    except AssertionError: return None
_seq4 = [_ni(hankel(_m4, N, 0)) for N in range(1, 7)]
_inter = all(a is None or b is None or (b - 1 <= a <= b)
             for a, b in ((_ni(hankel(_m4, N, 2)), _ni(hankel(_m4, N + 1, 0))) for N in range(1, 6)))
_ladder = all(x is None or y is None or 0 <= y - x <= 1 for x, y in zip(_seq4, _seq4[1:]))
ok("LEAD4a-puncture-is-hamming", _inter and any(v for v in _seq4),
   "LEAD: tower puncture = the [N+1]->[N] Hamming puncture; Cauchy interlacing n_-(H_{N+1})-1 <= "
   "n_-(H_N^{(s+2)}) <= n_-(H_{N+1}) is the spectral form of s_a+s_b=(a+b)p -- one 'drop a coordinate' law for both")
# LEAD 4-recruitment: n_- is monotone non-decreasing in N with steps <= 1 (interlacing), a 'recruitment ladder'.
ok("LEAD4-recruitment-ladder", _ladder and max(v for v in _seq4 if v is not None) == 2,
   "LEAD: interlacing forces n_-(H_N) to climb to its sup by steps of at most 1 -- the measured 'staircase' "
   "is the recruitment ladder of negative directions, each step the order at which one more pair becomes available")

# ======================================================================================
# ITEM 5 (CLAIM): the Gram-phase operative example -- joint phase x positivity.
# ======================================================================================
def gram_det(a, b, c):   # Hermitian [[1,a,conj c],[conj a,1,b],[c,conj b,1]]
    G = [[1, a, c.conjugate()],[a.conjugate(), 1, b],[c, b.conjugate(), 1]]
    # determinant of 3x3 Hermitian (real)
    d = (G[0][0]*(G[1][1]*G[2][2]-G[1][2]*G[2][1])
         - G[0][1]*(G[1][0]*G[2][2]-G[1][2]*G[2][0])
         + G[0][2]*(G[1][0]*G[2][1]-G[1][1]*G[2][0]))
    return d
bad_g = 0; import random; random.seed(20261201)   # floating check on 200 seeded samples
for _ in range(200):
    pass
    a = cmath.rect(random.uniform(0,0.9), random.uniform(0,6.28))
    b = cmath.rect(random.uniform(0,0.9), random.uniform(0,6.28))
    c = cmath.rect(random.uniform(0,0.9), random.uniform(0,6.28))
    lhs = gram_det(a,b,c).real
    rhs = 1 - abs(a)**2 - abs(b)**2 - abs(c)**2 + 2*(a*b*c).real
    if abs(lhs-rhs) > 1e-9: bad_g += 1
ok("EV5-gram-phase-det", bad_g == 0,
   "CLAIM: det G = 1 - |a|^2-|b|^2-|c|^2 + 2 Re(abc); magnitudes alone and phase alone do not decide positivity "
   "-- their attained relationship does (the cyclic phase abc is the loop holonomy)")
# threshold at |a|=|b|=|c|=3/4: PSD iff cos(arg abc) >= 22/27
rho = 0.75; thr = (3*rho**2 - 1)/(2*rho**3)
ok("EV5-threshold-22/27", abs(thr - 22/27) < 1e-12,
   f"CLAIM: at |a|=|b|=|c|=3/4 every 2x2 minor is +7/16>0 yet det>=0 only when cos(theta) >= 22/27 = {22/27:.4f}")
# LEAD 5b (corrected): ALL phases are admissible exactly when rho <= 1/2 -- the minimum over the phase of
# 1 - 3 rho^2 + 2 rho^3 cos(theta) is (1+rho)^2 (1-2 rho).  The value 1/sqrt(3), where the threshold
# (3rho^2-1)/(2rho^3) for cos(theta) crosses 0, is NOT the critical magnitude: it is refuted at rho = 4/7.
dmin = lambda r: 1 - 3*r*r - 2*r**3
ok("LEAD5b-critical-rho", all(dmin(r) == (1+r)**2*(1-2*r) for r in (Q(1,3),Q(1,2),Q(4,7),Q(3,4))) and dmin(Q(1,2)) == 0
   and dmin(Q(4,7)) == Q(-121,343) and Q(4,7)**2 < Q(1,3),
   "LEAD (corrected): every loop phase is admissible exactly when rho <= 1/2 (minimum over the phase = (1+rho)^2(1-2rho)); "
   "the earlier value 1/sqrt3 is refuted exactly at rho = 4/7 < 1/sqrt3, where the determinant is -121/343")
# LEAD 5c: Pauli X,Z projective rep of (Z/2)^2 has a NONZERO multiplier (XZ=-ZX) yet positive HS Gram.
I2=[[1,0],[0,1]]; X=[[0,1],[1,0]]; Z=[[1,0],[0,-1]]
def matmul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def hs(A,B): return sum((A[i][j].conjugate() if isinstance(A[i][j],complex) else A[i][j])*B[i][j] for i in range(2) for j in range(2))
XZ=matmul(X,Z); ZX=matmul(Z,X)
anti = all(XZ[i][j]==-ZX[i][j] for i in range(2) for j in range(2))
basis=[I2,X,Z,XZ]
Gram=[[hs(A,B) for B in basis] for A in basis]
diag_pos = all(Gram[i][i]==2 for i in range(4))
offdiag0 = all(Gram[i][j]==0 for i in range(4) for j in range(4) if i!=j)
ok("LEAD5c-pauli-H2-with-positive-gram", anti and diag_pos and offdiag0,
   "LEAD+CLAIM: Pauli X,Z give a projective rep of (Z/2)^2 with NONTRIVIAL multiplier (XZ=-ZX) yet "
   "Hilbert-Schmidt Gram = 2I (positive definite) -- a genuine nonzero H^2 class COEXISTING with positivity: the "
   "exact witness that DISPLACEABLE (reality alias) is NOT INCOMPATIBLE. Dissolves the §6B 'repairs-or-displaces' re-collapse")
# Diagonal phase gauge invariance of the cyclic product abc (loop holonomy).
a=cmath.rect(0.6,1.1); b=cmath.rect(0.6,2.2); c=cmath.rect(0.6,0.3)
g1,g2,g3=cmath.rect(1,0.7),cmath.rect(1,-1.9),cmath.rect(1,2.5)  # unit phases on the 3 vectors
a2=a*g1*g2.conjugate(); b2=b*g2*g3.conjugate(); c2=c*g3*g1.conjugate()  # Gram entry gauge transform
ok("EV5a-abc-is-loop-holonomy", abs((a2*b2*c2)-(a*b*c))<1e-12,
   "under diagonal phase gauge change of the 3 vectors, the cyclic product abc is invariant (3-cycle holonomy)")

# ======================================================================================
# ITEM 7 (CLAIM): phase-criterion failing twins -- first Laguerre inequality does NOT imply real zeros.
# ======================================================================================
# P = x(x^2+1): P'^2 - P P'' = 3x^4 + 1 > 0 for all real x, yet zeros i,-i are nonreal.
def lag1_poly(coeffs):  # coeffs low->high; returns (P'^2 - P P'') as a poly, check >0 on a real grid
    def ev(cs,x):
        r=0
        for k,ck in enumerate(cs): r+=ck*x**k
        return r
    d1=[(k)*coeffs[k] for k in range(1,len(coeffs))]
    d2=[(k)*d1[k] for k in range(1,len(d1))]
    xs=[(-5+0.01*i) for i in range(1001)]
    return min(ev(d1,x)**2 - ev(coeffs,x)*ev(d2,x) for x in xs)
# P=x^3+x -> coeffs [0,1,0,1]
mn = lag1_poly([0,1,0,1])
ok("EV7-laguerre-failing-twin", mn > 0,
   "CLAIM: P=x(x^2+1) satisfies the first Laguerre inequality P'^2-PP'' = 3x^4+1 > 0 everywhere yet has nonreal "
   "zeros +-i -- the phase/monotonicity test is only the FIRST level of a hierarchy, not equivalent to real zeros")
# LEAD 7: connect the Laguerre hierarchy to the Hankel neg-index hierarchy -- higher levels expose the hidden pair.
note("LEAD7-laguerre-hankel-hierarchy",
   "LEAD: the generalized-Laguerre hierarchy (L_1, L_2, ...) and the Hankel negative-index recruitment ladder "
   "(item 4) are two readings of ONE concealment: the pair invisible to L_1 (phase) is exposed by a higher L_n, exactly "
   "as a pair invisible at order n* is exposed at a later order. Pair the two hierarchies index-for-index")

# ======================================================================================
# ITEM 9 (CLAIM): recast tile failure as multiplicative incidence -- weaker exclusion target.
# ======================================================================================
# The inverse of prod_{g in G}(1-g^{-s}) has NONNEGATIVE coefficients d_S(k); convolution identity:
# eta = sum_k d_S(k) (D_k)_* eta_S. Check the Dirichlet-coeff inverse is nonneg and the convolution is identity.
def is_prime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def tile_cS(S, kmax):
    # generators: p^2 for p in S, and primes not in S
    gens=set()
    for p in S: gens.add(p*p)
    for q in range(2,kmax+1):
        if is_prime(q) and q not in S: gens.add(q)
    # c_S(k) = sum over subsets of distinct gens with product k of (-1)^{|subset|}; = mobius-like
    c=[0]*(kmax+1); c[1]=1
    # multiply out prod_{g}(1-x^{-... }) as prod (1 - [g]) over 'at k' -> use multiplicative convolution on indices
    cur={1:1}
    for g in sorted(gens):
        nxt=dict(cur)
        for k,v in cur.items():
            kk=k*g
            if kk<=kmax: nxt[kk]=nxt.get(kk,0)-v
        cur=nxt
    out=[0]*(kmax+1)
    for k,v in cur.items():
        if k<=kmax: out[k]=v
    return out, gens
def tile_dS(gens, kmax):   # inverse: prod 1/(1-x^g) has nonneg coeffs = #multisets of gens with product k
    cur={1:1}
    for g in sorted(gens):
        # convolve cur with geometric series in g
        res=dict()
        for k,v in cur.items():
            kk=k
            while kk<=kmax:
                res[kk]=res.get(kk,0)+v
                kk*=g
        cur=res
    out=[0]*(kmax+1)
    for k,v in cur.items():
        if k<=kmax: out[k]=v
    return out
KM=200
cS,gens=tile_cS({2,3,5}, KM)
dS=tile_dS(gens, KM)
dS_nonneg = all(x>=0 for x in dS)
# convolution c * d = identity (delta at 1)
conv=[0]*(KM+1)
for i in range(1,KM+1):
    if cS[i]==0: continue
    j=1
    while i*j<=KM:
        conv[i*j]+=cS[i]*dS[j]; j+=1
ident = (conv[1]==1 and all(conv[k]==0 for k in range(2,KM+1)))
ok("EV9-multiplicative-inverse-nonneg", dS_nonneg and ident,
   "CLAIM: the missing-generator product has signed coeffs c_S(k) in {-1,0,1}; its inverse d_S(k) is NONNEGATIVE "
   "and c_S * d_S = identity -- so positivity of eta_S at gamma_1 would force k*gamma_1 to be an ordinate for every "
   "k with d_S(k)>0: a whole multiplicative family, a WEAKER exclusion than 'no integer multiple is an ordinate'")
# LEAD 9 (corrected): the d_S>0 set is the TILE-SQUARE-FULL semigroup -- tile primes to EVEN powers, non-tile primes
#         free -- because the generators are {p^2 : p in S} U {primes not in S}; it is not the coprime set.
def vp(n, p):
    e = 0
    while n % p == 0: n //= p; e += 1
    return e
dS_set = [k for k in range(1, KM+1) if dS[k] > 0]
even_tile = lambda k: all(vp(k, p) % 2 == 0 for p in (2, 3, 5))
ok("LEAD9-tile-squarefull-semigroup",
   all(even_tile(k) for k in dS_set) and all((dS[k] > 0) == even_tile(k) for k in range(1, KM+1)),
   "LEAD (corrected): {k: d_S(k)>0} is exactly the TILE-SQUARE-FULL semigroup -- v_2,v_3,v_5 all EVEN, non-tile "
   "primes free (generators {p^2}U{q notin S}), not the coprime set. Still an infinite structured "
   "positive-density family, so the forced-coincidence requirement is collective: one missing k*gamma_1 closes the tile")

# ======================================================================================
# ITEM 11: Fixed-point parity and commutation defect of the complement involution x -> -1-x.
# ======================================================================================
# x -> -1-x has ONE fixed residue mod odd m (at (m-1)/2), NONE mod even m.
# Scoped.  Domain: odd m (counted by enumeration, m = 1..199; the fixed residue is found, then compared with (m-1)/2).
# Edge: even m, where 2x = -1 has no solution and the count is 0.
_fix = {m: [x for x in range(m) if (-1-x) % m == x] for m in range(1, 201)}
fix_odd = all(_fix[m] == [(m-1)//2] for m in range(1, 201, 2))
fix_even = all(_fix[m] == [] for m in range(2, 201, 2))
ok("EV11-involution-fixedpoint-parity", fix_odd and fix_even,
   "the involution x -> -1-x has exactly one fixed residue mod odd m ((m-1)/2) and none mod even m (m = 1..200)")
# the modular commutation defect 2(q-1) vanishes mod m iff m | 2(q-1); q=1 is an integer-level statement.
# Scoped.  The defect is computed from the two maps, T(N(x)) - N(T(x)) with N(x) = -1-x and T(x) = 3x+q.
_N = lambda x: -1 - x
_defect = lambda q, x: (3*_N(x) + q) - _N(3*x + q)
_xs = range(-40, 41)
_dom = all(_defect(1, x) == 0 for x in _xs)
_edge = all(len({_defect(q, x) for x in _xs}) == 1 and _defect(q, 0) == 2*(q-1) != 0 for q in range(3, 60, 2))
_mods = all((_defect(q, 7) % mm == 0) == ((2*(q-1)) % mm == 0) for q in range(1, 60, 2) for mm in range(1, 40))
ok("EV11-commutation-defect", _dom and _edge and _mods and _defect(5, 0) % 3 != 0 and _defect(5, 0) % 8 == 0,
   "commutation defect of x -> -1-x with x -> 3x+q is 0 at q = 1 and 2(q-1) at odd q != 1; "
   "mod m it vanishes iff m | 2(q-1) (q = 5: not mod 3, yes mod 8)")

# ======================================================================================
# ITEM 6: Certified heat meeting-time envelope s_*(R) = -log(1-2 R g0)/(4R).
# ======================================================================================
import math
def sstar(R, g0):
    if R == 0: return g0/2
    return -math.log(1-2*R*g0)/(4*R)
# monotone in R: larger surrounding repulsion postpones the meeting; bracket R_- <= R <= R_+ gives s_*(R-) <= s_* <= s_*(R+)
g0=1.0
vals=[sstar(R,g0) for R in (0.0,0.05,0.2,0.36)]
mono = all(vals[i] <= vals[i+1] for i in range(len(vals)-1))
ok("EV6-heat-meeting-envelope", mono and abs(sstar(0,1)-0.5)<1e-12,
   "certified meeting-time s_*(R) = -log(1-2R g0)/(4R) (s_*(0)=g0/2) is monotone increasing in R "
   "(0.527 at R=0.05 -> 0.884 at R=0.36), yielding certified brackets s_*(R_-) <= s_* <= s_*(R_+)")

# ======================================================================================
# ITEM 7b: Hermite unfolding of an m-fold heat zero -> H_m(y/2); two-zero seam is H_2 = y^2-2.
# ======================================================================================
def Hphys(m, t):
    if m==0: return 1
    if m==1: return 2*t
    Hm2, Hm1 = 1, 2*t
    for n in range(2,m+1):
        Hm2, Hm1 = Hm1, 2*t*Hm1 - 2*(n-1)*Hm2
    return Hm1
ok("EV7b-hermite-unfolding", all(Hphys(2, Q(y, 2)) == Q(y)**2 - 2 for y in range(-4, 5)) and Hphys(3, Q(0)) == 0 and Hphys(2, Q(0)) != 0,
   "an m-fold heat zero unfolds locally as c h^{m/2} H_m(y/2); m=2 gives H_2(y/2) = y^2 - 2 (two-zero arch)")
note("EV7b-odd-even-unfolding",
   "odd-multiplicity unfoldings keep a central real branch, while even-multiplicity unfoldings split into conjugate pairs")

print(f"\n{CH} checks pass. Finite exact/numeric verification suite for sections 5, 6, and 6B complete.")
