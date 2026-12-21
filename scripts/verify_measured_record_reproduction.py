#!/usr/bin/env python3
"""Check the 21 archived measurements (M01–M16) and two later manuscript results (M17–M18).

The checks use different sources of evidence. M11 calculates lap residuals
from the stored zero ordinates. M17 builds its two towers from Taylor coefficients.

  M01 (L145, sec 2):     Coprime (2, 3) lattice near-returns (5,8), (12,19), (41,65), (53,84)
  M02 (L172, Thm 1 of v7.3.28, now Corollary 1.1):     Unbalanced Landau placement eta = 0.982477, c_max = 0.008878, sigma >= 252
  M03 (L201, L467):      Order-reading line ratio at sigma = 4, 6, 10 (0.5000, 0.4998, 0.4990)
  M04 (L232, sec 4.1):   Chebyshev floor-carry residual at n = 5000 (0.4217 n vs (1 - gamma) n)
  M05 (L317, Thm 4):     Generalized Rayleigh quotients rho_N across m_min = 2..5 (--deep adds 6..7)
  M06 (L324-326, L328):  Multiples m*gamma_1 (m <= 23) and closest non-coincidences (0.0729, 0.0927, 0.1119)
  M07 (L352, L857):      Progression means (N=400 for zeta, 100 for Dirichlet; --deep uses 400 for both)
  M08 (L441, sec 5.4):   Six upper-end exceptional stretch intervals (K = 14, 21, 25, 28, 33, 35)
  M09 (L452, sec 5.5):   Positive-source backward-heat toy (arccosh 2 = 1.317) & Gaussian masking
  M10 (L487, sec 5.5):   Exact fold tau_* for zeros (4, 5): -3.9547925 (reconciling -3.95478 typo)
  M11 (L513, sec 5.5):   Lap ledger over 79 zeros below 200 (mean -0.1865 -> -0.187, band 0.9542)
  M12 (L572, sec 5.5):   Far-side zeros (9, 10) at tau = -7: d(eps)/d(-tau) = -Im(F''/F') = 0.615364
  M13 (L600, sec 5.5):   Mirror ratio eps/s across fold (9, 10) (D = 0.125: 1.0125 -> 1.013)
  M14 (L650, sec 5.5):   Slow two (2, 3) three-view table (one-point u = 0.1197 -> 0.120, tau* = -9.114)
  M15 (L690, sec 5.5):   Pair & lobe slope dg/dtau = 2 at fold (9, 10) (exact height 49.6642, slope 2.0000)
  M16 (L886, sec 7):     Flat-density test polynomial minimum (A + beta) K = 2.00914 K at A = 1.4410
  M17 (sec 5.4, Proposition 5.4.7): Two towers of Xi at base point T0 = 10, 18, 23 from Taylor coefficients
  M18 (sec 5.5, Proposition 5.5.4): Unsplit pointwise Pick form of -Xi'/Xi at five points above the axis

Run:
  python3 -B scripts/verify_measured_record_reproduction.py           (M01–M18)
  python3 -B scripts/verify_measured_record_reproduction.py --deep    (also runs 700-dps m_min=6,7 & N=400)

Refuses to run under python -O / PYTHONOPTIMIZE. Requires mpmath >= 1.3.
"""
from __future__ import annotations

import math
import os
import re
import subprocess
import sys
import time

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("verify_measured_record_reproduction.py: refusing to run under python -O")

try:
    import mpmath as mp
except ImportError:
    print("SKIP: mpmath not installed")
    raise SystemExit(1 if "--strict" in sys.argv else 0)

HERE = os.path.dirname(os.path.abspath(__file__))
DEEP = "--deep" in sys.argv
t0 = time.monotonic()
RESULTS: dict[str, bool] = {}


def ok(tag: str, cond: bool, msg: str) -> None:
    if tag in RESULTS:
        raise ValueError(f"duplicate measurement {tag}")
    RESULTS[tag] = bool(cond)
    print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}", flush=True)


# The manuscript sentence a check reproduces is read here and must state the computed values AND the parameters they
# were computed at.  Before this, each check compared its computation with its own typed targets: in v7.3.75-v7.3.76 six
# measured sentences of the manuscript carried other numbers or other parameters with every check green (ERRATA E-103, E-108).
_MANUSCRIPT = open(os.path.join(os.path.dirname(HERE), "RH_UNIFIED_MANUSCRIPT.md"), encoding="utf-8").read()


def stated(fragment: str) -> bool:
    return fragment in _MANUSCRIPT


def tfrac(x: float) -> str:
    from fractions import Fraction
    fr = Fraction(x).limit_denominator(64)
    return str(fr.numerator) if fr.denominator == 1 else f"\\tfrac{fr.numerator}{fr.denominator}"


# ---------------------------------------------------------------------------
# F_tau(z) = 2 int_0^inf e^{tau u^2} Phi(u) cos(z u) du at 40 digits: heat_plane.py's jet on its trapezoid rule
# ---------------------------------------------------------------------------
import abscissa                      # noqa: E402  (the pole model of M03)
import chain as chain_file           # noqa: E402  (the double-precision pass of M08)
import heat_plane as hp              # noqa: E402  (kernel, jet, fold solver, lap residual, horizon rule, density)

mp.mp.dps = 40
_TRAP = hp.trapezoid_nodes(150)


def F_heat(tau, z, dd: int = 0):
    return hp.jets(tau, z, 2, nodes=_TRAP)[dd]


def newton_zero(tau, z):
    for _ in range(30):
        dz = F_heat(tau, z, 0) / F_heat(tau, z, 1)
        z -= dz
        if abs(dz) < mp.mpf("1e-22"):
            return z
    raise RuntimeError(f"Newton did not converge at tau={tau}, z={z}")


# Load regenerated data fixtures from RH/scripts/
FOLD_OF = {int(a): p for a, p in hp.plane("folds").items()}      # each stored fold under the label of its two
ZEROS_V = hp.plane("zeros")

# ===========================================================================
# M01 (L145, sec 2): Coprime (2, 3) lattice near-return displacements
# ===========================================================================
pairs_23 = [(5, 8, 0.430), (12, 19, 0.112), (41, 65, 0.095), (53, 84, 0.017)]
disp_23 = [float(abs(a * 2 * mp.pi / mp.log(2) - b * 2 * mp.pi / mp.log(3))) for a, b, _ in pairs_23]
m01_ok = all(abs(d - ref) < 0.0006 for d, (_, _, ref) in zip(disp_23, pairs_23))
# Failing twin: commensurable pair (2, 4) collides identically at (1, 2)
twin_24 = float(abs(1 * 2 * mp.pi / mp.log(2) - 2 * 2 * mp.pi / mp.log(4)))
_s01 = "\\lvert 2\\pi a/\\log 2 - 2\\pi b/\\log 3\\rvert = " + ",\\ ".join(f"{d:.4f}" for d in disp_23) + "$"
ok(
    "M01",
    m01_ok and twin_24 < 1e-30 and stated(_s01),
    f"L145 (2,3) near-returns (5,8),(12,19),(41,65),(53,84) -> {[round(d, 4) for d in disp_23]} "
    f"(twin commensurable (2,4) exact collision {twin_24:.1e})",
)

# Archived v7.3.28 values that the reproduction is compared with by name
ARCHIVED_TAU45, EXACT_TAU45_5DP = -3.95478, -3.95479

# ===========================================================================
# M02 (L172, Theorem 1): Unbalanced Landau placement constants
# ===========================================================================
eta = max(mp.mpf("0.8") * mp.exp(mp.mpf("0.2")), mp.mpf("1.2") * mp.exp(mp.mpf("-0.2")))
c_max = mp.log((1 + eta) / (2 * eta))
c_pick = mp.mpf("0.008")
# For sigma >= 252 and all theta in (0, 1), (sigma - theta)/(sigma - 2) <= sigma/(sigma - 2) <= e^{0.008}
ratio_252 = mp.mpf(252) / mp.mpf(250)
ratio_100 = mp.mpf(100) / mp.mpf(98)  # failing twin: sigma = 100 violates e^{0.008}
ok(
    "M02",
    abs(eta - mp.mpf("0.982477")) < 1e-6
    and abs(c_max - mp.mpf("0.008878")) < 1e-6
    and c_pick < c_max
    and ratio_252 <= mp.exp(c_pick)
    and ratio_100 > mp.exp(c_pick)
    and stated(f"$c_{{\\max}} = {float(c_max):.6f}$ at $\\eta = {float(eta):.6f}$"),
    f"L172 eta={mp.nstr(eta, 7)}, log((1+eta)/(2eta))={mp.nstr(c_max, 7)} > 0.008; "
    f"sigma=252 ratio {mp.nstr(ratio_252, 6)} <= e^0.008={mp.nstr(mp.exp(c_pick), 6)} (twin sigma=100 fails: {mp.nstr(ratio_100, 6)})",
)

# ===========================================================================
# M03 (L201 & L467, Theorem F / Balance): Order-reading line ratio at sigma = 4, 6, 10
# ===========================================================================
# The pole model and the line reading are abscissa.py's (group order: zeros placed on the line, a double pole at 0;
# the twin plants the quadruple (1/2 +- 0.15) +- i gamma_5).
gam10 = abscissa.ordinates(10)
POLES_ON = abscissa.model_poles(gam10)
POLES_OFF = abscissa.model_poles(gam10, mp.mpf("0.15"), only=4)
# The scene the archived twin was read on, kept beside it: a pole added at 0.65 while the on-line zero stays, no mirror.
# abscissa.py (group balance, S7 and S8) shows the two scenes differ in the remainder of the reading.
POLES_ADDED = list(POLES_ON) + [mp.mpc(mp.mpf("0.65"), gam10[4]), mp.mpc(mp.mpf("0.65"), -gam10[4])]
_read = lambda sigma, j, poles: float(abscissa.read_sup(mp.mpf(sigma), j, poles, 2, gam10))
read_s4, read_s6_90, read_s10_220 = _read(4, 88, POLES_ON), _read(6, 90, POLES_ON), _read(10, 220, POLES_ON)
read_off = _read(6, 132, POLES_OFF)
read_added = _read(6, 132, POLES_ADDED)
spread = max(read_s4, read_s6_90, read_s10_220) - min(read_s4, read_s6_90, read_s10_220)
# The sentence must also say WHICH reading these are.  Until E-156 it printed the root sigma - |A_j(sigma + i gamma_1)|^(-1/j)
# beside the values of the ratio; on this model the root reads 0.4498, 0.3948, 0.4023 at the same orders.
_root = lambda sigma, j: float(mp.mpf(sigma) - abscissa.sup_rung(mp.mpf(sigma), j, POLES_ON, 2, gam10) ** (-mp.mpf(1) / j))
root_s4, root_s6, root_s10 = _root(4, 88), _root(6, 90), _root(10, 220)
_one_pole = float(mp.mpf(4) - mp.mpf("3.5") ** (mp.mpf(89) / 88))          # one unit pole at distance 3.5 under the root
ok(
    "M03",
    abs(read_s4 - 0.5) < 0.0005
    and abs(read_s6_90 - 0.4998) < 0.0002
    and abs(read_s10_220 - 0.4990) < 0.0002
    and spread < 0.0012
    and abs(read_off - 0.65) < 0.005
    and abs(read_added - 0.65) < 0.005
    and read_added < read_off
    and stated(f"returns ${read_s4:.4f}$ at $\\sigma = 4$ ($j = 88$), ${read_s6_90:.4f}$ at $\\sigma = 6$ ($j = 90$), ${read_s10_220:.4f}$ at $\\sigma = 10$ ($j = 220$)")
    and stated(f"lifts the reading to ${read_added:.4f}$") and stated(f"lifts it to ${read_off:.4f}$")
    and stated("the ratio reading $\\sigma - \\sup\\lvert A_j\\rvert/\\sup\\lvert A_{j+1}\\rvert$")
    and stated(f"reading ${root_s4:.4f}$, ${root_s6:.4f}$, ${root_s10:.4f}$ at those three orders")
    and abs(root_s4 - read_s4) > 0.04 and abs(_one_pole - root_s4) < 1e-3,     # twin: the root is not the printed reading
    f"L201/L467 sigma=4(j=88): {read_s4:.5f}, sigma=6(j=90): {read_s6_90:.5f}, sigma=10(j=220): {read_s10_220:.5f}, "
    f"spread={spread:.5f} (twin beta=0.65 at j=132 reads {read_off:.4f} with the zero moved and mirrored, "
    f"{read_added:.4f} with a pole added beside the on-line zero)",
)

# ===========================================================================
# M04 (L232, sec 4.1): Chebyshev floor-carry residual at n = 5000
# ===========================================================================
N_CHEB = 5000
sv = [True] * (N_CHEB + 1)
sv[0] = sv[1] = False
for i in range(2, int(N_CHEB ** 0.5) + 1):
    if sv[i]:
        sv[i * i :: i] = [False] * len(sv[i * i :: i])
primes_5k = [i for i in range(2, N_CHEB + 1) if sv[i]]
carry_sum = 0.0
legendre_sum = 0.0
primes_only_sum = 0.0
for p in primes_5k:
    lp = math.log(p)
    primes_only_sum += lp * ((N_CHEB / p) - (N_CHEB // p))
    pk = p
    while pk <= N_CHEB:
        carry_sum += lp * ((N_CHEB / pk) - (N_CHEB // pk))
        legendre_sum += lp * (N_CHEB // pk)
        pk *= p
ratio_5k = carry_sum / N_CHEB
ratio_primes_only = primes_only_sum / N_CHEB  # failing twin: dropping prime powers h >= 2
ok(
    "M04",
    abs(ratio_5k - 0.4217) < 0.0001
    and abs(legendre_sum - math.lgamma(N_CHEB + 1)) < 1e-9
    and abs(ratio_primes_only - ratio_5k) > 0.005
    and stated(f"numerically ${ratio_5k:.4f}\\,n$ against $(1 - \\gamma)n \\approx {1 - float(mp.euler):.4f}\\,n$ at $n = {N_CHEB}$"),
    f"L232 sum Lambda(r){{n/r}}/n at n=5000 = {ratio_5k:.6f} (1-gamma={1 - float(mp.euler):.6f}; "
    f"Legendre log(5000!) err {abs(legendre_sum - math.lgamma(N_CHEB + 1)):.1e}; "
    f"twin primes-only drops to {ratio_primes_only:.6f})",
)

# ===========================================================================
# M05 (L317, Theorem 4): Generalized Rayleigh quotients rho_N (m_min = 2..5; --deep adds 6..7)
# ===========================================================================
# Compare each transition with its own parameter and both adjacent orders in the manuscript.
ratio_run = subprocess.run(
    [sys.executable, "-B", os.path.join(HERE, "tiles.py"), "ratio"] + (["--all"] if DEEP else []),
    capture_output=True, text=True,
)
ratio_pattern = re.compile(
    r"^\[PASS\] m_min=(\d+): rho_(\d+) = (\S+) > 0 > rho_(\d+) = (\S+)  -- N_jump = (\d+),"
)
expected_tiles = set(range(2, 8 if DEEP else 6))
seen_tiles = set()
ratio_errors = []


def rho_term(order: str) -> str:
    return "\\rho_" + (order if len(order) == 1 else "{" + order + "}")


for line in ratio_run.stdout.splitlines():
    match = ratio_pattern.match(line)
    if match is None:
        continue
    tile, below, positive, at, negative, jump = match.groups()
    m = int(tile)
    sentence = (f"${rho_term(below)} = {float(positive):+.3f} > 0 > {rho_term(at)} = {float(negative):+.3f}$ "
                f"($m_{{\\min}} = {m}$)")
    if m in seen_tiles or int(at) != int(below) + 1 or at != jump or not stated(sentence):
        ratio_errors.append(f"m_min={m}, orders {below}/{at}, values {positive}/{negative}")
    seen_tiles.add(m)
if seen_tiles != expected_tiles:
    ratio_errors.append(f"expected tiles {sorted(expected_tiles)}, found {sorted(seen_tiles)}")
ok("M05", ratio_run.returncode == 0 and not ratio_errors,
   f"tiles.py ratio (exit {ratio_run.returncode}), m_min={sorted(seen_tiles)}; "
   + ("; ".join(ratio_errors) if ratio_errors else "both measured orders compared at each tile"))

# ===========================================================================
# M06 (L324, L325, L326, L328, Theorem 4): Multiples m*gamma_1 (m <= 23) & closest non-coincidences
# ===========================================================================
mp.mp.dps = 30
gam150 = [mp.im(mp.zetazero(j)) for j in range(1, 151)]
g1 = gam150[0]
m2, m4, m7 = 2 * g1, 4 * g1, 7 * g1
bracket_ok = (
    gam150[2] < m2 < gam150[3]
    and gam150[11] < m4 < gam150[12]
    and gam150[28] < m7 < gam150[29]
    and abs(float(m2) - 28.26945) < 1e-4
    and abs(float(m4) - 56.53890) < 1e-4
    and abs(float(m7) - 98.94308) < 1e-4
)
dists = []
for m in range(2, 24):
    d_min, j_best = min((abs(m * g1 - gj), j + 1) for j, gj in enumerate(gam150))
    dists.append((float(d_min), m, j_best))
dists.sort()
closest3 = dists[:3]
noncoinc_ok = (
    closest3[0][1] == 6 and closest3[0][2] == 23 and abs(closest3[0][0] - 0.0729) < 0.0002
    and closest3[1][1] == 4 and closest3[1][2] == 12 and abs(closest3[1][0] - 0.0927) < 0.0002
    and closest3[2][1] == 7 and closest3[2][2] == 29 and abs(closest3[2][0] - 0.1119) < 0.0002
)
# Failing twin: m = 1 coincides identically with gamma_1 (distance 0)
twin_m1 = float(abs(1 * g1 - gam150[0]))
_s06 = (f"${closest3[0][0]:.4f}$ at $m = {closest3[0][1]}$, ${closest3[1][0]:.4f}$ at $m = {closest3[1][1]}$, and ${closest3[2][0]:.4f}$ at $m = {closest3[2][1]}$, "
        f"to $\\gamma_{{{closest3[0][2]}}}$, $\\gamma_{{{closest3[1][2]}}}$ and $\\gamma_{{{closest3[2][2]}}}$")
ok(
    "M06",
    bracket_ok and noncoinc_ok and twin_m1 == 0.0 and stated(_s06),
    f"L324-328 2g1={float(m2):.4f}, 4g1={float(m4):.4f}, 7g1={float(m7):.4f}; "
    f"closest m<=23: |6g1-g23|={closest3[0][0]:.4f}, |4g1-g12|={closest3[1][0]:.4f}, |7g1-g29|={closest3[2][0]:.4f} "
    f"(twin m=1 coincidence dist={twin_m1:.1f})",
)

# ===========================================================================
# M07 (L352, L857, Lemma A.0 & Lemma A.0_chi): Vertical progression means
# ===========================================================================
def zeta_errors_stated(n, errors):
    values = ", ".join(f"{float(err):.3f}" for err in errors)
    return stated(f"at $N = {n}$ the absolute errors round to ${values}$ for "
                  "Theorem A's $Q = 2$ progression and the resonant progressions $m_0 = 2, 3$, respectively")


if DEEP:
    r_p = subprocess.run(
        [sys.executable, "-B", os.path.join(HERE, "tiles.py"), "progression"],
        capture_output=True,
        text=True,
    )
    labels = [
        "Theorem A progression, Q = 2", "resonant, m0 = 2, beta = 1", "resonant, m0 = 3, beta = 2",
        "L(s, chi), chi_-4, generic progression", "L(s, chi), chi_-3, resonant at 2",
        "L(s, chi), complex character mod 5, resonant at 3", "L(s, chi), chi_-4, resonant at the ramified prime 2",
        "L(s, chi), chi_-3, resonant at 2, beta = 0 (the bound attained)",
    ]
    rows = re.findall(r"^\[PASS\] (.+?): A_400 = .+? \|A - L\| = ([\d.eE+-]+)$", r_p.stdout, re.M)
    errors = dict(rows)
    all_present = len(rows) == len(labels) and set(errors) == set(labels)
    matches = all_present and zeta_errors_stated(400, [errors[label] for label in labels[:3]])
    if matches:
        chi_values = ", ".join(f"{float(errors[label]):.3f}" for label in labels[3:])
        matches = stated(f"At $N = 400$, errors are ${chi_values}$ for $\\chi_{{-4}}$ on a generic progression, "
                         "$\\chi_{-3}$ resonant at $2$, a complex character mod $5$ resonant at $3$, "
                         "$\\chi_{-4}$ resonant at its ramified prime $2$, and $\\chi_{-3}$ resonant at $2$ with $\\beta = 0$")
    ok(
        "M07",
        r_p.returncode == 0 and matches,
        f"N=400 progression errors by case: {rows}",
    )
else:
    mp.mp.dps = 15
    N_ZETA = 400
    N_CHI = 100
    half = mp.mpf("0.5")
    A_q2 = mp.fsum(mp.zeta(half + 1j * (2 * g1 * n + g1)) for n in range(N_ZETA, 2 * N_ZETA)) / N_ZETA
    L_r2 = 1 / (1 - mp.power(2, -half - 1j))
    A_r2 = mp.fsum(mp.zeta(half + 1j * (2 * mp.pi / mp.log(2) * n + 1)) for n in range(N_ZETA, 2 * N_ZETA)) / N_ZETA
    L_r3 = 1 / (1 - mp.power(3, -half - 2j))
    A_r3 = mp.fsum(mp.zeta(half + 1j * (2 * mp.pi / mp.log(3) * n + 2)) for n in range(N_ZETA, 2 * N_ZETA)) / N_ZETA
    chi5 = [0, 1, 1j, -1j, -1]
    L_c5 = 1 / (1 - chi5[3] * mp.power(3, -half - 2j))
    A_c5 = mp.fsum(mp.dirichlet(half + 1j * (2 * mp.pi / mp.log(3) * n + 2), chi5) for n in range(N_CHI, 2 * N_CHI)) / N_CHI
    ok(
        "M07",
        abs(A_q2 - 1) < 0.10
        and abs(A_r2 - L_r2) < 0.03
        and abs(A_r3 - L_r3) < 0.02
        and abs(A_r3 - 1) > 0.3
        and abs(A_c5 - L_c5) < 0.15
        and zeta_errors_stated(N_ZETA, [abs(A_q2 - 1), abs(A_r2 - L_r2), abs(A_r3 - L_r3)]),
        f"L352/L857 N={N_ZETA} zeta: A_Q2={mp.nstr(A_q2, 4)} (|A-1|={float(abs(A_q2-1)):.3f}), "
        f"|A_r2-L|={float(abs(A_r2-L_r2)):.3f}, |A_r3-L|={float(abs(A_r3-L_r3)):.3f} (twin vs 1: {float(abs(A_r3-1)):.3f}); "
        f"N={N_CHI} |A_chi5-L|={float(abs(A_c5-L_c5)):.3f} (pass --deep for full N=400 Dirichlet)",
    )

# ===========================================================================
# M08 (L441, sec 5.4): Six upper-end exceptional stretch intervals (K = 14, 21, 25, 28, 33, 35)
# ===========================================================================
_CHAIN = chain_file.Chain(40)
gam38 = [None] + [float(g) for g in gam150[:37]]


def _is_exceptional(a: float) -> tuple[bool, int | None]:
    """The other tower does not fail at the order after the step (chain.py's double-precision pass)."""
    nstar, nxt, _, _ = _CHAIN.forward(a)
    return nxt is False, nstar


stretch_targets = [
    (14, 0.706, 0.02055),
    (21, 0.603, 0.0222),
    (25, 0.8225, 0.0052),
    (28, 0.7575, 0.0049),
    (33, 0.7995, 0.0054),
    (35, 0.7396, 0.0023),
]
stretch_out = []
stretch_raw = []
stretch_ok = True
for K, r_est, dh_ref in stretch_targets:
    w = gam38[K + 1] - gam38[K]
    lo_s, hi_s = max(0.01, r_est - 0.02), min(0.99, r_est + 0.02)
    M = 2000
    hits = []
    for i in range(M + 1):
        r = lo_s + (hi_s - lo_s) * i / M
        ex, ns = _is_exceptional(2 * math.pi / (gam38[K] + r * w))
        if ex:
            hits.append((r, ns))
    if not hits:
        stretch_ok = False
        continue
    r0, r1 = hits[0][0], hits[-1][0]

    def _bis(r_in: float, r_out: float) -> float:
        for _ in range(36):
            rm = 0.5 * (r_in + r_out)
            if _is_exceptional(2 * math.pi / (gam38[K] + rm * w))[0]:
                r_in = rm
            else:
                r_out = rm
        return r_in

    r_lo = _bis(r0, r0 - (hi_s - lo_s) / M)
    r_hi = _bis(r1, r1 + (hi_s - lo_s) / M)
    dh = (r_hi - r_lo) * w
    # Failing twin: mid-gap outside the exceptional interval is non-exceptional
    twin_out = not _is_exceptional(2 * math.pi / (gam38[K] + 0.5 * w))[0]
    stretch_ok = stretch_ok and abs(dh - dh_ref) < 0.0002 and twin_out
    stretch_out.append((K, round(r_lo, 5), round(r_hi, 5), round(dh, 5)))
    stretch_raw.append(dh)
# The sentence of section 5.4 that states these six lengths is read here and must be the computed values to two
# significant digits: in v7.3.75 and v7.3.76 it carried six numbers of which five were not these, with every check green.
_printed = ",\\ ".join(f"{dh:.2g}" for dh in stretch_raw)
_sentence = f"of lengths ${_printed}$ in height"
_manuscript = open(os.path.join(os.path.dirname(HERE), "RH_UNIFIED_MANUSCRIPT.md"), encoding="utf-8").read()
ok(
    "M08",
    stretch_ok and len(stretch_out) == 6 and _sentence in _manuscript,
    f"L441 6 upper-end exceptional stretches (K, r_lo, r_hi, height_len): {stretch_out}; "
    f"section 5.4 states them as computed: {_sentence in _manuscript}",
)

# ===========================================================================
# M09 (L452, sec 5.5): Positive-source heat toy (arccosh 2 = 1.317) & Gaussian masking
# ===========================================================================
mp.mp.dps = 30
q_toy = mp.mpf("0.5")
y_toy = mp.acosh(1 / q_toy)  # 1.316958...
tau_toy = mp.log(1 / q_toy)  # 0.693147...
# Verify F_0(pi + i y_toy) == 0, F_0(x) >= 1 - q > 0 on R, and F_{tau_toy}(pi) == 0
f0_zero = abs(1 + q_toy * mp.cos(mp.pi + 1j * y_toy))
ft_fold = abs(1 + q_toy * mp.exp(tau_toy) * mp.cos(mp.pi))
# Failing twin: q = 1.1 already has real zeros at tau = 0 (min F_0 = -0.1 < 0)
twin_q11 = float(1 - 1.1)
b0, th, logY = 0.75, 0.5, 20.0
g_mask_1e2 = math.sqrt((b0 ** 2 - th ** 2) + 2 * (b0 - th) / 1e-2 * logY)
g_mask_1e1 = math.sqrt((b0 ** 2 - th ** 2) + 2 * (b0 - th) / 1e-1 * logY)
ok(
    "M09",
    f0_zero < 1e-28
    and ft_fold < 1e-28
    and abs(float(y_toy) - 1.316958) < 1e-5
    and abs(float(tau_toy) - 0.693147) < 1e-5
    and abs(g_mask_1e2 - 31.628) < 0.01
    and abs(g_mask_1e1 - 10.016) < 0.01
    and twin_q11 < 0
    and stated(f"$\\gamma_0 > {g_mask_1e2:.2f}$ at $t = 0.01$ and $\\gamma_0 > {g_mask_1e1:.2f}$ at $t = 0.1$ "
               f"for $\\beta_0 = {tfrac(b0)}, \\theta = {tfrac(th)}, \\log Y = {tfrac(logY)}$"),
    f"L452 toy q=1/2: zero at pi+{float(y_toy):.6f}i (tau*={float(tau_toy):.6f}); "
    f"masking |gamma_0|={g_mask_1e2:.2f} (t=1e-2), {g_mask_1e1:.2f} (t=1e-1); twin q=1.1 min F_0={twin_q11:.1f} < 0",
)

# ===========================================================================
# M10 (L487, sec 5.5): Exact fold tau_* for zeros (4, 5) — reconciling -3.95479 vs -3.95478
# ===========================================================================
mp.mp.dps = 40
h45_ref, tau45_ref = mp.mpf(FOLD_OF[4][0]), mp.mpf(FOLD_OF[4][1])
# Newton in (x, tau) on F = F_x = 0 from a rough start (heat_plane.py's fold solver on the same nodes)
x_f, t_f = hp.solve_fold(_TRAP, 2 * h45_ref + mp.mpf("0.01"), tau45_ref - mp.mpf("0.01"), tol=mp.mpf("1e-24"))
# Failing twin: shifting tau by +0.01 breaks F = F_x = 0
twin_f45 = abs(F_heat(t_f + mp.mpf("0.01"), x_f, 0))
ok(
    "M10",
    abs(t_f - tau45_ref) < 1e-12
    and abs(x_f / 2 - h45_ref) < 1e-12
    and abs(float(t_f) - (-3.9547925)) < 1e-6
    and abs(float(t_f) - ARCHIVED_TAU45) < 1.5e-5 and round(float(t_f), 5) == EXACT_TAU45_5DP   # the archived 5-decimal value is one unit off
    and twin_f45 > 1e-12,
    f"L487 fold (4,5) exact tau*={mp.nstr(t_f, 10)}, height={mp.nstr(x_f/2, 9)} "
    f"(reconciles old {ARCHIVED_TAU45} 1-ulp rounding vs exact {EXACT_TAU45_5DP}; twin shifted |F|={float(twin_f45):.2e})",
)

# ===========================================================================
# M11 (L513, sec 5.5): Lap ledger on 79 zeros below 200 (mean -0.1865 -> -0.187)
# ===========================================================================
mp.mp.dps = 30
G79 = [mp.mpf(z["gamma"]) for z in ZEROS_V]
height_limit = 200
r79 = hp.lap_residuals(G79)
gaps78 = [G79[j + 1] - G79[j] for j in range(78)]
mnn = hp.horizon_twos(gaps78, ends=True)
drops_fold = [r79[j] - r79[j + 1] for j in mnn]
drops_rest = [r79[j] - r79[j + 1] for j in range(78) if j not in set(mnn)]
mean_fold = float(mp.fsum(drops_fold) / len(drops_fold))
mean_rest = float(mp.fsum(drops_rest) / len(drops_rest))
band_actual = float(max(r79) - min(r79))
# Control: sorted gaps give a band > 10 laps
dr_sorted = sorted(r79[j + 1] - r79[j] for j in range(78))
acc = [mp.mpf(0)]
for d in dr_sorted:
    acc.append(acc[-1] + d)
band_sorted = float(max(acc) - min(acc))
ok(
    "M11",
    len(G79) == mp.nzeros(height_limit) and max(G79) < height_limit and len(mnn) == 28
    and abs(mean_fold - 0.3455) < 0.0005
    and abs(mean_rest - (-0.1865)) < 0.0005
    and abs(band_actual - 0.9542) < 0.001
    and band_sorted > 11.0
    and stated(f"mean drop $+{mean_fold:.4f}$ at the {len(drops_fold)} folding twos and ${mean_rest:.4f}$ at the other {len(drops_rest)} gaps")
    and stated(f"Across {len(G79)} zeros below {height_limit} the residual band has width ${band_actual:.4f}$"),
    f"L513 79 zeros: 28 folding twos mean drop +{mean_fold:.4f}, 50 rest mean {mean_rest:.4f} (rounds to -0.187), "
    f"band {band_actual:.4f} (control sorted gaps band {band_sorted:.2f} laps)",
)

# ===========================================================================
# M12 (L572, sec 5.5): Far-side tracked zeros (9, 10) at tau = -7
# ===========================================================================
mp.mp.dps = 40
z_m7 = newton_zero(mp.mpf(-7), mp.mpc("103.75", "4.15"))
z_m7p = newton_zero(mp.mpf("-7.0001"), z_m7)
z_m7m = newton_zero(mp.mpf("-6.9999"), z_m7)
deps_fd = float((abs(z_m7p.imag) - abs(z_m7m.imag)) / mp.mpf("0.0002"))
vel_m7 = F_heat(mp.mpf(-7), z_m7, 2) / F_heat(mp.mpf(-7), z_m7, 1)
deps_exact = float(-vel_m7.imag)
# Failing twin: wrong sign (+Im(F''/F')) disagrees completely
ok(
    "M12",
    abs(deps_fd - deps_exact) < 1e-8 and abs(deps_exact - 0.615364) < 1e-5 and abs(deps_fd - (-deps_exact)) > 1.0
    and stated(f"At $\\tau=-7$ we find $d\\varepsilon/d(-\\tau)=-\\mathrm{{Im}}(F''/F')={deps_exact:.6f}$"),
    f"L572 tau=-7 zeros (9,10): d(eps)/d(-tau)={deps_fd:.6f}, -Im(F''/F')={deps_exact:.6f} "
    f"(exact agreement {abs(deps_fd - deps_exact):.1e}; reconciles old coarse-step -0.615377)",
)

# ===========================================================================
# M13 (L600, sec 5.5): Mirror ratio eps/s across fold (9, 10)
# ===========================================================================
h9_ref, ts9 = mp.mpf(FOLD_OF[9][0]), mp.mpf(FOLD_OF[9][1])
D_all = [
    mp.mpf("0.125"), mp.mpf("0.375"), mp.mpf("0.625"), mp.mpf("0.875"),
    mp.mpf("1.125"), mp.mpf("1.375"), mp.mpf("1.625"), mp.mpf("1.8125"),
]
D_keep = {mp.mpf("0.125"), mp.mpf("0.625"), mp.mpf("1.125"), mp.mpf("1.625"), mp.mpf("1.8125")}
eps_over_s = []
z1_cur = 2 * h9_ref - mp.sqrt(2 * D_all[0])
z2_cur = 2 * h9_ref + mp.sqrt(2 * D_all[0])
zc_cur = mp.mpc(2 * h9_ref, mp.sqrt(2 * D_all[0]))
for D in D_all:
    z1_cur = newton_zero(ts9 + D, z1_cur)
    z2_cur = newton_zero(ts9 + D, z2_cur)
    zc_cur = newton_zero(ts9 - D, zc_cur)
    if D in D_keep:
        s_val = (z2_cur - z1_cur) / 2
        eps_val = abs(zc_cur.imag)
        eps_over_s.append(float(eps_val / s_val))
ref_ratios = [1.0125, 1.0640, 1.1181, 1.1748, 1.1968]
# Failing twin: local parabola predicts eps/s = 1.000, off by ~19.7% at D = 1.8125
ok(
    "M13",
    all(abs(r - rr) < 0.0005 for r, rr in zip(eps_over_s, ref_ratios)) and abs(eps_over_s[-1] - 1.0) > 0.19
    and stated("The ratios $\\varepsilon/s$ are $" + ",".join(f"{v:.4f}" for v in eps_over_s)
               + f"$ over $D={min(D_keep)}\\dots{max(D_keep)}$"),
    f"L600 eps/s at D=[0.125..1.8125]: {[round(v, 4) for v in eps_over_s]} "
    f"(D=0.125 is {eps_over_s[0]:.4f}, archived as {ref_ratios[0]}; local parabola twin eps/s=1 misses by {100*(eps_over_s[-1]-1):.1f}%)",
)

# ===========================================================================
# M14 (L650, sec 5.5): Slow two (2, 3) three-view table row (u = 0.1197 -> 0.120)
# ===========================================================================
g2, g3 = mp.mpf(ZEROS_V[1]["gamma"]), mp.mpf(ZEROS_V[2]["gamma"])
v2, v3 = mp.mpf(ZEROS_V[1]["v"]), mp.mpf(ZEROS_V[2]["v"])
x2, x3 = 2 * g2, 2 * g3
s23 = (x3 - x2) / 2
e23 = 1 - (x3 - x2) / 4 * (v3 - v2)
R23 = e23 / (2 * s23 * s23)
u_two, k_two = float(1 - e23), float(4 * R23)
t_two = float(mp.log(1 - e23) / (4 * R23))
rho23 = hp.density((x2 + x3) / 2)
u_gap, k_gap = float(mp.cos(mp.pi * rho23 * s23)), float((mp.pi * rho23) ** 2)
t_gap = float(mp.log(mp.cos(mp.pi * rho23 * s23)) / ((mp.pi * rho23) ** 2))
# One-point extremum between zeros 2, 3 directly from F_heat(0, x)
lo_e, hi_e = x2 + mp.mpf("0.1"), x3 - mp.mpf("0.1")
flo = F_heat(0, lo_e, 1)
for _ in range(90):
    mid = (lo_e + hi_e) / 2
    if (F_heat(0, mid, 1) > 0) == (flo > 0):
        lo_e = mid
    else:
        hi_e = mid
xe = (lo_e + hi_e) / 2
f0e, _f1e, f2e, f3e, f4e = hp.jets(mp.mpf(0), xe, 4, nodes=_TRAP)
G_pt = -2 * f0e / f2e
Q_pt = (f2e * f4e - f3e * f3e) / (f2e * f2e)
e_pt = -G_pt * Q_pt / 2
u_pt, k_pt = float(1 - e_pt), float(-Q_pt)
t_pt = float(mp.log(1 - e_pt) / (-Q_pt))
# Failing twin: mixing u from one-point with kappa from gap+density misses fold (-12.4945) by > 50%
t_mix = float(mp.log(1 - e_pt) / ((mp.pi * rho23) ** 2))
t_fold23 = float(mp.mpf(FOLD_OF[2][1]))
ok(
    "M14",
    abs(u_two - 0.337) < 0.002
    and abs(t_two - (-13.04)) < 0.02
    and abs(u_gap - 0.273) < 0.002
    and abs(t_gap - (-12.34)) < 0.02
    and abs(u_pt - 0.1197) < 0.0005
    and abs(t_pt - (-9.114)) < 0.005
    and abs(t_mix / t_fold23 - 1) > 0.5
    and stated(f"For $2,3$ the extremum estimate $u_{{\\mathrm{{pt}}}}={u_pt:.4f}$ predicts "
               f"$\\tau_\\ast\\approx{t_pt:.3f}$ against ${t_two:.2f}$ from the two roots"),
    f"L650 zeros (2,3): two-zeros ({u_two:.3f},{k_two:.3f})->{t_two:.2f}; gap+dens ({u_gap:.3f},{k_gap:.3f})->{t_gap:.2f}; "
    f"one-pt ({u_pt:.4f} [archived to three places: {u_pt:.3f}],{k_pt:.3f})->{t_pt:.3f} vs fold {t_fold23:.2f} (mixed twin {t_mix:.2f})",
)

# ===========================================================================
# M15 (L690, sec 5.5): Pair & lobe slope dg/dtau across fold (9, 10)
# ===========================================================================
def _g910(tau):
    dt = tau - ts9
    if dt > 0:
        se = mp.sqrt(2 * dt)
        z1 = newton_zero(tau, 2 * h9_ref - se)
        z2 = newton_zero(tau, 2 * h9_ref + se)
        return ((z2 - z1) / 2) ** 2
    ee = mp.sqrt(-2 * dt)
    zc = newton_zero(tau, mp.mpc(2 * h9_ref, ee))
    return -(zc.imag ** 2)


sl_across = float((_g910(ts9 + mp.mpf("0.025")) - _g910(ts9 - mp.mpf("0.025"))) / mp.mpf("0.05"))
offset = mp.mpf("0.25")
half_step = mp.mpf("0.005")


def slope_at(tau):
    return float((_g910(tau + half_step) - _g910(tau - half_step)) / (2 * half_step))


sl_below = slope_at(ts9 - offset)
sl_above = slope_at(ts9 + offset)
g9_val, g10_val = float(ZEROS_V[8]["gamma"]), float(ZEROS_V[9]["gamma"])
# Twin check: dg/dtau = 2 - 4gR => strictly > 2 below fold (g < 0) and strictly < 2 above fold (g > 0)
ok(
    "M15",
    abs(g9_val - 48.0052) < 0.0005
    and abs(g10_val - 49.7738) < 0.0005
    and abs(float(h9_ref) - 49.6642) < 0.0005
    and abs(sl_across - 2.0) < 0.0002
    and sl_below > 2.09
    and sl_above < 1.91
    and stated(f"For $9,10$ near $\\gamma_\\ast={float(h9_ref):.4f}$, the numerical slope "
               f"${sl_across:.5f}$ estimates the exact value $2$")
    and stated(f"The surrounding slopes are ${sl_below:.4f}$ and ${sl_above:.4f}$ at offsets $-{offset},+{offset}$"),
    f"L690 zeros (9,10) gamma=({g9_val:.4f},{g10_val:.4f}), fold tau*={float(ts9):.4f}, exact height={float(h9_ref):.4f} "
    f"(reconciles old 49.663); dg/dtau across={sl_across:.5f} (exact 2), tau*-0.25: {sl_below:.4f}, tau*+0.25: {sl_above:.4f}",
)

# ===========================================================================
# M16 (L886, sec 7 item 5a'): Flat-density test polynomial minimum (A + beta) K = 2.009 K
# ===========================================================================
mp.mp.dps = 30


def _I_Q(A, x):
    s = mp.sqrt(x)
    t = A * s
    if t < 1:
        return A * mp.log(1 - t * t) - 2 * A + (1 / s) * mp.log((1 + t) / (1 - t))
    return A * mp.log(t * t - 1) - 2 * A + (1 / s) * mp.log((t + 1) / (t - 1))


def _beta_of(A):
    I1 = _I_Q(A, mp.mpf(1))
    lo, hi = mp.mpf("1e-6"), 1 / (A * A) - mp.mpf("1e-12")
    phi = (mp.sqrt(5) - 1) / 2
    for _ in range(100):
        m1 = hi - phi * (hi - lo)
        m2 = lo + phi * (hi - lo)
        v1 = (_I_Q(A, m1) - I1) / (-mp.log(m1))
        v2 = (_I_Q(A, m2) - I1) / (-mp.log(m2))
        if v1 < v2:
            lo = m1
        else:
            hi = m2
    xm = (lo + hi) / 2
    return (_I_Q(A, xm) - I1) / (-mp.log(xm))


loA, hiA = mp.mpf("1.3"), mp.mpf("1.6")
phi = (mp.sqrt(5) - 1) / 2
for _ in range(70):
    m1 = hiA - phi * (hiA - loA)
    m2 = loA + phi * (hiA - loA)
    if m1 + _beta_of(m1) > m2 + _beta_of(m2):
        loA = m1
    else:
        hiA = m2
A_star = (loA + hiA) / 2
beta_star = _beta_of(A_star)
tot_star = float(A_star + beta_star)
tot_1443 = float(mp.mpf("1.443") + _beta_of(mp.mpf("1.443")))
tot_twin = float(mp.mpf("1.05") + _beta_of(mp.mpf("1.05")))  # failing twin far from optimum
ok(
    "M16",
    abs(tot_star - 2.009136) < 1e-4
    and abs(float(A_star) - 1.4410) < 0.0005
    and abs(tot_1443 - tot_star) < 1e-5
    and tot_twin > 2.5
    and stated(f"flat-density Chebyshev test minimum ${tot_star:.5f}\\,K$ at "
               f"$A^{{\\ast}} = {float(A_star):.4f}, \\beta^{{\\ast}} = {float(beta_star):.4f}$"),
    f"L886 flat-density optimum: min (A+beta)={tot_star:.6f} at A*={float(A_star):.4f}, beta*={float(beta_star):.4f} "
    f"(at A=1.443: {tot_1443:.6f}, diff {tot_1443 - tot_star:.1e}; twin A=1.05 gives {tot_twin:.3f})",
)

# ===========================================================================
# M17 (sec 5.4, Proposition 5.4.7): the two towers of Xi at a base point T0, from Taylor coefficients at T0 alone
# ===========================================================================
mp.mp.dps = 40
_BP_ORD = 4


def _bp_taylor(T0):
    z0 = mp.mpf(T0) ** 2
    return mp.taylor(lambda w: mp.re(hp.xi(mp.mpf(1) / 2 + 1j * mp.sqrt(z0 + w))), 0, 2 * _BP_ORD + 2)


def _bp_counts(c):
    """Negative eigenvalues of the Hankel matrices (s_(i+j+shift)), orders 1.._BP_ORD, shift 0 and 1, where
    -(d/dz) log f = sum_k s_k w^k for f = sum_k c_k w^k (z = T^2, w = z - T0^2)."""
    sk = []
    for k in range(len(c) - 1):
        sk.append((-(k + 1) * c[k + 1] - sum(sk[i] * c[k - i] for i in range(k))) / c[0])
    out = []
    for shift in (0, 1):
        row = []
        for N in range(1, _BP_ORD + 1):
            H = mp.matrix(N, N)
            for i in range(N):
                for j in range(N):
                    H[i, j] = sk[i + j + shift]
            row.append(sum(1 for e in mp.eigsy(H, eigvals_only=True) if e < 0))
        out.append(row)
    return out


_bp_gam = [mp.im(mp.zetazero(k)) for k in (1, 2, 3)]
_bp_word = {0: "no zero", 1: "one zero", 2: "two zeros"}
_bp_ok, _bp_frag, _bp_c10 = True, [], None
for _T0 in (10, 18, 23):
    _c = _bp_taylor(_T0)
    if _T0 == 10:
        _bp_c10 = _c
    _K = sum(1 for g in _bp_gam if g < _T0)
    _t0, _t1 = _bp_counts(_c)
    _bp_ok = _bp_ok and max(_t0) == _t0[-1] == _K and _t1 == [0] * _BP_ORD
    _bp_frag.append(f"at $T_0 = {_T0}$ ({_bp_word[_K]} below) tower $0$: ${', '.join(map(str, _t0))}$, tower $1$: ${', '.join(map(str, _t1))}$")
# failing twin: Xi times (T^2 - 130)^2 + 40^2 has one conjugate pair more; tower 1 must show it
_q = [mp.mpf(30 * 30 + 40 * 40), mp.mpf(-60), mp.mpf(1)]
_c2 = [sum(_bp_c10[i] * _q[k - i] for i in range(len(_bp_c10)) if 0 <= k - i < 3) for k in range(len(_bp_c10))]
_w0, _w1 = _bp_counts(_c2)
_bp_twin = f"gives tower $0$: ${', '.join(map(str, _w0))}$ and tower $1$: ${', '.join(map(str, _w1))}$"
ok(
    "M17",
    _bp_ok and max(_w1) == 1 and all(stated(f) for f in _bp_frag) and stated(_bp_twin),
    "sec 5.4 base point: from Taylor coefficients of Xi at T0 alone, " + "; ".join(_bp_frag).replace("$", "")
    + "; twin with a conjugate pair added at T0 = 10 " + _bp_twin.replace("$", ""),
)

# ===========================================================================
# M18 (sec 5.5, Proposition 5.5.4): the pointwise form of -Xi'/Xi at five points above the axis, and a control
# ===========================================================================
mp.mp.dps = 30


def _pk_eigs(points, extra=None):
    Xi_T = lambda T: hp.xi(mp.mpf(1) / 2 + 1j * T)
    Sv = [-mp.diff(Xi_T, w) / Xi_T(w) + (extra(w) if extra else 0) for w in points]
    M = mp.matrix(len(points), len(points))
    for a in range(len(points)):
        for b in range(len(points)):
            M[a, b] = (Sv[a] - mp.conj(Sv[b])) / (points[a] - mp.conj(points[b]))
    return sorted(float(e) for e in mp.eigh(M, eigvals_only=True))


_pk_c = mp.mpc(20, 3)
_pk_extra = lambda T: sum(1 / (z - T) for z in (_pk_c, mp.conj(_pk_c), -_pk_c, -mp.conj(_pk_c)))
_pk_A = [mp.mpc(12, 1), mp.mpc(16, 2), mp.mpc(20, 0.5), mp.mpc(24, 1.5), mp.mpc(28, 1)]
_pk_B = [mp.mpc(12, 1), mp.mpc(16, 2), mp.mpc(20, 2), mp.mpc(24, 1.5), mp.mpc(28, 1)]
_eA, _eB = _pk_eigs(_pk_A), _pk_eigs(_pk_B)
_cA, _cB = _pk_eigs(_pk_A, _pk_extra), _pk_eigs(_pk_B, _pk_extra)
_pk_s1 = f"smallest eigenvalue ${_eA[0]:.5f}$ with the third point at $20 + \\tfrac12 i$ and ${_eB[0]:.5f}$ with it at $20 + 2i$"
_pk_s2 = f"smallest eigenvalue ${_cA[0]:.4f}$, still positive, and from the second set ${_cB[0]:.4f}$, one negative direction"
ok(
    "M18",
    _eA[0] > 0 and _eB[0] > 0 and _cA[0] > 0 and _cB[0] < 0 < _cB[1] and stated(_pk_s1) and stated(_pk_s2),
    f"sec 5.5 pointwise form of -Xi'/Xi at five points: all eigenvalues positive (smallest {_eA[0]:.5f}, {_eB[0]:.5f}); "
    f"control with the quadruple +-20 +- 3i added: masked from the first set (smallest {_cA[0]:.4f}), seen from the second ({_cB[0]:.4f})",
)

expected = {f"M{i:02}" for i in range(1, 19)}
if RESULTS.keys() != expected:
    raise SystemExit(f"measurement IDs differ: missing {sorted(expected - RESULTS.keys())}, unexpected {sorted(RESULTS.keys() - expected)}")
passed = sum(RESULTS.values())
total = len(RESULTS)
print(f"\n{passed} of {total} lines pass in {time.monotonic() - t0:.1f}s")
raise SystemExit(0 if passed == total else 1)
