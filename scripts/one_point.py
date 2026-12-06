"""One point instead of two zeros and a rest.
At an extremum x_e of F in x (F_x = 0) put  G = -2F/F_xx  (the squared half-gap of the osculating parabola; G = 0 is a meeting).
Along the curve F_x = 0, with F_tau = -F_xx:   dG/dtau = 2 + G Q,   Q = (F_xx F_xxxx - F_xxx^2)/F_xx^2 = (log|F_xx|)_xx.
So e_pt = -G Q/2 plays the part of e, read from the jet of F at one point, and the frozen law gives
tau* = (G / 2 e_pt) ln(1 - e_pt).  Compared with the folds found directly (meeting_set.json).
Angle forms beside the ratio forms: theta = arctan(C/S) for the one-sided transform Z = C + iS (S > 0), and the
phase psi = arg(F + iF_x), d psi = -L dx/(F^2 + F_x^2), L = F_x^2 - F F_xx; L < 0 only in a tongue below a fold."""
import os as _os; _HERE = _os.path.dirname(_os.path.abspath(__file__))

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

import json
def jets(tau, x):
    f = [mp.mpf(0)]*5; sn = mp.mpf(0)
    for u, a in ALL:
        w = a*mp.e**(tau*u*u); c = mp.cos(x*u); s_ = mp.sin(x*u)
        f[0] += w*c; f[1] -= w*u*s_; f[2] -= w*u*u*c; f[3] += w*u**3*s_; f[4] += w*u**4*c; sn += w*s_
    return [2*v for v in f], sn
G0 = [mp.mpf(v) for v in "14.134725 21.022040 25.010858 30.424876 32.935062 37.586178 40.918719 43.327073 48.005151 49.773832 52.970321 56.446248 59.347044 60.831779".split()]
FOLDS = {a: mp.mpf(t) for a, t in zip((13, 9, 4, 7, 2), [p[1] for p in json.load(open(_os.path.join(_HERE, 'meeting_set.json')))])}
tau = mp.mpf(0); res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}", flush=True); res.append(c)
print(" between   x_e/2      G          g (two zeros)   e_pt     tau* from one point   fold found    S at x_e")
rows = []
for a in range(13):
    lo, hi = 2*G0[a], 2*G0[a+1]                       # F_x changes sign between two consecutive zeros: bisect, no free start
    flo = jets(tau, lo)[0][1]
    for _ in range(110):
        mid = (lo+hi)/2; fm = jets(tau, mid)[0][1]
        if (fm > 0) == (flo > 0): lo, flo = mid, fm
        else: hi = mid
    x = (lo+hi)/2
    f, sn = jets(tau, x)
    G = -2*f[0]/f[2]; Q = (f[2]*f[4]-f[3]**2)/f[2]**2; e = -G*Q/2
    ts = (G/(2*e))*mp.log(1-e) if 0 < e < 1 else None
    g = (G0[a+1]-G0[a])**2
    rows.append((a+1, G, g, e, ts, sn))
    if a == 8: XE9 = x
    print(f"  {a+1:2d},{a+2:<2d}   {mp.nstr(x/2, 7):9s}  {mp.nstr(G, 6):9s}  {mp.nstr(g, 6):13s}  {mp.nstr(e, 5):7s}  {mp.nstr(ts, 7) if ts is not None else 'none':20s}  {mp.nstr(FOLDS[a+1], 7) if a+1 in FOLDS else '-':12s}  {mp.nstr(sn, 4)}", flush=True)
low = sorted(rows, key=lambda r: r[3])[:5]
ok("P1", {r[0] for r in low} == set(FOLDS), f"the five smallest e_pt are the five folds found in the plane: {[(r[0], float(mp.nstr(r[3], 4))) for r in low]}; other extrema with e_pt < 1: {[(r[0], float(mp.nstr(r[3], 4))) for r in rows if r[4] is not None and r[0] not in FOLDS]}")
# P2 checks the manuscript's own sentence, not a tolerance fitted to this run: section 5 ("One point") prints the frozen one-point
# meeting times -1.262, -1.753, -3.556, -3.723, -9.114 (folds of 13,14; 9,10; 4,5; 7,8; 2,3) and says they reach the folds "to 2-27%".
PRINTED = {13: mp.mpf("-1.262"), 9: mp.mpf("-1.753"), 4: mp.mpf("-3.556"), 7: mp.mpf("-3.723"), 2: mp.mpf("-9.114")}
pred = {r[0]: r[4] for r in rows if r[0] in FOLDS}
digits_ok = all(abs(pred[a] - PRINTED[a]) <= mp.mpf("0.0005") for a in PRINTED)
miss = {a: abs(pred[a]/FOLDS[a]-1) for a in PRINTED}
range_ok = int(mp.nint(100*min(miss.values()))) == 2 and int(mp.nint(100*max(miss.values()))) == 27
ok("P2", digits_ok and range_ok, "the manuscript's printed one-point times are reproduced to their printed digits (" +
   ", ".join(f"{mp.nstr(pred[a], 6)} for {mp.nstr(PRINTED[a], 4)}" for a in PRINTED) + f") and their misses against the folds run "
   f"{mp.nstr(100*min(miss.values()), 3)}% to {mp.nstr(100*max(miss.values()), 3)}%, the printed '2-27%'")
# P2b: the same jet by a second route -- the Hadamard product of F_0(x) = Xi(x/2): log-derivatives at the extremum from the 79 stored
# zeros (+-x_k) and the Riemann-von Mangoldt tail beyond gamma = 200 (level_form.py uses this route)
with mp.workdps(25):
    ZS = [2*mp.mpf(z_["gamma"]) for z_ in json.load(open(_os.path.join(_HERE, 'zeros_v_tau0.json')))]
    def Pn(n, xx):
        s_ = mp.fsum(1/(xx-xk)**n + 1/(xx+xk)**n for xk in ZS)
        tl = mp.quad(lambda tt: (1/(xx-2*tt)**n + 1/(xx+2*tt)**n)*mp.log(tt/(2*mp.pi))/(2*mp.pi), [mp.mpf(200), mp.inf])
        return (-1)**(n-1)*mp.factorial(n-1)*(s_ + tl)
    devh = []
    for r in rows:
        if r[0] not in FOLDS: continue
        lo_, hi_ = ZS[r[0]-1]+mp.mpf("1e-6"), ZS[r[0]]-mp.mpf("1e-6"); flo_ = Pn(1, lo_)
        for _ in range(80):
            m_ = (lo_+hi_)/2
            if (Pn(1, m_) > 0) == (flo_ > 0): lo_ = m_
            else: hi_ = m_
        xe = (lo_+hi_)/2; p2, p3, p4 = Pn(2, xe), Pn(3, xe), Pn(4, xe)
        Gh = -2/p2; eh = -Gh*((p2*(p4+3*p2**2) - p3**2)/p2**2)/2
        devh.append(max(abs(Gh/r[1]-1), abs(eh/r[3]-1)))
ok("P2b", max(devh) < mp.mpf("1e-3"), f"second route: G and e_pt at the five fold extrema from the zeros (Hadamard) agree with the quadrature jet to {mp.nstr(max(devh), 3)} (relative; the stored zeros carry 10 digits and the tail is smoothed)")
ok("P3", all(r[5] > 0 for r in rows), "the sine partner S is positive at every extremum")
# the law dG/dtau = 2 + GQ itself, by a finite difference in tau at the extremum between zeros 9, 10
def Gat(t, x0):
    x = x0
    for _ in range(60):
        f, _s = jets(t, x); dx = f[1]/f[2]; x -= dx
        if abs(dx) < mp.mpf(10)**-40: break
    f, _s = jets(t, x); return -2*f[0]/f[2], (f[2]*f[4]-f[3]**2)/f[2]**2
h = mp.mpf("1e-6"); x0 = XE9
Gp, _ = Gat(h, x0); Gm, _ = Gat(-h, x0); Gc, Qc = Gat(mp.mpf(0), x0)
ok("P4", abs((Gp-Gm)/(2*h) - (2+Gc*Qc)) < mp.mpf("1e-8"), f"dG/dtau = 2 + GQ at the extremum between zeros 9, 10: {mp.nstr((Gp-Gm)/(2*h), 12)} = {mp.nstr(2+Gc*Qc, 12)}")
ok("P5", abs((Gp-Gm)/(2*h) - 2) > mp.mpf("0.1"), "control - the slope there is not the free value 2")
# angle forms on the axis at tau = 0 and tau = -1.5
for t in ("0", "-1.5"):
    Lmin = None; thmax = 0
    for k in range(400, 2500, 5):
        x = mp.mpf(k)/20; f, sn = jets(mp.mpf(t), x)
        L = (f[1]**2 - f[0]*f[2])/(f[0]**2+f[1]**2)
        if Lmin is None or L < Lmin[0]: Lmin = (L, x/2)
        thmax = max(thmax, abs(mp.atan(f[0]/(2*sn))))
    print(f"   tau = {t}: least value of -d psi/dx on 10 < gamma < 62.5 is {mp.nstr(Lmin[0], 5)} at gamma = {mp.nstr(Lmin[1], 6)}; largest |theta| = |arctan(C/S)| = {mp.nstr(thmax, 5)}")
    if t == "0":
        # P6 scoped.  Domain: the real-zero carrier, where N = F_x^2 - F F_xx = -F^2 (log F)'' and, by the Hadamard product of
        # F_0(x) = Xi(x/2), -(log F)'' = sum_k [(x - x_k)^-2 + (x + x_k)^-2] > 0 -- an identity, a sum of positive terms.  Second route:
        # the jet value N/F^2 at five points between zeros against that sum (79 stored zeros + smooth tail, Pn above).  Edge: P7 --
        # at tau = -1.5 a pair has left the axis and the phase reverses in a tongue.  The 420 samples are the measurement beside it.
        with mp.workdps(25):
            pts6 = [2*(G0[a] + G0[a+1])/2 for a in (0, 3, 6, 9, 12)]
            dev6 = []
            for xx in pts6:
                f6, _s6 = jets(mp.mpf(0), xx)
                dev6.append(abs((f6[1]**2 - f6[0]*f6[2])/f6[0]**2 + Pn(2, xx)) / abs(Pn(2, xx)))
        ok("P6", Lmin[0] > 0 and max(dev6) < mp.mpf("2e-3"),
           f"domain (zeros real): -(log F)'' = sum_k [(x-x_k)^-2 + (x+x_k)^-2] > 0 is an identity of the Hadamard product; the jet value N/F^2 agrees with that sum at five "
           f"points between zeros to {mp.nstr(max(dev6), 3)} (relative), and the phase advances at all 420 samples of 10 < gamma < 62.5 (least -d psi/dx {mp.nstr(Lmin[0], 4)}); "
           "edge: P7 -- off the real-zero carrier (tau = -1.5) the phase reverses")
    else: ok("P7", Lmin[0] < 0 and abs(Lmin[1]-mp.mpf("60.5")) < 1, "at tau = -1.5 the phase stalls and reverses in a tongue at the fold of zeros 13, 14")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
