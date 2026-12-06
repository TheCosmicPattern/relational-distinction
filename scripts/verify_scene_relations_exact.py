#!/usr/bin/env python3
"""Exact checks for §6's scene law and §6B's four-way residual (standard library only).

S1  crossed cocycle      chi(uv)=chi(u)chi(v), b(uv)=b(u)+chi(u)b(v),  chi=W/M, b=B/M
S2  exchange commutator  B_uv - B_vu = mu_u B_v - mu_v B_u = mu_u mu_v (alpha_v - alpha_u),
                         T_uv(x) - T_vu(x) = (B_uv - B_vu)/(W_u W_v) for every x
S3  two-sided scene law  B_puvs - B_pvus = W_p M_s (B_uv - B_vu);
                         T_puvs - T_pvus = (M_s/W_s)(T_uv - T_vu)
S4  adjacent-trade readout  B_p01s - B_p10s = q 2^|p| 3^k(s): nu_2 and nu_3 return |p| and k(s), sign returns sgn q
S5  four-way residual    R4 = sum_A (-1)^(4-|A|) F(1_A) vanishes on every sum of terms in <= 3 coordinates;
                         R4 = 16 lambda on lambda(-1)^(x1+x2+x3+x4); a parity reference mask a carries only the parity of a
Failing twins: the suffix factor W_s in place of M_s (S3), the suffix length in place of the prefix length (S4),
and a three-coordinate term counted as four-way (S5) must each be refuted.
Formal comparison of affine word maps on all rationals; it does not claim a Collatz orbit follows two words.
Each group has a twin that can fail.
"""
from fractions import Fraction as Fr
from itertools import product
import sys

if not __debug__:
    sys.exit("refusing to run with assertions disabled")


def word(w, q):
    W, M, B = 1, 1, 0
    for bit in w:
        m, b = (3, q) if bit else (1, 0)
        B, W, M = m * B + W * b, W * 2, M * m
    return W, M, B


def T(w, q, x):
    W, M, B = word(w, q)
    return Fr(M * x + B, W)


def nu(n, p):
    n, k = abs(n), 0
    while n % p == 0:
        n //= p
        k += 1
    return k


ok = 0
words = [w for n in range(4) for w in product((0, 1), repeat=n)]
ctx = [w for n in range(3) for w in product((0, 1), repeat=n)]
twin_S3 = twin_S4 = twin_S5 = False
for q in (-1, 1, 5):
    for u in words:
        Wu, Mu, Bu = word(u, q)
        for v in words:
            Wv, Mv, Bv = word(v, q)
            Wuv, Muv, Buv = word(u + v, q)
            Bvu = word(v + u, q)[2]
            assert (Wuv, Muv) == (Wu * Wv, Mu * Mv)
            assert Fr(Buv, Muv) == Fr(Bu, Mu) + Fr(Wu, Mu) * Fr(Bv, Mv)               # S1
            d = (Wu - Mu) * Bv - (Wv - Mv) * Bu
            assert Buv - Bvu == d                                                       # S2
            if Wu != Mu and Wv != Mv:
                assert d == (Wu - Mu) * (Wv - Mv) * (Fr(Bv, Wv - Mv) - Fr(Bu, Wu - Mu))
            for x in (-5, 0, 7):
                assert T(u + v, q, x) - T(v + u, q, x) == Fr(d, Wu * Wv)
            for p in ctx:
                Wp = word(p, q)[0]
                for s in ctx:
                    Ws, Ms, _ = word(s, q)
                    num = word(p + u + v + s, q)[2] - word(p + v + u + s, q)[2]
                    assert num == Wp * Ms * d                                           # S3
                    out = T(p + u + v + s, q, 7) - T(p + v + u + s, q, 7)
                    assert out == Fr(Ms, Ws) * Fr(d, Wu * Wv)
                    if d and Ws != Ms and num != Wp * Ws * d:
                        twin_S3 = True                                                  # W_s in place of M_s fails
                    ok += 1
for q in (-1, 1, 3, 5, 9):
    for p in words:
        for s in words:
            delta = word(p + (0, 1) + s, q)[2] - word(p + (1, 0) + s, q)[2]
            assert delta == q * 2 ** len(p) * 3 ** sum(s)                               # S4
            assert nu(delta, 2) - nu(q, 2) == len(p) and nu(delta, 3) - nu(q, 3) == sum(s)
            assert (delta > 0) == (q > 0)
            if len(s) != len(p) and nu(delta, 2) - nu(q, 2) != len(s):
                twin_S4 = True                                                          # suffix length in place of |p| fails
            ok += 1


def R4(F):
    return sum((-1) ** (4 - bin(x).count("1")) * F(x) for x in range(16))


par = lambda x: -1 if bin(x).count("1") % 2 else 1
for sigma in range(16):
    g = lambda x, s=sigma: 3 * s + (s + 1) * (x & 1) + (2 * s - 1) * ((x >> 1) & 1) * ((x >> 2) & 1) \
        + (s % 5 - 2) * (x & 1) * ((x >> 2) & 1) * ((x >> 3) & 1)
    assert R4(g) == 0                                                                   # S5: <= 3 coordinates vanish
    assert R4(lambda x, s=sigma: g(x) + (s + 1) * par(x)) == 16 * (sigma + 1)
    if R4(lambda x: (x & 1) * ((x >> 1) & 1) * ((x >> 2) & 1)) != 16:
        twin_S5 = True                                                                  # a 3-way term is not four-way
    ok += 1
masks = {tuple(par(x ^ a) for x in range(16)) for a in range(16)}
assert len(masks) == 2                                                                  # 16 reference masks, 2 patterns

assert twin_S3 and twin_S4 and twin_S5, "a failing twin did not fail"
print(f"PASS S1-S5: {ok} exact cases; four-way residual 16*lambda over 16 scenes; "
      f"a parity reference mask carries 2 patterns, not 16; three failing twins refuted")
print("ALL EXACT CHECKS PASSED")
