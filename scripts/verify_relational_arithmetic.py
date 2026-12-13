#!/usr/bin/env python3
"""Prime-side relational arithmetic verifier (`RA1`–`RA5`, zero zeros used).

Python 3 standard library only (`math`, `sys`). Refuses to run under `python -O`.
Evaluates the fused arithmetic-to-spectral difference decomposition of Theorem E(d):

    D_2 S_c(t) = D_2 R_c(t) - D_2 A_c(t) - D_2 P_c^{chain}(t) - D_2 P_c^{non-chain}(t)

directly from Dirichlet coefficients n <= 60,000, smooth compactly supported bump
profiles f (eps = 0.3, omega = 85.7), cubic-interpolated autocorrelation k = f * f^#,
exact archimedean digamma/integral, and Hermitian Toeplitz eigenvalues + Levinson-Durbin.

Checks:
  RA1: Pole-free zeta(s) with f_perp = h'' - h/4 (R == 0, P^{non-chain} == 0):
       |F(1/2)| < 1e-13, |E(L)|/W < 1, 16x16 Toeplitz PD.
  RA2: Primitive odd L(s, chi_5) (R == 0, P^{non-chain} == 0):
       |E(L)|/W < 1 on [0.65, 10.30], 16x16 Toeplitz PD.
  RA3: Davenport-Heilbronn f_DH fused chain vs. non-chain split:
       P^{chain} alone is bounded (< 1) and 16x16 PD; full P = P^{chain} + P^{non-chain}
       exceeds W (> 2.5) and is 16x16 indefinite; at resonant L_0 = 18*pi/omega, 8x8 Toeplitz
       is already indefinite while every single entry |E(m*L_0)|/W < 1.
  RA4: Fourth-rival shifted Euler product E_{0.3}(s) = L(s-0.3, chi_4) L(s+0.3, chi_4):
       P^{non-chain} == 0 and Lambda(1-s) = Lambda(s), yet |E(L)|/W > 1, 16x16 Toeplitz
       indefinite (Levinson-Durbin sigma_9^2 < 0 at N=10), and |D_2 S(t)| grows in t.
  RA5: Single-factor misplaced exponent L(s-0.3, chi_5) + exact recovery twin:
       |E(+L)|/|E(-L)| grows at rate 2*0.30, and carrying the exponent into the test
       recovers L(s, chi_5) term-by-term to < 1e-13.
"""
import math
import sys

if not __debug__:
    raise SystemExit("verify_relational_arithmetic.py: refusing to run under python -O")

FAILS = []
TOTAL = 0


def check(tag, cond, msg):
    global TOTAL
    TOTAL += 1
    print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}")
    if not cond:
        FAILS.append(tag)


def digamma(z):
    acc = 0.0
    while z < 12.0:
        acc -= 1.0 / z
        z += 1.0
    r = 1.0 / z
    r2 = r * r
    return (
        acc
        + math.log(z)
        - 0.5 * r
        - r2
        * (
            1.0 / 12.0
            - r2 * (1.0 / 120.0 - r2 * (1.0 / 252.0 - r2 * (1.0 / 240.0 - r2 / 132.0)))
        )
    )


def simpson(fn, a, b, n=1200):
    h = (b - a) / n
    s = fn(a) + fn(b)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * fn(a + i * h)
    return s * h / 3.0


EPS = 0.3
OM = 85.7


def bump_d012(u):
    t = u / EPS
    if abs(t) >= 1.0:
        return 0.0, 0.0, 0.0
    q = 1.0 - t * t
    b = math.exp(-1.0 / q)
    db_dt = b * (-2.0 * t / (q * q))
    d2b_dt2 = b * ((4.0 * t * t - 2.0 * q * q - 8.0 * t * t * q) / (q ** 4))
    return b, db_dt / EPS, d2b_dt2 / (EPS * EPS)


def make_autocorr(f_fn, M=1200, n_int=240):
    dv = 4.0 * EPS / M
    tab = []
    for i in range(M + 1):
        v = -2.0 * EPS + i * dv
        lo, hi = max(-EPS, v - EPS), min(EPS, v + EPS)
        tab.append(0.0 if hi <= lo else simpson(lambda u: f_fn(u) * f_fn(u - v), lo, hi, n_int))
    tab = [0.0, 0.0] + tab + [0.0, 0.0]

    def k_fn(v):
        if abs(v) >= 2.0 * EPS:
            return 0.0
        x = (v + 2.0 * EPS) / dv
        i = int(x)
        t = x - i
        j = i + 2
        p0, p1, p2, p3 = tab[j - 1], tab[j], tab[j + 1], tab[j + 2]
        return p1 + 0.5 * t * (
            p2 - p0 + t * (2 * p0 - 5 * p1 + 4 * p2 - p3 + t * (3 * (p1 - p2) + p3 - p0))
        )

    return k_fn


def weil_w0(q, a_list, k_fn, tw=0.0):
    out = math.log(q) - len(a_list) * math.log(math.pi)
    for a in a_list:
        if tw == 0.0:
            near = simpson(
                lambda u: 0.0
                if u == 0.0
                else math.exp(-2 * a * u) * 2.0 * (1.0 - k_fn(u)) / (1.0 - math.exp(-2 * u)),
                0.0,
                2.0 * EPS,
                1200,
            )
        else:
            near = simpson(
                lambda u: 0.0
                if u == 0.0
                else math.exp(-2 * a * u)
                * 2.0
                * (1.0 - math.cosh(tw * u) * k_fn(u))
                / (1.0 - math.exp(-2 * u)),
                0.0,
                2.0 * EPS,
                1200,
            )
        tail = sum(math.exp(-4.0 * (a + j) * EPS) / (a + j) for j in range(300))
        out += digamma(a) + near + tail
    return out


def arch(L, a_list, k_fn, tw=0.0):
    return -sum(
        simpson(
            lambda u: math.exp(-(2 * a + tw) * u) * k_fn(u - L) / (1.0 - math.exp(-2 * u)),
            L - 2.0 * EPS,
            L + 2.0 * EPS,
            300,
        )
        for a in a_list
    )


def logder(coef, N):
    c = [0.0] * (N + 1)
    for n in range(2, N + 1):
        c[n] = coef(n) * math.log(n)
    for d in range(2, N // 2 + 1):
        if c[d] != 0.0:
            for m in range(2, N // d + 1):
                c[m * d] -= coef(m) * c[d]
    return c


def sieve(N):
    sv = bytearray(b"\x01") * (N + 1)
    sv[0] = sv[1] = 0
    for i in range(2, int(N ** 0.5) + 1):
        if sv[i]:
            sv[i * i :: i] = bytes(len(sv[i * i :: i]))
    return sv


def prime_power_mask(N):
    sv = sieve(N)
    pp = bytearray(N + 1)
    for p in range(2, N + 1):
        if sv[p]:
            q = p
            while q <= N:
                pp[q] = 1
                q *= p
    return pp


def fin(L, cs, k_fn):
    lo, hi = L - 2.0 * EPS, L + 2.0 * EPS
    out = [0j] * len(cs)
    n_lo = max(2, int(math.exp(lo)))
    n_hi = min(len(cs[0]) - 1, int(math.exp(hi)) + 1)
    for n in range(n_lo, n_hi + 1):
        v = k_fn(math.log(n) - L)
        if v:
            v /= math.sqrt(n)
            for i, c in enumerate(cs):
                out[i] += c[n] * v
    return out


def herm_eigs(A):
    n = len(A)
    m = 2 * n
    M = [[0.0] * m for _ in range(m)]
    for i in range(n):
        for j in range(n):
            z = complex(A[i][j])
            M[i][j] = M[i + n][j + n] = z.real
            M[i][j + n] = -z.imag
            M[i + n][j] = z.imag
    for _ in range(100):
        max_off = 0.0
        for p in range(m):
            for q in range(p + 1, m):
                apq = M[p][q]
                if abs(apq) > max_off:
                    max_off = abs(apq)
                if abs(apq) < 1e-13:
                    continue
                app, aqq = M[p][p], M[q][q]
                tau = (aqq - app) / (2.0 * apq)
                t = math.copysign(1.0 / (abs(tau) + math.hypot(1.0, tau)), tau) if tau != 0.0 else 1.0
                c = 1.0 / math.hypot(1.0, t)
                s = t * c
                M[p][p] = app - t * apq
                M[q][q] = aqq + t * apq
                M[p][q] = M[q][p] = 0.0
                for r in range(m):
                    if r != p and r != q:
                        arp, arq = M[r][p], M[r][q]
                        M[r][p] = M[p][r] = c * arp - s * arq
                        M[r][q] = M[q][r] = s * arp + c * arq
        if max_off < 1e-12:
            break
    eigs = sorted(M[i][i] for i in range(m))
    return [0.5 * (eigs[2 * i] + eigs[2 * i + 1]) for i in range(n)]


def toeplitz_min_eig(col):
    n = len(col)
    T = [
        [col[abs(i - j)] if i >= j else col[abs(i - j)].conjugate() for j in range(n)]
        for i in range(n)
    ]
    return herm_eigs(T)[0]


def levinson_schur(col):
    sigma2 = [col[0].real]
    gammas = []
    a = []
    for n in range(1, len(col)):
        delta = col[n]
        for idx in range(1, n):
            delta += a[idx - 1] * col[n - idx]
        if abs(sigma2[-1]) < 1e-15:
            break
        g = -delta / sigma2[-1]
        gammas.append(g)
        a = [a[idx] + g * a[n - 2 - idx].conjugate() for idx in range(n - 1)] + [g]
        sigma2.append(sigma2[-1] * (1.0 - abs(g) ** 2))
    return sigma2, gammas


def main():
    N = 60000
    pp = prime_power_mask(N)
    sv = sieve(N)

    kap = (math.sqrt(10.0 - 2.0 * math.sqrt(5.0)) - 2.0) / (math.sqrt(5.0) - 1.0)
    A5 = {1: 1.0, 2: kap, 3: -kap, 4: -1.0, 0: 0.0}
    C5 = {1: 1 + 0j, 2: 1j, 3: -1j, 4: -1 + 0j, 0: 0j}
    C4 = {0: 0.0, 1: 1.0, 2: 0.0, 3: -1.0}

    LC = [0j] * (N + 1)
    LE4 = [0.0] * (N + 1)
    LZ = [0.0] * (N + 1)
    for p in range(2, N + 1):
        if sv[p]:
            q = p
            lp = math.log(p)
            while q <= N:
                LC[q] = C5[q % 5] * lp
                LE4[q] = C4[q % 4] * lp * (q ** 0.30 + q ** (-0.30))
                LZ[q] = lp
                q *= p

    LD = logder(lambda n: A5[n % 5], N)
    LD_chain = [LD[n] if pp[n] else 0.0 for n in range(N + 1)]
    LD_nonchain = [0.0 if pp[n] else LD[n] for n in range(N + 1)]

    tw = -0.30
    LT_pos = [LC[n] * (n ** (-tw)) if n else 0j for n in range(N + 1)]
    LT_neg = [LC[n].conjugate() * (n ** tw) if n else 0j for n in range(N + 1)]

    nrm = math.sqrt(simpson(lambda u: (bump_d012(u)[0] * math.cos(OM * u)) ** 2, -EPS, EPS, 2000))
    f = lambda u: bump_d012(u)[0] * math.cos(OM * u) / nrm
    k = make_autocorr(f)

    # ---- RA1: Pole-free zeta(s) with f_perp = h'' - h/4 ----
    def f_raw_z(u):
        b, b1, b2 = bump_d012(u)
        c, s = math.cos(OM * u), math.sin(OM * u)
        return (b2 * c - 2.0 * OM * b1 * s - (OM ** 2) * b * c) - 0.25 * (b * c)

    nrm_z = math.sqrt(simpson(lambda u: f_raw_z(u) ** 2, -EPS, EPS, 2000))
    fz = lambda u: f_raw_z(u) / nrm_z
    F_half = simpson(lambda u: fz(u) * math.exp(0.5 * u), -EPS, EPS, 2000)
    kz = make_autocorr(fz)
    Wz = weil_w0(1.0, [0.25], kz)
    k1_z = simpson(lambda u: abs(kz(u)), -2.0 * EPS, 2.0 * EPS, 2400)
    # Step 3 of the proof of Theorem E(d)(3): (1/2)(psi(w/2 + a) - psi(a)) = int_0^oo e^(-2au)(1 - e^(-wu))/(1 - e^(-2u)) du;
    # at a = 1/4, w = 1 both sides are pi/2.
    def _gauss(a_, w_):
        return simpson(lambda u: 0.5 * w_ if u == 0.0 else math.exp(-2 * a_ * u) * (1.0 - math.exp(-w_ * u)) / (1.0 - math.exp(-2 * u)), 0.0, 80.0, 40000)
    assert abs(_gauss(0.25, 1.0) - math.pi / 2) < 1e-9 and abs(0.5 * (digamma(0.75) - digamma(0.25)) - math.pi / 2) < 1e-9
    assert abs(_gauss(0.75, 3.0) - 0.5 * (digamma(2.25) - digamma(0.75))) < 1e-9

    Ez_grid = {}
    mx_z = 0.0
    for L_int in range(65, 1031, 5):
        Lz = L_int * 0.01
        # Theorem E(d)(3): |A_c(L)| <= ||k||_1 e^{-(L - 2 eps)/2} / (1 - e^{-2(L - 2 eps)}) at the shift a = 1/4 of zeta
        assert abs(arch(Lz, [0.25], kz)) <= k1_z * math.exp(-0.5 * (Lz - 2.0 * EPS)) / (1.0 - math.exp(-2.0 * (Lz - 2.0 * EPS))) * (1.0 + 1e-9)
        val = (arch(Lz, [0.25], kz) - fin(Lz, [LZ], kz)[0]).real
        Ez_grid[round(Lz, 2)] = val
        mx_z = max(mx_z, abs(val) / Wz)
    col_z = [complex(Wz)] + [complex(Ez_grid[round(m * 0.65, 2)]) for m in range(1, 16)]
    eig_z = toeplitz_min_eig(col_z) / Wz
    check(
        "RA1",
        abs(F_half) < 1e-13 and mx_z < 1.0 and eig_z > 0.0,
        f"pole-free zeta (R=0, P^non-chain=0): |F(1/2)|={abs(F_half):.2e}, max|E|/W={mx_z:.5f}, T16 min_eig={eig_z:+.5f}",
    )

    # ---- Scan on 0.65 <= L <= 10.30 (step 0.05) for A, C, C_chain, E ----
    W5 = weil_w0(5.0, [0.75], k)
    WE4 = 2.0 * weil_w0(4.0, [0.75], k, tw=tw)
    Etab = {}
    mx_A = 0.0
    mx_C = 0.0
    mx_C_chain = 0.0
    mx_E4 = 0.0
    for L_int in range(65, 1031, 5):
        L = L_int * 0.01
        s5, sdh, sch, se4 = fin(L, [LC, LD, LD_chain, LE4], k)
        a5 = arch(L, [0.75], k)
        ae4 = arch(L, [0.75], k, -0.30) + arch(L, [0.75], k, +0.30)
        EA = a5 - s5
        EC = (a5 - sdh).real
        EC_chain = (a5 - sch).real
        EE4 = (ae4 - se4).real
        Etab[round(L, 2)] = (EA, EC, EC_chain, EE4)
        mx_A = max(mx_A, abs(EA) / W5)
        mx_C = max(mx_C, abs(EC) / W5)
        mx_C_chain = max(mx_C_chain, abs(EC_chain) / W5)
        mx_E4 = max(mx_E4, abs(EE4) / WE4)

    # ---- RA2: Primitive odd L(s, chi_5) ----
    col_A = [complex(W5)] + [Etab[round(m * 0.65, 2)][0] for m in range(1, 16)]
    eig_A = toeplitz_min_eig(col_A) / W5
    check(
        "RA2",
        mx_A < 1.0 and eig_A > 0.0,
        f"primitive L(s, chi_5) (P^non-chain=0): max|E|/W={mx_A:.5f}, T16 min_eig={eig_A:+.5f}",
    )

    # ---- RA3: Davenport-Heilbronn fused chain vs. non-chain split + 8x8 resonant Toeplitz ----
    col_C = [complex(W5)] + [complex(Etab[round(m * 0.65, 2)][1]) for m in range(1, 16)]
    col_Cc = [complex(W5)] + [complex(Etab[round(m * 0.65, 2)][2]) for m in range(1, 16)]
    eig_C = toeplitz_min_eig(col_C) / W5
    eig_Cc = toeplitz_min_eig(col_Cc) / W5

    L0_res = 18.0 * math.pi / OM
    col_Cr = [complex(W5)]
    for m in range(1, 8):
        Lm = m * L0_res
        sdh_r = fin(Lm, [LD], k)[0]
        col_Cr.append(complex((arch(Lm, [0.75], k) - sdh_r).real))
    eig_C8 = toeplitz_min_eig(col_Cr) / W5
    max_scalar_8 = max(abs(col_Cr[m]) / W5 for m in range(1, 8))
    check(
        "RA3",
        mx_C_chain < 1.0
        and eig_Cc > 0.0
        and mx_C > 2.5
        and eig_C < 0.0
        and eig_C8 < 0.0
        and max_scalar_8 < 1.0,
        f"f_DH chain-only max={mx_C_chain:.4f} (T16={eig_Cc:+.4f}>0) vs full max={mx_C:.4f} (T16={eig_C:+.4f}<0); resonant T8={eig_C8:+.4f}<0 with max|entry|/W={max_scalar_8:.4f}<1",
    )

    # ---- RA4: Fourth-rival E_{0.3}(s) = L(s-0.3, chi_4) L(s+0.3, chi_4) ----
    nonchain_e4 = max(abs(LE4[n]) for n in range(2, N + 1) if not pp[n])
    col_E4 = [complex(WE4)] + [complex(Etab[round(m * 0.65, 2)][3]) for m in range(1, 16)]
    eig_E4 = toeplitz_min_eig(col_E4) / WE4
    sigE, _ = levinson_schur(col_E4[:10])
    # Symmetric second difference D_2 S_E(t) at h = 0.35
    def S_E4(t):
        se4 = fin(t, [LE4], k)[0]
        ae4 = arch(t, [0.75], k, -0.30) + arch(t, [0.75], k, +0.30)
        return (ae4 - se4).real

    def D2_E4(t):
        return (S_E4(t + h_d2) - 2.0 * S_E4(t) + S_E4(t - h_d2)) / (h_d2 ** 2)

    h_d2 = 0.35
    d2_lo = max(abs(D2_E4(t)) for t in (1.5, 2.0, 2.5))
    d2_hi = max(abs(D2_E4(t)) for t in (8.5, 9.0, 9.5, 10.0))
    check(
        "RA4",
        nonchain_e4 == 0.0
        and mx_E4 > 1.0
        and eig_E4 < 0.0
        and sigE[9] < 0.0
        and d2_hi > 3.0 * d2_lo,
        f"4th rival E_0.3 (P^non-chain={nonchain_e4}): max|E|/W={mx_E4:.4f}, T16={eig_E4:+.4f}<0, sig_9^2/W={sigE[9]/WE4:+.4f}<0, max|D2([8.5,10])|/max|D2([1.5,2.5])|={d2_hi/d2_lo:.1f}",
    )

    # ---- RA5: Single-factor misplaced exponent L(s-0.3, chi_5) & exact recovery twin ----
    L_test = 10.0
    sp_t, sn_t = fin(L_test, [LT_pos, LT_neg], k)
    Ep_t = arch(L_test, [0.75], k, tw) - sp_t
    En_t = arch(L_test, [0.75], k, -tw) - sn_t
    rate_d = math.log(abs(Ep_t) / abs(En_t)) / (2.0 * L_test)
    sD_rec = sum(
        LT_pos[n] * (n ** (-0.30)) * k(math.log(n) - L_test) / math.sqrt(n)
        for n in range(max(2, int(math.exp(L_test - 2 * EPS))), min(N, int(math.exp(L_test + 2 * EPS)) + 1) + 1)
        if k(math.log(n) - L_test)
    )
    aD_rec = -simpson(
        lambda u: math.exp(-(1.5 - 0.30) * u) * math.exp(-0.30 * u) * k(u - L_test) / (1.0 - math.exp(-2 * u)),
        L_test - 2 * EPS,
        L_test + 2 * EPS,
        300,
    )
    EA_ref = arch(L_test, [0.75], k) - fin(L_test, [LC], k)[0]
    err_rec = abs(EA_ref - (aD_rec - sD_rec))
    check(
        "RA5",
        abs(rate_d - 0.30) < 0.01 and err_rec < 1e-13,
        f"L(s-0.3, chi_5) growth rate={rate_d:.5f} (~0.30); twin with exponent carried into test recovers L(s, chi_5) to {err_rec:.2e}",
    )

    print(f"{TOTAL - len(FAILS)} of {TOTAL} relational arithmetic checks pass")
    raise SystemExit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
