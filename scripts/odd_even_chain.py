"""The sign read on the object chain (odd, even sites: products q_k e_k) and on the relation chain (even, odd sites: e_k q_(k+1)).
Atoms t_j (= x_j^2), moments c_k = sum t_j^(k+1). Exact arithmetic, standard library only: a conjugate pair of atoms is handled
in Q(i) as pairs of Fractions; its moments come out real (each is a sum of conjugates), so the Hankel determinants and the
qd quantities q_k, e_k are exact rationals and their signs are decided without rounding.
"""
from fractions import Fraction as Fr

# import sympy as sp                                   # the replaced sympy calls are kept as comments beside each step


def gmul(a, b):
    """Product in Q(i); a number is (re, im) with Fraction parts."""
    return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])


def gpow(z, k):
    out = (Fr(1), Fr(0))
    for _ in range(k):
        out = gmul(out, z)
    return out


def det(M):
    """Exact determinant of a rational matrix by Bareiss fraction-free elimination (every division is exact).
    # sympy:  sp.Matrix(M).det()
    """
    A = [row[:] for row in M]
    n, sign, prev = len(A), 1, Fr(1)
    for k in range(n - 1):
        if A[k][k] == 0:                                   # pivot: swap in a row with a nonzero entry in column k
            r = next((r for r in range(k + 1, n) if A[r][k] != 0), None)
            if r is None:
                return Fr(0)
            A[k], A[r] = A[r], A[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j]*A[k][k] - A[i][k]*A[k][j]) / prev
        prev = A[k][k]
    return sign*A[n - 1][n - 1]


def qd(atoms):
    n = len(atoms)
    # sympy:  c = [sp.simplify(sp.expand(sum(t**(k+1) for t in atoms))) for k in range(2*n+1)]
    c = []
    for k in range(2*n + 1):
        re = im = Fr(0)
        for t in atoms:
            v = gpow(t, k + 1)
            re += v[0]; im += v[1]
        assert im == 0, "a conjugation-closed set of atoms has real moments"
        c.append(re)
    # sympy:  H = lambda s, m: sp.Integer(1) if m == 0 else sp.Matrix(m, m, lambda i, j: c[i+j+s]).det()
    H = lambda s, m: Fr(1) if m == 0 else det([[c[i + j + s] for j in range(m)] for i in range(m)])
    q = [H(1, k)*H(0, k-1)/(H(0, k)*H(1, k-1)) for k in range(1, n+1)]
    e = [H(0, k+1)*H(1, k-1)/(H(0, k)*H(1, k)) for k in range(1, n)]
    return q, e


def read(atoms):
    q, e = qd(atoms)
    obj = [q[k]*e[k] for k in range(len(e))]                   # tower with weights t     (sympy: sp.sign(q[k]*e[k]))
    rel = [e[k]*q[k+1] for k in range(len(e))]                 # tower with weights t^2   (sympy: sp.sign(e[k]*q[k+1]))
    return q, e, all(s > 0 for s in obj), all(s > 0 for s in rel)


def nstr(x, dps):
    """x to dps significant digits, laid out like sympy's str(sp.N(x, dps)) (mpmath's to_str: fixed point when the
    leading digit's position lies strictly between min(-(dps//3), -5) and dps, trailing zeros kept).  Display only."""
    if x == 0:
        return "0"
    sign, a = ("-" if x < 0 else ""), abs(Fr(x))
    e = len(str(a.numerator)) - len(str(a.denominator))       # leading-digit position, made exact: 10^e <= a < 10^(e+1)
    if a < Fr(10)**e:
        e -= 1
    if a >= Fr(10)**(e + 1):
        e += 1
    m = round(a / Fr(10)**(e - dps + 1))                       # exact rounding of the rational (half to even)
    if m == 10**dps:
        m //= 10; e += 1
    d = str(m)
    if min(-(dps//3), -5) < e < dps:
        d = ("0"*(-e) + d) if e < 0 else d
        split = 1 if e < 0 else e + 1
        return sign + d[:split] + "." + d[split:]
    return sign + d[0] + "." + d[1:] + f"e{e:+}"


R = Fr
I7 = (Fr(1, 3), Fr(1, 7))                                     # 1/3 + i/7     (sympy: R(1, 3)+sp.I/7)
cases = [("all t > 0 (x real)", [R(1), R(1, 2), R(1, 3), R(1, 5)], True, True),
         ("one t < 0 (x imaginary)", [R(1), R(1, 2), R(1, 3), -R(1, 5)], False, True),
         ("a conjugate pair in t", [R(1), R(1, 2), I7, (I7[0], -I7[1])], False, False)]
n = 0
for name, atoms, wo, wr in cases:
    q, e, o, r = read([t if isinstance(t, tuple) else (t, Fr(0)) for t in atoms])
    good = (o == wo) and (r == wr); n += good
    print(f"[{'PASS' if good else 'FAIL'}] {name}: object chain q_k e_k > 0: {o}; relation chain e_k q_(k+1) > 0: {r}")
    print("      q =", [nstr(x, 5) for x in q], " e =", [nstr(x, 5) for x in e])     # sympy: str(sp.N(x, 5))
print(f"{n} of {len(cases)} lines pass")
raise SystemExit(0 if n == len(cases) else 1)    # nonzero exit when any FAIL line was printed
