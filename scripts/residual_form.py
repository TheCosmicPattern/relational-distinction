"""The heat-time law on the manuscript's own epimorphism (section 2: D_s, T_h, (NW), smallest void).
Phase theta(t) of the first cell (theta'(t) = (1/2) ln(t/2 pi) = pi * density).  Quotient and residual of the zeros:
    theta(gamma_j)/pi = (j - 1) + r_j     (j = which lap: the displayed count;  r_j = where in the lap: the retained residual; r = -S up to a constant)
Then for the neighbouring two j, j+1:
    normalised gap  delta_j = 1 + (r_(j+1) - r_j)                    (a coboundary of r: any shift of the section leaves it alone)
    level           u_j = cos(pi delta_j / 2) = sin((pi/2)(r_j - r_(j+1)))
    closing  <=>  r_j > r_(j+1);       meeting time  tau*_j = ln u_j / (theta'/2)^2   (x = 2 gamma)
    tally:   sum_j (delta_j - 1) = r_last - r_first   (telescoping: true for any sequence).
Scope.  What carries content is the reading of r as the residual of the zero count, which needs the lap section to be defined.
The residual has a second, independent route: just above a zero, N(t) = j, so by Riemann-von Mangoldt r_j = -S(gamma_j + 0) with
S(t) = arg zeta(1/2 + it)/pi (principal value, valid while |S| < 1, which holds below t = 280).  E4 compares the two routes; its edge
is a skipped or doubled zero, which must shift the tally by exactly one lap.  E3: delta cannot see a shift of the section by a
whole lap (it is a coboundary) -- the count can.
"""
import os as _os; _HERE = _os.path.dirname(_os.path.abspath(__file__))
import mpmath as mp, json
mp.mp.dps = 30
Z = json.load(open(_os.path.join(_HERE, 'zeros_v_tau0.json'))); G = [mp.mpf(z["gamma"]) for z in Z]
FOLDS = {a: mp.mpf(tt) for a, tt in zip((13, 9, 4, 7, 2), [p[1] for p in json.load(open(_os.path.join(_HERE, 'meeting_set.json')))])}
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(c)
th = [mp.siegeltheta(g) for g in G]
r = [th[j]/mp.pi - j for j in range(len(G))]
ok("E0", abs(mp.siegelz(G[0])) < mp.mpf("1e-5") and abs(mp.siegelz(G[9])) < mp.mpf("1e-5"), "control: the stored ordinates are zeros of the real form on the line")
print(" zero   gamma       r_j (place in its lap)")
print("  " + "  ".join(f"{j+1}:{mp.nstr(r[j], 4)}" for j in range(14)))
print(f"   r over 79 zeros: min {mp.nstr(min(r), 4)}, max {mp.nstr(max(r), 4)}")
print(" two     delta      u = sin((pi/2)(r_j - r_j+1))   tau* from residuals   fold")
worst = 0; calls = {}
for j in range(13):
    d = 1 + r[j+1] - r[j]; u = mp.sin(mp.pi/2*(r[j]-r[j+1]))
    kap = (mp.log((G[j]+G[j+1])/2/(2*mp.pi))/4)**2          # (theta'/2)^2 at the middle, in x = 2 gamma
    ts = mp.log(u)/kap if u > 0 else None
    calls[j+1] = ts is not None
    f = FOLDS.get(j+1)
    if f is not None: worst = max(worst, abs(ts/f-1))
    print(f"  {j+1:2d},{j+2:<2d}  {mp.nstr(d, 5):8s}  {mp.nstr(u, 5):28s}  {mp.nstr(ts, 6) if ts is not None else 'none':20s}  {mp.nstr(f, 6) if f is not None else '-'}")
ok("E1", worst < mp.mpf("0.035"), f"the five folds from the residuals of their two zeros, largest miss {mp.nstr(100*worst, 3)}%")
ok("E2", all(calls[a] for a in FOLDS) and sum(calls.values()) <= 6, f"closing <=> r_j > r_(j+1): the five folds are among the {sum(calls.values())} twos with descending residual (the extra one: {[a for a in calls if calls[a] and a not in FOLDS]})")
# E3 scoped.  Domain: a shift of the section r -> r + h (h = 0.3731) changes no delta and no level u.  Edge: a shift by a whole lap
# (h = 1, i.e. relabelling every zero j -> j - 1) is equally invisible to delta, but the lap index no longer is the count:
# N(t) (mpmath nzeros) must disagree with the shifted index by exactly one at every midpoint.  delta reads the gaps, not the count.
h = mp.mpf("0.3731")
same = max(abs((r[j+1]+h)-(r[j]+h) - (r[j+1]-r[j])) for j in range(78))
same1 = max(abs((r[j+1]+1)-(r[j]+1) - (r[j+1]-r[j])) for j in range(78))
off = [mp.nzeros((G[j]+G[j+1])/2) - j for j in range(78)]            # shifted index of the lower zero is j (instead of j + 1)
ok("E3", same < mp.mpf("1e-25") and same1 < mp.mpf("1e-25") and all(o == 1 for o in off),
   f"domain: shifting the section by h = 0.3731 or by a whole lap changes no normalised gap (largest change {mp.nstr(max(same, same1), 2)}); "
   f"edge: under the whole-lap shift the index disagrees with the zero count N(t) by exactly {set(off)} at all 78 midpoints -- the gaps cannot see it, the count can")
# E4 scoped: the residual by a second route -- r_j = -arg zeta(1/2 + i(gamma_j + d))/pi just above each zero (d = 1e-8) -- and the
# tally r_79 - r_1 read as a count; edge: zero 40 skipped / doubled must shift the tally by exactly -1 / +1 lap against arg zeta
dlt = mp.mpf("1e-8")
def S_above(g): return mp.arg(mp.zeta(mp.mpc(mp.mpf(1)/2, g+dlt)))/mp.pi
Sv = [S_above(g) for g in G]
dev = max(abs(r[j]+Sv[j]) for j in range(len(G)))
tot = mp.fsum(r[j+1]-r[j] for j in range(78))
def resid(Gs): return [mp.siegeltheta(g)/mp.pi - j for j, g in enumerate(Gs)]
rs_ = resid(G[:39] + G[40:]); rd_ = resid(G[:40] + [G[39]] + G[40:])
sz = -(Sv[-1] - Sv[0])
ok("E4", dev < mp.mpf("1e-7") and abs((rs_[-1]-rs_[0]) - sz - 1) < mp.mpf("1e-7") and abs((rd_[-1]-rd_[0]) - sz + 1) < mp.mpf("1e-7"),
   f"domain: r_j from theta and the index = -S(gamma_j + 0) from arg zeta at all {len(G)} zeros (largest difference {mp.nstr(dev, 3)}; S falls at "
   f"theta'/pi ~ 0.5 per unit over d = 1e-8); tally r_79 - r_1 = {mp.nstr(tot, 6)}; edge: with zero 40 skipped the tally is off by "
   f"{mp.nstr((rs_[-1]-rs_[0]) - sz, 6)} lap, with zero 40 doubled by {mp.nstr((rd_[-1]-rd_[0]) - sz, 6)} (predicted +1, -1)")
# a purely local rule (mutual nearest neighbours) also finds the folds, and without the marginal extra
gaps = [G[j+1]-G[j] for j in range(78)]
mnn = [j+1 for j in range(78) if (j == 0 or gaps[j] < gaps[j-1]) and (j == 77 or gaps[j] < gaps[j+1])]     # each zero's nearer neighbour is the other
ok("E5", [a for a in mnn if a <= 13] == sorted(FOLDS), f"mutual nearest neighbours below gamma = 61 are exactly the five folds: {[a for a in mnn if a <= 13]} (the residual sign rule also admits the marginal 6,7; this rule does not)")
# survivors by window from mutual nearest neighbours + meeting time from the residuals (nothing else)
_SV = json.load(open(_os.path.join(_HERE, 'survivors.json')))      # counted on the axis by heat_plane_generate.py, which regenerates the file
WIN = [tuple(w) for w in _SV["windows"]]; MEAS = {float(t): c for t, c in _SV["counts"].items()}
miss = 0
for tau, meas in MEAS.items():
    gone = set()
    for a in mnn:
        j = a-1; u = mp.sin(mp.pi/2*(r[j]-r[j+1]))
        if u <= 0: continue
        kap = (mp.log((G[j]+G[j+1])/2/(2*mp.pi))/4)**2
        if mp.log(u)/kap > tau: gone.update((j, j+1))
    pred = [sum(1 for i in range(79) if lo < G[i] <= hi and i not in gone) for lo, hi in WIN]
    miss += sum(abs(p-m) for p, m in zip(pred, meas))
    print(f"   tau = {tau}: survivors predicted {pred}  counted {meas}")
print(f"   [MEASUREMENT] nine survivor counts from mutual nearest neighbours and residual timing alone: total miss {miss} (the residual timing runs 1-3% early; the two-zero reader of meeting_times.py misses 2)")
print(f"   mutual nearest-neighbour twos among 79 zeros: {len(mnn)}; zeros in none: {79-2*len(mnn)}")
# smallest void first: order of meeting by delta
order = sorted(FOLDS, key=lambda a: 1 + r[a] - r[a-1])
ok("E6", [FOLDS[a] for a in order] == sorted(FOLDS.values(), reverse=True), f"the folds occur in the order of their normalised gaps, smallest first: {order}")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
