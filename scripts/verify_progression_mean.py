#!/usr/bin/env python3
"""Lemma A.0 (section 5), measured: the block mean of zeta along a vertical progression tends to the resonant sum.

  A_N := (1/N) sum_{n=N}^{2N-1} zeta(1/2 + i(alpha n + beta))  ->  L := sum_{m in S} m^{-1/2 - i beta},
  S = {m >= 1 : alpha log m in 2 pi Z}  =  {1}  or  {m0^j : j >= 0},   |L| >= 2 - sqrt 2.

The lemma is proved in the manuscript (Euler-Maclaurin at M = N^{5/3} and a shell count around X_k = e^{2 pi k/alpha});
this script measures it at N = 400 on Theorem A's own progression (alpha = Q gamma_1, beta = gamma_1, Q = 2) and on two
resonant progressions.  Twin: the non-resonant limit 1 is wrong on a resonant progression.  A measurement at 20
digits, not a proof.  Needs mpmath; one to ten minutes depending on the machine.
"""
import sys
try:
    import mpmath as mp
except ImportError:
    print("SKIP: mpmath not installed")
    sys.exit(0 if "--strict" not in sys.argv else 1)
if not __debug__:
    raise SystemExit("refusing to run under python -O")

mp.mp.dps = 20
g1 = mp.im(mp.zetazero(1))
N = 400
half = mp.mpf(1) / 2
CASES = [("Theorem A progression, Q = 2", 2 * g1, g1, mp.mpf(1)),
         ("resonant, m0 = 2, beta = 1", 2 * mp.pi / mp.log(2), mp.mpf(1), 1 / (1 - mp.power(2, -half - 1j))),
         ("resonant, m0 = 3, beta = 2", 2 * mp.pi / mp.log(3), mp.mpf(2), 1 / (1 - mp.power(3, -half - 2j)))]
res = []
for name, al, be, L in CASES:
    A = mp.fsum(mp.zeta(half + 1j * (al * n + be)) for n in range(N, 2 * N)) / N
    good = abs(A - L) < mp.mpf("0.1") and abs(L) >= 2 - mp.sqrt(2) and abs(A) > half
    print(f"[{'PASS' if good else 'FAIL'}] {name}: A_{N} = {mp.nstr(A, 5)}, L = {mp.nstr(L, 5)}, |A - L| = {mp.nstr(abs(A - L), 2)}")
    res.append(good)
    if L != 1:
        twin = abs(A - 1) > mp.mpf("0.3")
        print(f"[{'PASS' if twin else 'FAIL'}] twin ({name}): the non-resonant limit 1 is off by {mp.nstr(abs(A - 1), 3)}")
        res.append(twin)
# ---- Lemma A.0 for Dirichlet L-functions (section 6C): the limit is sum over resonant m of chi(m) m^(-1/2 - i beta) ----
# A character is given by its values on 0 .. q-1 (the form mpmath.dirichlet takes).
CHI = [("chi_-4, generic progression", [0, 1, 0, -1], mp.mpf(7), mp.mpf(1), None),
       ("chi_-3, resonant at 2", [0, 1, -1], 2 * mp.pi / mp.log(2), mp.mpf(1), 2),
       ("complex character mod 5, resonant at 3", [0, 1, 1j, -1j, -1], 2 * mp.pi / mp.log(3), mp.mpf(2), 3),
       ("chi_-4, resonant at the ramified prime 2", [0, 1, 0, -1], 2 * mp.pi / mp.log(2), mp.mpf(1), 2)]
for name, chi, al, be, m0 in CHI:
    A = mp.fsum(mp.dirichlet(half + 1j * (al * n + be), chi) for n in range(N, 2 * N)) / N
    L = 1 if m0 is None else 1 / (1 - chi[m0 % len(chi)] * mp.power(m0, -half - 1j * be))
    good = abs(A - L) < mp.mpf("0.1") and abs(L) >= 2 - mp.sqrt(2)
    print(f"[{'PASS' if good else 'FAIL'}] L(s, chi), {name}: A_{N} = {mp.nstr(A, 5)}, limit {mp.nstr(L, 5)}, |A - L| = {mp.nstr(abs(A - L), 2)}")
    res.append(good)
print(f"\n{sum(res)} of {len(res)} checks pass.")
sys.exit(0 if all(res) else 1)
