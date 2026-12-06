#!/usr/bin/env python3
"""Theorem 4, the two-parameter family of test polynomials and shifted [b, a_r] Chebyshev upgrade (section 5.1), checked at 50 digits.

P_{K,r,l,M}(X) = X^l * T_M(2X/a_r - 1) * prod_{i<=K+r} (X - X_i),   a_r = max(X_{K+r+1}, X_1/k_+^2) < Y_- = X_1/m^2,

with k_+ = m(m+1).  Its quadratic form on the tile tower is negative once

  2 Y^{1+2l} prod_{i<=K+r}(Y - X_i)^2 T_M(2Y/a_r - 1)^2
      >  sum_{j>K+r} 2 X_j^{1+2l} prod_{i<=K+r}(X_j - X_i)^2                       (k = 1, j <= 100)
       + (sum_{j>100} 2X_j) X_100^{2l} prod_{i<=K+r} X_i^2                          (k = 1, j > 100)
       + (sum_j 2X_j) X_1^{2l} prod_{i<=K+r} max(X_i, X_1/k_+^2)^2 / ((1+4l)(k_+-1)^{1+4l})   (k >= k_+)

(on the native positive carrier, as in Theorem 4).  The degree bound is N_jump <= K + r + l + M_* + 1.
The baseline r = l = 0 is Theorem 4 as first stated and must return 10, 29, 39, 63, 77, 99 for m_min = 2..7 (the twin: verify_all.py B12).
The secondary bound uses max(X_i, x) because (X_i - x)^2 <= X_i^2 fails once x > 2 X_i (at these rows the secondary
term is too small for the difference to move a degree; naive_secondary=True reproduces the invalid form for
comparison).  Twins: one order fewer is not certified at any row; with the k = 1 tail dropped the inequality would
certify K + 1, below the observed order.  sum_j 1/gamma_j^2 is read from (log xi)''(1/2) on the positive carrier.  A computation at stated precision with the margin printed, not an interval enclosure.  Needs mpmath.
"""
import sys
try:
    import mpmath as mp
except ImportError:
    print("SKIP: mpmath not installed")
    sys.exit(0 if "--strict" not in sys.argv else 1)
if not __debug__:
    raise SystemExit("refusing to run under python -O; the checks are assert statements")

mp.mp.dps = 50
NZ = 100
gam = [mp.im(mp.zetazero(j)) for j in range(1, NZ + 1)]
X = [4 * mp.pi ** 2 / (g * g) for g in gam]
s_known = mp.fsum(1 / (g * g) for g in gam)
log_xi = lambda s: mp.log(mp.mpf("0.5") * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s))
S = mp.diff(log_xi, mp.mpf("0.5"), 2) / 2
assert S > s_known
TOT, REM = 8 * mp.pi ** 2 * S, 8 * mp.pi ** 2 * (S - s_known)


def certify(m, r, l, naive_secondary=False):
    kp = m * (m + 1)
    Y = X[0] / m ** 2
    K = sum(1 for g in gam if g < m * gam[0])
    n = K + r
    xs = X[0] / kp ** 2
    a = max(X[n], xs)
    assert a < Y
    lhs = 2 * Y ** (1 + 2 * l) * mp.fprod((Y - X[i]) ** 2 for i in range(n))
    c1 = mp.fsum(2 * X[j] ** (1 + 2 * l) * mp.fprod((X[j] - X[i]) ** 2 for i in range(n)) for j in range(n, NZ))
    p0 = mp.fprod(X[i] ** 2 for i in range(n))
    crem = REM * X[NZ - 1] ** (2 * l) * p0
    ps = p0 if naive_secondary else mp.fprod(max(X[i], xs) ** 2 for i in range(n))
    csec = TOT * X[0] ** (2 * l) * ps / ((1 + 4 * l) * mp.mpf(kp - 1) ** (1 + 4 * l))
    C = c1 + crem + csec
    u = 2 * Y / a - 1
    M = 0
    while lhs * mp.chebyt(M, u) ** 2 <= C:
        M += 1
    margin = lhs * mp.chebyt(M, u) ** 2 / C
    return K, n + l + M + 1, M, margin


ok = []
def check(tag, cond, msg):
    print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}")
    ok.append(bool(cond))

# baseline r = l = 0: Theorem 4 as first stated
base = {2: 10, 3: 29, 4: 39, 5: 63, 6: 77, 7: 99}
got = {m: certify(m, 0, 0)[1] for m in base}
check("T4-base", got == base, f"r=l=0 returns {got} (the 2,3,4,5,7 entries are verify_all.py B12's)")

# the family: (m, r, l) -> bound, with the observed first failure (col 0)
ROWS = [(2, 0, 1, 9, 7), (3, 1, 1, 19, 16), (4, 2, 2, 31, 26), (5, 1, 6, 39, 34),
        (6, 3, 8, 54, 47), (7, 4, 11, 66, 56), (11, 1, 49, 134, 92)]
for m, r, l, want, obs in ROWS:
    K, N, M, margin = certify(m, r, l)
    good = N == want and obs <= N and margin > 1
    check(f"T4-m{m}", good, f"m_min={m}: K={K}, r={r}, l={l}, M*={M}, N_jump <= {N} (observed {obs}); "
          f"margin {mp.nstr(margin, 4)}; baseline {base.get(m, 306 if m == 11 else '-')}")

# twins: (a) one order fewer is NOT certified at any row (M* is tight for its (r, l));
#        (b) dropping the k = 1 tail j > K + r would certify a smaller, unproved degree.
def margin_at(m, r, l, M):
    kp = m * (m + 1); Y = X[0] / m ** 2; n = sum(1 for g in gam if g < m * gam[0]) + r
    a = max(X[n], X[0] / kp ** 2)
    K_, N_, M_, mg = certify(m, r, l)
    return mg * (mp.chebyt(M, 2 * Y / a - 1) / mp.chebyt(M_, 2 * Y / a - 1)) ** 2
below = [margin_at(m, r, l, certify(m, r, l)[2] - 1) for m, r, l, *_ in ROWS]
check("T4-twin-a", all(b <= 1 for b in below), "one order fewer fails the inequality at every row (margins "
      + ", ".join(mp.nstr(b, 3) for b in below) + ")")
def no_tail(m):
    Y = X[0] / m ** 2; K = sum(1 for g in gam if g < m * gam[0]); a = X[K]
    lhs = 2 * Y * mp.fprod((Y - X[i]) ** 2 for i in range(K)); M = 0
    while lhs * mp.chebyt(M, 2 * Y / a - 1) ** 2 <= 0: M += 1
    return K + M + 1
check("T4-twin-b", no_tail(7) < 56, f"without the k=1 tail the bound at m=7 would read {no_tail(7)} < observed 56: the tail term is load-bearing")

# shifted-interval [b, a_r] Chebyshev upgrade: exact quadratic cap on [0, b]
# (l^2 - M^2)x^2 - l^2(a+b)x + l^2 a b = 0 bounds x^l |T_M((2x-a-b)/(a-b))| rigorously on [0, b].
def _max_on_0_b(l, M, a, b):
    if l == 0:
        return abs(mp.chebyt(M, -(a + b) / (a - b)))
    A = mp.mpf(l * l - M * M)
    B = -mp.mpf(l * l) * (a + b)
    C = mp.mpf(l * l) * a * b
    if A == 0:
        xs = -C / B
        cands = [xs] if 0 < xs < b else []
    else:
        disc = B * B - 4 * A * C
        if disc <= 0:
            cands = []
        else:
            r1 = (-B - mp.sqrt(disc)) / (2 * A)
            r2 = (-B + mp.sqrt(disc)) / (2 * A)
            cands = [r for r in (r1, r2) if 0 < r < b]
    best = b ** l
    for xs in cands:
        u_xs = (2 * xs - a - b) / (a - b)
        val = xs ** l * mp.exp(M * mp.acosh(-u_xs))
        if val > best:
            best = val
    return best


def certify_shifted(m, r, l, M, b_frac):
    kp = m * (m + 1)
    Y = X[0] / m ** 2
    K = sum(1 for g in gam if g < m * gam[0])
    n = K + r
    xs = X[0] / kp ** 2
    a = max(X[n], xs)
    b = a * mp.mpf(str(b_frac))
    assert 0 < b < a < Y
    uY = (2 * Y - (a + b)) / (a - b)
    lhs = 2 * Y ** (1 + 2 * l) * mp.fprod((Y - X[i]) ** 2 for i in range(n)) * mp.chebyt(M, uY) ** 2
    c1 = mp.fsum(2 * X[j] ** (1 + 2 * l) * mp.chebyt(M, (2 * X[j] - (a + b)) / (a - b)) ** 2
                 * mp.fprod((X[j] - X[i]) ** 2 for i in range(n)) for j in range(n, NZ))
    p0 = mp.fprod(X[i] ** 2 for i in range(n))
    cap0b = _max_on_0_b(l, M, a, b)
    crem = REM * max(X[NZ - 1] ** l, cap0b) ** 2 * p0
    ps = mp.fprod(max(X[i], xs) ** 2 for i in range(n))
    csec = TOT * max(xs ** l, cap0b) ** 2 * ps / mp.mpf(kp - 1)
    return K, n + l + M + 1, lhs / (c1 + crem + csec)


SHIFTED_ROWS = [
    (2, 0, 1, 3, "0.05", 8, 7),
    (3, 1, 2, 7, "0.05", 18, 16),
    (4, 2, 3, 12, "0.05", 30, 26),
    (5, 1, 6, 13, "0.1", 38, 34),
    (6, 2, 8, 19, "0.1", 53, 47),
    (7, 4, 12, 18, "0.15", 64, 56),
    (11, 1, 51, 20, "0.4", 128, 92),
]
s_ok = True
s_summary = []
for m, r, l, M, bf, want, obs in SHIFTED_ROWS:
    K, N, mg = certify_shifted(m, r, l, M, bf)
    s_ok = s_ok and (N == want and obs <= N and mg > 1)
    s_summary.append(f"{m}:{N}")
check("T4-shifted", s_ok, "shifted [b, a_r] Chebyshev tightens bounds to " + ", ".join(s_summary) + " (50 dps)")
# Failing twin for shifted [b, a_r]: one degree fewer (M - 1) fails at m_min = 11
_, _, mg_shift_below = certify_shifted(11, 1, 51, 19, "0.4")
check("T4-shifted-twin", mg_shift_below <= 1,
      f"shifted [b, a_r] twin at m_min=11 with M-1=19 fails inequality (margin {mp.nstr(mg_shift_below, 4)} <= 1)")

print(f"\n{sum(ok)} of {len(ok)} checks pass.")
sys.exit(0 if all(ok) else 1)
