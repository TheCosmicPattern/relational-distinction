"""One picture for every height: laps and rescaled heat time.
Measure position in laps (theta = vartheta/pi, so the mean spacing is 1) and heat time in units of the local rate,
        sigma = tau * (pi rho)^2,     rho = ln(x/4 pi)/(4 pi).
Then the row law has no height in it:  a two of normalised gap delta folds at  sigma* = ln cos(pi delta / 2).
(1) all folds found so far, at heights 27 to 96 and heat times -0.88 to -12.5, against that one curve;
(2) the survivor fraction in a window at a heat time as one function S(sigma) of the rescaled time, built from the gaps of the
    twos that are the horizon of both their zeros; the nine measured window counts against it.
Uses only stored results: zeros_v_tau0.json, meeting_set.json, folds_60_100.json, survivors.json -- all four regenerated
from zeta and the theta kernel by heat_plane_generate.py."""
import os as _os; _HERE = _os.path.dirname(_os.path.abspath(__file__))
import json, mpmath as mp
mp.mp.dps = 25
D = _os.path.join(_HERE, "")
Z = json.load(open(D+"zeros_v_tau0.json")); G = [mp.mpf(q["gamma"]) for q in Z]
th = [mp.siegeltheta(g)/mp.pi for g in G]
delta = [th[j+1]-th[j] for j in range(78)]
kap = lambda j: (mp.log((G[j]+G[j+1])/(4*mp.pi)*1)/4)**2            # (pi rho)^2 at the two's centre, x = 2 gamma: ln(x/4pi)/4 = ln(gamma/2pi)/4
kap = lambda j: (mp.log((G[j]+G[j+1])/2/(2*mp.pi))/4)**2
folds = {a: mp.mpf(t) for a, t in zip((13, 9, 4, 7, 2), [p[1] for p in json.load(open(D+"meeting_set.json"))])}
folds.update({int(a): mp.mpf(t) for a, h, t in json.load(open(D+"folds_60_100.json"))})   # stored labels: the two zeros that meet there, followed from tau = 0 (heat_plane_generate.py B1-B3; horizon_rule_check.py K5 compares them with the predicted twos)
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(c)
print(" zeros   height   tau*        delta     sigma* = tau* (pi rho)^2    ln cos(pi delta/2)    ratio")
worst = 0; rows = []
for a in sorted(folds, key=lambda a: delta[a-1]):
    j = a-1; sig = folds[a]*kap(j); law = mp.log(mp.cos(mp.pi*delta[j]/2)); worst = max(worst, abs(sig/law-1)); rows.append((delta[j], sig))
    print(f"  {a:2d},{a+1:<2d}  {mp.nstr((G[j]+G[j+1])/2, 4):6s}  {mp.nstr(folds[a], 6):10s}  {mp.nstr(delta[j], 4):8s}  {mp.nstr(sig, 5):24s}  {mp.nstr(law, 5):18s}  {mp.nstr(sig/law, 4)}")
ok("U1", worst < mp.mpf("0.05"), f"{len(folds)} folds, heights 23 to 96, heat times spread over a factor of 14, fall on the one curve sigma* = ln cos(pi delta/2) within {mp.nstr(100*worst, 3)}%")
raw = [(delta[a-1], folds[a]) for a in folds]
inv = lambda L: sum(1 for p in range(len(L)) for q in range(p+1, len(L)) if (L[p][0]-L[q][0])*(L[p][1]-L[q][1]) > 0)   # larger gap should fold later (more negative)
n_raw, n_res = inv(raw), inv(rows)
ok("U2", n_raw >= 8 and n_res <= 2, f"control - of 45 pairs of folds, {n_raw} are out of order in raw heat time against the gap and {n_res} in rescaled time")
# survivor function from the horizon twos
hz = [j for j in range(1, 77) if delta[j] < delta[j-1] and delta[j] < delta[j+1]] + ([0] if delta[0] < delta[1] else []) + ([77] if delta[77] < delta[76] else [])
sig_star = sorted(mp.log(mp.cos(mp.pi*delta[j]/2)) for j in hz if delta[j] < 1)
N = len(G)
def S(sig): return 1 - 2*mp.mpf(sum(1 for s in sig_star if s > sig))/N
print(f"   horizon twos among {N} zeros: {len(hz)}; zeros in an arch: {2*len(hz)} ({mp.nstr(100*mp.mpf(2*len(hz))/N, 3)}%), on a line: {N-2*len(hz)}")
print("   S(sigma), the fraction of zeros still on the axis:", ", ".join(f"S({s}) = {mp.nstr(S(mp.mpf(s)), 3)}" for s in ("-0.2", "-0.4", "-0.6", "-0.8", "-1.0", "-1.5", "-3")))
_SV = json.load(open(D+"survivors.json"))      # counted on the axis by heat_plane_generate.py, which regenerates the file
WIN = [((lo, hi), sum(1 for g in G if lo < g <= hi)) for lo, hi in _SV["windows"]]; MEAS = _SV["counts"]      # each window's zeros at tau = 0 are counted here
ok("U0", [n0 for _, n0 in WIN] == _SV["tau0"], f"the windows hold {[n0 for _, n0 in WIN]} zeros at tau = 0, as the stored count says")
print(" window      tau     sigma      counted fraction    S(sigma)")
err = []
for t, meas in MEAS.items():
    for ((lo, hi), n0), mcount in zip(WIN, meas):
        sig = mp.mpf(t)*(mp.log(mp.mpf(lo+hi)/2/(2*mp.pi))/4)**2
        err.append(abs(mp.mpf(mcount)/n0 - S(sig)))
        print(f"  {lo:3d}-{hi:<3d}   {t:5s}   {mp.nstr(sig, 4):8s}   {mp.nstr(mp.mpf(mcount)/n0, 3):16s}    {mp.nstr(S(sig), 3)}")
ok("U3", sum(err)/len(err) < mp.mpf("0.09"), f"nine window counts against the one function S(sigma): mean miss {mp.nstr(sum(err)/len(err), 3)} in fraction (windows hold 16 to 27 zeros, so one zero is 0.04 to 0.06)")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
