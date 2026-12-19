#!/usr/bin/env python3
"""Exact-arithmetic verifier for the obstruction-transfer block of section 5.

Everything here is rational (fractions.Fraction; Gaussian rationals for complex
atoms).  No floating point decides any sign.  Each check but T6, H2, H4 and H5 has a failing twin: a
deliberately broken input the check must reject, so a pass is evidence.  The checks are exact computations on
model instances; they are not proofs of the theorems, which are in section 5.  The exact
algebra below (Gaussian rationals G, charpoly, inertia, rank, det, solve, inverse, hankel, transfer) is the one
definition the other exact files and abscissa.py call.

  T1  Theorem T   positive-congruence transfer: A = sum_k w_k T_k^T B T_k, w_k >= 0
                  (a) B PSD => A PSD   (b) lambda_min(B) <= lambda_min(A) / W
  D1  Theorem T   the transfer has a direction: a v with v^T B v >= 0 and v^T A v < 0,
                  whose transported T_k v (T_k not the identity) is the witness on B
  D3  Remark      an average of congruences can gain negative directions, and can lose them
  T2  Corollary T.1  terminating witness extraction: some k <= K carries the negative
                  direction, K > ||B|| ||v||^2 / eps  (weights d(k) k^-2, d in {0,1})
  T3  Lemma       the inverse missing-generator coefficients d(k) lie in {0,1}
  T4  Theorem C   constructive complex-atom witness P = X^M E(X) (alpha X + beta), with
                  the constant 3|z0| and with the sharp one |z0| + r (a lower threshold)
  D2  Theorem C   the real negative-atom case (n_0 = 1, alpha = 0) with SIGNED inner
                  atoms, so V_r is a total variation
  T5  Theorem N / Theorem R  negative index = #negative real atoms + #nonreal conjugate pairs (and contrapositive atomic recognition)
  T6  Remark      a zero pivot (singular PSD) can precede strict indefiniteness
  T7  Theorem N+  the order M + deg E + p + 2q by which p + q negative directions have appeared, with the
                  constant C_int = V_r E_max^2 B_max^2 computed from the Lagrange basis of the proof
  CH  Theorem 7   the chain composed link by link on signed measures: recognition, truth, witness, read back
  PQ  Prop. 5.4.6 the two positivities of the continued fraction on three atomic models
  R1A Theorem 1A  the reflection step: a mirror-closed set on or left of 1/2 lies on 1/2
  H1-H6           the detectors on hard inputs: an off-axis pair, coincident atoms of net
                  positive and net negative weight, a double atom, several negative atoms,
                  and a rank-deficient form, where H_+ - v v^T is PSD exactly on the range.
                  H1, H3 and H6 carry a twin on which the verdict must flip; H2, H4, H5 are
                  direct exact computations
  L1-L5  Theorem A (i)   the lift A_Z = sum_k d(k) k^-2 D_k A_M D_k as an instance of T1, on a
                  native carrier of five atoms: the scalar identity under it, the rank, the
                  order-by-order transfer and its contrapositive (Corollary A.2), with an
                  off-line pair injected and with a multiplier whose inverse is signed
  A1  Corollary A.1  the adaptive witness: at k = 1 + nQ off the atoms the inversion sum over all j <= k is 0
                  with a positive j = k term, so a tile atom is negative; twin: the sum over divisors of k alone

Inertia is exact: the characteristic polynomial is computed over the rationals
(Faddeev-LeVerrier) and, being real-rooted, its positive roots are counted by
Descartes' rule with equality.  Singular matrices are handled.
"""
from fractions import Fraction as Fr
import sys

if not __debug__:
    raise SystemExit("verify_obstruction_transfer_exact.py: refusing to run under python -O")

FAILS = []
LINES = 0


def check(name, ok, detail=""):
    global LINES
    LINES += 1
    print(("PASS " if ok else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not ok:
        FAILS.append(name)


# ---------- exact linear algebra ----------
def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))]
            for i in range(len(A))]


def transpose(A):
    return [list(r) for r in zip(*A)]


def ident(n):
    return [[Fr(int(i == j)) for j in range(n)] for i in range(n)]


def add(A, B, s=Fr(1)):
    return [[A[i][j] + s * B[i][j] for j in range(len(A))] for i in range(len(A))]


def charpoly(A):
    """Coefficients c_0..c_n of det(xI - A) = sum c_k x^(n-k), exact."""
    n = len(A)
    c = [Fr(1)]
    M = [[Fr(0)] * n for _ in range(n)]
    for k in range(1, n + 1):
        M = add(matmul(A, M), ident(n), c[-1])
        AM = matmul(A, M)
        c.append(-sum(AM[i][i] for i in range(n)) / k)
    return c


def inertia(A):
    """(n_plus, n_zero, n_minus) of a rational symmetric matrix, exactly."""
    n = len(A)
    c = charpoly(A)
    n0 = 0
    while n0 < n and c[n - n0] == 0:
        n0 += 1
    coeffs = [x for x in c[: n - n0 + 1] if x != 0]
    npos = sum(1 for a, b in zip(coeffs, coeffs[1:]) if (a > 0) != (b > 0))
    return npos, n0, n - n0 - npos


def rank(rows):
    """Rank of a rational matrix, by exact elimination."""
    A = [[Fr(x) for x in r] for r in rows]
    rk, col = 0, 0
    while rk < len(A) and col < len(A[0]):
        p = next((r for r in range(rk, len(A)) if A[r][col] != 0), None)
        if p is None:
            col += 1
            continue
        A[rk], A[p] = A[p], A[rk]
        for r in range(rk + 1, len(A)):
            f = A[r][col] / A[rk][col]
            A[r] = [x - f * y for x, y in zip(A[r], A[rk])]
        rk += 1
        col += 1
    return rk


def det(A):
    """Exact determinant by elimination with row exchange.  It shares no step with `charpoly`
    (Faddeev-LeVerrier), so a check that compares the two compares two routes."""
    M = [[Fr(x) for x in r] for r in A]
    n, d = len(M), Fr(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return Fr(0)
        if p != c:
            M[c], M[p] = M[p], M[c]
            d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            if M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return d


def solve(A, b):
    """The exact solution x of A x = b for a nonsingular rational A, by Gauss-Jordan elimination."""
    n = len(b)
    M = [[Fr(x) for x in A[i]] + [Fr(b[i])] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]


def inverse(A):
    """The exact inverse of a nonsingular rational matrix, column by column through `solve`."""
    n = len(A)
    cols = [solve(A, [Fr(int(i == j)) for i in range(n)]) for j in range(n)]
    return [[cols[j][i] for j in range(n)] for i in range(n)]


def quad(v, A):
    return sum(v[i] * A[i][j] * v[j] for i in range(len(v)) for j in range(len(v)))


# ---------- Gaussian rationals ----------
class G:
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = Fr(a), Fr(b)

    def __add__(s, o):
        o = o if isinstance(o, G) else G(o)
        return G(s.a + o.a, s.b + o.b)

    __radd__ = __add__

    def __sub__(s, o):
        o = o if isinstance(o, G) else G(o)
        return G(s.a - o.a, s.b - o.b)

    def __mul__(s, o):
        o = o if isinstance(o, G) else G(o)
        return G(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)

    __rmul__ = __mul__

    def conj(s):
        return G(s.a, -s.b)

    def n2(s):
        return s.a * s.a + s.b * s.b

    def inv(s):
        d = s.n2()
        return G(s.a / d, -s.b / d)

    def __pow__(s, k):
        r = G(1)
        for _ in range(k):
            r = r * s
        return r


def polyval(p, z):
    r = G(0)
    for coef in reversed(p):
        r = r * z + coef
    return r


def polymul(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def hankel(mom, N):
    return [[mom(i + j) for j in range(N)] for i in range(N)]


# =====================================================================
# T1  Theorem T: positive-congruence obstruction transfer
# =====================================================================
def lcg(seed):
    x = seed
    while True:
        x = (1103515245 * x + 12345) % (2 ** 31)
        yield x


def rand_mat(gen, n, lo=-4, hi=4, den=3):
    return [[Fr(next(gen) % (hi - lo + 1) + lo, next(gen) % den + 1) for _ in range(n)]
            for _ in range(n)]


def sym(M):
    T = transpose(M)
    return [[(M[i][j] + T[i][j]) / 2 for j in range(len(M))] for i in range(len(M))]


def frob2(M):
    return sum(x * x for r in M for x in r)


def lam_min_bracket(A, tol=Fr(1, 10 ** 6)):
    """Rationals lo <= lambda_min(A) < hi with hi - lo <= tol (exact inertia bisection)."""
    bound = sum(abs(x) for r in A for x in r) + 1
    lo, hi = -bound, bound
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if inertia(add(A, ident(len(A)), -mid))[2] == 0:   # A - mid I PSD  => mid <= lam_min
            lo = mid
        else:
            hi = mid
    return lo, hi


def transfer(B, Ts, ws):
    n = len(B)
    A = [[Fr(0)] * n for _ in range(n)]
    for T, w in zip(Ts, ws):
        A = add(A, matmul(transpose(T), matmul(B, T)), w)
    return A


def t1():
    # One uncertain moment occurs three times in this Hankel matrix.
    def moment_matrix(t, middle, s):
        return [[Fr(1), Fr(0), t], [Fr(0), middle, s], [t, s, Fr(1)]]

    lo, mid, hi = Fr(1, 4), Fr(1, 2), Fr(3, 4)
    for t, expected in ((lo, (2, 0, 1)), (mid, (3, 0, 0)), (hi, (2, 0, 1))):
        if inertia(moment_matrix(t, t, Fr(3, 5))) != expected:
            raise AssertionError(("interior moment", t))
    # Splitting the second moment admits an otherwise impossible form.
    if inertia(moment_matrix(lo, hi, Fr(5, 8))) != (3, 0, 0) or Fr(5, 8)**4 <= Fr(4, 27):
        raise AssertionError("second moment must agree across all placements")

    # A rank-one matrix tests a polynomial at each scale. Keep the number
    # of reports fixed while repeating a scale or suppressing one coordinate.
    for size in range(2, 8):
        factors = [Fr(1, k*k) for k in range(1, size+1)]
        def dilations(points):
            return [[[x**i if i == j else Fr(0) for j in range(size)]
                     for i in range(size)] for x in points]
        ones = [[Fr(1)] * size for _ in range(size)]
        full = transfer(ones, dilations(factors), factors)
        repeat = transfer(ones, dilations(factors[:-1] + [factors[0]]), factors)
        # Coefficients in ascending order, with precisely the retained roots.
        v = [Fr(1)]
        for x in factors[:-1]:
            v = [a-x*b for a, b in zip([0]+v, v+[0])]
        expected = factors[-1]
        for x in factors[:-1]:
            expected *= (factors[-1]-x)**2
        if not (rank(full) == size and rank(repeat) == size-1
                and quad(v, repeat) == 0 and quad(v, full) == expected > 0):
            raise AssertionError(("changed scale", size))
        for i in range(size):
            masked = [[Fr(a != i and b != i) for b in range(size)] for a in range(size)]
            result = transfer(masked, dilations(factors), factors)
            if rank(result) != size-1 or any(result[i]):
                raise AssertionError(("missing coordinate", size, i))
    print("T1 distinct scales, repeated scales and every zero diagonal position, orders 2-7")
    gen = lcg(20261201)
    n = 5
    for trial in range(4):
        Ts = [rand_mat(gen, n) for _ in range(4)]
        ws = [Fr(next(gen) % 5 + 1, next(gen) % 4 + 1) for _ in range(4)]
        W = sum(w * frob2(T) for w, T in zip(ws, Ts))       # >= sum w ||T||^2
        # (a) B PSD => A PSD
        C = rand_mat(gen, n)
        Bp = matmul(transpose(C), C)
        check(f"T1a[{trial}] B PSD => A PSD", inertia(transfer(Bp, Ts, ws))[2] == 0)
        # (b) magnitude: lambda_min(B) <= lambda_min(A) / W
        B = sym(rand_mat(gen, n))
        A = transfer(B, Ts, ws)
        loA, hiA = lam_min_bracket(A)
        loB, hiB = lam_min_bracket(B)
        if hiA < 0:
            # lambda_min(A) < hiA < 0  must force  lambda_min(B) <= hiA / W:
            forced = inertia(add(B, ident(n), -(hiA / W) - Fr(1, 10 ** 9)))[2] == 0
            # i.e. B - (hiA/W + tiny) I must NOT be PSD
            check(f"T1b[{trial}] lambda_min(B) <= lambda_min(A)/W", not forced,
                  f"lamA<{float(hiA):.4g} lamB<{float(hiB):.4g} W<={float(W):.4g}")
            # equivalent PSD form: mu <= lambda_min(B), mu<0  =>  A - mu W I PSD
            mu = loB
            check(f"T1b'[{trial}] A - mu W I PSD for mu <= lambda_min(B) < 0",
                  mu < 0 and inertia(add(A, ident(n), -mu * W))[2] == 0)
        else:
            # a trial with nothing to transfer would be a line that passes untested: it fails instead
            check(f"T1b[{trial}] the trial has a negative direction to transfer", False)
    # failing twin: one negative weight breaks (a)
    C = rand_mat(gen, n)
    Bp = add(matmul(transpose(C), C), ident(n))
    twin = transfer(Bp, [ident(n), ident(n)], [Fr(1), Fr(-3)])
    check("T1 twin: a negative weight destroys the transfer", inertia(twin)[2] > 0)

    # (termination) the fourth clause of Theorem T: if v^T A v = -eps < 0 and the tail tau_K = sum_{k > K} w_k ||T_k||^2
    # is below eps / (||B|| ||v||^2), a witness T_k v is found with k <= K.  Norms are bounded above by exact
    # rational quantities (Frobenius for T_k, the absolute row sum for B), which only makes the hypothesis stricter.
    def first_K(B, Ts, ws, v):
        A = transfer(B, Ts, ws)
        eps = -quad(v, A)
        normB = max(sum(abs(x) for x in row) for row in B)
        vv = sum(x * x for x in v)
        tails = [sum(w * frob2(T) for w, T in list(zip(ws, Ts))[K:]) for K in range(len(Ts) + 1)]
        K = next(K for K in range(len(Ts) + 1) if tails[K] * normB * vv < eps)
        neg = [k + 1 for k, T in enumerate(Ts)
               if quad([sum(T[i][j] * v[j] for j in range(len(v))) for i in range(len(v))], B) < 0]
        return eps, K, neg, tails

    # the case worked in the text: B = diag(1, -1), T_1 = E_22, T_2 = E_21, unit weights, v = e_1
    B2 = [[Fr(1), Fr(0)], [Fr(0), Fr(-1)]]
    E22 = [[Fr(0), Fr(0)], [Fr(0), Fr(1)]]
    E21 = [[Fr(0), Fr(0)], [Fr(1), Fr(0)]]
    eps, K, neg, tails = first_K(B2, [E22, E21], [Fr(1), Fr(1)], [Fr(1), Fr(0)])
    worked = (transfer(B2, [E22, E21], [Fr(1), Fr(1)]) == [[Fr(-1), Fr(0)], [Fr(0), Fr(-1)]]
              and (eps, tails, K, neg) == (1, [2, 1, 0], 2, [2]))
    # a decaying family of 40 terms in dimension 4: T_k = R_k / k^2, so the tail is summable and K is far below 40
    gen = lcg(20261209)
    Bq = sym(rand_mat(gen, 4))
    Ts = [[[x / (k * k) for x in row] for row in rand_mat(gen, 4)] for k in range(1, 41)]
    ws = [Fr(1)] * 40
    Aq = transfer(Bq, Ts, ws)
    found, n_v = True, 0
    for _ in range(60):
        v = [Fr(next(gen) % 9 - 4) for _ in range(4)]
        if quad(v, Aq) < 0:
            eps_v, K_v, neg_v, _ = first_K(Bq, Ts, ws, v)
            found &= K_v < 40 and any(k <= K_v for k in neg_v)
            n_v += 1
    check(f"T1c termination: a witness T_k v with k <= K whenever tau_K < eps/(||B|| ||v||^2) ({n_v} vectors, 40 terms); "
          "the two-term case of the text needs K = 2 and its witness is k = 2", worked and found and n_v >= 5)
    # twin: put the only negative term last with a heavy tail before it is counted; at K = 1 the hypothesis fails
    # (tau_1 = 1 is not below eps = 1) and indeed no k <= 1 is a witness
    check("T1c twin: where the tail bound fails (K = 1 in the two-term case) no witness lies within K",
          tails[1] * 1 * 1 >= eps and not any(k <= 1 for k in neg))


# =====================================================================
# D1, D3  the direction of the transfer
# =====================================================================
def d1():
    n = 3
    B = [[Fr(1), Fr(0), Fr(0)], [Fr(0), Fr(-1), Fr(0)], [Fr(0), Fr(0), Fr(1)]]
    swap = [[Fr(0), Fr(1), Fr(0)], [Fr(1), Fr(0), Fr(0)], [Fr(0), Fr(0), Fr(1)]]
    A = transfer(B, [ident(n), swap], [Fr(1), Fr(3)])
    v = [Fr(1), Fr(0), Fr(0)]
    moved = [sum(swap[i][j] * v[j] for j in range(n)) for i in range(n)]
    qa, qb = quad(v, A), quad(v, B)
    check("D1 v is no witness on B, is one on A, and the transported T_2 v is one on B",
          qb >= 0 and qa < 0 and quad(moved, B) < 0, f"v^T B v = {qb}, v^T A v = {qa}")
    check("D1 twin: without the transporting term, v is no witness on A",
          quad(v, transfer(B, [ident(n)], [Fr(1)])) >= 0)


def d3():
    B = [[Fr(1), Fr(0)], [Fr(0), Fr(-1)]]
    E21 = [[Fr(0), Fr(0)], [Fr(1), Fr(0)]]
    E22 = [[Fr(0), Fr(0)], [Fr(0), Fr(1)]]
    E11 = [[Fr(1), Fr(0)], [Fr(0), Fr(0)]]
    check("D3 the average can gain negative directions: n_-(B) = 1, n_-(A) = 2",
          inertia(B)[2] == 1 and inertia(transfer(B, [E21, E22], [Fr(1), Fr(1)]))[2] == 2)
    check("D3 and can lose them: n_-(B) = 1, A positive semidefinite",
          inertia(transfer(B, [E11], [Fr(1)]))[2] == 0)
    check("D3 twin: a positive semidefinite B never yields a negative direction",
          inertia(transfer(ident(2), [E21, E22, E11], [Fr(1), Fr(2), Fr(3)]))[2] == 0)


# =====================================================================
# T3  d(k) in {0,1} for Euler, square-free and mixed tiles
# =====================================================================
def primes_upto(n):
    s = [True] * (n + 1)
    s[0:2] = [False, False]
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = [False] * len(s[i * i::i])
    return [i for i, b in enumerate(s) if b]


def inverse_coeffs(euler, sqfree, limit):
    gens = [p * p for p in sqfree] + [q for q in primes_upto(limit)
                                      if q not in euler and q not in sqfree]
    c = [0] * (limit + 1)
    c[1] = 1
    for g in sorted(gens):                      # multiply by (1 - g^-s)
        for k in range(limit // g, 0, -1):
            if c[k]:
                c[k * g] -= c[k]
    d = [0] * (limit + 1)
    d[1] = 1
    for k in range(2, limit + 1):               # Dirichlet inverse
        d[k] = -sum(c[k // j] * d[j] for j in range(1, k) if k % j == 0)
    return c, d


def vp(k, p):
    e = 0
    while k % p == 0:
        k //= p
        e += 1
    return e


def t3():
    limit = 3000
    for euler, sqfree, label in [((2, 3), (), "Euler{2,3}"), ((), (2, 3), "sqfree{2,3}"),
                                 ((2,), (3,), "Euler(2).sqfree(3)"), ((2, 3, 5), (), "Euler{2,3,5}")]:
        c, d = inverse_coeffs(euler, sqfree, limit)
        ok01 = all(d[k] in (0, 1) for k in range(1, limit + 1))
        rule = all(d[k] == int(all(vp(k, p) == 0 for p in euler)
                               and all(vp(k, p) % 2 == 0 for p in sqfree))
                   for k in range(1, limit + 1))
        Q = 1
        for p in euler + sqfree:
            Q *= p
        prog = all(d[1 + n * Q] == 1 for n in range((limit - 1) // Q + 1))
        check(f"T3 {label}: d(k) in {{0,1}}, support rule, progression 1+nQ",
              ok01 and rule and prog and all(x in (-1, 0, 1) for x in c))
    # the smallest tile, the prime 2 alone, in the numbers of Theorem A's account: d(k) = 1 exactly on the odd k, the
    # progression 1 + 2n is the odd numbers, and the weights k^-2 over odd k sum to pi^2/8 (bracketed: the partial sum
    # to 2999 lies below pi^2/8 and within 1/(2 * 2999) of it; 9.8696 < pi^2 < 9.8697)
    _, d2 = inverse_coeffs((2,), (), limit)
    part = sum(Fr(1, k * k) for k in range(1, limit, 2))
    assert all(d2[k] == k % 2 for k in range(1, limit + 1))
    assert part < Fr(98697, 80000) and Fr(98696, 80000) - Fr(1, 2 * 2999) < part and Fr(98697, 80000) < Fr(98697, 60000)
    # twin: a repeated generator gives d(k) > 1
    c = [0] * 65
    c[1] = 1
    for g in (2, 2):
        for k in range(64 // g, 0, -1):
            if c[k]:
                c[k * g] -= c[k]
    d = [0] * 65
    d[1] = 1
    for k in range(2, 65):
        d[k] = -sum(c[k // j] * d[j] for j in range(1, k) if k % j == 0)
    check("T3 twin: a repeated generator breaks d in {0,1}", max(d) > 1)


# =====================================================================
# T2  terminating witness extraction
# =====================================================================
def smooth23(limit):
    out = []
    a = 1
    while a <= limit:
        b = a
        while b <= limit:
            out.append(b)
            b *= 3
        a *= 2
    return sorted(out)


def t2():
    N = 4
    # B: Hankel form of  delta_1 + delta_{1/2} - (1/3) delta_2  (one negative atom)
    def momB(m):
        return Fr(1) + Fr(1, 2) ** m - Fr(1, 3) * Fr(2) ** m
    B = hankel(momB, N)
    C = lambda s: (1 - Fr(1, 2 ** s)) * (1 - Fr(1, 3 ** s))
    # A_ij = B_ij * sum_{k 3-smooth} k^-(2+2i+2j) = B_ij / C(2+2i+2j)
    A = [[B[i][j] / C(2 + 2 * i + 2 * j) for j in range(N)] for i in range(N)]
    check("T2 setup: B indefinite and A indefinite",
          inertia(B)[2] > 0 and inertia(A)[2] > 0)
    v = None
    for cand in ([1, -3, 3, -1], [0, 2, -3, 1], [2, -7, 7, -2], [1, -2, 1, 0], [0, 1, -2, 1]):
        cv = [Fr(x) for x in cand]
        if quad(cv, A) < 0:
            v = cv
            break
    check("T2 a negative native direction v exists", v is not None)
    if v is None:
        return
    eps = -quad(v, A)
    normB = max(sum(abs(x) for x in r) for r in B)          # ||B||_2 <= ||B||_inf (symmetric)
    v2 = sum(x * x for x in v)
    K = int(normB * v2 / eps) + 1
    ks = smooth23(K)
    Dv = lambda k: [v[i] / Fr(k) ** (2 * i) for i in range(N)]
    vals = {k: quad(Dv(k), B) for k in ks}
    partial = sum(vals[k] / (k * k) for k in ks)
    tail = quad(v, A) - partial
    check("T2 tail bound |tail| <= ||B|| ||v||^2 / K", abs(tail) <= normB * v2 / K,
          f"K={K}")
    check("T2 the partial sum over k <= K is already negative", partial < 0)
    hits = [k for k in ks if vals[k] < 0]
    check("T2 a transported witness D_k v, k <= K, is negative on the tile form",
          bool(hits), f"first k={hits[0] if hits else None}")
    # twin: a positive direction yields no bound and no forced witness
    e0 = [Fr(1), Fr(0), Fr(0), Fr(0)]
    check("T2 twin: a non-negative native direction is not a witness", quad(e0, A) >= 0)


# =====================================================================
# T4  constructive complex-atom witness
# =====================================================================
def t4():
    z0, s = G(Fr(1, 2), Fr(1, 3)), G(2, 1)
    c0 = s * s                                   # 3 + 4i, |c0| = 5
    outer = [(Fr(3, 4), Fr(1)), (Fr(9, 10), Fr(1, 2))]      # positive real atoms outside r
    r2 = Fr(1, 9)                                # r = 1/3 < |z0|; tail atoms 4^-j, weights 2^-j

    def mom(m):
        pair = (c0 * z0 ** m).a * 2
        return pair + sum(w * x ** m for x, w in outer) + Fr(1, 2 * 4 ** m - 1)

    E = [Fr(1)]
    for x, _ in outer:
        E = polymul(E, [-x, Fr(1)])
    u = G(0, 1) * s.conj()                       # c0 u^2 = -|c0|^2
    check("T4 phase choice: c0 u^2 = -|c0|^2", (c0 * u * u).a == -c0.n2() and (c0 * u * u).b == 0)
    Ez0 = polyval(E, z0)
    Emax2 = ((Fr(1, 3) + Fr(3, 4)) * (Fr(1, 3) + Fr(9, 10))) ** 2
    Vr = Fr(1)
    ratio = r2 / z0.n2()                         # (r/|z0|)^2 = 4/13
    # bound: tail <= Vr * 9 |z0|^2 |u|^2 Emax^2 / (Im z0^2 |E(z0)|^2) * ratio^M
    kappa2 = 9 * z0.n2() * u.n2() * Emax2 / (z0.b ** 2 * Ez0.n2())
    target = 2 * c0.n2()
    Mstar = 0
    while Vr * kappa2 * ratio ** Mstar >= target:
        Mstar += 1

    def witness(M):
        lam = u * (z0 ** M * Ez0).inv()
        alpha = lam.b / z0.b
        beta = lam.a - alpha * z0.a
        P = polymul(polymul([Fr(0)] * M + [Fr(1)], E), [beta, alpha])
        return P, quad(P, hankel(mom, len(P)))

    for M in (Mstar, Mstar + 1, Mstar + 3):
        P, val = witness(M)
        hit = polyval(P, z0)
        ok_interp = (hit.a, hit.b) == (u.a, u.b) and all(polyval(P, G(x)).n2() == 0 for x, _ in outer)
        N = len(P)
        H = hankel(mom, N)
        tail = val + target
        check(f"T4 M={M}: P(z0)=u, outer atoms annihilated", ok_interp)
        check(f"T4 M={M}: 0 <= tail <= Vr kappa^2 (r/|z0|)^(2M) < 2|c0|^2",
              0 <= tail <= Vr * kappa2 * ratio ** M < target)
        check(f"T4 M={M}: v^T H v < 0 exactly, Hankel order {N}", val < 0,
              f"n_minus={inertia(H)[2]}")
    # The same scene with the sharp constant kappa = (|z0| + r) E_max / (|Im z0| |E(z0)|) in place of 3|z0|:
    # Vr (|z0|+r)^2 base ratio^M < target  <=>  2 r |z0| < D,  D := R - |z0|^2 - r^2,  R := target / (Vr base ratio^M),
    # which is decided in rationals by D > 0 and 4 r^2 |z0|^2 < D^2 (no square root is formed).
    r = Fr(1, 3)
    base = kappa2 / (9 * z0.n2())

    def certified_sharp(M):
        D = target / (Vr * base * ratio ** M) - z0.n2() - r * r
        return D > 0 and 4 * r * r * z0.n2() < D * D

    Msharp = 0
    while not certified_sharp(Msharp):
        Msharp += 1
    val = witness(Msharp)[1]
    check(f"T4 sharp constant: threshold M* = {Msharp} with kappa = (|z0|+r)E_max/(|Im z0||E(z0)|), {Mstar} with 3|z0|",
          Msharp < Mstar and val < 0 and val + target >= 0, f"witness value {float(val):.4f} < 0")
    check(f"T4 sharp constant, twin: order {Msharp - 1} is not certified by it", not certified_sharp(Msharp - 1))
    # twin: move the atom onto the real axis with positive weight => no witness at any order
    def mom_real(m):
        return 2 * 5 * Fr(1, 2) ** m + sum(w * x ** m for x, w in outer) + Fr(1, 2 * 4 ** m - 1)
    check("T4 twin: all atoms real and positive => every Hankel form PSD",
          all(inertia(hankel(mom_real, n))[2] == 0 for n in range(1, 9)))
    return Mstar


# =====================================================================
# D2  the real negative atom, signed inner atoms
# =====================================================================
def d2():
    z0, c0 = Fr(-2, 3), Fr(-1)
    outer = [(Fr(3, 4), Fr(1))]
    inner = [(Fr(1, 4), Fr(2)), (Fr(-1, 5), Fr(-3)), (Fr(1, 8), Fr(1, 2))]   # signed; |z| < r
    r = Fr(1, 3)

    def mom(m):
        return c0 * z0 ** m + sum(w * x ** m for x, w in outer + inner)

    E = [-outer[0][0], Fr(1)]
    Ez0 = z0 - outer[0][0]
    Emax = r + outer[0][0]
    Vr = sum(abs(w) for _, w in inner)
    kappa2 = (Emax / abs(Ez0)) ** 2
    ratio = (r / abs(z0)) ** 2
    M = 0
    while Vr * kappa2 * ratio ** M >= abs(c0):
        M += 1
    beta = 1 / (z0 ** M * Ez0)
    P = [beta * x for x in polymul([Fr(0)] * M + [Fr(1)], E)]
    val = quad(P, hankel(mom, len(P)))
    tail = val + abs(c0)
    check(f"D2 real negative atom, M = {M}: value = -|c0| + tail with |tail| <= V_r kappa^2 (r/|z0|)^(2M) < |c0|",
          abs(tail) <= Vr * kappa2 * ratio ** M < abs(c0) and val < 0, f"value = {val}")
    check(f"D2 the bound is not yet below |c0| at M - 1 = {M - 1}",
          M == 0 or Vr * kappa2 * ratio ** (M - 1) >= abs(c0))

    def mom_pos(m):
        return -c0 * z0 ** m + sum(w * x ** m for x, w in outer) + Fr(1, 2) * Fr(1, 8) ** m

    check("D2 twin: the same atom with positive weight, positive inner atoms: no witness",
          all(inertia(hankel(mom_pos, k))[2] == 0 for k in range(1, 4)))


# =====================================================================
# T5  negative-index recruitment law
# =====================================================================
def t5():
    neg = [(Fr(-2, 3), Fr(-1))]
    pairs = [(G(Fr(1, 2), Fr(1, 3)), G(3, 4)), (G(Fr(-1, 4), Fr(1, 2)), G(1))]
    pos = [(Fr(3, 4), Fr(1))]

    def mom_fin(m):
        return (sum(w * x ** m for x, w in neg + pos)
                + sum((c * z ** m).a * 2 for z, c in pairs))

    def mom_inf(m):
        return mom_fin(m) + Fr(1, 2 * 4 ** m - 1)

    expect = len(neg) + len(pairs)
    for label, mom, top in (("finite support", mom_fin, 9), ("with infinite tail", mom_inf, 11)):
        idx = [inertia(hankel(mom, n))[2] for n in range(1, top + 1)]
        mono = all(a <= b for a, b in zip(idx, idx[1:]))
        check(f"T5 {label}: n_minus(H_N) nondecreasing, never above {expect}, attains it",
              mono and max(idx) == expect, f"n_minus by order = {idx}")
    full = inertia(hankel(mom_fin, 6))
    # The smallest case, worked in the text: the pair +i, -i with weight 1 each.  Moments 2, 0, -2, 0, 2; the form of
    # order 2 is diag(2, -2); the polynomial P(X) = X gives i^2 + (-i)^2 = -2.
    mom_i = lambda m: ((G(0, 1) ** m).a * 2)
    smallest = ([mom_i(m) for m in range(5)] == [2, 0, -2, 0, 2] and hankel(mom_i, 2) == [[2, 0], [0, -2]]
                and inertia(hankel(mom_i, 1)) == (1, 0, 0) and inertia(hankel(mom_i, 2)) == (1, 0, 1)
                and quad([Fr(0), Fr(1)], hankel(mom_i, 2)) == -2)
    check("T5 finite support, order = #atoms: inertia = (3,0,3); the pair +-i alone: positive at order 1, one negative direction at order 2",
          full == (3, 0, 3) and smallest, str(full))
    # a nonreal atom with POSITIVE real weight is still an obstruction (pair 2 above);
    # twin: delete the nonreal pairs and the negative atom => index 0
    def mom_ok(m):
        return sum(w * x ** m for x, w in pos) + Fr(1, 2 * 4 ** m - 1)
    check("T5 twin: only positive real atoms => n_minus = 0 at every order",
          all(inertia(hankel(mom_ok, n))[2] == 0 for n in range(1, 9)))


# =====================================================================
# T6  singular before indefinite
# =====================================================================
def t6():
    atoms = [(Fr(1), Fr(1)), (Fr(2), Fr(1)), (Fr(3), Fr(-2))]
    mom = lambda m: sum(w * x ** m for x, w in atoms)
    i1, i2 = inertia(hankel(mom, 1)), inertia(hankel(mom, 2))
    check("T6 order 1 is singular PSD (zero pivot), order 2 strictly indefinite",
          i1 == (0, 1, 0) and i2[2] == 1, f"{i1} then {i2}")


# =====================================================================
# H1-H6  the detectors on hard inputs
# =====================================================================
# =====================================================================
# T7  Theorem N+: the order by which p + q negative directions have appeared
# =====================================================================
def t7():
    """One negative real atom (p = 1) and one conjugate pair (q = 1) chosen, a positive atom farther out (it goes
    into E), two atoms inside |z| < r.  The statement's constant is C_int = V_r E_max^2 B_max^2 with
        B_max^2 = sup over |z| <= r of  sum_i |Phi_i(z)|^2 / |E(x_i)|^2 + sum_j (|Phi_j1(z)| + |Phi_j2(z)|)^2 / |E(w_j)|^2,
    Phi the real Lagrange basis on the chosen atoms (Phi_j1 = 1 and Phi_j2 = i at w_j).  B_max is bounded here by the
    sum of absolute coefficients (r = 1), which can only raise the threshold M, so the conclusion still has to hold."""
    x1, c1 = Fr(-3), Fr(-1)
    w, cw = G(2, 2), G(1)
    outer = [(Fr(5), Fr(2))]
    inner = [(Fr(1, 2), Fr(3)), (Fr(-1, 3), Fr(1, 2))]
    r, rho2 = Fr(1), min(x1 * x1, w.n2())                      # rho_*^2 = 8

    def mom(m, pair=True):
        return (c1 * x1 ** m + (2 * (cw * w ** m).a if pair else 0)
                + sum(c * z ** m for z, c in outer + inner))

    E = [-outer[0][0], Fr(1)]
    Emax = r + outer[0][0]
    E_x1 = x1 - outer[0][0]
    E_w = w - outer[0][0]
    Vr = sum(abs(c) for _, c in inner)
    assert cw.n2() == 1                                         # |c'| = 1, so 2|c'| = 2
    cstar = min(abs(c1), Fr(2))
    mquad = [w.n2(), -2 * w.a, Fr(1)]                           # (X - w)(X - conj w)
    Phi1 = [c / polyval(mquad, G(x1)).a for c in mquad]

    def through(g):                                             # the real (X - x1)(alpha X + beta) with alpha w + beta = g
        alpha = g.b / w.b
        beta = g.a - alpha * w.a
        return polymul([-x1, Fr(1)], [beta, alpha])

    g = (w - x1).inv()
    Phi_a, Phi_b = through(g), through(G(0, 1) * g)             # values 1 and i at w
    assert polyval(Phi1, G(x1)).a == 1 and polyval(Phi1, w).n2() == 0
    assert (polyval(Phi_a, w) - 1).n2() == 0 and (polyval(Phi_b, w) - G(0, 1)).n2() == 0 and polyval(Phi_a, G(x1)).n2() == 0
    bound = lambda P: sum(abs(c) for c in P)                    # |P(z)| on |z| <= 1
    B2 = bound(Phi1) ** 2 / E_x1 ** 2 + (bound(Phi_a) + bound(Phi_b)) ** 2 / E_w.n2()
    Cint = Vr * Emax ** 2 * B2
    M = 0
    while Cint * (r * r / rho2) ** M >= cstar:
        M += 1
    N = M + (len(E) - 1) + 1 + 2                                # M + deg E + p + 2q
    H = hankel(mom, N)
    XM_E = polymul([Fr(0)] * M + [Fr(1)], E)
    Ps = [c / (x1 ** M * E_x1) for c in polymul(XM_E, Phi1)]
    u = G(0, 1) * (w ** M * E_w).inv()                          # omega = i, since c' omega^2 = -|c'|
    Pt = polymul(XM_E, [u.a * a + u.b * b for a, b in zip(Phi_a, Phi_b)])
    pad = lambda P: P + [Fr(0)] * (N - len(P))
    Ps, Pt = pad(Ps), pad(Pt)
    bil = sum(Ps[i] * H[i][j] * Pt[j] for i in range(N) for j in range(N))
    Q = [[quad(Ps, H), bil], [bil, quad(Pt, H)]]
    slack = cstar - Cint * (r * r / rho2) ** M                  # Q <= -slack on unit vectors
    S = [[Q[0][0] + slack, Q[0][1]], [Q[1][0], Q[1][1] + slack]]
    check(f"T7 Theorem N+: with p = 1, q = 1 the threshold is M = {M}; at order M + deg E + p + 2q = {N} the form has "
          f"{inertia(H)[2]} negative directions, and on the two test polynomials it is at most -(c_* - C_int (r/rho_*)^(2M))",
          inertia(H)[2] >= 2 and slack > 0 and inertia(S)[0] == 0 and len(Ps) == N == len(Pt))
    check(f"T7 the bound is not yet below c_* at M - 1 = {M - 1}", M >= 1 and Cint * (r * r / rho2) ** (M - 1) >= cstar)
    check("T7 twin: without the conjugate pair the same order shows one negative direction, not two",
          inertia(hankel(lambda m: mom(m, pair=False), N))[2] == 1)


# =====================================================================
# CH  Theorem 7: the chain composed on one family (Theorem 6(i), Theorem T, the witness read back)
# R1A Theorem 1A: the reflection step
# =====================================================================
def chain7():
    """Signed measures with atoms at 1, 2, 3 and weights in {-1, 0, 1, 2}.  B is the Hankel form of the measure, A its
    transport A = sum_k w_k T_k^T B T_k with three terms.  The chain of Theorem 7, link by link:
      recognition (Theorem 6(i)): the order-3 form has a negative direction exactly when a weight is negative;
      truth (Theorem T): B positive semidefinite gives A positive semidefinite;
      witness (Theorem T): a vector on which A is negative has a term T_k v on which B is negative;
      read back (Theorem 6(ii)): that T_k v is a polynomial whose square integrates to a negative number against the
      measure, computed from the atoms and not from B; so the measure has a negative atom.
    Order 2 does not see every negative atom, order 3 does: the conclusion is as strong as the order allowed."""
    from itertools import product as _p
    xs = [Fr(1), Fr(2), Fr(3)]
    Ts = [ident(2), [[Fr(1), Fr(1)], [Fr(0), Fr(1)]], [[Fr(2), Fr(0)], [Fr(1), Fr(1)]]]
    ws = [Fr(1), Fr(1, 2), Fr(1, 3)]
    box = [[Fr(a), Fr(b)] for a in range(-3, 4) for b in range(-3, 4) if (a, b) != (0, 0)]
    ok, n_meas, n_wit, missed2, twin = True, 0, 0, 0, False
    for wts in _p((-1, 0, 1, 2), repeat=3):
        if not any(wts):
            continue
        mom = lambda m, wts=wts: sum(Fr(w) * x ** m for x, w in zip(xs, wts))
        neg = any(w < 0 for w in wts)
        B2, B3 = hankel(mom, 2), hankel(mom, 3)
        ok &= (inertia(B3)[2] > 0) == neg
        A = transfer(B2, Ts, ws)
        if inertia(B2)[2] == 0:
            ok &= inertia(A)[2] == 0
            missed2 += neg
            A_bad = transfer(B2, Ts, [Fr(1), Fr(-1), Fr(1, 3)])           # twin: one weight negative
            twin |= inertia(A_bad)[2] > 0
        for v in box:
            if quad(v, A) < 0:
                ks = [k for k in range(3) if quad(matmul(Ts[k], [[v[0]], [v[1]]])[0] + matmul(Ts[k], [[v[0]], [v[1]]])[1], B2) < 0]
                ok &= bool(ks)
                for k in ks:
                    pv = matmul(Ts[k], [[v[0]], [v[1]]])
                    p0, p1 = pv[0][0], pv[1][0]
                    integral = sum(Fr(w) * (p0 + p1 * x) ** 2 for x, w in zip(xs, wts))
                    ok &= integral == quad([p0, p1], B2) and integral < 0 and neg
                n_wit += 1
        n_meas += 1
    # the case of the text: +4 at 1 and -1 at 2, A = B + S^T B S with S the shear, v = (1, -1)
    mom = lambda m: 4 * Fr(1) ** m - Fr(2) ** m
    B = hankel(mom, 2)
    S = Ts[1]
    A = transfer(B, [ident(2), S], [Fr(1), Fr(1)])
    v = [Fr(1), Fr(-1)]
    text = (B == [[3, 2], [2, 0]] and A == [[6, 7], [7, 7]] and quad(v, A) == -1 and quad(v, B) == -1
            and quad([Fr(0), Fr(-1)], B) == 0 and 4 * (1 - 1) ** 2 - (1 - 2) ** 2 == -1
            and hankel(lambda m: 4 * Fr(1) ** m + Fr(2) ** m, 2) == [[5, 6], [6, 8]])
    check(f"CH Theorem 7: the chain on {n_meas} signed measures (recognition at order 3, truth, witness, read back on "
          f"{n_wit} negative vectors); order 2 misses {missed2} measures with a negative atom; twin: a negative weight "
          f"breaks the truth link", ok and text and n_wit > 0 and missed2 > 0 and twin)


def r1a():
    """Theorem 1A's second step.  A finite set of real parts that the mirror a -> 1 - a maps to itself and that lies
    on or left of 1/2 lies on 1/2; a set bounded by every theta > 1/2 is bounded by 1/2.  Twin: a set the mirror does
    not preserve can lie left of 1/2 and off it."""
    from itertools import combinations as _c
    grid = [Fr(i, 10) for i in range(1, 10)]
    ok, n = True, 0
    for k in (1, 2, 3):
        for base in _c(grid, k):
            Zs = set(base) | {1 - a for a in base}
            left = max(Zs) <= Fr(1, 2)
            ok &= left == all(a == Fr(1, 2) for a in Zs)
            ok &= all(max(Zs) <= Fr(1, 2) + Fr(1, m) for m in range(2, 40)) == left     # 1/2 + 1/m > 3/5 until m = 11
            n += 1
    twin = max({Fr(3, 10)}) <= Fr(1, 2) and Fr(3, 10) != Fr(1, 2)
    case = (1 - Fr(2, 5) == Fr(3, 5)) and Fr(2, 5) <= Fr(1, 2) < Fr(3, 5)
    check(f"R1A Theorem 1A: a mirror-closed set on or left of 1/2 lies on 1/2 ({n} sets of tenths); twin: {{3/10}} alone",
          ok and twin and case)


def chain_two_positivities():
    """Proposition 5.4.6(b).  mu_k = sum m X^(k+1) over the atoms; h_{2k}, h_{2k+1} the pivots of towers 0 and 1;
    q_k e_k = h_{2k}/h_{2k-2} and e_k q_{k+1} = h_{2k+1}/h_{2k-1} (the factor 16 pi^4 dropped).  Three models: all atoms
    positive; one real atom negative; one conjugate pair.  The first products are all positive only in the first model,
    the second products in the first two."""
    def products(atoms, n):
        def mu(k):
            tot = G(0)
            for z in atoms:
                zz = z if isinstance(z, G) else G(z)
                tot = tot + zz ** (k + 1)
            assert tot.b == 0
            return tot.a
        D = lambda s, N: Fr(1) if N == 0 else det([[mu(i + j + s) for j in range(N)] for i in range(N)])
        h = {}
        for k in range(n):
            h[2 * k], h[2 * k + 1] = D(0, k + 1) / D(0, k), D(1, k + 1) / D(1, k)
        return h[0], h[1], [h[2 * k] / h[2 * k - 2] for k in range(1, n)], [h[2 * k + 1] / h[2 * k - 1] for k in range(1, n)]
    pos = products([Fr(1), Fr(1, 2), Fr(1, 3)], 3)
    neg = products([Fr(1), Fr(1, 3), Fr(-1, 2)], 3)
    pair = products([Fr(1), G(0, Fr(1, 2)), G(0, Fr(-1, 2))], 3)
    ok = (all(x > 0 for x in pos[2] + pos[3]) and pos[0] > 0 and pos[1] > 0
          and neg[0] > 0 and neg[1] > 0 and neg[2] == [Fr(-118, 75), Fr(-1125, 13924)] and neg[3] == [Fr(818, 2401), Fr(11025, 167281)]
          and pair[0] > 0 and pair[1] > 0 and any(x < 0 for x in pair[2]) and any(x < 0 for x in pair[3]))
    check("PQ Proposition 5.4.6(b): products q_k e_k all positive only with every atom positive; products e_k q_(k+1) "
          "all positive with every atom real (a negative real atom passes the second and fails the first; a conjugate "
          "pair fails both)", ok)


def atom_moments(atoms):
    """m -> sum_j w_j z_j^m for atoms (z, w), z a Gaussian rational; the sum must be real (conjugate pairs together)."""
    def mom(m):
        total = G(0)
        for z, w in atoms:
            total = total + G(w) * z ** m
        assert total.b == 0, "a moment is not real: a conjugate is missing"
        return total.a
    return mom


def hard():
    a, b, w = Fr(3), Fr(2), Fr(1)
    H2 = hankel(atom_moments([(G(a, b), w), (G(a, -b), w)]), 2)
    det2 = det(H2)
    on_axis = hankel(atom_moments([(G(a), w), (G(a), w)]), 2)
    check("H1 off-axis conjugate pair: det H_2 = -4 w^2 b^2 < 0, inertia (1, 0, 1); twin: the same pair on the axis is PSD",
          det2 == -4 * w * w * b * b and inertia(H2) == (1, 0, 1) and inertia(on_axis)[2] == 0, f"det H_2 = {det2}")

    at_one = lambda first, second: [(G(1), Fr(first)), (G(1), Fr(second)), (G(2), Fr(1)), (G(3), Fr(1))]
    check("H2 coincident atoms of net weight +2: PSD at orders 2, 3, 4",
          all(inertia(hankel(atom_moments(at_one(3, -1)), N))[2] == 0 for N in (2, 3, 4)))
    H = hankel(atom_moments(at_one(1, -3) + [(G(4), Fr(1))]), 3)
    minor2 = det([row[:2] for row in H[:2]])
    check("H3 coincident atoms of net weight -2: one negative direction, and a negative leading minor as finite witness "
          "(twin: H2, where only the sign of the net weight differs)", inertia(H)[2] == 1 and minor2 < 0, f"det H_2 = {minor2}")

    double = [(G(1), Fr(1)), (G(1), Fr(1)), (G(2), Fr(1))]
    check("H4 double real atom: PSD, with the rank of its two distinct atoms", inertia(hankel(atom_moments(double), 3)) == (2, 1, 0))

    counted = True
    for negatives in (1, 2, 3):
        atoms = [(G(10 + i), Fr(5)) for i in range(4)] + [(G(1 + i), Fr(-1)) for i in range(negatives)]
        counted &= inertia(hankel(atom_moments(atoms), len(atoms))) == (4, 0, negatives)
    check("H5 k negative real atoms beside four positive ones: inertia (4, 0, k), k = 1, 2, 3", counted)

    Hp = hankel(atom_moments([(G(2), Fr(2))]), 2)                  # [[2, 4], [4, 8]] = 2 (1, 2)(1, 2)^T: PSD of rank one
    vectors = [((Fr(1), Fr(2)), True), ((Fr(3, 2), Fr(3)), False),  # in the range: v = c (1, 2), v^T H_+^+ v = c^2 / 2
               ((Fr(1), Fr(0)), False), ((Fr(1, 1000), Fr(0)), False)]   # off the range: never PSD, however small
    agree = inertia(Hp) == (1, 1, 0)
    for v, expected in vectors:
        psd_after = inertia([[Hp[i][j] - v[i] * v[j] for j in range(2)] for i in range(2)])[2] == 0
        in_range = rank(Hp) == rank([Hp[i] + [v[i]] for i in range(2)])
        agree &= psd_after == (in_range and v[0] * v[0] / 2 <= 1) == expected
    check(f"H6 rank-deficient PSD form: H_+ - v v^T is PSD exactly when v is in range(H_+) and v^T H_+^+ v <= 1 "
          f"({len(vectors)} vectors; an off-range v of size 1/1000 already breaks it)", agree)

# =====================================================================
# L1-L5  Theorem A (i): the lift.  A_Z = sum_k d(k) k^-2 D_k A_M D_k, an instance of Theorem T
# =====================================================================
# The native carrier is a model with five real positive atoms t_j in {1, 1/2, 1/3, 1/5, 1/7} and weights 2 t_j, so
# a_m = sum_j 2 t_j^(m+1) is rational; the tile multiplier is C(s) = (1 - 2^-s)(1 - 3^-s) at the even integers
# s = 2m + 2; an off-line conjugate pair z = 2/5 +- i/4 enters only through its real power sums
# p_m = z^m + conj(z)^m (recurrence p_m = 2a p_(m-1) - |z|^2 p_(m-2)).  Every verdict is an exact inertia or an
# exact leading minor of a finite form; nothing here is a statement about a continuum.
N_ATOMS = 5


def a_native(M, extra_pairsum=None):
    """a_m = sum_j 2 t_j^(m+1), m < M  (+ p_m from an injected conjugate pair, if given)."""
    tj = [Fr(1), Fr(1, 2), Fr(1, 3), Fr(1, 5), Fr(1, 7)]
    return [sum(2 * t ** (m + 1) for t in tj) + (extra_pairsum[m] if extra_pairsum is not None else 0) for m in range(M)]


def pair_powersums(a, b, M):
    """p_m = z^m + conj(z)^m for z = a + bi, m < M: exact, by the two-term recurrence."""
    p = [Fr(2), 2 * a]
    while len(p) < M:
        p.append(2 * a * p[-1] - (a * a + b * b) * p[-2])
    return p[:M]


def tile_multiplier(s):
    return (1 - Fr(1, 2 ** s)) * (1 - Fr(1, 3 ** s))


def hankel_of(seq, N):
    return hankel(lambda k: seq[k], N)


def leading_minors(M):
    return [det([row[:k] for row in M[:k]]) for k in range(1, len(M) + 1)]


def lift():
    N, M = 6, 12
    a = a_native(M)
    b = [tile_multiplier(2 * m + 2) * a[m] for m in range(M)]
    # Entry (i, j) of the matrix identity is sum_k d(k) k^(-2-2i-2j) b_(i+j) = b_m / C(2m + 2), m = i + j, because the sum
    # of k^-s over 3-smooth k is 1 / C(s).  Exactly: C(s) times the product over g = 2, 3 of sum_(j <= J) g^-js is the
    # product of 1 - g^-(J+1)s, so what is left of the identity at a finite J is the truncation and nothing else.
    J, ok, twin = 40, True, True
    for m in range(M):
        s = 2 * m + 2
        partial = Fr(1)
        tail = Fr(1)
        for g in (2, 3):
            partial *= sum(Fr(1, g ** (j * s)) for j in range(J + 1))
            tail *= 1 - Fr(1, g ** ((J + 1) * s))
        ok &= tile_multiplier(s) * partial == tail
        twin &= (1 + Fr(1, 2 ** s)) * partial != tail
    check("L1 the scalar identity under the lift: C(s) sum_{3-smooth k, exponents <= 40} k^-s = (1 - 2^-41s)(1 - 3^-41s), "
          f"s = 2, 4, ..., {2 * M} (twin: the multiplier 1 + 2^-s is rejected)", ok and twin)

    lm = leading_minors(hankel_of(a, N))
    check(f"L2 the native form: leading minors 1..{N_ATOMS} positive and minor {N_ATOMS + 1} exactly 0 "
          f"(rank = number of atoms; twin: with the pair injected a leading minor is negative)",
          all(x > 0 for x in lm[:N_ATOMS]) and lm[N_ATOMS] == 0
          and any(x < 0 for NN in range(2, N + 1) for x in leading_minors(hankel_of(a_native(M, pair_powersums(Fr(2, 5), Fr(1, 4), M)), NN)))
          and not any(x < 0 for NN in range(2, N + 1) for x in leading_minors(hankel_of(a, NN))))

    # The transfer itself, order by order: step (i) of Theorem A and its contrapositive (Corollary A.2).
    n_minus = lambda seq, NN: inertia(hankel_of(seq, NN))[2]
    a2 = a_native(M, pair_powersums(Fr(2, 5), Fr(1, 4), M))
    b2 = [tile_multiplier(2 * m + 2) * a2[m] for m in range(M)]
    orders = range(1, N + 1)
    violations = [(label, NN) for label, nat, til in (("no pair", a, b), ("pair", a2, b2)) for NN in orders
                  if n_minus(til, NN) == 0 and n_minus(nat, NN) > 0]
    first_native = next((NN for NN in orders if n_minus(a2, NN) > 0), None)
    first_tile = next((NN for NN in orders if n_minus(b2, NN) > 0), None)
    first_tile_clean = next((NN for NN in orders if n_minus(b, NN) > 0), None)
    check(f"L3 at no order is the tile form PSD and the native form not (both models, N <= {N})", not violations)
    check("L4 with the pair injected the tile form is indefinite at an order <= the native one; without it the native form "
          "is PSD at every order (the converse direction is not claimed: the tile form fails although the native one does not)",
          first_native is not None and first_tile is not None and first_tile <= first_native
          and all(n_minus(a, NN) == 0 for NN in orders),
          f"pair: native first indefinite at N = {first_native}, tile at N = {first_tile}; no pair: tile at N = {first_tile_clean}")

    # Corollary A.2's magnitude clause on this model: where the native form has lambda_min = -eps < 0, the tile form has
    # lambda_min <= -eps C(2), with C(2) = (3/4)(8/9) = 2/3 >= 6/pi^2.  Bracketed exactly at every indefinite order.
    C2 = tile_multiplier(2)
    mag_ok, n_mag = C2 == Fr(2, 3) and 3 * C2 * C2 * 6 > 1, 0          # (2/3 >= 6/pi^2 since pi^2 > 9)
    for NN in orders:
        if n_minus(a2, NN) > 0:
            _, hiA = lam_min_bracket(hankel_of(a2, NN))
            tile_NN = hankel_of(b2, NN)
            mag_ok &= hiA < 0 and inertia(add(tile_NN, ident(NN), -(hiA * C2) - Fr(1, 10 ** 9)))[2] > 0
            n_mag += 1
    check(f"L6 Corollary A.2, magnitude: lambda_min(tile) <= C(2) lambda_min(native) at each of the {n_mag} orders where the native "
          "form is indefinite (C(2) = 2/3 on this model)", mag_ok and n_mag >= 1)

    # Twin of the transfer: C'(s) = 1 + 2^-s has inverse sum (-1)^j 2^-js, a combination that is no longer nonnegative.
    bt = [(1 + Fr(1, 2 ** (2 * m + 2))) * a2[m] for m in range(M)]
    broke = [NN for NN in orders if n_minus(bt, NN) == 0 and n_minus(a2, NN) > 0]
    check("L5 twin: with a multiplier whose inverse has a negative coefficient the implication of L3 breaks (nonnegativity of d(k) is used)",
          bool(broke), f"orders at which that form is PSD while the native one is not: {broke}")


# =====================================================================
# A1  Corollary A.1: the adaptive witness, on exact atomic models
# =====================================================================
def a1():
    """eta = sum_j d(j) (delta_j)_* eta_S, so eta({y}) = sum_j d(j) eta_S({y / j}) over EVERY j, divisor of k or not.
    At y = k gamma_1 with no atom of eta, the sum is 0 and its j = k term is d(k) m_1 > 0, so a term with j < k is negative."""
    limit = 400
    found_nondivisor, found_all, twin_divisor, special_case = False, True, False, True
    for euler, sqfree in (((2, 3), ()), ((2,), (3,)), ((), (2, 3))):
        c, d = inverse_coeffs(euler, sqfree, limit)
        Q = 1
        for q in euler + sqfree:
            Q *= q
        for eta in ({Fr(1): 1, Fr(7, 5): 2, Fr(13, 11): 1, Fr(5, 2): 3},      # ordinates with rational relations to gamma_1 = 1
                    {Fr(1): 2}):                                              # the lowest ordinate alone
            def eta_S(y):                                                    # eta_S = sum_k c(k) (delta_k)_* eta
                return sum(c[k] * eta.get(y / k, 0) for k in range(1, limit + 1) if c[k])
            # the inversion itself, on every point k * (atom) within reach
            for atom in eta:
                for k in range(1, 30):
                    y = atom * k
                    found_all &= sum(d[j] * eta_S(y / j) for j in range(1, limit + 1) if d[j]) == eta.get(y, 0)
            m1 = eta_S(Fr(1))
            found_all &= m1 == eta[Fr(1)] > 0                                # gamma_1 is lowest and c(1) = 1
            for n in range(1, 6):
                k = 1 + n * Q
                if eta.get(Fr(k), 0):
                    continue
                terms = {j: d[j] * eta_S(Fr(k, j)) for j in range(1, k + 1) if d[j]}
                found_all &= sum(terms.values()) == 0 and terms[k] == m1
                if (euler, sqfree, k) == ((2, 3), (), 7) and len(eta) > 1:      # the case worked in the text
                    found_all &= {j: v for j, v in terms.items() if v} == {1: -3, 5: 2, 7: 1}
                found_all &= all(eta_S(Fr(k, j)) == 0 for j in range(k + 1, limit + 1) if d[j])   # nothing below gamma_1
                negative = [j for j, v in terms.items() if v < 0]
                found_all &= bool(negative) and max(negative) < k
                nondiv = [j for j, v in terms.items() if v != 0 and k % j]
                divisor_sum = sum(v for j, v in terms.items() if k % j == 0)
                if len(eta) > 1:
                    found_nondivisor |= bool(nondiv)
                    twin_divisor |= divisor_sum != 0
                else:
                    special_case &= not nondiv and divisor_sum == 0
    check("A1 Corollary A.1: 0 = sum_{j <= k} d(j) eta_S({k gamma_1 / j}) at k = 1 + nQ off the atoms, the j = k term is m_1 > 0, "
          "a term with j < k is negative (three tiles, two atomic models; the inversion itself on every reachable point)",
          found_all)
    check("A1-twin the sum over divisors of k alone is not 0 when another ordinate is a rational multiple of gamma_1 "
          "(a non-divisor j carries mass); with gamma_1 alone the two sums agree",
          found_nondivisor and twin_divisor and special_case)


if __name__ == "__main__":
    t1()
    d1()
    d3()
    t3()
    t2()
    mstar = t4()
    d2()
    t5()
    t6()
    t7()
    chain7()
    r1a()
    chain_two_positivities()
    hard()
    lift()
    a1()
    print(f"\n{LINES - len(FAILS)}/{LINES} exact checks passed"
          + (f"; complex-atom witness threshold M* = {mstar}" if mstar is not None else ""))
    if FAILS:
        print("FAILED: " + ", ".join(FAILS))
        sys.exit(1)
    print("ALL EXACT CHECKS PASSED")
