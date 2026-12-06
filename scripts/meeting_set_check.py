"""The meeting set: common zeros of F and dF/dx in the plane of height x and heat time tau.  This file re-checks the stored
points with its own quadrature (tanh-sinh, 150 digits); heat_plane_generate.py regenerates them from tau = 0 by following each
two zeros to their fold (trapezoid rule) -- two rules, two searches, one set of points.
The zero set of F in that plane is a family of curves; a meeting of two zeros is a point where a curve turns.
Newton in two unknowns (x, tau) on (F, F_x) with F_tau = -F_xx; at a solution the Jacobian has determinant F_xx^2.
Controls: the four meetings followed one two at a time must be among the points found."""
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

import json, sys
def jets(tau, x):
    f0 = f1 = f2 = f3 = mp.mpf(0)
    for u, a in ALL:
        w = a*mp.e**(tau*u*u); c = mp.cos(x*u); s_ = mp.sin(x*u)
        f0 += w*c; f1 -= w*u*s_; f2 -= w*u*u*c; f3 += w*u**3*s_
    return 2*f0, 2*f1, 2*f2, 2*f3
def solve(x, tau):
    for _ in range(40):
        f0, f1, f2, f3 = jets(tau, x)
        # unknown step (dx, dt): f0 + f1 dx - f2 dt = 0 ; f1 + f2 dx - f3 dt = 0
        det = -f1*f3 + f2*f2
        if det == 0: return None
        dx = (f0*f3 - f2*f1)/det
        dt = (f0*f2 - f1*f1)/det * (1)
        # solve [[f1, -f2],[f2, -f3]] [dx, dt]^T = [-f0, -f1]^T
        D = f1*(-f3) - (-f2)*f2
        dx = ((-f0)*(-f3) - (-f2)*(-f1))/D
        dt = (f1*(-f1) - f2*(-f0))/D
        sc = min(1, mp.mpf(3)/max(abs(dx), abs(dt), mp.mpf("1e-99")))
        x += sc*dx; tau += sc*dt
        if not (16 < x < 126 and -80 < tau < 2): return None
        if max(abs(dx), abs(dt)) < mp.mpf(10)**-30: return (x, tau)
    return None

pts = json.load(open(_os.path.join(_HERE, 'meeting_set.json')))
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(c)
worst = 0
for g, t in pts:
    f0, f1, f2, f3 = jets(mp.mpf(t), 2*mp.mpf(g))
    worst = max(worst, abs(f0/f2), abs(f1/f2))
ok("C1", worst < mp.mpf(10)**-10, f"at each of the {len(pts)} points F and F_x vanish (largest |F/F_xx|, |F_x/F_xx| = {mp.nstr(worst, 3)})")
KNOWN = ["-1.285257", "-1.877901", "-3.954779", "-4.033813"]     # heat times from an earlier one-two-at-a-time run (interpolated to 1e-5); heat_plane_generate.py B2 now gives all five to 1e-13
ok("C2", all(any(abs(mp.mpf(t)-mp.mpf(k)) < mp.mpf("5e-5") for g, t in pts) for k in KNOWN), "the four meetings followed one two at a time are in the set, heat times within 5e-5")
ok("C3", all(mp.mpf(t) < 0 for g, t in pts), "every point has tau < 0")
# a point that is not a meeting must fail C1: the midpoint of zeros 1,2 at tau = 0
f0, f1, f2, f3 = jets(mp.mpf(0), mp.mpf("35.156765"))
ok("C4", max(abs(f0/f2), abs(f1/f2)) > mp.mpf("0.1"), "control - a point that is not a meeting fails C1")
for g, t in pts: print(f"   tau* = {float(t):10.5f}   gamma* = {float(g):9.4f}")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
