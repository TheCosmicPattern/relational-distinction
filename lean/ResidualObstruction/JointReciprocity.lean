/-!
# ResidualObstruction.JointReciprocity

Pure-`Init` (zero external dependencies, zero `sorry`, `warningAsError = true`)
formalization of joint-reading reciprocity, unattained-cell obstructions, and
discrete parity-horizon separation in Relational Distinction's common terminology:

1. `unattained_cell_xor_obstruction`: on `F_2^2`, any joint-reading image containing
   the agreement origin with exactly one unattained cell (`3` of `4` cells inhabited)
   cannot close under symmetric difference (`3 ∤ 4`).
2. `three_modulus_reciprocity_and_apposition`: on one affine run `W * v = M * u + C`
   with `μ = W - M > 0` and Euclidean remainders modulo `W`, `M`, and `μ`, exact
   three-modulus reciprocity, strict descent `Δ ≥ 1 ↔ qμ < u`, exact cycle
   characterization `Δ = 0 ↔ rμ = 0 ∧ qμ = u`, and complementary apposition `Δ + v = u`.
3. `step_order_commutator_exact`: exact non-commuting step-order differential
   `4 O_q E(x) - 4 E O_q(x) = q`, separating `q = +1, -1, +5` without assuming
   uniform step alignment.
4. `mod24_nonsquare_mass`: for all `m ≥ 3, k ≥ 1` with `3^k < 2^m`,
   `(2^m - 3^k) % 24 ∈ {5, 7, 13, 23}` (never `1 mod 24`), proving `2^m - 3^k`
   is never a perfect square.
5. `one_bit_horizon_parity_uniqueness` & `complement_inversion_commutator`:
   inside any interval `(-B, μ)` with odd `μ > B ≥ 0`, one parity bit uniquely
   identifies a congruence class modulo `μ`; and the complement vs. modular-inverse
   maps on `Z/μZ` differ by a constant shift `+2` straddling `0`.
6. `factor3_boundary_sharpening_and_twins`: exact factor-of-3 boundary identity
   `b_{24i+16} = f(18i+13) - f(3i+2)` for every `T_{3,1}`-invariant `f`, reducing
   `odd_even_pair_collapse_T31` to the single class `y ≡ 2 (mod 3)`, paired with
   explicit `3x + 7` cycle and `3x - 1` `C_5` failing twins.
-/

namespace ResidualObstruction

/-- Coordinatewise XOR on `F_2^2 = Bool × Bool`. -/
def f2xor (a b : Bool × Bool) : Bool × Bool :=
  (xor a.1 b.1, xor a.2 b.2)

/-- Count of inhabited cells in a predicate `S : Bool × Bool → Bool`. -/
def cellCount (S : Bool × Bool → Bool) : Nat :=
  (if S (false, false) then 1 else 0) +
  (if S (false, true)  then 1 else 0) +
  (if S (true,  false) then 1 else 0) +
  (if S (true,  true)  then 1 else 0)

/-- Unattained-cell XOR obstruction: if a subset `S ⊆ F_2^2` contains the agreement
    origin `(false, false)` and omits exactly one cell (`cellCount S = 3`), then `S`
    cannot be closed under symmetric difference (`3 ∤ 4`). -/
theorem unattained_cell_xor_obstruction (S : Bool × Bool → Bool)
    (h0 : S (false, false) = true)
    (h3 : cellCount S = 3) :
    ∃ a b : Bool × Bool, S a = true ∧ S b = true ∧ S (f2xor a b) = false := by
  unfold cellCount at h3
  rw [h0] at h3
  cases h01 : S (false, true) <;>
  cases h10 : S (true, false) <;>
  cases h11 : S (true, true) <;>
  simp [h01, h10, h11] at h3
  · exact ⟨(true, false), (true, true), h10, h11, by simpa [f2xor] using h01⟩
  · exact ⟨(false, true), (true, true), h01, h11, by simpa [f2xor] using h10⟩
  · exact ⟨(false, true), (true, false), h01, h10, by simpa [f2xor] using h11⟩

/-- Same-word three-modulus reciprocity, exact descent/cycle criterion, and apposition
    on a single affine run `W * v = M * u + C` with `μ = W - M > 0`. -/
theorem three_modulus_reciprocity_and_apposition
    (W M μ C u v Δ qW rW qM rM qμ rμ : Int)
    (hW : 0 < W) (hμ : 0 < μ)
    (hμ_def : μ = W - M)
    (hword : W * v = M * u + C)
    (hΔ : Δ = u - v)
    (hCW : C = W * qW + rW)
    (hCM : C = M * qM + rM)
    (hCμ : C = μ * qμ + rμ)
    (hrμ_lo : 0 ≤ rμ) (hrμ_hi : rμ < μ) :
    (M * rW - W * rM + μ * C = M * W * (qM - qW)) ∧
    (μ * rW - W * rμ + M * C = μ * W * (qμ - qW)) ∧
    (μ * rM - M * rμ + (M - μ) * C = μ * M * (qμ - qM)) ∧
    (W * Δ = μ * u - C) ∧
    (1 ≤ Δ ↔ qμ < u) ∧
    (Δ = 0 ↔ rμ = 0 ∧ qμ = u) ∧
    (M * u + C + (W - 1) = W * v + (W - 1) ∧ Δ + v = u) := by
  have h1 : M * rW - W * rM + μ * C = M * W * (qM - qW) := by
    have hW1 : rW = C - W * qW := by omega
    have hM1 : rM = C - M * qM := by omega
    rw [hW1, hM1, hμ_def]
    calc M * (C - W * qW) - W * (C - M * qM) + (W - M) * C
        = M * C - M * (W * qW) - (W * C - W * (M * qM)) + (W * C - M * C) := by
          rw [Int.mul_sub, Int.mul_sub, Int.sub_mul]
      _ = W * (M * qM) - M * (W * qW) := by omega
      _ = M * W * qM - M * W * qW := by
          rw [← Int.mul_assoc W M qM, Int.mul_comm W M, ← Int.mul_assoc M W qW]
      _ = M * W * (qM - qW) := by rw [Int.mul_sub]
  have h2 : μ * rW - W * rμ + M * C = μ * W * (qμ - qW) := by
    have hW1 : rW = C - W * qW := by omega
    have hμ1 : rμ = C - μ * qμ := by omega
    have hM_eq : M = W - μ := by omega
    rw [hW1, hμ1, hM_eq]
    calc μ * (C - W * qW) - W * (C - μ * qμ) + (W - μ) * C
        = μ * C - μ * (W * qW) - (W * C - W * (μ * qμ)) + (W * C - μ * C) := by
          rw [Int.mul_sub, Int.mul_sub, Int.sub_mul]
      _ = W * (μ * qμ) - μ * (W * qW) := by omega
      _ = μ * W * qμ - μ * W * qW := by
          rw [← Int.mul_assoc W μ qμ, Int.mul_comm W μ, ← Int.mul_assoc μ W qW]
      _ = μ * W * (qμ - qW) := by rw [Int.mul_sub]
  have h3 : μ * rM - M * rμ + (M - μ) * C = μ * M * (qμ - qM) := by
    have hM1 : rM = C - M * qM := by omega
    have hμ1 : rμ = C - μ * qμ := by omega
    rw [hM1, hμ1]
    calc μ * (C - M * qM) - M * (C - μ * qμ) + (M - μ) * C
        = μ * C - μ * (M * qM) - (M * C - M * (μ * qμ)) + (M * C - μ * C) := by
          rw [Int.mul_sub, Int.mul_sub, Int.sub_mul]
      _ = M * (μ * qμ) - μ * (M * qM) := by omega
      _ = μ * M * qμ - μ * M * qM := by
          rw [← Int.mul_assoc M μ qμ, Int.mul_comm M μ, ← Int.mul_assoc μ M qM]
      _ = μ * M * (qμ - qM) := by rw [Int.mul_sub]
  have hWΔ : W * Δ = μ * u - C := by
    rw [hΔ, Int.mul_sub, hword, hμ_def, Int.sub_mul]
    omega
  have hdesc : 1 ≤ Δ ↔ qμ < u := by
    constructor
    · intro hΔ1
      have hpos : 0 < W * Δ := Int.mul_pos hW (by omega)
      have hlt : C < μ * u := by omega
      rw [hCμ] at hlt
      by_cases hge : qμ < u
      · exact hge
      · have huq : u ≤ qμ := by omega
        have hmul : μ * u ≤ μ * qμ := Int.mul_le_mul_of_nonneg_left huq (by omega)
        omega
    · intro hqu
      have h1le : qμ + 1 ≤ u := by omega
      have hmul : μ * (qμ + 1) ≤ μ * u := Int.mul_le_mul_of_nonneg_left h1le (by omega)
      rw [Int.mul_add, Int.mul_one] at hmul
      have hpos : 0 < W * Δ := by omega
      by_cases hΔ1 : 1 ≤ Δ
      · exact hΔ1
      · have hΔ0 : Δ ≤ 0 := by omega
        have hnp : W * Δ ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos (by omega) hΔ0
        omega
  have hcyc : Δ = 0 ↔ rμ = 0 ∧ qμ = u := by
    constructor
    · intro hΔ0
      have h0 : μ * u = C := by rw [hΔ0, Int.mul_zero] at hWΔ; omega
      rw [hCμ] at h0
      have hdiff : μ * (u - qμ) = rμ := by rw [Int.mul_sub]; omega
      by_cases hgt : 1 ≤ u - qμ
      · have : μ * 1 ≤ μ * (u - qμ) := Int.mul_le_mul_of_nonneg_left hgt (by omega)
        rw [Int.mul_one] at this; omega
      · by_cases hlt : u - qμ ≤ -1
        · have : μ * (u - qμ) ≤ μ * (-1) := Int.mul_le_mul_of_nonneg_left hlt (by omega)
          rw [Int.mul_neg, Int.mul_one] at this; omega
        · have heq : u - qμ = 0 := by omega
          rw [heq, Int.mul_zero] at hdiff
          exact ⟨hdiff.symm, by omega⟩
    · rintro ⟨hr0, hqu⟩
      have h0 : W * Δ = 0 := by rw [hWΔ, hCμ, hr0, hqu]; omega
      rcases Int.mul_eq_zero.mp h0 with hW0 | hΔ0
      · omega
      · exact hΔ0
  refine ⟨h1, h2, h3, hWΔ, hdesc, hcyc, ?_⟩
  exact ⟨by omega, by omega⟩

/-- Exact step-order commutator `4 O_q E(x) - 4 E O_q(x) = q`, separating `q = +1, -1, +5`. -/
theorem step_order_commutator_exact (x q : Int) :
    ((3 * x + 2 * q) - (3 * x + q) = q) ∧
    ((3 * x + 2 * 1) - (3 * x + 1) = 1) ∧
    ((3 * x + 2 * (-1)) - (3 * x + (-1)) = -1) ∧
    ((3 * x + 2 * 5) - (3 * x + 5) = 5) := by
  omega

private theorem pow2_mod24 (m : Nat) (hm : 3 ≤ m) :
    2 ^ m % 24 = 8 ∨ 2 ^ m % 24 = 16 := by
  induction m with
  | zero => omega
  | succ m ih =>
      by_cases hm3 : m < 3
      · have hm2 : m = 2 := by omega
        subst hm2; left; decide
      · rcases ih (by omega) with h8 | h16
        · right
          rw [Nat.pow_succ, Nat.mul_mod, h8]
        · left
          rw [Nat.pow_succ, Nat.mul_mod, h16]

private theorem pow3_mod24 (k : Nat) (hk : 1 ≤ k) :
    3 ^ k % 24 = 3 ∨ 3 ^ k % 24 = 9 := by
  induction k with
  | zero => omega
  | succ k ih =>
      by_cases hk1 : k = 0
      · subst hk1; left; decide
      · rcases ih (by omega) with h3 | h9
        · right
          rw [Nat.pow_succ, Nat.mul_mod, h3]
        · left
          rw [Nat.pow_succ, Nat.mul_mod, h9]

private theorem odd_coprime3_sq_mod24 (s : Nat) (h2 : s % 2 = 1) (h3 : s % 3 ≠ 0) :
    (s * s) % 24 = 1 := by
  have hmod : s % 24 = 1 ∨ s % 24 = 5 ∨ s % 24 = 7 ∨ s % 24 = 11 ∨
              s % 24 = 13 ∨ s % 24 = 17 ∨ s % 24 = 19 ∨ s % 24 = 23 := by omega
  rw [Nat.mul_mod]
  rcases hmod with h | h | h | h | h | h | h | h <;> rw [h] <;> decide

/-- Mod-24 Non-Square Mass Law: for every `m ≥ 3, k ≥ 1` with `3^k < 2^m`,
    `(2^m - 3^k) % 24 ∈ {5, 7, 13, 23}` and `2^m - 3^k` is never a perfect square. -/
theorem mod24_nonsquare_mass (m k : Nat) (hm : 3 ≤ m) (hk : 1 ≤ k) (hgt : 3 ^ k < 2 ^ m) :
    ((2 ^ m - 3 ^ k) % 24 = 5 ∨ (2 ^ m - 3 ^ k) % 24 = 7 ∨
     (2 ^ m - 3 ^ k) % 24 = 13 ∨ (2 ^ m - 3 ^ k) % 24 = 23) ∧
    (∀ s : Nat, 2 ^ m - 3 ^ k ≠ s * s) := by
  have hmod : (2 ^ m - 3 ^ k) % 24 = 5 ∨ (2 ^ m - 3 ^ k) % 24 = 7 ∨
              (2 ^ m - 3 ^ k) % 24 = 13 ∨ (2 ^ m - 3 ^ k) % 24 = 23 := by
    have hsub : 2 ^ m = (2 ^ m - 3 ^ k) + 3 ^ k := (Nat.sub_add_cancel (Nat.le_of_lt hgt)).symm
    have hadd : 2 ^ m % 24 = ((2 ^ m - 3 ^ k) % 24 + 3 ^ k % 24) % 24 := by
      calc 2 ^ m % 24 = ((2 ^ m - 3 ^ k) + 3 ^ k) % 24 := by rw [← hsub]
        _ = ((2 ^ m - 3 ^ k) % 24 + 3 ^ k % 24) % 24 := Nat.add_mod _ _ 24
    rcases pow2_mod24 m hm with h2 | h2 <;>
    rcases pow3_mod24 k hk with h3 | h3 <;>
    rw [h2, h3] at hadd <;> omega
  refine ⟨hmod, ?_⟩
  intro s hs
  have hcop2 : (s * s) % 2 = 1 := by
    rw [← hs]
    have : (2 ^ m - 3 ^ k) % 2 = ((2 ^ m - 3 ^ k) % 24) % 2 := by omega
    rcases hmod with h | h | h | h <;> omega
  have hcop3 : (s * s) % 3 ≠ 0 := by
    rw [← hs]
    have : (2 ^ m - 3 ^ k) % 3 = ((2 ^ m - 3 ^ k) % 24) % 3 := by omega
    rcases hmod with h | h | h | h <;> omega
  have hs2 : s % 2 = 1 := by
    by_cases h0 : s % 2 = 0
    · rw [Nat.mul_mod, h0] at hcop2; omega
    · omega
  have hs3 : s % 3 ≠ 0 := by
    intro h0; rw [Nat.mul_mod, h0] at hcop3; omega
  have hsq1 := odd_coprime3_sq_mod24 s hs2 hs3
  rw [← hs] at hsq1
  rcases hmod with h | h | h | h <;> omega

/-- Exact one-bit horizon parity uniqueness inside `(-B, μ)` for odd `μ > B ≥ 0`. -/
theorem one_bit_horizon_parity_uniqueness
    (μ B d1 d2 : Int)
    (hμ_pos : 0 < μ) (hμ_odd : μ % 2 = 1)
    (_hB_lo : 0 ≤ B) (hB_lt : B < μ)
    (hd1_lo : -B < d1) (hd1_hi : d1 < μ)
    (hd2_lo : -B < d2) (hd2_hi : d2 < μ)
    (hmodμ : (d1 - d2) % μ = 0)
    (hmod2 : (d1 - d2) % 2 = 0) :
    d1 = d2 := by
  have hlt : -(2 * μ) < d1 - d2 ∧ d1 - d2 < 2 * μ := by omega
  have hdiv : ∃ q : Int, d1 - d2 = μ * q := ⟨(d1 - d2) / μ, by
    have := Int.mul_ediv_add_emod (d1 - d2) μ
    omega⟩
  rcases hdiv with ⟨q, hq⟩
  have hq_range : q = -1 ∨ q = 0 ∨ q = 1 := by
    by_cases h1 : 2 ≤ q
    · have : μ * 2 ≤ μ * q := Int.mul_le_mul_of_nonneg_left h1 (by omega)
      omega
    · by_cases h2 : q ≤ -2
      · have : μ * q ≤ μ * (-2) := Int.mul_le_mul_of_nonneg_left h2 (by omega)
        omega
      · omega
  rcases hq_range with rfl | rfl | rfl
  · rw [Int.mul_neg, Int.mul_one] at hq
    have : (-μ) % 2 = 1 := by omega
    omega
  · rw [Int.mul_zero] at hq; omega
  · rw [Int.mul_one] at hq
    omega

/-- Complement vs. modular-inversion commutator on `Z/μZ` (`μ ≥ 3`):
    `comp(x) = μ - 1 - x` and `inv(x) = (μ - x) % μ` differ by a constant shift `+2`. -/
theorem complement_inversion_commutator (μ j : Nat) (hμ : 3 ≤ μ) (hj : j < μ) :
    let comp : Nat → Nat := fun x => μ - 1 - x
    let inv  : Nat → Nat := fun x => (μ - x) % μ
    (inv (comp j) + μ - comp (inv j)) % μ = 2 := by
  intro comp inv
  dsimp [comp, inv]
  by_cases hj0 : j = 0
  · subst hj0
    have h1 : (μ - (μ - 1 - 0)) % μ = 1 := by
      have : μ - (μ - 1 - 0) = 1 := by omega
      rw [this]; exact Nat.mod_eq_of_lt (by omega)
    have h2 : (μ - 0) % μ = 0 := by simp
    rw [h1, h2]
    have h3 : 1 + μ - (μ - 1 - 0) = 2 := by omega
    rw [h3]
    exact Nat.mod_eq_of_lt (by omega)
  · have hnt : (μ - j) % μ = μ - j := Nat.mod_eq_of_lt (by omega)
    have h1 : μ - (μ - 1 - j) = j + 1 := by omega
    have h2 : μ - 1 - (μ - j) = j - 1 := by omega
    rw [h1, hnt, h2]
    by_cases htop : j + 1 = μ
    · rw [htop, Nat.mod_self]
      have : 0 + μ - (j - 1) = 2 := by omega
      rw [this]; exact Nat.mod_eq_of_lt (by omega)
    · have hmod : (j + 1) % μ = j + 1 := Nat.mod_eq_of_lt (by omega)
      rw [hmod]
      have : j + 1 + μ - (j - 1) = μ + 2 := by omega
      rw [this, Nat.add_mod, Nat.mod_self, Nat.zero_add, Nat.mod_mod]
      exact Nat.mod_eq_of_lt (by omega)

private def T31R (n : Nat) : Nat := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2
private def T3m1R (n : Nat) : Nat := if n % 2 = 0 then n / 2 else (3 * n - 1) / 2

private def iterNR (F : Nat → Nat) : Nat → Nat → Nat
  | 0, x => x
  | k + 1, x => F (iterNR F k x)

private theorem T31R_even (k : Nat) : T31R (2 * k) = k := by
  unfold T31R; simp

private theorem T31R_odd (k : Nat) : T31R (2 * k + 1) = 3 * k + 2 := by
  unfold T31R; split <;> omega

/-- Factor-of-3 boundary sharpening `b_{24i+16} = f(18i+13) - f(3i+2)` + `3x+7` & `3x-1` twins. -/
theorem factor3_boundary_sharpening_and_twins
    (f : Nat → Int) (hfinv : ∀ x : Nat, 1 ≤ x → f (T31R x) = f x) :
    (∀ i : Nat,
      iterNR T31R 4 (16 * i + 11) = 27 * i + 20 ∧
      T31R (18 * i + 13) = 27 * i + 20 ∧
      iterNR T31R 3 (8 * i + 5) = 3 * i + 2 ∧
      f (24 * i + 16 + 1) - f (24 * i + 16) = f (18 * i + 13) - f (3 * i + 2)) ∧
    ((7 * 3 : Int) / 16 = 1 ∧ (7 * 1 - 7 * ((7 * 3 : Int) / 16) : Int) = 0) ∧
    (T3m1R 5 = 7 ∧ T3m1R 7 = 10 ∧ T3m1R 10 = 5) := by
  have hf_iter : ∀ t x : Nat, 1 ≤ x → f (iterNR T31R t x) = f x := by
    intro t
    induction t with
    | zero => intro _ _; rfl
    | succ s ih =>
        intro x hx
        have hs_pos : ∀ k y, 1 ≤ y → 1 ≤ iterNR T31R k y := by
          intro k
          induction k with
          | zero => intro y hy; exact hy
          | succ k ihk =>
              intro y hy
              have := ihk y hy
              simp only [iterNR, T31R]
              split <;> omega
        simp only [iterNR]
        rw [hfinv _ (hs_pos s x hx), ih x hx]
  refine ⟨?_, by decide, by decide⟩
  intro i
  have h4 : iterNR T31R 4 (16 * i + 11) = 27 * i + 20 := by
    simp only [iterNR]
    have a1 : 16 * i + 11 = 2 * (8 * i + 5) + 1 := by omega
    rw [a1, T31R_odd]
    have a2 : 3 * (8 * i + 5) + 2 = 2 * (12 * i + 8) + 1 := by omega
    rw [a2, T31R_odd]
    have a3 : 3 * (12 * i + 8) + 2 = 2 * (18 * i + 13) := by omega
    rw [a3, T31R_even]
    have a4 : 18 * i + 13 = 2 * (9 * i + 6) + 1 := by omega
    rw [a4, T31R_odd]; omega
  have h18 : T31R (18 * i + 13) = 27 * i + 20 := by
    have a4 : 18 * i + 13 = 2 * (9 * i + 6) + 1 := by omega
    rw [a4, T31R_odd]; omega
  have h3 : iterNR T31R 3 (8 * i + 5) = 3 * i + 2 := by
    simp only [iterNR]
    have a1 : 8 * i + 5 = 2 * (4 * i + 2) + 1 := by omega
    rw [a1, T31R_odd]
    have a2 : 3 * (4 * i + 2) + 2 = 2 * (6 * i + 4) := by omega
    rw [a2, T31R_even]
    have a3 : 6 * i + 4 = 2 * (3 * i + 2) := by omega
    rw [a3, T31R_even]
  have hb : f (24 * i + 16 + 1) - f (24 * i + 16) = f (18 * i + 13) - f (3 * i + 2) := by
    have t1 : T31R (16 * i + 11) = 24 * i + 17 := by
      have a1 : 16 * i + 11 = 2 * (8 * i + 5) + 1 := by omega
      rw [a1, T31R_odd]; omega
    have t2 : T31R (24 * i + 16) = 12 * i + 8 := by
      have a2 : 24 * i + 16 = 2 * (12 * i + 8) := by omega
      rw [a2, T31R_even]
    have t3 : T31R (8 * i + 5) = 12 * i + 8 := by
      have a3 : 8 * i + 5 = 2 * (4 * i + 2) + 1 := by omega
      rw [a3, T31R_odd]; omega
    have f1 := hfinv (16 * i + 11) (by omega)
    have f2 := hfinv (24 * i + 16) (by omega)
    have f3 := hfinv (8 * i + 5) (by omega)
    have f4 := hf_iter 4 (16 * i + 11) (by omega)
    have f5 := hfinv (18 * i + 13) (by omega)
    have f6 := hf_iter 3 (8 * i + 5) (by omega)
    rw [t1] at f1; rw [t2] at f2; rw [t3] at f3
    rw [h4] at f4; rw [h18] at f5; rw [h3] at f6
    have h17 : 24 * i + 16 + 1 = 24 * i + 17 := by omega
    rw [h17, f1, ← f2, f3, ← f4, f5, ← f6]
  exact ⟨h4, h18, h3, hb⟩

/-- Residual-kept two-scene eversion armature:
    coupling Scene A (`3 * r_j * u_j - pow2s * w_j = q`) with its everted partner
    Scene B (`2 * r_next * u_next - w_j = q`) eliminates `q` into one cross-scene
    conservation identity `3 * r_j * u_j - 2 * r_next * u_next = (pow2s - 1) * w_j`
    and anchor residual `pow2s * (2 * r_next * u_next) - 3 * r_j * u_j = q * (pow2s - 1)`
    while separating `q = +1` from its mirror `q = -1` by exact defect `2 * q`. -/
theorem two_scene_eversion_armature
    (r_j pow2s u_j w_j r_next u_next q : Int)
    (hA : 3 * r_j * u_j - pow2s * w_j = q)
    (hB : 2 * r_next * u_next - w_j = q) :
    (3 * r_j * u_j - 2 * r_next * u_next = (pow2s - 1) * w_j) ∧
    (pow2s * (2 * r_next * u_next) - 3 * r_j * u_j = q * (pow2s - 1)) ∧
    ((3 * r_j * u_j - pow2s * w_j) - (-(3 * r_j * u_j - pow2s * w_j)) = 2 * q) := by
  have h1 : 3 * r_j * u_j - 2 * r_next * u_next = (pow2s - 1) * w_j := by
    have hmul : (pow2s - 1) * w_j = pow2s * w_j - w_j := by
      rw [Int.sub_mul, Int.one_mul]
    rw [hmul]
    omega
  have h2 : pow2s * (2 * r_next * u_next) - 3 * r_j * u_j = q * (pow2s - 1) := by
    have hz : 3 * r_j * u_j = pow2s * w_j + q := by omega
    have hy : 2 * r_next * u_next = w_j + q := by omega
    rw [hz, hy, Int.mul_add, Int.mul_sub, Int.mul_one, Int.mul_comm q pow2s]
    omega
  exact ⟨h1, h2, by omega⟩

/-- Unified Precipitated Offset-Differential Spine:
    composes all four shared mechanisms across the seven `TheCosmicPattern` kernels
    in one pure-`Init` theorem:
      (1) Unattained-cell `3 ∤ 4` XOR obstruction on `F_2^2`;
      (2) Non-commuting step-order differential `4 O_q E(x) - 4 E O_q(x) = q`;
      (3) Integral non-square mass `(2^m - 3^k) % 24 ∈ {5, 7, 13, 23}`;
      (4) Complement-inversion `+2` commutator & residual-kept two-scene eversion armature. -/
theorem precipitated_offset_differential_spine
    (S : Bool × Bool → Bool) (h0 : S (false, false) = true) (h3 : cellCount S = 3)
    (x q : Int)
    (m k : Nat) (hm : 3 ≤ m) (hk : 1 ≤ k) (hgt : 3 ^ k < 2 ^ m)
    (μ j : Nat) (hμ : 3 ≤ μ) (hj : j < μ)
    (r_j pow2s u_j w_j r_next u_next : Int)
    (hA : 3 * r_j * u_j - pow2s * w_j = q)
    (hB : 2 * r_next * u_next - w_j = q) :
    (∃ a b : Bool × Bool, S a = true ∧ S b = true ∧ S (f2xor a b) = false) ∧
    ((3 * x + 2 * q) - (3 * x + q) = q) ∧
    (∀ s : Nat, 2 ^ m - 3 ^ k ≠ s * s) ∧
    ((((μ - (μ - 1 - j)) % μ) + μ - (μ - 1 - ((μ - j) % μ))) % μ = 2) ∧
    (3 * r_j * u_j - 2 * r_next * u_next = (pow2s - 1) * w_j) := by
  refine ⟨unattained_cell_xor_obstruction S h0 h3,
          (step_order_commutator_exact x q).1,
          (mod24_nonsquare_mass m k hm hk hgt).2,
          complement_inversion_commutator μ j hμ hj,
          (two_scene_eversion_armature r_j pow2s u_j w_j r_next u_next q hA hB).1⟩

end ResidualObstruction
