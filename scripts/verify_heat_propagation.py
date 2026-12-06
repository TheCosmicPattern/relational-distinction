#!/usr/bin/env python3
"""The heat gap law between two rest histories (section 5): the error-propagation identity.

For g_i' + 4 R_i g_i = 2 (i = 1, 2) the difference e = g_1 - g_2 satisfies
    e' + 4 R_1 e = -4 (R_1 - R_2) g_2,
hence, with A_1(t) = 4 int_0^t R_1 and I(t) = int_0^t exp(A_1)(R_1 - R_2) g_2,
    e(t) = exp(-A_1(t)) [ e(0) - 4 I(t) ].
The functions g_1, g_2, A_1, I and J = int_0^t exp(A_1)|g_2| are integrated together as one ODE
system by mpmath's Taylor-series solver, in both heat-time directions, and the identity is compared
at 30 digits; a failing twin (2 in place of 4) must miss.  Then the bound is used as intended: a
computed g_2 and a bound delta on |R_1 - R_2| certify the sign of g_1 wherever the bound is below |g_2|.
Needs mpmath.  A computation at stated precision, not an interval enclosure.
"""
import sys
import mpmath as mp

if not __debug__:
    raise SystemExit("verify_heat_propagation.py: refusing to run under python -O")

mp.mp.dps = 30
FAILS, LINES = [], 0


def check(name, ok, detail=""):
    global LINES
    LINES += 1
    print(("PASS " if ok else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not ok:
        FAILS.append(name)


R1 = lambda s: mp.mpf("0.05") + mp.mpf("0.01") * mp.cos(s)
R2 = lambda s: mp.mpf("0.052") + mp.mpf("0.008") * mp.cos(s) + mp.mpf("0.001") * mp.sin(3 * s)
G10, G20 = mp.mpf(1), mp.mpf("0.97")


def solver(direction):
    """y = (g1, g2, A1, I, J) as functions of u >= 0, heat time t = direction * u."""
    def F(u, y):
        t = direction * u
        g1, g2, A1, I, J = y
        vals = (2 - 4 * R1(t) * g1, 2 - 4 * R2(t) * g2, 4 * R1(t),
                mp.e ** A1 * (R1(t) - R2(t)) * g2, mp.e ** A1 * abs(g2))
        return [direction * v for v in vals]
    return mp.odefun(F, 0, [G10, G20, mp.mpf(0), mp.mpf(0), mp.mpf(0)])


fwd, bwd = solver(1), solver(-1)
worst, twin = mp.mpf(0), mp.mpf(10)
for t in (mp.mpf("0.5"), mp.mpf(1), mp.mpf(2), mp.mpf(-1), mp.mpf(-2)):
    g1, g2, A1, I, _ = (fwd if t > 0 else bwd)(abs(t))
    e = g1 - g2
    worst = max(worst, abs(e - mp.e ** (-A1) * ((G10 - G20) - 4 * I)))
    twin = min(twin, abs(e - mp.e ** (-A1) * ((G10 - G20) - 2 * I)))
check("H1 e(t) = exp(-A_1)[e(0) - 4 int exp(A_1)(R_1 - R_2) g_2] at t = 0.5, 1, 2, -1, -2",
      worst < mp.mpf(10) ** (-20), f"largest difference {mp.nstr(worst, 3)}")
check("H1 twin: with 2 in place of 4 the identity misses at every t", twin > mp.mpf(10) ** (-6),
      f"least miss {mp.nstr(twin, 3)}")

# Backward heat time: with delta >= sup |R_1 - R_2| on [t, 0],
# |g_1(t) - g_2(t)| <= exp(-A_1(t)) (|e(0)| + 4 delta |J(t)|).
sup = max(abs(R1(s) - R2(s)) for s in [mp.mpf(-k) / 200 for k in range(0, 601)])
delta = mp.mpf("0.0036")
ok_bound, rows = True, []
for t in (mp.mpf(-1), mp.mpf(-2), mp.mpf(-3)):
    g1, g2, A1, I, J = bwd(abs(t))
    bound = mp.e ** (-A1) * (abs(G10 - G20) + 4 * delta * abs(J))
    ok_bound = ok_bound and abs(g1 - g2) <= bound
    rows.append((t, g1, g2, bound))
check(f"H2 the bound holds at t = -1, -2, -3 with delta = {delta} >= sup|R_1 - R_2| = {mp.nstr(sup, 4)}",
      sup <= delta and ok_bound)
t, g1, g2, bound = rows[0]
check("H2 where the bound is below |g_2|, g_1 has the sign of g_2: a certified sign from a computed one",
      bound < abs(g2) and (g1 > 0) == (g2 > 0),
      f"t = -1: |g_2| = {mp.nstr(abs(g2), 5)}, bound = {mp.nstr(bound, 5)}")
# Failing twin for H2: matching initial value e(0) = 0 with delta_bad = 0 omits the rest-difference term 4 delta |J|
# and violates the bound at t = -1, -2, -3 since e_same(t) = -4 exp(-A1(t)) I(t) != 0.
g1_s, g2_s, A1_s, I_s, J_s = bwd(mp.mpf(2))
e_same = abs(-4 * mp.e ** (-A1_s) * I_s)
bound_bad = mp.e ** (-A1_s) * (4 * mp.mpf("0.0002") * abs(J_s))
check("H2 twin: underestimating delta (< sup|R_1 - R_2|) breaks the error bound at e(0) = 0",
      e_same > bound_bad,
      f"t = -2: |e_same| = {mp.nstr(e_same, 4)} > bound(delta=0.0002) = {mp.nstr(bound_bad, 4)}")

print(f"\n{LINES - len(FAILS)}/{LINES} checks passed")
if FAILS:
    print("FAILED: " + ", ".join(FAILS))
    sys.exit(1)
print("ALL CHECKS PASSED")
