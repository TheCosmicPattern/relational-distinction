# -*- coding: utf-8 -*-
"""EXACT-RATIONAL certificate for the Theorem-A lift (companion to
an earlier floating-point version at 60 digits, not shipped).

Exact arithmetic is used here in place of ball/interval arithmetic to guard against float64 ill-conditioning of
the Hankel blocks.  Here every quantity is an EXACT rational:
  * native atoms t_j in {1,1/2,1/3,1/5,1/7}, weights 2 t_j  -> a_m = sum 2 t_j^{m+1} in Q;
  * tile multiplier C(s)=prod_{g in {2,3}} (1 - g^{-s}) at even integer s=2m+2 in Q;
  * the injected conjugate pair z = 2/5 +- i/4 enters only through its REAL rational power
    sums p_m = z^m + zbar^m  (recurrence p_m = 2a p_{m-1} - (a^2+b^2) p_{m-2}, a=2/5,b=1/4).
So the PD / indefinite verdicts are decided by EXACT leading principal minors (Sylvester)
and an EXACT LDL^T -- a certified sign with no conditioning and no rounding, strictly
stronger than an interval enclosure.  Scope: the finite N x N forms (not a continuum claim).

Importable: the primitives below are reused by developments_third.py G14 (counted check)."""
from fractions import Fraction as F
import os, sys

if not __debug__:
    raise SystemExit("verify_matrix_inverse_continuation_exact.py: refusing to run under python -O")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_obstruction_transfer_exact import inertia   # exact (n_plus, n_zero, n_minus), singular forms included

# ---------- exact symmetric LDL^T: M PD iff every pivot > 0 ----------
def ldl_pivots(M):
    """Return (pivots, ok). ok False if a zero pivot is hit (then use leading minors)."""
    n = len(M)
    L = [[F(0)] * n for _ in range(n)]
    d = [F(0)] * n
    piv = []
    for j in range(n):
        s = M[j][j] - sum(L[j][k] * L[j][k] * d[k] for k in range(j))
        d[j] = s
        piv.append(s)
        if s == 0:
            return piv, False
        L[j][j] = F(1)
        for i in range(j + 1, n):
            L[i][j] = (M[i][j] - sum(L[i][k] * L[j][k] * d[k] for k in range(j))) / s
    return piv, True

def leading_minors(M):
    """Exact leading principal minors via Bareiss fraction-free elimination on each k x k."""
    n = len(M)
    out = []
    for k in range(1, n + 1):
        A = [[M[i][j] for j in range(k)] for i in range(k)]
        sign, prev = 1, F(1)
        ok = True
        for p in range(k):
            if A[p][p] == 0:
                swap = next((r for r in range(p + 1, k) if A[r][p] != 0), None)
                if swap is None:
                    out.append(F(0)); ok = False; break
                A[p], A[swap] = A[swap], A[p]; sign = -sign
            for i in range(p + 1, k):
                for j in range(p + 1, k):
                    A[i][j] = (A[i][j] * A[p][p] - A[i][p] * A[p][j]) / prev
            prev = A[p][p]
        if ok:
            out.append(sign * A[k - 1][k - 1])
    return out

def is_PD(M):
    piv, ok = ldl_pivots(M)
    if ok:
        return all(p > 0 for p in piv), piv
    lm = leading_minors(M)
    return all(m > 0 for m in lm), lm

# ---------- exact moments ----------
def a_native(M, extra_pairsum=None):
    """a_m = sum_j 2 t_j^{m+1}  (+ p_m from an injected conjugate pair, if given)."""
    tj = [F(1), F(1, 2), F(1, 3), F(1, 5), F(1, 7)]
    out = []
    for m in range(M):
        v = sum(2 * t ** (m + 1) for t in tj)
        if extra_pairsum is not None:
            v += extra_pairsum[m]
        out.append(v)
    return out

def pair_powersums(a, b, M):
    """p_m = z^m + zbar^m for z=a+bi, exact rational recurrence."""
    r2 = a * a + b * b
    p = [F(2), 2 * a]
    while len(p) < M:
        p.append(2 * a * p[-1] - r2 * p[-2])
    return p[:M]

def C(s):
    return (1 - F(1, 2 ** s)) * (1 - F(1, 3 ** s))

def hankel(a, N):
    return [[a[i + j] for j in range(N)] for i in range(N)]

N_ATOMS = 5   # native measure {1,1/2,1/3,1/5,1/7}


def run_all():
    ok_all = True
    def check(name, cond):
        nonlocal ok_all
        ok_all = ok_all and bool(cond)
        print(f"[{'OK' if cond else 'FAIL'}] {name}")

    N = 6
    M = 2 * N

    print("=== E1. exact matrix identity H_N(a)=sum_k d(k)k^-2 D_k H_N(b) D_k reduces to a scalar ===")
    # entry (i,j): sum_k d(k) k^{-2-2i-2j} b_{i+j} = b_m / C(2m+2) with m=i+j, since
    # sum_{3-smooth k} d(k) k^{-s} = prod_g 1/(1-g^-s) = 1/C(s).  With b_m=C(2m+2)a_m this is a_m.
    # Exactly: C(s) * prod_g (sum_{j=0..Jg} g^{-js}) = prod_g (1 - g^{-(Jg+1)s}); gap is pure truncation.
    a = a_native(M); e1_ok = e1_twin = True
    b = [C(2 * m + 2) * a[m] for m in range(M)]
    for m in range(M):
        s = 2 * m + 2
        Jg = 40
        partial = F(1)
        for g in (2, 3):
            partial *= sum(F(1, g ** (j * s)) for j in range(Jg + 1))
        tail_complement = F(1)
        for g in (2, 3):
            tail_complement *= (1 - F(1, g ** ((Jg + 1) * s)))
        e1_ok = e1_ok and C(s) * partial == tail_complement               # exact: residual is only the truncation tail
        e1_twin = e1_twin and (1 + F(1, 2 ** s)) * partial != tail_complement   # twin: a wrong multiplier must fail
    check("scalar inverse identity 1/C(s)=sum d(k)k^-s exact up to an explicit truncation tail (all m<%d); a wrong multiplier is rejected (b_m/C(2m+2)=a_m holds by the definition of b)" % M, e1_ok and e1_twin)

    print("\n=== E2. RH-true native Hankel: PSD with EXACT rank = #atoms (exact leading minors) ===")
    # 5 atoms -> PD through order 5, EXACTLY singular at order 6 ('saturates at full rank', section 5).
    Ha = hankel(a, N)
    lm = leading_minors(Ha)
    print("  leading principal minors (exact):",
          [str(mm) if mm == 0 or mm.denominator < 10**4 else ("%.3e" % float(mm)) for mm in lm])
    check("native H(a): leading minors 1..%d strictly > 0 (PD -> every atom real/positive)" % N_ATOMS,
          all(lm[k] > 0 for k in range(N_ATOMS)))
    check("native H(a): leading minor %d EXACTLY 0 -> rank = #atoms = %d (full-rank saturation)" % (N_ATOMS + 1, N_ATOMS),
          lm[N_ATOMS] == 0)

    print("\n=== E3. the transfer itself, order by order: tile PSD at order N  =>  native PSD at order N ===")
    # This is step (i) of Theorem A and its contrapositive (Corollary A.2), tested on exact inertia.
    def n_minus(seq, NN):
        return inertia(hankel(seq, NN))[2]
    p = pair_powersums(F(2, 5), F(1, 4), M)
    a2 = a_native(M, extra_pairsum=p)                  # native with an off-line conjugate pair injected
    b2 = [C(2 * m + 2) * a2[m] for m in range(M)]      # its tile form
    viol = []
    for label, nat, til in (("no injection", a, b), ("pair injected", a2, b2)):
        for NN in range(1, N + 1):
            tile_psd, native_psd = n_minus(til, NN) == 0, n_minus(nat, NN) == 0
            if tile_psd and not native_psd:
                viol.append((label, NN))
    check("no order at which the tile form is PSD and the native form is not (both models, N<=%d)" % N, not viol)
    first_native = next((NN for NN in range(1, N + 1) if n_minus(a2, NN) > 0), None)
    first_tile = next((NN for NN in range(1, N + 1) if n_minus(b2, NN) > 0), None)
    print(f"  pair injected: native first indefinite at N={first_native}, tile first indefinite at N={first_tile}")
    check("with the pair injected the tile form is indefinite at an order <= the native one (same-order transfer)",
          first_native is not None and first_tile is not None and first_tile <= first_native)
    first_tile_clean = next((NN for NN in range(1, N + 1) if n_minus(b, NN) > 0), None)
    print(f"  no injection: native PSD at every order (5 real positive atoms); tile first indefinite at N={first_tile_clean}")
    check("without injection the native form is PSD at every order tested (the converse direction is NOT claimed)",
          all(n_minus(a, NN) == 0 for NN in range(1, N + 1)))

    print("\n=== E4. TEETH: inject conjugate pair z=2/5 +- i/4 -> native goes INDEFINITE at an exact order ===")
    first_bad = None
    for NN in range(2, N + 1):
        lmNN = leading_minors(hankel(a2, NN))
        neg_minor = any(x < 0 for x in lmNN)   # a strictly negative leading minor certifies NOT PSD
        if neg_minor and first_bad is None:
            first_bad = NN
        print(f"  N={NN}: some leading minor < 0 -> indefinite: {neg_minor}")
    check("off-line injection drives a leading minor strictly < 0 (exact certificate of indefiniteness)",
          first_bad is not None)
    check("failing twin: without the injection no leading minor is negative at any order",
          not any(x < 0 for NN in range(2, N + 1) for x in leading_minors(hankel(a, NN))))

    print("\n=== E5. failing twin for the transfer: a multiplier whose inverse has a negative coefficient ===")
    # C'(s) = 1 + 2^-s has inverse sum (-1)^j 2^-js: the combination is no longer nonnegative,
    # and the implication of E3 is not guaranteed.  We report whether it breaks on this model.
    bt = [(1 + F(1, 2 ** (2 * m + 2))) * a2[m] for m in range(M)]
    broke = [NN for NN in range(1, N + 1) if n_minus(bt, NN) == 0 and n_minus(a2, NN) > 0]
    print(f"  orders at which the signed-inverse 'tile' is PSD while the native form is not: {broke}")
    check("failing twin: with a signed inverse the implication of E3 breaks at some order (nonnegativity of d(k) is used)",
          bool(broke))

    print()
    print("ALL EXACT CHECKS PASSED" if ok_all else "SOME EXACT CHECKS FAILED")
    return ok_all


if __name__ == "__main__":
    import sys
    sys.exit(0 if run_all() else 1)
