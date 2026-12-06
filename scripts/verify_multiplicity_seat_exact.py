#!/usr/bin/env python3
"""Where a zero's multiplicity lives on the chain: exact checks (section 5, item 7).

A scalar Jacobi chain has simple spectrum, so its operator lists each ordinate once.
The multiplicity m_j of an ordinate is the mass w_j = m_j x_j^2 / 2 that the first
site's spectral measure puts on the pair +-x_j, counted in units x_j^2 / 2.

On finite symmetric rational measures (the chain terminates, every limit is a finite sum):
  S1  the chain's eigenvalues are the DISTINCT atoms, whatever the multiplicities
  S2  h_0 - sum_n b_n = sum_j (m_j - 1) x_j^2          (sum-rule defect = excess multiplicity)
  S3  q at an atom, at full order, in both towers, equals 1 / m_j   (the multiplicity meter)
  S4  reciprocal fluxes summed = sum_j m_j x_j^2 / (a^2 - x_j^2)    (multiplicity kept: a first-site matrix element)
      while the unit-weight (trace) form gives sum_j x_j^2 / (a^2 - x_j^2)
  S5  E(-1/Y) = prod_distinct (1 - x_j^2 / a^2) * prod_j (1 - x_j^2 / a^2)^(m_j - 1)
Most have a failing twin (S1 and S5 are direct computations).  fractions.Fraction only.
"""
from fractions import Fraction as Fr
import sys

if not __debug__:
    raise SystemExit("verify_multiplicity_seat_exact.py: refusing to run under python -O")

FAILS, LINES = [], 0


def check(name, ok, detail=""):
    global LINES
    LINES += 1
    print(("PASS " if ok else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not ok:
        FAILS.append(name)


def solve(H, u):
    """Exact solution of H y = u (H square, nonsingular)."""
    n = len(H)
    A = [list(r) + [u[i]] for i, r in enumerate(H)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        A[c] = [x / A[c][c] for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                A[r] = [x - A[r][c] * y for x, y in zip(A[r], A[c])]
    return [A[i][n] for i in range(n)]


def det(H):
    n = len(H)
    A = [list(r) for r in H]
    d = Fr(1)
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None:
            return Fr(0)
        if p != c:
            A[c], A[p] = A[p], A[c]
            d = -d
        d *= A[c][c]
        for r in range(c + 1, n):
            f = A[r][c] / A[c][c]
            A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return d


def chain(atoms):
    """atoms: list of (x_j, m_j), x_j > 0 distinct.  Weights w_j = m_j x_j^2 / 2 on +-x_j.
    Returns (h, b, pis) for the zero-diagonal chain, through its last nonzero pivot."""
    N = len(atoms)
    mu = lambda k: sum(m * (x * x) ** (k + 1) for x, m in atoms)          # even moments
    tower = lambda s, n: [[mu(i + j + s) for j in range(n)] for i in range(n)]
    D = {(s, n): (Fr(1) if n == 0 else det(tower(s, n))) for s in (0, 1) for n in range(N + 1)}
    h = []
    for n in range(2 * N):
        s, k = n % 2, n // 2
        h.append(D[(s, k + 1)] / D[(s, k)])
    b = [None] + [h[n] / h[n - 1] for n in range(1, 2 * N)]
    pis = [[Fr(1)], [Fr(0), Fr(1)]]
    for m in range(1, 2 * N):
        nxt = [Fr(0)] + pis[m]                                           # t * pi_m
        prev = pis[m - 1] + [Fr(0)] * (len(nxt) - len(pis[m - 1]))
        pis.append([x - b[m] * y for x, y in zip(nxt, prev)])
    return h, b, pis, mu, tower


def pval(p, t):
    r = Fr(0)
    for c in reversed(p):
        r = r * t + c
    return r


def run(atoms, label):
    N = len(atoms)
    h, b, pis, mu, tower = chain(atoms)
    top = pis[2 * N]
    # S1
    check(f"S1 [{label}] the terminating polynomial vanishes exactly at the distinct atoms",
          all(pval(top, x) == 0 for x, _ in atoms) and len(top) == 2 * N + 1)
    # S2
    defect = h[0] - sum(b[1:])
    excess = sum((m - 1) * x * x for x, m in atoms)
    check(f"S2 [{label}] h_0 - sum b_n = sum (m_j - 1) x_j^2", defect == excess,
          f"defect = {defect}")
    # S3
    ok = True
    for x, m in atoms:
        Y = x * x
        u = [Y ** i for i in range(N)]
        for s in (0, 1):
            y = solve(tower(s, N), u)
            q = Y ** (1 + s) * sum(a * c for a, c in zip(u, y))
            ok &= q == Fr(1, m)
    check(f"S3 [{label}] q at each atom, full order, both towers = 1 / m_j", ok)
    # S4
    a = Fr(7, 3)
    hprev, tot = None, Fr(0)
    for k in range(1, 2 * N + 1):
        if k < 2 * N:
            fk = a * pval(pis[k], a) * pval(pis[k - 1], a) / h[k - 1]
            tot += 1 / fk
    # full reciprocal sum through the last bond, plus the terminating term via rho/pi:
    weighted = sum(m * x * x / (a * a - x * x) for x, m in atoms)
    unit = sum(x * x / (a * a - x * x) for x, _ in atoms)
    # rho_{2N}/(a pi_{2N}) computed directly as the Stieltjes transform of the finite measure:
    # sum_{k<=2N} 1/f_k = (1/a) int dtau/(a - t) = weighted
    f_last = a * pval(pis[2 * N], a) * pval(pis[2 * N - 1], a) / h[2 * N - 1]
    tot += 1 / f_last
    check(f"S4 [{label}] reciprocal fluxes sum to the multiplicity-weighted form", tot == weighted)
    # trace form: -(T/2) D'/D with D = prod_distinct (1 - x^2 T^2/4pi^2) is `unit` at a = 2pi/T
    check(f"S4 [{label}] and differ from the unit-weight (trace) form by the excess",
          weighted - unit == sum((m - 1) * x * x / (a * a - x * x) for x, m in atoms))
    # S5
    full = Fr(1)
    for x, m in atoms:
        full *= (1 - x * x / (a * a)) ** m
    distinct = Fr(1)
    for x, _ in atoms:
        distinct *= 1 - x * x / (a * a)
    chain_det = pval(top, a) / a ** (2 * N)                              # det(I - J/a)
    extra = Fr(1)
    for x, m in atoms:
        extra *= (1 - x * x / (a * a)) ** (m - 1)
    check(f"S5 [{label}] det(I - J/a) is the distinct product; times the excess factor it is the full product",
          chain_det == distinct and chain_det * extra == full)
    return defect, tot, unit


if __name__ == "__main__":
    mult = [(Fr(1, 2), 2), (Fr(1, 3), 1), (Fr(1, 5), 3)]
    simple = [(Fr(1, 2), 1), (Fr(1, 3), 1), (Fr(1, 5), 1)]
    d_m, w_m, u_m = run(mult, "multiplicities 2,1,3")
    d_s, w_s, u_s = run(simple, "simple")
    check("twin: with simple atoms the defect is 0 and the two readings agree", d_s == 0 and w_s == u_s)
    check("twin: with a multiple atom the defect is positive and the readings differ", d_m > 0 and w_m != u_m)
    # twin for S3: a non-integer weight ratio is read off as a non-integer 'multiplicity'
    h, b, pis, mu, tower = chain([(Fr(1, 2), 1), (Fr(1, 3), 1)])
    odd = [(Fr(1, 2), Fr(3, 2)), (Fr(1, 3), 1)]
    h2, b2, pis2, mu2, tower2 = chain(odd)
    Y = Fr(1, 4)
    u = [Fr(1), Y]
    q = Y * sum(a * c for a, c in zip(u, solve(tower2(0, 2), u)))
    check("twin: the meter reads the weight ratio, integer or not (3/2 units gives q = 2/3)", q == Fr(2, 3))
    print(f"\n{LINES - len(FAILS)}/{LINES} exact checks passed")
    if FAILS:
        print("FAILED: " + ", ".join(FAILS))
        sys.exit(1)
    print("ALL EXACT CHECKS PASSED")
