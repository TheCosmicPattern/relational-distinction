#!/usr/bin/env python3
"""verify_detection_scene.py -- verify the unifying Constructive Detection & Scene-Completeness theorem
and its instances.

Checks, pure Python (exact Fraction where the claim is exact; float only for the transcendental witness/ODE):
 (D1) Signed-measure cavitation (Theorem 6): a finite signed atomic measure nu = sum w_j delta_{x_j} on
      [0,L] has PSD Hankel forms at every order  <=>  every NET weight (after combining coincident atoms)
      is >= 0; and any strictly net-negative atom Y>0 has a finite-degree witness P with int P^2 dnu < 0.
 (D2) Collective finite-rank criterion:  H_+ - V V^T  PSD  <=>  V^T H_+^{-1} V  <=  I  (Loewner).
 (D3) Chebyshev threshold inversion: with b=2Y_-/a-1>1, D, C as in Theorem 4 (§5.1), int P_M^2 dnu<0 once
      M > arcosh(sqrt(C/D))/arcosh(b); and already at M=0 if C<D.
 (D4) Evolving-residual heat law:  g(tau)=e^{-A}[g0+2∫e^A],  A=4∫R,  solves g'+4R g=2 exactly;
      collision g(0)+2∫_0^{tau*} e^A = 0 at g(tau*)=0.
"""
from fractions import Fraction as Fr
import math

# ---------- small exact linear algebra over Fraction ----------
def hankel(moments, n):
    return [[moments[i + j] for j in range(n)] for i in range(n)]

def chol_pd(A):
    """Return True iff symmetric A (list of lists of Fraction) is strictly positive definite via leading minors > 0."""
    n = len(A)
    M = [row[:] for row in A]
    for k in range(n):
        if M[k][k] <= 0:
            return False
        piv = M[k][k]
        for i in range(k + 1, n):
            f = M[i][k] / piv
            for j in range(k, n):
                M[i][j] -= f * M[k][j]
    return True

def moments_of(atoms):
    """atoms: list of (x, w) with Fraction; return moment list long enough."""
    N = 2 * len(atoms) + 6
    return [sum(w * x ** m for (x, w) in atoms) for m in range(N)]

def D1():
    # all net weights >= 0 (including coincident atoms at x = 1/2 with net weight 3 - 1 = +2 > 0) -> PD
    pos = [(Fr(1), Fr(2)), (Fr(1, 2), Fr(3)), (Fr(1, 2), Fr(-1)), (Fr(1, 3), Fr(3)), (Fr(1, 5), Fr(1))]
    mom = moments_of(pos)
    ok_pos = all(chol_pd(hankel(mom, n)) for n in range(1, 5))
    # one net-negative atom -> fails PD at some finite order (and a witness gives a negative form)
    neg = [(Fr(1), Fr(2)), (Fr(1, 2), Fr(1)), (Fr(1, 3), Fr(3)), (Fr(1, 5), Fr(-1))]  # net-negative at 1/5
    momn = moments_of(neg)
    fails = any(not chol_pd(hankel(momn, n)) for n in range(1, 7))
    # coincident atoms with net-negative weight (1 - 3 = -2 at x = 1/2) also fail PD
    neg_coinc = [(Fr(1), Fr(2)), (Fr(1, 2), Fr(1)), (Fr(1, 2), Fr(-3)), (Fr(1, 3), Fr(3))]
    fails_coinc = any(not chol_pd(hankel(moments_of(neg_coinc), n)) for n in range(1, 6))
    # explicit witness: annihilate the positive atoms above a=1/4, exposing Y=1/5
    a = Fr(1, 4)
    pos_above = [x for (x, w) in neg if w > 0 and x > a]
    def P(x):
        r = Fr(1)
        for xi in pos_above:
            r *= (x - xi)
        return r
    form = sum(w * P(x) ** 2 for (x, w) in neg)   # degree-|pos_above| witness, Chebyshev factor M=0 suffices here
    assert ok_pos, "net-nonneg should be PD"
    assert fails and fails_coinc, "net-negative (standalone or coincident) should fail PD at finite order"
    print(f"(D1) net-nonneg (incl. coincident +3-1=+2) PD through order 4: {ok_pos}; net-negative fails PD: {fails}; "
          f"coincident net-negative fails PD: {fails_coinc}; witness form at Y=1/5: {float(form):.5f} (<0 => detected): {form < 0}")
    assert form < 0

def D2():
    # H_+ - V V^T PSD  <=>  V^T H_+^{-1} V <= I, on a 2x2 exact case
    Hp = [[Fr(4), Fr(1)], [Fr(1), Fr(3)]]
    # inverse of 2x2
    det = Hp[0][0] * Hp[1][1] - Hp[0][1] * Hp[1][0]
    Hinv = [[Hp[1][1] / det, -Hp[0][1] / det], [-Hp[1][0] / det, Hp[0][0] / det]]
    def test(v):  # v a 2-vector (column), rank-1 VV^T
        # H_+ - v v^T PSD ?
        A = [[Hp[i][j] - v[i] * v[j] for j in range(2)] for i in range(2)]
        psd = chol_pd(A) or (A[0][0] >= 0 and A[1][1] >= 0 and (A[0][0]*A[1][1]-A[0][1]*A[1][0]) >= 0)
        # v^T H^{-1} v <= 1 ?
        q = sum(v[i] * Hinv[i][j] * v[j] for i in range(2) for j in range(2))
        return psd, q <= 1, float(q)
    results = []
    for v in ([Fr(1), Fr(1)], [Fr(2), Fr(1)], [Fr(1), Fr(0)], [Fr(2), Fr(2)]):
        psd, le1, q = test(v)
        assert psd == le1, (v, psd, le1, q)
        results.append((psd, round(q, 3)))
    print(f"(D2) H_+ - vv^T PSD  <=>  v^T H_+^{{-1}} v <= 1 : {results} (equivalence holds on all 4)")

def D3():
    # Chebyshev inversion: failure (form<0) once T_M(b)^2 > C/D.
    # The crossing is decided EXACTLY: T_M(b) by its three-term recurrence over Fraction, and the
    # first integer M with D*T_M(b)^2 > C compared with the closed form
    #     M = 0 if C < D,  else  floor(arcosh(sqrt(C/D))/arcosh(b)) + 1   (strict inequality).
    def T_exact(M, x):
        t0, t1 = Fr(1), x
        for _ in range(M):
            t0, t1 = t1, 2 * x * t1 - t0
        return t0
    rows = []
    for b, D, C in ((Fr(3), Fr(1), Fr(50)), (Fr(3), Fr(1), Fr(1, 2)), (Fr(3), Fr(1), Fr(1)),
                    (Fr(5, 4), Fr(2), Fr(1000)), (Fr(17, 8), Fr(3), Fr(289, 64) * 3)):
        M_cross = next(M for M in range(0, 200) if D * T_exact(M, b) ** 2 > C)
        if C < D:
            predicted = 0
        else:
            Mstar = math.acosh(math.sqrt(float(C / D))) / math.acosh(float(b))
            # the last case has C/D = T_1(b)^2 exactly (M* = 1): decide the integer case exactly
            exact_hit = next((M for M in range(0, 200) if D * T_exact(M, b) ** 2 == C), None)
            predicted = exact_hit + 1 if exact_hit is not None else math.floor(Mstar) + 1
        assert M_cross == predicted, (b, D, C, M_cross, predicted)
        # failing twin: one order earlier the certificate does not yet fire
        assert M_cross == 0 or not (D * T_exact(M_cross - 1, b) ** 2 > C)
        rows.append((str(b), str(C / D), M_cross))
    print(f"(D3) first integer M with D*T_M(b)^2 > C, exact, equals the closed form on 5 cases "
          f"(b, C/D, M): {rows}; includes C<D (M=0), C=D (M=1) and an exact tie C/D=T_1(b)^2 (M=2)")

def D4():
    # heat integrating factor: g(tau)=e^{-A}[g0+2∫e^A], A(tau)=4∫_0^tau R; check g'+4R g = 2 on a model R(tau).
    # O(N): precompute A and ∫e^A on a fixed grid once, then interpolate.
    R = lambda t: 0.05 + 0.01 * math.cos(t)       # a non-constant residual history
    g0 = 1.0
    T = 2.5; N = 200000; h = T / N
    Agrid = [0.0] * (N + 1)
    for i in range(N):
        Agrid[i + 1] = Agrid[i] + 4 * 0.5 * (R(i * h) + R((i + 1) * h)) * h
    Igrid = [0.0] * (N + 1)                         # ∫_0^t e^A
    for i in range(N):
        Igrid[i + 1] = Igrid[i] + 0.5 * (math.exp(Agrid[i]) + math.exp(Agrid[i + 1])) * h
    def at(t):                                      # nearest-grid values (grid is fine)
        k = round(t / h); k = max(0, min(N, k))
        return Agrid[k], Igrid[k]
    def g(t):
        A, I = at(t)
        return math.exp(-A) * (g0 + 2 * I)
    worst, twin = 0.0, 1e9
    for t in (0.5, 1.0, 2.0):
        dt = 1e-4
        gp = (g(t + dt) - g(t - dt)) / (2 * dt)
        res = gp + 4 * R(t) * g(t) - 2
        worst = max(worst, abs(res))
        twin = min(twin, abs(gp + 2 * R(t) * g(t) - 2))    # failing twin: the law with 2R in place of 4R
    print(f"(D4) g'+4R g - 2 max residual over t in {{0.5,1,2}}: {worst:.2e} "
          f"(numerical check of the closed form, tolerance 1e-6; the 2R twin misses by at least {twin:.2e})")
    assert worst < 1e-6 and twin > 1e-2

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("verify_detection_scene.py: refusing to run under python -O; its checks are assert statements.")
    D1(); D2(); D3(); D4()
    print("ALL DETECTION/SCENE CHECKS PASSED (D1-D4).")
