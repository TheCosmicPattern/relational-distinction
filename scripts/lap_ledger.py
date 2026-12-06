"""The lap ledger: no gap is a fact about one two.
theta_j = vartheta(gamma_j)/pi = (j-1) + r_j.  Gap delta_j = 1 + r_{j+1} - r_j;  drop d_j = r_j - r_{j+1} = 1 - delta_j.
The count pulled through fixes sum(delta) = N-1 up to the two end residuals: sum d_j = r_1 - r_N.
So the drops of the folding twos are paid by the widenings of everything else; u_j = sin(pi d_j/2), sigma*_j = ln u_j.
Scope.  The telescoping sum d_j = r_1 - r_N holds for any sequence; what has scope is its reading as the zero count, which needs the
lap section to be defined (index j = the count N(t)).  Domain: the index is checked against an independent count (mpmath nzeros)
at every midpoint, and the ledger total against arg zeta (r_j = -S(gamma_j + 0)).  Edge: a skipped or doubled zero must shift the
tally by exactly one lap, and the band (L4) must break."""
import os as _os; _HERE = _os.path.dirname(_os.path.abspath(__file__))
import json, mpmath as mp
mp.mp.dps = 25
D = _os.path.join(_HERE, "")
G = [mp.mpf(q["gamma"]) for q in json.load(open(D+"zeros_v_tau0.json"))]; N = len(G)
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(c)
def residuals(Gs): th = [mp.siegeltheta(g)/mp.pi for g in Gs]; return [th[j]-j for j in range(len(Gs))]
def S_above(g): return mp.arg(mp.zeta(mp.mpc(mp.mpf(1)/2, g+mp.mpf("1e-8"))))/mp.pi     # S(gamma + 0); |S| < 1 below t = 280
r = residuals(G)
d = [r[j]-r[j+1] for j in range(N-1)]; dl = [1-x for x in d]
# L0: the index is the count -- independent route: N(t) from mpmath.nzeros at every midpoint, below the first and at the top
mids = [(G[j]+G[j+1])/2 for j in range(N-1)]
cnt = [mp.nzeros(t) for t in mids]
bad = [j+1 for j in range(N-1) if cnt[j] != j+1]
ok("L0", not bad and mp.nzeros(G[0]/2) == 0 and mp.nzeros(G[-1]+mp.mpf("0.01")) == N,
   f"the ledger index is the zero count: N(t) (mpmath nzeros, an independent route) = j at all {N-1} midpoints, 0 below gamma_1, {N} just above gamma_{N} (mismatches {bad})")
gap = lambda j: dl[j] if 0 <= j < N-1 else mp.inf
hor = [j for j in range(N-1) if dl[j] < gap(j-1) and dl[j] < gap(j+1)]; rest = [j for j in range(N-1) if j not in hor]
sh, sr = sum(d[j] for j in hor), sum(d[j] for j in rest)
print(f" N = {N}; residuals r lie in [{mp.nstr(min(r),4)}, {mp.nstr(max(r),4)}]; r_1 = {mp.nstr(r[0],5)}, r_N = {mp.nstr(r[-1],5)}")
print(f"   ledger: {len(hor)} horizon twos drop {mp.nstr(sh,5)} laps in all, the other {len(rest)} gaps give back {mp.nstr(sr,5)}; the sum {mp.nstr(sh+sr,5)}")
# L1 scoped: domain = the stored list with the index checked (L0); tally against arg zeta at the two end zeros.
# edge = zero 40 skipped (tally must fall by exactly one lap against the same arg-zeta route) and zero 40 doubled (rise by one)
Sz = S_above(G[-1]) - S_above(G[0])
tally = sh + sr
Gs = G[:39] + G[40:]; rs_ = residuals(Gs); tally_skip = rs_[0] - rs_[-1]
Gd = G[:40] + [G[39]] + G[40:]; rd_ = residuals(Gd); tally_dbl = rd_[0] - rd_[-1]
ok("L1", abs(tally - Sz) < mp.mpf("1e-7") and abs((tally_skip - Sz) + 1) < mp.mpf("1e-7") and abs((tally_dbl - Sz) - 1) < mp.mpf("1e-7"),
   f"domain: the ledger total r_1 - r_N = {mp.nstr(tally,8)} is returned by arg zeta, S(gamma_N+0) - S(gamma_1+0) = {mp.nstr(Sz,8)}; "
   f"edge: with zero 40 skipped the tally is off by {mp.nstr(tally_skip - Sz, 8)} lap, with zero 40 doubled by {mp.nstr(tally_dbl - Sz, 8)} (predicted -1, +1: the last index moves by one lap)")
ok("L2", min(d[j] for j in hor) > 0, f"every horizon two has a positive drop (least {mp.nstr(min(d[j] for j in hor),4)}, greatest {mp.nstr(max(d[j] for j in hor),4)}); mean {mp.nstr(sh/len(hor),4)} against {mp.nstr(sr/len(rest),4)} for the rest")
inner = [j for j in hor if 0 < j < N-2]
fl = [(d[j], -(d[j-1]+d[j+1])/2) for j in inner]
num = sum(a*b for a, b in fl); c = num/mp.sqrt(sum(a*a for a, _ in fl)*sum(b*b for _, b in fl))
ok("L3", c > 0.8, f"a two's drop against the mean widening of its two flanks, {len(inner)} twos: cosine {mp.nstr(c,4)}; mean ratio flank/drop {mp.nstr(sum(b/a for a,b in fl)/len(fl),4)}")
# L4: the band -- every residual sits inside one lap (measured); edge: the same skipped zero breaks it
w = max(r)-min(r); w2 = max(rs_)-min(rs_)
bad2 = sum(1 for j in range(len(Gs)-1) if mp.nzeros((Gs[j]+Gs[j+1])/2) != j+1)
ok("L4", w < 1 and w2 > 1 and bad2 > 0, f"domain: all {N} residuals lie in a band of width {mp.nstr(w,4)} < 1 (measured); "
   f"edge: with zero 40 skipped the band is {mp.nstr(w2,4)} laps and the count disagrees with the index at {bad2} midpoints")
print(f"[RECORD] L4b: largest drop across one gap {mp.nstr(max(d),4)} (zeros {d.index(max(d))+1},{d.index(max(d))+2}) -- not a check: a drop is a difference of two residuals, so it is below the band width for any sequence")
# control: the same 78 gaps, each unchanged, in another order - the band is a fact about the arrangement, not about any gap
def band(order):
    x = [r[0]]
    for j in order: x.append(x[-1]-d[j])
    return max(x)-min(x)
srt = sorted(range(N-1), key=lambda j: dl[j]); alt = hor+rest
ws, wa = band(srt), band(alt)
ok("L5", ws > 1 and wa > 1, f"control - the same gaps sorted by size give a band of {mp.nstr(ws,4)} laps; folding twos first, then the rest, {mp.nstr(wa,4)} laps; in their own order {mp.nstr(w,4)}")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
