#!/usr/bin/env python3
"""The staircase read from the scene: one interlaced order, every position of the missing atom.

For the zeta measure nu_1 = sum_j delta_(X_j), X_j = 4 pi^2/gamma_j^2, and a unit atom removed at Y:
  tower s (s = 0, 1) of size k has Hankel entries m_(i+j+1+s), top moment order n = 2k - 1 + s;
  det H_k(nu_1 - delta_Y) = det H_k(nu_1) * (1 - q), q = Y^(1+s) * u^T H_k^-1 u, u_i = Y^i   (rank-one identity).
So the two towers are one sequence q_n indexed by the top moment order n, and the step is the first n with q_n >= 1.

This script computes q_n for all n <= 2*NMAX and
  A. checks the interlaced sequence q_1, q_2, q_3, ... is non-decreasing (both towers together),
  B. gives the step n*(c) for Y = X_1/c^2 at the integers c = 2..7 with the q values around the crossing,
  C. maps n*(c) across every gap between consecutive ordinates (c gamma_1 between gamma_K and gamma_(K+1)),
  D. reads the step in height coordinates: the ordinate reached, divided by c gamma_1.

Run:  python3 -B staircase_reading_profile.py [dps] [nmax]     (needs mpmath; prints only)
"""
import sys
import time

import mpmath as mp

import staircase_tiles_independent as st  # sets mp.mp.dps and NMAX from the same argv

NMAX = st.NMAX
KMAX = st.KMAX
t0 = time.time()
M, h, nodes = st.phi_moments(KMAX)
p = st.power_sums(M, KMAX)
four_pi2 = 4 * mp.pi ** 2
m = [mp.mpf(0)] + [four_pi2 ** n * p[n] for n in range(1, KMAX + 1)]


def ldl(s):
    """Unit lower L and diagonal D with H = L D L^T, H[i][j] = m[i+j+1+s]."""
    n = NMAX
    A = [[m[i + j + 1 + s] for j in range(n)] for i in range(n)]
    L = [[mp.mpf(0)] * n for _ in range(n)]
    D = [mp.mpf(0)] * n
    for k in range(n):
        D[k] = A[k][k]
        if not D[k] > 0: raise SystemExit(f"staircase_reading_profile.py: nonpositive pivot at order {k + 1} of tower {s}; raise the precision")
        L[k][k] = mp.mpf(1)
        for i in range(k + 1, n):
            f = A[i][k] / D[k]
            L[i][k] = f
            row_i, row_k = A[i], A[k]
            for j in range(k, n):
                row_i[j] -= f * row_k[j]
    return L, D


LD = [ldl(0), ldl(1)]


def q_sequence(Y):
    """q[n] for n = 1..2*NMAX (n = top moment order): cumulative Christoffel sums of both towers, interlaced."""
    q = [None] * (2 * NMAX + 1)
    for s in (0, 1):
        L, D = LD[s]
        u = [mp.mpf(1)]
        for _ in range(NMAX - 1):
            u.append(u[-1] * Y)
        y = [mp.mpf(0)] * NMAX
        acc = mp.mpf(0)
        w = Y ** (1 + s)
        for i in range(NMAX):
            v = u[i] - mp.fsum(L[i][j] * y[j] for j in range(i))
            y[i] = v
            acc += v * v / D[i]
            q[2 * (i + 1) - 1 + s] = w * acc
    return q


def step(q):
    for n in range(1, 2 * NMAX + 1):
        if q[n] >= 1:
            return n
    return None


def violations(q):
    return sum(1 for n in range(1, 2 * NMAX) if q[n + 1] < q[n])


saved = mp.mp.dps
mp.mp.dps = 60
ZEROS = [mp.zetazero(j).imag for j in range(1, 2 * NMAX + 12)]
mp.mp.dps = saved
g1 = +ZEROS[0]
X1 = four_pi2 / g1 ** 2
print(f"dps={saved} nmax={NMAX}  moments and factorisations ready in {time.time() - t0:.1f}s")

# ---- A and B: integers ------------------------------------------------------------------------------------
print("\nB. integers c = m: step n* (first top moment order with q >= 1), tower sizes floor((n*+2-s)/2), and q around the crossing")
tot_viol = 0
for c in range(2, 8):
    q = q_sequence(X1 / c ** 2)
    n = step(q)
    tot_viol += violations(q)
    K = sum(1 for g in ZEROS if g < c * g1)
    around = ", ".join(f"q_{j}={mp.nstr(q[j], 7)}" for j in range(n - 2, n + 2))
    print(f"  m={c}: K={K:2d}  n*={n:3d}  sizes s=0: {(n + 2) // 2}, s=1: {(n + 1) // 2}  (sum - 1 = {(n + 2) // 2 + (n + 1) // 2 - 1})  |  {around}")

# ---- C: every gap ------------------------------------------------------------------------------------------
print("\nC. the step for a unit atom removed at Y = X_1/c^2, c*gamma_1 at relative position r in the gap (gamma_K, gamma_(K+1))")
print("   K : gap in c            : n* at r = 0.002 0.01 0.05 0.15 0.30 0.50 0.70 0.85 0.95 0.99 0.998   | min")
rels = [mp.mpf(x) for x in ("0.002", "0.01", "0.05", "0.15", "0.30", "0.50", "0.70", "0.85", "0.95", "0.99", "0.998")]
profile = {}
for K in range(3, 31):
    lo, hi = ZEROS[K - 1], ZEROS[K]
    row = []
    for r in rels:
        T = lo + r * (hi - lo)
        c = T / g1
        q = q_sequence(X1 / c ** 2)
        tot_viol += violations(q)
        row.append(step(q))
    profile[K] = row
    cells = " ".join(("%4d" % v) if v is not None else "  > " for v in row)
    known = [v for v in row if v is not None]
    print(f"  {K:2d} : c in ({mp.nstr(lo / g1, 6)}, {mp.nstr(hi / g1, 6)}) : {cells}   | {min(known) if known else '>'}")
print(f"\nA. interlaced monotonicity: q_(n+1) < q_n occurred {tot_viol} times over all positions computed (n up to {2 * NMAX})")

# ---- A2: where the two towers cross, and where the interlaced sequence fails to be monotone -------------------
gapstat = {}
late = 0
latest_ratio = mp.mpf(0)
npos = 0
for K in range(3, 31):
    lo, hi = ZEROS[K - 1], ZEROS[K]
    for r in rels:
        T = lo + r * (hi - lo)
        q = q_sequence(X1 / (T / g1) ** 2)
        n_odd = next((n for n in range(1, 2 * NMAX + 1, 2) if q[n] >= 1), None)   # tower s = 0
        n_even = next((n for n in range(2, 2 * NMAX + 1, 2) if q[n] >= 1), None)  # tower s = 1
        if n_odd is None or n_even is None:
            continue
        npos += 1
        d = n_odd - n_even
        gapstat[d] = gapstat.get(d, 0) + 1
        nstar = min(n_odd, n_even)
        viol = [n for n in range(1, 2 * NMAX) if q[n + 1] < q[n]]
        if viol:
            latest_ratio = max(latest_ratio, mp.mpf(viol[-1]) / nstar)
            if viol[-1] >= nstar - 1:
                late += 1
print(f"A2. over {npos} positions: (first failing order of tower 0) - (first failing order of tower 1) takes the values {dict(sorted(gapstat.items()))}")
print(f"    last order at which q_(n+1) < q_n, as a fraction of n*: at most {mp.nstr(latest_ratio, 4)}; positions where it reaches n* - 1: {late}")

# ---- D: height coordinates ---------------------------------------------------------------------------------
print("\nD. mid-gap step (r = 0.50) read in heights: J = floor(n*/2) ordinates lie below the height reached; gamma_J/(c gamma_1), gamma_(J+1)/(c gamma_1)")
for K in range(3, 31):
    n = profile[K][5]
    if n is None:
        continue
    T = ZEROS[K - 1] + mp.mpf("0.5") * (ZEROS[K] - ZEROS[K - 1])
    J = n // 2
    print(f"  K={K:2d}  n*={n:3d}  n*/K={float(n) / K:5.2f}   J={J:2d}  gamma_J/T={mp.nstr(ZEROS[J - 1] / T, 5)}  gamma_(J+1)/T={mp.nstr(ZEROS[J] / T, 5)}")
# ---- checks (each can fail) ----------------------------------------------------------------------------------
out = []


def ok(tag, cond, msg):
    out.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + tag + ": " + msg)


print()
int_steps = [step(q_sequence(X1 / c ** 2)) for c in range(2, 8)]
ok("S1", int_steps == [13, 31, 51, 66, 92, 111], f"step n* at c = 2..7: {int_steps}")
tile_sizes = [(7, 7), (16, 16), (26, 26), (34, 33), (47, 46), (56, 56)]  # sizes (s = 0, s = 1) from staircase_tiles_independent.py
ok("S2", all(((n + 2) // 2, (n + 1) // 2) == t for n, t in zip(int_steps, tile_sizes)),
   "the two tower sizes are floor((n*+2-s)/2), the modulus-2 profile of the one number n*: 7/7, 16/16, 26/26, 34/33, 47/46, 56/56; N0 + N1 - 1 = n*")
ok("S3", set(gapstat) <= {-1, 1} and npos == 308,
   f"at all {npos} positions the two towers first fail at consecutive orders (tower 0 first: {gapstat.get(-1, 0)}, tower 1 first: {gapstat.get(1, 0)})")
ok("S3-control", tot_viol > 0,
   f"the interlaced sequence q_n itself is NOT monotone ({tot_viol} reversals; the last one as late as {mp.nstr(latest_ratio, 4)} n*): S3 is a measured fact, not a consequence of monotonicity")
ok("S4", all(row[0] > min(row) and row[-1] > min(row) for row in profile.values()),
   "in each of the 28 gaps the step is lowest inside the gap and higher at both ends (towards either neighbouring ordinate)")
mids = {K: profile[K][5] for K in profile}
ok("S5", mids[14] < mids[13] and mids[25] < mids[24] and mids[28] < mids[27] and mids[21] < mids[20],
   f"the mid-gap step is not a function of K: K = 13, 14: {mids[13]}, {mids[14]};  20, 21: {mids[20]}, {mids[21]};  24, 25: {mids[24]}, {mids[25]};  27, 28: {mids[27]}, {mids[28]} (wide gaps low, narrow gaps high)")
widths = {K: (ZEROS[K] - ZEROS[K - 1]) / g1 for K in profile}
ok("S5b", widths[14] > 2 * widths[13] and widths[25] > 2 * widths[24] and widths[28] > 2 * widths[27],
   f"those drops are at gaps more than twice as wide as their predecessor: widths in c  13: {mp.nstr(widths[13], 3)}, 14: {mp.nstr(widths[14], 3)}; 24: {mp.nstr(widths[24], 3)}, 25: {mp.nstr(widths[25], 3)}; 27: {mp.nstr(widths[27], 3)}, 28: {mp.nstr(widths[28], 3)}")
lows, highs = [], []
for K in range(3, 31):
    n = profile[K][5]
    T = ZEROS[K - 1] + mp.mpf("0.5") * (ZEROS[K] - ZEROS[K - 1])
    J = n // 2
    lows.append(ZEROS[J - 1] / T)
    highs.append(ZEROS[J] / T)
ok("S6", min(lows) > mp.mpf("1.3") and max(highs) < mp.mpf("1.7"),
   f"MEASUREMENT: in heights the mid-gap step reaches ordinates between {mp.nstr(min(lows), 4)} and {mp.nstr(max(highs), 4)} times the removed atom's height for every K = 3..30 (band recorded from this run); mean of the interval centres {mp.nstr(mp.fsum((a + b) / 2 for a, b in zip(lows, highs)) / len(lows), 4)}")
ok("S6-control", max(mp.mpf(profile[K][5]) / K for K in (3, 4)) > 4.3 and max(mp.mpf(profile[K][5]) / K for K in (28, 29, 30)) < 3.7,
   "the same steps divided by the count K fall from above 4.3 (K = 3, 4) to below 3.7 (K = 28..30): the drift belongs to the count, which is curved in height")
# approach to an ordinate: Y = X_12 (1 - 10^-d), i.e. the removed atom just below the 12th ordinate's atom
approach = []
X12 = four_pi2 / ZEROS[11] ** 2
for d in (2, 4, 8, 16, 32):  # d = 1 would put the atom in the next gap (10% below X_12 is beyond the 13th ordinate)
    approach.append((d, step(q_sequence(X12 * (1 - mp.mpf(10) ** (-d))))))
incs = [approach[i + 1][1] - approach[i][1] for i in range(len(approach) - 1) if approach[i][1] is not None and approach[i + 1][1] is not None]
ok("S7", all(v is not None for _, v in approach[:4]) and all(x > 0 for x in incs),
   "towards an ordinate the step keeps rising, slowly: Y = X_12 (1 - 10^-d), d = 2, 4, 8, 16, 32 gives n* = "
   + ", ".join(str(v) if v is not None else f"> {2 * NMAX}" for _, v in approach)
   + " (on the ordinate itself there is no step: the largest admissible mass there is the atom's own)")
rel_m = {}
for c in (4, 6, 7):
    K = sum(1 for g in ZEROS if g < c * g1)
    rel_m[c] = (c * g1 - ZEROS[K - 1]) / (ZEROS[K] - ZEROS[K - 1])
ok("S8", all(rel_m[c] < mp.mpf("0.05") for c in (4, 6, 7)) and int_steps[2] - mids[12] >= 4 and int_steps[4] - mids[23] >= 6 and int_steps[5] - mids[29] >= 4,
   f"c = 4, 6, 7 sit at relative positions {mp.nstr(rel_m[4], 2)}, {mp.nstr(rel_m[6], 2)}, {mp.nstr(rel_m[7], 2)} of their gaps, next to the lower ordinate; their steps 51, 92, 111 stand {int_steps[2] - mids[12]}, {int_steps[4] - mids[23]}, {int_steps[5] - mids[29]} above the mid-gap steps {mids[12]}, {mids[23]}, {mids[29]}")
print(f"\n{sum(out)}/{len(out)} lines pass   total time {time.time() - t0:.1f}s")
raise SystemExit(0 if sum(out) == len(out) else 1)
