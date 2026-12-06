#!/usr/bin/env python3
"""The bond flux of the whole chain, read three ways, and the census of the Gauss nodes.

Same chain as prct_flux_sexton.py (x_j = 2 pi / gamma_j, t P_n = beta_(n+1) P_(n+1) + beta_n P_(n-1), f_n = a beta_n
P_n(a) P_(n-1)(a)), here from the 700-digit cache whole_chain_hp_1300_70.json (a 1300- and a 1700-digit build agree in
all 700 stored digits at every n <= 139).

H. Reciprocal flux.  With Q_n the second-kind polynomials, beta_n (P_(n-1) Q_n - P_n Q_(n-1)) = 1, so
       sum_(k<=n) 1/f_k = Q_n(a) / (a P_n(a))  ->  (1/a) Integral dtau(t)/(a - t) = -(T/2) Xi'(T)/Xi(T),   T = 2 pi / a.
   The same bonds: summed = the staircase value q_n; reciprocals summed = the logarithmic derivative of Xi; signs
   counted = the number of ordinates below T.
I. Arithmetic cutoff.  Xi = A_N + B_N (prefix n <= N and tail n > N of the theta sum):
       Xi'/Xi = A_N'/A_N + W_N/(A_N Xi),   W_N = A_N B_N' - A_N' B_N = 4 Int Int_(u<v) Delta_N(u,v) k_T(u,v) du dv,
       Delta_N(u,v) = T_N(u) C_N(v) - C_N(u) T_N(v) > 0,   k_T(u,v) = v cos(Tu) sin(Tv) - u sin(Tu) cos(Tv).
J. Gauss weights.  At a zero z of P_n the three values q_(n-1), q_n, q_(n+1) coincide and equal
   (unit weight z^2/2) / (Gauss weight of the node).  Census over every node of every P_n, n <= 139.
K. Stretches where the step comes before the last reversal, their ends, and the exceptional intervals there.

Run:  python3 (with mpmath) -B prct_flux_whole.py
      about two minutes.  Prints only; writes nothing.
L. The size-one Toeplitz reading of the same removed atom (a second instrument on the same atom):
   coefficient k of prod_j (1 + X_j z)/(1 + Y z) is (-Y)^k times the k-th Taylor partial sum of Xi(T)/Xi(0) in T^2.
"""
import json
import os
import sys
import time

import mpmath as mp

FULL = len(sys.argv) > 1 and sys.argv[1] == "full"
HERE = os.path.dirname(os.path.abspath(__file__))
t0 = time.time()
out = []


def ok(tag, cond, msg):
    out.append(bool(cond))
    print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}", flush=True)


mp.mp.dps = 700
data = json.load(open(os.path.join(HERE, "whole_chain_hp_1300_70.json")))
h0 = mp.mpf(data["h0"])
bsq = [None] + [mp.mpf(v) for v in data["b"]]
NB = len(bsq) - 1
beta = [None] + [mp.sqrt(v) for v in bsq[1:]]
P0 = 1 / mp.sqrt(h0)
bf = [None] + [float(v) for v in beta[1:]]
P0f = float(P0)
mp.mp.dps = 70
NG = 40
gam = [None] + [mp.zetazero(j).imag for j in range(1, NG + 1)]
x = [None] + [2 * mp.pi / g for g in gam[1:]]
xf = [None] + [float(v) for v in x[1:]]
print(f"chain: beta_1 .. beta_{NB} at 700 digits; ordinates gamma_1 .. gamma_{NG}; setup {time.time() - t0:.0f}s", flush=True)


def a_of(K, r):
    lo = gam[K] if K >= 1 else mp.mpf(0)
    return 2 * mp.pi / (lo + r * (gam[K + 1] - lo))


def P_seq(a, upto):
    P = [P0, a * P0 / beta[1]]
    for n in range(1, upto):
        P.append((a * P[n] - beta[n] * P[n - 1]) / beta[n + 1])
    return P


def reading(a):
    P = P_seq(a, NB)
    f = [None] + [a * beta[n] * P[n] * P[n - 1] for n in range(1, NB + 1)]
    q = [mp.mpf(0)]
    for n in range(1, NB + 1):
        q.append(q[-1] + f[n])
    rev = [n for n in range(1, NB + 1) if f[n] < 0]
    nstar = next((n for n in range(1, NB + 1) if q[n] >= 1), None)
    return P, f, q, rev, nstar


def xi_logder(T):
    """Xi'(T)/Xi(T) for Xi(T) = xi(1/2 + iT)."""
    s = mp.mpf("0.5") + 1j * T
    v = 1 / s + 1 / (s - 1) - mp.log(mp.pi) / 2 + mp.digamma(s / 2) / 2 + mp.zeta(s, derivative=1) / mp.zeta(s)
    return (1j * v).real


# ------------------------------------------------------------------ H. reciprocal flux = logarithmic derivative of Xi
print("\nH. Sum of reciprocal bond fluxes against -(T/2) Xi'(T)/Xi(T)")
print("    K    r      T          sum_(n<=139) 1/f_n     -(T/2) Xi'/Xi          difference   last term 1/f_139")
worstH = mp.mpf(0)
worstTw = None
HF = 3          # predeclared: the difference may be at most 3 times the last retained term
for (K, rs) in [(0, "0.35"), (0, "0.70"), (1, "0.50"), (2, "0.50"), (3, "0.50"), (5, "0.30"), (6, "0.50"), (9, "0.50"),
                (12, "0.50"), (14, "0.50"), (14, "0.7055")]:
    a = a_of(K, mp.mpf(rs))
    T = 2 * mp.pi / a
    P, f, q, rev, nstar = reading(a)
    lhs = mp.fsum(1 / f[n] for n in range(1, NB + 1))
    rhs = -(T / 2) * xi_logder(T)
    d = abs(lhs - rhs)
    last = abs(1 / f[NB])
    print(f"   {K:2d}  {rs:>6s}  {mp.nstr(T, 9):>9s}   {mp.nstr(lhs, 15):>20s}  {mp.nstr(rhs, 15):>20s}   {mp.nstr(d, 3):>9s}   {mp.nstr(last, 3):>9s}")
    if K <= 9:
        worstH = max(worstH, d / (abs(rhs) + 1))
        T2 = T * (1 + mp.mpf(10) ** (-6))                      # twin: the same sum against Xi'/Xi at a height moved by 1e-6
        tw = abs(lhs + (T2 / 2) * xi_logder(T2)) / (abs(rhs) + 1)
        worstTw = tw if worstTw is None else min(worstTw, tw)
    floor = mp.mpf(10) ** (-60) * (1 + abs(rhs))        # working-precision floor (70 digits, sums of size up to 10^9)
    gov = "the last retained term" if HF * last > floor else "working precision (the tail is below it)"
    ok(f"H1[K={K},r={rs}]", d <= max(HF * last, floor),
       f"difference {mp.nstr(d, 3)} within {HF} x last term {mp.nstr(last, 3)} or the precision floor {mp.nstr(floor, 2)}; governed by {gov}")
ok("H2", worstH < mp.mpf(10) ** (-60), f"for K <= 9 the two sides agree to {mp.nstr(worstH, 3)} (relative; working precision 70 digits)")
ok("H2-twin", worstTw > mp.mpf(10) ** 3 * worstH, f"failing twin rejected - against Xi'/Xi read at a height moved by 1e-6 the same sums miss by at least {mp.nstr(worstTw, 3)} (relative)")
# the Wronskian of first and second kind (400 digits: the products are of size 1e60 and more)
mp.mp.dps = 400
a = a_of(6, mp.mpf("0.5"))
P = P_seq(a, NB)
Q = [mp.mpf(0), mp.sqrt(h0) / beta[1]]
for n in range(1, NB):
    Q.append((a * Q[n] - beta[n] * Q[n - 1]) / beta[n + 1])
w = max(abs(beta[n] * (P[n - 1] * Q[n] - P[n] * Q[n - 1]) - 1) for n in range(1, NB + 1))
# H3 scoped.  Domain: the Casoratian beta_n (P_(n-1) Q_n - P_n Q_(n-1)) = 1 holds through every order at which no pivot vanishes
# (beta_n != 0), whatever the probe.  Edge: a vanishing pivot.  With beta_7^2 scaled by eps the Casoratian still reads 1, but the
# bracket P_6 Q_7 - P_7 Q_6 = 1/beta_7 must grow as eps^(-1/2); at eps = 0 the recurrence cannot pass bond 7.
def casor(bt, upto):
    Pq = [P0, a * P0 / bt[1]]
    Qq = [mp.mpf(0), mp.sqrt(h0) / bt[1]]
    for n in range(1, upto):
        Pq.append((a * Pq[n] - bt[n] * Pq[n - 1]) / bt[n + 1])
        Qq.append((a * Qq[n] - bt[n] * Qq[n - 1]) / bt[n + 1])
    return Pq, Qq
brk = {}
for eps in (mp.mpf(10) ** (-20), mp.mpf(10) ** (-40)):
    bt = beta[:]
    bt[7] = beta[7] * mp.sqrt(eps)
    Pq, Qq = casor(bt, 20)
    brk[eps] = (Pq[6] * Qq[7] - Pq[7] * Qq[6], max(abs(bt[n] * (Pq[n - 1] * Qq[n] - Pq[n] * Qq[n - 1]) - 1) for n in range(1, 20)))
e1, e2 = sorted(brk, reverse=True)
grow = brk[e2][0] / brk[e1][0]
try:
    bt = beta[:]; bt[7] = mp.mpf(0); casor(bt, 20); passes_zero = True
except ZeroDivisionError:
    passes_zero = False
ok("H3", w < mp.mpf(10) ** (-200) and max(brk[e1][1], brk[e2][1]) < mp.mpf(10) ** (-200) and abs(grow / mp.mpf(10) ** 10 - 1) < mp.mpf(10) ** (-6) and not passes_zero,
   f"domain: the Casoratian beta_n (P_(n-1) Q_n - P_n Q_(n-1)) = 1 at all {NB} bonds of the chain (max deviation {mp.nstr(w, 3)}); "
   f"edge: with pivot beta_7^2 scaled by 1e-20 and 1e-40 it still reads 1, while the bracket at bond 7 grows by {mp.nstr(grow, 8)} (predicted 1e10 = eps^(-1/2) ratio) "
   "and at beta_7 = 0 the recurrence stops (division by the pivot)")
mp.mp.dps = 70
# gap 0: no reversal, Cauchy-Schwarz bound n* <= ceil(sqrt(L))
bad0 = []
rows0 = []
for i in range(1, 20):
    T = gam[1] * mp.mpf(i) / 20
    a = 2 * mp.pi / T
    P, f, q, rev, nstar = reading(a)
    L = -(T / 2) * xi_logder(T)
    bound = int(mp.ceil(mp.sqrt(L)))
    rows0.append((mp.nstr(T, 5), nstar, bound))
    if rev or nstar is None or nstar > bound:
        bad0.append((mp.nstr(T, 5), nstar, bound, len(rev)))
print("   below gamma_1 (T, step, ceil(sqrt(L))): " + ", ".join(f"({t}, {n}, {b})" for t, n, b in rows0[::3]))
ok("H4", not bad0, f"below gamma_1 there is no reversal and the step is at most ceil(sqrt(-(T/2) Xi'/Xi)) (exceptions {bad0[:3]})")
# determinant form: det(I - z J_n) against Xi(T)/Xi(0), z = T / (2 pi); the truncation misses z^2 (m_1 - sum beta^2) to leading order
# (h_0 = m_1; the full sum of beta_n^2 equals m_1 exactly when every zero is simple: in general
#  h_0 - sum_n beta_n^2 = sum_j (m_j - 1) x_j^2, m_j the multiplicity)
worst5 = mp.mpf(0)
rows5 = []
for Tn in (2, 5, 10):
    z = mp.mpf(Tn) / (2 * mp.pi)
    dm, dn = mp.mpf(1), mp.mpf(1)
    for n in range(2, NB + 2):
        dm, dn = dn, dn - z * z * bsq[n - 1] * dm
    s_ = mp.mpf("0.5") + 1j * Tn
    xi_T = (mp.mpf("0.5") * s_ * (s_ - 1) * mp.pi ** (-s_ / 2) * mp.gamma(s_ / 2) * mp.zeta(s_)).real
    h_ = mp.mpf("0.5")
    xi_0 = h_ * h_ * (h_ - 1) * mp.pi ** (-h_ / 2) * mp.gamma(h_ / 2) * mp.zeta(h_)
    delta = h0 - mp.fsum(bsq[1:NB + 1])
    lg = mp.log(dn / (xi_T / xi_0))
    rows5.append((Tn, mp.nstr(lg, 8), mp.nstr(z * z * delta, 8)))
    worst5 = max(worst5, abs(lg - z * z * delta) / (z * z * delta))
print("   det(I - (T/2pi) J_140) against Xi(T)/Xi(0): (T, log of the ratio, (T/2pi)^2 (m_1 - sum beta_n^2)): " + ", ".join(str(r) for r in rows5))
print("   (m_1 = sum of all beta_n^2 holds exactly when every zero is simple: h_0 - sum beta_n^2 = sum_j (m_j - 1) x_j^2)")
ok("H5", worst5 < mp.mpf("0.002"),
   f"the truncated chain determinant equals Xi(T)/Xi(0) times exp of the missing trace term, within {mp.nstr(worst5, 2)} of that term")
# critical points of Xi: zero of the reciprocal-flux sum; position of the lowest step
print("   critical point of Xi in each gap (Xi' = 0, r_c) against the places where the step is lowest:")
print("    K   r_c      step at r_c   lowest step   r-range of the lowest step")
inside = 0
rowsC = []
for K in range(1, 31):
    Tc = mp.findroot(xi_logder, (gam[K] + (gam[K + 1] - gam[K]) * mp.mpf("0.02"), gam[K + 1] - (gam[K + 1] - gam[K]) * mp.mpf("0.02")),
                     solver="anderson", tol=mp.mpf(10) ** (-25))
    rc = (Tc - gam[K]) / (gam[K + 1] - gam[K])
    P, f, q, rev, nc = reading(2 * mp.pi / Tc)
    best = None
    lo = hi = None
    for i in range(1, 200):
        r = i / 200.0
        af = float(a_of(K, mp.mpf(r)))
        Pm, Pn = P0f, af * P0f / bf[1]
        qq = af * bf[1] * Pn * Pm
        n = 1
        while qq < 1.0 and n + 1 <= NB:
            Pnx = (af * Pn - bf[n] * Pm) / bf[n + 1]
            qq += af * bf[n + 1] * Pnx * Pn
            Pm, Pn = Pn, Pnx
            n += 1
        if best is None or n < best:
            best, lo, hi = n, r, r
        elif n == best:
            hi = r
    rowsC.append((K, float(rc), nc, best, lo, hi))
    if lo - 0.006 <= float(rc) <= hi + 0.006:
        inside += 1
for (K, rc, nc, best, lo, hi) in rowsC:
    if K in (1, 2, 3, 5, 8, 12, 14, 18, 21, 25, 28, 30):
        print(f"   {K:2d}  {rc:.4f}     {nc:4d}        {best:4d}        {lo:.3f} .. {hi:.3f}")
dd = [nc - best for (K, rc, nc, best, lo, hi) in rowsC]
print(f"   r_c lies between {min(t[1] for t in rowsC):.3f} and {max(t[1] for t in rowsC):.3f}; it is inside the r-range of the lowest step in {inside} of 30 gaps;")
print(f"   step at r_c minus lowest step: 0 in {dd.count(0)} gaps, 1 in {dd.count(1)}, 2 in {dd.count(2)}, more in {sum(1 for v in dd if v > 2)}")

# ------------------------------------------------------------------ I. the arithmetic cutoff (theta side)
print("\nI. Arithmetic cutoff of the theta sum: prefix/tail flux in T and its kernel form")
mp.mp.dps = 30
UMAX = mp.mpf("2.0")


def cell(n, u):
    e = mp.exp(u / 2)
    return 2 * (2 * mp.pi ** 2 * n ** 4 * e ** 9 - 3 * mp.pi * n * n * e ** 5) * mp.exp(-mp.pi * n * n * e ** 4)


def dcell(n, u):
    e = mp.exp(u / 2)
    X = mp.pi * n * n * e ** 4
    base = 2 * (2 * mp.pi ** 2 * n ** 4 * e ** 9 - 3 * mp.pi * n * n * e ** 5)
    dbase = 2 * (9 * mp.pi ** 2 * n ** 4 * e ** 9 - mp.mpf(15) / 2 * mp.pi * n * n * e ** 5)
    return (dbase - 2 * X * base) * mp.exp(-X)


NCELL = 12


def Cpre(N, u):
    return mp.fsum(cell(n, u) for n in range(1, N + 1))


def Ctail(N, u):
    return mp.fsum(cell(n, u) for n in range(N + 1, NCELL + 1))


def transforms(fun, T):
    pts = [mp.mpf(0)]
    step = mp.pi / T / 2 if T > 0 else UMAX
    while pts[-1] + step < UMAX:
        pts.append(pts[-1] + step)
    pts.append(UMAX)
    A = 2 * mp.quad(lambda u: fun(u) * mp.cos(T * u), pts)
    dA = -2 * mp.quad(lambda u: u * fun(u) * mp.sin(T * u), pts)
    return A, dA


for (N, T) in [(1, mp.mpf(3)), (1, (gam[3] + gam[4]) / 2), (2, (gam[3] + gam[4]) / 2), (3, (gam[6] + gam[7]) / 2)]:
    T = mp.mpf(T)
    A, dA = transforms(lambda u: Cpre(N, u), T)
    B, dB = transforms(lambda u: Ctail(N, u), T)
    Xi = mp.re(mp.mpf("0.5") * (mp.mpf("0.5") + 1j * T) * (mp.mpf("-0.5") + 1j * T) * mp.pi ** (-(mp.mpf("0.5") + 1j * T) / 2)
               * mp.gamma((mp.mpf("0.5") + 1j * T) / 2) * mp.zeta(mp.mpf("0.5") + 1j * T))
    W = A * dB - dA * B
    lhs = dA / A + W / (A * (A + B))
    rhs = xi_logder(T)
    # the test: the theta-side transforms (quadrature) against zeta (A + B = Xi) and zeta'/zeta ((A' + B')/(A + B) = Xi'/Xi)
    ok(f"I1[N={N},T={mp.nstr(T, 6)}]", abs(A + B - Xi) < mp.mpf(10) ** (-20) * (1 + abs(Xi)) and abs((dA + dB) / (A + B) - rhs) < mp.mpf(10) ** (-14) * (1 + abs(rhs)),
       f"A_N + B_N = Xi and (A_N' + B_N')/(A_N + B_N) = Xi'/Xi from zeta; prefix share A_N/Xi = {mp.nstr(A / (A + B), 8)}, W_N = {mp.nstr(W, 6)}")
    print(f"[RECORD] I1w[N={N}]: Xi'/Xi - (A_N'/A_N + W_N/(A_N Xi)) = {mp.nstr(abs(lhs - (dA + dB) / (A + B)), 3)} -- not a check: a rearrangement "
          "of the same four numbers, valid wherever A_N != 0; its edge is I1w below")
# I1w scoped.  Domain: A_N != 0 (the rows above).  Edge: a zero of the prefix A_1 -- it changes sign once between T = 14 and 15, just
# below gamma_1 (found by bisection).  At T0 +- delta each term A_1'/A_1 and W_1/(A_1 Xi) must blow up like 1/delta, with opposite
# signs, while their sum stays Xi'/Xi: the split is singular there, the reading of Xi'/Xi is not.
pre1 = lambda u: Cpre(1, u); tail1 = lambda u: Ctail(1, u)
lo_, hi_ = mp.mpf(14), mp.mpf(15)
s_lo = transforms(pre1, lo_)[0] > 0
for _ in range(60):
    mid_ = (lo_ + hi_) / 2
    if (transforms(pre1, mid_)[0] > 0) == s_lo: lo_ = mid_
    else: hi_ = mid_
T0z = (lo_ + hi_) / 2
edge_rows = []
for dlt in (mp.mpf("1e-3"), mp.mpf("1e-6")):
    for T_ in (T0z - dlt, T0z + dlt):
        A_, dA_ = transforms(pre1, T_); B_, dB_ = transforms(tail1, T_)
        t1, t2 = dA_ / A_, (A_ * dB_ - dA_ * B_) / (A_ * (A_ + B_))
        edge_rows.append((dlt, t1, t2, abs(t1 + t2 - (dA_ + dB_) / (A_ + B_))))
ok("I1w", s_lo != (transforms(pre1, mp.mpf(15))[0] > 0) and T0z < gam[1]
   and all(t1 * t2 < 0 and abs(abs(t1) * dlt - 1) < mp.mpf("0.01") and rs_ < mp.mpf(10) ** (-15) for dlt, t1, t2, rs_ in edge_rows),
   f"domain: wherever A_1 != 0 the split Xi'/Xi = A_1'/A_1 + W_1/(A_1 Xi) holds (rows above); edge: A_1 has a zero at T0 = {mp.nstr(T0z, 10)} (below gamma_1 = {mp.nstr(gam[1], 8)}); "
   f"at T0 +- 1e-3 the two terms are {mp.nstr(edge_rows[0][1], 5)} and {mp.nstr(edge_rows[0][2], 5)}, at T0 +- 1e-6 {mp.nstr(edge_rows[2][1], 5)} and {mp.nstr(edge_rows[2][2], 5)} "
   "(each ~ 1/delta, opposite signs) while their sum stays Xi'/Xi to 1e-15: the split is singular there, the reading is not")
# kernel form at small T (two-dimensional quadrature), N = 1
mp.mp.dps = 15
T = mp.mpf(3)
N = 1
A, dA = transforms(lambda u: Cpre(N, u), T)
B, dB = transforms(lambda u: Ctail(N, u), T)
W = A * dB - dA * B


def Delta(u, v):
    return Ctail(N, u) * Cpre(N, v) - Cpre(N, u) * Ctail(N, v)


def kern(u, v):
    return v * mp.cos(T * u) * mp.sin(T * v) - u * mp.sin(T * u) * mp.cos(T * v)


U2 = mp.mpf("1.5")
W2 = 4 * mp.quad(lambda u: mp.quad(lambda s: Delta(u, u + s) * kern(u, u + s), [0, (U2 - u) / 2, U2 - u]), [0, U2 / 3, 2 * U2 / 3, U2])
ok("I2", abs(W - W2) < mp.mpf(10) ** (-8) * abs(W), f"W_1(3) = 4 Int Int_(u<v) Delta_1 k_T: {mp.nstr(W, 10)} against {mp.nstr(W2, 10)}")
mind = min(Delta(mp.mpf(i) / 20, mp.mpf(j) / 20) for i in range(0, 20) for j in range(i + 1, 21))
ok("I3", mind > 0, f"Delta_1(u,v) > 0 on a grid of 210 pairs u < v <= 1; least value {mp.nstr(mind, 3)}")
u1, v1 = mp.mpf("0.2"), mp.mpf("0.6")
FN = lambda s: Cpre(N, s) * mp.fsum(dcell(n, s) for n in range(N + 1, NCELL + 1)) - mp.fsum(dcell(n, s) for n in range(1, N + 1)) * Ctail(N, s)
rhsD = -Cpre(N, u1) * Cpre(N, v1) * mp.quad(lambda s: FN(s) / Cpre(N, s) ** 2, [u1, v1])
ok("I4", abs(Delta(u1, v1) - rhsD) < mp.mpf(10) ** (-10) * abs(rhsD) and FN(mp.mpf("0.4")) < 0,
   f"Delta_N(u,v) = -C_N(u) C_N(v) Int_u^v F_N/C_N^2 with F_N < 0: {mp.nstr(Delta(u1, v1), 8)} against {mp.nstr(rhsD, 8)}")
mp.mp.dps = 70

# ------------------------------------------------------------------ K. stretches, their ends, the exceptional intervals
print("\nK. Stretches where the step comes before the last reversal; their ends; the exceptional intervals", flush=True)


def read_float(a, K):
    """(n*, order of the K-th reversal or None, q_(n*+1) - 1 sign as bool 'other tower fails next')."""
    Pm = P0f
    Pn = a * Pm / bf[1]
    q = a * bf[1] * Pn * Pm
    n = 1
    nstar = None
    nrev = 0
    chi = None
    nxt = None
    while True:
        if nstar is None and q >= 1.0:
            nstar = n
        if n + 1 > NB:
            break
        Pnext = (a * Pn - bf[n] * Pm) / bf[n + 1]
        f = a * bf[n + 1] * Pnext * Pn
        if f < 0:
            nrev += 1
            if nrev == K:
                chi = n + 1
        if nstar == n:
            nxt = (q + f >= 1.0)
        q += f
        Pm, Pn = Pn, Pnext
        n += 1
        if nstar is not None and n > nstar + 1 and (K == 0 or chi is not None):
            break
        if abs(Pn) > 1e140:
            Pm *= 1e-140
            Pn *= 1e-140
            if nstar is not None and n > nstar + 1:
                break
    return nstar, chi, nxt


def pending(a, K):
    n, chi, nxt = read_float(a, K)
    if n is None:
        return None
    return K >= 1 and (chi is None or chi > n)


def bisect(pred, lo, hi, iters=60):
    plo = pred(lo)
    for _ in range(iters):
        mid = (lo + hi) / 2
        if pred(mid) == plo:
            lo = mid
        else:
            hi = mid
    return lo, hi


GS = 4000
stretch_rows = []
intervals = []
for K in range(1, 37):
    w = float(gam[K + 1] - gam[K])
    g0 = float(gam[K])
    rs = sorted(set([(i + 0.5) / GS for i in range(GS)] + [10 ** (-j / 4.0) for j in range(8, 41)] + [1 - 10 ** (-j / 4.0) for j in range(8, 41)]))
    af = lambda r: 6.283185307179586 / (g0 + r * w)
    vals = [(r, pending(af(r), K)) for r in rs]
    vals = [(r, p) for (r, p) in vals if p is not None]
    if not vals:
        continue
    runs = []
    start = None
    for i, (r, p) in enumerate(vals):
        if p and start is None:
            start = i
        if (not p) and start is not None:
            runs.append((start, i - 1))
            start = None
    if start is not None:
        runs.append((start, len(vals) - 1))
    for (i0, i1) in runs:
        lo_open = (i0 == 0)
        hi_open = (i1 == len(vals) - 1)
        ends = []
        for side, (ia, ib) in (("low", (i0 - 1, i0)), ("high", (i1, i1 + 1))):
            if (side == "low" and lo_open) or (side == "high" and hi_open):
                ends.append((side, None))
                continue
            ra, rb = vals[ia][0], vals[ib][0]
            lo, hi = bisect(lambda r: pending(af(r), K), ra, rb)
            exc = lambda r: 0 < r < 1 and read_float(af(r), K)[2] is False
            start, direction = (hi, 1.0) if side == "low" else (lo, -1.0)
            d = max(4 * (hi - lo), 1e-10)
            if not exc(start + direction * d):
                ends.append((side, (start, start)))
                continue
            while exc(start + direction * d * 1.3) and d < 0.5:
                d *= 1.3
            a1, b1 = bisect(exc, start + direction * d, start + direction * d * 1.3)
            r_end = a1
            ra_, rb_ = min(start, r_end), max(start, r_end)
            inner = all(exc(ra_ + (rb_ - ra_) * (j + 0.5) / 40) for j in range(40))
            rm = (ra_ + rb_) / 2
            P, f, q, rev, nstar = reading(a_of(K, mp.mpf(rm)))
            second = next((n2 for n2 in range(nstar + 1, NB + 1, 2) if q[n2] >= 1), None)
            confirmed = inner and q[nstar] >= 1 and q[nstar + 1] < 1
            intervals.append((K, ra_, rb_, (rb_ - ra_) * w, nstar, second, confirmed, (nstar + 1) in rev,
                              sum(1 for n2 in rev if n2 <= nstar + 1), side))
            ends.append((side, (ra_, rb_)))
        stretch_rows.append((K, w, vals[i0][0], vals[i1][0], lo_open, hi_open, ends))
print("   stretches (K, gap width, r from .. to; an end marked 'ordinate' was still inside the stretch at the last sweep point):")
for (K, w, r0, r1, lo_open, hi_open, ends) in stretch_rows:
    print(f"      K = {K:2d}  width {w:.3f}   r = {'ordinate' if lo_open else format(r0, '.5f')} .. {'ordinate' if hi_open else format(r1, '.5f')}")
print("   exceptional intervals (K, r from, r to, length in height units, n*, other tower at, confirmed at 70 digits):")
for (K, ra_, rb_, hl, nstar, second, conf, cross, zi, side) in intervals:
    print(f"      K = {K:2d}  r = {ra_:.7f} .. {rb_:.7f}   length {hl:.3e}   n* = {nstar:3d}   other tower {second}   {'yes' if conf else 'NO'}"
          f"   crossing at n*+1 is zero {zi} of {K}: {'yes' if cross else 'NO'}")
ok("K1", len(intervals) > 0 and all(t[6] for t in intervals) and all(t[7] for t in intervals), f"{len(intervals)} intervals located (the check requires at least one); every located interval is confirmed at 70 digits and has the zero crossing at order n* + 1")
ok("K2", any(t[5] is not None for t in intervals) and all(t[5] is None or t[5] == t[4] + 3 for t in intervals), f"{sum(t[5] is not None for t in intervals)} intervals with order n* + 3 within reach (at least one required); in every located interval the other tower fails at n* + 3 (where order n* + 3 is within reach)")
ok("K3", len(intervals) > 0 and all(t[8] == t[0] for t in intervals), "the crossing zero is always the last one (the K-th)")
closed_ends = sum(1 for row in stretch_rows for (side, e) in row[6] if e is not None)
with_int = sum(1 for row in stretch_rows for (side, e) in row[6] if e is not None and e[1] > e[0])
ok("K4", closed_ends == with_int, f"every stretch end that is not an ordinate carries an exceptional interval ({with_int} of {closed_ends})")
tot_len = sum(t[3] for t in intervals)
tot_h = float(gam[34] - gam[1])
tot_len33 = sum(t[3] for t in intervals if t[0] <= 33)
print(f"   total length of the exceptional intervals in gaps 1 .. 33: {tot_len33:.4e} in height, out of {tot_h:.2f} (gamma_1 .. gamma_34): fraction {tot_len33 / tot_h:.3e}")
print("   length of each interval over the gap width: " + ", ".join(f"K={t[0]} {t[9]} {t[3] / float(gam[t[0] + 1] - gam[t[0]]):.2e}" for t in intervals))
# near the ordinate: is the stretch still there at 1e-3 .. 1e-24 ?
print("   towards the lower ordinate (r = 1e-3 .. 1e-24): reversals still to come at the step")
for K in sorted(set(row[0] for row in stretch_rows if row[4])):
    seq = []
    for j in (3, 6, 9, 12, 16, 20, 24):
        P, f, q, rev, nstar = reading(a_of(K, mp.mpf(10) ** (-j)))
        if nstar is None:
            seq.append(f"1e-{j}: no step through {NB}")
        elif len(rev) < K:
            seq.append(f"1e-{j}: n*={nstar}, K-th reversal beyond {NB}")
        else:
            seq.append(f"1e-{j}: n*={nstar}, last {rev[-1]}")
    print(f"      K = {K:2d}: " + "; ".join(seq))

# ------------------------------------------------------------------ J. Gauss weights against the unit weight
print("\nJ. Every Gauss node of every P_n: unit weight over Gauss weight (below 1 = the node carries more than a unit atom)", flush=True)


def count_above_f(a, n):
    Pm = 1.0
    Pn = a / bf[1]
    cnt = 0
    for k in range(1, n):
        Pnext = (a * Pn - bf[k] * Pm) / bf[k + 1]
        if (Pnext > 0) != (Pn > 0):
            cnt += 1
        Pm, Pn = Pn, Pnext
        if abs(Pn) > 1e140:
            Pm *= 1e-140
            Pn *= 1e-140
    return cnt


def node_value(n, z0, dps):
    """Refine the zero of P_n near z0 and return (zero, (z^2/2) sum_(k<n) P_k^2) at the given precision."""
    mp.mp.dps = dps
    z = mp.mpf(z0)
    tol = mp.mpf(10) ** (-(dps - 12))
    for _ in range(40):
        Pm, Pn = P0, z * P0 / beta[1]
        dPm, dPn = mp.mpf(0), P0 / beta[1]
        for k in range(1, n):
            Pnext = (z * Pn - beta[k] * Pm) / beta[k + 1]
            dPnext = (Pn + z * dPn - beta[k] * dPm) / beta[k + 1]
            Pm, Pn, dPm, dPn = Pn, Pnext, dPn, dPnext
        step = Pn / dPn
        z -= step
        if abs(step) < tol * abs(z):
            break
    Pm, Pn = P0, z * P0 / beta[1]
    s = Pm * Pm + (Pn * Pn if n > 1 else 0)
    for k in range(1, n - 1):
        Pnext = (z * Pn - beta[k] * Pm) / beta[k + 1]
        s += Pnext * Pnext
        Pm, Pn = Pn, Pnext
    return z, z * z * s / 2


def gap_of(z):
    K = 0
    while K < NG and xf[K + 1] > z:
        K += 1
    return K            # number of atoms above z


total = below = 0
pending_nodes = []
tj = time.time()
for n in range(2, NB + 1):
    for k in range(1, n // 2 + 1):
        lo, hi = 0.0, xf[1] * 1.0001
        for _ in range(58):
            mid = (lo + hi) / 2
            if count_above_f(mid, n) >= k:
                lo = mid
            else:
                hi = mid
        z0 = (lo + hi) / 2
        z, val = node_value(n, z0, 60)
        total += 1
        d = 1 - val
        if d > mp.mpf(10) ** (-35):
            below += 1
        else:
            pending_nodes.append((n, k, z0))
mp.mp.dps = 70
print(f"   nodes: {total} (n = 2 .. {NB}); certified below the unit level at 60 digits: {below}; re-read at 220 / 660 digits: {len(pending_nodes)}"
      f"   [{time.time() - tj:.0f}s]", flush=True)
tj = time.time()
hug_below = hug_above = undecided = 0
closest = None
under = []            # (n, k, K of the gap, r, value)
for (n, k, z0) in pending_nodes:
    z, val = node_value(n, z0, 220)
    mp.mp.dps = 70
    dist = min(abs(z - x[j]) / x[j] for j in range(1, NG + 1))
    if dist < mp.mpf(10) ** (-25):
        z, val = node_value(n, z, 660)
        d = 1 - val
        if abs(d) < mp.mpf(10) ** (-610):
            undecided += 1
        elif d > 0:
            hug_below += 1
            if closest is None or d < closest[0]:
                closest = (d, n, k)
        else:
            hug_above += 1
        mp.mp.dps = 70
        continue
    mp.mp.dps = 70
    if val < 1:
        below += 1
    else:
        Kg = gap_of(float(z))
        r = float((2 * mp.pi / z - gam[Kg]) / (gam[Kg + 1] - gam[Kg])) if 1 <= Kg < NG else None
        under.append((n, k, Kg, r, float(val)))
print(f"   nodes hugging an atom (within 1e-25): below the unit level {hug_below}, above {hug_above}, undecided {undecided}   [{time.time() - tj:.0f}s]")
if closest:
    print(f"   closest certified approach to the unit level from below: 1 - value = {mp.nstr(closest[0], 3)} at n = {closest[1]}, zero {closest[2]}")
print(f"   nodes whose Gauss weight is below the unit weight: {len(under)} of {total}")
bygap = {}
for (n, k, Kg, r, val) in under:
    bygap.setdefault(Kg, []).append((n, k, r, val))
for Kg in sorted(bygap):
    L = bygap[Kg]
    print(f"      K = {Kg:2d}: {len(L):3d} nodes, n = {min(t[0] for t in L)} .. {max(t[0] for t in L)}, zero index {sorted(set(t[1] for t in L))},"
          f" r = {min(t[2] for t in L):.4f} .. {max(t[2] for t in L):.4f}, value up to {max(t[3] for t in L):.4f}")
stretch_gaps = set(row[0] for row in stretch_rows)
ok("J1", hug_above == 0 and undecided == 0, "no node hugging an atom has Gauss weight below the unit weight")
ok("J2", len(bygap) > 0 and set(bygap) <= stretch_gaps, f"{len(bygap)} gaps carry under-unit nodes (at least one required); every under-unit node sits in a stretch (gaps with such nodes {sorted(bygap)}; gaps with stretches {sorted(stretch_gaps)})")
ok("J3", len(bygap) > 0 and all(t[1] == Kg for Kg in bygap for t in bygap[Kg]), "every under-unit node is the K-th zero, in transit to the atom just above it")
law = []
for Kg in sorted(bygap):
    ups = [t for t in intervals if t[0] == Kg and t[9] == "high"]
    los = [t for t in intervals if t[0] == Kg and t[9] == "low"]
    if ups and los:
        want = list(range(ups[0][4] + 1, los[0][4] + 1))
        have = sorted(t[0] for t in bygap[Kg])
        law.append((Kg, want == have, ups[0][4], los[0][4], len(have)))
print("   stretch by stretch (K, n* at the upper end, n* at the lower end, under-unit nodes): "
      + ", ".join(f"({Kg}, {u}, {l}, {c})" for (Kg, good, u, l, c) in law))
ok("J4", law and all(t[1] for t in law), "in each stretch the under-unit nodes are the K-th zeros of P_n for n from (n* at the upper end) + 1 to (n* at the lower end)")

# ------------------------------------------------------------------ L. the size-one Toeplitz reading (a second instrument)
print("\nL. First negative coefficient of prod_j (1 + X_j z) / (1 + Y z)  (size-one Toeplitz reading of the same removed atom)", flush=True)
sys.argv = [sys.argv[0], "400", "80"]
import staircase_tiles_independent as st
KM = st.KMAX
Mth, hth, nodes_th = st.phi_moments(KM)
mp.mp.dps = 120
four = 4 * mp.pi ** 2
el = [mp.mpf(1)] + [four ** k * Mth[k] / (mp.factorial(2 * k) * Mth[0]) for k in range(1, KM + 1)]


def toeplitz_step(T):
    Y = four / T ** 2
    ep = mp.mpf(1)
    first = None
    signs = []
    for k in range(1, KM + 1):
        ep = el[k] - Y * ep
        signs.append(ep > 0)
        if first is None and ep < 0:
            first = k
    return first, signs


rowsL = []
parity_ok = True
alt_ok = True
for c in (2, 3, 4, 5):
    T = c * gam[1]
    K = sum(1 for j in range(1, NG + 1) if gam[j] < T)
    k, signs = toeplitz_step(T)
    rowsL.append((c, K, k))
    parity_ok = parity_ok and k is not None and (k - K) % 2 == 1
    tail = signs[k - 1:]
    alt_ok = alt_ok and all(tail[i] != tail[i + 1] for i in range(len(tail) - 1))
mids = []
for K in range(1, 21):
    k, signs = toeplitz_step((gam[K] + gam[K + 1]) / 2)
    mids.append((K, k))
    parity_ok = parity_ok and k is not None and (k - K) % 2 == 1
print("   c, K, first negative order k*: " + ", ".join(f"({c}, {K}, {k})" for c, K, k in rowsL) + "   (Hankel steps 13, 31, 51, 66)")
print("   mid-gap (K, k*): " + ", ".join(f"({K},{k})" for K, k in mids))
g14 = [toeplitz_step(gam[14] + mp.mpf(i) / 10 * (gam[15] - gam[14]))[0] for i in range(1, 10)]
print(f"   across gap 14 (r = 0.1 .. 0.9): {g14}")
ok("L1", parity_ok, "k* - K is odd at every place read: the first negative order has the parity opposite to the count of ordinates below")
ok("L2", alt_ok, "after k* the signs alternate strictly")
ok("L3", all(g14[i] <= g14[i + 1] for i in range(len(g14) - 1)), "across gap 14 the first negative order only rises with the height (no dip inside the gap)")
mp.mp.dps = 70

print(f"\n{sum(out)} of {len(out)} lines pass; time {time.time() - t0:.0f}s")
raise SystemExit(0 if all(out) else 1)
