namespace ResidualObstruction

/-!
# Theorem 5, Proposition 5A(a) & (d), Variable-Word Triangular Transport, and Universal Affine Commutator

Self-contained Lean 4 core formalization (no Mathlib, zero `sorry`).
(See also `EulerCocycle.lean` for the exponent-free two-face step identities.)
-/

def sumRangeC (n : Nat) (f : Nat -> Int) : Int :=
  match n with
  | 0 => 0
  | k + 1 => sumRangeC k f + f k

/-- Universal affine commutator: `T_v(T_u(x)) - T_u(T_v(x)) = (a_v - 1) * b_u - (a_u - 1) * b_v`,
    independent of `x`. -/
theorem affine_commutator_constant (a_u b_u a_v b_v x : Int) :
    (a_v * (a_u * x + b_u) + b_v) - (a_u * (a_v * x + b_v) + b_u) =
    (a_v - 1) * b_u - (a_u - 1) * b_v := by
  rw [Int.mul_add, Int.mul_add, Int.sub_mul, Int.sub_mul]
  rw [← Int.mul_assoc, ← Int.mul_assoc, Int.mul_comm a_v a_u]
  omega

/-- Suffix scaling of the affine commutator: surrounding `(T_u, T_v)` with prefix `T_p`
    and suffix `T_s(y) = a_s * y + b_s` scales the commutator purely by `a_s`. -/
theorem affine_commutator_suffix_scaling (a_u b_u a_v b_v a_p b_p a_s b_s x : Int) :
    let px := a_p * x + b_p
    let uvx := a_v * (a_u * px + b_u) + b_v
    let vux := a_u * (a_v * px + b_v) + b_u
    (a_s * uvx + b_s) - (a_s * vux + b_s) =
    a_s * ((a_v - 1) * b_u - (a_u - 1) * b_v) := by
  simp only
  have hc := affine_commutator_constant a_u b_u a_v b_v (a_p * x + b_p)
  have hsub : ∀ A B : Int, (a_s * A + b_s) - (a_s * B + b_s) = a_s * (A - B) := by
    intro A B
    rw [Int.mul_sub]
    omega
  rw [hsub, hc]

/-- Proposition 5A(a): Parity-complement involution `V(x) = -1 - x` and generalized map `T_{3,q}`. -/
def V_inv (x : Int) : Int := -1 - x

def T3q (q x : Int) : Int :=
  if x % 2 = 0 then x / 2 else (3 * x + q) / 2

def Taq (a q x : Int) : Int :=
  if x % 2 = 0 then x / 2 else (a * x + q) / 2

/-- General Proposition 5A(a) for odd `a = 2*m + 1` and odd `q = 2*k + 1`:
    parity branching cancels in `Taq a q x + V_inv (Taq a q (V_inv x))` iff `2*q = a - 1`
    (yielding `(m + 1) * x + k`, which is homogeneous with `k = 0` uniquely at `(a, q) = (3, 1)`
    as confirmed below by `involution_duality_iff_q_eq_1`). -/
theorem general_involution_duality_parity_cancel (m k : Int) :
    let a := 2 * m + 1
    let q := 2 * k + 1
    (∀ x : Int, Taq a q x + V_inv (Taq a q (V_inv x)) = (m + 1) * x + k) ↔ 2 * q = a - 1 := by
  intro a q
  constructor
  · intro h
    have h0 := h 0
    have hval : Taq a q 0 + V_inv (Taq a q (V_inv 0)) = m - k - 1 := by
      simp [Taq, V_inv, a, q]
      omega
    omega
  · intro hrel x
    have hm : m = 2 * k + 1 := by omega
    subst hm
    simp only [Taq, V_inv, a, q]
    by_cases hx : x % 2 = 0
    · have hv : (-1 - x) % 2 ≠ 0 := by omega
      simp only [hx, hv, ↓reduceIte]
      have hev : ∃ t : Int, x = 2 * t := ⟨x / 2, by omega⟩
      rcases hev with ⟨t, rfl⟩
      have ha : 2 * (2 * k + 1) + 1 = 4 * k + 3 := by omega
      have hm1 : 2 * k + 1 + 1 = 2 * k + 2 := by omega
      rw [ha, hm1]
      have h1 : (4 * k + 3) * (-1 - 2 * t) + (2 * k + 1) = 2 * (-(4 * k + 3) * t - k - 1) := by
        rw [Int.mul_sub, Int.mul_neg_one, Int.mul_comm (4 * k + 3) (2 * t), Int.mul_assoc]
        have hkt : (2 * (t * (4 * k + 3))) = 2 * ((4 * k + 3) * t) := by rw [Int.mul_comm t]
        have hneg : -(4 * k + 3) * t = -((4 * k + 3) * t) := Int.neg_mul (4 * k + 3) t
        omega
      have h2 : (2 * k + 2) * (2 * t) = 2 * ((2 * k + 2) * t) := by
        rw [Int.mul_comm (2 * k + 2) (2 * t), Int.mul_assoc, Int.mul_comm t]
      have h3 : (4 * k + 3) * t = (2 * k + 2) * t + (2 * k + 1) * t := by
        have hcoef : 4 * k + 3 = (2 * k + 2) + (2 * k + 1) := by omega
        rw [hcoef, Int.add_mul]
      have h4 : (2 * k + 1) * t = 2 * (k * t) + t := by
        rw [Int.add_mul, Int.one_mul, Int.mul_assoc]
      have h5 : (2 * k + 2) * t = 2 * (k * t) + 2 * t := by
        rw [Int.add_mul, Int.mul_assoc]
      rw [h1, h2, Int.mul_ediv_cancel_left _ (by omega : (2 : Int) ≠ 0), Int.mul_ediv_cancel_left _ (by omega : (2 : Int) ≠ 0)]
      have hneg : -(4 * k + 3) * t = -((4 * k + 3) * t) := Int.neg_mul (4 * k + 3) t
      omega
    · have hv : (-1 - x) % 2 = 0 := by omega
      simp only [hx, hv, ↓reduceIte]
      have hodd : ∃ t : Int, x = 2 * t + 1 := ⟨(x - 1) / 2, by omega⟩
      rcases hodd with ⟨t, rfl⟩
      have ha : 2 * (2 * k + 1) + 1 = 4 * k + 3 := by omega
      have hm1 : 2 * k + 1 + 1 = 2 * k + 2 := by omega
      rw [ha, hm1]
      have h1 : (4 * k + 3) * (2 * t + 1) + (2 * k + 1) = 2 * ((4 * k + 3) * t + 3 * k + 2) := by
        rw [Int.mul_add, Int.mul_one, Int.mul_comm (4 * k + 3) (2 * t), Int.mul_assoc, Int.mul_comm t]
        omega
      have h2 : (-1 - (2 * t + 1)) = 2 * (-t - 1) := by omega
      have h3 : (2 * k + 2) * (2 * t + 1) = 2 * ((2 * k + 2) * t) + (2 * k + 2) := by
        rw [Int.mul_add, Int.mul_one, Int.mul_comm (2 * k + 2) (2 * t), Int.mul_assoc, Int.mul_comm t]
      have h4 : (4 * k + 3) * t = 4 * (k * t) + 3 * t := by
        rw [Int.add_mul, Int.mul_assoc]
      have h5 : (2 * k + 2) * t = 2 * (k * t) + 2 * t := by
        rw [Int.add_mul, Int.mul_assoc]
      rw [h1, h2, h3, Int.mul_ediv_cancel_left _ (by omega : (2 : Int) ≠ 0), Int.mul_ediv_cancel_left _ (by omega : (2 : Int) ≠ 0)]
      omega

/-- For odd `q = 2 * k + 1`, `T_{3,q}(x) + V(T_{3,q}(V(x))) = 2 * x` holds for all `x` iff `q = 1`. -/
theorem involution_duality_iff_q_eq_1 (k : Int) :
    let q := 2 * k + 1
    (∀ x : Int, T3q q x + V_inv (T3q q (V_inv x)) = 2 * x) ↔ q = 1 := by
  intro q
  constructor
  · intro h
    have h0 := h 0
    have hval : T3q q 0 + V_inv (T3q q (V_inv 0)) = -k := by
      simp [T3q, V_inv, q]
      have : (-1 : Int) % 2 = 1 := by omega
      omega
    omega
  · intro hq x
    have hk : k = 0 := by omega
    subst hk
    simp [T3q, V_inv, q]
    by_cases hx : x % 2 = 0
    · have hv : (-1 - x) % 2 ≠ 0 := by omega
      simp [hx, hv]
      omega
    · have hv : (-1 - x) % 2 = 0 := by omega
      simp [hx, hv]
      omega

/-- Proposition 5A(a): Affine conservation `gamma + gamma_- = Gamma`. -/
theorem affine_conservation_gamma (x0 z0 A B : Int) :
    (x0 - z0) + ((A - x0) - (B - z0)) = A - B := by
  omega

/-- Geometric sum `sum_{j=0}^{r-1} W^{r-1-j} M^j`. -/
def geomSum (W M : Int) (r : Nat) : Int :=
  match r with
  | 0 => 0
  | k + 1 => W * geomSum W M k + M ^ k

theorem geomSum_mul (W M : Int) (r : Nat) :
    (W - M) * geomSum W M r = W ^ r - M ^ r := by
  induction r with
  | zero =>
      simp [geomSum]
  | succ k ih =>
      simp [geomSum, Int.mul_add]
      rw [← Int.mul_assoc, Int.mul_comm (W - M) W, Int.mul_assoc, ih]
      rw [Int.mul_sub, Int.sub_mul]
      rw [Int.pow_succ, Int.pow_succ]
      rw [Int.mul_comm (W ^ k) W, Int.mul_comm (M ^ k) M]
      omega

/-- Theorem 5 (§6): Scope factorization `Delta_r = t_r * geomSum W M r`. -/
theorem theorem5_scope_factorization (W M mu t_r Delta_r : Int) (r : Nat)
    (hmu : mu = W - M)
    (hmu_pos : mu ≠ 0)
    (hD : mu * Delta_r = (W ^ r - M ^ r) * t_r) :
    Delta_r = t_r * geomSum W M r := by
  have hg := geomSum_mul W M r
  rw [← hmu] at hg
  rw [← hg] at hD
  have hD2 : mu * Delta_r = mu * (t_r * geomSum W M r) := by
    rw [hD, Int.mul_assoc, Int.mul_comm (geomSum W M r) t_r]
  exact Int.eq_of_mul_eq_mul_left hmu_pos hD2

theorem theorem5_descent_bound (Wr mu u_r qC t_r : Int)
    (hWr : Wr > 0)
    (hbound : Wr > qC)
    (hu : mu * u_r ≥ 0)
    (ht : mu * u_r - qC = Wr * t_r) :
    t_r ≥ 0 := by
  have hgt : Wr * t_r > -Wr := by omega
  by_cases hneg : t_r ≤ -1
  · have hle : Wr * t_r ≤ Wr * (-1) := Int.mul_le_mul_of_nonneg_left hneg (by omega)
    have hm : Wr * (-1) = -Wr := Int.mul_neg_one Wr
    omega
  · omega

/-- Proposition 5A(d): Downward inversion count for `T_{3,q}` (`q = 2*k + 1`, `k >= 0`)
    on `Z_{>0}`: even `2*m` has 0 inversions; odd `2*m + 1` has `(2*m + 1) + k` inversions. -/
theorem prop5A_d_even_zero (k m y : Nat) (hm : m ≥ 1) (hy : y > 2 * m) :
    let q := 2 * k + 1
    let Tx := m
    let Ty := if y % 2 = 0 then y / 2 else (3 * y + q) / 2
    ¬ (Ty < Tx) := by
  intro q Tx Ty
  by_cases he : y % 2 = 0
  · simp [Ty, he, Tx]; omega
  · simp [Ty, he, Tx]; omega

theorem prop5A_d_odd_count (k m j : Nat) :
    let x := 2 * m + 1
    let q := 2 * k + 1
    let y := 2 * j
    (y > x ∧ y / 2 < (3 * x + q) / 2) ↔ (m + 1 ≤ j ∧ j ≤ 3 * m + 1 + k) := by
  intro x q y
  have h1 : y / 2 = j := by omega
  have h2 : (3 * x + q) / 2 = 3 * m + 2 + k := by omega
  omega

theorem prop5A_d_sum (k N : Nat) :
    sumRangeC N (fun m => (2 * (m : Int) + 1) + k) = (N : Int) * N + (k : Int) * N := by
  induction N with
  | zero =>
      simp [sumRangeC]
  | succ m ih =>
      simp [sumRangeC, ih]
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add (k : Int) (m : Int) 1]
      omega

/-- §6 Variable-word Collatz triangular transport:
    composing `W_u * y = M_u * x + B_u` and `W_v * z = M_v * y + B_v` gives
    `(W_v * W_u) * z = (M_v * M_u) * x + (M_v * B_u + W_u * B_v)`,
    matching the upper-triangular matrix product `[[M_v, B_v], [0, W_v]] * [[M_u, B_u], [0, W_u]]`. -/
theorem collatz_variable_word_triangular (Mu Bu Wu Mv Bv Wv x y z : Int)
    (hu : Wu * y = Mu * x + Bu)
    (hv : Wv * z = Mv * y + Bv) :
    (Wv * Wu) * z = (Mv * Mu) * x + (Mv * Bu + Wu * Bv) := by
  have h1 : (Wv * Wu) * z = Wu * (Wv * z) := by
    rw [Int.mul_comm Wv Wu, Int.mul_assoc]
  rw [h1, hv, Int.mul_add]
  have h2 : Wu * (Mv * y) = Mv * (Wu * y) := by
    rw [← Int.mul_assoc, Int.mul_comm Wu Mv, Int.mul_assoc]
  rw [h2, hu, Int.mul_add, ← Int.mul_assoc]
  omega

/-- §6 Unipotent fixed-point diagonalization of `T_w = [[M_w, B_w], [0, W_w]]`:
    in cleared-denominator integer form (`mu = W_w - M_w`), conjugating `T_w` by the
    upper-triangular unipotent shears `[[mu, -B_w], [0, mu]]` and `[[mu, B_w], [0, mu]]`
    produces `[[mu^2 * M_w, 0], [0, mu^2 * W_w]]` identically. -/
theorem collatz_unipotent_diagonalization (M_w B_w W_w mu : Int)
    (hmu : mu = W_w - M_w) :
    let c11 := mu * (M_w * mu)
    let c12 := mu * (M_w * B_w + B_w * mu) - B_w * (W_w * mu)
    let c22 := mu * (W_w * mu)
    c11 = mu * mu * M_w ∧ c12 = 0 ∧ c22 = mu * mu * W_w := by
  dsimp only
  refine ⟨by ac_rfl, ?_, by ac_rfl⟩
  have h1 : mu * (M_w * B_w + B_w * mu) - B_w * (W_w * mu) =
      mu * (M_w * B_w + mu * B_w - W_w * B_w) := by
    simp only [Int.mul_add, Int.mul_sub]
    have t1 : mu * (B_w * mu) = mu * (mu * B_w) := by ac_rfl
    have t2 : B_w * (W_w * mu) = mu * (W_w * B_w) := by ac_rfl
    omega
  have hsub : M_w * B_w + mu * B_w - W_w * B_w = 0 := by
    rw [hmu, Int.sub_mul]
    omega
  rw [h1, hsub, Int.mul_zero]

end ResidualObstruction
