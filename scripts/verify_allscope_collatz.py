#!/usr/bin/env python3
"""verify_allscope_collatz.py -- verify the all-scope Collatz continuation of Theorem 5 (every scope r,
of which scope 2 is the first strict case).

For a first-crossing word w of length L (k odd steps), W = 2^L, M = 3^k, mu = W - M > 0, and odd q >= 1
with structural offset C (so the 3x+q class offset is q*C and the affine word map is T_w(x) = (M x + qC)/W):
  - fixed point        alpha = qC/mu
  - exact iteration    T_w^r(x) = alpha + (M/W)^r (x - alpha)
  - least start of w^r  u_r = (qC * mu^{-1}) mod W^r   (<=> mu u_r == qC mod W^r)   [mu invertible mod 2^*]
  - t_r = (mu u_r - qC)/W^r  (integer)
  - CLAIM A (exact):  Delta_r := u_r - T_w^r(u_r) = t_r * sum_{j=0}^{r-1} W^{r-1-j} M^j
  - CLAIM B (sign):   sgn(Delta_r) = sgn(t_r)
  - CLAIM C (descent): once W^r > qC,  t_r >= 0, hence Delta_r >= 0; Delta_r = 0 iff mu u_r = qC (integer cycle)
  - CLAIM D (reality): u_r actually runs the word w^r under the genuine map x->(3x+q)/2 (odd), x/2 (even),
                       and lands on v_r = T_w^r(u_r) with Delta_r = u_r - v_r.
  - CLAIM E (recurrence): with u_{r+1} = u_r + W^r d_r, t_{r+1} = (t_r + mu d_r)/W and d_r == -t_r/mu (mod W).
  - CLAIM F (permutation): once W^r > qC, 0 <= t_r < mu and t_{r+1} == W^{-1} t_r (mod mu) with period ord_{mu/gcd}(W).
Zero floats: all exact integers. Prints a summary and asserts every claim.
"""

def first_crossing_words(Lmax):
    """Yield (L, k, word_parities) for every first-crossing word: least start's parity hits 2^L>3^k first at L."""
    out = []
    for L in range(2, Lmax + 1):
        for u in range(1, 1 << L, 2):          # candidate least starts (odd)
            x = u; k = 0; par = []; cross = -1
            for j in range(1, L + 1):
                b = x & 1; par.append(b)
                x = (3 * x + 1) >> 1 if b else x >> 1
                if cross < 0 and (1 << j) > 3 ** k_of(par):
                    cross = j
            if cross == L:
                out.append((L, par))
    return out

def k_of(par):
    return sum(par)

def offset_C(par, q):
    """Structural offset for the 3x+q word with parity pattern `par` (length L, odd steps where par=1):
       C_q = sum_{odd places j} q * 2^{d_j} 3^{k - 1 - o(j)}  (o(j)=#odd steps before j). Returns q*C_1."""
    L = len(par); k = sum(par)
    C = 0; o = 0
    for j in range(L):
        if par[j]:
            C += (1 << j) * 3 ** (k - 1 - o)
            o += 1
    return q * C

def run_word_power(u, q, par, r):
    """Run start u under x->(3x+q)/2 (odd), x//2 (even) for r*L steps; return (parities, final)."""
    x = u; seq = []
    for _ in range(r):
        for b_expected in par:
            b = x & 1; seq.append(b)
            x = (3 * x + q) // 2 if b else x // 2
    return seq, x

def check():
    total = 0; cyc = 0; recur = 0; twin_accepted = 0
    for (L, par) in first_crossing_words(12):
        W = 1 << L; M = 3 ** sum(par); mu = W - M
        if mu <= 0:
            continue
        for q in (1, 5, 7, 11):
            C = offset_C(par, q)
            for r in (1, 2, 3, 4):
                Wr = W ** r; Mr = M ** r
                inv = pow(mu % Wr, -1, Wr)          # mu is odd -> invertible mod 2^(Lr)
                u_r = (C * inv) % Wr                 # least nonneg start of w^r:  mu u_r == qC (mod W^r)
                assert (mu * u_r - C) % Wr == 0
                t_r = (mu * u_r - C) // Wr
                # CLAIM A: exact Delta_r via the geometric sum
                geo = sum(W ** (r - 1 - j) * M ** j for j in range(r))
                Delta_claim = t_r * geo
                # exact iterate T_w^r(u_r) = (M^r u_r + qC * G)/W^r with G = sum W^{r-1-j} M^j
                v_r = (Mr * u_r + C * geo) // Wr if (Mr * u_r + C * geo) % Wr == 0 else None
                assert v_r is not None, (L, par, q, r)
                Delta_def = u_r - v_r
                assert Delta_def == Delta_claim, (L, par, q, r, Delta_def, Delta_claim)
                # CLAIM B: sign
                assert (Delta_def > 0) == (t_r > 0) and (Delta_def < 0) == (t_r < 0) and (Delta_def == 0) == (t_r == 0)
                # CLAIM C: descent once W^r > qC
                if Wr > C:
                    assert t_r >= 0 and Delta_def >= 0, (L, par, q, r, t_r)
                    if Delta_def == 0:
                        assert mu * u_r == C
                        cyc += 1
                # CLAIM D: reality -- u_r genuinely runs w^r and lands on v_r
                seq, final = run_word_power(u_r, q, par, r)
                assert seq == par * r, (L, par, q, r)
                assert final == v_r, (L, par, q, r, final, v_r)
                if Delta_def == 0:
                    assert final == u_r                      # Delta_r = 0 is a genuine cycle of the map
                # failing twin for CLAIM D: the parity pattern over r*L steps determines the start
                # modulo W^r, so the neighbouring odd start u_r + 2 must NOT run the word
                if run_word_power(u_r + 2, q, par, r)[0] == par * r:
                    twin_accepted += 1
                # CLAIM E (residual-state recurrence): with u_{r+1} = u_r + W^r d_r, 0 <= d_r < W,
                #   t_{r+1} = (t_r + mu d_r) / W   and   d_r == -mu^{-1} t_r (mod W).
                Wn = Wr * W
                u_next = (C * pow(mu % Wn, -1, Wn)) % Wn
                d_r, rem = divmod(u_next - u_r, Wr)
                assert rem == 0 and 0 <= d_r < W, (L, par, q, r, d_r)
                t_next = (mu * u_next - C) // Wn
                assert W * t_next == t_r + mu * d_r, (L, par, q, r)
                assert (d_r + pow(mu % W, -1, W) * t_r) % W == 0, (L, par, q, r)
                # failing twin for CLAIM E: any other digit breaks integrality of the next state
                assert (t_r + mu * ((d_r + 1) % W)) % W != 0
                # CLAIM F (residual permutation once W^r > qC): 0 <= t_r < mu and t_{r+1} == W^{-1} t_r (mod mu)
                if Wr > C:
                    assert 0 <= t_r < mu and 0 <= t_next < mu
                    assert t_next == (pow(W, -1, mu) * t_r) % mu
                recur += 1
                total += 1
    assert twin_accepted == 0, twin_accepted
    # Exact cycle-period check on representative non-cycle words (ord_{mu/gcd(t_r,mu)}(W)) + wrong-direction failing twin
    import math
    def _mult_order(a, m):
        if m == 1:
            return 1
        v, k = a % m, 1
        while v != 1:
            v = (v * a) % m
            k += 1
        return k
    perm_twin_caught = False
    for par_test, q_test in (([1, 0, 1, 0, 0], 1), ([1, 0, 1, 1, 0, 0], 5)):
        L_t = len(par_test); W_t = 1 << L_t; mu_t = W_t - 3 ** sum(par_test)
        C_t = offset_C(par_test, q_test)
        r0 = 1
        while W_t ** r0 <= C_t:
            r0 += 1
        t0 = (mu_t * ((C_t * pow(mu_t, -1, W_t ** r0)) % (W_t ** r0)) - C_t) // (W_t ** r0)
        d_t = mu_t // math.gcd(t0, mu_t)
        per = _mult_order(W_t, d_t)
        ts = [(mu_t * ((C_t * pow(mu_t, -1, W_t ** (r0 + j))) % (W_t ** (r0 + j))) - C_t) // (W_t ** (r0 + j)) for j in range(per + 1)]
        assert ts[per] == ts[0] and all(ts[j] != ts[0] for j in range(1, per))
        if (W_t * ts[0]) % mu_t != ts[1]:
            perm_twin_caught = True
    assert perm_twin_caught
    print(f"all-scope Collatz continuation: {total} (word,q,r) cases exact, 0 fail; {cyc} integer-cycle equalities (Delta_r=0).")
    print("CLAIM A (Delta_r = t_r * sum W^{r-1-j} M^j): PASS")
    print("CLAIM B (sgn Delta_r = sgn t_r): PASS")
    print("CLAIM C (W^r > qC => t_r>=0 => Delta_r>=0, =0 iff integer cycle): PASS")
    print("CLAIM D (u_r runs w^r under 3x+q and lands on v_r): PASS")
    print(f"CLAIM E (t_(r+1) = (t_r + mu d_r)/W with d_r = -t_r/mu mod W; a wrong digit breaks it): PASS on {recur} steps")
    print("CLAIM F (W^r > qC => t_(r+1) == W^{-1} t_r mod mu permutation with exact cycle period ord_{mu/gcd}(W)): PASS")

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("verify_allscope_collatz.py: refusing to run under python -O; its checks are assert statements.")
    check()
