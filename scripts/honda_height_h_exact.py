# -*- coding: utf-8 -*-
"""Lemma 2, Corollary 2.1 and Proposition 3 (section 4A), checked exactly (zero float, Fraction + int): the
height-h Honda formal-group p-adic valuation equality, the composition bound it gives, and the three tools stated
beside it.

l_h(X) = sum_{j>=0} X^{p^{hj}} / p^j   (Honda logarithm, height h; l_1=1)
U_h(z) = l_h^{-1}(z) = sum_{a>=1} u_a z^a   (compositional inverse)
c_a := a! * u_a   (divided-power integers)
q := p^h - 1

CLAIMS tested, on twelve pairs (p, h):
 (S) support: c_a = 0 unless a == 1 (mod q)           [a = 1 + m q]
 (V) exact valuation: v_p(c_{1+mq}) = m (p^h - p)/(p-1)   (NOT an O(log) lower bound)
 (D) digit-sum invariance s_p(m p^h) = s_p(m)   [pure integer, separate lemma]
 (FE) l_h(X) = X + (1/p) l_h(X^{p^h})
 (STAR) v_p(u_{1+mq}) = -m + (s_p(1+mq) - 1)/(p-1)
 (L) leading digit: c_{1+mq} / p^{m(p^h-p)/(p-1)} is a p-adic unit congruent to (-1)^{m(h+1)} mod p
     (to 1 mod 2 when p = 2); it sharpens (V) from the valuation to the first digit
 (C2.1) Corollary 2.1: v_p(a! [z^a] f(U_h(z))) >= a(1/(p-1) - 1/(p^h-1)) - s_p(a)/(p-1) for f over the p-adic integers
 (P3) Proposition 3: the Bargmann-Fock bound (1), the error-split balance and its exponents 1/2, 2/3 (2), the
     ramification-aware idempotent I_{q,d} and the ramified prime's own sum (3)
Each claim has a failing twin: a deliberately wrong version that must be rejected.
The process exits nonzero if any claim fails or any twin is accepted.

Method: Lagrange-Burmann  u_a = (1/a) [w^{a-1}] psi(w)^a,
 psi(w) = w / l_h(w) = 1 / (1 + g(w)),  g(w) = sum_{j>=1} (1/p^j) w^{p^{hj}-1}.
psi = sum_{t>=0} (-g)^t  (truncated); exact over Fraction.
"""
from fractions import Fraction as F
from math import factorial
import sys

if not __debug__:
    raise SystemExit("honda_height_h_exact.py: refusing to run under python -O; rerun without it.")

# (p, h, range of m) -- the twelve pairs; (V), (S), (D), (FE) and (STAR) all run on every one.
CASES = [(2,1,range(0,9)),(2,2,range(0,9)),(2,3,range(0,7)),(2,4,range(0,5)),(2,5,range(0,4)),
         (3,1,range(0,8)),(3,2,range(0,6)),(3,3,range(0,4)),
         (5,1,range(0,7)),(5,2,range(0,5)),
         (7,1,range(0,6)),(7,2,range(0,4))]

def vpal(n, p):          # p-adic valuation of a nonzero rational
    if n == 0: return None
    num, den = n.numerator, n.denominator
    v = 0
    while num % p == 0: num //= p; v += 1
    while den % p == 0: den //= p; v -= 1
    return v

def sp(n, p):            # base-p digit sum
    s = 0
    while n: s += n % p; n //= p
    return s

def mul_trunc(A, B, N):   # multiply two truncated series (lists of Fraction, index=degree), keep deg<=N
    C = [F(0)] * (N + 1)
    for i, a in enumerate(A):
        if a == 0: continue
        if i > N: break
        for j, b in enumerate(B):
            if i + j > N: break
            if b == 0: continue
            C[i + j] += a * b
    return C

def pow_trunc(A, k, N):   # A**k truncated at degree N, binary exponentiation
    R = [F(0)] * (N + 1); R[0] = F(1)
    base = A[:N+1] + [F(0)] * max(0, N + 1 - len(A))
    while k:
        if k & 1: R = mul_trunc(R, base, N)
        k >>= 1
        if k: base = mul_trunc(base, base, N)
    return R

def psi_series(p, h, N):  # psi(w) truncated at degree N
    # g(w) = sum_{j>=1} (1/p^j) w^{p^{hj}-1}
    g = [F(0)] * (N + 1)
    j = 1
    while p**(h*j) - 1 <= N:
        g[p**(h*j) - 1] += F(1, p**j)
        j += 1
    # psi = sum_{t>=0} (-g)^t ; g has zero constant term so series converges degree-wise
    psi = [F(0)] * (N + 1); psi[0] = F(1)
    term = [F(0)] * (N + 1); term[0] = F(1)
    negg = [-x for x in g]
    for t in range(1, N + 1):
        term = mul_trunc(term, negg, N)
        if all(x == 0 for x in term): break
        for i in range(N + 1): psi[i] += term[i]
    return psi

_U = {}
def u_coeff(p, h, a):     # u_a via Lagrange: (1/a)[w^{a-1}] psi^a   (memoized)
    key = (p, h, a)
    if key not in _U:
        N = a - 1
        psi = psi_series(p, h, N)
        psa = pow_trunc(psi, a, N)
        _U[key] = psa[a - 1] / a
    return _U[key]

def run():
    allok = True
    twin_rejected = True
    for p, h, ms in CASES:
        q = p**h - 1
        slope = (p**h - p)//(p-1)          # per-block valuation increment
        if (p**h - p) % (p-1) != 0: allok = False
        line = f"p={p} h={h} q={q} slope={slope}: "
        oks = []
        for m in ms:
            a = 1 + m*q
            u = u_coeff(p, h, a)
            c = u * factorial(a)            # c_a = a! u_a
            v = vpal(c, p)
            want = m*slope
            ok = (v == want) and c != 0
            oks.append(ok)
            if not ok: allok = False
            # digit-sum lemma (independent, pure integer)
            if sp(m*p**h, p) != sp(m, p): allok = False
            # failing twin, at m >= 1: the slope of the neighbouring height h - 1 must not
            # be the valuation (the false digit-sum twin is tested once, after the loop)
            if m >= 1 and h >= 2:
                wrong = m * ((p**(h-1) - p)//(p-1))
                if v == wrong: twin_rejected = False
        # support check: a few a NOT == 1 mod q must give u_a == 0 (skip h=1 where q=1)
        supp = "n/a(q=1)"
        if q > 1:
            bad = []
            for a in range(2, 2*q+2):
                if a % q != 1:
                    if u_coeff(p, h, a) != 0: bad.append(a)
            supp = "support OK" if not bad else f"SUPPORT FAIL {bad}"
            if bad: allok = False
            # twin: on the support itself the coefficient must NOT vanish
            if u_coeff(p, h, 1 + q) == 0: twin_rejected = False
        print(line + "V:" + "".join("." if o else "X" for o in oks) + f"  [{supp}]")
    # twin for (D): s_p is not invariant under multiplication by p^h + 1 in general
    if all(sp(m*(2**2 + 1), 2) == sp(m, 2) for m in range(1, 9)): twin_rejected = False
    print("\nALL EXACT:", allok)
    print("TWINS REJECTED (wrong-height slope; vanishing on the support; a false digit-sum rule):", twin_rejected)
    # show the two hand-proved anchors explicitly
    print("anchor m=0: c_1 =", u_coeff(2,3,1)*factorial(1), "(v_p=0 expected)")
    print("anchor m=1,p=2,h=3: a=8, c_8 =", u_coeff(2,3,8)*factorial(8),
          "v_2=", vpal(u_coeff(2,3,8)*factorial(8),2), "expected", (2**3-2)//(2-1))
    return allok and twin_rejected

def l_series(p, h, N):    # l_h(X) truncated at degree N
    L = [F(0)] * (N + 1)
    j = 0
    while p**(h*j) <= N:
        L[p**(h*j)] += F(1, p**j)
        j += 1
    return L

def run_dissolution():
    """Machine-check the two dissolution facts the proof rests on, on all twelve pairs.
    (FE)  l_h(X) = X + (1/p) l_h(X^{p^h})          -- the Honda functional equation
          (the 'mod' support p^h==1 mod q and the whole recursion come from FE).
    (STAR) v_p(u_{1+mq}) = -m + (s_p(1+mq)-1)/(p-1) -- the 'log' (digit sum) dissolved:
          combined with v_p((1+mq)!) = (1+mq - s_p(1+mq))/(p-1) it gives the clean
          slope m(p^h-p)/(p-1) with the digit-sum term cancelling exactly."""
    fe_ok = star_ok = True
    twin_rejected = True
    for p, h, ms in CASES:
        q = p**h - 1
        # (FE): l(X) - X - (1/p) l(X^{p^h}) == 0  (compare coefficients to degree N)
        N = max(2*p**(h*2), 40)
        L = l_series(p, h, N)
        Lsh = [F(0)]*(N+1)                     # (1/p) l(X^{p^h})
        Lsh_twin = [F(0)]*(N+1)                # twin: factor 1/p^2 in place of 1/p
        for d, cf in enumerate(L):
            if cf and d*p**h <= N:
                Lsh[d*p**h] += cf / p
                Lsh_twin[d*p**h] += cf / p**2
        fe = all(L[d] - (1 if d==1 else 0) - Lsh[d] == 0 for d in range(N+1))
        if all(L[d] - (1 if d==1 else 0) - Lsh_twin[d] == 0 for d in range(N+1)): twin_rejected = False
        fe_ok &= fe
        # (STAR): for a=1+mq, V(m)=v_p(u_a) equals -m + (s_p(a)-1)/(p-1)
        star = True
        for m in range(0, max(7, len(ms))):
            a = 1 + m*q
            V = vpal(u_coeff(p, h, a), p)
            rhs_num = -m*(p-1) + (sp(a, p) - 1)
            star &= (V * (p-1) == rhs_num)
            # twin: STAR without the digit-sum term is false as soon as s_p(a) != 1
            if m >= 1 and sp(a, p) != 1 and V == -m: twin_rejected = False
        star_ok &= star
        print(f"p={p} h={h}: (FE) {'OK' if fe else 'FAIL'} | (STAR) {'OK' if star else 'FAIL'}")
    print("\nFE + STAR (the dissolution) EXACT:", fe_ok and star_ok)
    print("TWINS REJECTED (FE with 1/p^2; STAR without its digit sum):", twin_rejected)
    return fe_ok and star_ok and twin_rejected

def run_leading_digit():
    """(L): what (V) leaves over.  (V) fixes the power of p in c_{1+mq}; the unit that remains has first digit
    (-1)^{m(h+1)} mod p.  Twin: the digit (-1)^m, which forgets the height, is refuted on the same coefficients."""
    count, digit_ok, twin_refuted = 0, True, False
    for p, h, ms in CASES:
        q = p**h - 1
        slope = (p**h - p)//(p-1)
        for m in ms:
            a = 1 + m*q
            c = u_coeff(p, h, a) * factorial(a)
            digit_ok &= c.denominator == 1 and c.numerator % p**(m*slope) == 0
            unit = (c.numerator // p**(m*slope)) % p
            digit_ok &= unit != 0 and unit == (1 if p == 2 else pow(-1, m*(h+1)) % p)
            # Compare full inversion with the one least-valuation term.
            main = (-1)**m * factorial(m * p**h) // (factorial(m) * p**m)
            error = c.numerator - main
            digit_ok &= error % p**(m*slope + q) == 0
            if m < q + 2:
                digit_ok &= error == 0
            if m == q + 2:
                digit_ok &= vpal(error, p) == m*slope + q
            twin_refuted |= p != 2 and unit != pow(-1, m) % p
            count += 1
    print(f"(L) leading digit (-1)^(m(h+1)) mod p on {count} coefficients over {len(CASES)} (p,h): {'OK' if digit_ok else 'FAIL'}")
    print("TWIN REJECTED (the digit (-1)^m, without the height, on the same coefficients):", twin_refuted)
    # At degree 16 the rival term is -16!/4. A fourth normalized bit fails.
    rival = u_coeff(2, 2, 16) * factorial(16) + factorial(20) // (factorial(5) * 32)
    sharp = rival == -factorial(16) // 4 and vpal(rival, 2) == 13
    print("Normalized binary precision at degree 16: three places, fourth changes", sharp)
    return count > 0 and digit_ok and twin_refuted and sharp

def u_series(p, h, N):
    """U_h(z) = sum_{a>=1} u_a z^a truncated at degree N (index = degree)."""
    return [F(0)] + [u_coeff(p, h, a) for a in range(1, N + 1)]


def run_corollary_2_1():
    """Corollary 2.1 (composition bound).  For f with p-adic integer coefficients and every a >= 1,
        v_p( a! [z^a] f(U_h(z)) )  >=  a (1/(p-1) - 1/(p^h-1)) - s_p(a)/(p-1).
    Checked on five (p, h) and four series f (X, X^2 + X^3, 1 + 3X - X^2 + 7X^5, and 1/(1 - X) truncated), on every
    degree computed.  Twin: Legendre's rate alone, v_p(a!) = (a - s_p(a))/(p-1), is NOT a lower bound: it fails at
    a = p^h already for f = X whenever h >= 2 (the term a/(p^h - 1) is what the inverse series costs)."""
    ok, n, twin_fails, tight = True, 0, 0, 0
    for p, h, N in ((2, 1, 30), (2, 2, 31), (2, 3, 29), (3, 1, 27), (3, 2, 25)):
        U = u_series(p, h, N)
        powers = [[F(1)] + [F(0)] * N]
        for _ in range(N):
            powers.append(mul_trunc(powers[-1], U, N))
        fs = {"X": {1: 1}, "X^2+X^3": {2: 1, 3: 1}, "1+3X-X^2+7X^5": {0: 1, 1: 3, 2: -1, 5: 7},
              "1/(1-X)": {k: 1 for k in range(N + 1)}}
        for name, f in fs.items():
            for a in range(1, N + 1):
                coef = sum(fk * powers[k][a] for k, fk in f.items() if k <= N)
                if coef == 0:
                    continue
                v = vpal(coef * factorial(a), p)
                # v >= a(1/(p-1) - 1/(p^h-1)) - s_p(a)/(p-1), cleared of denominators
                lhs = v * (p - 1) * (p**h - 1)
                rhs = a * ((p**h - 1) - (p - 1)) - sp(a, p) * (p**h - 1)
                ok &= lhs >= rhs
                n += 1
                if name == "X":
                    legendre = (a - sp(a, p))               # (p-1) v_p(a!)
                    if v * (p - 1) < legendre:
                        twin_fails += 1
                    if h >= 2 and a == p**h:
                        tight += v * (p - 1) < legendre     # the first place the twin fails
    print(f"(C2.1) composition bound on {n} nonzero coefficients, five (p,h), four series: {'OK' if ok else 'FAIL'}")
    print(f"TWIN REJECTED (Legendre's rate without the term a/(p^h-1): fails at {twin_fails} coefficients of U_h, "
          f"the first at a = p^h for each h >= 2):", twin_fails > 0 and tight == 3)
    return ok and twin_fails > 0 and tight == 3


def kronecker(D, p):
    """The Kronecker symbol (D/p) of a fundamental discriminant D at a prime p."""
    if D % p == 0:
        return 0
    if p == 2:
        return 1 if D % 8 == 1 else -1
    r = pow(D % p, (p - 1) // 2, p)
    return 1 if r == 1 else -1


def run_proposition_3():
    """Proposition 3, the parts no other program checks (its Legendre identity (1) is B3 of verify_all.py).
    (1) Bargmann-Fock: |P(d)Theta(0)|^2 <= ||P||_F^2 * sum_{nu in supp P} nu! |c_nu|^2, with equality when the
        weighted coefficients are proportional.
    (2) The error-split balance: x/m + m^alpha is least at m^(1+alpha) = x/alpha; in exact form, at alpha = 1,
        x = t^2:  x/m + m - 2t = (m - t)^2 / m, and at alpha = 2, x = 2t^3:  x/m + m^2 - 3t^2 = (m - t)^2 (m + 2t)/m.
        So the growth exponents are 1/2 and 2/3.  Twin: at alpha = 2 the alpha = 1 balance point is not the minimum.
    (3) The ramification-aware idempotent I_{q,d}(p) is 1 exactly where chi_q(p) = +1 and chi_d(p) = -1 and is 0 at
        every ramified prime; off the ramified primes it equals (1 + chi_q - chi_d - chi_q chi_d)/4.  Twin: at a
        ramified prime that two-valued form is not 0 or 1.  The ramified prime's own contribution,
        sum_k (x/p^k - 1)_+ = x/(p-1) - [x p^(-K)/(p-1) + K] with K = floor(log_p x), is within p/(p-1) + K of x/(p-1)."""
    ok1 = True
    rows = [([F(1), F(-2), F(0), F(3, 2)], [F(2, 3), F(1), F(-5), F(1, 4)]),
            ([F(0), F(1), F(1), F(0), F(-1, 7)], [F(3), F(-1, 2), F(2), F(9), F(1)]),
            ([F(5), F(0), F(0), F(2)], [F(1), F(7), F(-3), F(0)])]
    for pc, cc in rows:
        val = sum(factorial(k) * a * b for k, (a, b) in enumerate(zip(pc, cc)))
        normP = sum(factorial(k) * a * a for k, a in enumerate(pc))
        normT = sum(factorial(k) * b * b for k, (a, b) in enumerate(zip(pc, cc)) if a != 0)
        ok1 &= val * val <= normP * normT
    # equality when the two coefficient lists agree: P(d)Theta(0) = ||P||_F^2 = the restricted norm of Theta
    pc = [F(2), F(-1), F(3)]
    val = sum(factorial(k) * a * a for k, a in enumerate(pc))
    normP = sum(factorial(k) * a * a for k, a in enumerate(pc))
    ok1 &= val * val == normP * normP
    # the sum runs over the support of P only: with P = 1 and Theta = 1 + 100 z + 100 z^2 the bound is attained (1 = 1)
    pc, cc = [F(1), F(0), F(0)], [F(1), F(100), F(100)]
    supp = sum(factorial(k) * b * b for k, (a, b) in enumerate(zip(pc, cc)) if a != 0)
    ok1 &= (sum(factorial(k) * a * b for k, (a, b) in enumerate(zip(pc, cc)))) ** 2 == supp == 1
    # failing twin: without the weights nu! (plain sums of squares) the inequality is false at P = Theta = z^2
    pc = cc = [F(0), F(0), F(1)]
    twin1 = (sum(factorial(k) * a * b for k, (a, b) in enumerate(zip(pc, cc)))) ** 2 > sum(a * a for a in pc) * sum(b * b for b in cc)

    ok2, twin2 = True, False
    for t in (F(1), F(3, 2), F(7), F(10, 3)):
        for m in (F(1, 5), F(1), F(2), t, t + F(1, 9), 3 * t):
            ok2 &= t * t / m + m - 2 * t == (m - t) ** 2 / m >= 0
            ok2 &= 2 * t ** 3 / m + m * m - 3 * t * t == (m - t) ** 2 * (m + 2 * t) / m >= 0
        # exponents: the minima are 2 x^(1/2) and 3 (x/2)^(2/3); in t: 2t at x = t^2 and 3t^2 at x = 2t^3
        ok2 &= (t * t / t + t == 2 * t) and (2 * t ** 3 / t + t * t == 3 * t * t)
    x = F(2) * 4 ** 3                                        # alpha = 2, x = 2 t^3 with t = 4
    s = F(181, 16)                                           # a rational near sqrt(x) = 11.31..., the alpha = 1 point
    twin2 = x / s + s * s > 3 * 16

    ok3, twin3, n3 = True, False, 0
    primes = [p for p in range(2, 400) if all(p % r for r in range(2, int(p ** 0.5) + 1))]
    for q, d in ((-3, -23), (5, -7), (-4, 13), (8, -3), (-3, 5)):
        for p in primes:
            a, b = kronecker(q, p), kronecker(d, p)
            I = F(a * a + a, 2) * F(b * b - b, 2)
            ok3 &= I == (1 if (a == 1 and b == -1) else 0)
            naive = F(1 + a - b - a * b, 4)
            if a != 0 and b != 0:
                ok3 &= I == naive
            else:
                ok3 &= I == 0
                twin3 |= naive not in (0, 1)
            n3 += 1
    for p in (3, 23, 5, 7):
        for x in (F(10), F(1000), F(123457, 3), F(10 ** 9)):
            K = 0
            while p ** (K + 1) <= x:
                K += 1
            total = sum(x / p ** k - 1 for k in range(1, K + 1))
            ok3 &= total == x / (p - 1) - (x / p ** K / (p - 1) + K)
            ok3 &= 0 <= x / (p - 1) - total <= F(p, p - 1) + K
    print(f"(P3) Bargmann-Fock bound on three pairs; the balance identities at alpha = 1, 2; the idempotent on {n3} "
          f"(discriminant pair, prime) cases and the ramified prime's sum: {'OK' if ok1 and ok2 and ok3 else 'FAIL'}")
    print("TWINS REJECTED (the bound without its weights nu!; the alpha = 1 balance point at alpha = 2; the "
          "two-valued filter at a ramified prime):", twin1 and twin2 and twin3)
    return ok1 and ok2 and ok3 and twin1 and twin2 and twin3


if __name__ == "__main__":
    ok1 = run()
    print("\n--- dissolution (mod -> support via p^h==1 mod q; log -> digit-sum cancels) ---")
    ok2 = run_dissolution()
    print("\n--- the first digit of the unit that (V) leaves ---")
    ok2 = run_leading_digit() and ok2
    print("\n--- Corollary 2.1: what the valuation gives for a composed series ---")
    ok2 = run_corollary_2_1() and ok2
    print("\n--- Proposition 3: the three tools stated beside the lemma ---")
    ok2 = run_proposition_3() and ok2
    # The smallest cases, worked in the text: p = 2.  Height 2: l = X + X^4/2 + ..., inverse z - z^4/2 + ...,
    # c_4 = 4! * (-1/2) = -12 = -3 * 2^2, exponent 2 = (p^h - p)/(p - 1).  Height 1: c_2 = 2! * (-1/2) = -1, exponent 0.
    worked = (u_coeff(2, 2, 4), factorial(4) * u_coeff(2, 2, 4), vpal(factorial(4) * u_coeff(2, 2, 4), 2),
              u_coeff(2, 1, 2), vpal(factorial(2) * u_coeff(2, 1, 2), 2))
    ok_worked = worked == (F(-1, 2), -12, 2, F(-1, 2), 0) and u_coeff(2, 2, 2) == 0 and u_coeff(2, 2, 3) == 0
    print(f"\n[{'PASS' if ok_worked else 'FAIL'}] the cases worked in the text: p = 2, h = 2 gives c_4 = -12 (exponent 2); h = 1 gives c_2 = -1 (exponent 0)")
    ok2 = ok_worked and ok2
    # Lemma 2's proof, term by term, at the case named in its ledger line (p = 2, h = 2, m = 5; q_1 = 1, q_2 = 5).
    # The carry term (sum s_p(k_j) - s_p(sum k_j p^(hj)))/(p - 1) vanishes at BOTH tuples k = (5, 0) and k = (0, 1);
    # the first summand sum k_j e_j is 10 at (5, 0) and 13 at (0, 1), and that is what makes the minimum unique.
    p_l, h_l, m_l = 2, 2, 5
    q_of = lambda j: sum(p_l ** (h_l * i) for i in range(j))
    e_of = lambda j: (p_l ** (h_l * j) - 1) // (p_l - 1) - j
    terms = {}
    for k2 in range(m_l // q_of(2) + 1):
        k1 = m_l - k2 * q_of(2)
        first = k1 * e_of(1) + k2 * e_of(2)
        carry = (sp(k1, p_l) + sp(k2, p_l) - sp(k1 * p_l ** h_l + k2 * p_l ** (2 * h_l), p_l)) // (p_l - 1)
        terms[(k1, k2)] = (first, carry)
    ok_terms = terms == {(5, 0): (10, 0), (0, 1): (13, 0)}
    ok_terms = ok_terms and vpal(factorial(1 + 3 * m_l) * u_coeff(p_l, h_l, 1 + 3 * m_l), p_l) == 10 == m_l * (p_l ** h_l - p_l) // (p_l - 1)
    print(f"[{'PASS' if ok_terms else 'FAIL'}] Lemma 2 term by term at p = 2, h = 2, m = 5: the carry term is 0 at both tuples; "
          "the first summand (10 against 13) makes the minimum unique, and v_2(c_16) = 10")
    ok2 = ok_terms and ok2
    if not (ok1 and ok2):
        print("\nFAILED")
        sys.exit(1)
    print("\nALL EXACT CHECKS PASSED")
