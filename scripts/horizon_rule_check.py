"""Re-check of the horizon rule from the stored folds (folds_60_100.json) and the heat-time-0 list (zeros_v_tau0.json); both files are regenerated from zeta and the theta kernel by heat_plane_generate.py.
Rule: a zero's horizon is the lesser of its two gaps (to the zero below, to the zero above); a two folds when it is the horizon of both
its zeros.  Then, from heat-time-0 data only: when = (g/2e) ln(1 - e);  where = the two's centre carried at its own mean velocity."""
import os as _os; _HERE = _os.path.dirname(_os.path.abspath(__file__))
import json, mpmath as mp
mp.mp.dps = 25
Z = json.load(open(_os.path.join(_HERE, 'zeros_v_tau0.json'))); G = [mp.mpf(q["gamma"]) for q in Z]; V = [mp.mpf(q["v"]) for q in Z]
F = json.load(open(_os.path.join(_HERE, 'folds_60_100.json')))
gap = [G[j+1]-G[j] for j in range(78)]
pred = [j for j in range(12, 28) if gap[j] < gap[j-1] and gap[j] < gap[j+1]]
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(c)
ok("K0", len(F) == len(pred) == 6, f"{len(pred)} twos are the horizon of both their zeros between heights 59 and 101, and {len(F)} folds were found from those starts")
print(" two      when: predicted / found      where: predicted / found")
wt = wh = 0
for j, (_, h, t) in zip(pred, F):
    D = 2*gap[j]; g = (D/2)**2; e = 1 - D/4*(V[j+1]-V[j]); ts = (g/(2*e))*mp.log(1-e)
    ph = (G[j]+G[j+1])/2 + mp.mpf(t)*(V[j]+V[j+1])/4
    wt = max(wt, abs(ts/mp.mpf(t)-1)); wh = max(wh, abs(ph-mp.mpf(h)))
    print(f"  {j+1:2d},{j+2:<2d}   {mp.nstr(ts, 6):9s} / {mp.nstr(mp.mpf(t), 6):9s}       {mp.nstr(ph, 7):9s} / {mp.nstr(mp.mpf(h), 7)}")
ok("K1", wt < mp.mpf("0.013"), f"when: all six within {mp.nstr(100*wt, 3)}%")
ok("K2", wh < mp.mpf("0.08"), f"where: all six within {mp.nstr(wh, 2)} in height")
# the stored label of each fold (the two zeros that meet there, followed from tau = 0 by heat_plane_generate.py) must be its predicted two
labels = [a for a, _, _ in F]
ok("K5", labels == [j+1 for j in pred], f"stored labels {labels} are the predicted twos {[j+1 for j in pred]} (lower zero of each two)")
# control: labelling by the nearest heat-time-0 midpoint (ignoring that the zeros drift) does not return the stored labels
mid = [min(range(78), key=lambda k: abs((G[k]+G[k+1])/2 - mp.mpf(h)))+1 for _, h, _ in F]
ok("K6", mid != labels, f"control - nearest heat-time-0 midpoint labels {mid} differ from the stored labels {labels}: the zeros move before they meet")
# twins: the closing twos the rule rejects (e < 1 but not the horizon of both zeros) had no fold of their own
rej = [j+1 for j in range(12, 28) if j not in pred and 0 < 1 - 2*gap[j]/4*(V[j+1]-V[j]) < 1]
ok("K3", rej == [17, 20], f"closing twos rejected by the rule at tau = 0: {rej} (followed in heat_plane_generate.py B4: zero 20 leaves with 19, and 17,18 folds only at tau* = -7.314, after the twos on both sides of it have left -- the rule read along the flow)")
# K4: the rule against 'closing' alone -- closing twos overlap (a measured fact about these zeros)
closing = [j for j in range(78) if 0 < 1 - 2*gap[j]/4*(V[j+1]-V[j]) < 1]
over = [(closing[i]+1, closing[i]+2) for i in range(len(closing)-1) if closing[i]+1 == closing[i+1]]
ok("K4", len(over) > 0, f"control - 'closing' alone puts a zero in two twos at once ({len(over)} adjacent closing pairs, first {over[:3]}); the horizon rule does not (K4b)")
# K4b scoped.  Domain: two strict local minima of the gap sequence are never adjacent (true for any sequence without ties), and the
# measured gaps have no ties (least difference of neighbouring gaps printed).  Edge: a tie -- plant gap[k+1] = gap[k] at a strict
# minimum k: the strict rule must lose both twos, the non-strict rule (<=) must return two adjacent twos sharing a zero.
hz = lambda gp, strict: [j for j in range(1, len(gp)-1) if ((gp[j] < gp[j-1] and gp[j] < gp[j+1]) if strict else (gp[j] <= gp[j-1] and gp[j] <= gp[j+1]))]
h0 = hz(gap, True); mind = min(abs(gap[j+1]-gap[j]) for j in range(77))
kk = h0[3]; gt = gap[:]; gt[kk+1] = gt[kk]
hs, hn = hz(gt, True), hz(gt, False)
ok("K4b", not any(a+1 == b for a, b in zip(h0, h0[1:])) and mind > 0 and kk not in hs and kk+1 not in hs and kk in hn and kk+1 in hn,
   f"domain: the {len(h0)} horizon twos among 78 gaps never share a zero, and no two neighbouring gaps tie (least difference {mp.nstr(mind, 3)}); "
   f"edge: with a tie planted at two {kk+1},{kk+2} the strict rule drops both twos and the non-strict rule returns the adjacent twos {kk+1} and {kk+2}")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
