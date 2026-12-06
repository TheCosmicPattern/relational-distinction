namespace ResidualObstruction

/-!
# Theorem T: Nonnegative-Weight Congruence Transfer

Self-contained Lean 4 core formalization (no Mathlib, zero `sorry`).
-/

def sumNat (n : Nat) (f : Nat -> Int) : Int :=
  match n with
  | 0 => 0
  | k + 1 => sumNat k f + f k

theorem sumNat_nonneg (n : Nat) (f : Nat -> Int) (hf : ∀ i, i < n -> f i ≥ 0) :
    sumNat n f ≥ 0 := by
  induction n with
  | zero =>
      simp [sumNat]
  | succ k ih =>
      simp [sumNat]
      have hk := ih (fun i hi => hf i (Nat.lt_succ_of_lt hi))
      have hlast := hf k (Nat.lt_succ_self k)
      omega

theorem sumNat_le_sumNat (n : Nat) (f g : Nat -> Int) (h : ∀ i, i < n -> f i ≤ g i) :
    sumNat n f ≤ sumNat n g := by
  induction n with
  | zero =>
      simp [sumNat]
  | succ k ih =>
      simp [sumNat]
      have hk := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
      have hlast := h k (Nat.lt_succ_self k)
      omega

theorem sumNat_mul_const (n : Nat) (f : Nat -> Int) (c : Int) :
    sumNat n (fun i => f i * c) = sumNat n f * c := by
  induction n with
  | zero =>
      simp [sumNat]
  | succ k ih =>
      simp [sumNat, ih, Int.add_mul]

/-- Theorem T(a): Positivity transfer across nonnegative congruence `A = sum_{i < m} w_i Q_i`. -/
theorem theorem_T_positivity_transfer (m : Nat) (w q : Nat -> Int)
    (hw : ∀ i, i < m -> w i ≥ 0)
    (hq : ∀ i, i < m -> q i ≥ 0) :
    sumNat m (fun i => w i * q i) ≥ 0 := by
  apply sumNat_nonneg
  intro i hi
  exact Int.mul_nonneg (hw i hi) (hq i hi)

/-- Theorem T(b): Constructive witness transfer (contrapositive):
    if `sum_{i < m} w_i * q_i < 0` with `w_i >= 0`, then some `i < m` has `w_i > 0` and `q_i < 0`. -/
theorem theorem_T_witness_transfer (m : Nat) (w q : Nat -> Int)
    (hw : ∀ i, i < m -> w i ≥ 0)
    (hneg : sumNat m (fun i => w i * q i) < 0) :
    ∃ i, i < m ∧ w i > 0 ∧ q i < 0 := by
  induction m with
  | zero =>
      simp [sumNat] at hneg
  | succ k ih =>
      simp [sumNat] at hneg
      by_cases hlast : w k > 0 ∧ q k < 0
      · exact ⟨k, Nat.lt_succ_self k, hlast⟩
      · have hprod : w k * q k ≥ 0 := by
          have hwk := hw k (Nat.lt_succ_self k)
          by_cases hpos : w k > 0
          · have hqnonneg : q k ≥ 0 := by
              by_cases hqlt : q k < 0
              · exact False.elim (hlast ⟨hpos, hqlt⟩)
              · omega
            exact Int.mul_nonneg hwk hqnonneg
          · have hw0 : w k = 0 := by omega
            rw [hw0, Int.zero_mul]
            omega
        have hprev : sumNat k (fun i => w i * q i) < 0 := by omega
        rcases ih (fun i hi => hw i (Nat.lt_succ_of_lt hi)) hprev with ⟨i, hi, hwi, hqi⟩
        exact ⟨i, Nat.lt_succ_of_lt hi, hwi, hqi⟩

theorem all_zero_of_sum_zero (n : Nat) (w : Nat -> Int)
    (hw : ∀ i, i < n -> w i ≥ 0) (hs : sumNat n w = 0) :
    ∀ i, i < n -> w i = 0 := by
  induction n with
  | zero => intro i hi; omega
  | succ k ih =>
      simp [sumNat] at hs
      have hk := sumNat_nonneg k w (fun i hi => hw i (Nat.lt_succ_of_lt hi))
      have hlast := hw k (Nat.lt_succ_self k)
      intro i hi
      by_cases hik : i = k
      · subst hik; omega
      · exact ih (fun j hj => hw j (Nat.lt_succ_of_lt hj)) (by omega) i (by omega)

theorem sumNat_zero_of_all_zero (n : Nat) (f : Nat -> Int)
    (hf : ∀ i, i < n -> f i = 0) :
    sumNat n f = 0 := by
  induction n with
  | zero => rfl
  | succ k ih =>
      simp [sumNat]
      rw [ih (fun i hi => hf i (Nat.lt_succ_of_lt hi)), hf k (Nat.lt_succ_self k)]
      rfl

/-- Theorem T(c): Magnitude bound: if `sum_{i < m} w_i <= W_tot` with `w_i >= 0` and
    `sum_{i < m} w_i * q_i <= -eps < 0`, then some `i < m` has `w_i > 0` and `W_tot * q_i <= -eps`. -/
theorem theorem_T_magnitude_bound (m : Nat) (w q : Nat -> Int) (W_tot eps : Int)
    (hw : ∀ i, i < m -> w i ≥ 0)
    (hW : sumNat m w ≤ W_tot)
    (heps : eps > 0)
    (hneg : sumNat m (fun i => w i * q i) ≤ -eps) :
    ∃ i, i < m ∧ w i > 0 ∧ W_tot * q i ≤ -eps := by
  -- Find minimum of `q i`? Even simpler: prove by contradiction!
  -- If for all `i < m`, `w i > 0 -> W_tot * q i > -eps`, wait: `W_tot * q i >= -eps + 1` implies
  -- `sum w_i * (W_tot * q_i) >= sum w_i * (-eps + 1)`? No, we need `sum w_i * (-eps) >= W_tot * (-eps)`.
  -- Since `eps > 0` and `sum w_i <= W_tot`, `W_tot >= sum w_i >= 0`.
  -- If for all `i < m` with `w i > 0`, `W_tot * q i > -eps`, then `W_tot * (w i * q i) >= w i * (-eps)`.
  have hsum_nonneg : sumNat m w ≥ 0 := sumNat_nonneg m w hw
  have hW_nonneg : W_tot ≥ 0 := by omega
  by_cases hex : ∃ i, i < m ∧ w i > 0 ∧ W_tot * q i ≤ -eps
  · exact hex
  · exfalso
    have hpt : ∀ i, i < m -> w i * (-eps) ≤ w i * (W_tot * q i) := by
      intro i hi
      have hwi := hw i hi
      by_cases hwpos : w i > 0
      · have hq : W_tot * q i > -eps := by
          by_cases hle : W_tot * q i ≤ -eps
          · exact False.elim (hex ⟨i, hi, hwpos, hle⟩)
          · omega
        exact Int.mul_le_mul_of_nonneg_left (by omega) hwi
      · have hw0 : w i = 0 := by omega
        rw [hw0, Int.zero_mul, Int.zero_mul]
        omega
    have hsum_le : sumNat m (fun i => w i * (-eps)) ≤ sumNat m (fun i => w i * (W_tot * q i)) :=
      sumNat_le_sumNat m _ _ hpt
    have hL : sumNat m (fun i => w i * (-eps)) = sumNat m w * (-eps) :=
      sumNat_mul_const m w (-eps)
    have hR : sumNat m (fun i => w i * (W_tot * q i)) = sumNat m (fun i => w i * q i) * W_tot := by
      have heq : (fun i => w i * (W_tot * q i)) = (fun i => (w i * q i) * W_tot) := by
        funext i
        rw [Int.mul_comm W_tot (q i), Int.mul_assoc]
      rw [heq, sumNat_mul_const]
    rw [hL, hR] at hsum_le
    have h1 : sumNat m (fun i => w i * q i) * W_tot ≤ (-eps) * W_tot :=
      Int.mul_le_mul_of_nonneg_right hneg hW_nonneg
    -- Now `sumNat m w * (-eps) <= (-eps) * W_tot = W_tot * (-eps)`.
    -- Wait: if `sumNat m w < W_tot`, `sumNat m w * (-eps) > W_tot * (-eps)` since `eps > 0`!
    -- Wait: what if `sumNat m w = W_tot`? Then `hsum_le` could be equality if `W_tot * q i = -eps`?
    -- No! We assumed `¬ (W_tot * q i <= -eps)`, so `W_tot * q i >= -eps + 1`!
    -- Let's use `W_tot * q i >= -eps + 1` directly!
    -- Wait: if `sum w_i = 0`, then `sum w_i * q_i = 0`, contradicting `<= -eps < 0`!
    have hw_pos_sum : sumNat m w > 0 := by
      by_cases hs0 : sumNat m w = 0
      · have hzero : ∀ i, i < m -> w i = 0 := all_zero_of_sum_zero m w hw hs0
        have hsum0 : sumNat m (fun i => w i * q i) = 0 := by
          apply sumNat_zero_of_all_zero
          intro i hi
          rw [hzero i hi, Int.zero_mul]
        omega
      · omega
    have hpt_strict : sumNat m (fun i => w i * (W_tot * q i)) ≥ sumNat m (fun i => w i * (-eps + 1)) := by
      apply sumNat_le_sumNat
      intro i hi
      have hwi := hw i hi
      by_cases hwpos : w i > 0
      · have hq : W_tot * q i ≥ -eps + 1 := by
          by_cases hle : W_tot * q i ≤ -eps
          · exact False.elim (hex ⟨i, hi, hwpos, hle⟩)
          · omega
        exact Int.mul_le_mul_of_nonneg_left hq hwi
      · have hw0 : w i = 0 := by omega
        rw [hw0, Int.zero_mul, Int.zero_mul]
        omega
    rw [hR, sumNat_mul_const m w (-eps + 1)] at hpt_strict
    have h2 : sumNat m w * (-eps + 1) > sumNat m w * (-eps) := by
      rw [Int.mul_add, Int.mul_one]
      omega
    have h3 : sumNat m w * (-eps) ≥ W_tot * (-eps) := by
      have : (W_tot - sumNat m w) * eps ≥ 0 := Int.mul_nonneg (by omega) (by omega)
      rw [Int.sub_mul] at this
      have hcomm1 : sumNat m w * (-eps) = -(sumNat m w * eps) := Int.mul_neg _ _
      have hcomm2 : W_tot * (-eps) = -(W_tot * eps) := Int.mul_neg _ _
      omega
    have hcomm3 : (-eps) * W_tot = W_tot * (-eps) := Int.mul_comm _ _
    omega

end ResidualObstruction
