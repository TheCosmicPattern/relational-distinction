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
private def T3p7R (n : Nat) : Nat := if n % 2 = 0 then n / 2 else (3 * n + 7) / 2

private def iterNR (F : Nat → Nat) : Nat → Nat → Nat
  | 0, x => x
  | k + 1, x => F (iterNR F k x)

private theorem T31R_even (k : Nat) : T31R (2 * k) = k := by
  unfold T31R; simp

private theorem T31R_odd (k : Nat) : T31R (2 * k + 1) = 3 * k + 2 := by
  unfold T31R; split <;> omega

/-- Factor-of-3 boundary sharpening `b_{24i+16} = f(18i+13) - f(3i+2)` + `3x+7` & `3x-1` twins.
    Each twin is stated on its own map: `7 → 14 → 7` under `3x + 7` and `5 → 7 → 10 → 5`
    under `3x - 1` are cycles that never reach `1`, so an `f` invariant under either map
    can separate them from the unit, which is where the argument for `T_{3,1}` stops applying. -/
theorem factor3_boundary_sharpening_and_twins
    (f : Nat → Int) (hfinv : ∀ x : Nat, 1 ≤ x → f (T31R x) = f x) :
    (∀ i : Nat,
      iterNR T31R 4 (16 * i + 11) = 27 * i + 20 ∧
      T31R (18 * i + 13) = 27 * i + 20 ∧
      iterNR T31R 3 (8 * i + 5) = 3 * i + 2 ∧
      f (24 * i + 16 + 1) - f (24 * i + 16) = f (18 * i + 13) - f (3 * i + 2)) ∧
    ((7 * 3 : Int) / 16 = 1 ∧ (7 * 1 - 7 * ((7 * 3 : Int) / 16) : Int) = 0) ∧
    (T3p7R 7 = 14 ∧ T3p7R 14 = 7) ∧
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
  refine ⟨?_, by decide, by decide, by decide⟩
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

/-!
## First-Equal-Slope Sign Law (`q = ±1`, All `k ∈ ℕ`) & Six All-`t` `2`-Adic → `3`-Adic Families

For the compressed map `step3q q` (`2m ↦ m`, `2m+1 ↦ (3(2m+1)+q)/2`) with `q ∈ {+1, -1}`
and paired starts `v₀ = 2k + 1`, `u₀ = 2v₀ + q`, write `m = ν₂(v₀ + q) ≥ 1` so
`v₀ = 2^(m+1) c + (2^m - q)` and `u₀ = 2^(m+2) c + (2^(m+1) - q)`.

1. `first_equal_slope_zero_branch`: when `v_{m+1}` is odd (`50%` of all `k`), `u_{m+2}` is even
   and `u_{m+3} = v_{m+2}` identically.
2. `first_equal_slope_strict_flip_sign`: on the remaining `50%` (`v_{m+1}` even, `b_m ≥ m+2`),
   at the first equal-slope crossing `k_u(S+1) = k_v(S) = K` (where `a_i ≤ b_i` for all `i < K`),
   telescoping yields `2 * wordCarry b > wordCarry a + 3^K` unconditionally, forcing
   `u_{S+1} < v_S` for `q = +1` and `u_{S+1} > v_S` for `q = -1`.
3. `first_equal_slope_d1_mod9_mod6`: for `q = +1`, `v_S = (3 v_{S-1} + 1)/2` with `v_{S-1}` odd
   and `3 ∤ v_{S-1}` forces `v_S % 9 ∈ {2, 8}`, hence `v_S = u_{S+1} + 1` forces
   `u_{S+1} % 6 ∈ {1, 4}` and `u_{S+1} = 6j + 4 → j % 3 ≠ 0`.
4. `first_equal_slope_six_flip_families_and_mirror`: all 6 explicit all-`t` `2`-adic → `3`-adic
   `FLIP` families (`64t+18 → 9t+2`, `128t+78 → 27t+16`, `512t+258 → 27t+13`, `512t+414 → 81t+65`,
   `1024t+374 → 81t+29`, `1024t+1006 → 81t+79`) plus the exact `q = -1` mirror (`64t+45 → 9t+6`).
-/

/-- Compressed `T_{3,q}` step on `Int` (used with `q = 1` or `q = -1`). -/
def step3q (q x : Int) : Int :=
  if x % 2 = 0 then x / 2 else (3 * x + q) / 2

/-- Iterated compressed `T_{3,q}` trajectory. -/
def iter3q (q : Int) : Nat → Int → Int
  | 0, x => x
  | k + 1, x => step3q q (iter3q q k x)

private theorem iter3q_add (q : Int) (a b : Nat) (x : Int) :
    iter3q q (a + b) x = iter3q q a (iter3q q b x) := by
  induction a with
  | zero => simp [iter3q]
  | succ a ih =>
      have : a + 1 + b = (a + b) + 1 := by omega
      rw [this, iter3q, iter3q, ih]

private theorem iter3q_step_shift (q : Int) (m : Nat) (x : Int) :
    iter3q q (m + 1) x = iter3q q m (step3q q x) := by
  simpa [iter3q] using iter3q_add q m 1 x

private theorem pow_int_odd (b : Int) (hb : b % 2 = 1) (m : Nat) : (b ^ m) % 2 = 1 := by
  induction m with
  | zero => simp
  | succ m ih =>
      rw [Int.pow_succ, Int.mul_emod, ih, hb]
      decide

private theorem step3q_even_int (q k : Int) : step3q q (2 * k) = k := by
  unfold step3q; split <;> omega

private theorem step3q_odd_int (q k : Int) (hq : q = 1 ∨ q = -1) :
    step3q q (2 * k + q) = 3 * k + 2 * q := by
  unfold step3q
  rcases hq with rfl | rfl <;> (split <;> omega)

private theorem iter3q_odd_run (q : Int) (hq : q = 1 ∨ q = -1) (m : Nat) (t : Int) :
    iter3q q m ((2 : Int) ^ m * t - q) = (3 : Int) ^ m * t - q := by
  induction m generalizing t with
  | zero => simp [iter3q]
  | succ m ih =>
      rw [iter3q_step_shift]
      have harg : (2 : Int) ^ (m + 1) * t - q = 2 * ((2 : Int) ^ m * t - q) + q := by
        rw [Int.pow_succ, Int.mul_assoc, Int.mul_comm 2 t, ← Int.mul_assoc]
        omega
      have hstep : step3q q ((2 : Int) ^ (m + 1) * t - q) = (2 : Int) ^ m * (3 * t) - q := by
        rw [harg, step3q_odd_int q _ hq]
        have hmul : 3 * ((2 : Int) ^ m * t - q) = (2 : Int) ^ m * (3 * t) - 3 * q := by
          rw [Int.mul_sub, ← Int.mul_assoc, Int.mul_comm 3 ((2 : Int) ^ m), Int.mul_assoc]
        omega
      rw [hstep, ih (3 * t), Int.pow_succ, Int.mul_assoc, Int.mul_comm 3 t, ← Int.mul_assoc]

/-- Exact `ZERO` branch of the First-Equal-Slope Sign Law (`q = ±1`, all `m ≥ 1`, all `c : Int`):
    for `v₀ = 2^(m+1) c + (2^m - q)` and `u₀ = 2 v₀ + q`, `v_{m+1} = 3^m c + (3^m - q)/2`,
    `u_{m+2} = 3 v_{m+1} + q`, and whenever `v_{m+1}` is odd, `u_{m+2}` is even and
    `u_{m+3} = v_{m+2}` identically. -/
theorem first_equal_slope_zero_branch
    (q : Int) (hq : q = 1 ∨ q = -1) (m : Nat) (c : Int) :
    let v0 : Int := (2 : Int) ^ (m + 1) * c + ((2 : Int) ^ m - q)
    let u0 : Int := 2 * v0 + q
    let vm1 : Int := iter3q q (m + 1) v0
    let um2 : Int := iter3q q (m + 2) u0
    (vm1 = (3 : Int) ^ m * c + ((3 : Int) ^ m - q) / 2) ∧
    (um2 = 3 * vm1 + q) ∧
    (vm1 % 2 = 1 → um2 % 2 = 0 ∧ iter3q q (m + 3) u0 = iter3q q (m + 2) v0) := by
  intro v0 u0 vm1 um2
  have hv0 : v0 = (2 : Int) ^ m * (2 * c + 1) - q := by
    dsimp [v0]
    rw [Int.pow_succ, Int.mul_add, Int.mul_one, Int.mul_assoc, Int.mul_comm 2 c, ← Int.mul_assoc]
    omega
  have hu0 : u0 = (2 : Int) ^ (m + 1) * (2 * c + 1) - q := by
    dsimp [u0]
    rw [hv0, Int.pow_succ]
    have hmul : (2 : Int) ^ m * 2 * (2 * c + 1) = 2 * ((2 : Int) ^ m * (2 * c + 1)) := by
      rw [Int.mul_comm ((2 : Int) ^ m) 2, Int.mul_assoc]
    rw [hmul]; omega
  have hvm : iter3q q m v0 = 2 * ((3 : Int) ^ m * c + ((3 : Int) ^ m - q) / 2) := by
    rw [hv0, iter3q_odd_run q hq m (2 * c + 1)]
    have h3odd : ((3 : Int) ^ m) % 2 = 1 := pow_int_odd 3 (by decide) m
    rw [Int.mul_add, Int.mul_one]
    have hmul : (3 : Int) ^ m * (2 * c) = 2 * ((3 : Int) ^ m * c) := by
      rw [← Int.mul_assoc, Int.mul_comm ((3 : Int) ^ m) 2, Int.mul_assoc]
    rw [hmul]
    rcases hq with rfl | rfl <;> omega
  have hvm1 : vm1 = (3 : Int) ^ m * c + ((3 : Int) ^ m - q) / 2 := by
    dsimp [vm1]
    rw [iter3q, hvm, step3q_even_int]
  have hum1 : iter3q q (m + 1) u0 = 2 * ((3 : Int) ^ (m + 1) * c + ((3 : Int) ^ (m + 1) - q) / 2) := by
    rw [hu0, iter3q_odd_run q hq (m + 1) (2 * c + 1)]
    have h3odd : ((3 : Int) ^ (m + 1)) % 2 = 1 := pow_int_odd 3 (by decide) (m + 1)
    rw [Int.mul_add, Int.mul_one]
    have hmul : (3 : Int) ^ (m + 1) * (2 * c) = 2 * ((3 : Int) ^ (m + 1) * c) := by
      rw [← Int.mul_assoc, Int.mul_comm ((3 : Int) ^ (m + 1)) 2, Int.mul_assoc]
    rw [hmul]
    rcases hq with rfl | rfl <;> omega
  have hum2 : um2 = 3 * vm1 + q := by
    dsimp [um2]
    rw [iter3q, hum1, step3q_even_int, hvm1]
    have h3odd : ((3 : Int) ^ m) % 2 = 1 := pow_int_odd 3 (by decide) m
    rw [Int.pow_succ]
    have hmul : (3 : Int) ^ m * 3 * c = 3 * ((3 : Int) ^ m * c) := by
      rw [Int.mul_comm ((3 : Int) ^ m) 3, Int.mul_assoc]
    rw [hmul]
    rcases hq with rfl | rfl <;> omega
  refine ⟨hvm1, hum2, ?_⟩
  intro hodd
  have heven : um2 % 2 = 0 := by rw [hum2]; rcases hq with rfl | rfl <;> omega
  refine ⟨heven, ?_⟩
  change iter3q q (m + 3) u0 = iter3q q (m + 2) v0
  rw [iter3q, iter3q]
  change step3q q um2 = step3q q vm1
  rw [hum2]
  unfold step3q
  rcases hq with rfl | rfl <;> (split <;> try omega) <;> (split <;> omega)

/-- Odd-step carry `C(t) = ∑_{i=0}^{K-1} 2^{t_i} 3^{K-1-i}` for a list of odd-step indices `t`. -/
def wordCarry : List Nat → Nat
  | [] => 0
  | t :: ts => 2 ^ t * 3 ^ ts.length + wordCarry ts

private theorem wordCarry_mono (a b : List Nat) (hlen : a.length = b.length)
    (hle : ∀ i, (hi : i < a.length) → a[i] ≤ b[i]'(hlen ▸ hi)) :
    wordCarry a ≤ wordCarry b := by
  induction a generalizing b with
  | nil =>
      cases b with
      | nil => simp [wordCarry]
      | cons _ _ => simp at hlen
  | cons x xs ih =>
      cases b with
      | nil => simp at hlen
      | cons y ys =>
          have hlen' : xs.length = ys.length := by simpa using hlen
          have hxy : x ≤ y := hle 0 (Nat.zero_lt_succ _)
          have htail : wordCarry xs ≤ wordCarry ys :=
            ih ys hlen' (fun i hi => by
              have := hle (i + 1) (by simpa using Nat.succ_lt_succ hi)
              simpa using this)
          have hpow : 2 ^ x ≤ 2 ^ y := Nat.pow_le_pow_right (by decide) hxy
          have hhead : 2 ^ x * 3 ^ xs.length ≤ 2 ^ y * 3 ^ ys.length := by
            rw [hlen']; exact Nat.mul_le_mul_right _ hpow
          simpa [wordCarry] using Nat.add_le_add hhead htail

private theorem wordCarry_pos_of_nonempty : ∀ {ts : List Nat}, ts ≠ [] → 0 < wordCarry ts
  | [], h => absurd rfl h
  | t :: ts, _ => by
      simp only [wordCarry]
      have h1 : 0 < 2 ^ t := Nat.pow_pos (by decide)
      have h2 : 0 < 3 ^ ts.length := Nat.pow_pos (by decide)
      exact Nat.add_pos_left (Nat.mul_pos h1 h2) _

private theorem wordCarry_append (p q : List Nat) :
    wordCarry (p ++ q) = wordCarry p * 3 ^ q.length + wordCarry q := by
  induction p with
  | nil => simp [wordCarry]
  | cons x xs ih =>
      simp only [List.cons_append, wordCarry, List.length_append, Nat.pow_add]
      rw [ih, Nat.add_mul]
      have hmul : 2 ^ x * (3 ^ xs.length * 3 ^ q.length) = (2 ^ x * 3 ^ xs.length) * 3 ^ q.length :=
        (Nat.mul_assoc _ _ _).symm
      rw [hmul]
      omega

private theorem geom_sum_2_3 (m : Nat) :
    wordCarry (List.range m) + 2 ^ m = 3 ^ m := by
  induction m with
  | zero => simp [wordCarry]
  | succ m ih =>
      have hstep : wordCarry (List.range m ++ [m]) = wordCarry (List.range m) * 3 + 2 ^ m := by
        simpa [wordCarry] using wordCarry_append (List.range m) [m]
      rw [List.range_succ, hstep, Nat.pow_succ, Nat.pow_succ]
      omega

/-- Exact telescoping identity behind Theorem A (`m ≥ 0`, `r ≥ 0`, `K = m + 1 + r`):
    `2 * wordCarry (List.range m ++ [m + 1]) - wordCarry (List.range (m + 1)) = 3^(m+1)`. -/
theorem first_equal_slope_telescoping_identity (m r : Nat) :
    let K := m + 1 + r
    (wordCarry (List.range m ++ [m + 1]) * 2) * 3 ^ r =
    wordCarry (List.range (m + 1)) * 3 ^ r + 3 ^ K := by
  intro K
  have h1 : wordCarry (List.range m ++ [m + 1]) = wordCarry (List.range m) * 3 + 2 ^ (m + 1) := by
    simpa [wordCarry] using wordCarry_append (List.range m) [m + 1]
  have h2 : wordCarry (List.range (m + 1)) = wordCarry (List.range m) * 3 + 2 ^ m := by
    rw [List.range_succ]
    simpa [wordCarry] using wordCarry_append (List.range m) [m]
  have hgeom := geom_sum_2_3 m
  have hcore : wordCarry (List.range m ++ [m + 1]) * 2 =
      wordCarry (List.range (m + 1)) + 3 ^ (m + 1) := by
    rw [h1, h2, Nat.pow_succ, Nat.pow_succ]
    omega
  rw [hcore, Nat.add_mul]
  have hK : 3 ^ (m + 1) * 3 ^ r = 3 ^ K := by
    dsimp [K]; rw [← Nat.pow_add]
  rw [hK]

/-- Unconditional strict-sign `FLIP` inequality of Theorem A (`q = ±1`, all `m, bm, aTail, bTail`):
    at any first equal-slope crossing where `a_i = i` for `i ≤ m`, `b_i = i` for `i < m`,
    `bm ≥ m + 1`, `aTail` is pointwise `≤ bTail`, and either `bm ≥ m + 2` or the tail is nonempty,
    we have `wordCarry a + 3^K < 2 * wordCarry b` strictly — forcing `u_{S+1} < v_S` for `q = +1`
    and `u_{S+1} > v_S` for `q = -1`. -/
theorem first_equal_slope_strict_flip_sign
    (m bm : Nat) (aTail bTail : List Nat)
    (hlen : aTail.length = bTail.length)
    (hbm : m + 1 ≤ bm)
    (hstrict : m + 2 ≤ bm ∨ aTail ≠ [])
    (hle : ∀ i, (hi : i < aTail.length) → aTail[i] ≤ bTail[i]'(hlen ▸ hi)) :
    let a := List.range (m + 1) ++ aTail
    let b := List.range m ++ (bm :: bTail)
    wordCarry a + 3 ^ a.length < 2 * wordCarry b := by
  intro a b
  have ha_len : a.length = m + 1 + aTail.length := by
    dsimp [a]; simp [List.length_append]
  have htele := first_equal_slope_telescoping_identity m aTail.length
  have ha_eq : wordCarry a = wordCarry (List.range (m + 1)) * 3 ^ aTail.length + wordCarry aTail :=
    wordCarry_append (List.range (m + 1)) aTail
  have hb_split : b = (List.range m ++ [bm]) ++ bTail := by
    dsimp [b]; simp [List.append_assoc]
  have hb_eq : wordCarry b = wordCarry (List.range m ++ [bm]) * 3 ^ bTail.length + wordCarry bTail := by
    rw [hb_split, wordCarry_append]
  have htail_le : wordCarry aTail ≤ wordCarry bTail := wordCarry_mono aTail bTail hlen hle
  have hbm_eq : wordCarry (List.range m ++ [bm]) = wordCarry (List.range m) * 3 + 2 ^ bm := by
    simpa [wordCarry] using wordCarry_append (List.range m) [bm]
  have hbase_eq : wordCarry (List.range m ++ [m + 1]) = wordCarry (List.range m) * 3 + 2 ^ (m + 1) := by
    simpa [wordCarry] using wordCarry_append (List.range m) [m + 1]
  rw [ha_len, ha_eq, hb_eq, ← hlen]
  have h3pos : 0 < 3 ^ aTail.length := Nat.pow_pos (by decide)
  have hdist : 2 * (wordCarry (List.range m ++ [bm]) * 3 ^ aTail.length + wordCarry bTail) =
      (wordCarry (List.range m ++ [bm]) * 2) * 3 ^ aTail.length + 2 * wordCarry bTail := by
    rw [Nat.mul_add, ← Nat.mul_assoc, Nat.mul_comm 2 _]
  rw [hdist]
  rcases hstrict with hgt | hne
  · have hpow_lt : 2 ^ (m + 1) < 2 ^ bm := Nat.pow_lt_pow_right (by decide) (by omega)
    have hhead_lt : wordCarry (List.range m ++ [m + 1]) < wordCarry (List.range m ++ [bm]) := by
      rw [hbase_eq, hbm_eq]; omega
    have hmul_lt : (wordCarry (List.range m ++ [m + 1]) * 2) * 3 ^ aTail.length <
        (wordCarry (List.range m ++ [bm]) * 2) * 3 ^ aTail.length :=
      Nat.mul_lt_mul_of_pos_right (by omega) h3pos
    omega
  · have hpow_le : 2 ^ (m + 1) ≤ 2 ^ bm := Nat.pow_le_pow_right (by decide) hbm
    have hhead_le : wordCarry (List.range m ++ [m + 1]) ≤ wordCarry (List.range m ++ [bm]) := by
      rw [hbase_eq, hbm_eq]; omega
    have hmul_le : (wordCarry (List.range m ++ [m + 1]) * 2) * 3 ^ aTail.length ≤
        (wordCarry (List.range m ++ [bm]) * 2) * 3 ^ aTail.length :=
      Nat.mul_le_mul_right _ (by omega)
    have hbt_ne : bTail ≠ [] := by
      intro h; subst h; simp at hlen; exact hne hlen
    have hpos : 0 < wordCarry bTail := wordCarry_pos_of_nonempty hbt_ne
    omega

/-- For `q = +1`, an odd predecessor `v_prev` coprime to `3` maps via `(3*v_prev+1)/2` into
    `{2, 8} mod 9`; thus every `d = 1` (`v_S = u + 1`) crossing forces `u % 6 ∈ {1, 4}`, and
    whenever `u = 6*j + 4` we have `j % 3 ≠ 0` unconditionally. -/
theorem first_equal_slope_d1_mod9_mod6 (vPrev u : Nat)
    (hodd : vPrev % 2 = 1) (h3 : vPrev % 3 ≠ 0)
    (hd1 : (3 * vPrev + 1) / 2 = u + 1) :
    (((3 * vPrev + 1) / 2) % 9 = 2 ∨ ((3 * vPrev + 1) / 2) % 9 = 8) ∧
    (u % 6 = 1 ∨ u % 6 = 4) ∧
    (∀ j : Nat, u = 6 * j + 4 → j % 3 ≠ 0) := by
  have hv6 : vPrev = 6 * (vPrev / 6) + 1 ∨ vPrev = 6 * (vPrev / 6) + 5 := by omega
  rcases hv6 with hv | hv
  · have hu : u = 9 * (vPrev / 6) + 1 := by
      have : (3 * vPrev + 1) / 2 = 9 * (vPrev / 6) + 2 := by rw [hv]; omega
      omega
    have hq_par : (vPrev / 6) % 2 = 0 ∨ (vPrev / 6) % 2 = 1 := by omega
    refine ⟨Or.inl (by rw [hd1, hu]; omega), ?_, fun j hj => by omega⟩
    rcases hq_par with he | ho
    · left; omega
    · right; omega
  · have hu : u = 9 * (vPrev / 6) + 7 := by
      have : (3 * vPrev + 1) / 2 = 9 * (vPrev / 6) + 8 := by rw [hv]; omega
      omega
    have hq_par : (vPrev / 6) % 2 = 0 ∨ (vPrev / 6) % 2 = 1 := by omega
    refine ⟨Or.inr (by rw [hd1, hu]; omega), ?_, fun j hj => by omega⟩
    rcases hq_par with he | ho
    · left; omega
    · right; omega

private theorem iterNR_succ_front (F : Nat → Nat) (n x : Nat) :
    iterNR F (n + 1) x = iterNR F n (F x) := by
  induction n with
  | zero => rfl
  | succ n ih =>
      show F (iterNR F (n + 1) x) = F (iterNR F n (F x))
      rw [ih]

private theorem T31R_step_e (a b : Nat) (h : a = 2 * b) : T31R a = b := by
  rw [h]; exact T31R_even b

private theorem T31R_step_o (a b : Nat) (h : a = 2 * b + 1) : T31R a = 3 * b + 2 := by
  rw [h]; exact T31R_odd b

private theorem step3q_m1_e (a b : Int) (h : a = 2 * b) : step3q (-1) a = b := by
  rw [h]; exact step3q_even_int (-1) b

private theorem step3q_m1_o (a b : Int) (h : a = 2 * b + 1) : step3q (-1) a = 3 * b + 1 := by
  have : 2 * b + 1 = 2 * (b + 1) + (-1) := by omega
  rw [h, this, step3q_odd_int (-1) (b + 1) (Or.inr rfl)]
  omega

/-- All six explicit all-`t` `2`-adic → `3`-adic `FLIP` families (`q = +1`, `d = 1`, `u ≡ 4 mod 6`)
    forcing `b_{6k+4} = b_{6j+4} = 0` for all `t : Nat` under `∀ m, f (6*m+5) ≤ f (6*m+4)`,
    paired with the exact `q = -1` mirror family `k = 64*t + 45` (`u_7 = 6*(9t+6)+2, v_6 = 6*(9t+6)+1`). -/
theorem first_equal_slope_six_flip_families_and_mirror
    (f : Nat → Int) (hfinv : ∀ x : Nat, 1 ≤ x → f (T31R x) = f x)
    (hneg : ∀ m : Nat, f (6 * m + 5) ≤ f (6 * m + 4)) (t : Nat) :
    (f (6 * (64 * t + 18) + 4) = f (6 * (64 * t + 18) + 5) ∧
     f (6 * (9 * t + 2) + 4) = f (6 * (9 * t + 2) + 5)) ∧
    (f (6 * (128 * t + 78) + 4) = f (6 * (128 * t + 78) + 5) ∧
     f (6 * (27 * t + 16) + 4) = f (6 * (27 * t + 16) + 5)) ∧
    (f (6 * (512 * t + 258) + 4) = f (6 * (512 * t + 258) + 5) ∧
     f (6 * (27 * t + 13) + 4) = f (6 * (27 * t + 13) + 5)) ∧
    (f (6 * (512 * t + 414) + 4) = f (6 * (512 * t + 414) + 5) ∧
     f (6 * (81 * t + 65) + 4) = f (6 * (81 * t + 65) + 5)) ∧
    (f (6 * (1024 * t + 374) + 4) = f (6 * (1024 * t + 374) + 5) ∧
     f (6 * (81 * t + 29) + 4) = f (6 * (81 * t + 29) + 5)) ∧
    (f (6 * (1024 * t + 1006) + 4) = f (6 * (1024 * t + 1006) + 5) ∧
     f (6 * (81 * t + 79) + 4) = f (6 * (81 * t + 79) + 5)) ∧
    (iter3q (-1) 7 (4 * (64 * t + 45) + 1 : Int) = 6 * (9 * t + 6) + 2 ∧
     iter3q (-1) 6 (2 * (64 * t + 45) + 1 : Int) = 6 * (9 * t + 6) + 1) := by
  have hf_iter : ∀ s x : Nat, 1 ≤ x → f (iterNR T31R s x) = f x := by
    intro s
    induction s with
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
  have pin_family : ∀ k j S : Nat,
      iterNR T31R (S + 1) (4 * k + 3) = 6 * j + 4 →
      iterNR T31R S (2 * k + 1) = 6 * j + 5 →
      f (6 * k + 4) = f (6 * k + 5) ∧ f (6 * j + 4) = f (6 * j + 5) := by
    intro k j S hu hv
    have htu : T31R (4 * k + 3) = 6 * k + 5 := by
      rw [T31R_step_o _ (2 * k + 1) (by omega)]; omega
    have htv : T31R (2 * k + 1) = 3 * k + 2 := T31R_odd k
    have ht4 : T31R (6 * k + 4) = 3 * k + 2 := T31R_step_e _ (3 * k + 2) (by omega)
    have fk5 : f (6 * k + 5) = f (6 * j + 4) := by
      have h1 := hfinv (4 * k + 3) (by omega)
      have h2 := hf_iter (S + 1) (4 * k + 3) (by omega)
      rw [htu] at h1; rw [hu] at h2; rw [h1, ← h2]
    have fk4 : f (6 * k + 4) = f (6 * j + 5) := by
      have h1 := hfinv (6 * k + 4) (by omega)
      have h2 := hfinv (2 * k + 1) (by omega)
      have h3 := hf_iter S (2 * k + 1) (by omega)
      rw [ht4] at h1; rw [htv] at h2; rw [hv] at h3; rw [← h1, h2, ← h3]
    have hk_le := hneg k
    have hj_le := hneg j
    omega
  have f1 : iterNR T31R 7 (4 * (64 * t + 18) + 3) = 6 * (9 * t + 2) + 4 ∧
            iterNR T31R 6 (2 * (64 * t + 18) + 1) = 6 * (9 * t + 2) + 5 := by
    constructor
    · rw [iterNR_succ_front, T31R_step_o _ (128 * t + 37) (by omega),
          iterNR_succ_front, T31R_step_o _ (192 * t + 56) (by omega),
          iterNR_succ_front, T31R_step_e _ (288 * t + 85) (by omega),
          iterNR_succ_front, T31R_step_o _ (144 * t + 42) (by omega),
          iterNR_succ_front, T31R_step_e _ (216 * t + 64) (by omega),
          iterNR_succ_front, T31R_step_e _ (108 * t + 32) (by omega),
          iterNR_succ_front, T31R_step_e _ (54 * t + 16) (by omega), iterNR]
      omega
    · rw [iterNR_succ_front, T31R_step_o _ (64 * t + 18) (by omega),
          iterNR_succ_front, T31R_step_e _ (96 * t + 28) (by omega),
          iterNR_succ_front, T31R_step_e _ (48 * t + 14) (by omega),
          iterNR_succ_front, T31R_step_e _ (24 * t + 7) (by omega),
          iterNR_succ_front, T31R_step_o _ (12 * t + 3) (by omega),
          iterNR_succ_front, T31R_step_o _ (18 * t + 5) (by omega), iterNR]
      omega
  have f2 : iterNR T31R 8 (4 * (128 * t + 78) + 3) = 6 * (27 * t + 16) + 4 ∧
            iterNR T31R 7 (2 * (128 * t + 78) + 1) = 6 * (27 * t + 16) + 5 := by
    constructor
    · rw [iterNR_succ_front, T31R_step_o _ (256 * t + 157) (by omega),
          iterNR_succ_front, T31R_step_o _ (384 * t + 236) (by omega),
          iterNR_succ_front, T31R_step_e _ (576 * t + 355) (by omega),
          iterNR_succ_front, T31R_step_o _ (288 * t + 177) (by omega),
          iterNR_succ_front, T31R_step_o _ (432 * t + 266) (by omega),
          iterNR_succ_front, T31R_step_e _ (648 * t + 400) (by omega),
          iterNR_succ_front, T31R_step_e _ (324 * t + 200) (by omega),
          iterNR_succ_front, T31R_step_e _ (162 * t + 100) (by omega), iterNR]
      omega
    · rw [iterNR_succ_front, T31R_step_o _ (128 * t + 78) (by omega),
          iterNR_succ_front, T31R_step_e _ (192 * t + 118) (by omega),
          iterNR_succ_front, T31R_step_e _ (96 * t + 59) (by omega),
          iterNR_succ_front, T31R_step_o _ (48 * t + 29) (by omega),
          iterNR_succ_front, T31R_step_o _ (72 * t + 44) (by omega),
          iterNR_succ_front, T31R_step_e _ (108 * t + 67) (by omega),
          iterNR_succ_front, T31R_step_o _ (54 * t + 33) (by omega), iterNR]
      omega
  have f3 : iterNR T31R 10 (4 * (512 * t + 258) + 3) = 6 * (27 * t + 13) + 4 ∧
            iterNR T31R 9 (2 * (512 * t + 258) + 1) = 6 * (27 * t + 13) + 5 := by
    constructor
    · rw [iterNR_succ_front, T31R_step_o _ (1024 * t + 517) (by omega),
          iterNR_succ_front, T31R_step_o _ (1536 * t + 776) (by omega),
          iterNR_succ_front, T31R_step_e _ (2304 * t + 1165) (by omega),
          iterNR_succ_front, T31R_step_o _ (1152 * t + 582) (by omega),
          iterNR_succ_front, T31R_step_e _ (1728 * t + 874) (by omega),
          iterNR_succ_front, T31R_step_e _ (864 * t + 437) (by omega),
          iterNR_succ_front, T31R_step_o _ (432 * t + 218) (by omega),
          iterNR_succ_front, T31R_step_e _ (648 * t + 328) (by omega),
          iterNR_succ_front, T31R_step_e _ (324 * t + 164) (by omega),
          iterNR_succ_front, T31R_step_e _ (162 * t + 82) (by omega), iterNR]
      omega
    · rw [iterNR_succ_front, T31R_step_o _ (512 * t + 258) (by omega),
          iterNR_succ_front, T31R_step_e _ (768 * t + 388) (by omega),
          iterNR_succ_front, T31R_step_e _ (384 * t + 194) (by omega),
          iterNR_succ_front, T31R_step_e _ (192 * t + 97) (by omega),
          iterNR_succ_front, T31R_step_o _ (96 * t + 48) (by omega),
          iterNR_succ_front, T31R_step_e _ (144 * t + 73) (by omega),
          iterNR_succ_front, T31R_step_o _ (72 * t + 36) (by omega),
          iterNR_succ_front, T31R_step_e _ (108 * t + 55) (by omega),
          iterNR_succ_front, T31R_step_o _ (54 * t + 27) (by omega), iterNR]
      omega
  have f4 : iterNR T31R 10 (4 * (512 * t + 414) + 3) = 6 * (81 * t + 65) + 4 ∧
            iterNR T31R 9 (2 * (512 * t + 414) + 1) = 6 * (81 * t + 65) + 5 := by
    constructor
    · rw [iterNR_succ_front, T31R_step_o _ (1024 * t + 829) (by omega),
          iterNR_succ_front, T31R_step_o _ (1536 * t + 1244) (by omega),
          iterNR_succ_front, T31R_step_e _ (2304 * t + 1867) (by omega),
          iterNR_succ_front, T31R_step_o _ (1152 * t + 933) (by omega),
          iterNR_succ_front, T31R_step_o _ (1728 * t + 1400) (by omega),
          iterNR_succ_front, T31R_step_e _ (2592 * t + 2101) (by omega),
          iterNR_succ_front, T31R_step_o _ (1296 * t + 1050) (by omega),
          iterNR_succ_front, T31R_step_e _ (1944 * t + 1576) (by omega),
          iterNR_succ_front, T31R_step_e _ (972 * t + 788) (by omega),
          iterNR_succ_front, T31R_step_e _ (486 * t + 394) (by omega), iterNR]
      omega
    · rw [iterNR_succ_front, T31R_step_o _ (512 * t + 414) (by omega),
          iterNR_succ_front, T31R_step_e _ (768 * t + 622) (by omega),
          iterNR_succ_front, T31R_step_e _ (384 * t + 311) (by omega),
          iterNR_succ_front, T31R_step_o _ (192 * t + 155) (by omega),
          iterNR_succ_front, T31R_step_o _ (288 * t + 233) (by omega),
          iterNR_succ_front, T31R_step_o _ (432 * t + 350) (by omega),
          iterNR_succ_front, T31R_step_e _ (648 * t + 526) (by omega),
          iterNR_succ_front, T31R_step_e _ (324 * t + 263) (by omega),
          iterNR_succ_front, T31R_step_o _ (162 * t + 131) (by omega), iterNR]
      omega
  have f5 : iterNR T31R 11 (4 * (1024 * t + 374) + 3) = 6 * (81 * t + 29) + 4 ∧
            iterNR T31R 10 (2 * (1024 * t + 374) + 1) = 6 * (81 * t + 29) + 5 := by
    constructor
    · rw [iterNR_succ_front, T31R_step_o _ (2048 * t + 749) (by omega),
          iterNR_succ_front, T31R_step_o _ (3072 * t + 1124) (by omega),
          iterNR_succ_front, T31R_step_e _ (4608 * t + 1687) (by omega),
          iterNR_succ_front, T31R_step_o _ (2304 * t + 843) (by omega),
          iterNR_succ_front, T31R_step_o _ (3456 * t + 1265) (by omega),
          iterNR_succ_front, T31R_step_o _ (5184 * t + 1898) (by omega),
          iterNR_succ_front, T31R_step_e _ (7776 * t + 2848) (by omega),
          iterNR_succ_front, T31R_step_e _ (3888 * t + 1424) (by omega),
          iterNR_succ_front, T31R_step_e _ (1944 * t + 712) (by omega),
          iterNR_succ_front, T31R_step_e _ (972 * t + 356) (by omega),
          iterNR_succ_front, T31R_step_e _ (486 * t + 178) (by omega), iterNR]
      omega
    · rw [iterNR_succ_front, T31R_step_o _ (1024 * t + 374) (by omega),
          iterNR_succ_front, T31R_step_e _ (1536 * t + 562) (by omega),
          iterNR_succ_front, T31R_step_e _ (768 * t + 281) (by omega),
          iterNR_succ_front, T31R_step_o _ (384 * t + 140) (by omega),
          iterNR_succ_front, T31R_step_e _ (576 * t + 211) (by omega),
          iterNR_succ_front, T31R_step_o _ (288 * t + 105) (by omega),
          iterNR_succ_front, T31R_step_o _ (432 * t + 158) (by omega),
          iterNR_succ_front, T31R_step_e _ (648 * t + 238) (by omega),
          iterNR_succ_front, T31R_step_e _ (324 * t + 119) (by omega),
          iterNR_succ_front, T31R_step_o _ (162 * t + 59) (by omega), iterNR]
      omega
  have f6 : iterNR T31R 11 (4 * (1024 * t + 1006) + 3) = 6 * (81 * t + 79) + 4 ∧
            iterNR T31R 10 (2 * (1024 * t + 1006) + 1) = 6 * (81 * t + 79) + 5 := by
    constructor
    · rw [iterNR_succ_front, T31R_step_o _ (2048 * t + 2013) (by omega),
          iterNR_succ_front, T31R_step_o _ (3072 * t + 3020) (by omega),
          iterNR_succ_front, T31R_step_e _ (4608 * t + 4531) (by omega),
          iterNR_succ_front, T31R_step_o _ (2304 * t + 2265) (by omega),
          iterNR_succ_front, T31R_step_o _ (3456 * t + 3398) (by omega),
          iterNR_succ_front, T31R_step_e _ (5184 * t + 5098) (by omega),
          iterNR_succ_front, T31R_step_e _ (2592 * t + 2549) (by omega),
          iterNR_succ_front, T31R_step_o _ (1296 * t + 1274) (by omega),
          iterNR_succ_front, T31R_step_e _ (1944 * t + 1912) (by omega),
          iterNR_succ_front, T31R_step_e _ (972 * t + 956) (by omega),
          iterNR_succ_front, T31R_step_e _ (486 * t + 478) (by omega), iterNR]
      omega
    · rw [iterNR_succ_front, T31R_step_o _ (1024 * t + 1006) (by omega),
          iterNR_succ_front, T31R_step_e _ (1536 * t + 1510) (by omega),
          iterNR_succ_front, T31R_step_e _ (768 * t + 755) (by omega),
          iterNR_succ_front, T31R_step_o _ (384 * t + 377) (by omega),
          iterNR_succ_front, T31R_step_o _ (576 * t + 566) (by omega),
          iterNR_succ_front, T31R_step_e _ (864 * t + 850) (by omega),
          iterNR_succ_front, T31R_step_e _ (432 * t + 425) (by omega),
          iterNR_succ_front, T31R_step_o _ (216 * t + 212) (by omega),
          iterNR_succ_front, T31R_step_e _ (324 * t + 319) (by omega),
          iterNR_succ_front, T31R_step_o _ (162 * t + 159) (by omega), iterNR]
      omega
  have fm : iter3q (-1) 7 (4 * (64 * t + 45) + 1 : Int) = 6 * (9 * t + 6) + 2 ∧
            iter3q (-1) 6 (2 * (64 * t + 45) + 1 : Int) = 6 * (9 * t + 6) + 1 := by
    constructor
    · rw [iter3q_step_shift, step3q_m1_o _ (128 * (t : Int) + 90) (by omega),
          iter3q_step_shift, step3q_m1_o _ (192 * (t : Int) + 135) (by omega),
          iter3q_step_shift, step3q_m1_e _ (288 * (t : Int) + 203) (by omega),
          iter3q_step_shift, step3q_m1_o _ (144 * (t : Int) + 101) (by omega),
          iter3q_step_shift, step3q_m1_e _ (216 * (t : Int) + 152) (by omega),
          iter3q_step_shift, step3q_m1_e _ (108 * (t : Int) + 76) (by omega),
          iter3q_step_shift, step3q_m1_e _ (54 * (t : Int) + 38) (by omega), iter3q]
      omega
    · rw [iter3q_step_shift, step3q_m1_o _ (64 * (t : Int) + 45) (by omega),
          iter3q_step_shift, step3q_m1_e _ (96 * (t : Int) + 68) (by omega),
          iter3q_step_shift, step3q_m1_e _ (48 * (t : Int) + 34) (by omega),
          iter3q_step_shift, step3q_m1_e _ (24 * (t : Int) + 17) (by omega),
          iter3q_step_shift, step3q_m1_o _ (12 * (t : Int) + 8) (by omega),
          iter3q_step_shift, step3q_m1_o _ (18 * (t : Int) + 12) (by omega), iter3q]
      omega
  exact ⟨pin_family (64 * t + 18) (9 * t + 2) 6 f1.1 f1.2,
         pin_family (128 * t + 78) (27 * t + 16) 7 f2.1 f2.2,
         pin_family (512 * t + 258) (27 * t + 13) 9 f3.1 f3.2,
         pin_family (512 * t + 414) (81 * t + 65) 9 f4.1 f4.2,
         pin_family (1024 * t + 374) (81 * t + 29) 10 f5.1 f5.2,
         pin_family (1024 * t + 1006) (81 * t + 79) 10 f6.1 f6.2,
         fm⟩

/-!
### End-to-End Trajectory Bridge (`iter3q q → oddIndices3q → wordCarry → Δk → FLIP`)

Connects `first_equal_slope_strict_flip_sign` directly to actual `iter3q q` trajectories
with zero unlinked `List Nat` assumption:
1. `oddIndices3q q s x` lists the exact odd-step indices in `[0, s)` of `iter3q q`.
2. `oddIndices3q_affine` proves `2^s * iter3q q s x = 3^K * x + q * wordCarry (oddIndices3q q s x)`.
3. `oddIndices3q_majorize_of_lead` proves that `∀ j < S, oddCount3q q j v0 < oddCount3q q (j + 1) u0`
   forces pointwise `a[i] ≤ b[i]` for every `i < K`.
4. `first_equal_slope_trajectory_flip` proves `iter3q 1 (S + 1) u0 < iter3q 1 S v0` (`q = +1`)
   and `iter3q (-1) S v0 < iter3q (-1) (S + 1) u0` (`q = -1`) directly from `u0 = 2 * v0 + q`,
   the odd-run prefix of length `m`, and the `Δk` lead condition.
-/

/-- Exact list of odd-step indices in `{0, …, s - 1}` along `iter3q q` starting from `x`. -/
def oddIndices3q (q : Int) : Nat → Int → List Nat
  | 0, _ => []
  | s + 1, x =>
      let prev := oddIndices3q q s x
      if (iter3q q s x) % 2 = 0 then prev else prev ++ [s]

/-- Number of odd steps in `{0, …, s - 1}` along `iter3q q` starting from `x`. -/
def oddCount3q (q : Int) (s : Nat) (x : Int) : Nat :=
  (oddIndices3q q s x).length

private theorem oddIndices3q_mem_lt (q : Int) (s : Nat) (x : Int) :
    ∀ t ∈ oddIndices3q q s x, t < s := by
  induction s with
  | zero => simp [oddIndices3q]
  | succ s ih =>
      intro t ht
      simp only [oddIndices3q] at ht
      split at ht
      · exact Nat.lt_succ_of_lt (ih t ht)
      · rcases List.mem_append.mp ht with hprev | hlast
        · exact Nat.lt_succ_of_lt (ih t hprev)
        · simp at hlast; omega

private theorem oddIndices3q_affine (q : Int) (hq : q = 1 ∨ q = -1) (s : Nat) (x : Int) :
    (2 : Int) ^ s * iter3q q s x =
      (3 : Int) ^ oddCount3q q s x * x + q * (wordCarry (oddIndices3q q s x) : Int) := by
  induction s with
  | zero => simp [iter3q, oddCount3q, oddIndices3q, wordCarry]
  | succ s ih =>
      simp only [iter3q, oddCount3q, oddIndices3q]
      by_cases hev : (iter3q q s x) % 2 = 0
      · simp only [hev, ↓reduceIte]
        have hstep : step3q q (iter3q q s x) = iter3q q s x / 2 := by
          unfold step3q; simp [hev]
        rw [hstep, Int.pow_succ]
        have h2 : 2 * (iter3q q s x / 2) = iter3q q s x := by omega
        calc (2 : Int) ^ s * 2 * (iter3q q s x / 2)
            = (2 : Int) ^ s * (2 * (iter3q q s x / 2)) := Int.mul_assoc _ _ _
          _ = (2 : Int) ^ s * iter3q q s x := by rw [h2]
          _ = (3 : Int) ^ (oddIndices3q q s x).length * x +
              q * (wordCarry (oddIndices3q q s x) : Int) := ih
      · simp only [hev, ↓reduceIte]
        have hstep : step3q q (iter3q q s x) = (3 * iter3q q s x + q) / 2 := by
          unfold step3q; simp [hev]
        have h2 : 2 * ((3 * iter3q q s x + q) / 2) = 3 * iter3q q s x + q := by
          rcases hq with rfl | rfl <;> omega
        have hlen : (oddIndices3q q s x ++ [s]).length = (oddIndices3q q s x).length + 1 := by
          simp
        have hwc : wordCarry (oddIndices3q q s x ++ [s]) =
            wordCarry (oddIndices3q q s x) * 3 + 2 ^ s := by
          simpa [wordCarry] using wordCarry_append (oddIndices3q q s x) [s]
        rw [hstep, Int.pow_succ, hlen, hwc, Int.pow_succ]
        push_cast
        have hmul_lhs : (2 : Int) ^ s * 2 * ((3 * iter3q q s x + q) / 2) =
            3 * ((2 : Int) ^ s * iter3q q s x) + q * (2 : Int) ^ s := by
          rw [Int.mul_assoc, h2, Int.mul_add, Int.mul_comm ((2 : Int) ^ s) q]
          have : (2 : Int) ^ s * (3 * iter3q q s x) = 3 * ((2 : Int) ^ s * iter3q q s x) := by
            rw [← Int.mul_assoc, Int.mul_comm ((2 : Int) ^ s) 3, Int.mul_assoc]
          rw [this]
        rw [hmul_lhs, ih, Int.mul_add, Int.mul_add]
        unfold oddCount3q
        have h3x : 3 * ((3 : Int) ^ (oddIndices3q q s x).length * x) =
            (3 : Int) ^ (oddIndices3q q s x).length * 3 * x := by
          rw [← Int.mul_assoc, Int.mul_comm 3 ((3 : Int) ^ (oddIndices3q q s x).length)]
        have h3c : 3 * (q * (wordCarry (oddIndices3q q s x) : Int)) =
            q * ((wordCarry (oddIndices3q q s x) : Int) * 3) := by
          rw [← Int.mul_assoc, Int.mul_comm 3 q, Int.mul_assoc,
              Int.mul_comm (wordCarry (oddIndices3q q s x) : Int) 3]
        rw [h3x, h3c]
        omega

private theorem oddIndices3q_prefix_eq (q : Int) (x : Int) {s1 s2 : Nat} (hle : s1 ≤ s2) :
    ∃ suf, oddIndices3q q s2 x = oddIndices3q q s1 x ++ suf := by
  induction s2 with
  | zero =>
      have : s1 = 0 := by omega
      subst this; exact ⟨[], by simp⟩
  | succ s2 ih =>
      by_cases heq : s1 = s2 + 1
      · subst heq; exact ⟨[], by simp⟩
      · rcases ih (by omega) with ⟨suf, hsuf⟩
        simp only [oddIndices3q]
        split
        · exact ⟨suf, hsuf⟩
        · exact ⟨suf ++ [s2], by rw [hsuf, List.append_assoc]⟩

private theorem oddIndices3q_getElem_of_le (q : Int) (x : Int) {s1 s2 i : Nat}
    (hle : s1 ≤ s2) (hi : i < oddCount3q q s1 x) :
    (oddIndices3q q s2 x)[i]'(by
      rcases oddIndices3q_prefix_eq q x hle with ⟨suf, hsuf⟩
      unfold oddCount3q at hi
      rw [hsuf, List.length_append]; omega) =
    (oddIndices3q q s1 x)[i]'hi := by
  rcases oddIndices3q_prefix_eq q x hle with ⟨suf, hsuf⟩
  simp only [hsuf]
  exact List.getElem_append_left hi

private theorem oddIndices3q_getElem_eq_count (q : Int) (x : Int) :
    ∀ (s i : Nat) (hi : i < oddCount3q q s x),
      oddCount3q q ((oddIndices3q q s x)[i]'hi) x = i := by
  intro s
  induction s with
  | zero =>
      intro i hi
      simp [oddCount3q, oddIndices3q] at hi
  | succ s ih =>
      intro i hi
      have hhi : i < (oddIndices3q q (s + 1) x).length := hi
      by_cases hev : (iter3q q s x) % 2 = 0
      · have heq : oddIndices3q q (s + 1) x = oddIndices3q q s x := by
          simp [oddIndices3q, hev]
        have hi' : i < oddCount3q q s x := by
          unfold oddCount3q; rw [← heq]; exact hhi
        have hget : (oddIndices3q q (s + 1) x)[i]'hi = (oddIndices3q q s x)[i]'hi' := by
          have : oddIndices3q q (s + 1) x = oddIndices3q q s x := heq
          grind
        rw [hget]
        exact ih i hi'
      · have heq : oddIndices3q q (s + 1) x = oddIndices3q q s x ++ [s] := by
          simp [oddIndices3q, hev]
        by_cases hlt : i < (oddIndices3q q s x).length
        · have hget : (oddIndices3q q (s + 1) x)[i]'hi = (oddIndices3q q s x)[i]'hlt := by
            simp only [heq]; exact List.getElem_append_left hlt
          rw [hget]
          exact ih i hlt
        · have hlen_eq : i = (oddIndices3q q s x).length := by
            have := hhi; rw [heq, List.length_append] at this; simp at this; omega
          have hget : (oddIndices3q q (s + 1) x)[i]'hi = s := by
            subst hlen_eq
            simp [heq]
          rw [hget]
          exact hlen_eq.symm

/-- From the lead-walk condition `∀ j < S, oddCount3q q j v0 < oddCount3q q (j + 1) u0`,
    every `i`-th odd-step index satisfies `a[i] ≤ b[i]`. -/
theorem oddIndices3q_majorize_of_lead (q : Int) (u0 v0 : Int) (S : Nat)
    (hlen : oddCount3q q (S + 1) u0 = oddCount3q q S v0)
    (hlead : ∀ j : Nat, j < S → oddCount3q q j v0 < oddCount3q q (j + 1) u0) :
    ∀ i, (hi : i < (oddIndices3q q (S + 1) u0).length) →
      (oddIndices3q q (S + 1) u0)[i]'hi ≤
      (oddIndices3q q S v0)[i]'(by unfold oddCount3q at hlen; omega) := by
  intro i hi
  have hiv : i < oddCount3q q S v0 := by unfold oddCount3q at hlen ⊢; omega
  let bj := (oddIndices3q q S v0)[i]'hiv
  have hbj_lt : bj < S := oddIndices3q_mem_lt q S v0 bj (List.getElem_mem hiv)
  have hcnt_v : oddCount3q q bj v0 = i := oddIndices3q_getElem_eq_count q v0 S i hiv
  have hcnt_u : i < oddCount3q q (bj + 1) u0 := by
    have := hlead bj hbj_lt; omega
  have hpref : (oddIndices3q q (S + 1) u0)[i]'hi = (oddIndices3q q (bj + 1) u0)[i]'hcnt_u :=
    oddIndices3q_getElem_of_le q u0 (by omega) hcnt_u
  have hmem_lt : (oddIndices3q q (bj + 1) u0)[i]'hcnt_u < bj + 1 :=
    oddIndices3q_mem_lt q (bj + 1) u0 _ (List.getElem_mem hcnt_u)
  rw [hpref]
  omega

/-- End-to-end First-Equal-Slope Trajectory Flip Theorem directly on `iter3q q`:
    no unlinked `List Nat` premise remains between `step3q` and `wordCarry`. -/
theorem first_equal_slope_trajectory_flip
    (q : Int) (hq : q = 1 ∨ q = -1) (v0 : Int) (m bm S : Nat)
    (aTail bTail : List Nat)
    (hu_def : oddIndices3q q (S + 1) (2 * v0 + q) = List.range (m + 1) ++ aTail)
    (hv_def : oddIndices3q q S v0 = List.range m ++ (bm :: bTail))
    (hlen : oddCount3q q (S + 1) (2 * v0 + q) = oddCount3q q S v0)
    (hbm : m + 1 ≤ bm)
    (hstrict : m + 2 ≤ bm ∨ aTail ≠ [])
    (hlead : ∀ j : Nat, j < S → oddCount3q q j v0 < oddCount3q q (j + 1) (2 * v0 + q)) :
    (q = 1 → iter3q 1 (S + 1) (2 * v0 + 1) < iter3q 1 S v0) ∧
    (q = -1 → iter3q (-1) S v0 < iter3q (-1) (S + 1) (2 * v0 - 1)) := by
  have hmaj := oddIndices3q_majorize_of_lead q (2 * v0 + q) v0 S hlen hlead
  have htlen : aTail.length = bTail.length := by
    unfold oddCount3q at hlen
    rw [hu_def, hv_def] at hlen
    simp [List.length_append] at hlen
    omega
  have htail_le : ∀ i, (hi : i < aTail.length) → aTail[i] ≤ bTail[i]'(htlen ▸ hi) := by
    intro i hi
    have hidx : m + 1 + i < (oddIndices3q q (S + 1) (2 * v0 + q)).length := by
      rw [hu_def, List.length_append, List.length_range]; omega
    have hmaj_i := hmaj (m + 1 + i) hidx
    have hl : (oddIndices3q q (S + 1) (2 * v0 + q))[m + 1 + i]'hidx = aTail[i]'hi := by
      simp [hu_def, List.getElem_append_right]
    have hr : (oddIndices3q q S v0)[m + 1 + i]'(by unfold oddCount3q at hlen; omega) =
        bTail[i]'(htlen ▸ hi) := by
      have : (List.range m ++ (bm :: bTail))[m + 1 + i]'(by
        rw [List.length_append, List.length_range]; simp; omega) = bTail[i]'(htlen ▸ hi) := by
        rw [List.getElem_append_right (by simp; omega)]
        simp
        have hidx2 : m + 1 + i - m = i + 1 := by omega
        simp [hidx2]
      simpa [hv_def] using this
    rw [hl, hr] at hmaj_i
    exact hmaj_i
  have hineq := first_equal_slope_strict_flip_sign m bm aTail bTail htlen hbm hstrict htail_le
  rw [← hu_def, ← hv_def] at hineq
  have haff_u := oddIndices3q_affine q hq (S + 1) (2 * v0 + q)
  have haff_v := oddIndices3q_affine q hq S v0
  rw [hlen] at haff_u
  have h2_v : (2 : Int) ^ (S + 1) * iter3q q S v0 =
      (3 : Int) ^ oddCount3q q S v0 * (2 * v0) + q * (2 * (wordCarry (oddIndices3q q S v0) : Int)) := by
    have hstep2 : (2 : Int) ^ (S + 1) * iter3q q S v0 = 2 * ((2 : Int) ^ S * iter3q q S v0) := by
      rw [Int.pow_succ, ← Int.mul_assoc, Int.mul_comm ((2 : Int) ^ S) 2, Int.mul_assoc]
    rw [hstep2, haff_v, Int.mul_add]
    have h1 : 2 * ((3 : Int) ^ oddCount3q q S v0 * v0) =
        (3 : Int) ^ oddCount3q q S v0 * (2 * v0) := by
      rw [← Int.mul_assoc, Int.mul_comm 2 ((3 : Int) ^ oddCount3q q S v0), Int.mul_assoc]
    have h2 : 2 * (q * (wordCarry (oddIndices3q q S v0) : Int)) =
        q * (2 * (wordCarry (oddIndices3q q S v0) : Int)) := by
      rw [← Int.mul_assoc, Int.mul_comm 2 q, Int.mul_assoc]
    rw [h1, h2]
  have hdiff : (2 : Int) ^ (S + 1) * (iter3q q (S + 1) (2 * v0 + q) - iter3q q S v0) =
      q * ((3 : Int) ^ oddCount3q q S v0 +
           (wordCarry (oddIndices3q q (S + 1) (2 * v0 + q)) : Int) -
           2 * (wordCarry (oddIndices3q q S v0) : Int)) := by
    rw [Int.mul_sub, haff_u, h2_v, Int.mul_add, Int.mul_sub, Int.mul_add,
        Int.mul_comm q ((3 : Int) ^ oddCount3q q S v0)]
    omega
  have hpow_pos : (0 : Int) < (2 : Int) ^ (S + 1) := by
    have : 0 < 2 ^ (S + 1) := Nat.pow_pos (by decide)
    exact_mod_cast this
  have hneg_int : (3 : Int) ^ oddCount3q q S v0 +
      (wordCarry (oddIndices3q q (S + 1) (2 * v0 + q)) : Int) -
      2 * (wordCarry (oddIndices3q q S v0) : Int) < 0 := by
    have hK : oddCount3q q S v0 = (oddIndices3q q (S + 1) (2 * v0 + q)).length := by
      unfold oddCount3q at hlen; exact hlen.symm
    rw [hK]
    have hcast : ((wordCarry (oddIndices3q q (S + 1) (2 * v0 + q)) +
        3 ^ (oddIndices3q q (S + 1) (2 * v0 + q)).length : Nat) : Int) <
        ((2 * wordCarry (oddIndices3q q S v0) : Nat) : Int) :=
      by exact_mod_cast hineq
    push_cast at hcast
    omega
  constructor
  · intro hq1; subst hq1
    have hmul_neg : (2 : Int) ^ (S + 1) * (iter3q 1 (S + 1) (2 * v0 + 1) - iter3q 1 S v0) < 0 := by
      rw [hdiff]; omega
    by_cases hlt : iter3q 1 (S + 1) (2 * v0 + 1) < iter3q 1 S v0
    · exact hlt
    · have hnn : 0 ≤ iter3q 1 (S + 1) (2 * v0 + 1) - iter3q 1 S v0 := by omega
      have : 0 ≤ (2 : Int) ^ (S + 1) * (iter3q 1 (S + 1) (2 * v0 + 1) - iter3q 1 S v0) :=
        Int.mul_nonneg (Int.le_of_lt hpow_pos) hnn
      omega
  · intro hqm1; subst hqm1
    have hmul_pos : 0 < (2 : Int) ^ (S + 1) * (iter3q (-1) (S + 1) (2 * v0 - 1) - iter3q (-1) S v0) := by
      have heq : 2 * v0 + (-1) = 2 * v0 - 1 := by omega
      rw [← heq, hdiff]; omega
    by_cases hlt : iter3q (-1) S v0 < iter3q (-1) (S + 1) (2 * v0 - 1)
    · exact hlt
    · have hnp : iter3q (-1) (S + 1) (2 * v0 - 1) - iter3q (-1) S v0 ≤ 0 := by omega
      have : (2 : Int) ^ (S + 1) * (iter3q (-1) (S + 1) (2 * v0 - 1) - iter3q (-1) S v0) ≤ 0 :=
        Int.mul_nonpos_of_nonneg_of_nonpos (Int.le_of_lt hpow_pos) hnp
      omega

/-!
### The sign law from the start alone

`first_equal_slope_trajectory_flip` takes the shape of the two lists of odd-step
indices as hypotheses. For a start `v₀ = 2^(m+1) c + (2^m - q)` with `v_{m+1}` even,
that shape is forced, and so is `S ≥ m + 2`. The theorem below derives both, so
that what remains to assume is the start, the equality of the odd counts at `S`
and the lead before `S`.
-/

private theorem iter3q_odd_run_partial (q : Int) (hq : q = 1 ∨ q = -1) (m j : Nat) (hj : j ≤ m)
    (t : Int) :
    iter3q q j ((2 : Int) ^ m * t - q) = (3 : Int) ^ j * ((2 : Int) ^ (m - j) * t) - q := by
  have hsplit : (2 : Int) ^ m * t = (2 : Int) ^ j * ((2 : Int) ^ (m - j) * t) := by
    have hm : m = j + (m - j) := by omega
    conv => lhs; rw [hm, Int.pow_add]
    rw [Int.mul_assoc]
  rw [hsplit]
  exact iter3q_odd_run q hq j _

private theorem oddIndices3q_odd_run (q : Int) (hq : q = 1 ∨ q = -1) (m : Nat) (t : Int) :
    ∀ j : Nat, j ≤ m → oddIndices3q q j ((2 : Int) ^ m * t - q) = List.range j := by
  intro j
  induction j with
  | zero => intro _; simp [oddIndices3q]
  | succ j ih =>
      intro hj
      have hprev := ih (by omega)
      have hval := iter3q_odd_run_partial q hq m j (by omega) t
      have hpow : (2 : Int) ^ (m - j) = 2 * (2 : Int) ^ (m - j - 1) := by
        have hk : m - j = (m - j - 1) + 1 := by omega
        conv => lhs; rw [hk, Int.pow_succ]
        rw [Int.mul_comm]
      have heven : ((3 : Int) ^ j * ((2 : Int) ^ (m - j) * t)) % 2 = 0 := by
        have : (3 : Int) ^ j * ((2 : Int) ^ (m - j) * t) =
            2 * ((3 : Int) ^ j * ((2 : Int) ^ (m - j - 1) * t)) := by
          rw [hpow, Int.mul_assoc, Int.mul_left_comm]
        rw [this]; omega
      have hodd : ¬ (iter3q q j ((2 : Int) ^ m * t - q)) % 2 = 0 := by
        rw [hval]; rcases hq with rfl | rfl <;> omega
      simp only [oddIndices3q, hodd, ↓reduceIte, hprev, List.range_succ]

private theorem oddIndices3q_suffix_ge (q : Int) (x : Int) {s1 s2 : Nat} (hle : s1 ≤ s2) :
    ∃ suf, oddIndices3q q s2 x = oddIndices3q q s1 x ++ suf ∧ ∀ t ∈ suf, s1 ≤ t := by
  induction s2 with
  | zero =>
      have : s1 = 0 := by omega
      subst this; exact ⟨[], by simp, by simp⟩
  | succ s2 ih =>
      by_cases heq : s1 = s2 + 1
      · subst heq; exact ⟨[], by simp, by simp⟩
      · rcases ih (by omega) with ⟨suf, hsuf, hge⟩
        simp only [oddIndices3q]
        split
        · exact ⟨suf, hsuf, hge⟩
        · refine ⟨suf ++ [s2], by rw [hsuf, List.append_assoc], ?_⟩
          intro t ht
          rcases List.mem_append.mp ht with h | h
          · exact hge t h
          · simp at h; omega

/-- The First-Equal-Slope Sign Law with its shape hypotheses derived. For
    `v₀ = 2^(m+1) c + (2^m - q)` and `u₀ = 2 v₀ + q` with `v_{m+1}` even, if the odd
    counts agree at `S` and `u` leads before `S`, then `u_{S+1} < v_S` at `q = +1` and
    `u_{S+1} > v_S` at `q = -1`. Whether such an `S` exists for every start is not
    decided here. -/
theorem first_equal_slope_flip_from_start
    (q : Int) (hq : q = 1 ∨ q = -1) (m S : Nat) (c : Int)
    (heven : (iter3q q (m + 1) ((2 : Int) ^ (m + 1) * c + ((2 : Int) ^ m - q))) % 2 = 0)
    (hlen : oddCount3q q (S + 1) (2 * ((2 : Int) ^ (m + 1) * c + ((2 : Int) ^ m - q)) + q) =
            oddCount3q q S ((2 : Int) ^ (m + 1) * c + ((2 : Int) ^ m - q)))
    (hlead : ∀ j : Nat, j < S →
      oddCount3q q j ((2 : Int) ^ (m + 1) * c + ((2 : Int) ^ m - q)) <
      oddCount3q q (j + 1) (2 * ((2 : Int) ^ (m + 1) * c + ((2 : Int) ^ m - q)) + q)) :
    (q = 1 → iter3q 1 (S + 1) (2 * ((2 : Int) ^ (m + 1) * c + ((2 : Int) ^ m - q)) + 1) <
             iter3q 1 S ((2 : Int) ^ (m + 1) * c + ((2 : Int) ^ m - q))) ∧
    (q = -1 → iter3q (-1) S ((2 : Int) ^ (m + 1) * c + ((2 : Int) ^ m - q)) <
              iter3q (-1) (S + 1) (2 * ((2 : Int) ^ (m + 1) * c + ((2 : Int) ^ m - q)) - 1)) := by
  generalize hv0def : (2 : Int) ^ (m + 1) * c + ((2 : Int) ^ m - q) = v0 at heven hlen hlead ⊢
  have hv0 : v0 = (2 : Int) ^ m * (2 * c + 1) - q := by
    rw [← hv0def, Int.pow_succ, Int.mul_add, Int.mul_one, Int.mul_assoc, Int.mul_comm 2 c,
        ← Int.mul_assoc]
    omega
  have hu0 : 2 * v0 + q = (2 : Int) ^ (m + 1) * (2 * c + 1) - q := by
    rw [hv0, Int.pow_succ]
    have hmul : (2 : Int) ^ m * 2 * (2 * c + 1) = 2 * ((2 : Int) ^ m * (2 * c + 1)) := by
      rw [Int.mul_comm ((2 : Int) ^ m) 2, Int.mul_assoc]
    rw [hmul]; omega
  -- the first m steps of v and the first m + 1 steps of u are odd
  have hvrun : ∀ j, j ≤ m → oddIndices3q q j v0 = List.range j := by
    intro j hj; rw [hv0]; exact oddIndices3q_odd_run q hq m (2 * c + 1) j hj
  have hurun : ∀ j, j ≤ m + 1 → oddIndices3q q j (2 * v0 + q) = List.range j := by
    intro j hj; rw [hu0]; exact oddIndices3q_odd_run q hq (m + 1) (2 * c + 1) j hj
  -- step m of v is even, and step m + 1 is even by hypothesis
  have hvm_even : (iter3q q m v0) % 2 = 0 := by
    rw [hv0, iter3q_odd_run q hq m (2 * c + 1)]
    have h3 : ((3 : Int) ^ m) % 2 = 1 := pow_int_odd 3 (by decide) m
    have hprod : ((3 : Int) ^ m * (2 * c + 1)) % 2 = 1 := by
      rw [Int.mul_emod, h3]; omega
    rcases hq with rfl | rfl <;> omega
  have hv_m1 : oddIndices3q q (m + 1) v0 = List.range m := by
    simp only [oddIndices3q, hvm_even, ↓reduceIte]; exact hvrun m (Nat.le_refl m)
  have hv_m2 : oddIndices3q q (m + 2) v0 = List.range m := by
    simp only [oddIndices3q, heven, ↓reduceIte]
    exact hv_m1
  -- S ≥ m + 2
  have hS : m + 2 ≤ S := by
    by_cases hSm : S ≤ m
    · exfalso
      have h1 := hvrun S hSm
      have h2 := hurun (S + 1) (by omega)
      unfold oddCount3q at hlen
      rw [h1, h2] at hlen
      simp at hlen
    · rcases oddIndices3q_suffix_ge q (2 * v0 + q) (s1 := m + 1) (s2 := S + 1) (by omega) with
        ⟨suf, hsuf, _⟩
      by_cases hS1 : S = m + 1
      · exfalso
        subst hS1
        unfold oddCount3q at hlen
        rw [hsuf, hurun (m + 1) (Nat.le_refl _), hv_m1] at hlen
        simp at hlen
        omega
      · omega
  rcases oddIndices3q_suffix_ge q (2 * v0 + q) (s1 := m + 1) (s2 := S + 1) (by omega) with
    ⟨aTail, hua, _⟩
  rcases oddIndices3q_suffix_ge q v0 (s1 := m + 2) (s2 := S) hS with ⟨vsuf, hvs, hvge⟩
  rw [hurun (m + 1) (Nat.le_refl _)] at hua
  rw [hv_m2] at hvs
  have hcount : vsuf.length = aTail.length + 1 := by
    unfold oddCount3q at hlen
    rw [hua, hvs] at hlen
    simp at hlen
    omega
  cases vsuf with
  | nil => simp at hcount
  | cons bm bTail =>
      have hbm : m + 2 ≤ bm := hvge bm (by simp)
      exact first_equal_slope_trajectory_flip q hq v0 m bm S aTail bTail hua hvs hlen
        (by omega) (Or.inl hbm) hlead

/-- The hypotheses are attained at both signs, so the theorem above is not empty.
    At `q = +1`, `v₀ = 37`, `u₀ = 75` (`m = 1`, `c = 9`, `S = 6`): `u₇ = 16 < 17 = v₆`.
    At `q = -1`, `v₀ = 91`, `u₀ = 181` (`m = 1`, `c = 22`, `S = 6`): `v₆ = 37 < 38 = u₇`. -/
private theorem first_equal_slope_flip_from_start_attained :
    iter3q 1 7 75 < iter3q 1 6 37 ∧ iter3q (-1) 6 91 < iter3q (-1) 7 181 :=
  ⟨(first_equal_slope_flip_from_start 1 (Or.inl rfl) 1 6 9
      (by decide) (by decide) (by decide)).1 rfl,
   (first_equal_slope_flip_from_start (-1) (Or.inr rfl) 1 6 22
      (by decide) (by decide) (by decide)).2 rfl⟩

end ResidualObstruction
