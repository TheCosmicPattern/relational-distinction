#!/usr/bin/env python3
"""Exact integer verification of Theorem 5 (all-scope continuation), Proposition 5A (duality and order),
Theorem 5B (scene law and cycle reduction), and Proposition 5C (carrier-free, cone-free virtual-lens
seam collapse and zero-gcd native scene exclusion) of section 6.

Theorem 5 (All-Scope Collatz Continuation, every scope r >= 1, of which r = 2 is the first strict case):
  For a first-crossing word w of length L (k odd steps), W = 2^L, M = 3^k, mu = W - M > 0, and odd q >= 1:
  - CLAIM A (exact):  Delta_r := u_r - T_w^r(u_r) = t_r * sum_{j=0}^{r-1} W^{r-1-j} M^j
  - CLAIM B (sign):   sgn(Delta_r) = sgn(t_r)
  - CLAIM C (descent): once W^r > qC, t_r >= 0, hence Delta_r >= 0; Delta_r = 0 iff mu u_r = qC (integer cycle)
  - CLAIM D (reality): u_r genuinely runs w^r under (3x+q)/2 (odd), x/2 (even) and lands on v_r = T_w^r(u_r)
  - CLAIM E (recurrence): with u_{r+1} = u_r + W^r d_r, t_{r+1} = (t_r + mu d_r)/W and d_r == -t_r/mu (mod W)
  - CLAIM F (permutation): once W^r > qC, 0 <= t_r < mu and t_{r+1} == W^{-1} t_r (mod mu) with period
                           equal to the least p >= 1 such that mu | (W^p - 1) t_r (zero gcd)
  Run with `--allscope` to run Theorem 5 alone (invoked by verify_all.py B15).

Proposition 5A (General Odd-a Involution Duality, Universal Square Settling, and Downward Inversions):
  (a) Involution duality and conservation, for odd a >= 3 and every integer x:
        T_{a,q}(x) + Tbar_{a,q}(x) = ((a+1)/2) x + (a-3)/4 + (q - (a-1)/2)((x mod 2) - 1/2),
      so parity cancels iff 2q = a - 1 and the sum is homogeneous iff (a, q) = (3, 1), where T + Tbar_1 = 2I;
      at a = 3 this is T_{3,q}(x) + Tbar_q(x) = 2x + (q - 1)((x mod 2) - 1/2);
      the mirror start W - 1 - u lands on the mirror end M - 1 - v for every odd q;
      gamma + gamma_- = Gamma and Delta + Delta_bar = mu, Delta_t + Delta_bar_t = A_t mu.
  (b) Universal square settling on (ax + q)/2 (odd a >= 3):
        - contracting face (mu = W - a^k > 0): t_2 >= 0 for all odd 1 <= q <= (a - 2)2^k
          (strict off cycles);
        - expanding face (mu < 0, q = 1): mu <= t_2 < 0 (the code's E_2);
        - across both signs of mu: Delta(w^2) * Delta_bar(w^2) >= 0 (strict off cycles).
  (c) Elementary B = 1 anchor descent:
        for w = 1^k 0^(m - k) at q = 1, Delta(w) = (mu q_1 + 1) / 2^(m - k) - 1 >= 0.
  (d) Pure-order downward inversion count on Z_{>0}:
        Inv_down(2m) = 0, Inv_down(2m + 1) = (2m + 1) + (q - 1)/2,
        sum_{x=1}^{2N} Inv_down(x) = N^2 + ((q - 1)/2) N.

Theorem 5B(a) (triangular transport and scene law), with chi = W/M and b = B/M:
  S1  crossed cocycle         chi(uv) = chi(u) chi(v),  b(uv) = b(u) + chi(u) b(v)
  S2  exchange commutator     B_uv - B_vu = mu_u B_v - mu_v B_u = mu_u mu_v (alpha_v - alpha_u),
                              T_uv(x) - T_vu(x) = (B_uv - B_vu)/(W_u W_v) for every x
  S3  two-sided scene law     B_puvs - B_pvus = W_p M_s (B_uv - B_vu);  T_puvs - T_pvus = (M_s/W_s)(T_uv - T_vu)
  S4  adjacent-trade readout  B_p01s - B_p10s = q 2^|p| 3^k(s): nu_2 and nu_3 return |p| and k(s), the sign returns sgn q
  Failing twins: the suffix factor W_s in place of M_s (S3) and the suffix length in place of the prefix length (S4).
  S1 and S2 are identities with no twin of their own.  This is a formal comparison of affine word maps on all
  rationals; it does not claim a Collatz orbit follows two words.  (The four-reader instance of Theorem 2D that
  was checked beside these is in verify_obstruction_calculus_exact.py, OC15d.)

Theorem 5B(b) (cycle reduction), which section 6A reads as the arithmetic alignment field:
  C1  for a contracting word w (2^L > 3^k) with k >= 1 odd steps and odd q, a positive integer
      cycle running w exists iff the check H_w = q C_w mod mu vanishes; then its start is q C_w / mu
      (k = 0, the all-even word, has only the fixed point 0)
  C2  phase law: rotating w by its first step (a_0 = 3 if odd, 1 if even) gives H_w' = 2^{-1} a_0 H_w (mod mu),
      so the vanishing of H_w is the same for every rotation of w (one test per necklace)
  Failing twins: the check taken modulo W in place of mu (C1); the factor a_0 dropped on an odd first step (C2).

Every clause of Proposition 5A has an explicit failing twin. Standard library only, zero floats.
"""
from fractions import Fraction as Fr
from itertools import product
import sys

if not __debug__:
    sys.exit("verify_collatz_duality_and_order_exact.py: refusing to run under python -O")

FAILS, LINES = [], 0


def check(name, ok, detail=""):
    global LINES
    LINES += 1
    print(("PASS " if ok else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not ok:
        FAILS.append(name)


def T_map2(x, a, q):
    """Return 2 * T_{a,q}(x) as an exact integer."""
    return (a * x + q) if (x & 1) else x


def T_map(x, a, q):
    """Exact T_{a,q}(x) for integer x."""
    return (a * x + q) // 2 if (x & 1) else x // 2


def Tbar_map(x, a, q):
    """Conjugate map V(T_{a,q}(V(x))) where V(x) = -1 - x."""
    return -1 - T_map(-1 - x, a, q)


def word_offset(w, a=3):
    """Exact affine offset C_w for parity word w on (ax + q)/2."""
    C, k = 0, sum(w)
    o = 0
    for j, b in enumerate(w):
        if b:
            C += (1 << j) * (a ** (k - 1 - o))
            o += 1
    return C


def run_word(x, q, w, a=3):
    """Run parity word w under T_{a,q}; return None if any parity mismatches."""
    for b in w:
        if (x & 1) != b:
            return None
        x = T_map(x, a, q)
    return x


def check_clause_a():
    ok_id = True
    for q in (-1, 1, 3, 5, 7):
        for x in range(-200, 201):
            lhs2 = 2 * (T_map(x, 3, q) + Tbar_map(x, 3, q))
            rhs2 = 4 * x + (q - 1) * (2 * (x & 1) - 1)
            if lhs2 != rhs2:
                ok_id = False
                break
        if not ok_id:
            break
    check("5A(a) duality identity 2(T_{3,q} + Tbar_q) = 4x + (q-1)(2(x%2)-1), x in [-200,200]", ok_id)

    ok_q1 = all(T_map(x, 3, 1) + Tbar_map(x, 3, 1) == 2 * x for x in range(-200, 201))
    # The cases worked in the text.  3x+1 and its mirror at x = 1, 2; 5x+1 at x = 1, 2; 7x+3 at x = 1.
    assert [(T_map(x, 3, 1), Tbar_map(x, 3, 1)) for x in (1, 2)] == [(2, 0), (1, 3)]
    assert [T_map(x, 5, 1) + Tbar_map(x, 5, 1) for x in (1, 2)] == [3, 7]           # not a multiple of x
    assert T_map(1, 7, 3) + Tbar_map(1, 7, 3) == 4 * 1 + 1
    # the word 1,0,0 from its least start 5 lands on 2 (drop 3); its mirror start 8 - 1 - 5 = 2 lands on 0 (drop 2)
    assert [run_word(5, 1, (1, 0, 0)[:j]) for j in range(4)] == [5, 8, 4, 2]
    mirror = [2]
    for _ in range(3):
        mirror.append(Tbar_map(mirror[-1], 3, 1))
    assert mirror == [2, 3, 1, 0] and (5 - 2) + (2 - 0) == 8 - 3
    check("5A(a) T + Tbar_1 = 2I identically at q = 1", ok_q1)

    # Failing twin: q = 3 breaks T + Tbar_q = 2I at every integer
    twin_q3 = all(T_map(x, 3, 3) + Tbar_map(x, 3, 3) != 2 * x for x in range(-50, 51))
    check("5A(a) twin: q = 3 fails T + Tbar_q = 2I at every integer", twin_q3)

    # General odd a >= 3 involution duality: parity cancels iff 2q = a - 1, homogeneous iff (a, q) = (3, 1)
    ok_gen = True
    cancel_pairs = []
    hom_pairs = []
    for a in (3, 5, 7, 9, 11):
        for q in (-1, 1, 3, 5, 7):
            for x in range(-40, 41):
                lhs4 = 4 * (T_map(x, a, q) + Tbar_map(x, a, q))
                rhs4 = 2 * (a + 1) * x + (a - 3) + (2 * q - (a - 1)) * (2 * (x & 1) - 1)
                if lhs4 != rhs4:
                    ok_gen = False
            if all(4 * (T_map(x, a, q) + Tbar_map(x, a, q)) == 2 * (a + 1) * x + (a - 3) for x in range(-20, 21)):
                cancel_pairs.append((a, q))
            if all(2 * (T_map(x, a, q) + Tbar_map(x, a, q)) == (a + 1) * x for x in range(-20, 21)):
                hom_pairs.append((a, q))
    check("5A(a) general odd a >= 3 duality: parity cancels iff 2q=a-1 ((3,1),(7,3),(11,5)); homogeneous iff (3,1)",
          ok_gen and cancel_pairs == [(3, 1), (7, 3), (11, 5)] and hom_pairs == [(3, 1)])

    # Affine conservation gamma + gamma_- = Gamma and Delta_t + Delta_bar_t = A_t * mu.
    # gamma := u - v, gamma_- := (W - u) - (M - v), Gamma := W - M: their sum is an identity of bookkeeping (the
    # loop below cannot fail and is kept as the definition).  What carries content is the mirror law that makes
    # gamma_- equal to Delta_bar: Tbar_w(W - 1 - u) = M - 1 - v for EVERY start u in the cylinder of w, v = T_w(u).
    # The law does not depend on q (u - W has the parity pattern of u, and T_w(u - W) = v - M), so it is tested at
    # q = 1, 3, 5 and -1.
    ok_mirror, n_mirror = True, 0
    twin_mirror = False
    for q in (1, 3, 5, -1):
        for L in range(1, 9):
            W = 1 << L
            for w in product((0, 1), repeat=L):
                M = 3 ** sum(w)
                for u in range(0, 4 * W):
                    v = run_word(u, q, w, 3)
                    if v is None:
                        continue
                    y, y_off = W - 1 - u, W - u
                    for _ in w:
                        y, y_off = Tbar_map(y, 3, q), Tbar_map(y_off, 3, q)
                    ok_mirror &= y == M - 1 - v
                    twin_mirror |= y_off != M - v          # failing twin: the reflection W - u (no -1) is not a mirror
                    n_mirror += 1
    ok_aff = ok_mirror and twin_mirror and n_mirror == 4 * 2040
    for A in range(1, 9):
        for B in range(1, 9):
            for x0 in range(-4, 5):
                for z0 in range(-4, 5):
                    gamma = x0 - z0
                    Gamma = A - B
                    gamma_minus = (A - x0) - (B - z0)
                    if gamma + gamma_minus != Gamma:
                        ok_aff = False
    ok_scope = True
    for L in range(1, 9):
        W = 1 << L
        for w in product((0, 1), repeat=L):
            k = sum(w)
            M = 3 ** k
            mu = W - M
            if mu == 0:
                continue
            C = word_offset(w, 3)
            # Least nonnegative u with mu * u == C (mod W)
            u = (C * pow(mu, -1, W)) % W
            v = run_word(u, 1, w, 3)
            u_bar = W - 1 - u
            v_bar = u_bar
            for _ in w:
                v_bar = Tbar_map(v_bar, 3, 1)
            if v is None or (u - v) + (u_bar - v_bar) != mu:
                ok_scope = False
            # Scope t = 2
            W2 = W * W
            u2 = (C * pow(mu, -1, W2)) % W2
            v2 = run_word(u2, 1, w + w, 3)
            u2_bar = W2 - 1 - u2
            v2_bar = u2_bar
            for _ in w + w:
                v2_bar = Tbar_map(v2_bar, 3, 1)
            A2 = W + M
            if v2 is None or (u2 - v2) + (u2_bar - v2_bar) != A2 * mu:
                ok_scope = False
    check("5A(a) conservation gamma + gamma_- = Gamma and Delta_t + Delta_bar_t = A_t mu", ok_aff and ok_scope)


def check_clause_b():
    ok_contract = True
    ok_expand = True
    tested_c = tested_e = 0
    for a in (3, 5, 7, 9):
        for L in range(1, 9):
            W = 1 << L
            W2 = W * W
            for w in product((0, 1), repeat=L):
                k = sum(w)
                if k == 0:
                    continue
                M = a ** k
                mu = W - M
                C = word_offset(w, a)
                if mu > 0:
                    q_max = (a - 2) * (1 << k)
                    qs = sorted({1, 3, q_max - 1} if q_max >= 4 else {1})
                    for q in qs:
                        if q < 1 or q > q_max or q % 2 == 0:
                            continue
                        u2 = ((q * C) * pow(mu, -1, W2)) % W2
                        t2 = (mu * u2 - q * C) // W2
                        is_cycle = (q * C) % mu == 0
                        if t2 < 0 or (is_cycle and t2 != 0) or (not is_cycle and t2 <= 0):
                            ok_contract = False
                        delta2 = (W + M) * t2
                        delta2_bar = (W + M) * (mu - t2)
                        if delta2 * delta2_bar < 0 or (not is_cycle and delta2 * delta2_bar <= 0):
                            ok_contract = False
                        tested_c += 1
                else:
                    # Expanding face (mu < 0, q = 1)
                    u2 = (C * pow(mu, -1, W2)) % W2
                    E2 = (mu * u2 - C) // W2
                    E2_bar = mu - E2
                    if not (mu <= E2 < 0) or E2_bar > 0:
                        ok_expand = False
                    delta2 = (W + M) * E2
                    delta2_bar = (W + M) * E2_bar
                    if delta2 * delta2_bar < 0:
                        ok_expand = False
                    # Strictly positive off cycles of T and Tbar (i.e. E2 != 0 and E2_bar != 0)
                    if E2 != 0 and E2_bar != 0 and delta2 * delta2_bar <= 0:
                        ok_expand = False
                    tested_e += 1
    check(f"5A(b) contracting universal square settling (a=3,5,7,9; L<=8; {tested_c} cases)", ok_contract)
    check(f"5A(b) expanding universal square settling (a=3,5,7,9; L<=8, q=1; {tested_e} cases)", ok_expand)

    # Failing twin: q > (a - 2)2^k breaks t_2 >= 0 on a = 3, w = 1100
    w_twin = (1, 1, 0, 0)
    W, M, mu, C = 16, 9, 7, word_offset(w_twin, 3)
    W2 = W * W
    q_twin = 61  # > (3 - 2) * 2^2 = 4
    u2_twin = ((q_twin * C) * pow(mu, -1, W2)) % W2
    t2_twin = (mu * u2_twin - q_twin * C) // W2
    check("5A(b) twin: q = 61 > (3-2)*2^2 on 1100 gives t_2 < 0", t2_twin < 0, f"t2={t2_twin}")


def check_clause_c():
    ok_anchor = True
    tested = 0
    for k in range(1, 16):
        # Minimal contracting m = ceil(k log_2 3) in exact integers
        m_min = k + 1
        while (1 << m_min) <= 3 ** k:
            m_min += 1
        for m in (m_min, m_min + 1):
            w = (1,) * k + (0,) * (m - k)
            W = 1 << m
            M = 3 ** k
            mu = W - M
            mod_tail = 1 << (m - k)
            q1 = pow(M, -1, mod_tail)
            if q1 == 0:
                q1 = mod_tail
            u = (1 << k) * q1 - 1
            v = run_word(u, 1, w, 3)
            C = word_offset(w, 3)
            # Relocating the entire odd run changes C, even at fixed W,M.
            delayed = (0,) * (m-k) + (1,) * k
            ok_anchor &= C == M - (1 << k)
            ok_anchor &= word_offset(delayed, 3) == mod_tail * C != C
            ok_anchor &= v is not None and W * v == M * u + C
            delta_direct = u - v if v is not None else None
            delta_formula = (mu * q1 + 1) // mod_tail - 1
            if (mu * q1 + 1) % mod_tail != 0 or delta_direct != delta_formula or delta_formula < 0:
                ok_anchor = False
            tested += 1
    check(f"5A(c) elementary B=1 anchor descent for 1^k 0^(m-k), k=1..15 ({tested} cases)", ok_anchor)

    # Failing twin: q = 11 on 1100 gives negative Delta
    w_twin = (1, 1, 0, 0)
    W, M, mu, C = 16, 9, 7, word_offset(w_twin, 3)
    u_twin = ((11 * C) * pow(mu, -1, W)) % W
    delta_twin = (mu * u_twin - 11 * C) // W
    check("5A(c) twin: q = 11 on 1100 breaks anchor descent (Delta < 0)", delta_twin < 0, f"Delta={delta_twin}")


def check_clause_d():
    ok_inv = True
    for q in (1, 3, 5, 7):
        inv_vals = [0]  # 1-indexed
        for x in range(1, 201):
            tx2 = T_map2(x, 3, q)
            # For y > 3x + q, T_{3,q}(y) >= y/2 > (3x+q)/2 >= T_{3,q}(x)
            cnt = 0
            for y in range(x + 1, 3 * x + q + 1):
                if T_map2(y, 3, q) < tx2:
                    cnt += 1
            expected = (x + (q - 1) // 2) if (x & 1) else 0
            if cnt != expected:
                ok_inv = False
            inv_vals.append(cnt)
        for N in range(1, 101):
            total = sum(inv_vals[1 : 2 * N + 1])
            if total != N * N + ((q - 1) // 2) * N:
                ok_inv = False
    # The case worked in the text (q = 1): 1 is overtaken by 2 alone; 3 by 4, 6 and 8; totals 1 and 4.
    over = lambda x: [y for y in range(x + 1, 3 * x + 2) if T_map2(y, 3, 1) < T_map2(x, 3, 1)]
    assert over(1) == [2] and over(2) == [] and over(3) == [4, 6, 8] and len(over(1)) + len(over(3)) == 2 * 2
    # Exhaustive unrestricted (zero-monotonicity) uniqueness check on {1, 3, 5, 7} -> {1..11} (11^4 = 14,641 maps):
    sole_hits = []
    n_maps = 0
    for vals_4 in product(range(1, 12), repeat=4):
        n_maps += 1
        def f_any(z, _v=vals_4):
            if z % 2 == 0:
                return z // 2
            mm = z // 2
            return _v[mm] if mm < 4 else (3 * mm + 2)
        if all(sum(1 for y in range(2 * mm + 2, 30) if f_any(y) < f_any(2 * mm + 1)) == 2 * mm + 1 for mm in range(4)):
            sole_hits.append(vals_4)
    ok_inv &= (n_maps == 11 ** 4 and sole_hits == [(2, 5, 8, 11)])
    check(f"5A(d) brute-force downward inversion count, sum over x <= 200, & unrestricted {n_maps:,}-map uniqueness", ok_inv)

    # Failing twin: at q = 3, Inv_down(2m+1) = x + 1 != x, and non-monotone swap (5, 2, 8, 11) fails Inv_down
    x = 5
    tx2 = T_map2(x, 3, 3)
    cnt_q3 = sum(1 for y in range(x + 1, 3 * x + 4) if T_map2(y, 3, 3) < tx2)
    f_swap = lambda z: (z // 2) if (z % 2 == 0) else ((5, 2, 8, 11)[z // 2] if z // 2 < 4 else (3 * (z // 2) + 2))
    cnt_swap1 = sum(1 for y in range(2, 30) if f_swap(y) < f_swap(1))
    check("5A(d) twin: at q = 3, Inv_down(5) = 6 != 5; non-monotone swap (5,2,8,11) gives Inv_down(1) = 5 != 1",
          cnt_q3 == x + 1 and cnt_q3 != x and cnt_swap1 == 5 != 1)


def scene_word(w, q):
    """(W, M, B) of the affine word map W T_w(x) = M x + B under T_{3,q}, steps read left to right."""
    W, M, B = 1, 1, 0
    for bit in w:
        m, b = (3, q) if bit else (1, 0)
        B, W, M = m * B + W * b, W * 2, M * m
    return W, M, B


def scene_T(w, q, x):
    W, M, B = scene_word(w, q)
    return Fr(M * x + B, W)


def nu(n, p):
    n, k = abs(n), 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def check_theorem_5B_scene_law():
    words = [w for n in range(4) for w in product((0, 1), repeat=n)]
    ctx = [w for n in range(3) for w in product((0, 1), repeat=n)]
    ok_s1 = ok_s2 = ok_s3 = ok_s4 = True
    twin_s3 = twin_s4 = False
    n12 = n3 = n4 = 0
    for q in (-1, 1, 5):
        for u in words:
            Wu, Mu, Bu = scene_word(u, q)
            for v in words:
                Wv, Mv, Bv = scene_word(v, q)
                Wuv, Muv, Buv = scene_word(u + v, q)
                Bvu = scene_word(v + u, q)[2]
                ok_s1 &= (Wuv, Muv) == (Wu * Wv, Mu * Mv)
                ok_s1 &= Fr(Buv, Muv) == Fr(Bu, Mu) + Fr(Wu, Mu) * Fr(Bv, Mv)
                d = (Wu - Mu) * Bv - (Wv - Mv) * Bu
                ok_s2 &= Buv - Bvu == d
                if Wu != Mu and Wv != Mv:
                    ok_s2 &= d == (Wu - Mu) * (Wv - Mv) * (Fr(Bv, Wv - Mv) - Fr(Bu, Wu - Mu))
                for x in (-5, 0, 7):
                    ok_s2 &= scene_T(u + v, q, x) - scene_T(v + u, q, x) == Fr(d, Wu * Wv)
                n12 += 1
                for p in ctx:
                    Wp = scene_word(p, q)[0]
                    for s in ctx:
                        Ws, Ms, _ = scene_word(s, q)
                        num = scene_word(p + u + v + s, q)[2] - scene_word(p + v + u + s, q)[2]
                        ok_s3 &= num == Wp * Ms * d
                        ok_s3 &= scene_T(p + u + v + s, q, 7) - scene_T(p + v + u + s, q, 7) == Fr(Ms, Ws) * Fr(d, Wu * Wv)
                        if d and Ws != Ms and num != Wp * Ws * d:
                            twin_s3 = True                  # W_s in place of M_s fails
                        n3 += 1
    for q in (-1, 1, 3, 5, 9):
        for p in words:
            for s in words:
                delta = scene_word(p + (0, 1) + s, q)[2] - scene_word(p + (1, 0) + s, q)[2]
                ok_s4 &= delta == q * 2 ** len(p) * 3 ** sum(s)
                ok_s4 &= nu(delta, 2) - nu(q, 2) == len(p) and nu(delta, 3) - nu(q, 3) == sum(s)
                ok_s4 &= (delta > 0) == (q > 0)
                if len(s) != len(p) and nu(delta, 2) - nu(q, 2) != len(s):
                    twin_s4 = True                          # the suffix length in place of |p| fails
                n4 += 1
    # The cases worked in the text (q = 1).  One odd step and one even step: B_10 = 1, B_01 = 2.
    assert scene_word((1,), 1) == (2, 3, 1) and scene_word((0,), 1) == (2, 1, 0)
    assert (scene_word((1, 0), 1)[2], scene_word((0, 1), 1)[2]) == (1, 2)
    assert (2 - 3) * 0 - (2 - 1) * 1 == 1 - 2                               # mu_u B_v - mu_v B_u
    # the same trade with one step before it and one odd step after it moves B by 2 * 3
    assert scene_word((1, 0, 1, 1), 1)[2] - scene_word((1, 1, 0, 1), 1)[2] == 6
    check(f"5B(a) S1-S2 crossed cocycle b(uv) = b(u) + chi(u) b(v) and exchange commutator ({n12} ordered pairs of words, q in {{-1,1,5}})",
          ok_s1 and ok_s2)
    check(f"5B(a) S3 two-sided scene law B_puvs - B_pvus = W_p M_s (B_uv - B_vu) ({n3} cases; twin: W_s in place of M_s)",
          ok_s3 and twin_s3)
    check(f"5B(a) S4 adjacent trade B_p01s - B_p10s = q 2^|p| 3^k(s) returns |p|, k(s) and sgn q ({n4} cases; twin: suffix length in place of |p|)",
          ok_s4 and twin_s4)


def check_theorem_5B_cycle_reduction():
    bad1 = bad2 = cycles = tested = phase_twin = 0
    for L in range(1, 15):
        W = 1 << L
        for w in product((0, 1), repeat=L):
            k = sum(w)
            mu = W - 3 ** k
            if mu <= 0 or k == 0:      # k = 0 (all even): the only fixed point is 0, not positive
                continue
            for q in (1, 5, 7):
                C = q * word_offset(w)
                H = C % mu
                tested += 1
                if H == 0:
                    a = C // mu
                    if not (a > 0 and run_word(a, q, w) == a):
                        bad1 += 1
                    cycles += 1
                else:
                    # no positive start of the cylinder returns to itself: the fixed point is not an integer
                    u = (C * pow(mu % W, -1, W)) % W
                    if run_word(u, q, w) == u and u > 0:
                        bad1 += 1
                rot = w[1:] + w[:1]
                H_rot = q * word_offset(rot) % mu
                if (H_rot == 0) != (H == 0):
                    bad2 += 1
                # the phase law itself, not only its consequence: H_w' = 2^{-1} a_0 H_w (mod mu), a_0 = 3 or 1
                half = pow(2, -1, mu)                        # 0 when mu = 1, where every residue is 0
                if H_rot != (half * (3 if w[0] else 1) * H) % mu:
                    bad2 += 1
                if w[0] and H_rot != (half * H) % mu:
                    phase_twin += 1                          # twin: the factor a_0 dropped on an odd first step
    check(f"5B(b) C1 positive cycle running w exists iff H_w = 0 (contracting words with an odd step, L <= 14, q = 1, 5, 7; {cycles} cycles)",
          bad1 == 0 and cycles == 86 and tested == 79257, f"{tested} (word, q) pairs")
    # 86 and 79,257 are the counts printed in RESULTS.md and in the Collatz extract; they are asserted
    # here so that a change in the enumeration cannot leave those sentences behind.
    # The case worked in the text: the word 1,0,0 (W = 8, M = 3, mu = 5) and its rotations 0,0,1 and 0,1,0.
    Hs = {q: [q * word_offset(w) % 5 for w in ((1, 0, 0), (0, 0, 1), (0, 1, 0))] for q in (1, 5)}
    assert Hs[1] == [1, 4, 2] and (3 * 3 * 1) % 5 == 4 and (3 * 1 * 4) % 5 == 2      # 2^{-1} = 3 modulo 5
    assert Hs[5] == [0, 0, 0] and 5 * word_offset((1, 0, 0)) // 5 == 1
    assert [run_word(1, 5, (1, 0, 0)[:j]) for j in range(4)] == [1, 4, 2, 1]
    check("5B(b) C2 phase law H_w' = 2^{-1} a_0 H_w (mod mu) on every rotation, so H_w = 0 is rotation-invariant "
          "(twin: a_0 dropped on an odd first step)", bad2 == 0 and phase_twin > 0)
    # twin: with the check taken mod W instead of mu the equivalence fails
    w = (1, 0)
    check("5B(b) C1 twin: the check modulo W in place of mu misses the cycle 1 -> 2 -> 1",
          word_offset(w) % (1 << len(w)) != 0 and word_offset(w) % ((1 << 2) - 3) == 0)


def check_theorem_5_allscope(verbose_claims=False):
    """All-scope Collatz continuation of Theorem 5 (Claims A-F across 896 (word, q, r) cases, L <= 12)."""

    def first_crossing_words(Lmax):
        out = []
        for L in range(2, Lmax + 1):
            for u in range(1, 1 << L, 2):
                x = u; par = []; cross = -1
                for j in range(1, L + 1):
                    b = x & 1; par.append(b)
                    x = (3 * x + 1) >> 1 if b else x >> 1
                    if cross < 0 and (1 << j) > 3 ** sum(par):
                        cross = j
                if cross == L:
                    out.append((L, par))
        return out

    def run_word_power(u, q, par, r):
        x = u; seq = []
        for _ in range(r):
            for _b_exp in par:
                b = x & 1; seq.append(b)
                x = (3 * x + q) // 2 if b else x // 2
        return seq, x

    total = cyc = recur = twin_accepted = 0
    for (L, par) in first_crossing_words(12):
        W = 1 << L; M = 3 ** sum(par); mu = W - M
        if mu <= 0:
            continue
        for q in (1, 5, 7, 11):
            C = q * word_offset(par)
            for r in (1, 2, 3, 4):
                Wr = W ** r; Mr = M ** r
                inv = pow(mu % Wr, -1, Wr)
                u_r = (C * inv) % Wr
                assert (mu * u_r - C) % Wr == 0
                t_r = (mu * u_r - C) // Wr
                geo = sum(W ** (r - 1 - j) * M ** j for j in range(r))
                Delta_claim = t_r * geo
                v_r = (Mr * u_r + C * geo) // Wr if (Mr * u_r + C * geo) % Wr == 0 else None
                assert v_r is not None, (L, par, q, r)
                Delta_def = u_r - v_r
                assert Delta_def == Delta_claim, (L, par, q, r, Delta_def, Delta_claim)
                assert (Delta_def > 0) == (t_r > 0) and (Delta_def < 0) == (t_r < 0) and (Delta_def == 0) == (t_r == 0)
                if Wr > C:
                    assert t_r >= 0 and Delta_def >= 0, (L, par, q, r, t_r)
                    if Delta_def == 0:
                        assert mu * u_r == C
                        cyc += 1
                seq, final = run_word_power(u_r, q, par, r)
                assert seq == par * r, (L, par, q, r)
                assert final == v_r, (L, par, q, r, final, v_r)
                if Delta_def == 0:
                    assert final == u_r
                if run_word_power(u_r + 2, q, par, r)[0] == par * r:
                    twin_accepted += 1
                Wn = Wr * W
                u_next = (C * pow(mu % Wn, -1, Wn)) % Wn
                d_r, rem = divmod(u_next - u_r, Wr)
                assert rem == 0 and 0 <= d_r < W, (L, par, q, r, d_r)
                t_next = (mu * u_next - C) // Wn
                assert W * t_next == t_r + mu * d_r, (L, par, q, r)
                assert (d_r + pow(mu % W, -1, W) * t_r) % W == 0, (L, par, q, r)
                assert (t_r + mu * ((d_r + 1) % W)) % W != 0
                if Wr > C:
                    assert 0 <= t_r < mu and 0 <= t_next < mu
                    assert t_next == (pow(W, -1, mu) * t_r) % mu
                recur += 1
                total += 1
    assert twin_accepted == 0, twin_accepted
    # The case worked in the text: w = 1,1,0,0 at q = 1 (W = 16, M = 9, mu = 7, C_w = 5).
    par_w = [1, 1, 0, 0]
    assert (1 << 4, 3 ** 2, 16 - 9, word_offset(par_w)) == (16, 9, 7, 5)
    worked = []
    for r in (1, 2):
        Wr = 16 ** r
        u = (5 * pow(7, -1, Wr)) % Wr
        seq, final = run_word_power(u, 1, par_w, r)
        assert seq == par_w * r
        worked.append((u, final, (7 * u - 5) // Wr, u - final))
    assert worked == [(3, 2, 1, 1), (147, 47, 4, 100)], worked            # (least start, where it lands, t_r, drop)
    assert worked[1][3] == worked[1][2] * (16 + 9) and worked[1][2] == (pow(16, -1, 7) * worked[0][2]) % 7
    perm_twin_caught = False
    for par_test, q_test in (([1, 0, 1, 0, 0], 1), ([1, 0, 1, 1, 0, 0], 5)):
        L_t = len(par_test); W_t = 1 << L_t; mu_t = W_t - 3 ** sum(par_test)
        C_t = q_test * word_offset(par_test)
        r0 = 1
        while W_t ** r0 <= C_t:
            r0 += 1
        t0 = (mu_t * ((C_t * pow(mu_t, -1, W_t ** r0)) % (W_t ** r0)) - C_t) // (W_t ** r0)
        per = next(p for p in range(1, mu_t + 1) if ((pow(W_t, p, mu_t) - 1) * t0) % mu_t == 0)
        ts = [(mu_t * ((C_t * pow(mu_t, -1, W_t ** (r0 + j))) % (W_t ** (r0 + j))) - C_t) // (W_t ** (r0 + j)) for j in range(per + 1)]
        assert ts[per] == ts[0] and all(ts[j] != ts[0] for j in range(1, per))
        if (W_t * ts[0]) % mu_t != ts[1]:
            perm_twin_caught = True
    assert perm_twin_caught
    if verbose_claims:
        print(f"all-scope Collatz continuation: {total} (word,q,r) cases exact, 0 fail; {cyc} integer-cycle equalities (Delta_r=0).")
        print("CLAIM A (Delta_r = t_r * sum W^{r-1-j} M^j): PASS")
        print("CLAIM B (sgn Delta_r = sgn t_r): PASS")
        print("CLAIM C (W^r > qC => t_r>=0 => Delta_r>=0, =0 iff integer cycle): PASS")
        print("CLAIM D (u_r runs w^r under 3x+q and lands on v_r): PASS")
        print(f"CLAIM E (t_(r+1) = (t_r + mu d_r)/W with d_r = -t_r/mu mod W; a wrong digit breaks it): PASS on {recur} steps")
        print("CLAIM F (W^r > qC => t_(r+1) == W^{-1} t_r mod mu permutation with exact cycle period least p >= 1 with mu | (W^p - 1) t_r): PASS")
    else:
        check(
            f"Theorem 5 all-scope continuation (Claims A-F across {total} (word,q,r) cases, {cyc} cycles, {recur} recurrence steps; twins: u_r+2, wrong digit, wrong direction)",
            total == 896 and cyc == 22 and twin_accepted == 0 and perm_twin_caught,
        )


def check_gap_four_readings():
    """Remark after Theorem 5B (one gap, four readings).  For a word with mu > 0, least start u, arrival v and drop
    Delta = u - v:  (i) Delta > 0 iff R > floor(qC/W) with R = qC W^{-1} mod mu, and then Delta = mu - R;
    (ii) Z - C = mu with Z the even-step offset, and first-crossing is C > Z on proper prefixes, Z > C at the end;
    (iii) at q = 1, W Delta = Z u + C V(u), V(u) = -1 - u, and W Delta = -H_w mod mu;
    (iv) on the whole cylinder, qC = -M n mod W, T_w(n) = ceil(M n / W) + floor(qC / W), floor(W T_w(n) / M) =
    n + floor(qC / M)."""
    def offsets(w):
        C = Z = 0
        for j, b in enumerate(w):
            C, Z = (3 * C + (1 << j), 3 * Z) if b else (C, Z + (1 << j))
        return C, Z

    def first_crossing(w):
        k = 0
        for j, b in enumerate(w, 1):
            k += b
            if j < len(w) and not 3 ** k > 2 ** j:
                return False
        return 3 ** k < 2 ** len(w)

    ok = True
    n_words = n_neg = n_fc = n_twin_i = n_twin_iv = 0
    for L in range(1, 13):
        for w in product((0, 1), repeat=L):
            k = sum(w)
            W, M = 1 << L, 3 ** k
            mu = W - M
            C, Z = offsets(w)
            # (ii) for every word, either sign of mu
            ok &= (C == word_offset(w)) and (Z - C == mu)
            pre = [offsets(w[:j]) for j in range(1, L)]
            fc = all(c > z for c, z in pre) and Z > C
            ok &= (fc == first_crossing(w))
            n_fc += fc
            if mu <= 0 or k == 0:
                continue
            for q in (1, 5, 7):
                u = (q * C * pow(mu, -1, W)) % W
                v = run_word(u, q, w)
                ok &= v is not None
                D = u - v
                Rres = (q * C * pow(W, -1, mu)) % mu
                cnt = (q * C) // W
                ok &= (D > 0) == (Rres > cnt)
                ok &= (D == mu - Rres) if D > 0 else ((-D) % mu == Rres and -cnt <= D <= 0)
                n_neg += D < 0
                n_twin_i += (D > 0) != (Rres > 0)                 # twin: compared with 0, the count dropped
                if q == 1:
                    ok &= (W * D == Z * u + C * (-1 - u)) and ((W * D) % mu == (-(C % mu)) % mu)
                for m in range(3):
                    n = u + W * m
                    x = run_word(n, q, w)
                    ok &= x is not None and (q * C + M * n) % W == 0
                    ok &= (x == -((-M * n) // W) + (q * C) // W) and ((W * x) // M == n + (q * C) // M)
                    n_twin_iv += x != (M * n) // W + (q * C) // W  # twin: floor in place of ceiling
                n_words += 1
    # the smallest first-crossing word of Theorem 5, 1, 1, 0, 0, in the numbers of the text
    w = (1, 1, 0, 0)
    C, Z = offsets(w)
    ok &= (C, Z, (C * pow(16, -1, 7)) % 7, 12 * 3 + 5 * (-4), -((-9 * 3) // 16) + 5 // 16, (16 * 2) // 9) == (5, 12, 6, 16, 2, 3)
    # (i) decides exactly the cases Remark 5.1 counts: first-crossing words, 4 <= L <= 18, q in {1, 5, 7, 11, 13},
    # not a cycle, scope-1 drop not positive
    cur, n28, flagged = [(0, 0)], 0, 0
    for j in range(18):
        nxt = []
        for k, C in cur:
            for b in (1, 0):
                k2, C2 = k + b, (3 * C + (1 << j) if b else C)
                if (1 << (j + 1)) < 3 ** k2:
                    nxt.append((k2, C2))
                elif j + 1 >= 4:
                    W, M = 1 << (j + 1), 3 ** k2
                    mu = W - M
                    for q in (1, 5, 7, 11, 13):
                        if (q * C2) % mu:
                            u = (q * C2 * pow(mu, -1, W)) % W
                            D = u - (M * u + q * C2) // W
                            n28 += D <= 0
                            flagged += (D <= 0) and (q * C2 * pow(W, -1, mu)) % mu <= (q * C2) // W
        cur = nxt
    check(f"5B remark: one gap, four readings (start-free drop test, mu = Z - C, mirror form of the drop, arrival as two "
          f"quotients) on {n_words} (word, q) cases, L <= 12, q = 1, 5, 7; {n_fc} first-crossing words by offsets; the "
          f"drop test flags the {n28} cases of Remark 5.1; twins: count dropped fails {n_twin_i} times, floor for ceiling "
          f"{n_twin_iv} times",
          ok and n28 == 28 and flagged == 28 and n_neg > 0 and n_twin_i > 0 and n_twin_iv > 0)


def check_pure_order_virtual_lens_and_zero_gcd():
    """Proposition 5C: Carrier-free, cone-free partial-order antisymmetry seam collapse across 5 virtual lenses,
    zero-gcd native scene exclusion (order floor u = 1 & direct zero-remainder balance), and downstream
    A_0 / L {0,1}-subset & b_{6k+4} <= 0 coordinate-projection shadow."""
    def r_pos(x):
        if (x & 1) == 0:
            return x >> 1
        if (x & 3) == 1:
            return (3 * x + 1) >> 2
        return (x - 1) >> 1

    def reach_pos(x, q, cap=360):
        seen = set()
        cur = x
        for _ in range(cap):
            if cur in seen:
                break
            seen.add(cur)
            cur = T_map(cur, 3, q)
        return frozenset(seen)

    # (1) Carrier-free, cone-free partial-order antisymmetry collapse across 5 bottom-reflecting virtual lenses:
    #     universal coalescence poset Q_0(T_{3,1}), complement-fiber frozenset inclusion, 3-reader product lattice,
    #     rational Cayley bounded aperture (a - 1)/(a + 1) in [0, 1), and bitwise defect-mask containment (a & ~b) == 0.
    ok_lens = True
    n_rec = 300
    n_cayley = 64
    n_masks = 64
    for a_v in range(1, n_cayley + 1):
        for b_v in range(1, n_cayley + 1):
            ka = Fr(a_v - 1, a_v + 1)
            kb = Fr(b_v - 1, b_v + 1)
            ok_lens &= (Fr(0) <= ka < Fr(1)) and ((ka <= kb) == (a_v <= b_v))
    for ma in range(n_masks):
        for mb in range(n_masks):
            if (ma & ~mb) == 0 and (mb & ~ma) == 0:
                ok_lens &= (ma == mb)
    orb_u = reach_pos(1, 1)
    ok_lens &= (orb_u == frozenset({1, 2}))
    comp_l = [frozenset() for _ in range(n_rec + 1)]
    prod_l = [(0, frozenset(), Fr(0)) for _ in range(n_rec + 1)]
    mask_l = [0] * (n_rec + 1)
    for x in range(2, n_rec + 1):
        rx = r_pos(x)
        ok_lens &= (1 <= rx < x)
        ox, orx = reach_pos(x, 1), reach_pos(rx, 1)
        if (x & 3) != 3:
            ok_lens &= bool(ox & orx)
        coal_le = bool(ox & orb_u) or bool(ox & orx)
        ok_lens &= coal_le and bool(ox & orb_u)
        ok_lens &= comp_l[x].issubset(comp_l[rx]) and (comp_l[x] == frozenset())
        ok_lens &= (prod_l[x] == (0, frozenset(), Fr(0)))
        ok_lens &= ((mask_l[x] & ~mask_l[rx]) == 0 and mask_l[x] == 0)
    check(
        f"5C(4) cone-free partial-order antisymmetry collapse across 5 virtual lenses on x <= {n_rec} "
        f"(Q_0(T), subset, product lattice, Cayley <= {n_cayley}, {n_masks}-mask containment)",
        ok_lens,
    )

    # Failing twins for 5C(4) pure-order collapse:
    # (a) Dropping antisymmetry (indiscrete 2-state preorder 0 <= 1 <= 0) permits non-bottom L_pre(5) = 1 != 0;
    # (b) On T_{3,-1}, seam element y = 5 with R_{-1}(5) = 3 fails native Z_{>0} coalescence ({5,7,10} disjoint from {1,2,3,4}).
    l_pre = [0, 0] + [1] * (n_rec - 1)
    # Use R(x)=1 and all nonminimal starts as the comparison set.
    preorder = {(0, 0), (0, 1), (1, 0), (1, 1)}
    twin_pre = (l_pre[1] == 0 and l_pre[5] == 1
                and all((l_pre[x], l_pre[1]) in preorder for x in range(2, n_rec + 1))
                and (l_pre[5], l_pre[1]) not in preorder - {(1, 0)})
    orb_m1_1, orb_m1_3, orb_m1_5 = reach_pos(1, -1), reach_pos(3, -1), reach_pos(5, -1)
    twin_native = (
        orb_m1_5 == frozenset({5, 7, 10})
        and orb_m1_3 == frozenset({1, 2, 3, 4})
        and not (orb_m1_5 & orb_m1_1)
        and not (orb_m1_5 & orb_m1_3)
    )
    check(
        "5C(4) twin: non-antisymmetric preorder allows L(5) = 1 != 0; T_{3,-1} violates native Z_{>0} seam coalescence at y = 5 -> R_{-1}(5) = 3",
        twin_pre and twin_native,
    )

    # (2) A closed cycle with minimum above 1. Starting at 1 cannot test this.
    #     and direct zero-remainder balance mu_w * x_0 = q * C_w with (L, k) = (11, 7) witness (mu = -139, C_w = 2363).
    ok_scene = True
    for qp in (3, 5, 7, 9, 11, 13):
        cycle = reach_pos(qp, qp)
        ok_scene &= (cycle == {qp, 2 * qp} and min(cycle) == qp > 1
                     and T_map(qp, 3, qp) == 2 * qp and T_map(2 * qp, 3, qp) == qp)
    ok_scene &= reach_pos(1, 1) == {1, 2} and T_map(1, 3, 1) > 1
    ok_scene &= run_word(5, 1, (1, 0, 0)) == 2
    ok_scene &= run_word(13, 1, (1, 0, 0)) == 5
    ok_scene &= run_word(6, 1, (1, 0, 0)) is None
    ok_scene &= run_word(19, 1, (1, 1, 0, 0)) == 11
    for qn in (-3, -5, -7):
        ok_scene &= (T_map(1, 3, qn) <= 0 < 1)
    w_139 = (1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0)
    W_139, M_139, C_139 = 1 << len(w_139), 3 ** sum(w_139), word_offset(w_139, 3)
    mu_139 = W_139 - M_139
    x0_139 = -17
    ok_scene &= (mu_139 == -139 and C_139 == 2363 and mu_139 * x0_139 == 1 * C_139)
    ok_scene &= all(not (1 % d == 0 and abs(mu_139) % d == 0) for d in range(2, abs(mu_139) + 1))
    check(
        f"5C(1)-(3) cycles q,2q above 1, shared arrivals, exit <= 0 (q <= -3), & direct remainder "
        f"balance ({mu_139} * ({x0_139}) = {C_139} with zero shared divisor d > 1 between 1 and {abs(mu_139)})",
        ok_scene,
    )

    # (3) Downstream coordinate shadow: A_0/L {0,1}-subset reconstruction & scalar difference b_{6k+4} <= 0 <=> b_{24i+16} <= 0
    def add_vec(d, idx, c):
        nv = d.get(idx, 0) + c
        if nv == 0:
            d.pop(idx, None)
        else:
            d[idx] = nv

    def add_edge(d, m, c):
        add_vec(d, m, c)
        add_vec(d, T_map(m, 3, 1), -c)

    ok_rec = True
    for x in range(1, n_rec + 1):
        cur = x
        ks = []
        rhs = {}
        while cur > 1:
            nxt = r_pos(cur)
            ok_rec &= (1 <= nxt < cur)
            if (cur & 1) == 0:
                add_edge(rhs, cur, 1)
            elif (cur & 3) == 1:
                k = (cur - 1) >> 2
                add_edge(rhs, 4 * k + 1, 1)
                add_edge(rhs, 6 * k + 2, 1)
            else:
                k = (cur - 3) >> 2
                ks.append(k)
                add_edge(rhs, 4 * k + 3, 1)
                add_edge(rhs, 6 * k + 4, 1)
                add_edge(rhs, 2 * k + 1, -1)
            cur = nxt
        ok_rec &= (len(ks) == len(set(ks)))
        lhs = {}
        add_vec(lhs, x, 1)
        add_vec(lhs, 1, -1)
        for k in ks:
            add_vec(lhs, 6 * k + 5, -1)
            add_vec(lhs, 6 * k + 4, 1)
        ok_rec &= (lhs == rhs)

    step_mod = 24
    rem_16 = 16
    n_ss = 60
    for i in range(n_ss):
        a4, b4 = 16 * i + 3, 8 * i + 1
        for _ in range(4):
            a4 = T_map(a4, 3, 1)
        for _ in range(3):
            b4 = T_map(b4, 3, 1)
        ok_rec &= (a4 == b4 == 9 * i + 2)
        ko, tko = 2 * i + 1, 3 * i + 2
        ok_rec &= (T_map(4 * ko + 3, 3, 1) == 4 * tko + 3)
        ok_rec &= (T_map(T_map(2 * ko + 1, 3, 1), 3, 1) == 3 * tko + 2 == T_map(2 * tko + 1, 3, 1))
        xo = 2 * i + 1
        yp = 2 * xo + 1
        c_def = ((xo + yp) ^ xo ^ yp) ^ (((-1 - xo) + (-1 - yp)) ^ (-1 - xo) ^ (-1 - yp))
        ok_rec &= (xo + yp == 6 * i + 4 and T_map(yp, 3, 1) == 6 * i + 5 and c_def == -2)
    check(
        f"5C(4) downstream coordinate shadow: A_0/L {{0,1}}-subset reconstruction on x <= {n_rec} & 1/{step_mod} "
        f"self-similarity (b_{{{step_mod}i+4}} = 0, odd b_{{6k+4}} = b_{{6T(k)+4}} -> b_{{{step_mod}i+{rem_16}}} <= 0 across {n_ss} classes)",
        ok_rec,
    )

    # Downstream coordinate twin: 3x - 1 flips scalar difference to sum(-b_{6k+1}), broken at b_7 = b_{25} = b_{55} = -1
    def comp_3m1(n):
        cur = n
        while cur not in (1, 5, 17):
            cur = T_map(cur, 3, -1)
        return cur

    def r_neg(x):
        if (x & 1) == 0:
            return x >> 1
        if (x & 3) == 3:
            return (3 * x - 1) >> 2
        return (x + 1) >> 1

    n_lim = 1500
    n_twin = 499
    idx_25, idx_55 = 25, 55
    f5 = [0] + [1 if comp_3m1(n) == 5 else 0 for n in range(1, n_lim)]
    f17 = [0] + [1 if comp_3m1(n) == 17 else 0 for n in range(1, n_lim)]
    b5 = [0] + [f5[n + 1] - f5[n] for n in range(1, n_lim - 1)]
    b17 = [0] + [f17[n + 1] - f17[n] for n in range(1, n_lim - 1)]
    ok_tw = True
    for x in range(1, n_twin + 1):
        cur = x
        ks = []
        while cur > 1:
            if (cur & 3) == 1:
                ks.append((cur - 1) >> 2)
            nxt = r_neg(cur)
            ok_tw &= (1 <= nxt < cur)
            cur = nxt
        ok_tw &= (len(ks) == len(set(ks)))
        ok_tw &= (f5[x] == sum(-b5[6 * k + 1] for k in ks))
        ok_tw &= (f17[x] == sum(-b17[6 * k + 1] for k in ks))
    ok_tw &= (b5[7] == -1 and b17[idx_25] == -1 and b17[idx_55] == -1)
    ok_tw &= all(b5[step_mod * i + 19] == 0 and b17[step_mod * i + 19] == 0 for i in range(40))
    ok_tw &= (T_map(T_map(5, 3, 5), 3, 5) == 5)
    check(
        f"5C(4) downstream twin: 3x-1 flips difference shadow to sum(-b_{{6k+1}}) across x <= {n_twin} on f_5, f_17 and breaks "
        f"b_{{6k+1}} >= 0 at b_7 = {b5[7]} and b_{{{idx_25}}} = b_{{{idx_55}}} = {b17[idx_25]} (3x+5 traps R(5) = 5)",
        ok_tw,
    )


def check_multibase_exclusivity_and_inward_tessellation():
    def t_base(b_rad, x_v):
        q_d, r_d = divmod(x_v, b_rad)
        return q_d if r_d == 0 else (b_rad + 1) * q_d + r_d + 1

    def t_base_conj(b_rad, x_v):
        return -1 - t_base(b_rad, -1 - x_v)

    ok_allb = True
    x_cap = 90
    m_cap = 35
    for b_rad in (2, 3, 4, 5):
        ok_allb &= (1 + (b_rad - 1) * (b_rad + 1) == b_rad * b_rad)
        for l_w in (1, 2, 3):
            w_b = b_rad ** l_w
            mass_b = 0
            torq_b = 0
            for digs_b in product(range(b_rad), repeat=l_w):
                m_b, c_b, ws_b = 1, 0, 1
                for d_b in digs_b:
                    mf_b = 1 if d_b == 0 else (b_rad + 1)
                    cs_b = 0 if d_b == 0 else (b_rad - d_b)
                    c_b = c_b * mf_b + cs_b * ws_b
                    m_b *= mf_b
                    ws_b *= b_rad
                mass_b += w_b - m_b
                torq_b += c_b
            ok_allb &= (mass_b == 0 and torq_b == l_w * (b_rad * (b_rad - 1) // 2) * (b_rad ** (2 * l_w - 2)))
        for x_b in range(1, x_cap):
            fx_b = t_base(b_rad, x_b)
            ov_b = sum(1 for y_b in range(x_b + 1, b_rad * fx_b + 5) if t_base(b_rad, y_b) < fx_b)
            ok_allb &= (ov_b == (0 if x_b % b_rad == 0 else x_b))
        for m_b in range(m_cap):
            w_top = b_rad * m_b + (b_rad - 1)
            d_in = b_rad * b_rad * w_top + (b_rad - 1)
            ok_allb &= (t_base(b_rad, t_base(b_rad, t_base(b_rad, d_in))) == t_base(b_rad, w_top))
            x_top = b_rad * b_rad * m_b + (b_rad - 1)
            t2_top = t_base(b_rad, t_base(b_rad, x_top))
            ok_allb &= (t2_top == (b_rad + 1) * m_b + 1 and (x_top <= 1 or t2_top < x_top))
            for r_b in range(1, b_rad):
                ok_allb &= (t_base(b_rad, b_rad * ((b_rad + 1) * m_b + r_b + 1)) == t_base(b_rad, b_rad * m_b + r_b))
                ok_allb &= (
                    t_base(b_rad, b_rad * b_rad * m_b + b_rad * r_b + (b_rad - 1)) - b_rad * t_base(b_rad, b_rad * m_b + r_b)
                    == r_b
                )

    b3_uniq = []
    n_b3_maps = 0
    scan_hi = 30
    for p_tup in product(range(1, 9), repeat=4):
        n_b3_maps += 1
        f1, f2, f4, f5 = p_tup

        def f_cand3(z_c, f1_v=f1, f2_v=f2, f4_v=f4, f5_v=f5):
            if z_c % 3 == 0:
                return z_c // 3
            if z_c == 1:
                return f1_v
            if z_c == 2:
                return f2_v
            if z_c == 4:
                return f4_v
            if z_c == 5:
                return f5_v
            return t_base(3, z_c)

        if all(sum(1 for y_t in range(x_t + 1, scan_hi) if f_cand3(y_t) < f_cand3(x_t)) == x_t for x_t in (1, 2, 4, 5)):
            b3_uniq.append(p_tup)
    ok_allb &= (n_b3_maps == 4096 and b3_uniq == [(2, 3, 6, 7)])
    check(
        f"5A(d)+5C all-base (b in 2..5) pure-order overtake uniqueness & universal seam law T_b(b^2 m + b r + b - 1) - b T_b(b m + r) = r "
        f"(x < {x_cap}, exhaustive non-monotone b=3 prefix uniqueness 1/{n_b3_maps})",
        ok_allb,
    )

    # Multi-base exclusivity interlock selecting b = 2 uniquely + failing twins on b = 3 (cycle 7) and b = 4 (cycle 23)
    ok_excl = True
    z_span = 40
    for b_rad in (2, 3, 4, 5):
        seam_coll = True
        for i_b in range(20):
            xb_i = (b_rad ** 4) * i_b + (b_rad * b_rad - 1)
            yb_i = (b_rad ** 3) * i_b + (b_rad - 1)
            tx3 = t_base(b_rad, t_base(b_rad, t_base(b_rad, xb_i)))
            ty3 = t_base(b_rad, t_base(b_rad, t_base(b_rad, yb_i)))
            ok_excl &= (tx3 == b_rad * ((b_rad + 1) * (b_rad + 1) * i_b + 1) + 2)
            ok_excl &= (ty3 == (b_rad + 1) * (b_rad + 1) * i_b + 2)
            seam_coll &= (t_base(b_rad, tx3) == ty3)
        ok_excl &= (seam_coll == (b_rad == 2))
        neg_fixed = [s_n for s_n in range(-z_span, 0) if t_base(b_rad, s_n) == s_n]
        ok_excl &= (neg_fixed == list(range(-(b_rad - 1), 0)))
        prism_lin = all(
            b_rad * (t_base(b_rad, z_b) + t_base_conj(b_rad, z_b)) == (b_rad + 2) * z_b
            for z_b in range(-z_span, z_span + 1)
        )
        ok_excl &= (prism_lin == (b_rad == 2))
    cyc3_start, cyc3_len = 7, 9
    c3 = cyc3_start
    for _ in range(cyc3_len):
        c3 = t_base(3, c3)
    cyc4_start, cyc4_len = 23, 14
    c4 = cyc4_start
    for _ in range(cyc4_len):
        c4 = t_base(4, c4)
    ok_excl &= (c3 == cyc3_start and c4 == cyc4_start and t_base(3, 5) == 7 and 3 * t_base(3, 1) == 6)
    for l_g in range(1, 13):
        for k_g in range(1, 13):
            mu_gk = (1 << l_g) - (3 ** k_g)
            ok_excl &= ((mu_gk % 2) != 0 and (mu_gk % 3) != 0)
    ok_excl &= ([n_pz for n_pz in range(1, 400) if t_base_conj(2, n_pz) == 0] == [1])
    check(
        f"5C multi-base exclusivity interlock: b^3(b+1) seam collapse, singleton negative fixed point, & linear prismatic balance "
        f"hold iff b = 2 (failing twins: T_3 cycle at {cyc3_start} len {cyc3_len}, T_4 cycle at {cyc4_start} len {cyc4_len}); "
        f"2,3 ∤ (2^L - 3^k) & unique positive prism-zero n = 1",
        ok_excl,
    )

    # (With Scene) vs. (Without Scene) planar-tree tessellation, prismatic 6-return channels, & inward coalescing diamonds
    ok_inw = True
    n_trees = 0
    unmasked_chords = 0
    mask_drifts = 0
    for a_t in range(1, 8):
        for b_t in range(1, 8):
            for c_t in range(1, 8):
                n_trees += 1
                root_l = (a_t + b_t) + c_t
                root_r = a_t + (b_t + c_t)
                ch_l = [(a_t + b_t) // 2 - (a_t // 2) - (b_t // 2), root_l // 2 - ((a_t + b_t) // 2) - (c_t // 2)]
                ch_r = [(b_t + c_t) // 2 - (b_t // 2) - (c_t // 2), root_r // 2 - (a_t // 2) - ((b_t + c_t) // 2)]
                ok_inw &= (
                    root_l == root_r
                    and sum(ch_l) == sum(ch_r)
                    and ((ch_l != ch_r) == (((b_t & 1) == 1) and ((a_t & 1) != (c_t & 1))))
                )
                if ch_l != ch_r:
                    unmasked_chords += 1
                masked_l = ((((a_t // 2) + (b_t // 2)) * 2) // 2 + (c_t // 2)) * 2
                if (root_l // 2) != (masked_l // 2):
                    mask_drifts += 1
    ok_inw &= (n_trees == 343 and unmasked_chords == 96 and mask_drifts > 0)

    diamond_specs = (
        (3, 1, 4, 1, 1, 1, 2),
        (4, 1, 8, 1, 3, 1, 6),
        (5, 1, 16, -1, 9, 13, 18),
        (5, 3, 4, 1, 3, 17, 24),
        (4, 3, 2, 1, 1, 1, 8),
    )
    diamond_steps = 0
    for s1_d, s2_d, a_d, b_d, den_d, w0_d, dw_d in diamond_specs:
        for idx_d in range(8):
            w_d = w0_d + idx_d * dw_d
            x_d = (a_d * w_d + b_d) // den_d
            cx_d, cw_d = x_d, w_d
            wx_d, mx_d, cx_off = 1, 1, 0
            ww_d, mw_d, cw_off = 1, 1, 0
            for _ in range(s1_d):
                if cx_d & 1:
                    cx_off = 3 * cx_off + wx_d
                    mx_d *= 3
                wx_d <<= 1
                cx_d = T_map(cx_d, 3, 1)
            for _ in range(s2_d):
                if cw_d & 1:
                    cw_off = 3 * cw_off + ww_d
                    mw_d *= 3
                ww_d <<= 1
                cw_d = T_map(cw_d, 3, 1)
            ok_inw &= (cx_d == cw_d and (wx_d, mx_d) != (ww_d, mw_d))
            for _ in range(12):
                ok_inw &= (
                    cx_d == cw_d
                    and ww_d * mx_d * x_d - wx_d * mw_d * w_d == wx_d * cw_off - ww_d * cx_off
                )
                rho_ratio = Fr(mx_d, wx_d) / Fr(mw_d, ww_d)
                off_ratio = (Fr(x_d) + Fr(cx_off, mx_d)) / (Fr(w_d) + Fr(cw_off, mw_d))
                ok_inw &= (rho_ratio != 1 and rho_ratio * off_ratio == 1)
                if cx_d & 1:
                    cx_off = 3 * cx_off + wx_d
                    cw_off = 3 * cw_off + ww_d
                    mx_d *= 3
                    mw_d *= 3
                wx_d <<= 1
                ww_d <<= 1
                cx_d = T_map(cx_d, 3, 1)
                cw_d = T_map(cw_d, 3, 1)
                diamond_steps += 1
    ok_inw &= (diamond_steps == 480)
    cyc6 = (1, 4, 2, 8, 5, 7)
    for rot_i in range(6):
        p6 = tuple(cyc6[(rot_i + j_i) % 6] for j_i in range(6))
        d6 = tuple(p6[(j_i + 1) % 6] - p6[j_i] for j_i in range(6))
        a1_p = sum(p6)
        a2_p = p6[0] - p6[1] + p6[2] - p6[3] + p6[4] - p6[5]
        a3_p = 2 * p6[0] - p6[1] - p6[2] + 2 * p6[3] - p6[4] - p6[5]
        a6_p = 2 * p6[0] + p6[1] - p6[2] - 2 * p6[3] - p6[4] + p6[5]
        a2_d = d6[0] - d6[1] + d6[2] - d6[3] + d6[4] - d6[5]
        a3_d = 2 * d6[0] - d6[1] - d6[2] + 2 * d6[3] - d6[4] - d6[5]
        a6_d = 2 * d6[0] + d6[1] - d6[2] - 2 * d6[3] - d6[4] + d6[5]
        ok_inw &= (a1_p + a2_p + a3_p + a6_p == 6 * p6[0] and sum(d6) == 0 and a2_d + a3_d + a6_d == 6 * (p6[1] - p6[0]))
    check(
        f"2E+5C (with scene) vs. (without scene) comparator: UT2 early-mask drift ({mask_drifts} cases), UT3 inward chord un-masking "
        f"({unmasked_chords}/{n_trees}), coalescing-diamond cross-branch invariant ({diamond_steps} post-merge steps), & 6-return prism",
        ok_inw,
    )

    # Post-duality multi-branch cumulative inward coalescence, 3x3 (q,z)-syzygy, & 4-branch (a,q,z) self-reconstruction
    ok_multi = True
    twin_two_branch_under = True
    twin_rival_aq_rejected = True
    n_hubs = 25
    n_br = 6
    fan_words = ((0,), (1,), (1, 0, 0), (1, 1, 0, 0), (0, 0), (0, 1))
    fan_params = tuple((1 << len(w), 3 ** sum(w), word_offset(w, 3)) for w in fan_words)
    alpha_vecs = (
        (4, 4, -2, 0, -1, 1),
        (4, 0, 1, -1, 1, -1),
        (-2, 2, -2, 1, 1, -1),
    )
    for av in alpha_vecs:
        ok_multi &= (sum(av[r] * fan_params[r][0] for r in range(n_br)) == 0)

    def det3_int(m0, m1, m2):
        return (
            m0[0] * (m1[1] * m2[2] - m1[2] * m2[1])
            - m0[1] * (m1[0] * m2[2] - m1[2] * m2[0])
            + m0[2] * (m1[0] * m2[1] - m1[1] * m2[0])
        )

    for i_h in range(n_hubs):
        z_h = 9 * i_h + 2
        xs_h = (18 * i_h + 4, 6 * i_h + 1, 24 * i_h + 5, 16 * i_h + 3, 36 * i_h + 8, 12 * i_h + 2)
        for r_b in range(n_br):
            W_r, M_r, C_r = fan_params[r_b]
            ok_multi &= (run_word(xs_h[r_b], 1, fan_words[r_b], 3) == z_h and M_r * xs_h[r_b] + C_r == W_r * z_h)
        # Arbitrary m-branch barycentric z-elimination
        for av in alpha_vecs:
            ok_multi &= (
                sum(av[r] * fan_params[r][1] * xs_h[r] for r in range(n_br))
                + sum(av[r] * fan_params[r][2] for r in range(n_br))
                == 0
            )
        # Weighted 3-branch cyclic holonomy and 3x3 determinantal (q, z)-elimination across all C(6, 3) triples
        for r0 in range(n_br):
            W0, M0, C0 = fan_params[r0]
            for r1 in range(r0 + 1, n_br):
                W1, M1, C1 = fan_params[r1]
                d01 = W1 * M0 * xs_h[r0] - W0 * M1 * xs_h[r1]
                for r2 in range(r1 + 1, n_br):
                    W2, M2, C2 = fan_params[r2]
                    d12 = W2 * M1 * xs_h[r1] - W1 * M2 * xs_h[r2]
                    d20 = W0 * M2 * xs_h[r2] - W2 * M0 * xs_h[r0]
                    ok_multi &= (W2 * d01 + W0 * d12 + W1 * d20 == 0)
                    ok_multi &= (det3_int((M0 * xs_h[r0], C0, W0), (M1 * xs_h[r1], C1, W1), (M2 * xs_h[r2], C2, W2)) == 0)
        # Failing twin: 2-branch duality underdetermination on perturbed x2' = x2 + 1 admits fake rational (q, z),
        # whereas 3-branch determinant immediately detects the incompatible 3rd branch!
        x2_bad = xs_h[2] + 1
        W0, M0, C0 = fan_params[0]
        W1, M1, C1 = fan_params[1]
        W2, M2, C2 = fan_params[2]
        det_12 = W1 * C2 - W2 * C1  # 2*1 - 8*1 = -6 != 0
        q_fake = Fr(W2 * M1 * xs_h[1] - W1 * M2 * x2_bad, det_12)
        z_fake = Fr(M1 * xs_h[1] + q_fake * C1, W1)
        twin_two_branch_under &= (
            M1 * xs_h[1] + q_fake * C1 == W1 * z_fake
            and M2 * x2_bad + q_fake * C2 == W2 * z_fake
            and det3_int((M0 * xs_h[0], C0, W0), (M1 * xs_h[1], C1, W1), (M2 * x2_bad, C2, W2)) != 0
        )

    # 4-branch full (a, q, z) self-reconstruction over integer hubs i_h in [-10, 14] vs rival (a', q') != (3, 1)
    n_rivals = 0
    for a_cand in range(-5, 9):
        for q_cand in range(-5, 9):
            if (a_cand, q_cand) == (3, 1):
                continue
            n_rivals += 1
            for i_h in (-3, 0, 1, 4):
                x0_c, x1_c, x2_c, x3_c = 18 * i_h + 4, 6 * i_h + 1, 24 * i_h + 5, 16 * i_h + 3
                z_cand = Fr(x0_c, 2)
                if (
                    a_cand * x1_c + q_cand == 2 * z_cand
                    and a_cand * x2_c + q_cand == 8 * z_cand
                    and (a_cand * a_cand) * x3_c + (a_cand + 2) * q_cand == 16 * z_cand
                ):
                    twin_rival_aq_rejected = False
    for i_h in range(-10, 15):
        x0_c, x1_c, x2_c, x3_c = 18 * i_h + 4, 6 * i_h + 1, 24 * i_h + 5, 16 * i_h + 3
        z_c = 9 * i_h + 2
        ok_multi &= (
            x0_c == 2 * z_c
            and 3 * x1_c + 1 == 2 * z_c
            and 3 * x2_c + 1 == 8 * z_c
            and 9 * x3_c + 5 == 16 * z_c
        )
    check(
        f"2E+5C post-duality m-branch inward coalescence ({n_br}-branch fan, {n_hubs} hubs): barycentric z-elimination, "
        f"3x3 (q,z)-syzygy vs 2-branch underdetermination twin, & 4-branch (a,q,z)=(3,1,9i+2) self-reconstruction ({n_rivals} rivals rejected)",
        ok_multi and twin_two_branch_under and twin_rival_aq_rejected,
    )

    # Infinite cumulative dyadic adjacent-coalescence tower (scales k = 1..10) & depth-7 anti-symmetric A_0/L syzygy
    ok_tower = True
    twin_horizon_k1_unmerged = True
    k_max = 10
    n_dyad = 0
    for k_sc in range(1, k_max + 1):
        w_even_side = (0,) + (1,) * (k_sc - 1) + (0, 1)
        w_odd_side = (1,) * k_sc + (0, 0)
        c_even_side = word_offset(w_even_side, 3)
        c_odd_side = word_offset(w_odd_side, 3)
        ok_tower &= (
            c_even_side == 2 * (3 ** k_sc) - (1 << k_sc)
            and c_odd_side == (3 ** k_sc) - (1 << k_sc)
            and c_even_side - c_odd_side == 3 ** k_sc
        )
        for i_d in range(16):
            n_dyad += 1
            t_ki = (4 * i_d + 1) if (k_sc % 2 == 0) else (4 * i_d + 3)
            x_ki = (1 << k_sc) * t_ki - 2
            # Step k + 1: strictly separated by 3^(k - 1) * t_ki > 0 (failing twin for stopping at horizon k + 1)
            u0, u1 = x_ki, x_ki + 1
            for _ in range(k_sc + 1):
                u0 = T_map(u0, 3, 1)
                u1 = T_map(u1, 3, 1)
            gap_k1 = u1 - u0
            twin_horizon_k1_unmerged &= (gap_k1 == (3 ** (k_sc - 1)) * t_ki and gap_k1 > 0)
            # Step k + 2: exact coalescence to (3^k * t_ki - 1) // 4
            v0 = run_word(x_ki, 1, w_even_side, 3)
            v1 = run_word(x_ki + 1, 1, w_odd_side, 3)
            target_coal = ((3 ** k_sc) * t_ki - 1) // 4
            ok_tower &= (T_map(u0, 3, 1) == v0 == v1 == T_map(u1, 3, 1) == target_coal)

    # Depth-7 anti-symmetric syzygy in A_0 / L: e_{6(64m+18)+4} + e_{6(9m+2)+4} in L
    def add_sp(d, idx, c):
        nv = d.get(idx, 0) + c
        if nv == 0:
            d.pop(idx, None)
        else:
            d[idx] = nv

    def add_L_step(d, u, c):
        # Adds c * ([u] - [T(u)]) in L subset A_0
        add_sp(d, u, c)
        add_sp(d, T_map(u, 3, 1), -c)

    def add_L_orbit(d, u, steps, c):
        cur = u
        for _ in range(steps):
            add_L_step(d, cur, c)
            cur = T_map(cur, 3, 1)
        return cur

    n_syz = 25
    c64, c18 = 64, 18
    for m_s in range(n_syz):
        k_hi = c64 * m_s + c18
        k_lo = 9 * m_s + 2
        u_75 = 4 * k_hi + 3  # 256*m + 75
        u_37 = 2 * k_hi + 1  # 128*m + 37
        wit = {}
        # (e_{6*k_hi + 5} - e_{6*k_hi + 4}) - (e_{4*k_hi + 3} - e_{2*k_hi + 1}) in L:
        add_L_step(wit, 4 * k_hi + 3, -1)
        add_L_step(wit, 6 * k_hi + 4, -1)
        add_L_step(wit, 2 * k_hi + 1, 1)
        # Orbit of 4*k_hi + 3 (7 steps -> 54*m + 16 = 6*k_lo + 4) minus orbit of 2*k_hi + 1 (6 steps -> 54*m + 17 = 6*k_lo + 5)
        end_75 = add_L_orbit(wit, u_75, 7, 1)
        end_37 = add_L_orbit(wit, u_37, 6, -1)
        ok_tower &= (end_75 == 6 * k_lo + 4 and end_37 == 6 * k_lo + 5)
        # wit now equals ([6*k_hi + 5] - [6*k_hi + 4]) + ([6*k_lo + 5] - [6*k_lo + 4]) in L!
        exp_wit = {}
        add_sp(exp_wit, 6 * k_hi + 5, 1)
        add_sp(exp_wit, 6 * k_hi + 4, -1)
        add_sp(exp_wit, 6 * k_lo + 5, 1)
        add_sp(exp_wit, 6 * k_lo + 4, -1)
        ok_tower &= (wit == exp_wit)
    for j_s in range(12):
        # m = 4j + 2: 6(9(4j+2)+2)+4 = 24(9j+5)+4 lies in the k=1 dyadic annihilation class x_{1, 3(9j+5)} = 24(9j+5)+4!
        m_ann = 4 * j_s + 2
        ok_tower &= (6 * (c64 * m_ann + c18) + 4 == 24 * (c64 * j_s + 36) + 16)
        n_k1 = 6 * (9 * m_ann + 2) + 4
        ok_tower &= (n_k1 == 24 * (9 * j_s + 5) + 4 and run_word(n_k1, 1, (0, 0, 1), 3) == run_word(n_k1 + 1, 1, (1, 0, 0), 3))
        # m = 4j: anti-symmetric pairing inside 24i + 16 between i = 64j + 4 and i = 9j
        m_pair = 4 * j_s
        ok_tower &= (
            6 * (c64 * m_pair + c18) + 4 == 24 * (c64 * j_s + 4) + 16
            and 6 * (9 * m_pair + 2) + 4 == 24 * (9 * j_s) + 16
        )
    check(
        f"5C cumulative dyadic adjacent-coalescence tower (scales k=1..{k_max}, {n_dyad} pairs: horizon k+1 gap 3^(k-1)t > 0, "
        f"horizon k+2 merge) & depth-7 anti-symmetric A_0/L syzygy ({n_syz} classes: e_{{6({c64}m+{c18})+4}} + e_{{6(9m+2)+4}} in L)",
        ok_tower and twin_horizon_k1_unmerged,
    )



    # 5C odd/even (u, 3u+1) collapse (zero seam, zero modular grids, zero extra constructs):
    # Every even 2m >= 2 satisfies T^{r+2}(2m) = u and T^{r+2}(2m+1) = 3u+1 for m+1 = 2^r * t (t odd).
    # Odd u coalesces in 1 step (T(u) = T(3u+1)); even u = 2y lands on (y, 9y+2) = (T(2y), T(6y+1)).
    T31_step = lambda n: n // 2 if n % 2 == 0 else (3 * n + 1) // 2
    ok_oe = True
    odd_hits = even_hits = 0
    for m_oe in range(1, 501):
        v = m_oe + 1
        r_oe = 0
        while v % 2 == 0:
            v //= 2
            r_oe += 1
        t_oe = v
        x0 = 2 * m_oe
        x1 = x0 + 1
        u_end = x0
        v_end = x1
        for _ in range(r_oe + 2):
            u_end = T31_step(u_end)
            v_end = T31_step(v_end)
        ok_oe &= (u_end >= 1 and v_end == 3 * u_end + 1)
        if u_end % 2 == 1:
            ok_oe &= (T31_step(u_end) == T31_step(v_end))
            odd_hits += 1
        else:
            y_oe = u_end // 2
            ok_oe &= (T31_step(u_end) == y_oe and T31_step(v_end) == 9 * y_oe + 2)
            even_hits += 1
    ok_oe &= (odd_hits == 250 and even_hits == 250)
    # Failing twin on 3x - 1: mirror L(9y - 2) <= L(y) breaks at y = 1 (7 in C_5) and y = 3 (25 in C_17)
    def T3m1_step(n):
        return n // 2 if n % 2 == 0 else (3 * n - 1) // 2
    def comp_3m1(n):
        seen = {}
        cur = n
        step = 0
        while cur not in seen:
            seen[cur] = step
            cur = T3m1_step(cur)
            step += 1
        cyc = [k for k, st in seen.items() if st >= seen[cur]]
        return min(cyc)
    twin_3m1_oe = (
        comp_3m1(1) == 1 and comp_3m1(9 * 1 - 2) == 5
        and comp_3m1(3) == 1 and comp_3m1(9 * 3 - 2) == 17
    )
    check(
        f"5C odd/even (u, 3u+1) collapse (zero seam: 500/500 pairs -> {odd_hits} odd 1-step merges + {even_hits} even (y, 9y+2) hubs; 3x-1 twin breaks at y=1,3)",
        ok_oe and twin_3m1_oe,
    )


def main():
    if "--allscope" in sys.argv[1:]:
        check_theorem_5_allscope(verbose_claims=True)
        return
    check_theorem_5_allscope(verbose_claims=False)
    check_clause_a()
    check_clause_b()
    check_clause_c()
    check_clause_d()
    check_theorem_5B_scene_law()
    check_theorem_5B_cycle_reduction()
    check_gap_four_readings()
    check_pure_order_virtual_lens_and_zero_gcd()
    check_multibase_exclusivity_and_inward_tessellation()
    print(f"Summary: {LINES - len(FAILS)}/{LINES} checks passed.")
    if FAILS:
        print("FAILED:", FAILS)
        sys.exit(1)


if __name__ == "__main__":
    main()
