#!/usr/bin/env python3
"""Exact checks for shipping_pack/stieltjes_jacobi_chain_identities.tex.

Everything here is rational arithmetic (fractions.Fraction and int); there is no floating point and no
external library.  The objects are finite symmetric rational measures

    tau = sum_j w_j (delta_{x_j} + delta_{-x_j}),     x_j rational, w_j > 0 rational,

for which every quantity of the note is a rational number: the two Hankel towers, the numbers h_n and
b_n = h_n / h_(n-1), the monic polynomials pi_n, the bond fluxes f_n = a pi_n(a) pi_(n-1)(a) / h_(n-1), the
site populations s_n = a^2 pi_n(a)^2 / h_n and the Christoffel values q_n.  (The orthonormal form of the note,
f_n = a beta_n P_n(a) P_(n-1)(a), is the same number; beta_n = sqrt(b_n) never has to be formed.)

Each check has a deliberately broken twin.  A check counts as passed only if the true statement holds AND the
broken twin fails; the script prints one PASS/FAIL line per check, then "ALL EXACT CHECKS PASSED", and exits
nonzero if any line fails.

The PASS tags follow the extract's numbering (P = Proposition, T = Theorem, C = Corollary, R = Remark).  In the
monograph the same statements are section 5.4:
    Proposition 5.4.1  one chain for both towers                       P1a-P1d, R2
    Theorem 5.4.2      bond-flux conservation, isolated negative flux  T3i-T3iv, C4
    Theorem 5.4.3      Sturm count, atom limit, parity-tower step      T5, T6, P7abc, P7d, P7e
    Theorem 5.4.4      reciprocal fluxes, weight defect, site cut      P8a, P8b, T9, P10a, P10c, P10d, T11a, T11b, C12a, C12b
    Theorem 5.4.5      the chain of Xi (its finite, exact part)        T15rec, T15i, T15iii, T15iv, T15v, R16
                       where a zero's multiplicity sits on the chain   M1, M2
    Proposition 5.4.7  the base point of the chain is a convention     B17
    Proposition 5.5.3  the two towers on the heat plane                H18
    Proposition 5.5.4  the unsplit pointwise form                      K19

Run:  python3 -B verify_chain_identities_exact.py        (a few seconds; prints only, writes nothing)
"""
import sys
from fractions import Fraction as Fr
from math import isqrt
import os

if not __debug__:
    raise SystemExit("verify_chain_identities_exact.py: refusing to run under python -O")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_obstruction_transfer_exact import det, solve, inverse, matmul  # noqa: E402  (the one exact algebra)

RESULTS = []


def report(tag, true_holds, twin_holds, msg):
    good = bool(true_holds) and not bool(twin_holds)
    RESULTS.append(good)
    detail = "" if good else f"   [statement holds: {bool(true_holds)}; broken twin holds: {bool(twin_holds)}]"
    print(f"[{'PASS' if good else 'FAIL'}] {tag}: {msg}{detail}")


# ------------------------------------------------------------------ exact linear algebra and polynomials
def pev(p, t):
    v = Fr(0)
    for c in reversed(p):
        v = v * t + c
    return v


def padd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def pscale(p, c):
    return [c * v for v in p]


def pshift(p):                       # multiply by t
    return [Fr(0)] + p[:]


def pderiv(p):
    return [i * p[i] for i in range(1, len(p))] or [Fr(0)]


def ptrim(p):
    p = p[:]
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def prem(p, d):
    p = ptrim(p)
    d = ptrim(d)
    while len(p) >= len(d) and any(p):
        c = p[-1] / d[-1]
        k = len(p) - len(d)
        for i in range(len(d)):
            p[i + k] -= c * d[i]
        p = ptrim(p[:-1]) if len(p) > 1 else [Fr(0)]
    return p


def sign_changes(vals):
    s = [v for v in vals if v != 0]
    return sum(1 for i in range(len(s) - 1) if (s[i] > 0) != (s[i + 1] > 0))


def roots_above(p, a):
    """Number of distinct real zeros of p in (a, +infinity), by Sturm's theorem on the Euclidean chain
    (p, p', -rem, ...).  Independent of the three-term recurrence.  Requires p(a) != 0."""
    chain = [ptrim(p), ptrim(pderiv(p))]
    while any(chain[-1]) and len(chain[-1]) > 1:
        r = prem(chain[-2], chain[-1])
        if not any(r):
            break
        chain.append(pscale(r, Fr(-1)))
    at_a = [pev(c, a) for c in chain]
    at_inf = [c[-1] for c in chain]                  # sign at +infinity = sign of the leading coefficient
    return sign_changes(at_a) - sign_changes(at_inf)


# ------------------------------------------------------------------ the chain of a finite symmetric measure
class Chain:
    def __init__(self, atoms, weights):
        self.x = [Fr(v) for v in atoms]
        self.w = [Fr(v) for v in weights]
        self.M = M = len(atoms)
        self.mu = [sum(2 * w * x ** (2 * k) for x, w in zip(self.x, self.w)) for k in range(2 * M + 2)]
        self.D = {s: [Fr(1)] + [det(self.tower(s, N)) for N in range(1, M + 1)] for s in (0, 1)}
        self.h = []
        for k in range(M):
            self.h.append(self.D[0][k + 1] / self.D[0][k])
            self.h.append(self.D[1][k + 1] / self.D[1][k])
        self.b = [None] + [self.h[n] / self.h[n - 1] for n in range(1, 2 * M)]      # b_1 .. b_(2M-1)
        self.pi = [[Fr(1)], [Fr(0), Fr(1)]]
        for n in range(1, 2 * M):
            self.pi.append(padd(pshift(self.pi[n]), pscale(self.pi[n - 1], -self.b[n])))   # pi_0 .. pi_(2M)
        self.rho = [[Fr(0)], [self.h[0]]]
        for n in range(1, 2 * M):
            self.rho.append(padd(pshift(self.rho[n]), pscale(self.rho[n - 1], -self.b[n])))

    def tower(self, s, N):
        return [[self.mu[i + j + s] for j in range(N)] for i in range(N)]

    def integral(self, fun):
        return sum(w * (fun(x) + fun(-x)) for x, w in zip(self.x, self.w))

    def flux(self, a):
        """f_1 .. f_(2M) as a list indexed from 1."""
        return [None] + [a * pev(self.pi[n], a) * pev(self.pi[n - 1], a) / self.h[n - 1] for n in range(1, 2 * self.M + 1)]

    def site(self, a):
        """s_0 .. s_(2M-1)."""
        return [a * a * pev(self.pi[n], a) ** 2 / self.h[n] for n in range(2 * self.M)]

    def q_hankel(self, a, n, power_shift=1):
        """q_n = Y^(1+s) u^T (H^(s)_N)^(-1) u straight from the tower, n = 2N - 1 + s."""
        if n == 0:
            return Fr(0)
        s = (n + 1) % 2
        N = (n + 1 - s) // 2
        Y = a * a
        u = [Y ** i for i in range(N)]
        sol = solve(self.tower(s, N), u)
        return Y ** (power_shift + s) * sum(ui * vi for ui, vi in zip(u, sol))

    def K(self, a):
        return sum(1 for x in self.x if x > a)


ATOMS = [Fr(1, 2), Fr(1, 3), Fr(1, 5), Fr(1, 7), Fr(1, 11), Fr(1, 13)]
UNIT = Chain(ATOMS, [x * x / 2 for x in ATOMS])                                   # unit weights x^2/2
GEN = Chain(ATOMS, [Fr(1, 3), Fr(2, 7), Fr(1, 10), Fr(3, 11), Fr(1, 5), Fr(1, 9)])   # arbitrary positive weights
MULT = Chain(ATOMS, [m * x * x / 2 for m, x in zip((2, 1, 3, 1, 1, 1), ATOMS)])   # unit weights with multiplicities
SMALL = Chain([Fr(1, 2), Fr(1, 3), Fr(1, 5)], [Fr(1, 8), Fr(1, 18), Fr(1, 50)])   # a three-pair example
# a non-positive (signed) even functional: one negative weight; all h_n nonzero, some negative
SIGNED = Chain([Fr(1, 2), Fr(1, 3), Fr(1, 5), Fr(1, 7)], [Fr(1, 8), Fr(-1, 18), Fr(1, 50), Fr(1, 98)])
# eight pairs 1/3 .. 1/10 with unit weights: here the two towers do fail apart, by 3 and by 5 orders
EIGHT = Chain([Fr(1, k) for k in range(3, 11)], [Fr(1, 2 * k * k) for k in range(3, 11)])
CHAINS = {"unit": UNIT, "general": GEN, "multiple": MULT, "three-pair": SMALL, "signed": SIGNED}
POSITIVE = {k: v for k, v in CHAINS.items() if k != "signed"}
PROBES = [Fr(3, 4), Fr(3, 5), Fr(2, 5), Fr(3, 10), Fr(1, 4), Fr(2, 9), Fr(1, 6), Fr(3, 20), Fr(1, 8), Fr(1, 9),
          Fr(1, 10), Fr(2, 23), Fr(1, 12), Fr(1, 14), Fr(1, 20), Fr(9, 100), Fr(23, 100), Fr(41, 100)]


def nonvanishing(ch, a):
    return all(pev(p, a) != 0 for p in ch.pi)


# Tags of the PASS lines name the statements of the note: P = Proposition, T = Theorem, C = Corollary, R = Remark.
# ------------------------------------------------------------------ Proposition 1: one chain, two towers
def c_factorization(broken=False):
    for ch in CHAINS.values():
        M = ch.M
        for m in range(1, 2 * M + 1):
            full = [[(ch.mu[(i + j) // 2] if (i + j) % 2 == 0 else Fr(0)) for j in range(m)] for i in range(m)]
            n0, n1 = (m + 1) // 2, m // 2
            if broken:
                n0, n1 = n1, n0
            if det(full) != ch.D[0][n0] * ch.D[1][n1]:
                return False
    return True


def c_norms(broken=False):
    """pi_n from the recurrence is orthogonal to lower powers, has norm h_n, parity (-1)^n."""
    for ch in CHAINS.values():
        for n in range(2 * ch.M):
            p = ch.pi[n]
            if any(ch.integral(lambda t: pev(p, t) * t ** i) != 0 for i in range(n)):
                return False
            target = ch.h[n] if not broken else ch.h[n ^ 1]         # twin: pivots of the two towers swapped
            if ch.integral(lambda t: pev(p, t) ** 2) != target:
                return False
            if any(p[i] != 0 for i in range(len(p)) if (i - n) % 2):
                return False
    return True


def c_last_polynomial(broken=False):
    """pi_(2M) vanishes exactly on the 2M atoms (the chain of a finite measure ends there)."""
    for ch in POSITIVE.values():
        p = ch.pi[2 * ch.M - (1 if broken else 0)]
        if any(pev(p, x) != 0 or pev(p, -x) != 0 for x in ch.x):
            return False
    return True


def c_square_split(broken=False):
    """Monic chain matrix T (1 above, b_n below the diagonal): T^2 has no entry between sites of opposite
    parity; on the even sites it is the monic Jacobi matrix of tower 0 (diagonal b_1, b_(2k) + b_(2k+1),
    product of off-diagonals b_(2k-1) b_(2k)); on the odd sites that of tower 1 (b_(2k-1) + b_(2k), b_(2k) b_(2k+1))."""
    for ch in CHAINS.values():
        n = 2 * ch.M
        T = [[Fr(0)] * n for _ in range(n)]
        for k in range(1, n):
            T[k - 1][k] = Fr(1)
            T[k][k - 1] = ch.b[k]
        T2 = matmul(T, T)
        b = ch.b + [Fr(0)]
        for i in range(n):
            for j in range(n):
                if (i + j) % 2 and T2[i][j] != 0:
                    return False
        for m in range(n):
            lo = b[m] if m >= 1 else Fr(0)
            hi = b[m + 1] if m + 1 <= n - 1 else Fr(0)
            if T2[m][m] != lo + hi:
                return False
            if m + 2 < n:
                want = b[m + 1] * b[m + 2] if not broken else b[m] * b[m + 1] if m >= 1 else Fr(-1)
                if T2[m][m + 2] * T2[m + 2][m] != want:
                    return False
        # spectrum on the even sites = squares of the atoms, each once (characteristic polynomial at test points)
        E = [[T2[2 * i][2 * j] for j in range(ch.M)] for i in range(ch.M)]
        for X0 in (Fr(1), Fr(2, 7), Fr(-3, 5)):
            lhs = det([[(X0 if i == j else 0) - E[i][j] for j in range(ch.M)] for i in range(ch.M)])
            rhs = Fr(1)
            for x in ch.x:
                rhs *= X0 - x * x
            if lhs != rhs:
                return False
    return True


def c_s_fraction(broken=False):
    """sum_j 2 w_j / (1 + x_j^2 x) = h_0 / (1 + b_1 x / (1 + b_2 x / ( ... / (1 + b_(2M-1) x))))."""
    for ch in CHAINS.values():
        order = list(range(1, 2 * ch.M))
        if broken:
            order = order[::-1]
        for xx in (Fr(1), Fr(1, 3), Fr(5, 2), Fr(7, 11)):
            cf = Fr(1)
            for n in reversed(order):
                cf = 1 + ch.b[n] * xx / cf
            if ch.h[0] / cf != sum(2 * w / (1 + x * x * xx) for x, w in zip(ch.x, ch.w)):
                return False
    return True


# ------------------------------------------------------------------ Theorem 3: the bond-flux identities
def c_q_parity_sum(broken=False):
    """q_n (from the tower) = sum of s_j over j < n, j = n - 1 mod 2."""
    for ch in CHAINS.values():
        for a in PROBES[:8]:
            s = ch.site(a)
            for n in range(1, 2 * ch.M + 1):
                q = ch.q_hankel(a, n, power_shift=0 if broken else 1)
                if q != sum(s[j] for j in range(n) if (j - (n - 1)) % 2 == 0):
                    return False
    return True


def c_site_is_two_bonds(broken=False):
    """f_n + f_(n+1) = s_n, and f_1 = s_0."""
    for ch in CHAINS.values():
        for a in PROBES:
            f, s = ch.flux(a), ch.site(a)
            if f[1] != s[0]:
                return False
            for n in range(1, 2 * ch.M):
                if f[n] + f[n + 1] != (s[n] if not broken else s[n - 1]):
                    return False
    return True


def c_flux_is_increment(broken=False):
    """q_n - q_(n-1) = f_n with q from the towers; the running sum."""
    for ch in CHAINS.values():
        for a in PROBES[:8]:
            f = ch.flux(a)
            if broken:      # twin: normalise the bond by h_n instead of h_(n-1)
                f = [None] + [a * pev(ch.pi[n], a) * pev(ch.pi[n - 1], a) / ch.h[min(n, 2 * ch.M - 1)] for n in range(1, 2 * ch.M + 1)]
            q = [ch.q_hankel(a, n) for n in range(2 * ch.M + 1)]
            run = Fr(0)
            for n in range(1, 2 * ch.M + 1):
                run += f[n]
                if q[n] - q[n - 1] != f[n] or q[n] != run:
                    return False
    return True


def c_christoffel_sum(broken=False):
    """q_n + q_(n-1) = a^2 sum_(j<n) pi_j(a)^2 / h_j, and Christoffel-Darboux at the pair (a, -a)."""
    for ch in CHAINS.values():
        for a in PROBES[:8]:
            f, s = ch.flux(a), ch.site(a)
            for n in range(1, 2 * ch.M + 1):
                if ch.q_hankel(a, n) + ch.q_hankel(a, n - 1) != sum(s[:n]):
                    return False
                alt = sum((-1) ** j * s[j] for j in range(n))
                sgn = (-1) ** (n - 1) if not broken else (-1) ** n
                if alt != sgn * f[n]:
                    return False
    return True


def c_determinant_update(broken=False):
    """det of the tower of tau minus the unit pair at a = det of the tower of tau times (1 - q_n)."""
    for ch in CHAINS.values():
        for a in PROBES[:6]:
            Y = a * a
            for n in range(1, 2 * ch.M + 1):
                s = (n + 1) % 2
                N = (n + 1 - s) // 2
                removed = Y if not broken else Fr(1)             # twin: remove total mass 1 instead of the unit pair
                H = ch.tower(s, N)
                Hm = [[H[i][j] - removed * Y ** (i + j + s) for j in range(N)] for i in range(N)]
                if det(Hm) != det(H) * (1 - ch.q_hankel(a, n)):
                    return False
    return True


# ------------------------------------------------------------------ Corollary 4 and Theorems 5, 6: signs
def c_isolated_reversals(broken=False):
    """A negative flux is flanked by fluxes larger than the adjacent site populations."""
    seen = 0
    for ch in POSITIVE.values():
        for a in PROBES:
            f, s = ch.flux(a), ch.site(a)
            for n in range(2, 2 * ch.M):
                if f[n] < 0:
                    seen += 1
                    if broken:
                        if not (f[n + 1] < s[n]):
                            return False
                    elif not (f[n - 1] > s[n - 1] and f[n + 1] > s[n]):
                        return False
    return seen > 20


def c_sturm(broken=False):
    """Number of negative fluxes among f_1..f_n = number of zeros of pi_n above a (zeros counted by an
    independent Sturm chain of pi_n and its derivative)."""
    tested = 0
    for ch in POSITIVE.values():
        for a in PROBES:
            if not nonvanishing(ch, a):
                continue
            f = ch.flux(a)
            for n in range(1, 2 * ch.M + 1):
                neg = sum(1 for k in range(1, n + 1) if f[k] < 0)
                zeros = roots_above(ch.pi[n], a if not broken else -a)
                tested += 1
                if neg != zeros:
                    return False
    return tested > 400


def c_count_atoms(broken=False):
    """At the end of the chain the reversals number exactly the atoms above a, and never exceed it before."""
    for ch in POSITIVE.values():
        for a in PROBES:
            if not nonvanishing(ch, a):
                continue
            f = ch.flux(a)
            K = ch.K(a) if not broken else sum(1 for x in ch.x if x < a)
            run = 0
            for n in range(1, 2 * ch.M + 1):
                run += 1 if f[n] < 0 else 0
                if run > K:
                    return False
            if run != K:
                return False
    return True


# ------------------------------------------------------------------ Proposition 7: the step and the two towers
def first_failure(ch, a, s):
    """Least size N at which the tower s of tau minus the unit pair at a is not positive definite
    (leading minors, exact), or None."""
    Y = a * a
    for N in range(1, ch.M + 1):
        H = ch.tower(s, N)
        Hm = [[H[i][j] - Y ** (i + j + s + 1) for j in range(N)] for i in range(N)]
        if det(Hm) <= 0:
            return N
    return None


STEP_PROBES = [Fr(k, 200) for k in range(11, 150)]
EIGHT_PROBES = [Fr(k, 1200) for k in range(20, 500)]


def c_step(broken=False):
    """The tower of parity n* fails at order n*; the other fails at n* + 1 exactly when q_n* + f_(n*+1) >= 1,
    and in general at the first later order of its parity with q >= 1.  Against leading minors."""
    steps = consecutive = apart = 0
    gaps = {}
    for ch, probes in ((UNIT, STEP_PROBES), (MULT, STEP_PROBES), (GEN, STEP_PROBES), (EIGHT, EIGHT_PROBES)):
        for a in probes:
            if a in ch.x:
                continue
            f = ch.flux(a)
            q = [Fr(0)]
            for n in range(1, 2 * ch.M + 1):
                q.append(q[-1] + f[n])
            nstar = next((n for n in range(1, 2 * ch.M + 1) if q[n] >= 1), None)
            fail = {s: first_failure(ch, a, s) for s in (0, 1)}
            order = {s: (2 * fail[s] - 1 + s if fail[s] is not None else None) for s in (0, 1)}
            if nstar is None:
                if any(v is not None for v in order.values()):
                    return False
                continue
            steps += 1
            s_first = (nstar + 1) % 2
            if order[s_first] != nstar or not f[nstar] > 0:
                return False
            other = order[1 - s_first]
            if nstar + 1 > 2 * ch.M:
                continue
            crit = q[nstar] + f[nstar + 1] >= 1
            predicted = next((m for m in range(nstar + 1, 2 * ch.M + 1, 2) if q[m] >= 1), None)
            if broken:
                predicted = nstar + 1                 # twin: "the two towers always fail at consecutive orders"
            if other != predicted:
                return False
            if crit:
                consecutive += 1
                Q, d = divmod(nstar, 2)
                if (fail[0], fail[1]) != (Q + 1, Q + d):
                    return False
            else:
                apart += 1
                if not f[nstar + 1] < 0 or (nstar + 2 <= 2 * ch.M and not f[nstar + 2] > 0):
                    return False
                if other is not None:
                    gaps[other - nstar] = gaps.get(other - nstar, 0) + 1
    c_step.counts = (steps, consecutive, apart, dict(sorted(gaps.items())))
    return steps > 100 and apart > 0


def c_no_step_on_atom(broken=False):
    """Removing the unit pair at an atom of weight >= unit leaves a positive measure: q_n <= 1 throughout,
    with q_n < 1 while the remaining measure still has more atoms than the tower's size."""
    ch = UNIT if not broken else GEN
    for x in ch.x:
        f = ch.flux(x)
        q = Fr(0)
        for n in range(1, 2 * ch.M + 1):
            q += f[n]
            if n <= 2 * ch.M - 2 and not q < 1:
                return False
            if n >= 2 * ch.M - 1 and q != 1:
                return False
    return True


def c_parity_towers(broken=False):
    """What P7abc leaves to be said, in site populations: q_(k+2) - q_k = s_(k+1) = a^2 pi_(k+1)(a)^2 / h_(k+1) >= 0,
    so each parity tower is nondecreasing; hence the other tower fails at n* + 1 + 2 j*, j* the least j >= 0 with
    q_(n*+1) + s_(n*+2) + ... + s_(n*+2j) >= 1; and past n* one of two consecutive q is >= 1 (the transit-node
    form).  P7abc reads the same orders from leading minors; here they are read from the populations, on a finer
    grid of places.  Twin: 'the other tower always fails at n* + 1', refuted on the eight-pair chain."""
    cases = apart = 0
    offsets = {}
    grid = [Fr(k, 1000) for k in range(101, 334)]
    for ch in (EIGHT, UNIT, GEN, MULT):
        for a in grid + PROBES + (EIGHT_PROBES if ch is EIGHT else []):
            if not nonvanishing(ch, a):
                continue
            f, s = ch.flux(a), ch.site(a)
            q = [Fr(0)]
            for k in range(1, len(f)):
                q.append(q[-1] + f[k])
            if any(q[k + 2] - q[k] != s[k + 1] or s[k + 1] < 0 for k in range(len(q) - 2)):
                return False
            ns = next((n for n in range(1, len(q)) if q[n] >= 1), None)
            if ns is None or ns + 1 >= len(q):
                continue
            cases += 1
            actual = next((n for n in range(ns + 1, len(q), 2) if q[n] >= 1), None)
            acc, predicted = q[ns + 1], None
            for j in range(0, (len(q) - ns) // 2 + 1):
                if j:
                    if ns + 2 * j >= len(s):
                        break
                    acc += s[ns + 2 * j]
                if acc >= 1:
                    predicted = ns + 1 + 2 * j
                    break
            if broken:
                predicted = ns + 1
            if predicted != actual:
                return False
            if any(max(q[n - 1], q[n]) < 1 for n in range(ns + 1, len(q))):
                return False
            apart += actual is not None and actual > ns + 1
            if actual is not None:
                offsets[actual - ns] = offsets.get(actual - ns, 0) + 1
    c_parity_towers.counts = (cases, dict(sorted(offsets.items())), apart)
    return cases > 1000 and apart > 0


# ------------------------------------------------------------------ Propositions 8, 10, Theorem 9: reciprocal fluxes
def c_second_kind(broken=False):
    """rho_n from the recurrence = integral of (pi_n(z) - pi_n(t))/(z - t); Wronskian pi_(n-1) rho_n - pi_n rho_(n-1) = h_(n-1)."""
    for ch in CHAINS.values():
        for z in (Fr(3, 4), Fr(2, 9), Fr(-5, 7)):
            for n in range(0, 2 * ch.M + 1):
                p = ch.pi[n]
                direct = ch.integral(lambda t: (pev(p, z) - pev(p, t)) / (z - t))
                if pev(ch.rho[n], z) != direct:
                    return False
            for n in range(1, 2 * ch.M + 1):
                wr = pev(ch.pi[n - 1], z) * pev(ch.rho[n], z) - pev(ch.pi[n], z) * pev(ch.rho[n - 1], z)
                if wr != (ch.h[n - 1] if not broken else ch.h[min(n, 2 * ch.M - 1)]):
                    return False
    return True


def c_reciprocal_partial(broken=False):
    """sum_(k<=n) 1/f_k = rho_n(a) / (a pi_n(a))."""
    for ch in CHAINS.values():
        for a in PROBES:
            if not nonvanishing(ch, a):
                continue
            f = ch.flux(a)
            run = Fr(0)
            for n in range(1, 2 * ch.M + 1):
                run += 1 / f[n]
                rhs = pev(ch.rho[n], a) / (a * pev(ch.pi[n], a))
                if broken:
                    rhs *= a
                if run != rhs:
                    return False
    return True


def c_reciprocal_total(broken=False):
    """Over the whole (finite) chain: sum_k 1/f_k = (1/a) integral dtau/(a - t) = sum_j 2 w_j/(a^2 - x_j^2):
    the masses w_j enter, so a multiple atom is counted with its multiplicity."""
    for name, ch in CHAINS.items():
        for a in PROBES:
            if not nonvanishing(ch, a):
                continue
            total = sum(1 / v for v in ch.flux(a)[1:])
            if total != ch.integral(lambda t: 1 / (a - t)) / a:
                return False
            if broken:
                rhs = sum(x * x / (a * a - x * x) for x in ch.x)          # twin: every atom counted once
            else:
                rhs = sum(2 * w / (a * a - x * x) for x, w in zip(ch.x, ch.w))
            if name == "multiple" and total != rhs:
                return False
    return True


def c_gauss_node(broken=False):
    """At a zero z of pi_n: f_n = f_(n+1) = 0 and q_(n-1) = q_n (= q_(n+1)) = (z^2/2) / (Gauss weight).
    Checked at n = 2M, where the zeros are the atoms (rational) and the Gauss weights are the masses w_j.
    At the other orders the zeros are irrational; there the statement is the identity
    q_n + q_(n-1) = a^2 K_n(a, a) of the check T3iii+ read at a zero."""
    for ch in POSITIVE.values():
        n = 2 * ch.M
        for x, w in zip(ch.x, ch.w):
            f = ch.flux(x)
            if f[n] != 0:
                return False
            qa, qb = ch.q_hankel(x, n - 1), ch.q_hankel(x, n)
            want = (x * x / 2) / w if not broken else (x * x) / w
            if qa != qb or qa != want:
                return False
    return True


def c_node_masses(broken=False):
    """Total Gauss mass h_0 against total unit mass of the nodes: sum of squares of the zeros of pi_n is
    2 sum_(k<n) b_k (from the coefficient of t^(n-2)), so sum over positive nodes of (2 lambda - z^2) is
    h_0 - sum_(k<n) b_k.  At the end of a finite chain: sum_k b_k = sum_j x_j^2, whatever the weights, which
    equals h_0 exactly when every weight is the unit x_j^2/2."""
    for name, ch in POSITIVE.items():
        for n in range(2, 2 * ch.M + 1):
            p = ch.pi[n]
            if -p[n - 2] != sum(ch.b[1:n]):              # e_2 of the zeros = -(1/2) sum z^2
                return False
        tot = sum(ch.b[1:])
        if tot != sum(x * x for x in ch.x):
            return False
        equal_h0 = tot == ch.h[0]
        unit_weights = all(w == x * x / 2 for x, w in zip(ch.x, ch.w))
        if broken:
            if not equal_h0:                              # twin: "the sum rule holds for every weighting"
                return False
        elif equal_h0 != unit_weights:
            return False
    return True


def c_truncated_determinant(broken=False):
    """D_n(z) = det(I - z J_n) by d_n = d_(n-1) - z^2 b_(n-1) d_(n-2); at n = 2M it is prod_j (1 - z^2 x_j^2),
    each atom once whatever its mass; and it is z^n pi_n(1/z)."""
    for name, ch in POSITIVE.items():
        mult = (2, 1, 3, 1, 1, 1)
        for z in (Fr(1), Fr(3, 2), Fr(-7, 3), Fr(10)):
            dm, dn = Fr(1), Fr(1)
            for n in range(2, 2 * ch.M + 1):
                dm, dn = dn, dn - z * z * ch.b[n - 1] * dm
                if dn != z ** n * pev(ch.pi[n], 1 / z):
                    return False
            prod = Fr(1)
            for j, x in enumerate(ch.x):
                e = mult[j] if (broken and name == "multiple") else 1
                prod *= (1 - z * z * x * x) ** e
            if dn != prod:
                return False
    return True


def c_resolvent_trace(broken=False):
    """Trace of the resolvent of the even block: Tr (X0 - J^2|even)^(-1) = sum_j 1/(X0 - x_j^2), each atom
    once whatever its mass (monic form of the block; same spectrum)."""
    for name, ch in POSITIVE.items():
        M = ch.M
        b = ch.b + [Fr(0)]
        E = [[Fr(0)] * M for _ in range(M)]
        for k in range(M):
            E[k][k] = (b[2 * k] if k >= 1 else Fr(0)) + (b[2 * k + 1] if 2 * k + 1 <= 2 * M - 1 else Fr(0))
            if k + 1 < M:
                E[k][k + 1] = Fr(1)
                E[k + 1][k] = b[2 * k + 1] * b[2 * k + 2]
        mult = (2, 1, 3, 1, 1, 1)
        for X0 in (Fr(1), Fr(1, 50), Fr(-2, 3)):
            R = inverse([[(X0 if i == j else 0) - E[i][j] for j in range(M)] for i in range(M)])
            tr = sum(R[i][i] for i in range(M))
            rhs = sum((mult[j] if (broken and name == "multiple") else 1) / (X0 - x * x) for j, x in enumerate(ch.x))
            if tr != rhs:
                return False
    return True


def c_cauchy_schwarz(broken=False):
    """Above the support every flux is positive and the step is at most ceil(sqrt(L)), L = sum_j 2w_j/(a^2-x_j^2)."""
    tested = 0
    for ch in POSITIVE.values():
        for a in [Fr(k, 100) for k in range(51, 140, 3)]:
            f = ch.flux(a)
            if any(v <= 0 for v in f[1:]):
                return False
            L = sum(2 * w / (a * a - x * x) for x, w in zip(ch.x, ch.w))
            if broken:
                L = L / 4
            q = Fr(0)
            nstar = None
            for n in range(1, 2 * ch.M + 1):
                q += f[n]
                if q >= 1:
                    nstar = n
                    break
            # ceil(sqrt(L)) for rational L: least integer c with c^2 >= L
            c = isqrt(L.numerator // L.denominator)
            while Fr(c * c) < L:
                c += 1
            if c > 2 * ch.M:
                continue
            tested += 1
            if nstar is None or nstar > c:
                return False
    return tested > 30


# ------------------------------------------------------------------ Theorem 11 and Corollary 12: the site-cut count
def green(ch, n, a):
    """<delta_n, (a - J)^(-1) delta_n> = integral of P_n^2 dtau/(a - t) = integral pi_n^2 dtau/(a - t) / h_n."""
    return ch.integral(lambda t: pev(ch.pi[n], t) ** 2 / (a - t)) / ch.h[n]


def right_block_count(ch, n, a):
    """Eigenvalues above a of the chain on the sites n+1 .. 2M-1 (Sturm count of its own monic sequence);
    None if a is one of its eigenvalues."""
    last = 2 * ch.M - 1
    if n + 1 > last:
        return 0
    r = [Fr(1), a]
    for k in range(n + 2, last + 1):
        r.append(a * r[-1] - ch.b[k] * r[-2])
    if r[-1] == 0:
        return None
    return sign_changes(r)


def c_site_cut(broken=False):
    """K = (zeros of pi_n above a) + (eigenvalues above a of the chain beyond site n) + [G_n(a) < 0],
    and G_n(a) = a P_n(a)^2 * sum_(k>n) 1/f_k."""
    tested = bits = 0
    # Removing the middle of the three-site example leaves two singletons.
    # Count positive eigenvalues of J-I independently by a Sturm sequence
    # at one. A zero interior minor is skipped. At a final zero
    # the level itself is excluded from the strict count.
    for b, c, expected in ((Fr(1, 2), Fr(1, 2), 0), (Fr(3, 4), Fr(3, 4), 1),
                           (Fr(1), Fr(1), 1), (Fr(3, 5), Fr(4, 5), 0),
                           (Fr(4, 5), Fr(3, 5), 0), (Fr(4, 5), Fr(4, 5), 1)):
        leading = [Fr(1), Fr(1)]
        for bond in (b, c):
            leading.append(leading[-1] - bond*bond*leading[-2])
        nonzero = [v for v in leading if v]
        count = sum(x*y < 0 for x, y in zip(nonzero, nonzero[1:]))
        if count != expected or count != (0 if broken else int(b*b+c*c > 1)):
            return False
    # Same full polynomial, different left block. A reversal of the
    # chain cannot explain the second allocation.
    u, v = Fr(3, 5), Fr(4, 5)
    s, t = Fr(5, 13), Fr(12, 13)
    if u*u+v*v != s*s+t*t or u*u == s*s or v*v == s*s:
        return False
    for ch in POSITIVE.values():
        for a in PROBES:
            if a in ch.x or not nonvanishing(ch, a):
                continue
            f = ch.flux(a)
            K = ch.K(a)
            for n in range(0, 2 * ch.M):
                t = right_block_count(ch, n, a)
                if t is None:
                    continue
                z = sum(1 for k in range(1, n + 1) if f[k] < 0)
                G = green(ch, n, a)
                rem = sum(1 / f[k] for k in range(n + 1, 2 * ch.M + 1))
                if G != a * pev(ch.pi[n], a) ** 2 / ch.h[n] * rem:
                    return False
                g = 1 if G < 0 else 0
                if broken:
                    g = 0
                bits += 1 if G < 0 else 0
                tested += 1
                if z + t + g != K:
                    return False
    c_site_cut.counts = (tested, bits)
    return tested > 400 and bits > 20


def c_site_weights(broken=False):
    """Weights of the site-n spectral measure: p_j = 2 w_j P_n(x_j)^2 for the pair +-x_j (the residue of
    G_n at x_j alone is half of it); sum_j p_j = 1 and G_n(a) = a sum_j p_j / (a^2 - x_j^2)."""
    for ch in POSITIVE.values():
        for n in range(2 * ch.M):
            res = [w * pev(ch.pi[n], x) ** 2 / ch.h[n] for x, w in zip(ch.x, ch.w)]      # residue at +x_j
            p = [(1 if broken else 2) * r for r in res]
            if sum(p) != 1:
                return False
            for a in PROBES[:5]:
                if a in ch.x:
                    continue
                if green(ch, n, a) != a * sum(pj / (a * a - x * x) for pj, x in zip(p, ch.x)):
                    return False
    return True


def c_first_site_zero(broken=False):
    """L(a) = 0 exactly on the spectrum of the chain with its first site removed: the numerator of
    rho_(2M)/pi_(2M) is h_0 times the characteristic polynomial of the sites 1 .. 2M-1."""
    for ch in POSITIVE.values():
        last = 2 * ch.M - 1
        start = 1 if not broken else 2
        r = [[Fr(1)], [Fr(0), Fr(1)]]
        for k in range(start + 1, last + 1):
            r.append(padd(pshift(r[-1]), pscale(r[-2], -ch.b[k])))
        char = pscale(r[-1], ch.h[0])
        if ptrim(char) != ptrim(ch.rho[2 * ch.M]):
            return False
    return True


# ------------------------------------------------------------------ where a multiplicity sits on the chain
# A scalar chain has simple spectrum: its operator lists each ordinate once (P1c, P10c).  The multiplicity m_j of
# an ordinate is the mass w_j = m_j x_j^2 / 2 that the first site's spectral measure puts on the pair +-x_j, in
# units of x_j^2 / 2.  M1 and M2 state P10a, P10d, T9 and P10c with m_j written out, on three atoms carrying
# multiplicities 2, 1, 3, on the same atoms simple, and on a weight of 3/2 units.
SEAT_ATOMS = [Fr(1, 2), Fr(1, 3), Fr(1, 5)]
SEAT_CASES = [(SEAT_ATOMS, (2, 1, 3)), (SEAT_ATOMS, (1, 1, 1)), (SEAT_ATOMS[:2], (Fr(3, 2), 1))]


def seat_chain(atoms, mults):
    return Chain(atoms, [m * x * x / 2 for x, m in zip(atoms, mults)])


def c_multiplicity_meter(broken=False):
    """Sum-rule defect h_0 - sum_n b_n = sum_j (m_j - 1) x_j^2, and the meter: q at an atom, at full order, in both
    towers, is 1 / m_j, integer or not (3/2 units read 2/3).  Twin: every atom counted once.
    Before either, on these same chains: the terminating polynomial has degree 2M and vanishes at the distinct
    atoms, whatever the multiplicities (P1c on the chains that carry a multiplicity)."""
    seen = {}
    for atoms, mults in SEAT_CASES:
        ch = seat_chain(atoms, mults)
        top = ch.pi[2 * ch.M]
        if len(top) != 2 * ch.M + 1 or any(pev(top, x) != 0 or pev(top, -x) != 0 for x in atoms):
            return False
        counted = [1] * len(mults) if broken else mults
        defect = ch.h[0] - sum(ch.b[1:])
        if defect != sum((m - 1) * x * x for x, m in zip(atoms, counted)):
            return False
        for x, m in zip(atoms, counted):
            if any(ch.q_hankel(x, n) != Fr(1) / m for n in (2 * ch.M - 1, 2 * ch.M)):
                return False
        seen[mults] = defect
    c_multiplicity_meter.counts = seen
    return seen[(2, 1, 3)] > 0 and seen[(1, 1, 1)] == 0


def c_multiplicity_forms(broken=False):
    """Two readings of the same chain at a place a.  The reciprocal fluxes, a first-site matrix element, sum to
    sum_j m_j x_j^2 / (a^2 - x_j^2): multiplicity counted.  The trace form (a/2) pi'(a)/pi(a) - M of the
    terminating polynomial gives sum_j x_j^2 / (a^2 - x_j^2): each atom once (it is -(T/2) D'(T)/D(T) for
    D(T) = det(I - (T / 2 pi) J) at a = 2 pi / T, read from the chain itself and not from the list of atoms).  They differ by the excess, and
    det(I - J/a) = pi_(2M)(a) / a^(2M) is the product over distinct atoms, which times
    prod (1 - x_j^2/a^2)^(m_j - 1) is the full product.  Twin: 'the two readings agree'."""
    a = Fr(7, 3)
    for atoms, mults in SEAT_CASES[:2]:
        ch = seat_chain(atoms, mults)
        top = ch.pi[2 * ch.M]
        total = sum(1 / v for v in ch.flux(a)[1:])
        weighted = sum(m * x * x / (a * a - x * x) for x, m in zip(atoms, mults))
        once_each = sum(x * x / (a * a - x * x) for x in atoms)
        trace_form = (a / 2) * pev(pderiv(top), a) / pev(top, a) - ch.M
        if broken:
            if total != trace_form:
                return False
            continue
        if total != weighted or trace_form != once_each:
            return False
        if total - trace_form != sum((m - 1) * x * x / (a * a - x * x) for x, m in zip(atoms, mults)):
            return False
        distinct, excess, full = Fr(1), Fr(1), Fr(1)
        for x, m in zip(atoms, mults):
            distinct *= 1 - x * x / (a * a)
            excess *= (1 - x * x / (a * a)) ** (m - 1)
            full *= (1 - x * x / (a * a)) ** m
        chain_det = pev(top, a) / a ** (2 * ch.M)
        if chain_det != distinct or chain_det * excess != full:
            return False
    return True


# ------------------------------------------------------------------ the coefficient reading of the same removed atom
def c_partial_products(broken=False):
    """Coefficient k of prod_j (1 + X_j z)/(1 + Y z) = (-Y)^k times the k-th partial sum of
    prod_j (1 - X_j/Y) expanded in powers of 1/Y."""
    for ch in POSITIVE.values():
        X = [x * x for x in ch.x]
        e = [Fr(1)]
        for v in X:
            e = [(e[i] if i < len(e) else 0) + (v * e[i - 1] if i >= 1 else 0) for i in range(len(e) + 1)]
        for a in PROBES[:6]:
            Y = a * a
            c = Fr(1)
            for k in range(1, len(e) + 4):
                ek = e[k] if k < len(e) else Fr(0)
                c = ek - Y * c
                part = sum((e[i] if i < len(e) else 0) * (-1 / Y) ** i for i in range(k + 1))
                sign = (-Y) ** k if not broken else Y ** k
                if c != sign * part:
                    return False
            full = Fr(1)
            for v in X:
                full *= 1 - v / Y
            if part != full:
                return False
    return True


# ------------------------------------------------------------------ Theorem 5.4.5(1): moments from coefficients alone
def moments_from_coefficients(e, count, broken=False):
    """mu_0 .. mu_(count-1) from e_0 .. by (k+1) e_(k+1) = sum_(i<=k) (-1)^i mu_i e_(k-i), e_0 = 1."""
    get = lambda k: e[k] if k < len(e) else Fr(0)
    mu = []
    for k in range(count):
        rest = sum((1 if broken else (-1) ** i) * mu[i] * get(k - i) for i in range(k))
        mu.append(((k + 1) * get(k + 1) - rest) * (1 if broken else (-1) ** k))
    return mu


def c_moment_recursion(broken=False):
    """The recursion returns the power sums mu_k = sum_j X_j^(k+1) of E(x) = prod_j (1 + X_j x) from the
    coefficients e_k alone, for X_j of either sign; and the first link h_0 = mu_0 is positive, zero or negative
    with no knowledge of the X_j.  Twin: the alternating sign left out."""
    cases = [[Fr(1)], [Fr(1, 4), Fr(1, 9)], [Fr(1, 4), Fr(1, 9), Fr(1, 25)], [Fr(1, 4), Fr(-1, 9)], [Fr(-2), Fr(1, 3), Fr(5, 7)]]
    for X in cases:
        e = [Fr(1)]
        for v in X:
            e = [(e[i] if i < len(e) else 0) + (v * e[i - 1] if i >= 1 else 0) for i in range(len(e) + 1)]
        mu = moments_from_coefficients(e, 2 * len(X) + 2, broken)
        if mu != [sum(v ** (k + 1) for v in X) for k in range(len(mu))]:
            return False
    # the two smallest, as the text gives them: E = 1 + x (one positive X) and E = 1 + x^2 (the pair X = +-i)
    if moments_from_coefficients([Fr(1), Fr(1)], 4, broken) != [1, 1, 1, 1]:
        return False
    return moments_from_coefficients([Fr(1), Fr(0), Fr(1)], 4, broken) == [0, -2, 0, 2]


def _cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def _cinv(a):
    d = a[0] * a[0] + a[1] * a[1]
    return (a[0] / d, -a[1] / d)


def base_point_moments(real_atoms, pairs, u, count):
    """mu_k(u) = sum_j m_j Y_j^(k+1), Y = X/(1 - u X), over real atoms (X, m) and conjugate pairs ((re, im), m)."""
    ys = [((X / (1 - u * X), Fr(0)), m, 1) for X, m in real_atoms]
    ys += [(_cmul(X, _cinv((1 - u * X[0], -u * X[1]))), m, 2) for X, m in pairs]
    mu = []
    for k in range(count):
        tot = Fr(0)
        for y, m, mult in ys:
            p = (Fr(1), Fr(0))
            for _ in range(k + 1):
                p = _cmul(p, y)
            tot += mult * m * p[0]
        mu.append(tot)
    return mu


def negative_index(M):
    """Number of negative eigenvalues of a nonsingular symmetric matrix whose leading minors are all nonzero
    (Jacobi: the sign changes of 1, D_1, ..., D_n); None when a leading minor vanishes."""
    prev, neg = Fr(1), 0
    for k in range(1, len(M) + 1):
        d = det([r[:k] for r in M[:k]])
        if d == 0:
            return None
        neg += (d < 0) != (prev < 0)
        prev = d
    return neg


def c_base_point(broken=False):
    """Proposition 5.4.7 on finite models.  At base u the atoms are Y = X/(1 - u X).  Tower 0 (weights m Y) has one
    negative direction for each real atom with u X > 1 and one for each conjugate pair; tower 1 (weights m Y^2) has one
    for each conjugate pair and none else, at every u.  Dilation: Y(X/k^2, u) = Y(X, u/k^2)/k^2.
    Twin: tower 1 predicted to move with the base point as tower 0 does."""
    models = [
        ([(Fr(1), 1), (Fr(1, 4), 1)], []),
        ([(Fr(1), 2), (Fr(1, 3), 1), (Fr(1, 7), 3)], []),
        ([(Fr(1, 2), 1), (Fr(1, 5), 1), (Fr(1, 9), 2), (Fr(1, 20), 1)], []),
        ([(Fr(1), 1), (Fr(1, 4), 1)], [((Fr(1, 3), Fr(1, 5)), 1)]),
        ([(Fr(1, 2), 1)], [((Fr(0), Fr(1)), 1), ((Fr(1, 6), Fr(1, 2)), 2)]),
        ([], [((Fr(0), Fr(1)), 1)]),
    ]
    bases = [Fr(0), Fr(1, 2), Fr(3, 2), Fr(5, 2), Fr(7, 2), Fr(6), Fr(8), Fr(13), Fr(30)]
    used = 0
    for real_atoms, pairs in models:
        n = len(real_atoms) + 2 * len(pairs)
        for u in bases:
            if any(u * X == 1 for X, _ in real_atoms):
                continue
            mu = base_point_moments(real_atoms, pairs, u, 2 * n + 1)
            t0 = negative_index([[mu[i + j] for j in range(n)] for i in range(n)])
            t1 = negative_index([[mu[i + j + 1] for j in range(n)] for i in range(n)])
            if t0 is None or t1 is None:
                continue
            below = sum(1 for X, _ in real_atoms if u * X > 1)
            if t0 != below + len(pairs) or t1 != (below + len(pairs) if broken else len(pairs)):
                return False
            used += 1
    # the dilation law, as an identity of rational functions on a grid
    for X in (Fr(1), Fr(1, 4), Fr(2, 7)):
        for k in (2, 3, 5):
            for u in (Fr(0), Fr(1, 2), Fr(5, 2)):
                if (X / k ** 2) / (1 - u * X / k ** 2) != (X / (1 - (u / k ** 2) * X)) / k ** 2:
                    return False
    c_base_point.used = used
    return used >= 40


def _h_mul(a, b):
    out = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def _h_der(a):
    return [k * a[k] for k in range(1, len(a))] or [Fr(0)]


def heat_poly(f, tau):
    """f_tau = exp(-tau d^2/dx^2) f, for a polynomial f (coefficients low to high)."""
    out, term, k = [Fr(0)] * len(f), f[:], 0
    while any(term):
        for i, v in enumerate(term):
            out[i] += v
        k += 1
        term = [(-tau) * v / k for v in _h_der(_h_der(term))]
        term += [Fr(0)] * (len(f) - len(term))
        if len(_h_der(_h_der(f))) == 0:
            break
    return out


def in_z(f):
    assert all(f[k] == 0 for k in range(1, len(f), 2)), "even polynomials only"
    return f[0::2]


def _h_ev(a, x):
    v = Fr(0)
    for c in reversed(a):
        v = v * x + c
    return v


def _h_rem(a, b):
    a = a[:]
    while len(a) >= len(b) and any(a):
        if a[-1] == 0:
            a.pop(); continue
        f = a[-1] / b[-1]
        for i in range(len(b)):
            a[len(a) - len(b) + i] -= f * b[i]
        a.pop()
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [Fr(0)]


def sturm_count(q, lo=None, hi=None):
    """Number of distinct real roots of q in (lo, hi]; None = -infinity / +infinity."""
    chain = [q, _h_der(q)]
    while any(chain[-1]) and len(chain[-1]) > 1:
        chain.append([-v for v in _h_rem(chain[-2], chain[-1])])
    if not any(chain[-1]):
        chain.pop()
    def var(x):
        if x is None:
            raise ValueError
        s = [_h_ev(p, x) for p in chain]
        s = [v for v in s if v != 0]
        return sum(1 for i in range(len(s) - 1) if (s[i] < 0) != (s[i + 1] < 0))
    def var_inf(sign):
        s = [(p[-1] if sign > 0 or (len(p) - 1) % 2 == 0 else -p[-1]) for p in chain]
        s = [v for v in s if v != 0]
        return sum(1 for i in range(len(s) - 1) if (s[i] < 0) != (s[i + 1] < 0))
    a = var_inf(-1) if lo is None else var(lo)
    b = var_inf(+1) if hi is None else var(hi)
    return a - b


def towers_at(q, z0):
    """Negative indices of the two Hankel towers of q at base z0, from the Taylor coefficients of q at z0 alone:
    -(q'/q)(z0 + w) = sum_k s_k w^k, towers (s_(i+j)) and (s_(i+j+1)) of size deg q."""
    n = len(q) - 1
    c = q[:]                                   # shift to w = z - z0 by repeated synthetic division
    for i in range(n):
        for j in range(n - 1, i - 1, -1):
            c[j] += z0 * c[j + 1]
    s = []
    for k in range(2 * n + 1):
        ck1 = c[k + 1] if k + 1 <= n else Fr(0)
        s.append((-(k + 1) * ck1 - sum(s[i] * (c[k - i] if k - i <= n else Fr(0)) for i in range(k))) / c[0])
    t0 = negative_index([[s[i + j] for j in range(n)] for i in range(n)])
    t1 = negative_index([[s[i + j + 1] for j in range(n)] for i in range(n)])
    return t0, t1


def _h_predicted(q, z0):
    n = len(q) - 1
    real = sturm_count(q)
    pairs = (n - real) // 2
    return pairs + sturm_count(q, None, z0), pairs


def c_heat_towers(broken=False):
    """Proposition 5.5.3 on polynomial heat flows.  (a) at every (z0, tau): tower 1 = number of conjugate pairs of
    z-zeros, tower 0 = that + number of real z-zeros below z0, both read from Taylor coefficients at z0.
    (b) through an m-fold meeting at z* (backward in tau): tower 1 rises by floor(m/2); tower 0 rises by floor(m/2)
    if z* > z0 and falls by floor(m/2) if z* < z0.  Twin: tower 0 predicted to rise on both sides."""
    one = [Fr(-1), Fr(0), Fr(1)]               # x^2 - 1
    def power(p, m):
        out = [Fr(1)]
        for _ in range(m):
            out = _h_mul(out, p)
        return out
    models = [   # (f at tau = 0, m, z*): an m-fold meeting at x = +-1, other zeros simple and far
        (_h_mul(power(one, 2), [Fr(-16), Fr(0), Fr(1)]), 2, Fr(1)),
        (_h_mul(power(one, 2), _h_mul([Fr(-9), Fr(0), Fr(1)], [Fr(-36), Fr(0), Fr(1)])), 2, Fr(1)),
        (_h_mul(power(one, 3), [Fr(-25), Fr(0), Fr(1)]), 3, Fr(1)),
        (_h_mul(power(one, 4), [Fr(-49), Fr(0), Fr(1)]), 4, Fr(1)),
        (_h_mul(power([Fr(-4), Fr(0), Fr(1)], 2), [Fr(-1, 4), Fr(0), Fr(1)]), 2, Fr(4)),
    ]
    eps = Fr(1, 1000)
    used = jumps = 0
    for f, m, zs in models:
        for z0 in (Fr(1, 10), Fr(1, 2), Fr(2), Fr(3), Fr(6), Fr(12), Fr(30)):
            got = {}
            for tau in (eps, -eps):
                q = in_z(heat_poly(f, tau))
                if _h_ev(q, z0) == 0:
                    break
                t = towers_at(q, z0)
                if None in t or t != _h_predicted(q, z0):
                    return False
                got[tau] = t
                used += 1
            if len(got) < 2:
                continue
            d0, d1 = got[-eps][0] - got[eps][0], got[-eps][1] - got[eps][1]
            beyond = zs > z0
            want0 = (m // 2) if (beyond or broken) else -(m // 2)
            if d1 != m // 2 or d0 != want0:
                return False
            jumps += 1
    c_heat_towers.used = (used, jumps)
    return used >= 50 and jumps >= 25


_CZ = (Fr(0), Fr(0))


def _cq(x, y=0):
    return (Fr(x), Fr(y))


def _cadd(a, b): return (a[0] + b[0], a[1] + b[1])
def _csub(a, b): return (a[0] - b[0], a[1] - b[1])
def _cmul2(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def _cconj(a): return (a[0], -a[1])
def _cdiv(a, b):
    d = b[0] * b[0] + b[1] * b[1]
    return ((a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d)


def _cpev(p, w):
    v = _CZ
    for coef in reversed(p):
        v = _cadd(_cmul2(v, w), (coef, Fr(0)))
    return v


def pick_matrix(f, pts):
    """[(S(w_a) - conj S(w_b)) / (w_a - conj w_b)] for S = -f'/f, exact Gaussian rationals."""
    df = _h_der(f)
    S = [_cdiv(_csub(_CZ, _cpev(df, w)), _cpev(f, w)) for w in pts]
    return [[_cdiv(_csub(S[a], _cconj(S[b])), _csub(pts[a], _cconj(pts[b]))) for b in range(len(pts))] for a in range(len(pts))]


def _cdet(M):
    M = [r[:] for r in M]; n = len(M); d = (Fr(1), Fr(0))
    for k in range(n):
        p = next((i for i in range(k, n) if M[i][k] != _CZ), None)
        if p is None:
            return _CZ
        if p != k:
            M[k], M[p] = M[p], M[k]; d = _csub(_CZ, d)
        d = _cmul2(d, M[k][k])
        for i in range(k + 1, n):
            fct = _cdiv(M[i][k], M[k][k])
            for j in range(k, n):
                M[i][j] = _csub(M[i][j], _cmul2(fct, M[k][j]))
    return d


def hermitian_negative_index(M):
    """Sign changes of 1, D_1, ..., D_n (leading minors of a Hermitian matrix are real); None if one vanishes."""
    prev, neg = Fr(1), 0
    for k in range(1, len(M) + 1):
        d = _cdet([r[:k] for r in M[:k]])
        assert d[1] == 0
        if d[0] == 0:
            return None
        neg += (d[0] < 0) != (prev < 0)
        prev = d[0]
    return neg


def from_roots(real, pairs):
    """f = prod (x - r)^m * prod ((x - a)^2 + b^2)^m; returns f, number of distinct zeros, number of conjugate pairs."""
    f = [Fr(1)]
    for r, m in real:
        for _ in range(m):
            f = _h_mul(f, [-Fr(r), Fr(1)])
    for (a, b), m in pairs:
        for _ in range(m):
            f = _h_mul(f, [Fr(a) * a + Fr(b) * b, -2 * Fr(a), Fr(1)])
    return f, len(real) + 2 * len(pairs), len(pairs)


def c_pick_form(broken=False):
    """Proposition 5.5.4.  For n >= (number of distinct zeros) points in the upper half-plane the Pick matrix of
    -f'/f has exactly as many negative eigenvalues as f has conjugate pairs of nonreal zeros, whatever the points;
    for an even f = q(x^2) that number is the sum of the two tower indices of q at base point 0.
    Twin: tower 1 alone predicted to carry the count."""
    models = [
        ([(0, 1)], [((0, 1), 1)]),                       # x^3 + x: Laguerre holds on the whole axis, one pair
        ([], [((0, 1), 1)]),
        ([(1, 1), (-1, 1), (3, 2)], []),
        ([(1, 1), (-1, 1)], [((0, 2), 1)]),              # even: a pair on the imaginary axis
        ([(2, 1), (-2, 1)], [((1, 1), 1), ((-1, 1), 1)]),  # even: one conjugate pair in z = x^2
        ([(1, 2), (5, 1)], [((3, 2), 2)]),
        ([], [((0, 1), 1), ((0, 3), 1)]),                # even: two pairs on the imaginary axis
        ([(1, 1), (-1, 1)], [((0, 1), 1), ((2, 1), 1), ((-2, 1), 1)]),
    ]
    grids = [
        [_cq(Fr(1, 3) + k, Fr(1, 2) + Fr(k, 7)) for k in range(-4, 6)],
        [_cq(Fr(-7, 2) + Fr(3 * k, 4), Fr(2, 5) + Fr((k * k) % 5, 3)) for k in range(10)],
        [_cq(Fr(k, 9), Fr(1 + k, 4)) for k in range(10)],
    ]
    used = even_used = 0
    for real, pairs in models:
        f, d, P = from_roots(real, pairs)
        even = all(f[k] == 0 for k in range(1, len(f), 2))
        for pts in grids:
            for n in (d, d + 1):
                idx = hermitian_negative_index(pick_matrix(f, pts[:n][:d])) if n == d else None
                if n > d:
                    continue                                # singular beyond d points: rank d (asserted below)
                if idx is None:
                    continue
                want = P
                if even:
                    t0, t1 = towers_at(in_z(f), Fr(0)) if in_z(f)[0] != 0 else (None, None)
                    if t0 is not None:
                        if t0 + t1 != P:
                            return False
                        even_used += 1
                        if broken:
                            want = t1
                if idx != want:
                    return False
                used += 1
            if _cdet(pick_matrix(f, pts[:d + 1])) != _CZ:   # d + 1 points: the form has rank d
                return False
            if d >= 2:                                    # fewer points than zeros: never more than P negative directions
                few = hermitian_negative_index(pick_matrix(f, pts[:d - 1]))
                if few is not None and few > P:
                    return False
    c_pick_form.used = (used, even_used)
    return used >= 20 and even_used >= 8


CHECKS = [
    ("P1a", c_factorization, "full Hankel determinant = product of the two tower determinants (sizes ceil, floor)"),
    ("P1b", c_norms, "pi_n is orthogonal, of parity (-1)^n, with norm h_n = pivots of towers 0 and 1 taken alternately"),
    ("P1c", c_last_polynomial, "the chain of a finite measure ends at pi_(2M), which vanishes on the atoms"),
    ("P1d", c_square_split, "the square of the chain splits over even and odd sites into the Jacobi matrices of the two towers"),
    ("R2", c_s_fraction, "Stieltjes continued fraction with coefficients b_n = Stieltjes transform of the even half"),
    ("T3i", c_q_parity_sum, "q_n = Y^(1+s) u^T H^-1 u is the sum of site populations of parity n - 1 below n"),
    ("T3ii", c_site_is_two_bonds, "f_n + f_(n+1) = a^2 pi_n(a)^2 / h_n, f_1 = s_0"),
    ("T3iii", c_flux_is_increment, "q_n - q_(n-1) = f_n and q_n = sum of the fluxes"),
    ("T3iii+", c_christoffel_sum, "q_n + q_(n-1) = a^2 K_n(a,a); alternating sum = Christoffel-Darboux at (a,-a)"),
    ("T3iv", c_determinant_update, "tower determinant after removing the unit pair = determinant times (1 - q_n)"),
    ("C4", c_isolated_reversals, "a negative flux is isolated and both neighbours exceed their site populations"),
    ("T5", c_sturm, "negative fluxes through order n = zeros of pi_n above a (independent Sturm chain)"),
    ("T6", c_count_atoms, "reversals never exceed, and at the end equal, the number of atoms above a"),
    ("P7abc", c_step, "step and the order at which each tower fails, against exact leading minors"),
    ("P7d", c_no_step_on_atom, "no step when the removed unit pair sits on an atom of unit weight"),
    ("P7e", c_parity_towers, "each parity tower is nondecreasing (q_(k+2) - q_k = s_(k+1)); the other tower's order read from the "
                             "site populations; past n* one of two consecutive q is >= 1"),
    ("P8a", c_second_kind, "second-kind polynomials and the Wronskian pi_(n-1) rho_n - pi_n rho_(n-1) = h_(n-1)"),
    ("P8b", c_reciprocal_partial, "sum of reciprocal fluxes through n = rho_n(a) / (a pi_n(a))"),
    ("T15rec", c_moment_recursion, "(k+1) e_(k+1) = sum (-1)^i mu_i e_(k-i) returns the power sums from the coefficients alone, either sign of X"),
    ("T9/T15i", c_reciprocal_total, "sum of all reciprocal fluxes = (1/a) Stieltjes transform, masses (multiplicities) included"),
    ("P10a", c_gauss_node, "at a zero of pi_n: q_(n-1) = q_n = (z^2/2) / Gauss weight"),
    ("P10d/T15iii", c_node_masses, "sum of z^2 over nodes = 2 sum b_k; sum of all b_k = sum x_j^2; equals h_0 only for unit weights"),
    ("P10c/T15iv", c_truncated_determinant, "det(I - z J_n) by recurrence; at the end prod (1 - z^2 x_j^2), each atom once"),
    ("T11a", c_site_cut, "site-cut count K = z_n + t_n + g_n and the remaining reciprocal flux"),
    ("T11b", c_site_weights, "site-n spectral weights: pair weight 2 w_j P_n(x_j)^2 sums to 1 (single residue is half)"),
    ("C12a", c_first_site_zero, "numerator of the reciprocal-flux total = characteristic polynomial of the chain without its first site"),
    ("C12b", c_cauchy_schwarz, "above the support: all fluxes positive and step <= ceil(sqrt(L))"),
    ("T15v", c_resolvent_trace, "resolvent trace of the even block = sum 1/(X0 - x_j^2), each atom once"),
    ("M1", c_multiplicity_meter, "multiplicity is a mass: sum-rule defect = sum (m_j - 1) x_j^2; q at an atom, full order, both towers = 1 / m_j"),
    ("M2", c_multiplicity_forms, "reciprocal fluxes count multiplicity, the trace form counts each atom once; det(I - J/a) is the distinct product"),
    ("R16", c_partial_products, "coefficients of prod(1 + X_j z)/(1 + Y z) are (-Y)^k times partial sums of prod(1 - X_j/Y)"),
    ("B17", c_base_point, "base point u: tower 0 gains one negative direction per real atom with uX > 1, tower 1 none; a conjugate pair counts once in each; dilation moves u to u/k^2"),
    ("H18", c_heat_towers, "heat flow: through an m-fold meeting tower 1 rises by floor(m/2); tower 0 rises by it if the meeting is beyond the base point and falls by it if behind"),
    ("K19", c_pick_form, "the unsplit pointwise form: with as many points as zeros its negative index is the number of conjugate pairs, whatever the points; for even f it is the sum of the two tower indices at base point 0"),
]

if __name__ == "__main__":
    for tag, fn, msg in CHECKS:
        report(tag, fn(False), fn(True), msg)
    st = getattr(c_step, "counts", None)
    sc = getattr(c_site_cut, "counts", None)
    if st:
        print(f"   P7abc detail: {st[0]} places with a step; towers fail at consecutive orders at {st[1]}, apart at {st[2]}"
              f" (orders between the two failures, where the second is within the chain: {st[3]})")
    pt = getattr(c_parity_towers, "counts", None)
    if pt:
        print(f"   P7e detail: {pt[0]} (chain, place) cases; orders from n* to the other tower's failure {pt[1]}; "
              f"{pt[2]} cases fail later than n* + 1")
    mm = getattr(c_multiplicity_meter, "counts", None)
    if mm:
        print("   M1 detail: sum-rule defect " + "; ".join(f"{d} at multiplicities {', '.join(str(m) for m in ms)}" for ms, d in mm.items()))
    if sc:
        print(f"   T11a detail: {sc[0]} place-order combinations; site bit 1 at {sc[1]}")
    # The smallest chain, worked in the text: unit masses at +1 and -1.  h_0 = h_1 = 2, so a probe at a has
    # f_1 = a^2/2 and f_2 = a^2 (a^2 - 1)/2: the second flux is negative exactly when the probe is below the mass
    # (one reversal, one mass above), and probing at the mass itself gives q_1 = q_2 = 1/2 < 1: nothing fails.
    ONE = Chain([Fr(1)], [Fr(1)])
    assert ONE.h[:2] == [2, 2]
    for a in (Fr(1, 3), Fr(1, 2), Fr(9, 10), Fr(1), Fr(11, 10), Fr(2)):
        f, s = ONE.flux(a), ONE.site(a)
        assert f[1] == a * a / 2 == s[0] and f[2] == a * a * (a * a - 1) / 2 and f[1] + f[2] == s[1]
        assert (f[2] < 0) == (a < 1) == (ONE.K(a) == 1) and (roots_above(ONE.pi[2], a) == 1) == (a < 1)
        assert ONE.q_hankel(a, 1) == f[1] and ONE.q_hankel(a, 2) == f[1] + f[2]
    assert ONE.q_hankel(Fr(1), 1) == ONE.q_hankel(Fr(1), 2) == Fr(1, 2)
    # Proposition 5.4.1 on the same chain: every even moment is 2.  The matrix of all moments of size 2 is diag(2, 2),
    # determinant 4 = 2 * 2, one factor from each tower; at size 3 it is singular (the chain has ended);
    # pi_2 = t^2 - 1 = A_1(t^2) with A_1(x) = x - 1; the one link has b_1 = 1, so J = [[0, 1], [1, 0]] and J^2 = I.
    full = lambda m: [[(ONE.mu[(i + j) // 2] if (i + j) % 2 == 0 else Fr(0)) for j in range(m)] for i in range(m)]
    assert ONE.mu[:3] == [2, 2, 2] and full(2) == [[2, 0], [0, 2]] and det(full(2)) == 4 == ONE.D[0][1] * ONE.D[1][1]
    assert det(full(3)) == 0 == det(ONE.tower(0, 2)) and ONE.pi[2] == [Fr(-1), Fr(0), Fr(1)] and ONE.b[1] == 1
    assert matmul([[Fr(0), Fr(1)], [Fr(1), Fr(0)]], [[Fr(0), Fr(1)], [Fr(1), Fr(0)]]) == [[1, 0], [0, 1]]
    # Theorem 5.4.4 on the same chain.  (1) 2/a^2 + 2/(a^2 (a^2 - 1)) = 2/(a^2 - 1).  (2) the node 1 has Gauss weight 1:
    # by weight 2/(a^2 - 1), by position 1/(a^2 - 1), and 2*1 - 1^2 = 1 = h_0 - b_1.  (3) cut at site 1: no zero of pi_1
    # above a positive probe, nothing to the right, G_1 = a/(a^2 - 1), and the bit [G_1 < 0] is the whole count.
    assert ONE.b[1] == 1 and 2 * ONE.w[0] - ONE.x[0] ** 2 == 1 == ONE.h[0] - ONE.b[1]
    for a in (Fr(1, 3), Fr(1, 2), Fr(9, 10), Fr(11, 10), Fr(2)):
        f = ONE.flux(a)
        assert 1 / f[1] + 1 / f[2] == 2 / (a * a - 1) == pev(ONE.rho[2], a) / (a * pev(ONE.pi[2], a))
        assert (a / 2) * pev(pderiv(ONE.pi[2]), a) / pev(ONE.pi[2], a) - 1 == 1 / (a * a - 1)
        assert green(ONE, 1, a) == a / (a * a - 1) == a * pev(ONE.pi[1], a) ** 2 / ONE.h[1] / f[2]
        assert roots_above(ONE.pi[1], a) == 0 and right_block_count(ONE, 1, a) == 0
        assert ONE.K(a) == (1 if green(ONE, 1, a) < 0 else 0)
    # Theorem 5.4.3(1) by Law 4, as the text now proves it: eliminating the sites of a - J_n in order gives pivots
    # d_k = pi_k(a)/pi_(k-1)(a), and the number of negative pivots is the number of zeros of pi_n above a.
    # The matrix is eliminated here as a matrix (monic form: a on the diagonal, -1 above, -b_k below; same pivots).
    n_piv = 0
    for ch in POSITIVE.values():
        for a in PROBES:
            if a in ch.x or not nonvanishing(ch, a):
                continue
            n = 2 * ch.M
            Mx = [[(a if i == j else (Fr(-1) if j == i + 1 else (-ch.b[i] if j == i - 1 else Fr(0)))) for j in range(n)] for i in range(n)]
            piv = []
            for k in range(n):
                piv.append(Mx[k][k])
                if k + 1 < n:
                    f_el = Mx[k + 1][k] / Mx[k][k]
                    for j in range(k, n):
                        Mx[k + 1][j] -= f_el * Mx[k][j]
            assert piv == [pev(ch.pi[k], a) / pev(ch.pi[k - 1], a) for k in range(1, n + 1)]
            assert sum(1 for d in piv if d < 0) == roots_above(ch.pi[n], a) == sum(1 for v in ch.flux(a)[1:] if v < 0)
            n_piv += 1
    assert n_piv > 40
    print(f"   Theorem 5.4.3(1) by elimination: pivots of a - J are pi_k(a)/pi_(k-1)(a) and their negatives count the zeros above a ({n_piv} chain-probe pairs)")
    print("   the smallest chain (unit masses at +1 and -1): fluxes, the one reversal below the mass, no failure at the mass, "
          "and the three parts of Theorem 5.4.4, asserted")
    # Proposition 5.4.7, the smallest cases as the text gives them: X = 1 and 1/4 with unit masses.
    mu2 = base_point_moments([(Fr(1), 1), (Fr(1, 4), 1)], [], Fr(2), 4)
    assert mu2 == [Fr(-1, 2), Fr(5, 4), Fr(-7, 8), Fr(17, 16)]
    assert det([[mu2[0], mu2[1]], [mu2[1], mu2[2]]]) == Fr(-9, 8) and det([[mu2[1], mu2[2]], [mu2[2], mu2[3]]]) == Fr(9, 16)
    mu5 = base_point_moments([(Fr(1), 1), (Fr(1, 4), 1)], [], Fr(5), 4)
    assert mu5[0] == Fr(-5, 4) and det([[mu5[0], mu5[1]], [mu5[1], mu5[2]]]) == Fr(9, 64) and det([[mu5[1], mu5[2]], [mu5[2], mu5[3]]]) == Fr(9, 256)
    assert base_point_moments([], [((Fr(0), Fr(1)), 1)], Fr(0), 4) == [0, -2, 0, 2]
    assert base_point_moments([], [((Fr(0), Fr(1)), 1)], Fr(1), 4) == [-1, 0, Fr(1, 2), Fr(-1, 2)]
    assert (Fr(1) / 4) / (1 - Fr(1, 2) * Fr(1) / 4) == Fr(2, 7) and (Fr(1) / (1 - Fr(1, 2))) / 4 == Fr(1, 2)
    print(f"   Proposition 5.4.7: {c_base_point.used} (model, base point) cases; the smallest cases at u = 2 and u = 5 and the pair X = +-i at u = 0, 1, asserted")
    # Proposition 5.5.3, the smallest cases as the text gives them: f = (x^2 - 1)^2 at tau = +-1/8, and x^2 at tau = +-1/2.
    _sq = _h_mul([Fr(-1), Fr(0), Fr(1)], [Fr(-1), Fr(0), Fr(1)])
    _qp, _qm = in_z(heat_poly(_sq, Fr(1, 8))), in_z(heat_poly(_sq, Fr(-1, 8)))
    assert _qp == [Fr(27, 16), Fr(-7, 2), Fr(1)] and _qm == [Fr(11, 16), Fr(-1, 2), Fr(1)]
    assert sturm_count(_qp) == 2 and sturm_count(_qm) == 0
    assert towers_at(_qp, Fr(1, 2)) == (0, 0) and towers_at(_qm, Fr(1, 2)) == (1, 1)
    assert towers_at(_qp, Fr(3)) == (2, 0) and towers_at(_qm, Fr(3)) == (1, 1)
    _op, _om = in_z(heat_poly([Fr(0), Fr(0), Fr(1)], Fr(1, 2))), in_z(heat_poly([Fr(0), Fr(0), Fr(1)], Fr(-1, 2)))
    assert _op == [Fr(-1), Fr(1)] and _om == [Fr(1), Fr(1)]
    assert towers_at(_op, Fr(3)) == towers_at(_om, Fr(3)) == (1, 0) and towers_at(_op, Fr(0)) == (0, 0) and towers_at(_om, Fr(0)) == (1, 0)
    print(f"   Proposition 5.5.3: {c_heat_towers.used[0]} (model, base point, time) cases and {c_heat_towers.used[1]} meetings crossed; (x^2 - 1)^2 at tau = +-1/8 and x^2 at tau = +-1/2, asserted")
    # Proposition 5.5.4, the case the text gives: f = x^3 + x.  One point reads a positive number at i/2 and at 2 + i;
    # the three points 2 + i, -2 + i, i/2 have leading minors 9/20, -41/400, -289/900: one negative direction.
    _f3, _d3, _P3 = from_roots([(0, 1)], [((0, 1), 1)])
    assert _f3 == [0, 1, 0, 1] and (_d3, _P3) == (3, 1)
    assert pick_matrix(_f3, [_cq(0, Fr(1, 2))])[0][0] == (Fr(4, 3), 0) and pick_matrix(_f3, [_cq(2, 1)])[0][0] == (Fr(9, 20), 0)
    _M3 = pick_matrix(_f3, [_cq(2, 1), _cq(-2, 1), _cq(0, Fr(1, 2))])
    assert [_cdet([r[:k] for r in _M3[:k]]) for k in (1, 2, 3)] == [(Fr(9, 20), 0), (Fr(-41, 400), 0), (Fr(-289, 900), 0)]
    assert hermitian_negative_index(_M3) == 1
    _fe, _de, _Pe = from_roots([(1, 1), (-1, 1)], [((0, 2), 1)])
    assert _Pe == 1 and towers_at(in_z(_fe), Fr(0)) == (1, 0)
    print(f"   Proposition 5.5.4: {c_pick_form.used[0]} (polynomial, point set) cases, {c_pick_form.used[1]} of them even with the tower sum compared; x^3 + x at one point and at three, asserted")
    print(f"{sum(RESULTS)} of {len(RESULTS)} checks pass (each = statement holds and its broken twin fails)")
    if all(RESULTS):
        print("ALL EXACT CHECKS PASSED")
        sys.exit(0)
    sys.exit(1)
