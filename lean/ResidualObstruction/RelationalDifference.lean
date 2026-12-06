namespace ResidualObstruction

/-!
# Relational Difference Reading: 3-Point Reconstruction, Even-Multiplier Unit Modulus, & Toeplitz Pair Minor

Self-contained Lean 4 core formalization (no Mathlib, zero `sorry`).
Cleared-denominator integer algebraic core of the relational difference reading on the
translated explicit-formula sum `S(t)` (`Theorem E(d)`):
1. `diff012_reconstruct_lo` / `diff012_reconstruct_hi`: exact 3-point reconstruction from `(D0, D1, D2)` (`D0 = B`).
2. `even_multiplier_unit_modulus`: `cosh(hw) = 1` forces `e^{hw} = 1` and `|e^{hw}|^2 = 1` (`Re w = 0`),
   so `M_2(w) = 2(cosh(hw) - 1)/h^2` has no off-line frequency in its kernel.
3. `skew_joint_null_unit`, `skew_m2_cubic_factorization`, `skew_m2_off_unit_witness`: for skew offsets `h + k ≠ 0`, `M_1 = M_2 = 0` forces unit modulus while `h : k = 1 : 2` exhibits off-unit `u = -2`.
4. `diff2_constant_annihilated`, `diff2_additive`, `toeplitz_2x2_pair_minor`, `toeplitz_online_2x2_psd`, and `chain_nonchain_split_exact`: conductor annihilation, decomposition linearity, exact `2x2` reflection-pair minor, on-line PSD counterpart, and multiplicative non-chain vanishing (cf. `EulerCocycle.lean`).
-/

/-- Cleared-denominator 3-point reconstruction (lower flank):
    `2*(h+k)*D0 - 2*h*(k+h)*D1 + h*k*(h+k)*D2 = 2*(h+k)*A`
    where `(h+k)*D1 = C - A` and `h*k*(h+k)*D2 = 2*(h*(C - B) - k*(B - A))`. -/
theorem diff012_reconstruct_lo (A B C h k : Int) :
    2 * (h + k) * B - 2 * h * (C - A) + 2 * (h * (C - B) - k * (B - A)) = 2 * (h + k) * A := by
  simp only [Int.add_mul, Int.mul_add, Int.mul_sub, Int.mul_assoc]
  omega

/-- Cleared-denominator 3-point reconstruction (upper flank):
    `2*(h+k)*D0 + 2*k*(k+h)*D1 + h*k*(h+k)*D2 = 2*(h+k)*C`. -/
theorem diff012_reconstruct_hi (A B C h k : Int) :
    2 * (h + k) * B + 2 * k * (C - A) + 2 * (h * (C - B) - k * (B - A)) = 2 * (h + k) * C := by
  simp only [Int.add_mul, Int.mul_add, Int.mul_sub, Int.mul_assoc]
  omega

/-- Algebraic core of `cosh(z) = 1 => exp(z) = 1` and `|exp(z)|^2 = 1`:
    with `z_1 = (a + i b) / D` and `z_2 = (c + i d) / D` satisfying
    `z_1 + z_2 = 2` and `z_1 * z_2 = 1` (cleared denominator `D`),
    `(z_1 - 1)^2 = 0`, forcing `a = D`, `b = 0`, and `a^2 + b^2 = D^2`. -/
theorem even_multiplier_unit_modulus (a b c d D : Int)
    (hsum_r : a + c = 2 * D)
    (hsum_i : b + d = 0)
    (hprod_r : a * c - b * d = D * D)
    (hprod_i : a * d + b * c = 0) :
    a = D ∧ b = 0 ∧ a * a + b * b = D * D := by
  have hc : c = 2 * D - a := by omega
  have hd : d = -b := by omega
  rw [hc, hd] at hprod_r hprod_i
  have him : 2 * b * (D - a) = 0 := by
    have h1 : a * (-b) + b * (2 * D - a) = 2 * b * (D - a) := by
      rw [Int.mul_neg, Int.mul_sub]
      have t1 : b * (2 * D) = 2 * b * D := by
        rw [← Int.mul_assoc, Int.mul_comm b 2]
      have t2 : -(a * b) + (2 * b * D - b * a) = 2 * b * D - 2 * (b * a) := by
        rw [Int.mul_comm a b]
        omega
      have t3 : 2 * b * (D - a) = 2 * b * D - 2 * (b * a) := by
        rw [Int.mul_sub, Int.mul_assoc 2 b a]
      omega
    omega
  have hre : (a - D) * (a - D) - b * b = 0 := by
    have h2 : a * (2 * D - a) - b * (-b) - D * D = -((a - D) * (a - D) - b * b) := by
      rw [Int.mul_sub, Int.mul_neg, Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have t1 : a * (2 * D) = 2 * (a * D) := Int.mul_left_comm a 2 D
      have t2 : D * a = a * D := Int.mul_comm D a
      omega
    have h4 : a * (2 * D - a) - b * (-b) - D * D = 0 := by omega
    rw [h2] at h4
    omega
  have hdisj : b = 0 ∨ a = D := by
    rcases Int.mul_eq_zero.mp him with h2b | hda
    · rcases Int.mul_eq_zero.mp h2b with h2 | hb
      · omega
      · exact Or.inl hb
    · exact Or.inr (by omega)
  rcases hdisj with hb | ha
  · subst hb
    have ha2 : (a - D) * (a - D) = 0 := by simpa using hre
    have had : a - D = 0 := by
      rcases Int.mul_eq_zero.mp ha2 with h | h <;> exact h
    have ha : a = D := by omega
    subst ha
    exact ⟨rfl, rfl, by simp⟩
  · subst ha
    have hb2 : b * b = 0 := by simpa using hre
    have hb : b = 0 := by
      rcases Int.mul_eq_zero.mp hb2 with h | h <;> exact h
    subst hb
    exact ⟨rfl, rfl, by simp⟩

/-- For skew steps `h + k ≠ 0`, the joint null `M_1 = M_2 = 0`
    (`e^{kw} - e^{-hw} = 0` and `(e^{kw} - 1)/k - (1 - e^{-hw})/h = 0`, cleared denominator `D`)
    forces `e^{kw} = e^{-hw} = 1` (`Re w = 0`). -/
theorem skew_joint_null_unit (h k zr zi wr wi D : Int)
    (hhk : h + k ≠ 0)
    (hm1_r : zr - wr = 0)
    (hm1_i : zi - wi = 0)
    (hm2_r : h * (zr - D) - k * (D - wr) = 0)
    (hm2_i : h * zi - k * (-wi) = 0) :
    zr = D ∧ zi = 0 ∧ wr = D ∧ wi = 0 := by
  have hwr : wr = zr := by omega
  have hwi : wi = zi := by omega
  rw [hwr] at hm2_r
  rw [hwi] at hm2_i
  have hr_fac : (h + k) * (zr - D) = 0 := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub] at *
    have t1 : k * (D - zr) = -(k * (zr - D)) := by
      rw [Int.mul_sub, Int.mul_sub]
      omega
    omega
  have hi_fac : (h + k) * zi = 0 := by
    rw [Int.add_mul]
    rw [Int.mul_neg] at hm2_i
    omega
  have hzr : zr = D := by
    rcases Int.mul_eq_zero.mp hr_fac with h0 | h1
    · exact absurd h0 hhk
    · omega
  have hzi : zi = 0 := by
    rcases Int.mul_eq_zero.mp hi_fac with h0 | h1
    · exact absurd h0 hhk
    · exact h1
  exact ⟨hzr, hzi, by omega, by omega⟩

/-- Exact cleared-denominator 2x2 Toeplitz reflection-pair minor identity:
    with `c = cosh(x*delta)*D`, `s = sinh(x*delta)*D` satisfying `c^2 - s^2 = D^2`,
    and `e_pair(0)*D = 2*m*pr*D`, `|e_pair(delta)|^2 = 4*m^2*(c^2*pr^2 + s^2*pi^2)`,
    the 2x2 minor `e_pair(0)^2 - |e_pair(delta)|^2` equals `-4 * m^2 * s^2 * (pr^2 + pi^2)`. -/
theorem toeplitz_2x2_pair_minor (m pr pi c s D : Int)
    (hcs : c * c - s * s = D * D) :
    (2 * m * pr) * (2 * m * pr) * (D * D) - 4 * (m * m) * (c * c * (pr * pr) + s * s * (pi * pi)) =
    -(4 * (m * m) * (s * s) * (pr * pr + pi * pi)) := by
  rw [← hcs]
  have h1 : (2 * m * pr) * (2 * m * pr) = 4 * (m * m) * (pr * pr) := by
    rw [Int.mul_assoc 2 m pr, Int.mul_left_comm (2 * (m * pr)) 2 (m * pr)]
    rw [Int.mul_assoc 2 (m * pr) (m * pr), ← Int.mul_assoc 2 2 ((m * pr) * (m * pr))]
    have h4 : (2 : Int) * 2 = 4 := rfl
    rw [h4]
    have hmp : (m * pr) * (m * pr) = (m * m) * (pr * pr) := by
      rw [Int.mul_assoc m pr (m * pr), Int.mul_left_comm pr m pr, ← Int.mul_assoc m m (pr * pr)]
    rw [hmp, Int.mul_assoc 4 (m * m) (pr * pr)]
  rw [h1]
  simp only [Int.mul_sub, Int.mul_add]
  have t1 : 4 * (m * m) * (pr * pr) * (c * c) = 4 * (m * m) * (c * c * (pr * pr)) := by
    rw [Int.mul_assoc (4 * (m * m)) (pr * pr) (c * c), Int.mul_comm (pr * pr) (c * c)]
  have t2 : 4 * (m * m) * (pr * pr) * (s * s) = 4 * (m * m) * (s * s) * (pr * pr) := by
    rw [Int.mul_assoc (4 * (m * m)) (pr * pr) (s * s), Int.mul_comm (pr * pr) (s * s), ← Int.mul_assoc]
  have t3 : 4 * (m * m) * (s * s * (pi * pi)) = 4 * (m * m) * (s * s) * (pi * pi) := by
    rw [Int.mul_assoc (4 * (m * m)) (s * s) (pi * pi)]
  rw [t1, t2, t3]
  omega

/-- Exact cubic factorization for skew `M_2 = 0` at `h : k = 1 : 2` (`u = e^{hw}`):
    `u^3 - 3u + 2 = (u - 1)^2 * (u + 2)`, exhibiting the off-unit root `u = -2`. -/
theorem skew_m2_cubic_factorization (u : Int) :
    u * u * u - 3 * u + 2 = (u - 1) * (u - 1) * (u + 2) := by
  have h1 : (u - 1) * (u - 1) = u * u - 2 * u + 1 := by
    rw [Int.sub_mul, Int.mul_sub]
    omega
  rw [h1, Int.mul_add, Int.add_mul, Int.sub_mul, Int.add_mul, Int.sub_mul]
  have t1 : u * u * 2 = 2 * (u * u) := Int.mul_comm (u * u) 2
  have t2 : 2 * u * u = 2 * (u * u) := Int.mul_assoc 2 u u
  have t3 : 2 * u * 2 = 4 * u := by
    rw [Int.mul_comm (2 * u) 2, ← Int.mul_assoc 2 2 u]
    rfl
  rw [t1, t2, t3]
  omega

/-- Explicit rational/integer off-unit witness (`u = -2`, `|u| = 2 != 1`) where a single
    skewed `M_2` (`h : k = 1 : 2`) vanishes while `M_1` (`u^3 - 1 = -9 ≠ 0`) catches it. -/
theorem skew_m2_off_unit_witness :
    ∃ u : Int, u * u * u - 3 * u + 2 = 0 ∧ u * u ≠ 1 ∧ u * u * u - 1 ≠ 0 :=
  ⟨-2, by decide⟩

/-- Exact conductor-shift / constant-offset annihilation by `D_2`:
    `h * c + k * c - (h + k) * c = 0`. -/
theorem diff2_constant_annihilated (h k c : Int) :
    h * c + k * c - (h + k) * c = 0 := by
  simp only [Int.add_mul]
  omega

/-- Exact linearity of the cleared-denominator `D_2` numerator
    `N2(f_-, f_0, f_+) = k * f_- + h * f_+ - (h + k) * f_0`
    on `S = R - A - P_chain - P_nonchain`. -/
theorem diff2_additive (h k r_m r_0 r_p a_m a_0 a_p pc_m pc_0 pc_p pn_m pn_0 pn_p : Int) :
    k * (r_m - a_m - pc_m - pn_m) + h * (r_p - a_p - pc_p - pn_p)
      - (h + k) * (r_0 - a_0 - pc_0 - pn_0) =
    (k * r_m + h * r_p - (h + k) * r_0)
      - (k * a_m + h * a_p - (h + k) * a_0)
      - (k * pc_m + h * pc_p - (h + k) * pc_0)
      - (k * pn_m + h * pn_p - (h + k) * pn_0) := by
  simp only [Int.mul_sub, Int.add_mul]
  omega

/-- On-line `2x2` Toeplitz PSD counterpart to `toeplitz_2x2_pair_minor`:
    for `c = cos(gamma * delta) * D`, `s = sin(gamma * delta) * D` with `c^2 + s^2 = D^2`,
    `(m * D)^2 - (m * c)^2 = (m * s)^2 ≥ 0`. -/
theorem toeplitz_online_2x2_psd (m c s D : Int)
    (hcs : c * c + s * s = D * D) :
    (m * D) * (m * D) - (m * c) * (m * c) = (m * s) * (m * s) ∧ 0 ≤ (m * s) * (m * s) := by
  have h1 : (m * D) * (m * D) = (m * m) * (D * D) := by
    rw [Int.mul_assoc m D (m * D), Int.mul_left_comm D m D, ← Int.mul_assoc m m (D * D)]
  have h2 : (m * c) * (m * c) = (m * m) * (c * c) := by
    rw [Int.mul_assoc m c (m * c), Int.mul_left_comm c m c, ← Int.mul_assoc m m (c * c)]
  have h3 : (m * s) * (m * s) = (m * m) * (s * s) := by
    rw [Int.mul_assoc m s (m * s), Int.mul_left_comm s m s, ← Int.mul_assoc m m (s * s)]
  have heq : (m * D) * (m * D) - (m * c) * (m * c) = (m * s) * (m * s) := by
    rw [h1, h2, h3, ← hcs, Int.mul_add]
    omega
  have hnn : 0 ≤ (m * s) * (m * s) := by
    rcases Int.le_total (m * s) 0 with h | h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
    · exact Int.mul_nonneg h h
  exact ⟨heq, hnn⟩

/-- Exact non-chain vanishing for multiplicative `c` (`c_{pq} = cp * cq`) and
    additive derivation `theta_{pq} = tp + tq`: `(cp * cq)*(tp + tq) - (cp * tp)*cq - cp*(cq * tq) = 0`. -/
theorem chain_nonchain_split_exact (cp cq tp tq : Int) :
    (cp * cq) * (tp + tq) - (cp * tp) * cq - cp * (cq * tq) = 0 := by
  rw [Int.mul_add]
  have t1 : (cp * cq) * tp = (cp * tp) * cq := by
    rw [Int.mul_assoc cp cq tp, Int.mul_comm cq tp, ← Int.mul_assoc cp tp cq]
  have t2 : (cp * cq) * tq = cp * (cq * tq) := Int.mul_assoc cp cq tq
  rw [t1, t2]
  omega

end ResidualObstruction
