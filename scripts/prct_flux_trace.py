#!/usr/bin/env python3
"""Section 5 flux law, items 7-9 and section 6A item 2: two weightings of one truncation, the first cell, the digits.

Same chain as prct_flux_sexton.py / prct_flux_whole.py (measure on +-x_j, x_j = 2 pi / gamma_j, weights x_j^2 / 2;
t P_n = beta_(n+1) P_(n+1) + beta_n P_(n-1)), read from the 700-digit cache whole_chain_hp_1300_70.json.

M. Two readings of one truncation J_n:
     site form   sum_(k<=n) 1/f_k = Q_n/(a P_n) = sum over positive nodes  2 w_k / (a^2 - z_k^2)   (Gauss weights w_k)
     trace form  -(T/2) D_n'(T)/D_n(T)          = sum over positive nodes  z_k^2 / (a^2 - z_k^2)   (unit weights z_k^2/2)
   with D_n(T) = det(I - (T/2pi) J_n).  Total masses: sum 2 w_k = h_0 at every order, sum z_k^2 = sum_(k<n) beta_k^2,
   so  sum (2 w_k - z_k^2) = h_0 - sum_(k<n) beta_k^2, with h_0 = 4 pi^2 sum_j 1/gamma_j^2 = -2 pi^2 Xi''(0)/Xi(0).
   That difference is the unresolved tail sum_(k>=n) beta_k^2 plus the excess multiplicity sum_j (m_j - 1) x_j^2,
   the second term zero exactly when every zero is simple (section 5 item 7; verify_multiplicity_seat_exact.py).
N. Xi = A_1 + B_1, the first theta cell and the tail, in the notation of prct_flux_whole.py section I:
   the tail transform B_1(T) is positive at every T tested; hence A_1(gamma) < 0 at every ordinate tested, and
   sign Xi'(gamma) = - sign W_1(gamma),  W_1 = A_1 B_1' - A_1' B_1.
O. A digit of 1/p in base b is the lift defect (b r_t - r_(t+1))/p of the remainder orbit, with its character twist;
   the balanced displacement z of the two square classes equals (1 - chi(2)) h(-p) / 2 for primes p = 3 mod 4,
   so the witness polynomial T^2 - 81 at (p, b, d) = (419, 10, 209) is T^2 - h(-419)^2, and z = 0 exactly when p = 7 mod 8.

P. The chain's coefficients are Stieltjes continued-fraction coefficients: beta_k^2 = 4 pi^2 alpha_k with alpha_k those
   of Phi = F'/F computed from the Taylor jet of Xi at 0; J^2 on the even sites is the Jacobi matrix of one tower,
   on the odd sites that of the shifted tower.

Run:  python3 -B prct_flux_trace.py      (needs mpmath)
      about a minute and a half.  Prints only; writes nothing.  Exits nonzero if any line fails.
"""
import cmath
import json
import math
import os
import time

import mpmath as mp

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
mp.mp.dps = 60
h0 = +h0
bsq = [None] + [+v for v in bsq[1:]]
beta = [None] + [mp.sqrt(v) for v in bsq[1:]]
P0 = 1 / mp.sqrt(h0)
gam = [None] + [mp.zetazero(j).imag for j in range(1, 31)]
print(f"chain: beta_1 .. beta_{NB}; h_0 = {mp.nstr(h0, 15)}; setup {time.time() - t0:.0f}s", flush=True)


def xi_of(T):
    s = mp.mpf("0.5") + 1j * T
    return mp.re(mp.mpf("0.5") * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s))


def xi_logder(T):
    s = mp.mpf("0.5") + 1j * T
    v = 1 / s + 1 / (s - 1) - mp.log(mp.pi) / 2 + mp.digamma(s / 2) / 2 + mp.zeta(s, derivative=1) / mp.zeta(s)
    return (1j * v).real


# ------------------------------------------------------------------ M. site form and trace form of one truncation
print("\nM. One truncation, two weightings of its nodes (site form: Gauss weights; trace form: unit weights)")
mp.mp.dps = 30
x0 = xi_of(mp.mpf(0))
d2 = mp.diff(xi_of, mp.mpf(0), 2)
mp.mp.dps = 60
rule = -2 * mp.pi ** 2 * d2 / x0
ok("M0", abs(rule - h0) < mp.mpf(10) ** (-18), f"h_0 (theta moments) = -2 pi^2 Xi''(0)/Xi(0) (zeta route): {mp.nstr(h0, 20)} against {mp.nstr(rule, 20)}")
tails = {}
for n in (20, 40, 80, 120, 140):
    tails[n] = h0 - mp.fsum(bsq[k] for k in range(1, n))
seq = [tails[n] for n in (20, 40, 80, 120, 140)]
ok("M1", all(v > 0 for v in seq) and all(seq[i] > seq[i + 1] for i in range(len(seq) - 1)),
   "tail h_0 - sum_(k<n) beta_k^2 positive and falling: " + ", ".join(f"n={n}: {mp.nstr(tails[n], 6)}" for n in (20, 40, 80, 120, 140)))
Tm = (gam[3] + gam[4]) / 2
for T in (mp.mpf(5), Tm):
    a = 2 * mp.pi / T
    lim = -(T / 2) * xi_logder(T)
    rows = []
    good = True
    for n in (10, 20, 40, 80):
        J = mp.zeros(n, n)
        for k in range(1, n):
            J[k - 1, k] = beta[k]
            J[k, k - 1] = beta[k]
        E, Qm = mp.eigsy(J)
        zs = [E[i] for i in range(n) if E[i] > 0]
        ws = [h0 * Qm[0, i] ** 2 for i in range(n) if E[i] > 0]
        m_gauss = mp.fsum(2 * w for w in ws)
        m_unit = mp.fsum(z * z for z in zs)
        P = [P0, a * P0 / beta[1]]
        Q = [mp.mpf(0), mp.sqrt(h0) / beta[1]]
        for k in range(1, n):
            P.append((a * P[k] - beta[k] * P[k - 1]) / beta[k + 1])
            Q.append((a * Q[k] - beta[k] * Q[k - 1]) / beta[k + 1])
        site_rec = Q[n] / (a * P[n])
        site = mp.fsum(2 * w / (a * a - z * z) for w, z in zip(ws, zs))
        trace = mp.fsum(z * z / (a * a - z * z) for z in zs)
        tail = h0 - mp.fsum(bsq[k] for k in range(1, n))
        good = good and abs(m_gauss - h0) < mp.mpf(10) ** (-40) and abs(m_unit - (h0 - tail)) < mp.mpf(10) ** (-40) \
            and abs(site - site_rec) < mp.mpf(10) ** (-30) * (1 + abs(site))
        tol = mp.mpf(10) ** (-40)
        above = sum(1 for w, z in zip(ws, zs) if 2 * w - z * z > tol * z * z)
        below = sum(1 for w, z in zip(ws, zs) if 2 * w - z * z < -tol * z * z)
        rows.append((n, site - lim, trace - lim, tail, above, below, len(zs) - above - below))
    ok(f"M2[T={mp.nstr(T, 6)}]", good,
       "sum 2w_k = h_0, sum z_k^2 = sum_(k<n) beta_k^2, Q_n/(a P_n) = sum 2w_k/(a^2 - z_k^2) at n = 10, 20, 40, 80")
    for (n, ds, dt, tail, above, below, unres) in rows:
        print(f"   n={n:3d}: site - limit = {mp.nstr(ds, 5):>13}   trace - limit = {mp.nstr(dt, 5):>13}   "
              f"excess sum(2w - z^2) = tail = {mp.nstr(tail, 6)}   nodes above/below unit weight {above}/{below}, "
              f"within 1e-40 of it (atom-hugging, not decided at 60 digits) {unres}")
print(f"   ({time.time() - t0:.0f}s)", flush=True)

# ------------------------------------------------------------------ N. first cell and tail
print("\nN. Xi = A_1 + B_1: the tail is positive, so the first cell is negative at every ordinate")
mp.mp.dps = 22
UMAX = mp.mpf("1.7")
NCELL = 7      # cells n >= 8 are below exp(-64 pi) on u >= 0


def cell(n, u):
    e = mp.exp(u / 2)
    return 2 * (2 * mp.pi ** 2 * n ** 4 * e ** 9 - 3 * mp.pi * n * n * e ** 5) * mp.exp(-mp.pi * n * n * e ** 4)


def transforms(fun, T, der=False):
    pts = [mp.mpf(0)]
    step = mp.pi / T / 2
    while pts[-1] + step < UMAX:
        pts.append(pts[-1] + step)
    pts.append(UMAX)
    A = 2 * mp.quadgl(lambda u: fun(u) * mp.cos(T * u), pts)
    dA = -2 * mp.quadgl(lambda u: u * fun(u) * mp.sin(T * u), pts) if der else None
    return A, dA


first = lambda u: cell(1, u)
tail = lambda u: mp.fsum(cell(n, u) for n in range(2, NCELL + 1))
grid = [mp.mpf(k) for k in range(1, 61)]
Bg = [transforms(tail, T)[0] for T in grid]
Ag = [transforms(first, T)[0] for T in grid]
ok("N1", min(Bg) > 0, f"B_1(T) > 0 at T = 1, 2, ..., 60 (heat time 0); least value {mp.nstr(min(Bg), 5)} at T = {int(grid[Bg.index(min(Bg))])}")
chg = sum(1 for i in range(len(Ag) - 1) if Ag[i] * Ag[i + 1] < 0)
whole = [a + b for a, b in zip(Ag, Bg)]
chw = sum(1 for i in range(len(whole) - 1) if whole[i] * whole[i + 1] < 0)
ok("N1c", chg > 0 and chw > 0 and Ag[0] > 0,
   f"control: on the same grid A_1 changes sign {chg} times and A_1 + B_1 changes sign {chw} times (positivity is not built into the quadrature)")
rowsN = []
for j in range(1, 31):
    T = gam[j]
    A = transforms(first, T)[0]
    B = transforms(tail, T)[0]
    rowsN.append((j, A, B))
ok("N2", all(B > 0 and A < 0 and abs(A + B) < mp.mpf(10) ** (-15) for (_, A, B) in rowsN),
   f"at gamma_1 .. gamma_30: B_1 > 0, A_1 < 0, A_1 + B_1 = 0 (largest |A_1 + B_1| = {mp.nstr(max(abs(A + B) for (_, A, B) in rowsN), 3)})")
mp.mp.dps = 30
dxi = [None] + [mp.diff(xi_of, gam[j]) for j in range(1, 31)]
mp.mp.dps = 22
good = True
for j in range(1, 7):
    T = gam[j]
    A, dA = transforms(first, T, der=True)
    B, dB = transforms(tail, T, der=True)
    W = A * dB - dA * B
    good = good and abs(dA + dB - dxi[j]) < mp.mpf(10) ** (-8) * abs(dxi[j]) and abs(W / A - dxi[j]) < mp.mpf(10) ** (-8) * abs(dxi[j])
ok("N3", good and all((dxi[j] < 0) == (j % 2 == 1) for j in range(1, 31)),
   "Xi'(gamma_j) = W_1/A_1 = A_1' + B_1' against the zeta side at j = 1..6; sign Xi'(gamma_j) = (-1)^j at j = 1..30 (zeta side), "
   "so with A_1 < 0: sign W_1(gamma_j) = (-1)^(j+1)")
# the premise at tau = 0 in this variable: cells n >= 2 fall and are convex on u >= 0; the first cell rises at 0
us = [mp.mpf(k) / 50 for k in range(0, 76)]
conv = all(mp.diff(lambda u: cell(n, u), u0, 1) < 0 and mp.diff(lambda u: cell(n, u), u0, 2) > 0 for n in (2, 3, 4, 5) for u0 in us)
rise = mp.diff(lambda u: cell(1, u), mp.mpf(0), 1)
closed = (-8 * mp.pi ** 2 + 30 * mp.pi - 15)
ok("N4", conv and rise > 0 and closed > 0,
   f"cells n = 2..5 fall and are convex at 76 points u in [0, 1.5]; the first cell rises at u = 0 (slope {mp.nstr(rise, 6)}; -8 pi^2 + 30 pi - 15 = {mp.nstr(closed, 6)})")
print(f"   ({time.time() - t0:.0f}s)", flush=True)

# ------------------------------------------------------------------ O. the lift defect, its twist, and the square-class displacement as a class number
print("\nO. Digits as lift defects; the character twist; the square-class displacement and h(-p)")


def prim_root(p):
    fac = set()
    m = p - 1
    q = 2
    while q * q <= m:
        while m % q == 0:
            fac.add(q)
            m //= q
        q += 1
    if m > 1:
        fac.add(m)
    g = 2
    while any(pow(g, (p - 1) // f, p) == 1 for f in fac):
        g += 1
    return g


def twist_check(p, b, wrong=False):
    g = prim_root(p)
    ind = {pow(g, e, p): e for e in range(p - 1)}
    r = [1]
    while True:
        nx = (b * r[-1]) % p
        if nx == 1:
            break
        r.append(nx)
    L = len(r)
    d = [(b * r[t] - r[(t + 1) % L]) // p for t in range(L)]
    digits_ok = all(0 <= v < b for v in d) and all((b * r[t]) // p == d[t] for t in range(L))
    worst = 0.0
    for k in range(p - 1):
        chi = lambda y: cmath.exp(2j * math.pi * k * ind[y % p] / (p - 1))
        lhs = sum(d[t] * chi(r[t]).conjugate() for t in range(L))
        fac = (b - 1) if wrong else (b - chi(b))
        rhs = fac / p * sum(r[t] * chi(r[t]).conjugate() for t in range(L))
        worst = max(worst, abs(lhs - rhs))
    return digits_ok, worst, L


cases = [(7, 10), (17, 10), (19, 10), (23, 10), (13, 10), (41, 10), (7, 2), (31, 2), (97, 10)]
res = [twist_check(p, b) for p, b in cases]
ok("O1", all(dg and w < 1e-8 for dg, w, _ in res),
   "digit d_t = (b r_t - r_(t+1))/p (the lift defect of the remainder orbit) and sum_t d_t conj(chi)(r_t) = ((b - chi(b))/p) sum_t r_t conj(chi)(r_t), every character, "
   + ", ".join(f"({p},{b}; L={L})" for (p, b), (_, _, L) in zip(cases, res)))
bad = twist_check(23, 10, wrong=True)[1]
ok("O1c", bad > 1e-3, f"control: with b - 1 in place of b - chi(b) the identity fails at (23,10) by {bad:.3f}")


def class_number(p):
    D = -p
    h = 0
    a = 1
    while 3 * a * a <= -D:
        for bq in range(-a + 1, a + 1):
            num = bq * bq - D
            if num % (4 * a) == 0:
                c = num // (4 * a)
                if c > a or (c == a and bq >= 0):
                    h += 1
        a += 1
    return h


def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))


def z_square_class(p):
    qr = {(y * y) % p for y in range(1, p)}
    tot = sum((y if 2 * y < p else y - p) for y in qr)
    if tot % p: raise SystemExit(f"prct_flux_trace.py: square-class sum not divisible by p = {p}")
    return tot // p


ps = [p for p in range(7, 600) if is_prime(p) and p % 4 == 3]
rowsO = []
for p in ps:
    chi2 = 1 if pow(2, (p - 1) // 2, p) == 1 else -1
    rowsO.append((p, z_square_class(p), class_number(p), chi2))
ok("O2", all(z == (1 - c2) * h // 2 for (_, z, h, c2) in rowsO),
   f"balanced displacement on the two square classes: z = (1 - chi(2)) h(-p)/2 at all {len(ps)} primes p = 3 mod 4, 7 <= p < 600 (h from reduced forms)")
ok("O2c", not all(z == (2 - c2) * h // 2 for (_, z, h, c2) in rowsO), "control: (2 - chi(2)) h/2 in place of (1 - chi(2)) h/2 fails")
z419 = [r for r in rowsO if r[0] == 419][0]
ok("O3", z419[1] == 9 and z419[2] == 9 and all((z == 0) == (p % 8 == 7) for (p, z, _, _) in rowsO),
   f"p = 419: z = {z419[1]} = h(-419) = {z419[2]}, so the witness T^2 - 81 at (419, 10, 209) is T^2 - h(-419)^2; z = 0 exactly at p = 7 mod 8")
L419 = twist_check(419, 10)[2]
ok("O4", L419 % 209 == 0 and L419 in (209, 418), f"ord_419(10) = {L419}, a multiple of d = 209, so K = <10^(L/209)> is the group of squares")

# ------------------------------------------------------------------ P. the chain is the Stieltjes S-fraction of Phi
print("\nP. The chain's coefficients are the Stieltjes continued-fraction coefficients of Phi = F'/F, from the Taylor jet of Xi")
mp.mp.dps = 80
tay = mp.taylor(xi_of, mp.mpf(0), 8)                      # Xi(t) = sum tay[k] t^k near 0
cF = [(-1) ** n * tay[2 * n] / tay[0] for n in range(5)]  # F(x) = sum c_n x^n with F(-t^2) = Xi(t)/Xi(0)   (PT1, PT7)
phi = []
for n in range(4):                                        # F' = Phi F   (TMP4)
    phi.append((n + 1) * cF[n + 1] - mp.fsum(phi[k] * cF[n - k] for k in range(n)))
mu = [(-1) ** n * phi[n] for n in range(4)]               # Phi = sum (-1)^n mu_n x^n   (PT1)
q10, q11, q12 = mu[1] / mu[0], mu[2] / mu[1], mu[3] / mu[2]   # PT104
e10, e11 = q11 - q10, q12 - q11
q20 = q11 * e11 / e10
alpha = [None, q10, e10, q20]                             # PT107: alpha_1 = q_(1,0), alpha_2 = e_(1,0), alpha_3 = q_(2,0)
mp.mp.dps = 60
dev = max(abs(4 * mp.pi ** 2 * alpha[k] / bsq[k] - 1) for k in (1, 2, 3))
ok("P1", dev < mp.mpf(10) ** (-20) and abs(4 * mp.pi ** 2 * mu[0] / h0 - 1) < mp.mpf(10) ** (-20),
   f"beta_k^2 = 4 pi^2 alpha_k for k = 1, 2, 3 with alpha from the zeta-side Taylor jet of Xi at 0 (largest relative deviation {mp.nstr(dev, 3)}); "
   f"h_0 = 4 pi^2 mu_0; alpha_1, alpha_2, alpha_3 = {mp.nstr(alpha[1], 8)}, {mp.nstr(alpha[2], 8)}, {mp.nstr(alpha[3], 8)}")
m = 4
J = mp.zeros(2 * m, 2 * m)
for k in range(1, 2 * m):
    J[k - 1, k] = beta[k]
    J[k, k - 1] = beta[k]
J2 = J * J
good = abs(J2[0, 0] - bsq[1]) < mp.mpf(10) ** (-50)
for k in range(1, m):
    good = good and abs(J2[2 * k, 2 * k] - (bsq[2 * k] + bsq[2 * k + 1])) < mp.mpf(10) ** (-50)
    good = good and abs(J2[2 * k - 2, 2 * k] ** 2 - bsq[2 * k - 1] * bsq[2 * k]) < mp.mpf(10) ** (-50)
odd_ok = all(abs(J2[2 * k + 1, 2 * k + 1] - (bsq[2 * k + 1] + (bsq[2 * k + 2] if 2 * k + 2 < 2 * m else 0))) < mp.mpf(10) ** (-50) for k in range(m))
ok("P2", good and odd_ok and all(abs(J2[i, j]) < mp.mpf(10) ** (-50) for i in range(2 * m) for j in range(2 * m) if (i + j) % 2 == 1),
   "the square of the zero-diagonal chain splits over even and odd sites; on the even sites it is the Jacobi matrix of one tower "
   "(diagonal alpha_1, alpha_(2k) + alpha_(2k+1); couplings squared alpha_(2k-1) alpha_(2k)), on the odd sites that of the shifted tower")

print(f"\n{sum(out)} of {len(out)} lines pass; {time.time() - t0:.0f}s")
raise SystemExit(0 if out and all(out) else 1)
