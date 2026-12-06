#!/usr/bin/env python3
"""Exact checks for the three index differentials of section 6B -- standard library only.

The three "differentials" are one chain: how the negative index of a moment form (the count of off-axis
conjugate pairs, Theorem N) changes across three kinds of boundary.

  D1  Across a heat fold.  Under F_tau = -F_xx an m-fold zero x^m becomes F_tau = exp(-tau d^2) x^m (a scaled
      Hermite polynomial).  For tau > 0 all m zeros are real; for tau < 0 exactly (m mod 2) are real and the
      other 2*floor(m/2) form floor(m/2) conjugate pairs.  Checked for m = 2..9 at tau = +-1/10 and +-3.
  D2  The jump of the negative index across that fold is floor(m/2) -- one per conjugate pair, not one per
      zero.  The index is read on the Hermite (power-sum) matrix (p_{i+j}) of the zeros, whose negative index
      is exactly the number of conjugate pairs.
  D3  Across a tower puncture: H^{(s+2)}_N is H^{(s)}_{N+1} with row and column 0 removed, so the index
      steps by 0 or 1 (Cauchy interlacing).  Checked on three atomic measures with conjugate pairs and
      negative weights.
  D4  Across the idele norm: the norm R_{>0} <- C_Q has a homomorphic section (t at infinity, 1 elsewhere),
      so its extension class is zero and a native defect can only be of signature type -- which D2 counts.

Every group has a failing twin.  Everything is exact rational arithmetic (fractions.Fraction); nothing needs
to be installed.  How each exact step works, and the one-line sympy call it replaces, is written beside it
(the sympy lines are commented out: they give the same answers and are there for a reader who prefers them).
"""
import sys
from fractions import Fraction as Fr
from math import factorial

# import sympy as sp                                   # optional: the commented sympy lines below use it

FAILS, LINES = [], 0


def check(name, ok, detail=""):
    """Print one PASS/FAIL line and remember failures (the script exits nonzero if any)."""
    global LINES
    LINES += 1
    print(("PASS " if ok else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------------------------------------------------------
# Polynomials are lists of Fractions, lowest degree first: [a0, a1, ..., an] means a0 + a1 x + ... + an x^n.
# ---------------------------------------------------------------------------------------------------------------
def trim(p):
    """Drop zero leading coefficients (so the last entry is the leading coefficient)."""
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def evaluate(p, x):
    """Horner's rule."""
    v = Fr(0)
    for c in reversed(p):
        v = v * x + c
    return v


def derivative(p):
    return trim([k * p[k] for k in range(1, len(p))] or [Fr(0)])


def poly_rem(a, b):
    """Remainder of a divided by b (exact long division)."""
    a = trim(a)
    b = trim(b)
    while len(a) >= len(b) and any(a):
        f = a[-1] / b[-1]
        shift = len(a) - len(b)
        for i, c in enumerate(b):
            a[i + shift] -= f * c
        a = trim(a[:-1]) if a[-1] == 0 else trim(a)
    return a


def heat(m, tau):
    """exp(-tau d^2) x^m, exact: sum over k of (-tau)^k / k! times the 2k-th derivative of x^m.

    The series stops at k = floor(m/2) because higher derivatives of x^m vanish.
    # sympy:  sp.Poly(sum((-tau)**k / sp.factorial(k) * sp.diff(x**m, x, 2*k) for k in range(m//2 + 1)), x)
    """
    p = [Fr(0)] * (m + 1)
    for k in range(m // 2 + 1):
        # d^{2k} x^m = m! / (m-2k)! x^{m-2k}
        p[m - 2 * k] += Fr(-tau) ** k / factorial(k) * Fr(factorial(m), factorial(m - 2 * k))
    return p


def count_real_roots(p):
    """Number of distinct real roots, exact, by Sturm's theorem.

    The Sturm chain p, p', -rem(p, p'), ... ; the number of real roots is V(-inf) - V(+inf), where V counts sign
    changes of the chain's leading behaviour at each end.  (The heat polynomials here have simple roots.)
    # sympy:  sp.Poly(p, x).count_roots()
    """
    chain = [trim(p), derivative(p)]
    while len(chain[-1]) > 1 or chain[-1][0] != 0:
        r = poly_rem(chain[-2], chain[-1])
        if len(r) == 1 and r[0] == 0:
            break
        chain.append([-c for c in r])

    def changes(signs):
        s = [x for x in signs if x != 0]
        return sum(1 for a, b in zip(s, s[1:]) if a * b < 0)

    at_plus = [q[-1] for q in chain]                                   # sign of the leading coefficient
    at_minus = [q[-1] * (-1) ** (len(q) - 1) for q in chain]           # ... times (-1)^degree
    return changes(at_minus) - changes(at_plus)


def power_sums(p, how_many):
    """p_k = sum of (root)^k over the roots of the monic polynomial p, by Newton's identities, exact.

    With p = x^n + c_1 x^{n-1} + ... + c_n:  p_k + c_1 p_{k-1} + ... + c_{k-1} p_1 + k c_k = 0  (c_k = 0 for k > n).
    """
    n = len(p) - 1
    lead = p[-1]
    c = [p[n - k] / lead for k in range(n + 1)]                        # c[0] = 1, c[k] = coefficient of x^{n-k}
    ps = [Fr(n)]
    for k in range(1, how_many):
        s = k * c[k] if k <= n else Fr(0)
        for i in range(1, k):
            if i <= n:
                s += c[i] * ps[k - i]
        ps.append(-s)
    return ps


def char_poly(M):
    """Characteristic polynomial det(lam I - M), exact, by the Faddeev-LeVerrier recursion.

    M_0 = 0, c_n = 1;  M_k = M M_{k-1} + c_{n-k+1} I,  c_{n-k} = -tr(M M_k) / k.  Returns [c_0, ..., c_n].
    # sympy:  sp.Matrix(M).charpoly(lam)
    """
    n = len(M)
    c = [Fr(0)] * (n + 1)
    c[n] = Fr(1)
    Mk = [[Fr(0)] * n for _ in range(n)]
    for k in range(1, n + 1):
        prod = [[sum(M[i][l] * Mk[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
        Mk = [[prod[i][j] + (c[n - k + 1] if i == j else 0) for j in range(n)] for i in range(n)]
        AM = [[sum(M[i][l] * Mk[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
        c[n - k] = -sum(AM[i][i] for i in range(n)) / k
    return c


def n_minus(M):
    """Negative index of a real symmetric matrix, exact.

    Its eigenvalues are real, so by Descartes' rule of signs the number of negative eigenvalues equals the number
    of sign changes in the coefficients of char_poly(-lam).  (Exact: no eigenvalue is ever computed.)
    """
    c = char_poly(M)
    flipped = [ci * (-1) ** i for i, ci in enumerate(c)]               # coefficients of char_poly(-lam)
    s = [x for x in flipped if x != 0]
    return sum(1 for a, b in zip(s, s[1:]) if a * b < 0)


def hermite_matrix(p):
    """(p_{i+j}) for the roots of p: its negative index counts the conjugate pairs among the roots."""
    n = len(p) - 1
    ps = power_sums(p, 2 * n - 1)
    return [[ps[i + j] for j in range(n)] for i in range(n)]


def d_checks():
    ok1, ok2, twin, rows = True, True, True, []
    for m in range(2, 10):
        for t in (Fr(1, 10), Fr(3)):
            after, before = heat(m, t), heat(m, -t)                    # tau > 0 is after the fold
            ok1 &= count_real_roots(after) == m and count_real_roots(before) == m % 2
            jump = n_minus(hermite_matrix(before)) - n_minus(hermite_matrix(after))
            ok2 &= jump == m // 2
            twin &= jump != m
        rows.append(f"m={m}: jump {m // 2}")
    check("D1 an m-fold heat zero has m real zeros after the fold and (m mod 2) before it, m = 2..9", ok1)
    check("D2 the negative index jumps by exactly floor(m/2) across the fold (one per conjugate pair)", ok2,
          "; ".join(rows[:4]) + "; ...")
    check("D2 twin: a jump of m (one per zero rather than per pair) is refuted for every m >= 2", twin)


# ---------------------------------------------------------------------------------------------------------------
# Gaussian rationals for D3: a measure closed under conjugation has real moments, computed exactly.
# ---------------------------------------------------------------------------------------------------------------
def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cpow(z, k):
    out = (Fr(1), Fr(0))
    for _ in range(k):
        out = cmul(out, z)
    return out


def hankel(atoms, s, N):
    """H^{(s)}_N = (sum_j w_j z_j^{s+i+k}), i, k < N.  Atoms are (z, w) with z, w Gaussian rationals."""
    mom = []
    for n in range(s, s + 2 * N - 1):
        re = im = Fr(0)
        for z, w in atoms:
            v = cmul(w, cpow(z, n))
            re += v[0]
            im += v[1]
        assert im == 0, "a conjugation-closed measure has real moments"
        mom.append(re)
    return [[mom[i + k] for k in range(N)] for i in range(N)]


def d3_checks():
    def g(a, b=0):
        return (Fr(a), Fr(b))
    measures = [
        [(g(Fr(1, 2)), g(1)), (g(Fr(1, 3)), g(1)), (g(Fr(1, 5)), g(-1)), (g(Fr(1, 7)), g(1))],            # a negative weight
        [(g(Fr(1, 2), Fr(1, 3)), g(1)), (g(Fr(1, 2), Fr(-1, 3)), g(1)), (g(Fr(1, 4)), g(2)), (g(Fr(1, 6)), g(1))],  # a pair
        [(g(Fr(2, 3), Fr(1, 5)), g(1, 1)), (g(Fr(2, 3), Fr(-1, 5)), g(1, -1)), (g(Fr(1, 3)), g(-1)),       # both
         (g(Fr(1, 5)), g(1)), (g(Fr(1, 9)), g(3))],
    ]
    ok, steps = True, set()
    for atoms in measures:
        for s in (0, 1, 2):
            for N in (1, 2, 3, 4):
                big, small = hankel(atoms, s, N + 1), hankel(atoms, s + 2, N)
                punctured = [row[1:] for row in big[1:]]              # remove row and column 0
                d = n_minus(big) - n_minus(small)
                ok &= punctured == small and d in (0, 1)
                steps.add(d)
    # twin: two forms NOT related by a puncture need not obey the bound
    A = [[Fr(-1) if i == j else Fr(0) for j in range(3)] for i in range(3)]
    B = [[Fr(1) if i == j else Fr(0) for j in range(2)] for i in range(2)]
    check("D3 H^(s+2)_N is H^(s)_{N+1} punctured at row/column 0, and the index steps by 0 or 1 "
          "(three measures, s = 0..2, N = 1..4)", ok and steps == {0, 1}, f"steps seen {sorted(steps)}")
    check("D3 twin: without the puncture relation the step bound fails (diag(-1,-1,-1) against diag(1,1): step 3)",
          n_minus(A) - n_minus(B) not in (0, 1))


# ---------------------------------------------------------------------------------------------------------------
# D4: ideles of Q, on finitely many places; a missing place means the component 1.
# ---------------------------------------------------------------------------------------------------------------
def padic_abs(q, p):
    """|q|_p = p^(-v_p(q)), exact."""
    q = Fr(q)
    if q == 0:
        return Fr(0)
    v, n, d = 0, q.numerator, q.denominator
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return Fr(1, p ** v) if v >= 0 else Fr(p ** (-v))


PRIMES = (2, 3, 5, 7, 11, 13)


def norm(idele):
    """The idele norm |a_inf| * prod_p |a_p|_p."""
    out = abs(Fr(idele.get("inf", 1)))
    for p in PRIMES:
        out *= padic_abs(idele.get(p, 1), p)
    return out


def mul(a, b):
    """Componentwise product of two ideles."""
    return {k: Fr(a.get(k, 1)) * Fr(b.get(k, 1)) for k in set(a) | set(b)}


def d4_checks():
    vals = [Fr(1, 2), Fr(3), Fr(5, 7), Fr(11, 4), Fr(9, 10), Fr(13, 6)]

    def s(t):                                                           # the archimedean section
        return {"inf": t}
    sec = all(norm(s(t)) == t for t in vals)
    hom = all(mul(s(y), s(z)) == s(y * z) for y in vals for z in vals)
    check("D4 the archimedean section t -> (t at infinity, 1 elsewhere) is a section of the idele norm and a "
          "homomorphism (cocycle 1 on 36 pairs): the norm extension splits, its class is zero", sec and hom)

    def diag(t):                                                        # the principal embedding
        return {"inf": t, **{p: t for p in PRIMES}}
    check("D4 twin: the principal embedding has norm 1 (product formula) and so is not a section",
          all(norm(diag(t)) == 1 for t in vals) and any(norm(diag(t)) != t for t in vals))

    # a set section twisted by the norm-one idele (2 at infinity, 2 at the place 2) when t has an even denominator
    def c(t):
        return {"inf": Fr(2), 2: Fr(2)} if t.denominator % 2 == 0 else {}

    def s2(t):
        return mul(s(t), c(t))
    kap = [mul(mul(s2(y), s2(z)), {k: 1 / v for k, v in s2(y * z).items()}) for y in vals for z in vals]
    check("D4 twin: a twisted set section is still a section but its cocycle is nontrivial and lies in the norm-one "
          "kernel (a coboundary of the twist: repairable, class zero)",
          norm({"inf": Fr(2), 2: Fr(2)}) == 1 and all(norm(s2(t)) == t for t in vals)
          and any(any(v != 1 for v in k.values()) for k in kap) and all(norm(k) == 1 for k in kap))


if __name__ == "__main__":
    if not __debug__:
        sys.exit("refusing to run under python -O (an assert guards the real-moment check)")
    d_checks()
    d3_checks()
    d4_checks()
    print(f"\n{LINES - len(FAILS)}/{LINES} exact checks passed")
    if FAILS:
        print("FAILED: " + ", ".join(FAILS))
        sys.exit(1)
    print("ALL EXACT CHECKS PASSED")
