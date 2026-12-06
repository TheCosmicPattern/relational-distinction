#!/usr/bin/env python3
"""Generator of the two stored chain caches, from the theta kernel alone.

    whole_chain_1300_70.json       h_0, beta_n^2 (n <= 139) to 120 digits, the first 25 moments, and the Hankel-tower step of
                                   each integer probe c = 2..8            (read by prct_flux_sexton.py, which also builds it)
    whole_chain_hp_1300_70.json    h_0 and beta_n^2 (n <= 139) to 700 digits            (read by prct_flux_whole.py, _timing, _trace)

The chain is that of the measure tau = sum_j (x_j^2 / 2)(delta_{x_j} + delta_{-x_j}), x_j = 2 pi / gamma_j: its coefficients are
ratios of consecutive pivots of the two Hankel towers of the moments m_n = sum_j X_j^n, taken alternately, and the moments come
from the theta kernel by the route of staircase_tiles_independent.py (trapezoid rule, Newton's identities) -- no zero is located.

Default: rebuild at 1300 digits and compare with both stored files (every stored digit must be reproduced).
--write: write both files.            python3 chain_cache_generate.py [--write]            (about two minutes)
"""
import json
import os
import sys
import time

import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
DPS, NMAX = 1300, 70
WRITE = "--write" in sys.argv
sys.argv = [sys.argv[0], str(DPS), str(NMAX)]            # staircase_tiles_independent reads its precision from the command line
sys.path.insert(0, HERE)
import staircase_tiles_independent as st                  # noqa: E402

t0 = time.time()
res = []


def ok(tag, c, msg):
    print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(bool(c))


M, h, nodes = st.phi_moments(st.KMAX)
p = st.power_sums(M, st.KMAX)
m = [mp.mpf(0)] + [(4 * mp.pi ** 2) ** n * p[n] for n in range(1, st.KMAX + 1)]
piv = {}
for s in (0, 1):
    N, pv = st.jump(m, s, st.NMAX)
    if N is not None:
        raise SystemExit(f"tower {s} of the whole is not positive at size {N}: the precision failed")
    piv[s] = pv
hseq = [piv[s][k] for k in range(st.NMAX) for s in (0, 1)]
b = [hseq[n] / hseq[n - 1] for n in range(1, len(hseq))]
tower_step = {}
for c in range(2, 9):
    mom = [m[n] * st.tile_factor("single", [c], n) if n else mp.mpf(0) for n in range(st.KMAX + 1)]
    orders = [2 * N - 1 + s for s in (0, 1) for N in [st.jump(mom, s, st.NMAX)[0]] if N is not None]
    if orders:
        tower_step[str(c)] = min(orders)
low = {"dps": DPS, "nmax": NMAX, "h0": mp.nstr(hseq[0], 120), "b": [mp.nstr(v, 120) for v in b],
       "moments": [mp.nstr(m[n], 220) for n in range(1, 26)], "tower_step": tower_step}
high = {"dps": DPS, "nmax": NMAX, "h0": mp.nstr(hseq[0], 700), "b": [mp.nstr(v, 700) for v in b]}
print(f"chain rebuilt at {DPS} digits from {nodes} kernel nodes in {time.time() - t0:.0f}s; smallest pivot {mp.nstr(min(hseq), 3)}")


def rel(stored, new):
    return max(abs(mp.mpf(a) / mp.mpf(c) - 1) for a, c in zip(stored, new))


for name, new, digits in (("whole_chain_1300_70.json", low, 120), ("whole_chain_hp_1300_70.json", high, 700)):
    path = os.path.join(HERE, name)
    if os.path.exists(path):
        old = json.load(open(path))
        d = max(rel([old["h0"]] + old["b"], [new["h0"]] + new["b"]), rel(old.get("moments", []), new.get("moments", [])) if "moments" in new else 0)
        same_steps = old.get("tower_step") == new.get("tower_step")
        ok(name, len(old["b"]) == 139 and d < mp.mpf(10) ** (3 - digits) and same_steps,
           f"139 coefficients and h_0 reproduced to {mp.nstr(d, 2)} (relative; {digits} digits stored)"
           + (f"; tower steps {new['tower_step']}" if "tower_step" in new else ""))
    if WRITE:
        json.dump(new, open(path, "w")); print(f"   written: {name}")
print(f"{sum(res)} of {len(res)} lines pass; time {time.time() - t0:.0f}s")
if not WRITE and not res:
    raise SystemExit("chain_cache_generate.py: no stored cache files found to compare (pass --write to generate)")
raise SystemExit(0 if (all(res) and bool(res)) or WRITE else 1)
