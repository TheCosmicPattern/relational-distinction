import ResidualObstruction.ObstructionCalculus

namespace ResidualObstruction

/-!
# Theorem T: Nonnegative-Weight Congruence Transfer

Self-contained Lean 4 core formalization (no Mathlib, zero `sorry`).

The theorem is stated at one vector: for `A = sum_{i < m} w_i T_i^* B T_i`, `q i` is the value of the
`i`-th congruence `T_i^* B T_i` there, so `sum w_i q_i` is the value of `A`.  Positivity, the witness and
the magnitude bound are then statements about a nonnegative combination of integers.
-/

theorem sumRange_nonneg (n : Nat) (f : Nat -> Int) (hf : ∀ i, i < n -> f i ≥ 0) :
    sumRange n f ≥ 0 := by
  induction n with
  | zero =>
      simp [sumRange]
  | succ k ih =>
      simp [sumRange]
      have hk := ih (fun i hi => hf i (Nat.lt_succ_of_lt hi))
      have hlast := hf k (Nat.lt_succ_self k)
      omega

theorem sumRange_le_sumNat (n : Nat) (f g : Nat -> Int) (h : ∀ i, i < n -> f i ≤ g i) :
    sumRange n f ≤ sumRange n g := by
  induction n with
  | zero =>
      simp [sumRange]
  | succ k ih =>
      simp [sumRange]
      have hk := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
      have hlast := h k (Nat.lt_succ_self k)
      omega

theorem sumRange_mul_const (n : Nat) (f : Nat -> Int) (c : Int) :
    sumRange n (fun i => f i * c) = sumRange n f * c := by
  induction n with
  | zero =>
      simp [sumRange]
  | succ k ih =>
      simp [sumRange, ih, Int.add_mul]

/-- Theorem T (truth): Positivity transfer across nonnegative congruence `A = sum_{i < m} w_i Q_i`. -/
theorem theorem_T_positivity_transfer (m : Nat) (w q : Nat -> Int)
    (hw : ∀ i, i < m -> w i ≥ 0)
    (hq : ∀ i, i < m -> q i ≥ 0) :
    sumRange m (fun i => w i * q i) ≥ 0 := by
  apply sumRange_nonneg
  intro i hi
  exact Int.mul_nonneg (hw i hi) (hq i hi)

/-- Theorem T (witness): Constructive witness transfer (contrapositive):
    if `sum_{i < m} w_i * q_i < 0` with `w_i >= 0`, then some `i < m` has `w_i > 0` and `q_i < 0`. -/
theorem theorem_T_witness_transfer (m : Nat) (w q : Nat -> Int)
    (hw : ∀ i, i < m -> w i ≥ 0)
    (hneg : sumRange m (fun i => w i * q i) < 0) :
    ∃ i, i < m ∧ w i > 0 ∧ q i < 0 := by
  induction m with
  | zero =>
      simp [sumRange] at hneg
  | succ k ih =>
      simp [sumRange] at hneg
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
        have hprev : sumRange k (fun i => w i * q i) < 0 := by omega
        rcases ih (fun i hi => hw i (Nat.lt_succ_of_lt hi)) hprev with ⟨i, hi, hwi, hqi⟩
        exact ⟨i, Nat.lt_succ_of_lt hi, hwi, hqi⟩

theorem all_zero_of_sum_zero (n : Nat) (w : Nat -> Int)
    (hw : ∀ i, i < n -> w i ≥ 0) (hs : sumRange n w = 0) :
    ∀ i, i < n -> w i = 0 := by
  induction n with
  | zero => intro i hi; omega
  | succ k ih =>
      simp [sumRange] at hs
      have hk := sumRange_nonneg k w (fun i hi => hw i (Nat.lt_succ_of_lt hi))
      have hlast := hw k (Nat.lt_succ_self k)
      intro i hi
      by_cases hik : i = k
      · subst hik; omega
      · exact ih (fun j hj => hw j (Nat.lt_succ_of_lt hj)) (by omega) i (by omega)

theorem sumRange_zero_of_all_zero (n : Nat) (f : Nat -> Int)
    (hf : ∀ i, i < n -> f i = 0) :
    sumRange n f = 0 := by
  induction n with
  | zero => rfl
  | succ k ih =>
      simp [sumRange]
      rw [ih (fun i hi => hf i (Nat.lt_succ_of_lt hi)), hf k (Nat.lt_succ_self k)]
      rfl

/-- Theorem T (magnitude): if `sum_{i < m} w_i <= W_tot` with `w_i >= 0` and
    `sum_{i < m} w_i * q_i <= -eps < 0`, then some `i < m` has `w_i > 0` and `W_tot * q_i <= -eps`. -/
theorem theorem_T_magnitude_bound (m : Nat) (w q : Nat -> Int) (W_tot eps : Int)
    (hw : ∀ i, i < m -> w i ≥ 0)
    (hW : sumRange m w ≤ W_tot)
    (heps : eps > 0)
    (hneg : sumRange m (fun i => w i * q i) ≤ -eps) :
    ∃ i, i < m ∧ w i > 0 ∧ W_tot * q i ≤ -eps := by
  have hsum_nonneg : sumRange m w ≥ 0 := sumRange_nonneg m w hw
  have hW_nonneg : W_tot ≥ 0 := by omega
  by_cases hex : ∃ i, i < m ∧ w i > 0 ∧ W_tot * q i ≤ -eps
  · exact hex
  · exfalso
    have hR : sumRange m (fun i => w i * (W_tot * q i)) = sumRange m (fun i => w i * q i) * W_tot := by
      have heq : (fun i => w i * (W_tot * q i)) = (fun i => (w i * q i) * W_tot) := by
        funext i
        rw [Int.mul_comm W_tot (q i), Int.mul_assoc]
      rw [heq, sumRange_mul_const]
    have h1 : sumRange m (fun i => w i * q i) * W_tot ≤ (-eps) * W_tot :=
      Int.mul_le_mul_of_nonneg_right hneg hW_nonneg
    have hw_pos_sum : sumRange m w > 0 := by
      by_cases hs0 : sumRange m w = 0
      · have hzero : ∀ i, i < m -> w i = 0 := all_zero_of_sum_zero m w hw hs0
        have hsum0 : sumRange m (fun i => w i * q i) = 0 := by
          apply sumRange_zero_of_all_zero
          intro i hi
          rw [hzero i hi, Int.zero_mul]
        omega
      · omega
    have hpt_strict : sumRange m (fun i => w i * (W_tot * q i)) ≥ sumRange m (fun i => w i * (-eps + 1)) := by
      apply sumRange_le_sumNat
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
    rw [hR, sumRange_mul_const m w (-eps + 1)] at hpt_strict
    have h2 : sumRange m w * (-eps + 1) > sumRange m w * (-eps) := by
      rw [Int.mul_add, Int.mul_one]
      omega
    have h3 : sumRange m w * (-eps) ≥ W_tot * (-eps) := by
      have : (W_tot - sumRange m w) * eps ≥ 0 := Int.mul_nonneg (by omega) (by omega)
      rw [Int.sub_mul] at this
      have hcomm1 : sumRange m w * (-eps) = -(sumRange m w * eps) := Int.mul_neg _ _
      have hcomm2 : W_tot * (-eps) = -(W_tot * eps) := Int.mul_neg _ _
      omega
    have hcomm3 : (-eps) * W_tot = W_tot * (-eps) := Int.mul_comm _ _
    omega

end ResidualObstruction
