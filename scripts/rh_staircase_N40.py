#!/usr/bin/env python3
"""320-digit staircase test through N = 40: a computation at stated precision, not an interval enclosure.

Requires: mpmath >= 1.3.
Checks the missing-atom jump scaling N_jump(m_min) ~ 2*N_zeta(m_min*gamma_1) + O(1)
across both square-free tiles (1 + p^{-2m}) and full Euler factors (1 - p^{-2m})^{-1}:
  - S = {}       (m_min = 2, K =  3): N_jump =  7 (s=0,1)
  - S = {2}      (m_min = 3, K =  7): N_jump = 16 (Euler s=0,1), 16/15 (sqfree s=0/1)
  - S = {2,3}    (sqfree m_min = 4, K = 12): N_jump = 26 (s=0,1)
  - S = {2,3,5}  (sqfree m_min = 4, K = 12): N_jump = 26 (s=0,1) -- 2^2=4 still missing!
  - S = {2,3}    (Euler  m_min = 5, K = 17): N_jump = 34/33 (s=0/1)
  - S = {2,3,5}  (Euler  m_min = 7, K = 29): strictly PD through N = 40
"""

from __future__ import annotations

import json
import pathlib
import time
import mpmath as mp


def compute_moments_trap(max_deg: int, h: mp.mpf = mp.mpf("0.0065"), tmax: mp.mpf = mp.mpf("6.0")) -> list[mp.mpf]:
    npts = int(tmax / h)
    pts = [i * h for i in range(npts + 1)]
    kvals = []
    for t in pts:
        e2 = mp.exp(2 * t)
        e25 = mp.exp(mp.mpf("2.5") * t)
        e45 = mp.exp(mp.mpf("4.5") * t)
        s = mp.mpf(0)
        for n in range(1, 35):
            n2 = n * n
            arg = mp.pi * n2 * e2
            if arg > 800:
                break
            s += (4 * mp.pi**2 * n2 * n2 * e45 - 6 * mp.pi * n2 * e25) * mp.exp(-arg)
        kvals.append(s)
    req = 2 * max_deg + 3
    p2 = [p * p for p in pts]
    cur = list(kvals)
    even_m = []
    for o in range(req + 1):
        tot = (mp.mpf("0.5") * cur[0] if o == 0 else mp.mpf(0)) + mp.fsum(cur[1:])
        even_m.append(2 * h * tot)
        if o < req:
            cur = [cur[i] * p2[i] for i in range(npts + 1)]
    coeffs = [even_m[o] / (mp.factorial(2 * o) * even_m[0]) for o in range(req + 1)]
    moments: list[mp.mpf] = []
    for o in range(req):
        prior = mp.fsum(((-1) ** idx) * moments[idx] * coeffs[o - idx] for idx in range(o))
        moments.append(((-1) ** o) * ((o + 1) * coeffs[o + 1] - prior))
    return moments


def first_nonpos_pivot(seq: list[mp.mpf], N: int) -> tuple[int | None, float]:
    M = [[seq[r + c] for c in range(N)] for r in range(N)]
    for k in range(N):
        piv = M[k][k]
        if piv <= 0:
            return k + 1, float(piv)
        inv_p = 1 / piv
        row_k = M[k]
        for i in range(k + 1, N):
            f = row_k[i] * inv_p
            if f != 0:
                row_i = M[i]
                for j in range(i, N):
                    row_i[j] -= f * row_k[j]
    return None, float(M[N - 1][N - 1])


def main() -> None:
    if not __debug__:
        raise SystemExit("rh_staircase_N40.py: refusing to run under python -O; its checks are assert statements.")
    t0 = time.time()
    mp.mp.dps = 320
    MAX_N = 40
    m1 = compute_moments_trap(MAX_N)
    req = 2 * MAX_N + 3
    scale_moments = [m1[o] * (4 * mp.pi**2) ** (o + 1) / mp.zeta(2 * o + 2) for o in range(req)]

    for s in (0, 1):
        seq_z = [scale_moments[m + s] * mp.zeta(2 * (m + s + 1)) for m in range(2 * MAX_N)]
        bad, lp = first_nonpos_pivot(seq_z, MAX_N)
        assert bad is None, f"Full zeta failed PD at s={s}, N={bad}"
        print(f"Full zeta s={s}: PD through N={MAX_N} (last_piv={lp:.3e})")

    primes = [2, 3, 5, 7, 11]
    sq = {1: [mp.mpf(1)] * req}
    eu = {1: [mp.mpf(1)] * req}
    prev = 1
    for p in primes:
        sq[p] = [sq[prev][m] * (1 + mp.mpf(p) ** (-2 * (m + 1))) for m in range(req)]
        eu[p] = [eu[prev][m] / (1 - mp.mpf(p) ** (-2 * (m + 1))) for m in range(req)]
        prev = p

    expected = {
        (1, "sqfree", 0): 7, (1, "sqfree", 1): 7,
        (1, "full_Euler", 0): 7, (1, "full_Euler", 1): 7,
        (2, "sqfree", 0): 16, (2, "sqfree", 1): 15,
        (2, "full_Euler", 0): 16, (2, "full_Euler", 1): 16,
        (3, "sqfree", 0): 26, (3, "sqfree", 1): 26,
        (3, "full_Euler", 0): 34, (3, "full_Euler", 1): 33,
        (5, "sqfree", 0): 26, (5, "sqfree", 1): 26,
        (5, "full_Euler", 0): None, (5, "full_Euler", 1): None,
    }
    out = []
    for stage, q_min in [(1, 2), (2, 3), (3, 5), (5, 7)]:
        for mode_name, table in [("sqfree", sq), ("full_Euler", eu)]:
            for s in (0, 1):
                seq = [scale_moments[m + s] * table[stage][m + s] for m in range(2 * MAX_N)]
                bad, lp = first_nonpos_pivot(seq, MAX_N)
                assert bad == expected[(stage, mode_name, s)], f"Unexpected N_jump at {(stage, mode_name, s)}: {bad}"
                print(f"  S<={stage} ({mode_name:10s}) s={s}: N_jump = {bad} (piv={lp:.3e})")
                out.append({"stage_max_p": stage, "q_min": q_min, "mode": mode_name, "s": s, "N_jump": bad, "pivot": lp})

    # Control on the quadrature (the moments are computed, not exact): a second step size must
    # reproduce every N_jump, and the two sets of moments must agree far below the smallest pivot.
    m2 = compute_moments_trap(MAX_N, h=mp.mpf("0.005"))
    scale2 = [m2[o] * (4 * mp.pi**2) ** (o + 1) / mp.zeta(2 * o + 2) for o in range(req)]
    worst = max(abs(a - b) / abs(a) for a, b in zip(scale_moments, scale2))
    again = []
    for stage, q_min in [(1, 2), (2, 3), (3, 5), (5, 7)]:
        for mode_name, table in [("sqfree", sq), ("full_Euler", eu)]:
            for s in (0, 1):
                bad, _ = first_nonpos_pivot([scale2[m + s] * table[stage][m + s] for m in range(2 * MAX_N)], MAX_N)
                again.append(bad)
    assert again == [row["N_jump"] for row in out], "N_jump changed with the quadrature step"
    smallest = min(abs(row["pivot"]) for row in out if row["N_jump"] is not None)
    print(f"quadrature control: step 0.0065 vs 0.005, largest relative moment difference {mp.nstr(worst, 3)}; "
          f"smallest failing pivot {smallest:.3e}; every N_jump reproduced")
    assert worst < mp.mpf(10) ** (-200), "moments do not agree to 200 digits between the two steps"

    out_path = pathlib.Path(__file__).resolve().parent.parent / "witnesses" / "rh_staircase_N40.json"
    out_path.parent.mkdir(exist_ok=True)          # a fresh clone has no witnesses/ directory
    out_path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"ALL ASSERTIONS PASSED in {time.time()-t0:.2f}s. Saved to witnesses/{out_path.name}")


if __name__ == "__main__":
    main()
