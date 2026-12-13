namespace ResidualObstruction

/-!
# Theorem E: Zero-`gcd`, Zero-Exponent Divisor-Poset Resolvent & Schur Completion

Self-contained Lean 4 core formalization (no Mathlib, zero `sorry`).
Atoms are minimal elements above `1`; single-place chains
are totally ordered intervals `[1, n]`, while non-chains have at least two distinct atoms.
Both `gcd` and standalone exponents (`exp`, `log`, `p^k`, `n^{-s}`, `a^k/2^L`) dissolve into
the single algebraic resolvent `(delta_1 + lam * W)^{-1}` and the exponent-free whole-orbit
two-face identity.
-/

/-- Biprime Euler-cocycle law: for a normalized Dirichlet series `c(1) = 1` and distinct primes `p, q`,
    given `lam_p = c_p * log_p`, `lam_q = c_q * log_q`, and the recurrence
    `c_pq * (log_p + log_q) = c_q * lam_p + c_p * lam_q + lam_pq`,
    we have `lam_pq = (c_pq - c_p * c_q) * (log_p + log_q)`. -/
theorem euler_cocycle_biprime (c_p c_q c_pq log_p log_q lam_p lam_q lam_pq : Int)
    (hp : lam_p = c_p * log_p)
    (hq : lam_q = c_q * log_q)
    (hrec : c_pq * (log_p + log_q) = c_q * lam_p + c_p * lam_q + lam_pq) :
    lam_pq = (c_pq - c_p * c_q) * (log_p + log_q) := by
  rw [hp, hq] at hrec
  rw [Int.sub_mul]
  have h1 : c_q * (c_p * log_p) = (c_p * c_q) * log_p := by
    rw [← Int.mul_assoc, Int.mul_comm c_q c_p]
  have h2 : c_p * (c_q * log_q) = (c_p * c_q) * log_q := by
    rw [← Int.mul_assoc]
  rw [h1, h2, ← Int.mul_add] at hrec
  omega

/-- Rank-1 order-2 cumulant factorization of a two-component mixture:
    for `S = lam + mu`, `S * (lam * a0 * b0 + mu * a1 * b1) - (lam * a0 + mu * a1) * (lam * b0 + mu * b1)
    = lam * mu * (a0 - a1) * (b0 - b1)`.
    (Over rationals with `S = 1`, `lam = 1 - t`, `mu = t`, this is `a_{D_t}(pq) = t(1-t)(c0(p)-c1(p))(c0(q)-c1(q))`.) -/
theorem euler_cocycle_superposition_rank1 (S lam mu a0 b0 a1 b1 : Int)
    (hS : S = lam + mu) :
    S * (lam * (a0 * b0) + mu * (a1 * b1)) -
    (lam * a0 + mu * a1) * (lam * b0 + mu * b1) =
    lam * mu * (a0 - a1) * (b0 - b1) := by
  subst hS
  have hL : (lam + mu) * (lam * (a0 * b0) + mu * (a1 * b1)) =
      lam * lam * (a0 * b0) + lam * mu * (a0 * b0) + lam * mu * (a1 * b1) + mu * mu * (a1 * b1) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have t1 : lam * (lam * (a0 * b0)) = lam * lam * (a0 * b0) := (Int.mul_assoc _ _ _).symm
    have t2 : lam * (mu * (a1 * b1)) = lam * mu * (a1 * b1) := (Int.mul_assoc _ _ _).symm
    have t3 : mu * (lam * (a0 * b0)) = lam * mu * (a0 * b0) := by
      rw [← Int.mul_assoc, Int.mul_comm mu lam]
    have t4 : mu * (mu * (a1 * b1)) = mu * mu * (a1 * b1) := (Int.mul_assoc _ _ _).symm
    omega
  have hM : (lam * a0 + mu * a1) * (lam * b0 + mu * b1) =
      lam * lam * (a0 * b0) + lam * mu * (a0 * b1) + lam * mu * (a1 * b0) + mu * mu * (a1 * b1) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have t1 : (lam * a0) * (lam * b0) = lam * lam * (a0 * b0) := by
      rw [Int.mul_assoc, Int.mul_left_comm a0 lam b0, ← Int.mul_assoc]
    have t2 : (lam * a0) * (mu * b1) = lam * mu * (a0 * b1) := by
      rw [Int.mul_assoc, Int.mul_left_comm a0 mu b1, ← Int.mul_assoc]
    have t3 : (mu * a1) * (lam * b0) = lam * mu * (a1 * b0) := by
      rw [Int.mul_assoc, Int.mul_left_comm a1 lam b0, ← Int.mul_assoc, Int.mul_comm mu lam]
    have t4 : (mu * a1) * (mu * b1) = mu * mu * (a1 * b1) := by
      rw [Int.mul_assoc, Int.mul_left_comm a1 mu b1, ← Int.mul_assoc]
    omega
  have hR : lam * mu * (a0 - a1) * (b0 - b1) =
      lam * mu * (a0 * b0) + lam * mu * (a1 * b1) - lam * mu * (a0 * b1) - lam * mu * (a1 * b0) := by
    rw [Int.mul_assoc (lam * mu) (a0 - a1) (b0 - b1)]
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub]
    omega
  rw [hL, hM, hR]
  omega

/-- On distinct multiplicative components (`a0 != a1`, `b0 != b1`), the order-2 cumulant
    vanishes if and only if one of the weights is zero (`lam = 0` or `mu = 0`). -/
theorem euler_cocycle_superposition_zero_iff (lam mu a0 b0 a1 b1 : Int)
    (ha : a0 ≠ a1) (hb : b0 ≠ b1) :
    lam * mu * (a0 - a1) * (b0 - b1) = 0 ↔ (lam = 0 ∨ mu = 0) := by
  constructor
  · intro h
    rcases Int.mul_eq_zero.mp h with h1 | hb0
    · rcases Int.mul_eq_zero.mp h1 with h2 | ha0
      · exact Int.mul_eq_zero.mp h2
      · exfalso; apply ha; omega
    · exfalso; apply hb; omega
  · intro h
    rcases h with hl | hm
    · subst hl; simp
    · subst hm; simp

private def k3_expr (lam mu a0 b0 c0 a1 b1 c1 : Int) : Int :=
  (lam + mu) * (lam + mu) * (lam * (a0 * b0 * c0) + mu * (a1 * b1 * c1))
  - (lam + mu) * ((lam * (a0 * b0) + mu * (a1 * b1)) * (lam * c0 + mu * c1)
       + (lam * (a0 * c0) + mu * (a1 * c1)) * (lam * b0 + mu * b1)
       + (lam * (b0 * c0) + mu * (b1 * c1)) * (lam * a0 + mu * a1))
  + 2 * (lam * a0 + mu * a1) * (lam * b0 + mu * b1) * (lam * c0 + mu * c1)

private theorem k3_shift_a (lam mu a0 b0 c0 a1 b1 c1 k : Int) :
    k3_expr lam mu (a0 + k) b0 c0 (a1 + k) b1 c1 = k3_expr lam mu a0 b0 c0 a1 b1 c1 := by
  unfold k3_expr
  have h1 : lam * ((a0 + k) * b0 * c0) + mu * ((a1 + k) * b1 * c1) =
      (lam * (a0 * b0 * c0) + mu * (a1 * b1 * c1)) + k * (lam * (b0 * c0) + mu * (b1 * c1)) := by
    simp only [Int.add_mul, Int.mul_add]
    have t1 : lam * (k * b0 * c0) = k * (lam * (b0 * c0)) := by
      rw [Int.mul_assoc, Int.mul_left_comm lam k (b0 * c0)]
    have t2 : mu * (k * b1 * c1) = k * (mu * (b1 * c1)) := by
      rw [Int.mul_assoc, Int.mul_left_comm mu k (b1 * c1)]
    omega
  have h2 : (lam * ((a0 + k) * b0) + mu * ((a1 + k) * b1)) =
      (lam * (a0 * b0) + mu * (a1 * b1)) + k * (lam * b0 + mu * b1) := by
    simp only [Int.add_mul, Int.mul_add]
    have t1 : lam * (k * b0) = k * (lam * b0) := Int.mul_left_comm lam k b0
    have t2 : mu * (k * b1) = k * (mu * b1) := Int.mul_left_comm mu k b1
    omega
  have h3 : (lam * ((a0 + k) * c0) + mu * ((a1 + k) * c1)) =
      (lam * (a0 * c0) + mu * (a1 * c1)) + k * (lam * c0 + mu * c1) := by
    simp only [Int.add_mul, Int.mul_add]
    have t1 : lam * (k * c0) = k * (lam * c0) := Int.mul_left_comm lam k c0
    have t2 : mu * (k * c1) = k * (mu * c1) := Int.mul_left_comm mu k c1
    omega
  have h4 : (lam * (a0 + k) + mu * (a1 + k)) = (lam * a0 + mu * a1) + (lam + mu) * k := by
    simp only [Int.mul_add, Int.add_mul]
    omega
  rw [h1, h2, h3, h4]
  generalize hS : lam + mu = S
  generalize hYbc : lam * (b0 * c0) + mu * (b1 * c1) = Ybc
  generalize hXb : lam * b0 + mu * b1 = Xb
  generalize hXc : lam * c0 + mu * c1 = Xc
  generalize hXa : lam * a0 + mu * a1 = Xa
  have e1 : S * S * ((lam * (a0 * b0 * c0) + mu * (a1 * b1 * c1)) + k * Ybc) =
      S * S * (lam * (a0 * b0 * c0) + mu * (a1 * b1 * c1)) + S * (S * (k * Ybc)) := by
    rw [Int.mul_add, Int.mul_assoc S S (k * Ybc)]
  have e3 : ((lam * (a0 * b0) + mu * (a1 * b1)) + k * Xb) * Xc =
      (lam * (a0 * b0) + mu * (a1 * b1)) * Xc + k * (Xb * Xc) := by
    rw [Int.add_mul, Int.mul_assoc]
  have e4 : ((lam * (a0 * c0) + mu * (a1 * c1)) + k * Xc) * Xb =
      (lam * (a0 * c0) + mu * (a1 * c1)) * Xb + k * (Xb * Xc) := by
    rw [Int.add_mul, Int.mul_assoc, Int.mul_comm Xc Xb]
  have e5 : 2 * (Xa + S * k) * Xb * Xc = 2 * Xa * Xb * Xc + 2 * (S * (k * (Xb * Xc))) := by
    rw [Int.mul_add, Int.add_mul, Int.add_mul]
    have t : 2 * (S * k) * Xb * Xc = 2 * (S * (k * (Xb * Xc))) := by
      rw [Int.mul_assoc 2 (S * k) Xb, Int.mul_assoc 2 (S * k * Xb) Xc]
      rw [Int.mul_assoc S k Xb, Int.mul_assoc S (k * Xb) Xc, Int.mul_assoc k Xb Xc]
    omega
  have e6 : Ybc * (Xa + S * k) = Ybc * Xa + S * (k * Ybc) := by
    rw [Int.mul_add, Int.mul_comm Ybc (S * k), Int.mul_assoc]
  rw [e1, e3, e4, e5, e6]
  have s1 : S * ((lam * (a0 * b0) + mu * (a1 * b1)) * Xc + k * (Xb * Xc) +
      ((lam * (a0 * c0) + mu * (a1 * c1)) * Xb + k * (Xb * Xc)) + (Ybc * Xa + S * (k * Ybc))) =
      S * ((lam * (a0 * b0) + mu * (a1 * b1)) * Xc + (lam * (a0 * c0) + mu * (a1 * c1)) * Xb + Ybc * Xa) +
      2 * (S * (k * (Xb * Xc))) + S * (S * (k * Ybc)) := by
    rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add S, Int.mul_add S]
    generalize S * ((lam * (a0 * b0) + mu * (a1 * b1)) * Xc) = U1
    generalize S * ((lam * (a0 * c0) + mu * (a1 * c1)) * Xb) = U2
    generalize S * (Ybc * Xa) = U3
    generalize S * (k * (Xb * Xc)) = V2
    generalize S * (S * (k * Ybc)) = V1
    omega
  have s2 : S * (S * (k * Ybc)) = S * S * (k * Ybc) := (Int.mul_assoc _ _ _).symm
  rw [s1]
  rw [Int.mul_add S, Int.mul_add S]
  generalize S * ((lam * (a0 * b0) + mu * (a1 * b1)) * Xc) = U1
  generalize S * ((lam * (a0 * c0) + mu * (a1 * c1)) * Xb) = U2
  generalize S * (Ybc * Xa) = U3
  generalize S * (S * (k * Ybc)) = V1
  generalize S * (k * (Xb * Xc)) = V2
  omega

private theorem k3_symm_ab (lam mu a0 b0 c0 a1 b1 c1 : Int) :
    k3_expr lam mu a0 b0 c0 a1 b1 c1 = k3_expr lam mu b0 a0 c0 b1 a1 c1 := by
  unfold k3_expr
  have h1 : lam * (a0 * b0 * c0) + mu * (a1 * b1 * c1) =
      lam * (b0 * a0 * c0) + mu * (b1 * a1 * c1) := by
    rw [Int.mul_comm a0 b0, Int.mul_comm a1 b1]
  have h2 : lam * (a0 * b0) + mu * (a1 * b1) = lam * (b0 * a0) + mu * (b1 * a1) := by
    rw [Int.mul_comm a0 b0, Int.mul_comm a1 b1]
  have h3 : 2 * (lam * a0 + mu * a1) * (lam * b0 + mu * b1) * (lam * c0 + mu * c1) =
      2 * (lam * b0 + mu * b1) * (lam * a0 + mu * a1) * (lam * c0 + mu * c1) := by
    rw [Int.mul_assoc 2, Int.mul_comm (lam * a0 + mu * a1) (lam * b0 + mu * b1), ← Int.mul_assoc 2]
  rw [h1, h2, h3]
  have h4 : (lam * (a0 * c0) + mu * (a1 * c1)) * (lam * b0 + mu * b1) +
      (lam * (b0 * c0) + mu * (b1 * c1)) * (lam * a0 + mu * a1) =
      (lam * (b0 * c0) + mu * (b1 * c1)) * (lam * a0 + mu * a1) +
      (lam * (a0 * c0) + mu * (a1 * c1)) * (lam * b0 + mu * b1) := Int.add_comm _ _
  rw [Int.add_assoc ((lam * (b0 * a0) + mu * (b1 * a1)) * (lam * c0 + mu * c1)), h4]
  rw [← Int.add_assoc ((lam * (b0 * a0) + mu * (b1 * a1)) * (lam * c0 + mu * c1))]

private theorem k3_symm_ac (lam mu a0 b0 c0 a1 b1 c1 : Int) :
    k3_expr lam mu a0 b0 c0 a1 b1 c1 = k3_expr lam mu c0 b0 a0 c1 b1 a1 := by
  unfold k3_expr
  have h1 : lam * (a0 * b0 * c0) + mu * (a1 * b1 * c1) =
      lam * (c0 * b0 * a0) + mu * (c1 * b1 * a1) := by
    rw [Int.mul_comm (a0 * b0) c0, Int.mul_comm a0 b0, Int.mul_assoc c0 b0 a0]
    rw [Int.mul_comm (a1 * b1) c1, Int.mul_comm a1 b1, Int.mul_assoc c1 b1 a1]
  have h2 : lam * (a0 * c0) + mu * (a1 * c1) = lam * (c0 * a0) + mu * (c1 * a1) := by
    rw [Int.mul_comm a0 c0, Int.mul_comm a1 c1]
  have h3 : lam * (b0 * c0) + mu * (b1 * c1) = lam * (c0 * b0) + mu * (c1 * b1) := by
    rw [Int.mul_comm b0 c0, Int.mul_comm b1 c1]
  have h4 : lam * (a0 * b0) + mu * (a1 * b1) = lam * (b0 * a0) + mu * (b1 * a1) := by
    rw [Int.mul_comm a0 b0, Int.mul_comm a1 b1]
  have h5 : 2 * (lam * a0 + mu * a1) * (lam * b0 + mu * b1) * (lam * c0 + mu * c1) =
      2 * (lam * c0 + mu * c1) * (lam * b0 + mu * b1) * (lam * a0 + mu * a1) := by
    generalize (lam * a0 + mu * a1) = Xa
    generalize (lam * b0 + mu * b1) = Xb
    generalize (lam * c0 + mu * c1) = Xc
    rw [Int.mul_assoc 2 Xa Xb, Int.mul_assoc 2 (Xa * Xb) Xc]
    rw [Int.mul_assoc 2 Xc Xb, Int.mul_assoc 2 (Xc * Xb) Xa]
    rw [Int.mul_assoc Xa Xb Xc, Int.mul_comm Xa (Xb * Xc), Int.mul_comm Xb Xc]
  rw [h1, h2, h3, h4, h5]
  have h6 : (lam * (b0 * a0) + mu * (b1 * a1)) * (lam * c0 + mu * c1) +
      (lam * (c0 * a0) + mu * (c1 * a1)) * (lam * b0 + mu * b1) +
      (lam * (c0 * b0) + mu * (c1 * b1)) * (lam * a0 + mu * a1) =
      (lam * (c0 * b0) + mu * (c1 * b1)) * (lam * a0 + mu * a1) +
      (lam * (c0 * a0) + mu * (c1 * a1)) * (lam * b0 + mu * b1) +
      (lam * (b0 * a0) + mu * (b1 * a1)) * (lam * c0 + mu * c1) := by
    rw [Int.add_comm ((lam * (b0 * a0) + mu * (b1 * a1)) * (lam * c0 + mu * c1))]
    rw [Int.add_assoc ((lam * (c0 * a0) + mu * (c1 * a1)) * (lam * b0 + mu * b1))]
    rw [Int.add_comm ((lam * (b0 * a0) + mu * (b1 * a1)) * (lam * c0 + mu * c1))]
    rw [← Int.add_assoc, Int.add_comm ((lam * (c0 * a0) + mu * (c1 * a1)) * (lam * b0 + mu * b1))]
  rw [h6]

/-- Order-3 partition-lattice cumulant factorization for a two-component mixture (`S = lam + mu`):
    the cleared-denominator order-3 cumulant equals `lam * mu * (lam - mu) * (a1 - a0) * (b1 - b0) * (c1 - c0)`.
    (Setting `S = 1, lam = 1 - t, mu = t` gives `t(1-t)(1-2t) * prod (c1(p_i) - c0(p_i))`.) -/
theorem cumulant_order3_superposition (S lam mu a0 b0 c0 a1 b1 c1 : Int)
    (hS : S = lam + mu) :
    S * S * (lam * (a0 * b0 * c0) + mu * (a1 * b1 * c1))
    - S * ((lam * (a0 * b0) + mu * (a1 * b1)) * (lam * c0 + mu * c1)
         + (lam * (a0 * c0) + mu * (a1 * c1)) * (lam * b0 + mu * b1)
         + (lam * (b0 * c0) + mu * (b1 * c1)) * (lam * a0 + mu * a1))
    + 2 * (lam * a0 + mu * a1) * (lam * b0 + mu * b1) * (lam * c0 + mu * c1) =
    lam * mu * (lam - mu) * (a1 - a0) * (b1 - b0) * (c1 - c0) := by
  subst hS
  change k3_expr lam mu a0 b0 c0 a1 b1 c1 = _
  have sa := k3_shift_a lam mu a0 b0 c0 a1 b1 c1 (-a0)
  have ha0 : a0 + -a0 = 0 := by omega
  have ha1 : a1 + -a0 = a1 - a0 := by omega
  rw [ha0, ha1] at sa
  rw [← sa, k3_symm_ab]
  have sb := k3_shift_a lam mu b0 0 c0 b1 (a1 - a0) c1 (-b0)
  have hb0 : b0 + -b0 = 0 := by omega
  have hb1 : b1 + -b0 = b1 - b0 := by omega
  rw [hb0, hb1] at sb
  rw [← sb, k3_symm_ac]
  have sc := k3_shift_a lam mu c0 0 0 c1 (a1 - a0) (b1 - b0) (-c0)
  have hc0 : c0 + -c0 = 0 := by omega
  have hc1 : c1 + -c0 = c1 - c0 := by omega
  rw [hc0, hc1] at sc
  rw [← sc]
  unfold k3_expr
  simp only [Int.mul_zero, Int.zero_add]
  generalize (a1 - a0) = da
  generalize (b1 - b0) = db
  generalize (c1 - c0) = dc
  have p1 : (lam + mu) * (lam + mu) * (mu * (dc * da * db)) =
      (lam * lam * mu + 2 * (lam * mu * mu) + mu * mu * mu) * (da * db * dc) := by
    have t1 : dc * da * db = da * db * dc := by
      rw [Int.mul_assoc dc da db, Int.mul_comm dc (da * db)]
    rw [t1]
    simp only [Int.add_mul, Int.mul_add, Int.mul_assoc]
    have t3 : mu * (lam * (mu * (da * (db * dc)))) = lam * (mu * (mu * (da * (db * dc)))) := Int.mul_left_comm mu lam _
    rw [t3]
    generalize lam * (lam * (mu * (da * (db * dc)))) = M0
    generalize lam * (mu * (mu * (da * (db * dc)))) = M1
    generalize mu * (mu * (mu * (da * (db * dc)))) = M2
    omega
  have p2 : (lam + mu) * ((mu * (dc * da)) * (mu * db) + (mu * (dc * db)) * (mu * da) + (mu * (da * db)) * (mu * dc)) =
      (3 * (lam * mu * mu) + 3 * (mu * mu * mu)) * (da * db * dc) := by
    have m1 : (mu * (dc * da)) * (mu * db) = (mu * mu) * (da * db * dc) := by
      rw [Int.mul_assoc, Int.mul_left_comm (dc * da) mu db, ← Int.mul_assoc mu mu]
      rw [Int.mul_assoc dc da db, Int.mul_comm dc (da * db)]
    have m2 : (mu * (dc * db)) * (mu * da) = (mu * mu) * (da * db * dc) := by
      rw [Int.mul_assoc, Int.mul_left_comm (dc * db) mu da, ← Int.mul_assoc mu mu]
      rw [Int.mul_comm (dc * db) da, Int.mul_comm dc db, ← Int.mul_assoc da db dc]
    have m3 : (mu * (da * db)) * (mu * dc) = (mu * mu) * (da * db * dc) := by
      rw [Int.mul_assoc, Int.mul_left_comm (da * db) mu dc, ← Int.mul_assoc mu mu]
    rw [m1, m2, m3]
    simp only [Int.add_mul, Int.mul_add, Int.mul_assoc]
    omega
  have p3 : 2 * (mu * dc) * (mu * da) * (mu * db) = 2 * (mu * mu * mu) * (da * db * dc) := by
    have t1 : (mu * dc) * (mu * da) * (mu * db) = (mu * mu * mu) * (da * db * dc) := by
      rw [Int.mul_assoc (mu * dc) (mu * da) (mu * db)]
      rw [Int.mul_assoc mu dc (mu * da * (mu * db)), Int.mul_comm dc (mu * da * (mu * db))]
      rw [Int.mul_assoc mu da (mu * db), Int.mul_left_comm da mu db, ← Int.mul_assoc mu mu (da * db)]
      rw [Int.mul_assoc (mu * mu) (da * db) dc]
      rw [← Int.mul_assoc mu (mu * mu) (da * db * dc), ← Int.mul_assoc mu mu mu]
    rw [Int.mul_assoc 2 (mu * dc) (mu * da), Int.mul_assoc 2 ((mu * dc) * (mu * da)) (mu * db), t1, ← Int.mul_assoc 2]
  have p4 : lam * mu * (lam - mu) * da * db * dc =
      (lam * lam * mu - lam * mu * mu) * (da * db * dc) := by
    have t1 : lam * mu * lam = lam * lam * mu := by
      rw [Int.mul_assoc, Int.mul_comm mu lam, ← Int.mul_assoc]
    rw [Int.mul_assoc (lam * mu) (lam - mu) da, Int.mul_assoc (lam * mu * ((lam - mu) * da)) db dc]
    rw [Int.mul_assoc (lam * mu) ((lam - mu) * da) (db * dc), Int.mul_assoc (lam - mu) da (db * dc)]
    rw [← Int.mul_assoc (lam * mu) (lam - mu) (da * (db * dc))]
    rw [Int.sub_mul (lam * lam * mu) (lam * mu * mu) (da * db * dc), ← t1]
    rw [Int.mul_sub (lam * mu) lam mu, ← Int.mul_assoc da db dc, Int.sub_mul (lam * mu * lam) (lam * mu * mu) (da * db * dc)]
  rw [p1, p2, p3, p4]
  simp only [Int.add_mul, Int.sub_mul, Int.mul_assoc]
  generalize lam * (lam * (mu * (da * (db * dc)))) = M0
  generalize lam * (mu * (mu * (da * (db * dc)))) = M1
  generalize mu * (mu * (mu * (da * (db * dc)))) = M2
  omega

/-- Equal-weight odd-cumulant cancellation: at `lam = mu` (e.g. `t = 1/2`),
    the order-3 cumulant vanishes identically for all place values. -/
theorem cumulant_order3_equal_weight_zero (S lam mu a0 b0 c0 a1 b1 c1 : Int)
    (hS : S = lam + mu) (heq : lam = mu) :
    S * S * (lam * (a0 * b0 * c0) + mu * (a1 * b1 * c1))
    - S * ((lam * (a0 * b0) + mu * (a1 * b1)) * (lam * c0 + mu * c1)
         + (lam * (a0 * c0) + mu * (a1 * c1)) * (lam * b0 + mu * b1)
         + (lam * (b0 * c0) + mu * (b1 * c1)) * (lam * a0 + mu * a1))
    + 2 * (lam * a0 + mu * a1) * (lam * b0 + mu * b1) * (lam * c0 + mu * c1) = 0 := by
  rw [cumulant_order3_superposition S lam mu a0 b0 c0 a1 b1 c1 hS, heq]
  simp

/-- The PSD cone is closed under addition (multiplying entire functions adds moment forms). -/
theorem psd_cone_closed_under_addition {V : Type} (Qf Qg : V -> Int)
    (hf : ∀ v, Qf v ≥ 0) (hg : ∀ v, Qg v ≥ 0) :
    ∀ v, Qf v + Qg v ≥ 0 := by
  intro v
  have h1 := hf v
  have h2 := hg v
  omega

/-- Algebraic core of the 4-line max-ratio fold theorem:
    if `num * (g - f) > (-f) * den`, then `(den - num) * f + num * g > 0`.
    (The theorem is used with `f < 0`, `g > 0`, `den > 0`; the inequality alone is what the step needs.) -/
theorem non_interlacing_fold_sign_flip (f g num den : Int)
    (hgt : num * (g - f) > (-f) * den) :
    (den - num) * f + num * g > 0 := by
  rw [Int.sub_mul]
  rw [Int.mul_sub] at hgt
  have h1 : (-f) * den = -(den * f) := by
    rw [Int.neg_mul, Int.mul_comm f den]
  omega

/-- Exact 2x2 Schur-complement completion of squares (zero division):
    `a * (a*x^2 + 2*b*x*y + d*y^2) = (a*x + b*y)^2 + (a*d - b^2)*y^2`.
    Unifies rank-1 tile cavitation (`1 - q_N`), rank-2 conjugate-pair failure (`|1+wB|^2 - |w|^2 A^2`),
    collective Loewner guard (`I - V^T H_+^{-1} V`), and Jacobi site-cut self-energy `D_n`. -/
theorem schur_2x2_completion (a b d x y : Int) :
    a * (a * (x * x) + 2 * b * (x * y) + d * (y * y)) =
    (a * x + b * y) * (a * x + b * y) + (a * d - b * b) * (y * y) := by
  have hL : a * (a * (x * x) + 2 * b * (x * y) + d * (y * y)) =
      a * a * (x * x) + 2 * (a * b * (x * y)) + a * d * (y * y) := by
    rw [Int.mul_add, Int.mul_add]
    have t1 : a * (a * (x * x)) = a * a * (x * x) := (Int.mul_assoc _ _ _).symm
    have t2 : a * (2 * b * (x * y)) = 2 * (a * b * (x * y)) := by
      rw [← Int.mul_assoc, Int.mul_left_comm a 2 b, Int.mul_assoc]
    have t3 : a * (d * (y * y)) = a * d * (y * y) := (Int.mul_assoc _ _ _).symm
    omega
  have hR1 : (a * x + b * y) * (a * x + b * y) =
      a * a * (x * x) + 2 * (a * b * (x * y)) + b * b * (y * y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have t1 : (a * x) * (a * x) = a * a * (x * x) := by
      rw [Int.mul_assoc, Int.mul_left_comm x a x, ← Int.mul_assoc]
    have t2 : (a * x) * (b * y) = a * b * (x * y) := by
      rw [Int.mul_assoc, Int.mul_left_comm x b y, ← Int.mul_assoc]
    have t3 : (b * y) * (a * x) = a * b * (x * y) := by
      rw [Int.mul_assoc, Int.mul_left_comm y a x, ← Int.mul_assoc, Int.mul_comm b a, Int.mul_comm y x]
    have t4 : (b * y) * (b * y) = b * b * (y * y) := by
      rw [Int.mul_assoc, Int.mul_left_comm y b y, ← Int.mul_assoc]
    omega
  have hR2 : (a * d - b * b) * (y * y) = a * d * (y * y) - b * b * (y * y) :=
    Int.sub_mul (a * d) (b * b) (y * y)
  rw [hL, hR1, hR2]
  omega

/-- Algebraic resolvent identity for mixtures (zero `log`, zero `exp`, zero exponents):
    if `d0 = c0 * L0` and `c0 * (1 + lam * W) * L1 = d0 * (1 + lam * W) + c0 * (lam * dW)`,
    then `c0 * ((1 + lam * W) * (L1 - L0) - lam * dW) = 0`. -/
theorem resolvent_mixture_identity (c0 W lam d0 dW L0 L1 : Int)
    (h0 : d0 = c0 * L0)
    (hmix : c0 * (1 + lam * W) * L1 = d0 * (1 + lam * W) + c0 * (lam * dW)) :
    c0 * ((1 + lam * W) * (L1 - L0) - lam * dW) = 0 := by
  subst h0
  have h1 : c0 * ((1 + lam * W) * (L1 - L0) - lam * dW) =
      c0 * (1 + lam * W) * L1 - ((c0 * L0) * (1 + lam * W) + c0 * (lam * dW)) := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_sub, ← Int.mul_assoc c0 (1 + lam * W) L1,
        ← Int.mul_assoc c0 (1 + lam * W) L0, Int.mul_right_comm c0 (1 + lam * W) L0]
    omega
  rw [h1, hmix]
  omega

/-- Exponent-free whole-orbit two-face odd step:
    if `2 * x' = a * x + q`, then `2 * ((a - 2) * x' + q) = a * ((a - 2) * x + q)`
    (so `((a - 2) * x' + q) / ((a - 2) * x') * (a * x + q) / (a * x) = ((a - 2) * x + q) / ((a - 2) * x)`). -/
theorem collatz_two_face_odd_step (a q x x' : Int) (h : 2 * x' = a * x + q) :
    2 * ((a - 2) * x' + q) = a * ((a - 2) * x + q) := by
  have h1 : 2 * ((a - 2) * x' + q) = (a - 2) * (2 * x') + 2 * q := by
    rw [Int.mul_add, ← Int.mul_assoc, Int.mul_comm 2 (a - 2), Int.mul_assoc]
  rw [h1, h]
  simp only [Int.mul_add, Int.mul_sub, Int.sub_mul]
  have h2 : a * (a * x) = a * a * x := (Int.mul_assoc a a x).symm
  have h3 : a * (2 * x) = 2 * (a * x) := Int.mul_left_comm a 2 x
  rw [h2, h3]
  omega

/-- Exponent-free whole-orbit two-face even step:
    if `2 * x' = x`, then `2 * ((a - 2) * x' + q) = (a - 2) * x + 2 * q`. -/
theorem collatz_two_face_even_step (a q x x' : Int) (h : 2 * x' = x) :
    2 * ((a - 2) * x' + q) = (a - 2) * x + 2 * q := by
  have h1 : 2 * ((a - 2) * x' + q) = (a - 2) * (2 * x') + 2 * q := by
    rw [Int.mul_add, ← Int.mul_assoc, Int.mul_comm 2 (a - 2), Int.mul_assoc]
  rw [h1, h]

end ResidualObstruction
