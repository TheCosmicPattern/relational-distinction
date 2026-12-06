#!/usr/bin/env python3
"""Exact checks (standard library, Fraction only) for four exact sharpenings (S1-S4), each with a failing twin.

S1  Lemma 2, the leading p-adic digit:  c_{1+mq} / p^{m(p^h-p)/(p-1)}  is a p-adic unit congruent to (-1)^{m(h+1)} mod p
    (to 1 mod 2 when p = 2), on all twelve (p, h) of honda_height_h_exact.py.  Twin: (-1)^m fails.
S2  Theorem C, the constant kappa = (|z0| + r) E_max / (|Im z0| |E(z0)|)  (was 3|z0|): on the test divisor of
    verify_obstruction_transfer_exact.py the exact tail stays below the new bound at the new threshold M*, and the
    witness is negative there.  Twin: one order fewer is not certified by the new bound.
S3  Section 5.4, the parity towers: q_{k+2} - q_k = s_{k+1} = a^2 P_{k+1}(a)^2 >= 0 (each tower nondecreasing),
    hence the other tower fails at n* + 1 + 2j*, j* the least j >= 0 with q_{n*+1} + sum_{i=1..j} s_{n*+2i} >= 1;
    and at every probe, n* <= n - 1 implies max(q_{n-1}, q_n) >= 1 (the transit-node equivalence of section 5.4).
    Twin: 'the other tower always fails at n* + 1' is refuted on the eight-pair chain.
S4  Section 6B, the n-reader loop: det = 2 r^n (T_n(1/(2r)) - (-1)^n cos theta) for n = 3..8 at cos theta = +-1;
    at r = 1/2 the worst phase makes the loop singular for every n.  Twin: the n = 3 form fails for n > 3.
"""
import sys
from fractions import Fraction as Fr
from math import factorial
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import honda_height_h_exact as hh
import verify_chain_identities_exact as vci
from verify_obstruction_transfer_exact import G, polymul, polyval, hankel, quad

if not __debug__:
    raise SystemExit("refusing to run under python -O")

res = []
def check(tag, cond, msg):
    print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}")
    res.append(bool(cond))

# ---------------------------------------------------------------- S1
n_s1 = 0; ok1 = True; twin_fails = False
for p, h, ms in hh.CASES:
    q = p ** h - 1
    slope = (p ** h - p) // (p - 1)
    for m in ms:
        a = 1 + m * q
        c = hh.u_coeff(p, h, a) * factorial(a)
        assert c.denominator == 1
        assert c.numerator % (p ** (m * slope)) == 0 and (c.numerator // p ** (m * slope)) % p != 0
        unit = (c.numerator // p ** (m * slope)) % p
        want = 1 if p == 2 else pow(-1, m * (h + 1)) % p
        ok1 &= unit == want
        twin_fails |= p != 2 and unit != pow(-1, m) % p
        n_s1 += 1
check("S1", ok1, f"leading digit (-1)^(m(h+1)) mod p on {n_s1} coefficients over {len(hh.CASES)} (p,h)")
check("S1-twin", twin_fails, "the digit (-1)^m (no h) is refuted on the same coefficients")

# ---------------------------------------------------------------- S2
z0, s = G(Fr(1, 2), Fr(1, 3)), G(2, 1)
c0 = s * s
outer = [(Fr(3, 4), Fr(1)), (Fr(9, 10), Fr(1, 2))]
r = Fr(1, 3)
def mom(m):
    return (c0 * z0 ** m).a * 2 + sum(w * x ** m for x, w in outer) + Fr(1, 2 * 4 ** m - 1)
E = [Fr(1)]
for x, _ in outer:
    E = polymul(E, [-x, Fr(1)])
u = G(0, 1) * s.conj()
Ez0 = polyval(E, z0)
Emax2 = ((r + Fr(3, 4)) * (r + Fr(9, 10))) ** 2
Vr, ratio, target = Fr(1), r * r / z0.n2(), 2 * c0.n2()
base = u.n2() * Emax2 / (z0.b ** 2 * Ez0.n2())          # kappa^2 = (prefactor)^2 * base
def certified_new(M):
    # Vr (|z0|+r)^2 base ratio^M < target  <=>  2r|z0| < D, D := R - |z0|^2 - r^2, R := target/(Vr base ratio^M)
    R = target / (Vr * base * ratio ** M)
    D = R - z0.n2() - r * r
    return D > 0 and 4 * r * r * z0.n2() < D * D
def certified_old(M):
    return Vr * 9 * z0.n2() * base * ratio ** M < target
M_new = next(M for M in range(40) if certified_new(M))
M_old = next(M for M in range(40) if certified_old(M))
def witness_value(M):
    lam = u * (z0 ** M * Ez0).inv()
    alpha = lam.b / z0.b
    beta = lam.a - alpha * z0.a
    P = polymul(polymul([Fr(0)] * M + [Fr(1)], E), [beta, alpha])
    return quad(P, hankel(mom, len(P)))
val = witness_value(M_new)
tail = val + target
R = target / (Vr * base * ratio ** M_new)
check("S2", M_new < M_old and val < 0 and tail >= 0 and certified_new(M_new),
      f"threshold M* = {M_new} with kappa = (|z0|+r)E_max/(|Im z0||E(z0)|), {M_old} with 3|z0|; witness value {float(val):.4f} < 0")
check("S2-twin", not certified_new(M_new - 1), f"order {M_new - 1} is not certified by the new bound")

# ---------------------------------------------------------------- S3
def towers(ch, a):
    f, s_ = ch.flux(a), ch.site(a)
    q = [Fr(0)]
    for k in range(1, len(f)):
        q.append(q[-1] + f[k])
    return q, s_
mono = True; law = True; transit = True; apart = 0; cases = 0; offsets = {}
probes = [Fr(k, 1000) for k in range(101, 334)]
for ch in (vci.EIGHT, vci.UNIT, vci.GEN, vci.MULT):
    for a in probes + vci.PROBES + (vci.EIGHT_PROBES if ch is vci.EIGHT else []):
        if not vci.nonvanishing(ch, a):
            continue
        q, s_ = towers(ch, a)
        for k in range(len(q) - 2):
            mono &= (q[k + 2] - q[k] == s_[k + 1]) and s_[k + 1] >= 0
        ns = next((n for n in range(1, len(q)) if q[n] >= 1), None)
        if ns is None or ns + 1 >= len(q):
            continue
        cases += 1
        actual = next((n for n in range(ns + 1, len(q), 2) if q[n] >= 1), None)
        acc, pred = q[ns + 1], None
        for j in range(0, (len(q) - ns) // 2 + 1):
            if j:
                if ns + 2 * j >= len(s_):
                    break
                acc += s_[ns + 2 * j]
            if acc >= 1:
                pred = ns + 1 + 2 * j
                break
        law &= pred == actual
        apart += actual is not None and actual > ns + 1
        if actual is not None:
            offsets[actual - ns] = offsets.get(actual - ns, 0) + 1
        for n in range(ns + 1, len(q)):
            transit &= max(q[n - 1], q[n]) >= 1
check("S3", mono and law and transit,
      f"parity towers nondecreasing; other-tower offset law exact on {cases} (chain, probe) cases, offsets {dict(sorted(offsets.items()))}; "
      "n* <= n-1 => max(q_(n-1), q_n) >= 1")
check("S3-twin", apart > 0, f"'the other tower always fails at n*+1' is refuted ({apart} cases fail later)")

# ---------------------------------------------------------------- S4
# n-reader loop (section 6B): unit diagonal, cycle couplings of modulus r, loop phase theta.  Gauged to a circulant,
# det = 2 r^n (T_n(1/2r) - (-1)^n cos theta).  Exact at cos theta = +-1 (the whole phase on one edge, a real matrix).
def cheb(n, x):
    a, b = Fr(1), x
    for _ in range(n):
        a, b = b, 2 * x * b - a
    return a
ok4 = True; twin4 = False; n4 = 0
for n in range(3, 9):
    for r in (Fr(1, 3), Fr(1, 2), Fr(4, 7), Fr(3, 5), Fr(3, 4)):
        for cos_t in (1, -1):
            Mx = [[Fr(1) if i == j else Fr(0) for j in range(n)] for i in range(n)]
            for i in range(n - 1):
                Mx[i][i + 1] = Mx[i + 1][i] = r
            Mx[0][n - 1] = Mx[n - 1][0] = r * cos_t
            d = vci.det(Mx)
            ok4 &= d == 2 * r ** n * (cheb(n, 1 / (2 * r)) - (-1) ** n * cos_t)
            twin4 |= n > 3 and d != 1 - n * r * r + 2 * r ** n * cos_t
            n4 += 1
half_sing = all(2 * Fr(1, 2) ** n * (cheb(n, Fr(1)) - 1) == 0 for n in range(3, 9))
check("S4", ok4 and half_sing, f"loop determinant 2r^n(T_n(1/2r) - (-1)^n cos theta) exact on {n4} matrices, n = 3..8; "
      "at r = 1/2 the worst phase makes the loop singular for every n")
check("S4-twin", twin4, "the three-reader form 1 - n r^2 + 2 r^n cos theta does not extend to n > 3")

print(f"\n{sum(res)} of {len(res)} checks pass.")
if all(res):
    print("ALL EXACT CHECKS PASSED")
sys.exit(0 if all(res) else 1)
