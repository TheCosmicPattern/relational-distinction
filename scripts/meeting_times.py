"""Meeting time of every closing two, from heat-time-0 data alone.
With the rest held at its heat-time-0 value, dg/dtau = 2 - 4 g R integrates to g(tau) = (1/2R)(1 - (1 - e) exp(-4 R tau)),
so a two with e < 1 meets at   tau* = ln(1 - e) / (4 R) = (g / 2e) ln(1 - e),   and a two with e >= 1 does not meet.
e is read from the source at the two zeros (stored in zeros_v_tau0.json): e = 1 - (Delta/4)(v_b - v_a).
"""
import os as _os; _HERE = _os.path.dirname(_os.path.abspath(__file__))
import json, math
Z = json.load(open(_os.path.join(_HERE, 'zeros_v_tau0.json')))
G = [float(z["gamma"]) for z in Z]; V = [float(z["v"]) for z in Z]
n = len(G)
tw = []
for a in range(n-1):
    D = 2*(G[a+1]-G[a]); g = (D/2)**2; e = 1 - D/4*(V[a+1]-V[a])
    ts = (g/(2*e))*math.log(1-e) if 0 < e < 1 else None
    tw.append((a+1, g, e, ts))
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(c)
ok("M0", n == 79, f"{n} zeros with gamma <= 200 (79 expected)")
# meeting_set.json stores [height, tau] for the five folds in the order of the twos (13, 9, 4, 7, 2).  The label cannot be
# recovered from the height by the nearest tau = 0 midpoint (the folds of 4,5 and 7,8 sit above their zeros' tau = 0 midpoints),
# so the order is the label; it is pinned here to the stored heights so that a reordered file fails instead of mislabelling.
_STORED = json.load(open(_os.path.join(_HERE, 'meeting_set.json')))
_PIN = {13: 60.4907, 9: 49.6642, 4: 33.0987, 7: 43.4028, 2: 27.3212}
_FOLDS = dict(zip((13, 9, 4, 7, 2), [float(p[1]) for p in _STORED]))   # the stored folds
ok("M0b", len(_STORED) == 5 and all(abs(float(p[0]) - _PIN[k]) < 1e-3 for k, p in zip((13, 9, 4, 7, 2), _STORED)),
   "the stored folds are in the labelled order (heights pinned to 1e-3)")
MEAS = {k: _FOLDS[k] for k in (9, 4, 7)}
for k, m in MEAS.items():
    p = tw[k-1][3]
    print(f"   zeros {k},{k+1}: e = {tw[k-1][2]:.4f}  predicted tau* = {p:.4f}  measured {m:.4f}  ratio {p/m:.4f}")
m1 = max(abs(tw[k-1][3]/m - 1) for k, m in MEAS.items())
ok("M1", m1 < 0.0075, f"three stored meetings (meeting_set.json) predicted from heat-time-0 data within {100*m1:.2f}% (allowed 0.75%)")
# twin that fails: the free law tau* = -g/2 (no rest)
ok("M2", any(abs((-tw[k-1][1]/2)/m - 1) > 0.1 for k, m in MEAS.items()), "control - without the rest (tau* = -g/2) the prediction is off by more than 10%: " + ", ".join(f"{-tw[k-1][1]/2:.3f}" for k in MEAS))
closing = [(k, e, ts) for k, g, e, ts in tw if ts is not None]
print(f"   closing twos: {len(closing)} of {n-1}; any zero in two closing twos: {any(closing[i][0]+1 == closing[i+1][0] for i in range(len(closing)-1))}")
print("   first closing twos (start, e, tau*):", [(k, round(e, 3), round(ts, 3)) for k, e, ts in closing[:9]])
print(f"   zeros 13,14: e = {tw[12][2]:.4f}, predicted tau* = {tw[12][3]:.4f}")
# survivors by window at three heat times: a zero is gone once the closing two it belongs to has met (tau* > tau)
_SV = json.load(open(_os.path.join(_HERE, 'survivors.json')))      # counted on the axis by heat_plane_generate.py, which regenerates the file
WIN = [tuple(w) for w in _SV["windows"]]; MEASURED = {float(t): c for t, c in _SV["counts"].items()}
tot = 0
for tau, meas in MEASURED.items():
    gone = set()
    for k, e, ts in closing:
        if ts > tau: gone.update((k-1, k))
    pred = [sum(1 for i in range(n) if lo < G[i] <= hi and i not in gone) for lo, hi in WIN]
    tot += sum(abs(p-m) for p, m in zip(pred, meas))
    print(f"   tau = {tau}: predicted survivors {pred}  counted {meas}")
ok("M3", tot <= 3, f"survivor counts in nine cells predicted from heat-time-0 data with total absolute miss {tot} (allowed 3; zeros drifting across window edges not modelled)")
singles = [i+1 for i in range(n) if not any(k in (i, i+1) for k, e, ts in closing)]
print("   zeros in no closing two (first twenty):", singles[:20])
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
