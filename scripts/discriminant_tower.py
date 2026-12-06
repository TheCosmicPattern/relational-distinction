"""The tower at full order is the discriminant. For N atoms t_j with weights w_j, the N x N Hankel determinant of the
moments c_k = sum w_j t_j^k has a single Cauchy-Binet term:  det H_N = prod w_j * prod_{i<j} (t_i - t_j)^2.
Conjugate pairs carry conjugate weights (so every moment is real); a pair contributes |w|^2 > 0 to prod w and one factor
(t - conj t)^2 = -4 (Im t)^2 < 0 to the Vandermonde square.  Hence, for DISTINCT atoms (the domain of the law), exactly,
    sign det H_N = (-1)^(number of off-axis pairs) * sign(prod of the REAL weights),
    n_-(H_N)     = (number of off-axis pairs) + (number of real atoms with negative weight),
so with positive real weights (the even-site tower, w_j = t_j > 0 on the axis) the zeros of det in heat time are exactly the
meetings and n_- is the number of off-axis pairs.  The edge of the law is a coincident atom (a meeting): det = 0 and the form
loses a direction; a conjugate pair landing on the axis as a double atom loses its negative square.
All arithmetic is exact and needs only the standard library (fractions.Fraction; Gaussian rationals as Fraction pairs):
det by Bareiss elimination and by the product formula (two routes); inertia from the exact characteristic polynomial
(Faddeev-LeVerrier), which is real-rooted (H symmetric), by Descartes' rule with equality.  The sympy call each step
replaces is kept beside it as a comment."""
import math
from decimal import Decimal
from fractions import Fraction as Fr

# import sympy as sp                                   # only the commented "# sympy:" lines below use it
R = Fr                                                 # sympy: R = sp.Rational
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(bool(c))


class G:
    """A Gaussian rational re + i*im (Fraction parts): the field Q(i) the atoms and weights live in."""
    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re, self.im = Fr(re), Fr(im)

    def __add__(self, o):
        o = o if isinstance(o, G) else G(o)
        return G(self.re + o.re, self.im + o.im)
    __radd__ = __add__

    def __sub__(self, o):
        o = o if isinstance(o, G) else G(o)
        return G(self.re - o.re, self.im - o.im)

    def __mul__(self, o):
        o = o if isinstance(o, G) else G(o)
        return G(self.re*o.re - self.im*o.im, self.re*o.im + self.im*o.re)
    __rmul__ = __mul__

    def __pow__(self, k):
        out = G(1)
        for _ in range(k):
            out = out*self
        return out

    def conj(self):                                     # sympy: sp.conjugate(t)
        return G(self.re, -self.im)


def sign(v):                                            # sympy: sp.sign(v)   (v an exact rational)
    return (v > 0) - (v < 0)


def nfmt(x, dps):
    """f"{sp.N(x, dps)}" for an exact rational x: dps significant digits in mpmath's layout (fixed point when the leading
    digit's position lies strictly between min(-(dps//3), -5) and dps), passed through Decimal as sympy's Float.__format__
    does (hence "E-7").  Display only: every check works on the exact value."""
    if x == 0:
        return "0"
    s, a = ("-" if x < 0 else ""), abs(Fr(x))
    e = len(str(a.numerator)) - len(str(a.denominator))         # made exact below: 10^e <= a < 10^(e+1)
    if a < Fr(10)**e:
        e -= 1
    if a >= Fr(10)**(e + 1):
        e += 1
    m = round(a / Fr(10)**(e - dps + 1))                        # exact rounding of the rational (half to even)
    if m == 10**dps:
        m //= 10; e += 1
    d = str(m)
    if min(-(dps//3), -5) < e < dps:
        d = ("0"*(-e) + d) if e < 0 else d
        split = 1 if e < 0 else e + 1
        out = s + d[:split] + "." + d[split:]
    else:
        out = s + d[0] + "." + d[1:] + f"e{e:+}"
    return str(Decimal(out))


def bareiss_det(M):
    """Exact determinant by Bareiss fraction-free elimination: each update divides exactly by the previous pivot.
    # sympy:  H.det(method="bareiss")
    """
    A = [row[:] for row in M]
    n, sg, prev = len(A), 1, Fr(1)
    for k in range(n - 1):
        if A[k][k] == 0:
            r = next((r for r in range(k + 1, n) if A[r][k] != 0), None)
            if r is None:
                return Fr(0)                            # column k is zero on and below the diagonal: singular
            A[k], A[r] = A[r], A[k]
            sg = -sg
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j]*A[k][k] - A[i][k]*A[k][j]) / prev
        prev = A[k][k]
    return sg*A[n - 1][n - 1]


def char_poly(M):
    """det(x I - M) by the Faddeev-LeVerrier recursion, exact; returns [c_0, ..., c_n] (lowest degree first).
    M_0 = 0, c_n = 1;  M_k = M M_{k-1} + c_{n-k+1} I,  c_{n-k} = -tr(M M_k) / k.
    # sympy:  sp.Poly(H.charpoly(x).as_expr(), x).all_coeffs()      (that list is leading first)
    """
    n = len(M)
    c = [Fr(0)]*(n + 1)
    c[n] = Fr(1)
    Mk = [[Fr(0)]*n for _ in range(n)]
    for k in range(1, n + 1):
        P = [[sum(M[i][l]*Mk[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
        Mk = [[P[i][j] + (c[n - k + 1] if i == j else 0) for j in range(n)] for i in range(n)]
        c[n - k] = -sum(sum(M[i][l]*Mk[l][i] for l in range(n)) for i in range(n)) / k
    return c


def inertia(H):
    """(n_plus, n_zero, n_minus) of a rational symmetric matrix from its exact characteristic polynomial (Descartes).
    H symmetric => every root is real, so Descartes' bound is attained: the sign changes of the coefficients count the
    positive eigenvalues, and the multiplicity of the eigenvalue 0 is the number of vanishing lowest coefficients."""
    c = char_poly(H)[::-1]                              # leading first, exact rationals
    n = len(H)
    n0 = 0
    while n0 < n and c[n - n0] == 0:
        n0 += 1
    nz = [v for v in c[: n - n0 + 1] if v != 0]
    npos = sum(1 for a, b in zip(nz, nz[1:]) if (a > 0) != (b > 0))
    return npos, n0, n - n0 - npos


def scene(real, pairs):
    """real: list of (t, w) rational; pairs: list of (t, w) Gaussian rational, each also taken with its conjugate."""
    atoms, wts = [], []
    for t, w in real:
        atoms.append(G(t)); wts.append(G(w))
    for t, w in pairs:
        atoms += [t, t.conj()]; wts += [w, w.conj()]
    n = len(atoms)
    # sympy:  c = [sp.expand(sum(wj*tj**k for wj, tj in zip(wts, atoms))) for k in range(2*n)]
    cz = [sum((wj*tj**k for wj, tj in zip(wts, atoms)), G(0)) for k in range(2*n)]
    if any(v.im != 0 for v in cz):                      # sympy: any(sp.im(v) != 0 for v in c)
        raise SystemExit("a moment is not real: the conjugate weights were not paired")
    c = [v.re for v in cz]
    H = [[c[i+j] for j in range(n)] for i in range(n)]  # sympy: sp.Matrix(n, n, lambda i, j: c[i+j])
    det = bareiss_det(H)
    # second route, the Cauchy-Binet product, computed in Q(i): it must come out real and equal to det
    # sympy:  rhs = sp.expand(sp.prod(wts)*sp.prod([(atoms[i]-atoms[j])**2 for i in range(n) for j in range(i+1, n)]))
    rz = G(1)
    for w in wts:
        rz = rz*w
    for i in range(n):
        for j in range(i+1, n):
            rz = rz*(atoms[i] - atoms[j])**2
    rhs = rz.re if rz.im == 0 else None                 # a nonreal product can never equal the real det
    return H, det, rhs


def lcg(seed):
    x = seed
    while True:
        x = (1103515245*x + 12345) % 2**31
        yield x


def rr(g, lo=-6, hi=6, den=7):
    v = 0
    while v == 0:
        v = R(next(g) % (hi-lo+1) + lo, next(g) % den + 1)
    return v


# D1-D3: the even-site tower (weights w_j = t_j) on the scenes of the manuscript
c1 = G(R(1, 3), R(1, 7)); c2 = G(R(1, 6), R(1, 11))   # sympy: c1 = R(1, 3)+sp.I/7; c2 = R(1, 6)+sp.I/11
for tag, real, prs in (("D1", [R(1), R(1, 2), R(1, 3), R(1, 5)], []),
                       ("D2", [R(1), R(1, 2)], [c1]),
                       ("D3", [R(1)], [c1, c2])):
    H, det, rhs = scene([(t, t) for t in real], [(t, t) for t in prs])
    npl, n0, nmi = inertia(H)
    good = det == rhs and n0 == 0 and nmi == len(prs) and sign(det) == (-1)**len(prs)
    ok(tag, good, f"{len(real)} atoms on the axis, {len(prs)} pair(s) off it: det by elimination = product formula = {nfmt(det, 6)} (exact); "
                  f"exact inertia (n+, n0, n-) = ({npl}, {n0}, {nmi})")       # sympy: {sp.N(det, 6)}

# D5: random scenes with weights of either sign, rational and Gaussian-rational atoms (predeclared: seed 20261201, 60 draws)
g = lcg(20261201)
law_sign = law_neg = law_det = 0; tw_sign = tw_neg = 0; tested = 0; with_negw = 0
for _ in range(60):
    nr = next(g) % 4; npair = next(g) % 3
    if nr + 2*npair == 0:
        nr = 1
    real = [(rr(g), rr(g)) for _ in range(nr)]
    if len({t for t, _ in real}) < nr:                      # distinct atoms only: a coincidence is the edge (D4)
        continue
    # sympy:  prs = [(rr(g) + rr(g, 1, 6)*sp.I, rr(g) + rr(g)*sp.I) for _ in range(npair)]    (same draws, same order)
    prs = [(G(rr(g), rr(g, 1, 6)), G(rr(g), rr(g))) for _ in range(npair)]
    H, det, rhs = scene(real, prs)
    npl, n0, nmi = inertia(H)
    negw = sum(1 for _, w in real if w < 0)
    sgn_w = sign(math.prod(w for _, w in real)) if real else 1      # sympy: sp.sign(sp.prod([w for _, w in real]))
    tested += 1; with_negw += negw > 0
    law_det += det == rhs
    law_sign += sign(det) == (-1)**npair*sgn_w
    law_neg += (n0 == 0 and nmi == npair + negw)
    tw_sign += sign(det) == (-1)**npair                  # twin: the sign law without sign(prod w)
    tw_neg += nmi == npair                                  # twin: n_- = pairs, ignoring negative real weights
ok("D5", law_det == law_sign == law_neg == tested and tested >= 50,
   f"{tested} random exact scenes (distinct atoms; up to 3 real, up to 2 conjugate pairs, weights of both signs): det = prod w * Vandermonde^2 in {law_det}, "
   f"sign det = (-1)^pairs sign(prod real w) in {law_sign}, n- = pairs + #negative real weights in {law_neg}")
ok("D5-twin", tw_sign < tested and tw_neg < tested and with_negw > 0,
   f"failing twin rejected - the sign law with sign(prod w) dropped holds in only {tw_sign} of {tested}; n- = pairs alone in only {tw_neg} of {tested} "
   f"({with_negw} scenes carry a negative real weight): the weight sign is part of the law")
# D4 scoped: domain = distinct atoms (D1-D5); edge = a coincident atom.
#   (i) two real atoms meet: det must be exactly 0 and the inertia must gain one zero direction (n0 = 1), n- unchanged;
#   (ii) a conjugate pair landing on the axis (Im t -> 0) becomes a double real atom: n- must drop by exactly one (1 -> 0), n0 = 1;
#   (iii) a near-meeting (atoms 10^-6 apart) is still inside the domain: no zero direction.
Hm, dm, _ = scene([(R(1), R(1)), (R(1, 2), R(1, 2)), (R(1, 2), R(1, 2))], [])
im_ = inertia(Hm)
Hp, dp_, _ = scene([(R(1), R(1))], [(G(R(1, 3), R(1, 7)), G(R(1, 3)))])     # sympy: [(R(1, 3) + sp.I/7, R(1, 3))]
Hq, dq, _ = scene([(R(1), R(1)), (R(1, 3), R(1, 3)), (R(1, 3), R(1, 3))], [])
ip_, iq_ = inertia(Hp), inertia(Hq)
inear = inertia(scene([(R(1), R(1)), (R(1, 2), R(1, 2)), (R(1, 2)+R(1, 10**6), R(1, 2))], [])[0])
ok("D4", dm == 0 and im_ == (2, 1, 0) and ip_[2] == 1 and dq == 0 and iq_ == (2, 1, 0) and inear[1] == 0,
   f"domain: distinct atoms (D1-D5), det != 0, no zero direction (near-meeting 10^-6 apart: inertia {inear}); "
   f"edge: two real atoms meeting give det = {dm} and inertia {im_} (one zero direction, n- unchanged); "
   f"a pair at 1/3 +- i/7 (inertia {ip_}) landing on the axis as a double atom gives det = {dq} and inertia {iq_}: its negative square is gone")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
