"""T on the heat axis: reversal of heat time about a fold.
A two is one curve in the time t with t^2 = 2 (tau - tau*): its two zeros are x(+t) and x(-t); below the fold t is imaginary
and the same curve gives the conjugate pair.  The even readings (centre, g) pass through the fold analytically; the odd one
(which zero / which side) is what the reversal exchanges.
Row law on both sides:  cos(pi rho s) = exp(-kappa D)  at tau* + D,   cosh(pi rho eps) = exp(+kappa D)  at tau* - D.  Hence the mirror law
      cos(pi rho s(tau* + D)) * cosh(pi rho eps(tau* - D)) = 1,    i.e.   pi rho s = arctan(sinh(pi rho eps)),
the circular angle on the axis is the arctangent of the hyperbolic sine of the angle off it.  Tested on zeros 9, 10 (fold from meeting_set.json)."""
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
    f0 = f1 = mp.mpc(0)
    for u, a in ALL:
        w = a*mp.e**(tau*u*u); f0 += w*mp.cos(x*u); f1 -= w*u*mp.sin(x*u)
    return 2*f0, 2*f1
def newton(tau, x):
    for _ in range(80):
        f0, f1 = jets(tau, x); dx = f0/f1; x -= dx
        if abs(dx) < mp.mpf(10)**-40: return x
    return None
P = json.load(open(_os.path.join(_HERE, 'meeting_set.json')))[1]
gs, ts = mp.mpf(P[0]), mp.mpf(P[1]); xs = 2*gs
step = mp.mpf(1)/16; N = 29
d0 = mp.sqrt(2*step)
xa, xb = mp.mpf(xs-d0), mp.mpf(xs+d0); z = mp.mpc(xs, d0)
up, dn = [], []
for k in range(1, N+1):
    xa, xb = mp.re(newton(ts+k*step, xa)), mp.re(newton(ts+k*step, xb))
    z = newton(ts-k*step, z)
    if mp.im(z) < 0: z = mp.conj(z)
    up.append(((xb-xa)/2, (xa+xb)/2)); dn.append((mp.im(z), mp.re(z)))
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}", flush=True); res.append(c)
print(" D       s at tau*+D   eps at tau*-D   pi rho s    arctan(sinh(pi rho eps))   ratio    eps/s (local form says 1)")
worst = 0; loc = 0
for k in (2, 6, 10, 14, 18, 22, 26, 29):
    s_, ca = up[k-1]; e_, cb = dn[k-1]
    ra = mp.log(ca/(4*mp.pi))/(4*mp.pi); rb = mp.log(cb/(4*mp.pi))/(4*mp.pi)
    lhs = mp.pi*ra*s_; rhs = mp.atan(mp.sinh(mp.pi*rb*e_))
    worst = max(worst, abs(lhs/rhs-1)); loc = max(loc, abs(e_/s_-1))
    print(f" {mp.nstr(k*step, 4):6s}  {mp.nstr(s_, 6):11s}  {mp.nstr(e_, 6):13s}  {mp.nstr(lhs, 6):10s}  {mp.nstr(rhs, 6):24s}  {mp.nstr(lhs/rhs, 5):7s}  {mp.nstr(e_/s_, 5)}")
ok("T1", worst < mp.mpf("0.04"), f"mirror law across the fold of zeros 9, 10, out to D = {mp.nstr(N*step, 4)} (the whole way up to tau = 0): largest miss {mp.nstr(100*worst, 3)}%")
ok("T2", loc > mp.mpf("0.15"), f"control - the local form (eps = s, the parabola alone) is off by {mp.nstr(100*loc, 3)}% at the far end")
# even readings pass through the fold: centre is smooth, g has slope 2 on both sides
c_series = [dn[2][1], dn[1][1], dn[0][1], up[0][1], up[1][1], up[2][1]]
d2 = max(abs(c_series[i+1]-2*c_series[i]+c_series[i-1]) for i in (1, 2, 4))      # second differences away from and across the fold
jump = abs((up[0][1]-dn[0][1]) - 2*(up[1][1]-up[0][1]))
ok("T3", jump < mp.mpf("2e-3"), f"the centre passes through the fold without a kink: step across the fold {mp.nstr(up[0][1]-dn[0][1], 6)} against twice the step beside it {mp.nstr(2*(up[1][1]-up[0][1]), 6)}")
ok("T4", abs(up[0][0]**2/(2*step)-1) < mp.mpf("0.05") and abs(dn[0][0]**2/(2*step)-1) < mp.mpf("0.05"), f"g = +2D just above and -2D just below: s^2/2D = {mp.nstr(up[0][0]**2/(2*step), 5)}, eps^2/2D = {mp.nstr(dn[0][0]**2/(2*step), 5)}")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
