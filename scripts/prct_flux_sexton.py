#!/usr/bin/env python3
"""Bond-flux reading of the zero-ordinate staircase (section 5.4): one chain for the whole, the bond flux, every reader.

Footing: every ordinate gamma_j is real.  Put x_j = 2 pi / gamma_j and

    tau = sum_j (x_j^2 / 2) (delta_{x_j} + delta_{-x_j})          (symmetric under t -> -t).

Its orthonormal polynomials satisfy  t P_n = beta_{n+1} P_{n+1} + beta_n P_{n-1},  beta_n^2 = h_n / h_{n-1},
where h_0, h_1, h_2, ... are the pivots of the two Hankel towers taken alternately (tower 0: weight X, tower 1:
weight X^2, X = t^2).  For a unit atom removed at Y = a^2 the interlaced sequence q_n of the staircase reading is

    q_n = sum_{k <= n} f_k,      f_k = a beta_k P_k(a) P_{k-1}(a)          (bond flux),
    f_k + f_{k+1} = a^2 P_k(a)^2                                           (site population),

because sum_{k<n} (-1)^k P_k(a)^2 = K_n(a,-a) = (-1)^(n-1) beta_n P_n(a) P_(n-1)(a) / a   (Christoffel-Darboux).
A reversal q_n < q_(n-1) is a negative bond flux, i.e. a sign change P_(n-1)(a) -> P_n(a).  By Sturm the number of
reversals through order n is the number of zeros of P_n above a, and that number tends to the number of atoms above a,
i.e. to the number of ordinates below the height 2 pi / a.

Reading kept whole (flux-modal, no two-class label): every bond flux, every reversal, the step n*, the order at which
the other tower fails, the pair of tower sizes with its balanced share and zero-sum residual, and the same
step under each index form (order, degree, tower sizes, reversals before, attained rank = order - reversals).
Result of the search in section E: the two towers do NOT always fail at consecutive orders; the exceptions are the
places where a zero of the chain passes the probe exactly at order n* + 1 with q_n* - 1 smaller than that flux.

Run:  python3 (with mpmath) -B prct_flux_sexton.py [dps] [nmax]      (default 1300 70)
The first run builds the chain from the theta moments (about two minutes) and writes one cache file next to itself,
whole_chain_<dps>_<nmax>.json.  Later runs read it.  Everything else is printed.
"""
import json
import os
import sys
import time

import mpmath as mp

DPS = int(sys.argv[1]) if len(sys.argv) > 1 else 1300
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 70
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, f"whole_chain_{DPS}_{NMAX}.json")
EVAL_DPS = 70
out = []


def ok(tag, cond, msg):
    out.append(bool(cond))
    print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}")


def build_chain():
    """Chain coefficients from the theta moments, by the same independent route as staircase_tiles_independent.py."""
    sys.argv = [sys.argv[0], str(DPS), str(NMAX)]
    import staircase_tiles_independent as st
    M, h, nodes = st.phi_moments(st.KMAX)
    p = st.power_sums(M, st.KMAX)
    four_pi2 = 4 * mp.pi ** 2
    m = [mp.mpf(0)] + [four_pi2 ** n * p[n] for n in range(1, st.KMAX + 1)]
    piv = {}
    for s in (0, 1):
        N, pv = st.jump(m, s, st.NMAX)
        if N is not None:
            raise SystemExit(f"tower {s} of the whole is not positive at size {N}: the footing or the precision failed")
        piv[s] = pv
    hseq = []
    for k in range(st.NMAX):
        hseq.append(piv[0][k])
        hseq.append(piv[1][k])
    b = [hseq[n] / hseq[n - 1] for n in range(1, len(hseq))]
    # The Hankel-tower route to the step of each integer probe c (section C compares the chain's step with it): the towers
    # of the measure with the factor (1 - c^-2n), i.e. one copy of the whole removed at scale c.  Tower s first fails at
    # size N_s; the moment order of that failure is 2 N_s - 1 + s, and the step is the lesser of the two.
    tower_step = {}
    for c in range(2, 9):
        mom = [m[n] * st.tile_factor("single", [c], n) if n else mp.mpf(0) for n in range(st.KMAX + 1)]
        orders = [2 * N - 1 + s for s in (0, 1) for N in [st.jump(mom, s, st.NMAX)[0]] if N is not None]
        if orders:
            tower_step[str(c)] = min(orders)
    data = {"dps": DPS, "nmax": NMAX, "h0": mp.nstr(hseq[0], 120), "b": [mp.nstr(v, 120) for v in b],
            "moments": [mp.nstr(m[n], 220) for n in range(1, 26)], "tower_step": tower_step}
    with open(CACHE, "w") as fh:
        json.dump(data, fh)
    return data


t0 = time.time()
data = None
if os.path.exists(CACHE):
    with open(CACHE) as fh:
        data = json.load(fh)
    if "tower_step" in data:
        print(f"chain read from {os.path.basename(CACHE)}")
    else:
        data = None                                     # a cache written before the tower route was stored: rebuild it
if data is None:
    data = build_chain()
    print(f"chain built at {DPS} digits, nmax {NMAX}, in {time.time() - t0:.0f}s; cached as {os.path.basename(CACHE)}")

mp.mp.dps = EVAL_DPS
h0 = mp.mpf(data["h0"])
bsq = [None] + [mp.mpf(v) for v in data["b"]]          # bsq[n] = beta_n^2, n = 1 .. NB
NB = len(bsq) - 1                                       # 2*NMAX - 1
beta = [None] + [mp.sqrt(v) for v in bsq[1:]]
P0 = 1 / mp.sqrt(h0)
bf = [None] + [float(v) for v in beta[1:]]
P0f = float(P0)
NG = 33
gam = [None] + [mp.zetazero(j).imag for j in range(1, NG + 1)]
x = [None] + [2 * mp.pi / g for g in gam[1:]]
print(f"orders available: fluxes f_1 .. f_{NB}; ordinates used: gamma_1 .. gamma_{NG}; setup {time.time() - t0:.0f}s")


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


def count_above(a, n):
    P = P_seq(a, n)
    cnt, prev = 0, P[0]
    for k in range(1, n + 1):
        if P[k] * prev < 0:
            cnt += 1
        if P[k] != 0:
            prev = P[k]
    return cnt


def kth_zero(n, k, iters=190):
    lo, hi = mp.mpf(0), x[1] * mp.mpf("1.01")
    for _ in range(iters):
        mid = (lo + hi) / 2
        if count_above(mid, n) >= k:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def step_float(a):
    """(n*, second tower fails at n*+1, flux at n*+1) in double precision; None if no step through NB - 1."""
    Pm = P0f
    Pn = a * Pm / bf[1]
    q = a * bf[1] * Pn * Pm
    n = 1
    while n + 1 <= NB:
        Pnext = (a * Pn - bf[n] * Pm) / bf[n + 1]
        fnext = a * bf[n + 1] * Pnext * Pn
        if q >= 1.0:
            return n, (q + fnext >= 1.0), fnext
        q += fnext
        Pm, Pn = Pn, Pnext
        n += 1
    return None, None, None


def a_of(K, r):
    """Probe in the K-th gap of heights: gamma_K < T < gamma_(K+1); K = 0 is below gamma_1."""
    lo = gam[K] if K >= 1 else mp.mpf(0)
    T = lo + r * (gam[K + 1] - lo)
    return 2 * mp.pi / T


# ------------------------------------------------------------------ A. the chain of the whole
print("\nA. The chain of the whole (beta_n; zero diagonal)")
print("   n : beta_n            n : beta_n            n : beta_n")
rows = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 19, 20, 39, 40, 59, 60, 79, 80, 99, 100, 119, 120, 137, 138, 139]
rows = [n for n in rows if n <= NB]
for i in range(0, len(rows), 3):
    print("   " + "   ".join(f"{n:3d} : {mp.nstr(beta[n], 12):<15s}" for n in rows[i:i + 3]))
dec = sum(1 for n in range(2, NB + 1) if beta[n] < beta[n - 1])
print(f"   beta_n < beta_(n-1) at {dec} of {NB - 1} places; "
      f"beta_(2k)/beta_(2k-1) at k = 5, 20, 35, 50, 65: "
      + ", ".join(mp.nstr(beta[2 * k] / beta[2 * k - 1], 6) for k in (5, 20, 35, 50, 65) if 2 * k <= NB))
m1 = mp.mpf(data["moments"][0])
sb = mp.fsum(bsq[1:])
print(f"   sum_(n<={NB}) beta_n^2 = {mp.nstr(sb, 12)}; m_1 = sum_j X_j = {mp.nstr(m1, 12)} (the full sum of beta_n^2 equals m_1 "
      f"exactly when every zero is simple: in general h_0 - sum beta_n^2 = sum_j (m_j - 1) x_j^2, m_j the multiplicity)")
# A1b scoped (exact, on finite atom sets of the same form tau = sum_j (x_j^2/2)(delta_{x_j} + delta_{-x_j})):
# domain: distinct atoms -> the full chain has sum beta_n^2 = h_0 = m_1 exactly (Bessel with equality: every zero simple);
# edge: a double atom (x_1 = x_2) -> the chain is one atom shorter and h_0 - sum beta_n^2 = sum_j (m_j - 1) x_j^2 = x_1^2 exactly.
from fractions import Fraction as _Fr
def _chain_bsq(xs):
    """beta_n^2 of the even measure with atoms +-x (weight x^2/2 each), exact, by Hankel pivots (Stieltjes); stops at a zero pivot."""
    mom = lambda k: sum(x ** (k + 2) for x in xs) if k % 2 == 0 else _Fr(0)
    dets = [_Fr(1)]
    for n in range(1, 2 * len(xs) + 2):
        M = [[mom(i + j) for j in range(n)] for i in range(n)]
        det = _Fr(1)
        for c in range(n):                                     # exact Gaussian elimination
            p = next((r_ for r_ in range(c, n) if M[r_][c] != 0), None)
            if p is None:
                det = _Fr(0); break
            if p != c:
                M[c], M[p] = M[p], M[c]; det = -det
            det *= M[c][c]
            for r_ in range(c + 1, n):
                fct = M[r_][c] / M[c][c]
                M[r_] = [M[r_][k_] - fct * M[c][k_] for k_ in range(n)]
        if det == 0:
            break
        dets.append(det)
    h = [dets[n + 1] / dets[n] for n in range(len(dets) - 1)]   # pivots h_0, h_1, ...
    return h[0], [h[n] / h[n - 1] for n in range(1, len(h))]
_xs = [_Fr(1), _Fr(1, 2), _Fr(1, 3), _Fr(2, 7)]
_h0, _b = _chain_bsq(_xs)
_xd = [_Fr(1, 2), _Fr(1, 2), _Fr(1, 3), _Fr(2, 7)]               # x_1 = x_2 = 1/2: a double atom
_h0d, _bd = _chain_bsq(_xd)
ok("A1b", sum(_b) == _h0 and len(_b) == 2 * len(_xs) - 1 and _h0d - sum(_bd) == _xd[0] ** 2 and len(_bd) == 2 * (len(_xs) - 1) - 1,
   f"domain: 4 distinct atoms (exact) -> full chain of {len(_b)} coefficients with sum beta^2 = h_0 = {_h0} exactly; "
   f"edge: a double atom -> chain of {len(_bd)} with h_0 - sum beta^2 = {_h0d - sum(_bd)} = x_1^2 (the excess sum (m_j - 1) x_j^2); "
   f"the cached chain (139 coefficients) is a truncation: m_1 - sum_(n<=139) beta_n^2 = {mp.nstr(m1 - sb, 6)} > 0")
# A1: the footing moment by a second route -- m_1 = sum_j x_j^2 = 4 pi^2 sum_j gamma_j^-2 = -2 pi^2 Xi''(0)/Xi(0) (Hadamard
# product of Xi, from zeta) against the m_1 the chain was built from (theta moments, staircase_tiles_independent.py)
mp.mp.dps = 40
_xi = lambda t: (lambda s: s * (s - 1) / 2 * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s))(mp.mpf(1) / 2 + 1j * t).real
m1_had = -2 * mp.pi ** 2 * mp.diff(_xi, 0, 2) / _xi(0)
mp.mp.dps = EVAL_DPS
relA = abs(m1 - m1_had) / m1
ok("A1", relA < mp.mpf(10) ** (-30), f"m_1 of the chain's moments = {mp.nstr(m1, 15)} equals -2 pi^2 Xi''(0)/Xi(0) = 4 pi^2 sum 1/gamma^2 from zeta (rel. diff {mp.nstr(relA, 3)})")
ok("A1-twin", abs(m1 - (m1_had - x[1] ** 2)) / m1 > mp.mpf(10) ** 6 * relA,
   f"failing twin rejected - the same sum with gamma_1 left out misses m_1 by {mp.nstr(x[1] ** 2 / m1, 4)} (relative)")

# ------------------------------------------------------------------ B. controls on the chain
print("\nB. Controls: the chain returns the ordinates; the flux sum returns the Hankel value")
worst = None
for (n, k) in [(20, 1), (40, 1), (40, 3), (80, 5), (NB, 10), (NB, 20), (NB, 30)]:
    z = kth_zero(n, k)
    d = x[k] - z
    print(f"   zero {k:2d} of P_{n:<3d}: x_{k} - zero = {mp.nstr(d, 6):>14s}   (2 pi / zero = {mp.nstr(2 * mp.pi / z, 16)},"
          f" gamma_{k} = {mp.nstr(gam[k], 16)})")
    if (n, k) == (NB, 10):
        worst = abs(d)
    ok(f"B1[{n},{k}]", d > -mp.mpf(10) ** (-45), f"zero {k} of P_{n} is not above x_{k} (resolution 1e-45)")
ok("B2", worst is not None and worst < mp.mpf(10) ** (-12),
   f"the 10th zero of P_{NB} returns gamma_10 to better than 1e-12 in x (control: a wrong chain gives a different number)")
mom = [None] + [mp.mpf(v) for v in data["moments"]]
Yc = x[1] ** 2 / 4
P, f, q, rev, nstar = reading(mp.sqrt(Yc))
mp.mp.dps = 260
momh = [None] + [mp.mpf(v) for v in data["moments"]]
Ych = (2 * mp.pi / mp.zetazero(1).imag) ** 2 / 4
direct = {}
for s, N in ((0, 6), (1, 6)):
    H = mp.matrix(N, N)
    for i in range(N):
        for j in range(N):
            H[i, j] = momh[i + j + 1 + s]
    u = mp.matrix([Ych ** i for i in range(N)])
    sol = mp.lu_solve(H, u)
    direct[2 * N - 1 + s] = Ych ** (1 + s) * mp.fsum(u[i] * sol[i] for i in range(N))
mp.mp.dps = EVAL_DPS
for n in sorted(direct):
    rel = abs(q[n] - direct[n]) / abs(direct[n])
    ok(f"B3[n={n}]", rel < mp.mpf(10) ** (-40),
       f"sum of fluxes = Y^(1+s) u^T H^-1 u from the moments (rel. diff {mp.nstr(rel, 3)})")
# B3-twin: the same comparison with one chain coefficient perturbed (beta_3^2 * (1 + 1e-25)) must be rejected
bsq_keep, beta_keep = bsq[3], beta[3]
bsq[3] = bsq_keep * (1 + mp.mpf(10) ** (-25)); beta[3] = mp.sqrt(bsq[3])
_, _, qt, _, _ = reading(mp.sqrt(Yc))
bsq[3], beta[3] = bsq_keep, beta_keep
relt = min(abs(qt[n] - direct[n]) / abs(direct[n]) for n in sorted(direct))
ok("B3-twin", relt > mp.mpf(10) ** (-40), f"failing twin rejected - with beta_3^2 perturbed by 1e-25 the flux sum misses the Hankel value by {mp.nstr(relt, 3)} (relative)")
rel = max(abs(f[n] + f[n + 1] - Yc * P[n] ** 2) / (Yc * P[n] ** 2) for n in range(1, NB))
# B4 scoped.  Domain: the site law f_n + f_(n+1) = a^2 P_n(a)^2 holds through every order at which no pivot vanishes (beta_n != 0).
# Edge: a vanishing pivot.  With beta_5^2 scaled by eps the law still holds, but the site population at site 5 must grow as 1/eps
# (P_5 ~ 1/beta_5); at eps = 0 the recurrence cannot pass bond 5.
pops = {}
for eps in (mp.mpf(10) ** (-10), mp.mpf(10) ** (-20)):
    keep = (bsq[5], beta[5]); bsq[5] = keep[0] * eps; beta[5] = mp.sqrt(bsq[5])
    Pe, fe, _, _, _ = reading(mp.sqrt(Yc))
    bsq[5], beta[5] = keep
    pops[eps] = (Yc * Pe[5] ** 2, max(abs(fe[n] + fe[n + 1] - Yc * Pe[n] ** 2) / (Yc * Pe[n] ** 2) for n in range(1, 30)))
ratio = pops[mp.mpf(10) ** (-20)][0] / pops[mp.mpf(10) ** (-10)][0]
keep = beta[5]; beta[5] = mp.mpf(0)
try:
    P_seq(mp.sqrt(Yc), 10); stops = False
except ZeroDivisionError:
    stops = True
beta[5] = keep
ok("B4", rel < mp.mpf(10) ** (-50) and max(v[1] for v in pops.values()) < mp.mpf(10) ** (-50) and abs(ratio / mp.mpf(10) ** 10 - 1) < mp.mpf(10) ** (-6) and stops,
   f"domain: f_n + f_(n+1) = a^2 P_n(a)^2 at all {NB - 1} sites (max rel. dev. {mp.nstr(rel, 3)}); edge: with pivot beta_5^2 scaled by 1e-10 and 1e-20 "
   f"the law still holds while the site-5 population grows by {mp.nstr(ratio, 8)} (predicted 1e10), and at beta_5 = 0 the recurrence stops")

# ------------------------------------------------------------------ C. the integer probes
print("\nC. Integer probes a = x_1 / c (first missing integer c)")
known = {int(c): n for c, n in data["tower_step"].items()}     # computed by build_chain from the single-factor towers, not typed in
ok("C0", set(known) >= {2, 3, 4, 5, 6, 7} and all(known[c] < known[c + 1] for c in range(2, 7)),
   f"the Hankel-tower route gives a step for each c = 2..7, increasing with c: {[known[c] for c in range(2, 8)]}")
intrec = {}
for c in range(2, 9):
    a = x[1] / c
    T = c * gam[1]
    K = sum(1 for j in range(1, NG + 1) if gam[j] < T)
    if K >= NG:
        print(f"   c = {c}: height {mp.nstr(T, 8)} is above gamma_{NG}; not read")
        continue
    P, f, q, rev, nstar = reading(a)
    intrec[c] = (a, K, P, f, q, rev, nstar)
    if nstar is None:
        print(f"   c = {c}: K = {K}; no step through order {NB}; reversals so far {len(rev)}")
        continue
    z_at = sum(1 for n in rev if n <= nstar)
    nxt = q[nstar + 1] >= 1 if nstar + 1 <= NB else None
    print(f"   c = {c}: K = {K:2d}  n* = {nstar:3d}  q_n* = {mp.nstr(q[nstar], 8)}  q_(n*+1) = "
          f"{mp.nstr(q[nstar + 1], 8) if nstar + 1 <= NB else 'n/a'}  reversals: {len(rev)} in all, {z_at} before the step,"
          f" last at {rev[-1] if rev else '-'}")
    if c in known:
        ok(f"C1[c={c}]", nstar == known[c], f"step {nstar} equals the Hankel-tower value {known[c]}")
        ok(f"C2[c={c}]", len(rev) == K, f"number of reversals {len(rev)} = number of ordinates below c*gamma_1 = {K}")
        ok(f"C3[c={c}]", nxt is True, "the other tower fails at the next order")

# ------------------------------------------------------------------ D. Sturm accounting over the gap profile
print("\nD. Reversals counted against ordinates (28 gaps x 11 places, K = 3 .. 30)")
RS = ["0.002", "0.01", "0.05", "0.15", "0.30", "0.50", "0.70", "0.85", "0.95", "0.99", "0.998"]
tot_rev = tot_K = 0
bad_count = []
pending_hist = {}
late = []
digit = {0: 0, 1: 0}
nonconsec = []
share_bins = [0] * 6
grid = {}
for K in range(3, 31):
    for rs in RS:
        a = a_of(K, mp.mpf(rs))
        P, f, q, rev, nstar = reading(a)
        grid[(K, rs)] = (nstar, len(rev))
        tot_rev += len(rev)
        tot_K += K
        if len(rev) != K:
            bad_count.append((K, rs, len(rev)))
        if nstar is None:
            continue
        digit[nstar % 2] += 1
        pend = K - sum(1 for n in rev if n <= nstar)
        pending_hist[pend] = pending_hist.get(pend, 0) + 1
        if rev and rev[-1] > nstar:
            late.append((K, rs, nstar, rev[-1]))
        if nstar + 1 <= NB and not q[nstar + 1] >= 1:
            nonconsec.append((K, rs, nstar))
        for n in range(2, NB + 1):
            th = f[n] / (a * a * P[n - 1] ** 2)          # share of site n-1 sent up through bond n
            if th < 0:
                share_bins[0] += 1
            elif th < mp.mpf("0.5"):
                share_bins[1] += 1
            elif th < mp.mpf("0.9"):
                share_bins[2] += 1
            elif th < mp.mpf("0.99"):
                share_bins[3] += 1
            elif th <= 1:
                share_bins[4] += 1
            else:
                share_bins[5] += 1
print(f"   reversals through order {NB}: {tot_rev}; sum of K over the 308 places: {tot_K}")
ok("D1", not bad_count, f"at every place the number of reversals equals K (exceptions: {bad_count[:4]})")
ok("D2", not nonconsec, f"the two towers fail at consecutive orders at every one of the 308 grid places (exceptions: {nonconsec[:4]}); "
   "not universal -- E1 below records the exceptional intervals between grid places")
print(f"   step digit by order n*: ODD {digit[1]}, EVEN {digit[0]}")
print("   reversals still to come when the step occurs (count of places): "
      + ", ".join(f"{k}: {v}" for k, v in sorted(pending_hist.items())))
if late:
    worst = max(late, key=lambda t: mp.mpf(t[3]) / t[2])
    print(f"   places with a reversal after the step: {len(late)}; latest relative to the step: K = {worst[0]}, r = {worst[1]},"
          f" n* = {worst[2]}, last reversal at {worst[3]}")
tot = sum(share_bins)
labels = ["below 0 (reversal)", "0 to 0.5", "0.5 to 0.9", "0.9 to 0.99", "0.99 to 1", "above 1"]
print("   upward share f_n / (a^2 P_(n-1)^2) over all places and orders (flux-modal reading, every state kept):")
for lab, cnt in zip(labels, share_bins):
    print(f"      {lab:<20s} {cnt:6d}  ({100.0 * cnt / tot:5.1f}%)")

# ------------------------------------------------------------------ E. search for places where the towers do not fail consecutively
print("\nE. Search for exceptions to consecutive failure")
G = 3000
viol = []
jumps = []
tested = 0
nosteps = 0
for K in range(0, 31):
    prev = None
    for i in range(G):
        r = (i + 0.5) / G
        if K == 0:
            r = 0.2 + 0.8 * r
        a = float(a_of(K, mp.mpf(r)))
        n, good, fn = step_float(a)
        if n is None:
            nosteps += 1
            prev = None
            continue
        tested += 1
        if not good:
            viol.append((K, r, n, fn))
        if prev is not None and abs(n - prev) > 1:
            jumps.append((K, r, prev, n))
        prev = n
print(f"   double-precision sweep: {tested} places in gaps K = 0 .. 30 ({G} per gap), {nosteps} without a step through order {NB - 1}")
print(f"   candidate exceptions: {len(viol)}; places where n* changes by more than one between neighbours: {len(jumps)}")
confirmed = []
for (K, r, n, fn) in viol:
    a = a_of(K, mp.mpf(r))
    P, f, q, rev, nstar = reading(a)
    if nstar is not None and nstar + 1 <= NB and q[nstar] >= 1 and q[nstar + 1] < 1:
        second = next((n2 for n2 in range(nstar + 1, NB + 1, 2) if q[n2] >= 1), None)
        zidx = sum(1 for n2 in rev if n2 <= nstar + 1)
        confirmed.append((K, r, nstar, q[nstar], q[nstar + 1], second, (nstar + 1) in rev, zidx, len(rev)))
print(f"   confirmed at {EVAL_DPS} digits: {len(confirmed)} of {tested} places ({100.0 * len(confirmed) / tested:.3f}%)")
clusters = {}
for rec in confirmed:
    clusters.setdefault((rec[0], rec[2]), []).append(rec)
print("    K   n*   r from      r to      places  other tower fails at  zero crossing at n*+1  towers (N_1,N_0)  residual")
for (K, ns), recs in sorted(clusters.items()):
    rl, rh = min(t[1] for t in recs), max(t[1] for t in recs)
    seconds = sorted(set(t[5] for t in recs))
    allcross = all(t[6] for t in recs)
    zi = sorted(set(t[7] for t in recs))
    sec = seconds[0]
    N0, N1 = ((ns + 1) // 2, sec // 2) if ns % 2 else ((sec + 1) // 2, ns // 2)
    tot_n = N0 + N1
    bal = (tot_n // 2, (tot_n + 1) // 2)
    print(f"   {K:2d}  {ns:3d}  {rl:.6f}  {rh:.6f}   {len(recs):3d}        {seconds}            "
          f"{'zero ' + str(zi) + ' of ' + str(K) if allcross else 'NO'}        ({N1}, {N0})       ({N1 - bal[0]:+d}, {N0 - bal[1]:+d})")
ok("E2", all(t[6] for t in confirmed), "every exception has a zero of the chain crossing the probe at order n* + 1")
ok("E3", all(t[5] == t[2] + 3 for t in confirmed), "in every exception the other tower fails at order n* + 3")
print("   places where n* changes by more than one between neighbouring sweep points (K, r, n* before, n* after):")
print("      " + "; ".join(f"({K}, {r:.4f}, {u}, {v})" for (K, r, u, v) in jumps))
edge_viol = []
edge_tested = 0
for K in range(1, 31):
    for j in range(3, 25):
        for rr in (mp.mpf(10) ** (-j), 1 - mp.mpf(10) ** (-j)):
            a = a_of(K, rr)
            P, f, q, rev, nstar = reading(a)
            if nstar is None or nstar + 1 > NB:
                continue
            edge_tested += 1
            if q[nstar + 1] < 1:
                edge_viol.append((K, mp.nstr(rr, 6), nstar))
print(f"   near the ordinates (relative distance 1e-3 .. 1e-24, both sides, K = 1 .. 30): {edge_tested} places with a step,"
      f" exceptions {len(edge_viol)} {edge_viol[:4]}")
EXC = len(confirmed) + len(edge_viol)

# ------------------------------------------------------------------ F. where the step sits on the chain
print("\nF. The step against the chain's own turning order and rotation count (mid-gap places)")


def rotation_count(a):
    tot = mp.mpf(0)
    for n in range(1, NB - 1):
        c = (a * a - bsq[n + 1] - beta[n] * beta[n + 2]) / (2 * beta[n + 1] * mp.sqrt(beta[n] * beta[n + 2]))
        if c >= 1:
            ph = mp.mpf(0)
        elif c <= -1:
            ph = mp.pi
        else:
            ph = mp.acos(c)
        tot += ph
    return tot / (2 * mp.pi)


def turning(a):
    n_t = 1
    for n in range(1, NB):
        if beta[n] + beta[n + 1] > a:
            n_t = n + 1
    return n_t


print("    K   r     n*  turning  n*/turning  reversals  rotation count  theta(T)/pi + 1/2   difference")
ratios = []
diffs = []
for K in (3, 6, 9, 12, 15, 18, 21, 24, 27, 30):
    for rs in ("0.15", "0.50", "0.85"):
        a = a_of(K, mp.mpf(rs))
        T = 2 * mp.pi / a
        nstar, nrev = grid[(K, rs)]
        nt = turning(a)
        rc = rotation_count(a)
        smooth = mp.siegeltheta(T) / mp.pi + mp.mpf("0.5")
        ratios.append(mp.mpf(nstar) / nt)
        diffs.append(rc - smooth)
        print(f"   {K:2d}  {rs}  {nstar:3d}   {nt:3d}     {mp.nstr(mp.mpf(nstar) / nt, 5):>7s}     {nrev:3d}      {mp.nstr(rc, 7):>9s}"
              f"        {mp.nstr(smooth, 7):>9s}       {mp.nstr(rc - smooth, 3):>8s}")
print(f"   n*/turning lies between {mp.nstr(min(ratios), 5)} and {mp.nstr(max(ratios), 5)} at these 30 places")
print(f"   rotation count minus (theta(T)/pi + 1/2) lies between {mp.nstr(min(diffs), 3)} and {mp.nstr(max(diffs), 3)}")

# ------------------------------------------------------------------ G. the complete division record of a step
print("\nG. One step under every index form (c = 2 .. 7); u + h = m*c_h + rho_h kept whole")
print("    c   K   order n*  degree n*-1  towers (N_1, N_0) = Phi_2(n*+1)  reversals before/after  rank + rev = n*")
for c in sorted(intrec):
    a, K, P, f, q, rev, nstar = intrec[c]
    if nstar is None:
        continue
    before = sum(1 for n in rev if n <= nstar)
    N1, N0 = (nstar + 1) // 2, (nstar + 2) // 2
    print(f"   {c:2d}  {K:2d}    {nstar:4d}       {nstar - 1:4d}            ({N1:2d}, {N0:2d})                   "
          f"{before:2d} / {K - before:2d}            {nstar - before:3d} + {before:2d} = {nstar}")
    print(f"[RECORD] G1[c={c}]: tower sizes ({N1}, {N0}) -- not a check: ((n*+1)//2, (n*+2)//2) is integer division of n*, balanced by construction")
print("   parity of the same step under each form (O = odd, E = even):")
print("    c   order n*   degree   tower N_0   tower N_1   reversals before   attained rank")
for c in sorted(intrec):
    a, K, P, f, q, rev, nstar = intrec[c]
    if nstar is None:
        continue
    before = sum(1 for n in rev if n <= nstar)
    vals = [nstar, nstar - 1, (nstar + 2) // 2, (nstar + 1) // 2, before, nstar - before]
    print(f"   {c:2d}      " + "          ".join("O" if v % 2 else "E" for v in vals))

# ------------------------------------------------------------------ verdict lines
print()
# E1 is a record, not a test (it passes in both branches); the tests on the exceptions are E2 and E3.
if EXC == 0:
    print(f"[RECORD] E1: no exception to consecutive failure in {tested + edge_tested} places")
else:
    print(f"[RECORD] E1: consecutive failure is NOT universal: {EXC} confirmed exceptions (listed above)")
print(f"\n{sum(out)} of {len(out)} lines pass; time {time.time() - t0:.0f}s")
raise SystemExit(0 if all(out) else 1)
