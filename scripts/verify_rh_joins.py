#!/usr/bin/env python3
"""Join checks: the manuscript's relations taken together with classical results and companion realizations (sections 2, 4A, 5, 6A).

Each block states one join, checks it, and carries a control that can fail.
Run:  python3 -B scripts/verify_rh_joins.py      (needs mpmath; prints only; writes nothing)
"""
import itertools
import math
import sys
from fractions import Fraction

if not __debug__:
    raise SystemExit("verify_rh_joins.py: refusing to run under python -O")

import mpmath as mp

mp.mp.dps = 30
out = []


def ok(tag, cond, msg):
    out.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + tag + ": " + msg)


def a_b(b, n):
    """Jump of the Euclid residual (floor(y) mod b) at y = n: +1 off the class b|n, -(b-1) on it."""
    return 1 - b if n % b == 0 else 1


def eta_series(b, s):
    """sum_n a_b(n) n^-s without using zeta: the first N = 3000 b terms directly, then the tail by the
    elementary Euler-Maclaurin formula for sum_{n>N} n^-s; the divergent pieces N^(1-s)/(s-1) of the two
    tails cancel because the weights a_b sum to zero over a period."""
    N = 3000 * b
    head = mp.fsum(a_b(b, n) * mp.power(n, -s) for n in range(1, N + 1))

    def reg_tail(M):  # sum_{n>M} n^-s  minus  M^(1-s)/(s-1)
        t = -mp.power(M, -s) / 2
        rising = s  # (s)_{2r-1}
        for r in range(1, 11):
            t += mp.bernoulli(2 * r) / mp.factorial(2 * r) * rising * mp.power(M, -s - 2 * r + 1)
            rising *= (s + 2 * r - 1) * (s + 2 * r)
        return t

    return head + reg_tail(N) - mp.power(b, 1 - s) * reg_tail(N // b)


# ----------------------------------------------------------------------------------------------------------
# J1. Two readers, one meeting: the pole of zeta is the single common point of the 2-dial and the 3-dial.
# ----------------------------------------------------------------------------------------------------------
bounded = all(0 <= sum(a_b(b, n) for n in range(1, N + 1)) <= b - 1 for b in (2, 3, 5, 6, 10) for N in range(1, 400))
ok("J1a", bounded, "partial sums of a_b stay in [0, b-1] (b = 2,3,5,6,10; N < 400): the series converges for Re s > 0")
s0 = mp.mpc("0.5", "3")
d2 = abs(eta_series(2, s0) - (1 - mp.power(2, 1 - s0)) * mp.zeta(s0))
d3 = abs(eta_series(3, s0) - (1 - mp.power(3, 1 - s0)) * mp.zeta(s0))
ok("J1b", d2 < 1e-12 and d3 < 1e-12, f"(1 - b^(1-s)) zeta(s) = sum a_b(n) n^-s at s = 1/2 + 3i: errors {mp.nstr(d2, 3)}, {mp.nstr(d3, 3)}")
worst2 = mp.mpf(0)
least3 = mp.mpf(10)
agree35 = mp.mpf(0)
agree_h = mp.mpf(0)
lib_dev = []
for k in (1, 2, 3):
    sk = mp.mpc(1, 2 * mp.pi * k / mp.log(2))
    e2 = eta_series(2, sk)
    e3 = eta_series(3, sk)
    e5 = eta_series(5, sk)
    z3 = e3 / (1 - mp.power(3, 1 - sk))
    z5 = e5 / (1 - mp.power(5, 1 - sk))
    worst2 = max(worst2, abs(e2))
    least3 = min(least3, abs(e3))
    agree35 = max(agree35, abs(z3 - z5))
    agree_h = max(agree_h, abs(z3 - (mp.zeta(sk, 2) + 1)))  # Hurwitz route: zeta(s,2) = zeta(s) - 1
    lib_dev.append(abs(mp.zeta(sk) - z3))
ok("J1c", worst2 < 1e-25 and least3 > 0.05 and agree35 < 1e-25 and agree_h < 1e-25,
   f"at 1 + 2 pi i k/log 2 (k = 1,2,3) the 2-reader's series vanishes (max {mp.nstr(worst2, 3)}), the 3-reader's does not "
   f"(min {mp.nstr(least3, 4)}); zeta there is returned by the 3-reader, the 5-reader and a Hurwitz route, agreeing to {mp.nstr(max(agree35, agree_h), 3)}")
sg = mp.mpc(1, 10)
generic = abs(mp.zeta(sg) - eta_series(3, sg) / (1 - mp.power(3, 1 - sg)))
s3pt = mp.mpc(1, 2 * mp.pi / mp.log(3))
at3 = abs(mp.zeta(s3pt) - eta_series(2, s3pt) / (1 - mp.power(2, 1 - s3pt)))
# J1g is version-robust: it passes only when the independent (Hurwitz) route matches the 3-reader value at the three
# points, and it reports whether this mpmath's own zeta agrees there or not (mpmath 1.3.0 continues zeta through the
# alternating series -- the 2-reader only -- and is off at exactly those points; a later version may be exact there).
lib_off = min(lib_dev) > 1e-8
lib_exact = max(lib_dev) < 1e-20
ok("J1g", agree_h < 1e-25 and generic < 1e-25 and at3 < 1e-25 and (lib_off or lib_exact),
   f"Observed (mpmath {mp.__version__}): at 1 + 2 pi i k/log 2 the 3-reader value matches an independent Hurwitz route to {mp.nstr(agree_h, 3)}; "
   + (("the library's zeta, which continues through the alternating series (the 2-reader only), is off by "
       + ", ".join(mp.nstr(d, 3) for d in lib_dev) + f" at those three points and exact elsewhere (generic point {mp.nstr(generic, 3)}, "
       f"3-dial point {mp.nstr(at3, 3)}): one reader is blind on its own lattice") if lib_off else
      ("the library's zeta agrees there too (deviations " + ", ".join(mp.nstr(d, 3) for d in lib_dev)
       + f"; generic point {mp.nstr(generic, 3)}, 3-dial point {mp.nstr(at3, 3)}): this mpmath does not continue through the 2-reader alone")))
worst3 = max(abs(eta_series(3, 1 + 2j * mp.pi * m / mp.log(3))) for m in (1, 2))
least2 = min(abs(eta_series(2, 1 + 2j * mp.pi * m / mp.log(3))) for m in (1, 2))
ok("J1d", worst3 < 1e-12 and least2 > 0.05,
   f"at 1 + 2 pi i m/log 3 (m = 1,2) the roles swap: 3-reader {mp.nstr(worst3, 3)}, 2-reader >= {mp.nstr(least2, 4)}")
res = max(abs(eta_series(b, mp.mpf(1)) - mp.log(b)) for b in (2, 3, 5, 6, 10))
ok("J1e", res < 1e-12, f"sum a_b(n)/n = log b for b = 2,3,5,6,10 (max error {mp.nstr(res, 3)}): residue of zeta at 1 is log b / log b = 1 in every reader")
s1 = 1 + 2j * mp.pi / mp.log(2)
ok("J1-control", abs(1 - mp.power(4, 1 - s1)) < 1e-25 and abs(1 - mp.power(3, 1 - s1)) > 0.1,
   "commensurable pair (2,4): both factors vanish at 1 + 2 pi i/log 2, so that pair cannot exclude a pole there; (2,3) can")
ok("J1f", all((2 ** a) % 2 == 0 and (3 ** b) % 2 == 1 for a in range(1, 200) for b in range(0, 200)),
   "2^a != 3^b (a >= 1) by parity alone: 'exactly one meeting' of the two dials is the odd/even distinction")

# ----------------------------------------------------------------------------------------------------------
# J2. One object: residual of Z ->> Z/m  =  jump law a_m  =  Nyman-Beurling function rho_{1/m}.
# ----------------------------------------------------------------------------------------------------------
ok("J2a", all((n % m) - ((n - 1) % m) == a_b(m, n) for m in range(2, 8) for n in range(1, 400)),
   "d(floor(y) mod m) = sum a_m(n) delta_n for m = 2..7: 'part = minus complement' is the jump law of the Euclid residual")


def frac(x):
    return x - math.floor(x)


xs = [Fraction(p, q) for q in (7, 11, 13, 30, 97) for p in range(1, q)]
ok("J2b", all(frac(1 / (m * x)) - frac(1 / x) / m == Fraction(math.floor(1 / x) % m, m) for m in range(2, 8) for x in xs),
   f"{{1/(mx)}} - {{1/x}}/m = (floor(1/x) mod m)/m exactly at {len(xs)} rationals, m = 2..7")
s2 = mp.mpc("0.7", "2")
m3 = 3


def blk(k):
    return mp.fsum((j % m3) * (mp.power(k * m3 + j, -s2) - mp.power(k * m3 + j + 1, -s2)) for j in range(1, m3 + 1))


lhs = eta_series(m3, s2) / (m3 * s2)  # Abel summation turns sum (n mod m)(n^-s - (n+1)^-s) into sum a_m(n) n^-s
abel = abs(mp.fsum(blk(k) for k in range(2000)) - mp.fsum(a_b(m3, n) * mp.power(n, -s2) for n in range(1, 6001)) + (6000 % m3) * mp.power(6001, -s2))
rhs = (mp.mpf(1) / m3 - mp.power(m3, -s2)) * mp.zeta(s2) / s2
ok("J2c", abs(lhs - rhs) < 1e-18 and abel < 1e-25,
   f"Mellin transform of rho_(1/3) on (0,1) = (1/3 - 3^-s) zeta(s)/s at s = 0.7 + 2i (error {mp.nstr(abs(lhs - rhs), 3)}; Abel step exact to {mp.nstr(abel, 3)})")

# ----------------------------------------------------------------------------------------------------------
# J3. Continuation through the section residual {x}; the trivial zeros are zeros of the complement r -> 1 - r.
# ----------------------------------------------------------------------------------------------------------
s3 = mp.mpc("0.5", "14.134725141734693790")


def piece(n):
    n = mp.mpf(int(n))
    return ((n + 1) ** (1 - s3) - n ** (1 - s3)) / (1 - s3) + n * ((n + 1) ** (-s3) - n ** (-s3)) / s3


val = s3 / (s3 - 1) - s3 * mp.nsum(piece, [1, mp.inf])
ok("J3a", abs(val - mp.zeta(s3)) < 1e-9 and abs(val) < 1e-8,
   f"zeta(s) = s/(s-1) - s int_1^inf {{x}} x^(-s-1) dx at the first zero: |value| = {mp.nstr(abs(val), 3)}")
x0 = mp.mpf(3) / 10
ok("J3b", all(abs(mp.bernpoly(k, 1 - x0) - (-1) ** k * mp.bernpoly(k, x0)) < 1e-25 for k in range(0, 13)),
   "B_k(1 - x) = (-1)^k B_k(x), k <= 12: the complement of the residual")
ok("J3c", all(abs(mp.zeta(-n) + mp.bernoulli(n + 1) / (n + 1)) < 1e-20 for n in range(1, 13))
   and all(abs(mp.zeta(-2 * n)) < 1e-20 for n in range(1, 7)),
   "zeta(-n) = -B_(n+1)/(n+1); zeta(-2n) = 0 because B_(2n+1) = 0: zeros of that reader")
ok("J3-control", abs(mp.zeta(0) + mp.mpf(1) / 2) < 1e-25, "zeta(0) = -1/2 is not a zero: B_1 = -1/2 is the sawtooth's own jump")

# ----------------------------------------------------------------------------------------------------------
# J4. Nyman-Beurling distance, and the constant sum 1/|rho|^2 = 2 sigma_1 (the linear Li coefficient).
# ----------------------------------------------------------------------------------------------------------
EG = mp.euler


def vas_V(h, k):
    return mp.fsum(frac(Fraction(m * h, k)) * mp.cot(mp.pi * m / k) for m in range(1, k))


def gram_formula(h, k):
    g = math.gcd(h, k)
    h, k = h // g, k // g
    v = (mp.log(2 * mp.pi) - EG) / 2 * (mp.mpf(1) / h + mp.mpf(1) / k) + mp.mpf(k - h) / (2 * h * k) * mp.log(mp.mpf(h) / k) \
        - mp.pi / (2 * h * k) * (vas_V(h, k) + vas_V(k, h))
    return v / g


def gram_direct(a, b, R=3000):
    """int_0^inf {t/a}{t/b} t^-2 dt by exact pieces up to T = lcm*R, plus mean/T for the tail."""
    L = a * b // math.gcd(a, b)
    T = L * R
    pts = sorted(set(list(range(a, T + 1, a)) + list(range(b, T + 1, b))))
    total = mp.mpf(min(a, b)) / (a * b)
    for u, v in zip(pts[:-1], pts[1:]):
        i, j = u // a, u // b
        total += mp.mpf(v - u) / (a * b) - (mp.mpf(i) / b + mp.mpf(j) / a) * mp.log(mp.mpf(v) / u) + i * j * (mp.mpf(1) / u - mp.mpf(1) / v)
    # mean of {t/a}{t/b} over one period
    per = sorted(set([0] + list(range(a, L + 1, a)) + list(range(b, L + 1, b))))
    mean = mp.mpf(0)
    for u, v in zip(per[:-1], per[1:]):
        i, j = u // a, u // b
        mean += (mp.mpf(v) ** 3 - mp.mpf(u) ** 3) / (3 * a * b) - (mp.mpf(i) / b + mp.mpf(j) / a) * (mp.mpf(v) ** 2 - mp.mpf(u) ** 2) / 2 + i * j * (v - u)
    mean /= L
    return total + mean / T


errs = [abs(gram_formula(h, k) - gram_direct(h, k)) for (h, k) in ((1, 1), (1, 2), (2, 3), (3, 5), (4, 6))]
vas_ok = max(errs) < 1e-5
ok("J4a", vas_ok, f"Vasyunin's cotangent formula for int_0^inf {{1/(hx)}}{{1/(kx)}} dx agrees with direct integration at 5 pairs (max diff {mp.nstr(max(errs), 3)})")
C_BURNOL = 2 + EG - mp.log(4 * mp.pi)
if vas_ok:
    mp.mp.dps = 60
    NB = 96
    G = mp.matrix(NB, NB)
    for i in range(1, NB + 1):
        for j in range(i, NB + 1):
            G[i - 1, j - 1] = G[j - 1, i - 1] = gram_formula(i, j)
    c = mp.matrix([(mp.log(a) + 1 - mp.euler) / a for a in range(1, NB + 1)])
    dvals = {}
    for N in (1, 2, 3, 6, 12, 24, 48, 96):
        sol = mp.lu_solve(G[:N, :N], c[:N])
        dvals[N] = 1 - mp.fsum(sol[i] * c[i] for i in range(N))
    mp.mp.dps = 30
    seq = [dvals[N] for N in (1, 2, 3, 6, 12, 24, 48, 96)]
    # J4b scoped.  Decreasing is by nesting (the spans grow), recorded, not the content.  Domain: the content is that the indicator of
    # (0,1) stays at positive distance from every finite span (d_N^2 > 0).  Edge: a target that IS in a span -- rho_2 itself: its
    # distance to span{rho_a : a <= N} must be positive at N = 1 and zero (to working precision) from N = 2 on.
    c2 = mp.matrix([gram_formula(a, 2) for a in range(1, 4)])
    d2_rho2 = [gram_formula(2, 2) - mp.fsum(mp.lu_solve(G[:N, :N], c2[:N])[i] * c2[i] for i in range(N)) for N in (1, 2, 3)]   # at 30 digits
    ok("J4b", all(x > 0 for x in seq) and all(seq[i] > seq[i + 1] for i in range(len(seq) - 1)) and d2_rho2[0] > 1e-3 and abs(d2_rho2[1]) < 1e-25 and abs(d2_rho2[2]) < 1e-25,
       "domain: d_N^2 = dist^2(indicator of (0,1), span{rho_a : a <= N}) stays positive at every N read (decreasing by nesting): "
       + ", ".join(f"N={N}: {mp.nstr(dvals[N], 6)}" for N in (1, 2, 3, 6, 12, 24, 48, 96))
       + f"; edge: the target rho_2, which lies in the span from N = 2 on, has distance^2 {mp.nstr(d2_rho2[0], 4)}, {mp.nstr(d2_rho2[1], 3)}, {mp.nstr(d2_rho2[2], 3)} at N = 1, 2, 3")
    print("     measured d_N^2 * log N: " + ", ".join(f"N={N}: {mp.nstr(dvals[N] * mp.log(N), 6)}" for N in (6, 12, 24, 48, 96))
          + f"   | Burnol's lower-bound constant 2 + gamma - log 4 pi = {mp.nstr(C_BURNOL, 10)}")
    ratios = {N: dvals[N] * mp.log(N) / C_BURNOL for N in (12, 24, 48, 96)}
    print("[RECORD] J4c: d_N^2 log N / (2 + gamma - log 4 pi) = "
          + ", ".join(f"{mp.nstr(ratios[N], 5)} (N={N})" for N in (12, 24, 48, 96))
          + f" -- a measurement, not a check (no band is asserted); {'the value at N = 48 is below 1, so the asymptotic constant is not a lower bound at finite N' if ratios[48] < 1 else 'all values are at least 1 here'}")
mp.mp.dps = 25
ZEROS = [mp.zetazero(n).imag for n in range(1, 161)]
mp.mp.dps = 30
tcut = (ZEROS[-1] + mp.zetazero(161).imag) / 2
nsmooth = tcut / (2 * mp.pi) * mp.log(tcut / (2 * mp.pi * mp.e)) + mp.mpf(7) / 8
delta = nsmooth - len(ZEROS)
head = mp.fsum(2 / (mp.mpf(1) / 4 + g * g) for g in ZEROS)
tail = (mp.log(tcut / (2 * mp.pi)) + 1) / (mp.pi * tcut) + 2 * delta / tcut ** 2
ok("J4d", abs(head + tail - C_BURNOL) < 2e-6,
   f"sum over zeros of 1/|rho|^2 = {mp.nstr(head + tail, 9)} (160 zeros + smooth tail) = 2 sigma_1 = 2 + gamma - log 4 pi = {mp.nstr(C_BURNOL, 9)}")
ok("J4-control", abs(head - C_BURNOL) > 1e-3, "without the tail the 160-zero sum misses the constant by more than 1e-3 (the check can fail)")

# ----------------------------------------------------------------------------------------------------------
# J5. Section 4A's (1 + chi_q)(1 - chi_d) is a two-bit syndrome projector; worked pair (q,d) = (3,23).
# ----------------------------------------------------------------------------------------------------------
def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(n + 1) if sieve[i]]


PR = primes_upto(20000)
cells = {(1, 1): 0, (1, -1): 0, (-1, 1): 0, (-1, -1): 0}
ident = True
proj = True
for p in PR:
    if p in (2, 3, 23):
        continue
    cq, cd = legendre(p, 3), legendre(p, 23)
    cells[(cq, cd)] += 1
    ident = ident and (1 + cq - cd - cq * cd == (1 + cq) * (1 - cd))
    proj = proj and ((1 + cq) * (1 - cd) // 4 == (1 if (cq, cd) == (1, -1) else 0))
# J5a scoped.  Domain: character values in {+1, -1} (primes not dividing 3 * 23): (1 + chi_q)(1 - chi_d) takes only the values
# 0 and 4 and equals 4 [cell (+1, -1)].  Edge: a ramified value chi = 0 -- at n = 15 (chi_3(15) = 0, chi_23(15) = -1, the
# characters extended multiplicatively) the product is 2, outside {0, 4}: the projector reading holds only off the ramified primes.
def jac(n, p):
    return 0 if n % p == 0 else legendre(n, p)
edge5 = (1 + jac(15, 3)) * (1 - jac(15, 23))
ok("J5a", ident and proj and edge5 == 2,
   f"domain: on all {sum(cells.values())} primes < 20000 off 2, 3, 23 the product (1 + chi_q)(1 - chi_d) is 0 or 4 and equals 4 [cell (+1, -1)]; "
   f"edge: at n = 15 (chi_3 = 0, a ramified value) it is {edge5}, not a projector value; cell counts {cells}")
sums = [sum(1 for p in PR if p not in (2, 3, 23)),
        sum(legendre(p, 3) for p in PR if p not in (2, 3, 23)),
        sum(legendre(p, 23) for p in PR if p not in (2, 3, 23)),
        sum(legendre(p, 3) * legendre(p, 23) for p in PR if p not in (2, 3, 23))]
had = {(1, 1): sums[0] + sums[1] + sums[2] + sums[3], (1, -1): sums[0] + sums[1] - sums[2] - sums[3],
       (-1, 1): sums[0] - sums[1] + sums[2] - sums[3], (-1, -1): sums[0] - sums[1] - sums[2] + sums[3]}
print(f"[RECORD] J5h: the four character sums {sums[1:]} and the four cell counts are exchanged by the 4x4 Hadamard matrix "
      f"({all(had[k] == 4 * cells[k] for k in cells)}) -- not a check: H^2 = 4 I applied to the same counts")
# J5b: the cells against Chebotarev / Dirichlet -- each cell should hold a quarter of the primes; predeclared bound 3 binomial sd
Ntot = sum(cells.values()); sd = (Ntot * 3 / 16) ** 0.5
worst5 = max(abs(v - Ntot / 4) for v in cells.values())
ok("J5b", worst5 < 3 * sd, f"each of the four cells holds a quarter of the {Ntot} primes (Dirichlet/Chebotarev): largest deviation {worst5:.1f} against 3 sd = {3 * sd:.1f}")
print("[RECORD] J5c: (q,d) = (3,23): d = 7 mod 16, q = 3 mod 8, q | d+1, chi_d(2) = chi_d(q) = +1 -- "
      f"{23 % 16 == 7 and 3 % 8 == 3 and (23 + 1) % 3 == 0 and legendre(2, 23) == 1 and legendre(3, 23) == 1}; not a check: arithmetic facts of two fixed numbers")

# ----------------------------------------------------------------------------------------------------------
# J6. Bose/Fermi: inert weight 1 - chi_d(p^h) = 2[h odd]; valuation density; parity-check equivalence.
# ----------------------------------------------------------------------------------------------------------
bf = True
for p in (2, 3, 5, 7, 23):
    odd = sum(Fraction(1, p ** h) for h in range(1, 400, 2))
    allh = sum(Fraction(1, p ** h) for h in range(0, 400))
    bf = bf and abs(odd - Fraction(p, p * p - 1)) < Fraction(1, 10 ** 60) and abs(odd / allh - Fraction(1, p + 1)) < Fraction(1, 10 ** 60)
    bf = bf and Fraction(1, p - 1) - Fraction(1, p * p - 1) == Fraction(p, p * p - 1)
# J6a scoped.  Domain: x = 1/p < 1 -- the odd-h share of the geometric series is x/(1+x) (exact fractions, 400 terms, tail < p^-400).
# Edge: x = 1 (the seam |x| = 1) -- the partial sums no longer converge: the odd-h sum to H grows as H/2, and its share tends to 1/2
# only as a ratio of divergent sums; the closed form p/(p^2 - 1) has a pole there.
odd1 = [sum(1 for h in range(1, H, 2)) for H in (100, 200)]
ok("J6a", bf and odd1[1] - odd1[0] == 50,
   "domain: sum over odd h of p^-h = p/(p^2-1) = 1/(p-1) - 1/(p^2-1), share 1/(p+1) = x/(1+x) at x = 1/p (p = 2,3,5,7,23, exact); "
   f"edge: at x = 1 the odd-h partial sums are {odd1[0]}, {odd1[1]} at H = 100, 200 -- divergent, the closed form has its pole")
xs6 = [Fraction(1, 3), Fraction(2, 7), Fraction(1, 2), Fraction(1, 5), Fraction(3, 8)]
Hm = [(1, 0, 1, 1, 0), (0, 1, 1, 0, 1)]
fer = {}
for eps in itertools.product((0, 1), repeat=5):
    pr = Fraction(1)
    for e, x in zip(eps, xs6):
        pr *= (x / (1 + x)) if e else (1 / (1 + x))
    s = tuple(sum(h * e for h, e in zip(row, eps)) % 2 for row in Hm)
    fer[s] = fer.get(s, Fraction(0)) + pr
CUT = 40
bos = {}
for occ in itertools.product(range(2), repeat=5):  # parity classes; each class probability by exact geometric sums to CUT
    pr = Fraction(1)
    for e, x in zip(occ, xs6):
        pr *= sum((1 - x) * x ** n for n in range(e, CUT, 2))
    s = tuple(sum(h * e for h, e in zip(row, occ)) % 2 for row in Hm)
    bos[s] = bos.get(s, Fraction(0)) + pr
gap6 = max(abs(bos[s] - fer[s]) for s in fer)
ok("J6b", gap6 < Fraction(1, 10 ** 10), f"Pr_Bose(Hn = s) = Pr_Fermi(H eps = s) for a 2x5 parity check with rational fugacities (Fock cut {CUT}: max gap {float(gap6):.2e})")
ok("J6c", abs(mp.zeta(4) / mp.zeta(2) ** 2 - mp.mpf(2) / 5) < 1e-25 and abs(mp.zeta(8) / mp.zeta(4) ** 2 - mp.mpf(6) / 7) < 1e-25
   and abs(mp.zeta(12) / mp.zeta(6) ** 2 - mp.mpf(691) / 715) < 1e-25,
   "parity bias of the whole factorisation under the zeta distribution: zeta(2s)/zeta(s)^2 = prod (1-p^-s)/(1+p^-s) = 2/5, 6/7, 691/715 at s = 2, 4, 6")
print("[RECORD] J6-control: a non-parity statistic (single occupation n = 1) gives 1/4 against x/(1+x) = 1/3 at x = 1/2 -- not a check: two fixed fractions")

# ----------------------------------------------------------------------------------------------------------
# J7. d = 7 mod 8 <=> 2 is a square mod d <=> binary quadratic-residue codes; d = 7 Hamming, d = 23 Golay.
# ----------------------------------------------------------------------------------------------------------
def clmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def weights(gen, n, k):
    dist = {}
    for msg in range(1 << k):
        w = bin(clmul(gen, msg)).count("1")
        dist[w] = dist.get(w, 0) + 1
    return dist


ok("J7a", clmul(clmul(0b11, 0b1011), 0b1101) == (1 << 7) | 1 and clmul(clmul(0b11, 0xC75), 0xAE3) == (1 << 23) | 1,
   "x^7 + 1 = (x+1)(x^3+x+1)(x^3+x^2+1) and x^23 + 1 = (x+1) g g* over F_2 (g = 0xC75, g* = 0xAE3)")
wh = weights(0b1011, 7, 4)
wg = weights(0xC75, 23, 12)
def perfect(dist, n, k):
    """(minimum distance, sphere count of radius t = (d-1)//2, 2^(n-k)): perfect iff the last two agree -- from the weights computed."""
    d = min(w for w in dist if w > 0)
    t = (d - 1) // 2
    return d, sum(math.comb(n, i) for i in range(t + 1)), 2 ** (n - k)
def extend(dist):
    out = {}
    for w, c in dist.items():
        out[w + (w % 2)] = out.get(w + (w % 2), 0) + c
    return out
# J7b/J7c scoped.  Domain: the cyclic QR codes of length 7 and 23 (weights enumerated from the generator); perfection read from the
# computed minimum distance.  Edge: the same codes extended by an overall parity bit (length 8, 24): minimum distance even, the
# packing radius unchanged, and the codes must NOT be perfect (sphere count below 2^(n-k)).
ph, pg = perfect(wh, 7, 4), perfect(wg, 23, 12)
pe7, pe23 = perfect(extend(wh), 8, 4), perfect(extend(wg), 24, 12)
ok("J7b", wh == {0: 1, 3: 7, 4: 7, 7: 1} and ph[1] == ph[2] and pe7[1] < pe7[2],
   f"domain: length 7, 16 words, weights {dict(sorted(wh.items()))}, d = {ph[0]}, sphere count {ph[1]} = 2^3 (perfect); "
   f"edge: parity-extended to length 8, d = {pe7[0]}, sphere count {pe7[1]} < {pe7[2]} (not perfect)")
ok("J7c", wg == {0: 1, 7: 253, 8: 506, 11: 1288, 12: 1288, 15: 506, 16: 253, 23: 1} and pg[1] == pg[2] and pe23[1] < pe23[2],
   f"domain: length 23, 4096 words, weights 1, 253, 506, 1288, 1288, 506, 253, 1 at 0, 7, 8, 11, 12, 15, 16, 23; d = {pg[0]}, sphere count {pg[1]} = 2^11 (perfect); "
   f"edge: parity-extended to length 24, d = {pe23[0]}, sphere count {pe23[1]} < {pe23[2]} (not perfect)")
qr_rule = all((legendre(2, d) == 1) == (d % 8 in (1, 7)) for d in primes_upto(400) if d > 2)


def coset(d):
    s, x = set(), 1
    while x not in s:
        s.add(x)
        x = 2 * x % d
    return s


ok("J7d", qr_rule and coset(7) == {r for r in range(1, 7) if legendre(r, 7) == 1} and coset(23) == {r for r in range(1, 23) if legendre(r, 23) == 1},
   "2 is a square mod d iff d = +-1 mod 8 (d < 400); for d = 7 and 23 the orbit of 1 under doubling is exactly the set of squares")
pairs = []
for d in primes_upto(400):
    if d % 16 == 7:
        qs = [q for q in primes_upto(d + 1) if q % 8 == 3 and (d + 1) % q == 0]
        pairs.append((d, qs))
ok("J7e", pairs[0] == (7, []) and pairs[1] == (23, [3]),
   f"primes d = 7 mod 16 with their admissible q (q = 3 mod 8, q | d+1): {pairs[:8]}: d = 7 has none (d+1 = 2^3), the first admissible pair is (3,23)")
def kron2(D):  # Kronecker symbol (D/2) for a fundamental discriminant D
    return 0 if D % 2 == 0 else (1 if D % 8 == 1 else -1)


def disc_im(d):  # discriminant of Q(sqrt(-d)), d an odd prime
    return -d if d % 4 == 3 else -4 * d


j7f = all((kron2(disc_im(d)) == 1) == (d % 8 == 7) == (legendre(2, d) == 1) for d in primes_upto(400) if d % 4 == 3)
ok("J7f", j7f and legendre(2, 17) == 1 and kron2(disc_im(17)) == 0 and legendre(2, 41) == 1 and kron2(disc_im(41)) == 0,
   "for primes d = 3 mod 4 (d < 400): 2 splits in Q(sqrt(-d)) iff d = 7 mod 8 iff 2 is a square mod d; "
   "control d = 17, 41 (= 1 mod 8): 2 is a square, the codes exist, but 2 ramifies in Q(sqrt(-d)) — the chain holds only for d = 3 mod 4")
ok("J7-control", legendre(2, 11) == -1 and len(coset(11)) == 10, "d = 11: 2 is not a square, its orbit is all ten units, x^11 + 1 has no half-size factor: no such code")

# ----------------------------------------------------------------------------------------------------------
# J8. Cyclometry (the digit-orbit profile of a full-period prime) x Dirichlet's class-number formula.
# ----------------------------------------------------------------------------------------------------------
def order(b, p):
    k, x = 1, b % p
    while x != 1:
        x = x * b % p
        k += 1
    return k


def class_number(D):
    """number of reduced primitive forms of discriminant -D (D = 3 mod 4 prime here)."""
    h = 0
    b = D % 2
    while 3 * b * b <= D:
        ac = (b * b + D) // 4
        a = max(b, 1)
        while a * a <= ac:
            if ac % a == 0:
                c = ac // a
                if b <= a <= c:
                    h += 1 if (b == 0 or b == a or a == c) else 2
            a += 1
        b += 2
    return h


HMINUS = {7: 1, 11: 1, 13: 1, 17: 1, 19: 1, 23: 3, 29: 8, 31: 9, 37: 37, 41: 121, 43: 211, 47: 695}
cases = [(7, 10), (7, 3), (11, 2), (13, 2), (17, 10), (19, 10), (23, 10), (29, 10), (31, 3), (37, 2), (41, 6), (43, 3), (47, 10)]
all_even_zero = True
all_odd_formula = True
all_half = True
all_prod = True
min_odd = None
report = []
for p, b in cases:
    if order(b, p) != p - 1:  # explicit gate (not assert, so python -O still checks)
        print(f"FAIL J8-setup: {b} is not a primitive root mod {p}")
        raise SystemExit(1)
    L = p - 1
    r = [pow(b, j, p) for j in range(L)]
    f = [b * x // p for x in r]
    if not all(f[j] + f[(j + L // 2) % L] == b - 1 for j in range(L)):  # the complement law f_j + f_(j+L/2) = b - 1
        print(f"FAIL J8-setup: complement law fails for (p, b) = ({p}, {b})")
        raise SystemExit(1)
    w = mp.exp(2j * mp.pi / L)
    fh = [mp.fsum(f[j] * w ** (-k * j) for j in range(L)) / L for k in range(L)]
    all_even_zero = all_even_zero and all(abs(fh[k]) < 1e-20 for k in range(2, L, 2)) and abs(fh[0] - mp.mpf(b - 1) / 2) < 1e-20
    prod = mp.mpc(1)
    for k in range(1, L, 2):
        # chi(b^j) = w^(-k j);  B_{1,chi} = (1/p) sum_r r chi(r)
        B1 = mp.fsum(r[j] * w ** (-k * j) for j in range(L)) / p
        pred = (b - w ** k) * B1 / L
        all_odd_formula = all_odd_formula and abs(fh[k] - pred) < 1e-18
        prod *= fh[k]
        m = abs(fh[k])
        min_odd = m if min_odd is None else min(min_odd, m)
    predicted = mp.mpf(b ** (L // 2) + 1) * mp.mpf(-2) ** (L // 2) * HMINUS[p] / (2 * p * mp.mpf(L) ** (L // 2))
    all_prod = all_prod and abs(prod - predicted) < 1e-12 * max(1, abs(predicted))
    if p % 4 == 3:
        h = class_number(p)
        alt = sum((-1) ** j * f[j] for j in range(L))
        all_half = all_half and alt == -(b + 1) * h and abs(fh[L // 2] + mp.mpf((b + 1) * h) / L) < 1e-20
        report.append(f"({p},{b}): alternating digit sum {alt} = -({b}+1)*{h}")
ok("J8a", all_even_zero, "even modes of the digit profile f_j = floor(b r_j/p) vanish and the mean is (b-1)/2, for 13 pairs (p,b)")
ok("J8b", all_odd_formula, "every odd mode equals (b - conj chi(b)) B_(1,chi)/(p-1) with chi(b) = exp(-2 pi i k/(p-1)): the odd modes are the values L(0,chi) of the odd characters mod p")
ok("J8c", all_half, "half-turn mode = -(b+1) h(-p)/(p-1) for p = 3 mod 4: " + "; ".join(report))
ok("J8d", all_prod, "product of the odd modes = (b^((p-1)/2) + 1) (-2)^((p-1)/2) h^-(Q(zeta_p)) / (2p (p-1)^((p-1)/2)) for all 13 pairs (h^- from the table 1,1,1,1,1,3,8,9,37,121,211,695)")
ok("J8e", min_odd > 1e-3, f"no odd mode vanishes: smallest modulus over all 13 pairs is {mp.nstr(min_odd, 5)} (forced by L(1,chi) != 0)")
f7 = [10 * pow(10, j, 7) // 7 for j in range(6)]
f7[2] += 1
w6 = mp.exp(2j * mp.pi / 6)
ok("J8-control", abs(mp.fsum(f7[j] * w6 ** (-2 * j) for j in range(6)) / 6) > 0.1, "changing one digit of 142857 makes an even mode nonzero (the complement law is what kills them)")
# the four cyclotomic factors of the seam b^6 - 1: A = b-1, B = b+1, C = b^2+b+1, D = b^2-b+1
b10 = 10
A_, B_, C_, D_ = b10 - 1, b10 + 1, b10 * b10 + b10 + 1, b10 * b10 - b10 + 1
f710 = [10 * pow(10, j, 7) // 7 for j in range(6)]
fh710 = [mp.fsum(f710[j] * w6 ** (-k * j) for j in range(6)) / 6 for k in range(6)]
ok("J8g", A_ * B_ * C_ * D_ == 999999 and abs(fh710[0] - mp.mpf(A_) / 2) < 1e-25 and abs(fh710[3] + mp.mpf(B_) / 6) < 1e-25
   and abs(fh710[2]) < 1e-25 and abs(fh710[4]) < 1e-25 and abs(fh710[1] * fh710[5] - mp.mpf(13) / 9) < 1e-25 and D_ == 7 * 13,
   f"(7,10): {A_ * B_ * C_ * D_} = {A_} * {B_} * {C_} * {D_} sector by sector: mean = {A_}/2; half-turn mode = -{B_} h(-7)/6; the order-3 modes (factor {C_}) vanish; "
   f"the two order-6 modes multiply to 13/9 = ({D_}/7)(4/36): the 7 in {D_} = 7 * {D_ // 7} cancels against the conductor")
# J8f scoped.  Domain: a full-period prime (p, b) = (7, 10), L = p - 1 = 6: the repetend read from the computed digit profile f_j,
# times p, is b^L - 1 = (b^(L/2) - 1)(b^(L/2) + 1), and the complement law f_j + f_(j+L/2) = b - 1 holds.  Edge: (13, 10), where 10 is
# not a primitive root (order 6 < 12): over L = p - 1 = 12 positions the profile repeats with period 6, so f_j + f_(j+6) = 2 f_j and the
# complement law fails at every j.
rep7 = int("".join(str(v) for v in f710))
f13 = [10 * pow(10, j, 13) // 13 for j in range(12)]
comp13 = sum(1 for j in range(12) if f13[j] + f13[(j + 6) % 12] == 9)
ok("J8f", rep7 * 7 == 10 ** 6 - 1 == (10 ** 3 - 1) * (10 ** 3 + 1) and all(f710[j] + f710[(j + 3) % 6] == 9 for j in range(6)) and comp13 == 0 and order(10, 13) == 6,
   f"domain (7,10): repetend {rep7} read from the digit profile, times 7, is 10^6 - 1 = 999 * 1001 (the even- and odd-channel halves of the seam), "
   f"complement law at all 6 positions; edge (13,10), order 6 < 12: the complement law holds at {comp13} of 12 positions")

# ----------------------------------------------------------------------------------------------------------
# J9. D T = T^3 D on seven seats: the affine group of order 42 = Gal(Q(zeta_7, c^(1/7))/Q).
# ----------------------------------------------------------------------------------------------------------
def compose(f, g):  # first g then f
    return tuple(f[g[i]] for i in range(7))


T = tuple((r + 1) % 7 for r in range(7))
Dm = tuple((3 * r) % 7 for r in range(7))
T3 = compose(T, compose(T, T))


def generated(gens):
    seen = {tuple(range(7))}
    frontier = [tuple(range(7))]
    while frontier:
        nxt = []
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        frontier = nxt
    return seen


ok("J9a", compose(Dm, T) == compose(T3, Dm) and len(generated([T, Dm])) == 42,
   "D(T(r)) = 3r + 3 = T^3(D(r)); <T, D> has 42 elements: the group x -> a x + t on Z/7, i.e. tau: theta_j -> theta_(j+1), sigma_3: zeta -> zeta^3 on the roots theta_j = c^(1/7) zeta^j")
print(f"[RECORD] J9b: iota(3r) = 10 iota(r) mod 999999 for r < 7: {all((142857 * 3 * r) % 999999 == (10 * 142857 * r) % 999999 for r in range(7))}; "
      f"ord_7(10) = {order(10, 7)}, ord_49(10) = {order(10, 49)} -- not a check: modular arithmetic of fixed numbers (3 = 10 mod 7)")
D2 = tuple((2 * r) % 7 for r in range(7))
ok("J9-control", len(generated([T, D2])) == 21, "with r -> 2r (the doubling that fixes each of the two length-7 codes) the group has 21 elements, not 42")

# ----------------------------------------------------------------------------------------------------------
# J10. Alias groups: commensurable dials (function field) alias the zeros; incommensurable dials do not.
# ----------------------------------------------------------------------------------------------------------
u1 = mp.mpc(1, 2) / 5
ok("J10a", abs(1 - 2 * u1 + 5 * u1 * u1) < 1e-25 and abs(abs(u1) - mp.mpf(5) ** mp.mpf("-0.5")) < 1e-25,
   "curve over F_5 with trace 2: the zeta numerator 1 - 2u + 5u^2 vanishes at u = (1 + 2i)/5, |u| = 5^(-1/2): Re s = 1/2")
sA = -mp.log(u1) / mp.log(5)
per = 2j * mp.pi / mp.log(5)
ok("J10b", abs(sA.real - mp.mpf(1) / 2) < 1e-25 and all(abs(1 - 2 * mp.power(5, -(sA + k * per)) + 5 * mp.power(5, -2 * (sA + k * per))) < 1e-20 for k in range(-3, 4)),
   "all dials are multiples of log 5, the alias group is (2 pi/log 5) Z, and the zero repeats at every alias: the zero set is periodic")
g1 = ZEROS[0]
alias_vals = [abs(mp.zeta(mp.mpc(0.5, g1 + 2 * mp.pi * k / mp.log(p)))) for p in (2, 3, 5) for k in (1, 2, 3)]
ok("J10c", min(alias_vals) > 0.05, f"zeta: gamma_1 + 2 pi k/log p (p = 2,3,5; k = 1,2,3) are not zeros (smallest |zeta| there: {mp.nstr(min(alias_vals), 4)}): no alias")
ok("J10-control", abs(mp.zeta(mp.mpc(0.5, g1))) < 1e-15, "the same evaluation at gamma_1 itself returns zero")

# ----------------------------------------------------------------------------------------------------------
# J11. Zero side: m gamma_1 against the ordinates; the fate of every finite tile.
# ----------------------------------------------------------------------------------------------------------
gaps = []
for m in range(2, 24):
    t = m * g1
    j = min(range(len(ZEROS)), key=lambda i: abs(ZEROS[i] - t))
    gaps.append((abs(ZEROS[j] - t), m, j + 1))
gaps.sort()
ok("J11a", ZEROS[-1] > 23 * g1 and gaps[0][0] > 0.01,
   "m gamma_1 is not an ordinate for m = 2..23; closest: " + ", ".join(f"m={m}: |m g1 - g_{j}| = {mp.nstr(d, 4)}" for d, m, j in gaps[:5]))
# rank-one mechanics on a finite model: K_N(Y) increases with N and crosses 1 when Y is not an atom
mp.mp.dps = 80
X = [4 * mp.pi ** 2 / g ** 2 for g in ZEROS[:14]]


def K_N(Y, N, atoms, s=0):
    Hm_ = mp.matrix(N, N)
    for i in range(N):
        for j in range(N):
            Hm_[i, j] = mp.fsum(x ** (i + j + 1 + s) for x in atoms)
    v = mp.matrix([Y ** (i + mp.mpf(s + 1) / 2) for i in range(N)])
    return (v.T * mp.lu_solve(Hm_, v))[0]


Y2 = X[0] / 4
ks = [K_N(Y2, N, X) for N in range(1, 13)]
cross = next(i + 1 for i, k in enumerate(ks) if k >= 1)
ok("J11b", all(ks[i] < ks[i + 1] for i in range(len(ks) - 1)) and cross <= 12,
   f"14-atom model, Y = X_1/4 (not an atom): K_N(Y) increases with N (by nesting of the spaces, recorded) and the content -- it crosses 1 -- happens at N = {cross} "
   f"(K_N = {', '.join(mp.nstr(k, 4) for k in ks[max(0, cross - 2):cross])}); its edge is J11-control (Y on an atom never crosses)")
ks_atom = [K_N(X[2], N, X) for N in range(1, 13)]
ok("J11-control", all(k <= 1 + mp.mpf(10) ** (-30) for k in ks_atom),
   f"same model, Y = X_3 (an atom of weight one): K_N(Y) never exceeds 1 (max {mp.nstr(max(ks_atom), 12)}): a negative unit atom ON an ordinate does not break positivity")
mp.mp.dps = 30

# ----------------------------------------------------------------------------------------------------------
# J12. Joint scope on a declared carrier: which readers jointly fix where the zeros lie.
# ----------------------------------------------------------------------------------------------------------
chi5 = [0, 1, 1j, -1j, -1]
kap = (mp.sqrt(10 - 2 * mp.sqrt(5)) - 2) / (mp.sqrt(5) - 1)


def dh(s):
    return (1 - 1j * kap) / 2 * mp.dirichlet(s, chi5) + (1 + 1j * kap) / 2 * mp.dirichlet(s, [0, 1, -1j, 1j, -1])


zdh = mp.findroot(dh, mp.mpc("0.8085", "85.6993"))
ok("J12a", abs(dh(zdh)) < 1e-15 and abs(zdh.real - 0.5) > 0.3,
   f"Davenport-Heilbronn function (fold, integer norms, no Euler product): zero at {mp.nstr(zdh, 10)}, off the fold line")
ok("J12b", abs(mp.zeta(mp.mpc(0.5, g1)) * mp.zeta(mp.mpc(0.5, g1) - 3)) < 1e-12 and abs(mp.zeta(mp.mpc(2, g1)) * mp.zeta(mp.mpc(-1, g1))) > 1e-3,
   "zeta(s) zeta(s-3) (Euler product, fold s <-> 4-s, integer norms; local size too large): zero at 1/2 + i gamma_1, none at 2 + i gamma_1")
READERS = ("euler", "incommensurable", "fold", "integer_norms", "size")
CARRIER = {
    "zeta": ({"euler": 1, "incommensurable": 1, "fold": 1, "integer_norms": 1, "size": 1}, "on"),
    "L(chi_23)": ({"euler": 1, "incommensurable": 1, "fold": 1, "integer_norms": 1, "size": 1}, "on"),
    "zeta(s)zeta(s-3)": ({"euler": 1, "incommensurable": 1, "fold": 1, "integer_norms": 1, "size": 0}, "off"),
    "Davenport-Heilbronn": ({"euler": 0, "incommensurable": None, "fold": 1, "integer_norms": 1, "size": None}, "off"),
    "curve over F_5": ({"euler": 1, "incommensurable": 0, "fold": 1, "integer_norms": 0, "size": 1}, "on"),
}
# The reader columns of CARRIER are DECLARED properties of each function (not computed here).  The status column is checked
# against zeros computed for all five carriers.  L(s, chi_-23) is computed by the Hurwitz route L = 23^-s sum_a chi(a) zeta(s, a/23)
# (chi = the Legendre symbol mod 23).  Its character is gated in integers, not through the transcendental carrier L(1, chi) = 3 pi/sqrt 23:
# the class number h(-23) = 3 counted from reduced forms (class_number, J8), read again off the digits of 1/23 -- the alternating digit
# sum is -(10 + 1) h(-23) = -33 (Girstmair; J8c) -- the integer section 4A uses.
zr = mp.findroot(mp.zeta, mp.mpc("0.6", "14.1"))                     # zeta: a zero found from a start off the line
CHI23 = [0] + [legendre(n, 23) for n in range(1, 23)]
def L23(s):
    return mp.power(23, -s) * mp.fsum(CHI23[a] * mp.zeta(s, mp.mpf(a) / 23) for a in range(1, 23))
h23 = class_number(23)
alt23 = sum((-1) ** j * (10 * pow(10, j, 23) // 23) for j in range(22))
z23 = [mp.findroot(L23, mp.mpc("0.6", t0)) for t0 in ("2.87", "4.22", "6.73")]
print(f"     L(s, chi_-23): h(-23) = {h23} from reduced forms, alternating digit sum of 1/23 = {alt23} = -11 h(-23); zeros from starts at Re 0.6: "
      + ", ".join(mp.nstr(z, 10) for z in z23))
status_calc = {"zeta": "on" if abs(zr.real - 0.5) < 1e-20 else "off",
               "L(chi_23)": "on" if (h23 == 3 and alt23 == -11 * h23 and all(abs(z.real - 0.5) < 1e-20 and abs(L23(z)) < 1e-20 for z in z23)) else "off",
               "zeta(s)zeta(s-3)": "on" if (abs(mp.zeta(mp.mpc(0.5, g1)) * mp.zeta(mp.mpc(0.5, g1) - 3)) < 1e-12 and abs(mp.mpf("0.5") - 2) < 1e-20) else "off",   # the zero at 1/2 + i gamma_1 (J12b) against its fold line Re s = 2
               "Davenport-Heilbronn": "on" if abs(zdh.real - 0.5) < 1e-20 else "off",
               "curve over F_5": "on" if abs(sA.real - mp.mpf(1) / 2) < 1e-20 else "off"}
ok("J12s", all(CARRIER[k][1] == v for k, v in status_calc.items()),
   f"the status column of the declared carrier agrees with computed zeros for all 5 carriers {status_calc}; the reader columns are declared, not computed")
dis = []
for (na, (ra, ta)), (nb, (rb, tb)) in itertools.combinations(CARRIER.items(), 2):
    if ta != tb:
        dis.append((na, nb, frozenset(k for k in READERS if ra[k] is not None and rb[k] is not None and ra[k] != rb[k])))
hitting = [set(c) for r in range(0, 6) for c in itertools.combinations(READERS, r) if all(set(c) & D for _, _, D in dis)]
minimal = [h for h in hitting if not any(o < h for o in hitting)]
singles = [k for k in READERS if all(k in D for _, _, D in dis)]
ok("J12c", minimal == [{"euler", "size"}] and singles == [],
   f"on the declared table: rival pairs and their disagreement sets: {[(a, b, sorted(D)) for a, b, D in dis]}; no single reader meets them all; the minimal joint scope is {sorted(minimal[0])}")
ok("J12d", "incommensurable" not in minimal[0] and "integer_norms" not in minimal[0],
   "on this carrier the two proof inputs (incommensurable dials, integer norms) are not in the determining scope: the curve over F_5 has neither and is 'on'. They are acquisition routes, not the determination")
ok("J12-control", [set(c) for c in itertools.combinations(READERS, 1) if all(set(c) & D for _, _, D in dis)] == [],
   "every single reader fails as a determining scope (typing readers one at a time cannot return this table)")

# ----------------------------------------------------------------------------------------------------------
# J13. Dyadic channels = sectors by 2-power order; Section 4A's column group is cyclic of 2-power order.
# ----------------------------------------------------------------------------------------------------------
walsh_ok = True
for d in (3, 4):
    M = 1 << d
    wM = mp.exp(2j * mp.pi / M)
    for a in range(1, M):
        top = a.bit_length()  # highest set bit is top-1; expected exact order 2^top
        row = [(-1) ** bin(a & t).count("1") for t in range(M)]
        for freq in range(M):
            coef = mp.fsum(row[t] * wM ** (-freq * t) for t in range(M))
            ordf = M // math.gcd(M, freq)  # exact order of the character t -> w^(freq t)
            if abs(coef) > 1e-12 and ordf != (1 << top):
                walsh_ok = False
        if all(abs(mp.fsum(row[t] * wM ** (-freq * t) for t in range(M))) < 1e-12 for freq in range(M) if M // math.gcd(M, freq) == (1 << top)):
            walsh_ok = False
ok("J13a", walsh_ok, "Walsh row a (top bit k-1) on the cyclic group Z/2^d has Fourier support only on characters of exact order 2^k (d = 3, 4)")
units = [u for u in range(1, 32, 2)]
logs = {}
x = 1
for e in range(8):
    logs[x] = e
    logs[32 - x] = e
    x = x * 3 % 32
cond_ok = len(logs) == 16
for jchar in range(1, 8):
    orderj = 8 // math.gcd(8, jchar)
    chi = {u: mp.exp(2j * mp.pi * jchar * logs[u] / 8) for u in units}
    cond = next(c for c in (1, 2, 4, 8, 16, 32) if all(abs(chi[u] - chi[v]) < 1e-12 for u in units for v in units if (u - v) % c == 0))
    cond_ok = cond_ok and cond == 4 * orderj
ok("J13b", cond_ok, "(Z/32)^x/{+-1} is cyclic of order 8 (generator 3); a character of exact order 2^k has conductor 2^(k+2): orders 2, 4, 8 <-> conductors 8, 16, 32 (the layers of the 2-power tower)")
ok("J13-control", len({pow(3, e, 32) for e in range(8)} | {32 - pow(3, e, 32) for e in range(8)}) == 16 and len({pow(7, e, 32) for e in range(8)}) < 8,
   "3 generates the quotient; 7 does not (7^2 = 17, order 4): the cyclic structure is a property of the generator's class, checked")

# ----------------------------------------------------------------------------------------------------------
# J14. Parity lies outside every proper marginal; Liouville and Moebius sums to 10^6 (observed).
# ----------------------------------------------------------------------------------------------------------
NMAX = 10 ** 6
lam = [1] * (NMAX + 1)
mu = [1] * (NMAX + 1)
spf = [0] * (NMAX + 1)
for i in range(2, NMAX + 1):
    if spf[i] == 0:
        for j in range(i, NMAX + 1, i):
            if spf[j] == 0:
                spf[j] = i
for n in range(2, NMAX + 1):
    p = spf[n]
    m = n // p
    lam[n] = -lam[m]
    mu[n] = 0 if m % p == 0 else -mu[m]
Ls = Ms = 0
maxL = maxM = 0.0
for n in range(1, NMAX + 1):
    Ls += lam[n]
    Ms += mu[n]
    if n >= 100:
        maxL = max(maxL, abs(Ls) / n ** 0.5)
        maxM = max(maxM, abs(Ms) / n ** 0.5)
Mpre = [0] * (NMAX + 1)
Lpre = [0] * (NMAX + 1)
for n in range(1, NMAX + 1):
    Mpre[n] = Mpre[n - 1] + mu[n]
    Lpre[n] = Lpre[n - 1] + lam[n]
bf_exact = all(Lpre[x] == sum(Mpre[x // (d * d)] for d in range(1, int(x ** 0.5) + 1)) for x in (10, 999, 142857, 999999, 10 ** 6))
ok("J14a", bf_exact,
   "exact: sum_(n<=x) lambda(n) = sum_d M(x/d^2) at x = 10, 999, 142857, 999999, 10^6 (the all-occupation count is the square-free count read at every square scale)")
print(f"     measured, 100 <= x <= 10^6: max |sum lambda|/sqrt(x) = {maxL:.4f}, max |sum mu|/sqrt(x) = {maxM:.4f}")
n4 = 4
fam_ok = True
for a_par in (Fraction(1, 3), Fraction(-1, 2)):
    law = {y: Fraction(1, 2 ** n4) * (1 + a_par * math.prod(y)) for y in itertools.product((1, -1), repeat=n4)}
    for sub in range(1, n4):
        for idx in itertools.combinations(range(n4), sub):
            marg = {}
            for y, pr in law.items():
                key = tuple(y[i] for i in idx)
                marg[key] = marg.get(key, Fraction(0)) + pr
            fam_ok = fam_ok and all(v == Fraction(1, 2 ** sub) for v in marg.values())
    fam_ok = fam_ok and sum(pr * math.prod(y) for y, pr in law.items()) == a_par
ok("J14b", fam_ok, "p_a(y) = 2^-n (1 + a prod y): every proper marginal is uniform for every a, the full product has mean a (n = 4; a = 1/3, -1/2)")

# ----------------------------------------------------------------------------------------------------------
# J15. Sign-blindness of the syndrome is its complement ambiguity; adding whole-word parity removes it.
# ----------------------------------------------------------------------------------------------------------
def gf8_pow(r):  # alpha^r in F_2[x]/(x^3+x+1) as a 3-bit integer
    v = 1
    for _ in range(r % 7):
        v <<= 1
        if v & 8:
            v ^= 0b1011
    return v


COLS = [gf8_pow(r) for r in range(7)]


def syn(w):
    s = 0
    for r in range(7):
        if (w >> r) & 1:
            s ^= COLS[r]
    return s


def Dact(w):  # (Dw)(seat r) = w(seat 3r)
    return sum(((w >> ((3 * r) % 7)) & 1) << r for r in range(7))


ok("J15a", all(syn(w) == syn(w ^ 127) for w in range(128)), "every 7-bit word has the same syndrome as its complement (the all-ones word is a codeword): the syndrome cannot see the sign")
keys_no_par = {(syn(w), syn(Dact(w))) for w in range(128)}
keys_par = {(syn(w), syn(Dact(w)), bin(w).count("1") % 2) for w in range(128)}
ok("J15b", len(keys_par) == 128 and len(keys_no_par) == 64,
   "two consecutive decimal-address syndromes AND whole-word parity determine all 128 words; without parity exactly the complement pairs {w, ~w} collide (64 values)")

# ----------------------------------------------------------------------------------------------------------
# J16. Section 4A's G(x) is three residuals of the floor map.
# ----------------------------------------------------------------------------------------------------------
XMAX = 100000
lamv = [0.0] * (XMAX + 1)
for p in primes_upto(XMAX):
    lp = math.log(p)
    q = p
    while q <= XMAX:
        lamv[q] = lp
        q *= p
# Differencing math.lgamma against the float log-sums loses ~1e-9, so the gate is not a float tolerance.
# Instead: log floor(x)! = sum_r Lambda(r) floor(x/r) (von Mangoldt), the same base-p
# carry as the section 4A Legendre identity. With floor(x/r) = floor(floor(x)/r) exactly (since
# x - floor(x) < 1), the identity S = log floor(x)! - psi + sum Lambda(r){x/r} -- and its
# G(x) three-residual form, whose residual reduces to the same thing -- holds
# coefficient-by-coefficient in log p: the coefficient of each log p is the integer
# floor(x/r) - floor(floor(x)/r) = 0. The gate is that exact integer identity.
exact16 = True
res16 = 0.0            # illustrative float residual (now machine-eps), NOT the gate
saw_mean = None
for x in (1000.5, 12345.25, 99999.75):
    n = int(x)
    exact16 = exact16 and all(math.floor(x / r) == n // r for r in range(1, n + 1))
    lf = sum(lamv[r] * (n // r) for r in range(1, n + 1))          # log floor(x)! via von Mangoldt
    S = sum(lamv[r] * (x / r - 1) for r in range(1, n + 1))
    psi = sum(lamv[1:n + 1])
    saw = sum(lamv[r] * (x / r - math.floor(x / r)) for r in range(1, n + 1))
    Gx = S - x * math.log(x) + (1 + float(mp.euler)) * x
    three = (lf - x * math.log(x) + x) - (psi - x) + (saw - (1 - float(mp.euler)) * x)
    res16 = max(res16, abs(S - (lf - psi + saw)), abs(Gx - three))
    saw_mean = saw / x
# J16a scoped, second route.  Domain: at the integer n = floor(x) the von Mangoldt sum sum_r Lambda(r) floor(n/r) (math.fsum of the
# sieve) must equal log n! = log Gamma(n + 1) computed independently by mpmath.loggamma.  Edge: the non-integer x itself -- the sum
# reads floor(x)!, not Gamma(x + 1): log Gamma(x + 1) - sum must be the gap log Gamma(x + 1) - log Gamma(n + 1) > 0 (about {x} log x).
dev16 = 0.0; edge16 = []
for x in (1000.5, 12345.25, 99999.75):
    n = int(x)
    lf_ = math.fsum(lamv[r] * (n // r) for r in range(1, n + 1))
    dev16 = max(dev16, abs(lf_ - float(mp.loggamma(n + 1))) / max(1.0, lf_))
    gap_ = mp.loggamma(mp.mpf(x) + 1) - lf_
    edge16.append((x, float(gap_), float(mp.loggamma(mp.mpf(x) + 1) - mp.loggamma(n + 1))))
ok("J16a", exact16 and dev16 < 1e-13 and all(g > 0.5 and abs(g - p_) < 1e-6 * max(1.0, abs(p_)) for _, g, p_ in edge16),
   f"domain: sum_r Lambda(r) floor(n/r) = log Gamma(n + 1) (mpmath, an independent route) at n = 1000, 12345, 99999 to relative {dev16:.1e}; "
   f"floor(x/r) = floor(floor(x)/r) exactly, so S(x) = log floor(x)! - psi(x) + sum Lambda(r){{x/r}} holds coefficient by coefficient in log p; "
   f"edge: at the non-integer x the sum misses log Gamma(x + 1) by " + ", ".join(f"{g:.4f}" for _, g, _ in edge16)
   + " (= log Gamma(x+1) - log Gamma(floor(x)+1), about {x} log x): the identity is about floor(x)!")
ok("J16b", abs(saw_mean - (1 - float(mp.euler))) < 0.01,
   f"(1/x) sum Lambda(r){{x/r}} = {saw_mean:.5f} at x = 99999.75 against 1 - gamma = {1 - float(mp.euler):.5f}: the linear term of G is the mean of the section residual")

# ----------------------------------------------------------------------------------------------------------
# J17. The line Re s = 1: a zero at 1 + it would force a second common point of the dials at 1 + 2it.
# ----------------------------------------------------------------------------------------------------------
ident17 = all(3 + 4 * c + (2 * c * c - 1) == 2 * (1 + c) ** 2 for c in (Fraction(k, 16) for k in range(-16, 17)))
worst17 = min(mp.zeta(sg_) ** 3 * abs(mp.zeta(mp.mpc(sg_, t_))) ** 4 * abs(mp.zeta(mp.mpc(sg_, 2 * t_)))
              for sg_ in (mp.mpf("1.001"), mp.mpf("1.05"), mp.mpf("1.5")) for t_ in (ZEROS[0], ZEROS[0] / 2, mp.mpf(10), mp.mpf(25), mp.mpf(100)))
# J17a scoped.  Domain: sigma > 1, where the Euler product converges and log of the product is sum Lambda/(n^sigma log n)(3 + 4 cos + cos 2)
# >= 0: the product zeta(sigma)^3 |zeta(sigma+it)|^4 |zeta(sigma+2it)| >= 1 at 15 points (zeta from mpmath, not from the product).
# Edge: sigma < 1, outside the product's domain: at sigma = 0.55, t = gamma_1 the same expression (with |zeta(sigma)|) must fall below 1 --
# the inequality does not continue across Re s = 1.  Direction: the inequality gives "no zero on Re s = 1", not the converse.
edge17 = abs(mp.zeta(mp.mpf("0.55"))) ** 3 * abs(mp.zeta(mp.mpc("0.55", ZEROS[0]))) ** 4 * abs(mp.zeta(mp.mpc("0.55", 2 * ZEROS[0])))
ok("J17a", ident17 and worst17 >= 1 and edge17 < 1,
   f"domain sigma > 1: 3 + 4 cos + cos 2 = 2 (1 + cos)^2 >= 0 (exact on a grid of 33 rational cosines), and zeta(sigma)^3 |zeta(sigma+it)|^4 |zeta(sigma+2it)| >= 1 "
   f"(smallest over 15 points: {mp.nstr(worst17, 6)}); edge: at sigma = 0.55, t = gamma_1 the same product is {mp.nstr(edge17, 3)} < 1: "
   "a zero at 1 + it would need a pole at 1 + 2it, and the dials have one common point")
cneg = Fraction(-3, 4)
print(f"[RECORD] J17-control: with weights (2, 3, 1) the trigonometric form at cos = -3/4 is {2 + 3 * cneg + (2 * cneg * cneg - 1)} -- not a check: one fixed fraction "
      "(the square 2 (1 + cos)^2 is what the weights (3, 4, 1) buy)")

print()
npass = sum(out)
print(f"{npass}/{len(out)} lines pass")
raise SystemExit(0 if npass == len(out) else 1)
