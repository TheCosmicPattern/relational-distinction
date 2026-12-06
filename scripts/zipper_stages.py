"""R = D - S on the heat axis: the frozen law is the static stage S, the true flow is D, and their difference composes by the
zipper  R_(u>>v) = R_v D_u + S_v R_u  (the first stage's defect is carried through the second; nothing is lost in between).
For the slow two (zeros 2, 3; fold at tau* = -12.49451) the one-stage frozen law misses by 4.4%.  Restarting the frozen law from a later
heat time tau_i, with e and R read again from the source at the two zeros, leaves only the defect of the remaining stage.
Also printed: the rest R of this two along the way (it falls: neighbours that have left the axis count for less), and kappa*R-type reciprocity:
2 g_inf R = 1 for the balanced gap g_inf = 1/(2R).
The zipper itself is tested on the state X = (g, R) of the two: S_s(g, R) = (1/(2R) + (g - 1/(2R)) e^(-4 R s), R) (the frozen law
dg/dtau = 2 - 4 g R, R carried), D_s = the tracked zeros; D_(u>>v) X is taken from a SEPARATE tracking run (step 1/2, no restart) and
the right side from the staged run (step 1/4, state re-read at the restart), so the two sides are computed by different routes.
Scope: the zipper holds when both stages compose (D_(u>>v) = D_v D_u, S_(u>>v) = S_v S_u with R carried).  Its edge is a static stage
that does not compose -- the frozen law restarted with R re-read from the true state -- where it must fail by a predicted amount.
What Z5 actually tests: written out, the zipper is algebra once both stages compose, so its content is the two composition facts --
the true flow tracked in one run equals the staged run re-read at the restart (two independent tracking routes), and the frozen law
with R carried is a semigroup.  The edge's predicted miss is likewise S_v S_u X - S'_(u>>v) X given those two facts."""

import mpmath as mp, sys
mp.mp.dps = 150
L = mp.mpf("2.2"); h = mp.mpf(1)/128; nodes = []
k = -int(6.6/h)
while k <= int(6.6/h):
    t = k*h; sh = mp.pi/2*mp.sinh(t); x = L/2*(1+mp.tanh(sh)); w = L/2*h*mp.pi/2*mp.cosh(t)/mp.cosh(sh)**2
    if 0 < x < L and w > mp.mpf(10)**-165: nodes.append((x, w))
    k += 1
def cs(u, ns):
    e4 = mp.e**(4*u)
    return sum((2*mp.pi**2*n**4*mp.e**(9*u) - 3*mp.pi*n*n*mp.e**(5*u))*mp.e**(-mp.pi*n*n*e4) for n in ns)
ALL = [(u, w*cs(u, range(1, 12))) for u, w in nodes]

def jets(tau, x):
    f0 = f1 = f2 = mp.mpf(0)
    for u, a in ALL:
        w = a*mp.e**(tau*u*u); c = mp.cos(x*u); s_ = mp.sin(x*u)
        f0 += w*c; f1 -= w*u*s_; f2 -= w*u*u*c
    return 2*f0, 2*f1, 2*f2
def newton(tau, x):
    for _ in range(80):
        f0, f1, f2 = jets(tau, x); dx = f0/f1; x -= dx
        if abs(dx) < mp.mpf(10)**-40: return x
    return None
def state(tau, xa, xb):
    va = jets(tau, xa); vb = jets(tau, xb)
    D = xb-xa; g = (D/2)**2; e = 1 - D/4*(vb[2]/vb[1] - va[2]/va[1])
    return g, e, e/(2*g)
FOLD = mp.mpf("-12.4945131")
XA0, XB0 = 2*mp.mpf("21.022040"), 2*mp.mpf("25.010858")
xa, xb = XA0, XB0
res = []; rows = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}", flush=True); res.append(c)
print(" restart at   g          e          R          frozen tau* from there   miss against the fold   balanced gap^2 1/(2R)")
for kk in range(0, 49):
    tau = -mp.mpf(kk)/4
    xa, xb = newton(tau, xa), newton(tau, xb)
    if kk % 8 == 0 or kk == 46:
        g, e, R = state(tau, xa, xb)
        ts = tau + (g/(2*e))*mp.log(1-e)
        rows.append((tau, g, e, R, ts))
        print(f"  {mp.nstr(tau, 4):8s}  {mp.nstr(g, 6):9s}  {mp.nstr(e, 6):9s}  {mp.nstr(R, 6):9s}  {mp.nstr(ts, 8):22s}  {mp.nstr(100*(ts/FOLD-1), 3):>8s} %              {mp.nstr(1/(2*R), 5)}", flush=True)
miss = [abs(r[4]/FOLD-1) for r in rows]
ok("Z1", all(miss[i+1] < miss[i] for i in range(len(miss)-1)), "each later restart leaves a smaller defect: " + ", ".join(mp.nstr(100*m_, 3)+"%" for m_ in miss))
ok("Z2", miss[-1] < mp.mpf("1e-3"), f"restarting one unit before the fold gives it to {mp.nstr(100*miss[-1], 2)}%")
ok("Z3", all(rows[i+1][3] < rows[i][3] for i in range(len(rows)-1)), f"the rest of this two falls all the way down ({mp.nstr(rows[0][3], 4)} -> {mp.nstr(rows[-1][3], 4)}; it does not rise): neighbours that have left the axis hold it open less, so it closes sooner than the static stage says")
# twin: composing stages while dropping the first stage's carried state (restart with tau_i but the heat-time-0 values of g, e) does not improve
bad = abs((rows[2][0] + (rows[0][1]/(2*rows[0][2]))*mp.log(1-rows[0][2]))/FOLD - 1)
ok("Z4", bad > miss[0], f"control - restarting the clock without re-reading the state is worse than not restarting ({mp.nstr(100*bad, 3)}% against {mp.nstr(100*miss[0], 3)}%)")
# ---- Z5: the zipper identity on the state X = (g, R), stages u = v = -4 (tau: 0 -> -4 -> -8) ----
def S(s, X):
    g, R = X; return (1/(2*R) + (g - 1/(2*R))*mp.e**(-4*R*s), R)
sub = lambda P, Q: (P[0]-Q[0], P[1]-Q[1])
X0 = (rows[0][1], rows[0][3]); DuX = (rows[2][1], rows[2][3]); DvDuX = (rows[4][1], rows[4][3])
ya, yb = XA0, XB0                                                    # second route: one run, step 1/2, no restart
for kk in range(1, 17):
    ya, yb = newton(-mp.mpf(kk)/2, ya), newton(-mp.mpf(kk)/2, yb)
g8, e8, R8 = state(mp.mpf(-8), ya, yb); Duv = (g8, R8)
u = v = mp.mpf(-4)
LHS = sub(Duv, S(u+v, X0))                                           # R_(u>>v) X, one tracking run
RvDu = sub(DvDuX, S(v, DuX))                                         # R_v (D_u X), staged run
SvRu = sub(S(v, DuX), S(v, S(u, X0)))                                # S_v acting across the first stage's defect
zres = max(abs(LHS[i] - (RvDu[i] + SvRu[i])) for i in range(2))
# edge: a static stage that does not compose -- restarted with R re-read from the true state at tau = -4:
#   S'_(u>>v) X = S_v((S_u X)_g, R(D_u X)).  Predicted mismatch of the zipper: S_v(S_u X) - S'_(u>>v) X (nonzero, computed apart)
SuX = S(u, X0); Sp = S(v, (SuX[0], DuX[1]))
LHSp = sub(Duv, Sp)
pred = sub(S(v, SuX), Sp)
mis = LHSp[0] - (RvDu[0] + SvRu[0])
ok("Z5", zres < mp.mpf(10)**-30*max(abs(LHS[0]), abs(LHS[1])) and abs(mis - pred[0]) < mp.mpf(10)**-30 and abs(mis) > mp.mpf("1e-3"),
   f"domain: the true flow composes across the restart (one tracking run vs the staged run, two routes) and the frozen law with R carried is a semigroup, "
   f"so R_(u>>v) = R_v D_u + S_v R_u holds, to {mp.nstr(zres, 3)} "
   f"(left side g {mp.nstr(LHS[0], 8)}; carried term S_v R_u = {mp.nstr(SvRu[0], 6)}, {mp.nstr(100*abs(SvRu[0]/LHS[0]), 3)}% of it); "
   f"edge: the frozen law restarted with R re-read does not compose and the zipper misses by {mp.nstr(mis, 6)} in g, the predicted {mp.nstr(pred[0], 6)}")
# the carried term, linearised: S_v R_u ~ (dS_v/dX at S_u X) R_u; the remainder is second order in R_u (recorded)
Ru = sub(DuX, S(u, X0)); base = S(u, X0); eps = mp.mpf(10)**-40
Jg = [(S(v, (base[0]+eps, base[1]))[0]-S(v, base)[0])/eps, (S(v, (base[0], base[1]+eps))[0]-S(v, base)[0])/eps]
lin = Jg[0]*Ru[0] + Jg[1]*Ru[1]
print(f"[RECORD] Z6: linearised carry dS_v . R_u = {mp.nstr(lin, 6)} against S_v R_u = {mp.nstr(SvRu[0], 6)} in g (remainder {mp.nstr(abs(lin-SvRu[0])/abs(SvRu[0]), 3)} relative, "
      f"R_u = ({mp.nstr(Ru[0], 4)}, {mp.nstr(Ru[1], 4)})) -- a measurement of the second-order remainder, not a check")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
