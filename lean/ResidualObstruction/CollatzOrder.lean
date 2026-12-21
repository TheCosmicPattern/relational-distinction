import ResidualObstruction.ObstructionCalculus

namespace ResidualObstruction

/-!
# Pure-Order Well-Founded Descent, Cone-Free Virtual-Lens Seam Collapse, Zero-gcd Scene Exclusion, Theorem 5, Theorem 5B, Proposition 5A, and Proposition 5C.

Self-contained Lean 4 core formalization (`Init` only, zero Mathlib, zero `sorry`):
carrier-free well-founded descent equivalence on arbitrary `(X, ≺, u)`, cone-free partial-order
antisymmetry seam collapse on arbitrary `(V, ⊑, ⊥)`, universal coalescence lens `Q_0(T)`,
order-faithful virtual-lens transport (complement-fiber inclusion, multi-reader product lattice,
Cayley bounded aperture, zero-arithmetic bitwise mask), all-base (`b ≥ 2`) pure-order overtake
uniqueness, `(With Scene) vs. (Without Scene)` unbounded planar-tree tessellation & inward
coalescing-diamond continuation, multi-base prismatic exclusivity interlock, and zero-`gcd`
native scene exclusion.
(See also `EulerCocycle.lean` for the exponent-free two-face step identities.)
-/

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

/-- The odd member of the signed complement pair `{x, -1 - x}`. -/
def oddTwin (x : Int) : Int := if x % 2 = 0 then -1 - x else x

/-- Complement-pair conservation across arbitrary odd slopes `a = 2*m + 1` and odd offsets
    `q = 2*k + 1`: summing the two actual arrivals at `{x, -1 - x}` cancels parity branching
    identically and returns `m * oddTwin x + k`. -/
theorem complement_pair_conservation_general (m k x : Int) :
    Taq (2 * m + 1) (2 * k + 1) x + Taq (2 * m + 1) (2 * k + 1) (V_inv x) =
      m * oddTwin x + k := by
  unfold Taq V_inv oddTwin
  by_cases hx : x % 2 = 0
  · have hy : (-1 - x) % 2 ≠ 0 := by omega
    simp only [hx, hy, ↓reduceIte]
    have hev : ∃ t : Int, x = 2 * t := ⟨x / 2, by omega⟩
    rcases hev with ⟨t, rfl⟩
    have hnum : (2 * m + 1) * (-1 - 2 * t) + (2 * k + 1) = 2 * (m * (-1 - 2 * t) + k - t) := by
      grind
    have hdiv1 : (2 * t) / 2 = t := by omega
    have hdiv2 : (2 * (m * (-1 - 2 * t) + k - t)) / 2 = m * (-1 - 2 * t) + k - t := by omega
    rw [hnum, hdiv1, hdiv2]
    omega
  · have hy : (-1 - x) % 2 = 0 := by omega
    simp only [hx, hy, ↓reduceIte]
    have hodd : ∃ t : Int, x = 2 * t + 1 := ⟨(x - 1) / 2, by omega⟩
    rcases hodd with ⟨t, rfl⟩
    have hnum : (2 * m + 1) * (2 * t + 1) + (2 * k + 1) = 2 * (m * (2 * t + 1) + k + t + 1) := by
      rw [Int.add_mul, Int.one_mul, Int.mul_assoc 2 m (2 * t + 1)]
      omega
    have hdiv1 : (2 * (m * (2 * t + 1) + k + t + 1)) / 2 = m * (2 * t + 1) + k + t + 1 := by omega
    have hdiv2 : (-1 - (2 * t + 1)) / 2 = -t - 1 := by omega
    rw [hnum, hdiv1, hdiv2]
    omega

/-- Uniqueness of `(3, 1)` under exact complement-pair conservation: `Taq (2*m+1) (2*k+1)`
    conserves `oddTwin x` across every signed complement pair `{x, -1 - x}` if and only if
    `m = 1` and `k = 0` (i.e., `3x + 1`). -/
theorem complement_pair_conservation_iff_3x_plus_1 (m k : Int) :
    (∀ x : Int, Taq (2 * m + 1) (2 * k + 1) x + Taq (2 * m + 1) (2 * k + 1) (V_inv x) =
      oddTwin x) ↔ (m = 1 ∧ k = 0) := by
  simp only [complement_pair_conservation_general]
  constructor
  · intro h
    have h0 := h 0
    have h1 := h 1
    simp [oddTwin] at h0 h1
    omega
  · rintro ⟨rfl, rfl⟩ x
    simp

/-- Floor division conceals the next even offset for slope three (`Taq 3 (2k+2) = Taq 3 (2k+1)`). -/
theorem adjacent_offset_alias (k x : Int) :
    Taq 3 (2 * k + 2) x = Taq 3 (2 * k + 1) x := by
  unfold Taq
  split <;> omega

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
    sumRange N (fun m => (2 * (m : Int) + 1) + k) = (N : Int) * N + (k : Int) * N := by
  induction N with
  | zero =>
      simp [sumRange]
  | succ m ih =>
      simp [sumRange, ih]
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

/-! ### Proposition 5A(d) Universal All-Map Pure-Order Uniqueness & Proposition 5C Pure Strict-`<` Descent -/

/-- Classical `T_{3,1}` accelerated map on `Nat`. -/
def T31Nat (x : Nat) : Nat :=
  if x % 2 = 0 then x / 2 else (3 * x + 1) / 2

/-- Count of integers `y` in `(x, x + span]` satisfying `F y < F x`. -/
def countOvertakesIn (F : Nat -> Nat) (x : Nat) : Nat -> Nat
  | 0 => 0
  | s + 1 =>
      countOvertakesIn F x s + (if F (x + s + 1) < F x then 1 else 0)

/-- Exact downward inversion count `Inv_F^↓(x)` for any halving odd-monotone map `F : Nat → Nat`
    (since every `y > x` with `F y < F x` satisfies `y < 2 * F x`, scanning `2 * F x` steps above `x`
    captures every overtaking integer in `ℕ` with zero truncation). -/
def invDownNat (F : Nat -> Nat) (x : Nat) : Nat :=
  countOvertakesIn F x (2 * F x)

private theorem odd_mono_lower_bound (F : Nat -> Nat)
    (hF1 : 0 < F 1)
    (hmono : ∀ m m', m < m' -> F (2 * m + 1) < F (2 * m' + 1)) :
    ∀ m : Nat, m + 1 ≤ F (2 * m + 1) := by
  intro m
  induction m with
  | zero =>
      simp only [Nat.mul_zero, Nat.zero_add]
      omega
  | succ k ih =>
      have hlt : F (2 * k + 1) < F (2 * (k + 1) + 1) := hmono k (k + 1) (by omega)
      omega

private theorem countOvertakesIn_halving_odd_mono (F : Nat -> Nat)
    (heven : ∀ k, 0 < k -> F (2 * k) = k)
    (hmono : ∀ m m', m < m' -> F (2 * m + 1) < F (2 * m' + 1))
    (m : Nat) :
    ∀ s : Nat,
      countOvertakesIn F (2 * m + 1) s =
        if s / 2 + 1 ≤ F (2 * m + 1) - (m + 1) then (s + 1) / 2
        else F (2 * m + 1) - (m + 1) := by
  intro s
  induction s with
  | zero =>
      simp only [countOvertakesIn]
      split <;> omega
  | succ t ih =>
      simp only [countOvertakesIn, ih]
      by_cases hpar : t % 2 = 0
      · -- `y = (2*m + 1) + t + 1 = 2*(m + 1 + t/2)` is EVEN
        let k := m + 1 + t / 2
        have hy : 2 * m + 1 + t + 1 = 2 * k := by omega
        have hk_pos : 0 < k := by omega
        rw [hy, heven k hk_pos]
        by_cases hlt : k < F (2 * m + 1)
        · simp only [hlt, ↓reduceIte]
          split <;> split <;> omega
        · simp only [hlt, ↓reduceIte]
          split <;> split <;> omega
      · -- `y = (2*m + 1) + t + 1 = 2*(m + 1 + t/2) + 1` is ODD (`m' > m`), so `F y > F (2*m+1)`
        let m' := m + 1 + t / 2
        have hy : 2 * m + 1 + t + 1 = 2 * m' + 1 := by omega
        have hm_lt : m < m' := by omega
        have hf_gt : F (2 * m + 1) < F (2 * m' + 1) := hmono m m' hm_lt
        have hnlt : ¬ (F (2 * m' + 1) < F (2 * m + 1)) := by omega
        rw [hy]
        simp only [hnlt, ↓reduceIte, Nat.add_zero]
        split <;> split <;> omega

/-- Proposition 5A(d) Part 1 (Universal overtake characterization on halving odd-monotone maps):
    for EVERY map `F : Nat → Nat` with `0 < F 1`, `F(2k) = k` (`k > 0`), and `F(2m+1) < F(2m'+1)` (`m < m'`):
    (1) `m + 1 ≤ F(2m + 1)` holds automatically for every `m`;
    (2) every `y > 2m + 1` with `F y < F(2m + 1)` is strictly even and satisfies `y < 2 * F(2m + 1)`;
    (3) the total downward inversion count on `ℕ` is `invDownNat F (2m + 1) = F(2m + 1) - (m + 1)`. -/
theorem pure_order_overtake_characterization (F : Nat -> Nat)
    (hF1 : 0 < F 1)
    (heven : ∀ k, 0 < k -> F (2 * k) = k)
    (hmono : ∀ m m', m < m' -> F (2 * m + 1) < F (2 * m' + 1))
    (m y : Nat) :
    (m + 1 ≤ F (2 * m + 1)) ∧
    ((2 * m + 1 < y ∧ F y < F (2 * m + 1)) -> (y % 2 = 0 ∧ y < 2 * F (2 * m + 1))) ∧
    (invDownNat F (2 * m + 1) = F (2 * m + 1) - (m + 1)) := by
  have hlb := odd_mono_lower_bound F hF1 hmono m
  refine ⟨hlb, ?_, ?_⟩
  · rintro ⟨hy_gt, hfy_lt⟩
    by_cases hev : y % 2 = 0
    · have hk_pos : 0 < y / 2 := by omega
      have hy_eq : y = 2 * (y / 2) := by omega
      rw [hy_eq, heven (y / 2) hk_pos] at hfy_lt
      exact ⟨hev, by omega⟩
    · let m' := y / 2
      have hy_eq : y = 2 * m' + 1 := by omega
      have hm_lt : m < m' := by omega
      have hgt := hmono m m' hm_lt
      rw [hy_eq] at hfy_lt
      omega
  · unfold invDownNat
    rw [countOvertakesIn_halving_odd_mono F heven hmono m (2 * F (2 * m + 1))]
    have hnot : ¬ ((2 * F (2 * m + 1)) / 2 + 1 ≤ F (2 * m + 1) - (m + 1)) := by omega
    simp only [hnot, ↓reduceIte]

/-- Proposition 5A(d) Part 2 (Universal All-Map Pure-Order Uniqueness of `T_{3,1}`):
    across ALL maps `F : Nat → Nat` satisfying `0 < F 1`, `∀ k > 0, F(2k) = k`, and
    `∀ m < m', F(2m+1) < F(2m'+1)`, the pure-order downward inversion count on odd numbers is the
    identity `invDownNat F (2m + 1) = 2m + 1` for every `m ≥ 0` **if and only if** `F x = T_{3,1}(x)`
    for every `x > 0`. -/
theorem pure_order_halving_uniqueness (F : Nat -> Nat)
    (hF1 : 0 < F 1)
    (heven : ∀ k, 0 < k -> F (2 * k) = k)
    (hmono : ∀ m m', m < m' -> F (2 * m + 1) < F (2 * m' + 1)) :
    (∀ m : Nat, invDownNat F (2 * m + 1) = 2 * m + 1) ↔
    (∀ x : Nat, 0 < x -> F x = T31Nat x) := by
  constructor
  · intro hinv x hx
    by_cases hev : x % 2 = 0
    · have hk : 0 < x / 2 := by omega
      have hxeq : x = 2 * (x / 2) := by omega
      rw [hxeq, heven (x / 2) hk]
      simp [T31Nat]
    · let m := x / 2
      have hxeq : x = 2 * m + 1 := by omega
      have hchar := (pure_order_overtake_characterization F hF1 heven hmono m 0)
      have hlb := hchar.1
      have hcnt := hchar.2.2
      have hm_inv := hinv m
      have hfm : F (2 * m + 1) = 3 * m + 2 := by omega
      rw [hxeq, hfm]
      unfold T31Nat
      have hodd : (2 * m + 1) % 2 ≠ 0 := by omega
      simp only [hodd, ↓reduceIte]
      omega
  · intro hfeq m
    have hchar := (pure_order_overtake_characterization F hF1 heven hmono m 0).2.2
    have hpos : 0 < 2 * m + 1 := by omega
    have hfm := hfeq (2 * m + 1) hpos
    unfold T31Nat at hfm
    have hodd : (2 * m + 1) % 2 ≠ 0 := by omega
    simp only [hodd, ↓reduceIte] at hfm
    omega

/-- `t`-fold iterate of an arbitrary map `T : Nat → Nat`. -/
def iterMap (T : Nat -> Nat) : Nat -> Nat -> Nat
  | 0, x => x
  | t + 1, x => T (iterMap T t x)

private theorem iterMap_pos (T : Nat -> Nat) (hpos : ∀ x, 0 < x -> 0 < T x) :
    ∀ (t x : Nat), 0 < x -> 0 < iterMap T t x := by
  intro t
  induction t with
  | zero => intro x hx; exact hx
  | succ k ih => intro x hx; exact hpos _ (ih x hx)

private theorem iterMap_add (T : Nat -> Nat) :
    ∀ (t2 t1 x : Nat), iterMap T (t2 + t1) x = iterMap T t2 (iterMap T t1 x) := by
  intro t2 t1 x
  induction t2 with
  | zero => simp [iterMap]
  | succ k ih =>
      have hadd : (k + 1) + t1 = (k + t1) + 1 := by omega
      rw [hadd]
      simp only [iterMap, ih]

/-- Proposition 5C(1) (Universal pure strict-`<` descent equivalence):
    for EVERY positive-preserving map `T : Nat → Nat` (`∀ x > 0, 0 < T x`, in particular `T_{3,1}`),
    every `m ≥ 1` reaches `1` (`∀ m > 0, ∃ t, T^t(m) = 1`) **if and only if** the non-unit
    strict-descent survivor set is empty (`∀ m > 1, ∃ t > 0, T^t(m) < m`). -/
theorem strict_descent_iff_reaches_one (T : Nat -> Nat)
    (hpos : ∀ x, 0 < x -> 0 < T x) :
    (∀ m : Nat, 0 < m -> ∃ t : Nat, iterMap T t m = 1) ↔
    (∀ m : Nat, 1 < m -> ∃ t : Nat, 0 < t ∧ iterMap T t m < m) := by
  constructor
  · intro hreach m hm1
    rcases hreach m (by omega) with ⟨t, ht⟩
    cases t with
    | zero =>
        simp [iterMap] at ht
        omega
    | succ k =>
        exact ⟨k + 1, by omega, by omega⟩
  · intro hdip m
    induction m using Nat.strongRecOn with
    | ind m ih =>
        intro hm0
        by_cases hm1 : m = 1
        · subst hm1
          exact ⟨0, rfl⟩
        · have hgt1 : 1 < m := by omega
          rcases hdip m hgt1 with ⟨t1, _, hlt⟩
          have hm'_pos : 0 < iterMap T t1 m := iterMap_pos T hpos t1 m hm0
          rcases ih (iterMap T t1 m) hlt hm'_pos with ⟨t2, ht2⟩
          refine ⟨t2 + t1, ?_⟩
          rw [iterMap_add, ht2]

/-! ### Carrier-Free, Cone-Free, Duality-Free Virtual-Lens Seam Collapse & Zero-`gcd` Scene Exclusion -/

/-- `t`-fold iterate of an arbitrary self-map `T : X → X` on any carrier-free domain `X`. -/
def iterGen {X : Type u} (T : X -> X) : Nat -> X -> X
  | 0, x => x
  | t + 1, x => T (iterGen T t x)

private theorem iterGen_add {X : Type u} (T : X -> X) :
    ∀ (t2 t1 : Nat) (x : X), iterGen T (t2 + t1) x = iterGen T t2 (iterGen T t1 x) := by
  intro t2 t1 x
  induction t2 with
  | zero => simp [iterGen]
  | succ k ih =>
      have hadd : (k + 1) + t1 = (k + t1) + 1 := by omega
      rw [hadd]
      simp only [iterGen, ih]

/-- Universal orbit coalescence `x ~_T y` (`∃ i j, T^i(x) = T^j(y)`) defining `π_0(T)` with zero numerals or grids. -/
def Coalesces {X : Type u} (T : X -> X) (x y : X) : Prop :=
  ∃ i j : Nat, iterGen T i x = iterGen T j y

/-- Pointed partial order on `π_0(T)` anchored at `[u] = ⊥`: `[x] ⊑ [y] :\iff [x] = [u] ∨ [x] = [y]`. -/
def CoalLe {X : Type u} (T : X -> X) (u x y : X) : Prop :=
  Coalesces T x u ∨ Coalesces T x y

private theorem coalesces_refl {X : Type u} (T : X -> X) (x : X) : Coalesces T x x :=
  ⟨0, 0, rfl⟩

private theorem coalesces_symm {X : Type u} (T : X -> X) {x y : X} (h : Coalesces T x y) :
    Coalesces T y x := by
  rcases h with ⟨i, j, hij⟩
  exact ⟨j, i, hij.symm⟩

private theorem coalesces_trans {X : Type u} (T : X -> X) {x y z : X}
    (h1 : Coalesces T x y) (h2 : Coalesces T y z) : Coalesces T x z := by
  rcases h1 with ⟨i1, j1, hij1⟩
  rcases h2 with ⟨i2, j2, hij2⟩
  have ha : iterGen T (i2 + i1) x = iterGen T (i2 + j1) y := by
    rw [iterGen_add, iterGen_add, hij1]
  have hb : iterGen T (j1 + i2) y = iterGen T (j1 + j2) z := by
    rw [iterGen_add, iterGen_add, hij2]
  have hc : i2 + j1 = j1 + i2 := Nat.add_comm i2 j1
  exact ⟨i2 + i1, j1 + j2, by rw [ha, hc, hb]⟩

private theorem iterGen_invariant {X : Type u} {V : Type v}
    (T : X -> X) (L : X -> V) (hLinv : ∀ x : X, L (T x) = L x) :
    ∀ (t : Nat) (x : X), L (iterGen T t x) = L x := by
  intro t
  induction t with
  | zero => intro _; rfl
  | succ k ih =>
      intro x
      simp only [iterGen]
      rw [hLinv, ih]

private theorem invariant_of_coalesces {X : Type u} {V : Type v}
    (T : X -> X) (L : X -> V) (hLinv : ∀ x : X, L (T x) = L x)
    {x y : X} (hc : Coalesces T x y) : L x = L y := by
  rcases hc with ⟨i, j, hij⟩
  have hi := iterGen_invariant T L hLinv i x
  have hj := iterGen_invariant T L hLinv j y
  rw [← hi, ← hj, hij]

private theorem iterGen_period {X : Type u} (T : X -> X) (u : X) (p : Nat)
    (hpu : iterGen T p u = u) : ∀ k : Nat, iterGen T (k * p) u = u := by
  intro k
  induction k with
  | zero => simp [iterGen]
  | succ m ih =>
      have hmul : (m + 1) * p = p + m * p := by
        rw [Nat.succ_mul, Nat.add_comm]
      rw [hmul, iterGen_add, ih, hpu]

/-- Proposition 5C(1a) (Carrier-Free Well-Founded Descent Equivalence on Arbitrary `(X, ≺, u)`):
    for ANY type `X`, ANY well-founded strict relation `prec : X → X → Prop` with order floor `u : X`
    (`∀ x ≠ u, prec u x`), and ANY self-map `T : X → X` (zero numerals, zero base, zero modulus):
    every `x ∈ X` reaches `u` (`∀ x, ∃ t, T^t(x) = u`) **if and only if** the non-unit non-descending
    residual `M°(T) := {x ≠ u : ∀ t > 0, ¬(T^t(x) ≺ x)}` is empty. -/
theorem well_founded_strict_descent_iff_reaches_unit {X : Type u}
    (prec : X -> X -> Prop) (hwf : WellFounded prec)
    (u : X) (hfloor : ∀ x : X, x ≠ u -> prec u x)
    (T : X -> X) :
    (∀ x : X, ∃ t : Nat, iterGen T t x = u) ↔
    (∀ x : X, x ≠ u -> ∃ t : Nat, 0 < t ∧ prec (iterGen T t x) x) := by
  constructor
  · intro hreach x hx
    rcases hreach x with ⟨t, ht⟩
    cases t with
    | zero =>
        simp only [iterGen] at ht
        exact False.elim (hx ht)
    | succ k =>
        refine ⟨k + 1, by omega, ?_⟩
        rw [ht]
        exact hfloor x hx
  · intro hdip x
    refine hwf.induction (C := fun z => ∃ t : Nat, iterGen T t z = u) x ?_
    intro y ih
    by_cases hy : y = u
    · subst hy
      exact ⟨0, rfl⟩
    · rcases hdip y hy with ⟨t1, _, hlt⟩
      rcases ih (iterGen T t1 y) hlt with ⟨t2, ht2⟩
      refine ⟨t2 + t1, ?_⟩
      rw [iterGen_add, ht2]

/-- Proposition 5C(4a) (Carrier-Free, Duality-Free, Cone-Free Oriented Seam-Pinch Collapse):
    let `(X, prec)` be ANY well-founded strictly ordered domain with unit `u : X`, and let `(V, leV, bot)`
    be ANY partially ordered set with bottom `bot` (`∀ v, leV v v`, `leV a b → leV b a → a = b`,
    `∀ v, leV bot v` — no vector space, no scalar cone, no subtraction, no linear functional).
    For ANY map `T : X → X`, ANY `T`-invariant reading `L : X → V` anchored at `L u = bot`,
    and ANY strictly descending reduction `R : X → X` (`∀ x ≠ u, prec (R x) x`) whose internal steps
    follow `T`-coalescence (`∀ x ≠ u, ¬ Seam x → Coalesces T x (R x)`):
    one-sided seam order `∀ y ≠ u, Seam y → leV (L y) (L (R y))` holds **if and only if** `∀ x, L x = bot`. -/
theorem pure_order_antisymmetry_seam_collapse {X : Type u} {V : Type v}
    (prec : X -> X -> Prop) (hwf : WellFounded prec) (u : X)
    (leV : V -> V -> Prop)
    (hrefl : ∀ v : V, leV v v)
    (hanti : ∀ a b : V, leV a b -> leV b a -> a = b)
    (bot : V) (hbot : ∀ v : V, leV bot v)
    (T : X -> X) (L : X -> V) (hLu : L u = bot) (hLinv : ∀ x : X, L (T x) = L x)
    (R : X -> X) (hR : ∀ x : X, x ≠ u -> prec (R x) x)
    (Seam : X -> Prop) (hint : ∀ x : X, x ≠ u -> ¬ Seam x -> Coalesces T x (R x)) :
    (∀ y : X, y ≠ u -> Seam y -> leV (L y) (L (R y))) ↔
    (∀ x : X, L x = bot) := by
  constructor
  · intro hseam x
    refine hwf.induction (C := fun z => L z = bot) x ?_
    intro y ih
    by_cases hy : y = u
    · subst hy
      exact hLu
    · have hrec : L (R y) = bot := ih (R y) (hR y hy)
      by_cases hs : Seam y
      · have hle : leV (L y) bot := by
          rw [← hrec]
          exact hseam y hy hs
        exact hanti (L y) bot hle (hbot (L y))
      · have heq : L y = L (R y) := invariant_of_coalesces T L hLinv (hint y hy hs)
        rw [heq, hrec]
  · intro hzero y _ _
    rw [hzero y, hzero (R y)]
    exact hrefl bot

/-- Proposition 5C(4b) (Universal Coalescence Quotient Lens `π_0(T)` Collapse):
    for ANY well-founded `(X, prec, u)` and ANY map `T : X → X` whose scene unit `u` is periodic
    (`0 < p`, `T^p(u) = u`), `CoalLe T u` is a pointed partial order on `π_0(T)` anchored at `[u] = ⊥`,
    and one-sided seam coalescence `∀ y ≠ u, Seam y → CoalLe T u y (R y)` holds **if and only if**
    every `x ∈ X` reaches `u` (`∀ x, ∃ t, T^t(x) = u`). -/
theorem universal_coalescence_lens_collapse {X : Type u}
    (prec : X -> X -> Prop) (hwf : WellFounded prec) (u : X)
    (T : X -> X) (p : Nat) (hp_pos : 0 < p) (hpu : iterGen T p u = u)
    (R : X -> X) (hR : ∀ x : X, x ≠ u -> prec (R x) x)
    (Seam : X -> Prop) (hint : ∀ x : X, x ≠ u -> ¬ Seam x -> Coalesces T x (R x)) :
    ((∀ x : X, CoalLe T u u x) ∧
     (∀ x : X, CoalLe T u x x) ∧
     (∀ a b : X, CoalLe T u a b -> CoalLe T u b a -> Coalesces T a b)) ∧
    ((∀ y : X, y ≠ u -> Seam y -> CoalLe T u y (R y)) ↔
     (∀ x : X, ∃ t : Nat, iterGen T t x = u)) := by
  refine ⟨⟨?_, ?_, ?_⟩, ?_⟩
  · intro _; exact Or.inl (coalesces_refl T u)
  · intro x; exact Or.inr (coalesces_refl T x)
  · intro a b hab hba
    rcases hab with hau | hab'
    · rcases hba with hbu | hba'
      · exact coalesces_trans T hau (coalesces_symm T hbu)
      · exact coalesces_symm T hba'
    · exact hab'
  · constructor
    · intro hseam x
      have hcoal : Coalesces T x u := by
        refine hwf.induction (C := fun z => Coalesces T z u) x ?_
        intro y ih
        by_cases hy : y = u
        · rw [hy]
          exact coalesces_refl T u
        · have hrec : Coalesces T (R y) u := ih (R y) (hR y hy)
          by_cases hs : Seam y
          · rcases hseam y hy hs with hyu | hyr
            · exact hyu
            · exact coalesces_trans T hyr hrec
          · exact coalesces_trans T (hint y hy hs) hrec
      rcases hcoal with ⟨i, j, hij⟩
      have hjp : j ≤ j * p := Nat.le_mul_of_pos_right j hp_pos
      let d := j * p - j
      have hd : d + j = j * p := by omega
      refine ⟨d + i, ?_⟩
      rw [iterGen_add, hij, ← iterGen_add, hd]
      exact iterGen_period T u p hpu j
    · intro hreach y _ _
      rcases hreach y with ⟨t, ht⟩
      exact Or.inl ⟨t, 0, ht⟩

/-- Zero-arithmetic bitwise defect-mask containment (`a ⊑_mask b` iff every set bit of `a` is set in `b`). -/
def BitMaskLe (a b : Nat) : Prop :=
  ∀ i : Nat, a.testBit i = true -> b.testBit i = true

private theorem bitMaskLe_refl (a : Nat) : BitMaskLe a a :=
  fun _ h => h

private theorem bitMaskLe_antisymm (a b : Nat) (hab : BitMaskLe a b) (hba : BitMaskLe b a) :
    a = b := by
  apply Nat.eq_of_testBit_eq
  intro i
  cases ha : a.testBit i <;> cases hb : b.testBit i
  · rfl
  · have h := hba i hb; rw [ha] at h; contradiction
  · have h := hab i ha; rw [hb] at h; contradiction
  · rfl

private theorem bitMaskLe_zero (a : Nat) : BitMaskLe 0 a := by
  intro i hi
  rw [Nat.zero_testBit] at hi
  contradiction

/-- Proposition 5C(4c) (Virtual-Lens Invariance Across Complement-Fiber, Multi-Reader, Aperture, and Bitwise Lenses):
    because only well-founded descent and partial-order antisymmetry enter `pure_order_antisymmetry_seam_collapse`,
    the collapse holds invariant across every order-faithful tangible or virtual lens:
    (1) any bottom-preserving, bottom-reflecting virtual lens `phi : V → W` into `(W, leW, botW)`;
    (2) the complement-fiber (`K \ H`) subset-inclusion lens `U(y) ⊆ U(R(y)) ⟺ U ≡ ∅`;
    (3) the multi-reader scene-refinement product lattice `∏_a V_a` (collapsing all coupled scene readers at once);
    (4) the bounded Cayley virtual-aperture eversion `(a - 1)/(a + 1) ∈ [0, 1)` on `[1, ∞)` (order-faithful);
    (5) the zero-arithmetic bitwise defect-mask containment lens `BitMaskLe (mask y) (mask (R y)) ⟺ mask ≡ 0`. -/
theorem virtual_lens_order_faithful_collapse {X : Type u}
    (prec : X -> X -> Prop) (hwf : WellFounded prec) (u : X)
    (T : X -> X) (R : X -> X) (hR : ∀ x : X, x ≠ u -> prec (R x) x)
    (Seam : X -> Prop) (hint : ∀ x : X, x ≠ u -> ¬ Seam x -> Coalesces T x (R x)) :
    (∀ {V : Type v} {W : Type w}
      (leW : W -> W -> Prop) (_ : ∀ w : W, leW w w)
      (_ : ∀ w1 w2 : W, leW w1 w2 -> leW w2 w1 -> w1 = w2)
      (botV : V) (botW : W) (_ : ∀ w : W, leW botW w)
      (phi : V -> W) (_ : phi botV = botW) (_ : ∀ v : V, phi v = botW -> v = botV)
      (L : X -> V) (_ : L u = botV) (_ : ∀ x : X, L (T x) = L x),
      (∀ y : X, y ≠ u -> Seam y -> leW (phi (L y)) (phi (L (R y)))) ↔ (∀ x : X, L x = botV)) ∧
    (∀ {K : Type v} (U : X -> K -> Prop) (_ : ∀ k : K, ¬ U u k) (_ : ∀ (x : X) (k : K), U (T x) k ↔ U x k),
      (∀ y : X, y ≠ u -> Seam y -> ∀ k : K, U y k -> U (R y) k) ↔ (∀ (x : X) (k : K), ¬ U x k)) ∧
    (∀ {Alpha : Type v} {Va : Alpha -> Type w}
      (leA : ∀ a : Alpha, Va a -> Va a -> Prop)
      (_ : ∀ (a : Alpha) (v : Va a), leA a v v)
      (_ : ∀ (a : Alpha) (v1 v2 : Va a), leA a v1 v2 -> leA a v2 v1 -> v1 = v2)
      (botA : ∀ a : Alpha, Va a) (_ : ∀ (a : Alpha) (v : Va a), leA a (botA a) v)
      (M : X -> ∀ a : Alpha, Va a) (_ : ∀ a : Alpha, M u a = botA a) (_ : ∀ (x : X) (a : Alpha), M (T x) a = M x a),
      (∀ y : X, y ≠ u -> Seam y -> ∀ a : Alpha, leA a (M y a) (M (R y) a)) ↔
      (∀ (x : X) (a : Alpha), M x a = botA a)) ∧
    (∀ a b : Int, 1 ≤ a -> 1 ≤ b ->
      0 < a + 1 ∧ 0 < b + 1 ∧ 0 ≤ a - 1 ∧ a - 1 < a + 1 ∧
      ((a - 1) * (b + 1) ≤ (b - 1) * (a + 1) ↔ a ≤ b)) ∧
    (∀ (mask : X -> Nat) (_ : mask u = 0) (_ : ∀ x : X, mask (T x) = mask x),
      (∀ y : X, y ≠ u -> Seam y -> BitMaskLe (mask y) (mask (R y))) ↔ (∀ x : X, mask x = 0)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro V W leW hreflW hantiW botV botW hbotW phi hphi_bot hphi_refl L hLu hLinv
    have hcomp := pure_order_antisymmetry_seam_collapse prec hwf u leW hreflW hantiW botW hbotW
      T (fun x => phi (L x)) (by rw [hLu, hphi_bot]) (fun x => by rw [hLinv]) R hR Seam hint
    constructor
    · intro hs x
      exact hphi_refl (L x) (hcomp.mp hs x)
    · intro hz
      apply hcomp.mpr
      intro x
      rw [hz x, hphi_bot]
  · intro K U hUu hUinv
    have hcomp := pure_order_antisymmetry_seam_collapse prec hwf u
      (fun (A B : K -> Prop) => ∀ k : K, A k -> B k)
      (fun _ _ h => h)
      (fun A B hab hba => funext (fun k => propext ⟨hab k, hba k⟩))
      (fun _ : K => False)
      (fun _ _ h => False.elim h)
      T U
      (funext (fun k => propext ⟨fun h => False.elim (hUu k h), False.elim⟩))
      (fun x => funext (fun k => propext (hUinv x k)))
      R hR Seam hint
    constructor
    · intro hs x k hxk
      have hx := hcomp.mp hs x
      have hfalse : (U x = fun _ : K => False) := hx
      rw [hfalse] at hxk
      exact hxk
    · intro hno
      apply hcomp.mpr
      intro x
      exact funext (fun k => propext ⟨fun h => False.elim (hno x k h), False.elim⟩)
  · intro Alpha Va leA hreflA hantiA botA hbotA M hMu hMinv
    have hcomp := pure_order_antisymmetry_seam_collapse prec hwf u
      (fun (f g : ∀ a : Alpha, Va a) => ∀ a : Alpha, leA a (f a) (g a))
      (fun _ a => hreflA a _)
      (fun f g hfg hgf => funext (fun a => hantiA a (f a) (g a) (hfg a) (hgf a)))
      botA
      (fun _ a => hbotA a _)
      T M
      (funext hMu)
      (fun x => funext (hMinv x))
      R hR Seam hint
    constructor
    · intro hs x a
      exact congrFun (hcomp.mp hs x) a
    · intro hz
      apply hcomp.mpr
      intro x
      exact funext (hz x)
  · intro a b ha hb
    refine ⟨by omega, by omega, by omega, by omega, ?_⟩
    have hdiff : (b - 1) * (a + 1) - (a - 1) * (b + 1) = 2 * (b - a) := by
      rw [Int.sub_mul, Int.sub_mul, Int.mul_add b a 1, Int.mul_add a b 1,
        Int.one_mul, Int.one_mul, Int.mul_one, Int.mul_one, Int.mul_comm b a]
      omega
    omega
  · intro mask hmu hminv
    exact pure_order_antisymmetry_seam_collapse prec hwf u
      BitMaskLe bitMaskLe_refl bitMaskLe_antisymm 0 bitMaskLe_zero
      T mask hmu hminv R hR Seam hint

/-- Strictly descending order-reduction `R` on `ℕ_{>0}` for `T_{3,1}` (`R(1) = 1`, `R(2m) = m`,
    `R(4k+1) = 3k+1`, `R(4k+3) = 2k+1`) and `R_{-1}` for `T_{3,-1}`. -/
def R31Nat (x : Nat) : Nat :=
  if x ≤ 1 then 1
  else if x % 2 = 0 then x / 2
  else if x % 4 = 1 then (3 * x + 1) / 4
  else (x - 1) / 2

def T3m1Nat (x : Nat) : Nat :=
  if x % 2 = 0 then x / 2 else (3 * x - 1) / 2

def R3m1Nat (x : Nat) : Nat :=
  if x ≤ 1 then 1
  else if x % 2 = 0 then x / 2
  else if x % 4 = 3 then (3 * x - 1) / 4
  else (x + 1) / 2

private theorem R31Nat_bounds (x : Nat) (hx : 1 < x) :
    1 ≤ R31Nat x ∧ R31Nat x < x := by
  unfold R31Nat
  have hnot1 : ¬ (x ≤ 1) := by omega
  simp only [hnot1, ↓reduceIte]
  by_cases h2 : x % 2 = 0
  · simp only [h2, ↓reduceIte]; omega
  · by_cases h4 : x % 4 = 1
    · simp only [h2, h4, ↓reduceIte]; omega
    · simp only [h2, h4, ↓reduceIte]; omega

/-- Proposition 5C(4d) (Cone-Free Partial-Order Seam Specialization on `T_{3,1}` — Zero `Int` Subtraction, Zero `mod 24`):
    for ANY partially ordered set `(V, leV, bot)` and ANY `T_{3,1}`-invariant reading `L : Nat → V` on `ℕ_{>0}`
    (`L 1 = bot`, `∀ x > 0, L (T31Nat x) = L x`), internal descent holds automatically on `2m` and `4k+1`,
    so one-sided seam order `∀ k, leV (L (4*k+3)) (L (2*k+1))` holds **if and only if** `∀ x > 0, L x = bot`. -/
theorem poset_seam_collapse_T31 {V : Type v}
    (leV : V -> V -> Prop)
    (hrefl : ∀ v : V, leV v v)
    (hanti : ∀ a b : V, leV a b -> leV b a -> a = b)
    (bot : V) (hbot : ∀ v : V, leV bot v)
    (L : Nat -> V) (hL1 : L 1 = bot) (hLinv : ∀ x : Nat, 0 < x -> L (T31Nat x) = L x) :
    (∀ k : Nat, leV (L (4 * k + 3)) (L (2 * k + 1))) ↔
    (∀ x : Nat, 0 < x -> L x = bot) := by
  constructor
  · intro hseam x
    induction x using Nat.strongRecOn with
    | ind x ih =>
        intro hx
        by_cases hx1 : x = 1
        · subst hx1; exact hL1
        · have hgt : 1 < x := by omega
          have hb := R31Nat_bounds x hgt
          have hrec : L (R31Nat x) = bot := ih (R31Nat x) hb.2 (by omega)
          have hnot1 : ¬ (x ≤ 1) := by omega
          by_cases h2 : x % 2 = 0
          · have hrx : R31Nat x = x / 2 := by
              unfold R31Nat; simp only [hnot1, h2, ↓reduceIte]
            have htx : T31Nat x = x / 2 := by
              unfold T31Nat; simp only [h2, ↓reduceIte]
            have heq := hLinv x hx
            rw [htx, ← hrx] at heq
            rw [← heq, hrec]
          · by_cases h41 : x % 4 = 1
            · let k := x / 4
              have hrx : R31Nat x = 3 * k + 1 := by
                unfold R31Nat; simp only [hnot1, h2, h41, ↓reduceIte]; omega
              have ht1 : T31Nat x = 6 * k + 2 := by
                unfold T31Nat; simp only [h2, ↓reduceIte]; omega
              have ht2 : T31Nat (6 * k + 2) = 3 * k + 1 := by
                unfold T31Nat
                have hev : (6 * k + 2) % 2 = 0 := by omega
                simp only [hev, ↓reduceIte]; omega
              have e1 := hLinv x hx
              have e2 := hLinv (6 * k + 2) (by omega)
              rw [ht1] at e1
              rw [ht2, ← hrx] at e2
              rw [← e1, ← e2, hrec]
            · let k := (x - 3) / 4
              have hxeq : x = 4 * k + 3 := by omega
              have hrx : R31Nat x = 2 * k + 1 := by
                unfold R31Nat; simp only [hnot1, h2, h41, ↓reduceIte]; omega
              have hs := hseam k
              rw [← hxeq, ← hrx, hrec] at hs
              exact hanti (L x) bot hs (hbot (L x))
  · intro hz k
    rw [hz (4 * k + 3) (by omega), hz (2 * k + 1) (by omega)]
    exact hrefl bot

private theorem T3m1_cycle5_closed :
    ∀ t : Nat, iterGen T3m1Nat t 5 = 5 ∨ iterGen T3m1Nat t 5 = 7 ∨ iterGen T3m1Nat t 5 = 10 := by
  intro t
  induction t with
  | zero => exact Or.inl rfl
  | succ m ih =>
      simp only [iterGen]
      rcases ih with h5 | h7 | h10
      · rw [h5]; exact Or.inr (Or.inl (by decide))
      · rw [h7]; exact Or.inr (Or.inr (by decide))
      · rw [h10]; exact Or.inl (by decide)

private theorem T3m1_one_fixed :
    ∀ t : Nat, iterGen T3m1Nat t 1 = 1 := by
  intro t
  induction t with
  | zero => rfl
  | succ m ih =>
      simp only [iterGen, ih]
      decide

/-- Proposition 5C(2a) (Zero-`gcd`, Duality-Free Native Scene Exclusion — Dissolving the `gcd` Cleave):
    every shifted or reversed scene fails natively in `(ℕ_{>0}, <)` without `gcd` splits or a `POS/NEG` mirror:
    (1) for every odd `q = 2k + 3 ≥ 3`, the scene unit `{q, 2q}` sits strictly above the order floor `1`
        and every iterate of q stays in this cycle. The minimum 1 is excluded from the descent test.
    (2) cycle integrality is the direct zero-remainder balance `W_w * x_0 = M_w * x_0 + q * C_w ↔ mu_w * x_0 = q * C_w`
        (`mu_w = W_w - M_w`), with zero `gcd(q, mu_w)` factor split — illustrated at `(L, k) = (11, 7)`
        (`mu_w = -139`, `C_w = 2363 = 17 * 139`), where `139 ∣ 1 * 2363` even though `1` and `139` share no
        common divisor `d > 1` (exposing why `gcd(q, |mu_w|)` is blind to `q = 1`);
    (3) on `(ℕ_{>0}, <)`, `T_{3,-1}` violates seam coalescence natively at `y = 5` (`R_{-1}(5) = 3`):
        for ALL iterate pairs `(i, j)`, `5` never coalesces with `1` or with `3` (`¬ CoalLe T3m1Nat 1 5 (R3m1Nat 5)`). -/
theorem zero_gcd_scene_floor_and_remainder_exclusion
    (k : Nat) (W_w M_w q C_w x_0 : Int) :
    let qPos : Int := 2 * (k : Int) + 3
    let mu_w : Int := W_w - M_w
    (1 < qPos ∧ 1 < T3q qPos 1 ∧
      ∀ n, iterGen (T3q qPos) n qPos = qPos ∨ iterGen (T3q qPos) n qPos = 2 * qPos) ∧
    ((W_w * x_0 = M_w * x_0 + q * C_w ↔ mu_w * x_0 = q * C_w) ∧
     (1 : Int) * 2363 = 139 * 17 ∧
     ¬ (∃ d : Int, 1 < d ∧ d ∣ (1 : Int))) ∧
    (R3m1Nat 5 = 3 ∧ ¬ Coalesces T3m1Nat 5 1 ∧ ¬ Coalesces T3m1Nat 5 3 ∧
     ¬ CoalLe T3m1Nat 1 5 (R3m1Nat 5)) := by
  intro qPos mu_w
  refine ⟨?_, ?_, ?_⟩
  · refine ⟨by dsimp [qPos]; omega, ?_, ?_⟩
    · unfold T3q; dsimp [qPos]; omega
    · intro n
      induction n with
      | zero => exact Or.inl rfl
      | succ n ih =>
        rw [iterGen]
        rcases ih with h | h
        · right
          rw [h]
          unfold T3q
          dsimp [qPos]
          split <;> omega
        · left
          rw [h]
          unfold T3q
          dsimp [qPos]
          split <;> omega
  · refine ⟨?_, by omega, ?_⟩
    · dsimp [mu_w]
      rw [Int.sub_mul]
      omega
    · rintro ⟨d, hd1, ⟨c, hc⟩⟩
      have hpos : 0 < c := by
        by_cases hle : c ≤ 0
        · have : d * c ≤ d * 0 := Int.mul_le_mul_of_nonneg_left hle (by omega)
          omega
        · omega
      have hge : 1 * 1 < d * c := by
        have h1 : 1 * c < d * c := Int.mul_lt_mul_of_pos_right hd1 hpos
        have h2 : 1 ≤ 1 * c := by omega
        omega
      omega
  · have hno1 : ¬ Coalesces T3m1Nat 5 1 := by
      rintro ⟨i, j, hij⟩
      rw [T3m1_one_fixed j] at hij
      rcases T3m1_cycle5_closed i with h5 | h7 | h10 <;> omega
    have hno3 : ¬ Coalesces T3m1Nat 5 3 := by
      rintro ⟨i, j, hij⟩
      have happ : iterGen T3m1Nat (3 + i) 5 = iterGen T3m1Nat (3 + j) 3 := by
        rw [iterGen_add, iterGen_add, hij]
      have h3 : iterGen T3m1Nat (3 + j) 3 = 1 := by
        have hc : 3 + j = j + 3 := Nat.add_comm 3 j
        rw [hc, iterGen_add]
        have h31 : iterGen T3m1Nat 3 3 = 1 := by decide
        rw [h31]
        exact T3m1_one_fixed j
      rw [h3] at happ
      rcases T3m1_cycle5_closed (3 + i) with h5 | h7 | h10 <;> omega
    have hr5 : R3m1Nat 5 = 3 := by decide
    refine ⟨hr5, hno1, hno3, ?_⟩
    rw [hr5]
    rintro (h1 | h3)
    · exact hno1 h1
    · exact hno3 h3

/-- Proposition 5C(2b) (Universal elimination of alternate odd shifts `q ≠ 1` across `ℤ_{>0}`):
    (1) for every odd `q = 2*k + 3 ≥ 3`, `T_{3,q}` maps `ℤ_{>0}` into `ℤ_{>0}`, has scene unit
        `{q, 2q}`, and satisfies `T_{3,q}(1) > 1` so `1` sits strictly below the scene unit;
    (2) on word `w = 1100` (`μ = 7`), every odd zero-remainder shift `q = 7 * (2*s + 1)` satisfies
        `q * C_w = μ * x_0` and creates `5*(2s+1) → 11*(2s+1) → 20*(2s+1) → 10*(2s+1) → 5*(2s+1)`;
    (3) for every odd `q = -(2*k + 3) ≤ -3`, `T_{3,q}(1) ≤ 0` exits `ℤ_{>0}`, while at `q = -1`,
        `T_{3,-1}` holds the non-unit cycle `5 → 7 → 10 → 5`. -/
theorem alternate_odd_shift_subunit_and_torsion_trap (k s : Nat) (x : Int) :
    let qPos : Int := 2 * (k : Int) + 3
    let uMult : Int := 2 * (s : Int) + 1
    let qPunc : Int := 7 * uMult
    let qNeg : Int := -(2 * (k : Int) + 3)
    (T3q qPos qPos = 2 * qPos ∧ T3q qPos (2 * qPos) = qPos ∧
      1 < T3q qPos 1 ∧ (0 < x -> 0 < T3q qPos x)) ∧
    (T3q qPunc (5 * uMult) = 11 * uMult ∧
      T3q qPunc (11 * uMult) = 20 * uMult ∧
      T3q qPunc (20 * uMult) = 10 * uMult ∧
      T3q qPunc (10 * uMult) = 5 * uMult) ∧
    (T3q qNeg 1 ≤ 0 ∧ T3q (-1) 1 = 1 ∧
      T3q (-1) 5 = 7 ∧ T3q (-1) 7 = 10 ∧ T3q (-1) 10 = 5) := by
  intro qPos uMult qPunc qNeg
  refine ⟨?_, ?_, ?_⟩
  · have hq_odd : qPos % 2 ≠ 0 := by dsimp [qPos]; omega
    have h2q_ev : (2 * qPos) % 2 = 0 := by dsimp [qPos]; omega
    refine ⟨?_, ?_, ?_, ?_⟩
    · simp only [T3q, hq_odd, ↓reduceIte]; dsimp [qPos]; omega
    · simp only [T3q, h2q_ev, ↓reduceIte]; dsimp [qPos]; omega
    · simp only [T3q]; dsimp [qPos]; omega
    · intro hx
      unfold T3q
      by_cases hpar : x % 2 = 0
      · simp only [hpar, ↓reduceIte]; omega
      · simp only [hpar, ↓reduceIte]; dsimp [qPos]; omega
  · have h5_odd : (5 * uMult) % 2 ≠ 0 := by dsimp [uMult]; omega
    have h11_odd : (11 * uMult) % 2 ≠ 0 := by dsimp [uMult]; omega
    have h20_ev : (20 * uMult) % 2 = 0 := by dsimp [uMult]; omega
    have h10_ev : (10 * uMult) % 2 = 0 := by dsimp [uMult]; omega
    refine ⟨?_, ?_, ?_, ?_⟩
    · simp only [T3q, h5_odd, ↓reduceIte]; dsimp [qPunc, uMult]; omega
    · simp only [T3q, h11_odd, ↓reduceIte]; dsimp [qPunc, uMult]; omega
    · simp only [T3q, h20_ev, ↓reduceIte]; dsimp [uMult]; omega
    · simp only [T3q, h10_ev, ↓reduceIte]; dsimp [uMult]; omega
  · refine ⟨?_, by decide, by decide, by decide, by decide⟩
    unfold T3q; dsimp [qNeg]; omega

/-- Proposition 5C(3) (High-bit zero-carry quotient recurrence):
    decomposing `x_m = (2 * scale) * q_m + r_m` (`0 < scale`, `r_m < 2 * scale`) under `T_{3,1}`:
    (1) on an even step (`r_m % 2 = 0`), `T_{3,1}(x_m) = scale * q_m + r_m / 2` with `r_m / 2 < scale`;
    (2) on an odd step (`r_m % 2 = 1`), with boundary carry `b_next := (3 * r_m + 1) / (2 * scale)`,
        one has `b_next ≤ 2`, `(b_next = 0 ↔ 3 * r_m + 1 < 2 * scale)`,
        `T_{3,1}(x_m) = scale * (3 * q_m + b_next) + ((3 * r_m + 1) % (2 * scale)) / 2`,
        and `((3 * r_m + 1) % (2 * scale)) / 2 < scale`. -/
theorem zero_carry_high_bit_quotient_step (scale q_m r_m : Nat)
    (hscale : 0 < scale) (hrm : r_m < 2 * scale) :
    let x_m := (2 * scale) * q_m + r_m
    let b_next := (3 * r_m + 1) / (2 * scale)
    let r_odd_next := ((3 * r_m + 1) % (2 * scale)) / 2
    (r_m % 2 = 0 -> T31Nat x_m = scale * q_m + r_m / 2 ∧ r_m / 2 < scale) ∧
    (r_m % 2 = 1 ->
      b_next ≤ 2 ∧
      (b_next = 0 ↔ 3 * r_m + 1 < 2 * scale) ∧
      T31Nat x_m = scale * (3 * q_m + b_next) + r_odd_next ∧
      r_odd_next < scale) := by
  intro x_m b_next r_odd_next
  refine ⟨?_, ?_⟩
  · intro hev
    have hx_eq : x_m = 2 * (scale * q_m + r_m / 2) := by
      dsimp [x_m]
      rw [Nat.mul_add 2 (scale * q_m) (r_m / 2), ← Nat.mul_assoc]
      omega
    have hx_ev : x_m % 2 = 0 := by rw [hx_eq]; omega
    unfold T31Nat
    simp only [hx_ev, ↓reduceIte]
    refine ⟨?_, by omega⟩
    rw [hx_eq]
    omega
  · intro hodd
    have hx_eq : x_m = 2 * (scale * q_m + r_m / 2) + 1 := by
      dsimp [x_m]
      rw [Nat.mul_add 2 (scale * q_m) (r_m / 2), ← Nat.mul_assoc]
      omega
    have hx_odd : x_m % 2 ≠ 0 := by rw [hx_eq]; omega
    have h2s_pos : 0 < 2 * scale := by omega
    have hb_le : b_next ≤ 2 := by
      dsimp [b_next]
      have hdm0 := Nat.div_add_mod (3 * r_m + 1) (2 * scale)
      have hmod0 := Nat.mod_lt (3 * r_m + 1) h2s_pos
      generalize (3 * r_m + 1) / (2 * scale) = qv at hdm0
      match qv with
      | 0 => omega
      | 1 => omega
      | 2 => omega
      | n + 3 =>
          have hmul : (2 * scale) * (n + 3) = (2 * scale) * n + (2 * scale) * 3 :=
            Nat.mul_add (2 * scale) n 3
          omega
    have hb0_iff : b_next = 0 ↔ 3 * r_m + 1 < 2 * scale := by
      dsimp [b_next]
      constructor
      · intro h0
        have hdm0 := Nat.div_add_mod (3 * r_m + 1) (2 * scale)
        have hlt := Nat.mod_lt (3 * r_m + 1) h2s_pos
        rw [h0, Nat.mul_zero] at hdm0
        omega
      · exact Nat.div_eq_of_lt
    have hdm := Nat.div_add_mod (3 * r_m + 1) (2 * scale)
    have hmod_lt := Nat.mod_lt (3 * r_m + 1) h2s_pos
    have hmod_ev : ((3 * r_m + 1) % (2 * scale)) % 2 = 0 := by
      have hmod_par : ((3 * r_m + 1) % (2 * scale)) % 2 = (3 * r_m + 1) % 2 :=
        Nat.mod_mod_of_dvd (3 * r_m + 1) ⟨scale, rfl⟩
      omega
    refine ⟨hb_le, hb0_iff, ?_, by dsimp [r_odd_next]; omega⟩
    unfold T31Nat
    simp only [hx_odd, ↓reduceIte]
    have h3x : 3 * x_m + 1 = 2 * (scale * (3 * q_m + b_next) + r_odd_next) := by
      have h1 : 3 * x_m + 1 = (2 * scale) * (3 * q_m) + (3 * r_m + 1) := by
        dsimp [x_m]
        rw [Nat.mul_add]
        have : 3 * ((2 * scale) * q_m) = (2 * scale) * (3 * q_m) := by ac_rfl
        omega
      have h2 : (3 * r_m + 1) = (2 * scale) * b_next + 2 * r_odd_next := by
        dsimp [b_next, r_odd_next]
        omega
      have h3 : (2 * scale) * (3 * q_m) + (2 * scale) * b_next =
          2 * (scale * (3 * q_m + b_next)) := by
        rw [← Nat.mul_add, Nat.mul_assoc]
      calc 3 * x_m + 1
          = (2 * scale) * (3 * q_m) + (3 * r_m + 1) := h1
        _ = (2 * scale) * (3 * q_m) + ((2 * scale) * b_next + 2 * r_odd_next) := by rw [h2]
        _ = ((2 * scale) * (3 * q_m) + (2 * scale) * b_next) + 2 * r_odd_next := by omega
        _ = 2 * (scale * (3 * q_m + b_next)) + 2 * r_odd_next := by rw [h3]
        _ = 2 * (scale * (3 * q_m + b_next) + r_odd_next) := (Nat.mul_add 2 _ _).symm
    rw [h3x]
    omega

private theorem countOvertakesIn_ge_even (F : Nat -> Nat)
    (heven : ∀ k, 0 < k -> F (2 * k) = k)
    (m : Nat) :
    ∀ s : Nat,
      (if s / 2 + 1 ≤ F (2 * m + 1) - (m + 1) then (s + 1) / 2
       else F (2 * m + 1) - (m + 1)) ≤
      countOvertakesIn F (2 * m + 1) s := by
  intro s
  induction s with
  | zero =>
      simp only [countOvertakesIn]
      split <;> omega
  | succ t ih =>
      simp only [countOvertakesIn]
      by_cases hpar : t % 2 = 0
      · let k := m + 1 + t / 2
        have hy : 2 * m + 1 + t + 1 = 2 * k := by omega
        have hk_pos : 0 < k := by omega
        rw [hy, heven k hk_pos]
        by_cases hlt : k < F (2 * m + 1)
        · simp only [hlt, ↓reduceIte]
          split <;> split at ih <;> omega
        · simp only [hlt, ↓reduceIte]
          split <;> split at ih <;> omega
      · split <;> split <;> split at ih <;> omega

private theorem countOvertakesIn_eq_even_of_no_odd (F : Nat -> Nat)
    (heven : ∀ k, 0 < k -> F (2 * k) = k)
    (m : Nat)
    (hno_odd : ∀ m', m < m' -> ¬ (F (2 * m' + 1) < F (2 * m + 1))) :
    ∀ s : Nat,
      countOvertakesIn F (2 * m + 1) s =
        if s / 2 + 1 ≤ F (2 * m + 1) - (m + 1) then (s + 1) / 2
        else F (2 * m + 1) - (m + 1) := by
  intro s
  induction s with
  | zero =>
      simp only [countOvertakesIn]
      split <;> omega
  | succ t ih =>
      simp only [countOvertakesIn, ih]
      by_cases hpar : t % 2 = 0
      · let k := m + 1 + t / 2
        have hy : 2 * m + 1 + t + 1 = 2 * k := by omega
        have hk_pos : 0 < k := by omega
        rw [hy, heven k hk_pos]
        by_cases hlt : k < F (2 * m + 1)
        · simp only [hlt, ↓reduceIte]
          split <;> split <;> omega
        · simp only [hlt, ↓reduceIte]
          split <;> split <;> omega
      · let m' := m + 1 + t / 2
        have hy : 2 * m + 1 + t + 1 = 2 * m' + 1 := by omega
        have hm_lt : m < m' := by omega
        have hnlt : ¬ (F (2 * m' + 1) < F (2 * m + 1)) := hno_odd m' hm_lt
        rw [hy]
        simp only [hnlt, ↓reduceIte, Nat.add_zero]
        split <;> split <;> omega

/-- Proposition 5A(d) Unrestricted (Universal All-Map Pure-Order Uniqueness of `T_{3,1}` with ZERO odd-monotonicity assumption):
    across ALL maps `F : Nat → Nat` satisfying ONLY `∀ k > 0, F(2k) = k` (no affine, polynomial, or odd-monotonicity
    hypothesis), the total downward inversion count on odd numbers stabilizes to `2m + 1` (i.e., there exists `S_m`
    such that for all `s ≥ S_m`, `countOvertakesIn F (2m + 1) s = 2m + 1`) for every `m ≥ 0`
    **if and only if** `F x = T_{3,1}(x)` for every `x > 0`. -/
theorem pure_order_halving_uniqueness_unrestricted (F : Nat -> Nat)
    (heven : ∀ k, 0 < k -> F (2 * k) = k) :
    (∀ m : Nat, ∃ S : Nat, ∀ s : Nat, S ≤ s -> countOvertakesIn F (2 * m + 1) s = 2 * m + 1) ↔
    (∀ x : Nat, 0 < x -> F x = T31Nat x) := by
  constructor
  · intro hinv
    have hub : ∀ m : Nat, F (2 * m + 1) ≤ 3 * m + 2 := by
      intro m
      rcases hinv m with ⟨S, hS⟩
      let s := max S (2 * F (2 * m + 1))
      have hs1 : S ≤ s := Nat.le_max_left S _
      have hs2 : 2 * F (2 * m + 1) ≤ s := Nat.le_max_right S _
      have hcnt := hS s hs1
      have hge := countOvertakesIn_ge_even F heven m s
      have hnot : ¬ (s / 2 + 1 ≤ F (2 * m + 1) - (m + 1)) := by omega
      simp only [hnot, ↓reduceIte] at hge
      omega
    have hno_lt : ∀ (v : Nat), ∀ m : Nat, F (2 * m + 1) = v -> ¬ (v < 3 * m + 2) := by
      intro v
      induction v using Nat.strongRecOn with
      | ind v ih =>
          intro m hfv hlt
          have hno_odd : ∀ m', m < m' -> ¬ (F (2 * m' + 1) < F (2 * m + 1)) := by
            intro m' hm_lt hfm'
            have hlt' : F (2 * m' + 1) < 3 * m' + 2 := by omega
            exact ih (F (2 * m' + 1)) (by omega) m' rfl hlt'
          rcases hinv m with ⟨S, hS⟩
          let s := max S (2 * F (2 * m + 1))
          have hs1 : S ≤ s := Nat.le_max_left S _
          have hs2 : 2 * F (2 * m + 1) ≤ s := Nat.le_max_right S _
          have hcnt := hS s hs1
          have heq := countOvertakesIn_eq_even_of_no_odd F heven m hno_odd s
          have hnot : ¬ (s / 2 + 1 ≤ F (2 * m + 1) - (m + 1)) := by omega
          simp only [hnot, ↓reduceIte] at heq
          omega
    intro x hx
    by_cases hev : x % 2 = 0
    · have hk : 0 < x / 2 := by omega
      have hxeq : x = 2 * (x / 2) := by omega
      rw [hxeq, heven (x / 2) hk]
      simp [T31Nat]
    · let m := x / 2
      have hxeq : x = 2 * m + 1 := by omega
      have hle := hub m
      have hnlt := hno_lt (F (2 * m + 1)) m rfl
      have hfm : F (2 * m + 1) = 3 * m + 2 := by omega
      rw [hxeq, hfm]
      unfold T31Nat
      have hodd : (2 * m + 1) % 2 ≠ 0 := by omega
      simp only [hodd, ↓reduceIte]
      omega
  · intro hfeq m
    refine ⟨2 * (3 * m + 2), ?_⟩
    intro s hs
    have hfm : F (2 * m + 1) = 3 * m + 2 := by
      have := hfeq (2 * m + 1) (by omega)
      unfold T31Nat at this
      have hodd : (2 * m + 1) % 2 ≠ 0 := by omega
      simp only [hodd, ↓reduceIte] at this
      omega
    have hno_odd : ∀ m', m < m' -> ¬ (F (2 * m' + 1) < F (2 * m + 1)) := by
      intro m' hm_lt
      have hfm' : F (2 * m' + 1) = 3 * m' + 2 := by
        have := hfeq (2 * m' + 1) (by omega)
        unfold T31Nat at this
        have hodd : (2 * m' + 1) % 2 ≠ 0 := by omega
        simp only [hodd, ↓reduceIte] at this
        omega
      omega
    rw [countOvertakesIn_eq_even_of_no_odd F heven m hno_odd s]
    have hnot : ¬ (s / 2 + 1 ≤ F (2 * m + 1) - (m + 1)) := by omega
    simp only [hnot, ↓reduceIte]
    omega

/-- §6 All-Splits Return Equation & Same-Sign Settled Closure (bridging `collatz` Lemma 8(i),
    `dossiers` seam-carry verification, and `RH` variable-word transport):
    joining two Collatz parity words `r` and `s` across join carries `(eta, xi)` satisfying
    `v_r + M_r * eta = u_s + W_s * xi`, `u_rs = u_r + W_r * eta`, `v_rs = v_s + M_s * xi` obeys
    `Delta_rs = Delta_r + Delta_s + mu_r * eta + mu_s * xi` identically, so any join of
    same-sign settled words (`mu_r, mu_s ≥ 0`, `Delta_r, Delta_s ≥ 0`, `eta, xi ≥ 0`) is settled. -/
theorem collatz_all_splits_return_equation
    (u_r v_r W_r M_r u_s v_s W_s M_s eta xi u_rs v_rs : Int)
    (h_seam : v_r + M_r * eta = u_s + W_s * xi)
    (h_u : u_rs = u_r + W_r * eta)
    (h_v : v_rs = v_s + M_s * xi) :
    let Delta_r := u_r - v_r
    let Delta_s := u_s - v_s
    let Delta_rs := u_rs - v_rs
    let mu_r := W_r - M_r
    let mu_s := W_s - M_s
    Delta_rs = Delta_r + Delta_s + mu_r * eta + mu_s * xi ∧
    ((0 ≤ mu_r ∧ 0 ≤ mu_s ∧ 0 ≤ Delta_r ∧ 0 ≤ Delta_s ∧ 0 ≤ eta ∧ 0 ≤ xi) → 0 ≤ Delta_rs) := by
  intro Delta_r Delta_s Delta_rs mu_r mu_s
  have hret : Delta_rs = Delta_r + Delta_s + mu_r * eta + mu_s * xi := by
    dsimp only [Delta_r, Delta_s, Delta_rs, mu_r, mu_s]
    rw [h_u, h_v, Int.sub_mul, Int.sub_mul]
    omega
  refine ⟨hret, ?_⟩
  rintro ⟨h_mur, h_mus, h_dr, h_ds, h_eta, h_xi⟩
  have h1 : 0 ≤ mu_r * eta := Int.mul_nonneg h_mur h_eta
  have h2 : 0 ≤ mu_s * xi := Int.mul_nonneg h_mus h_xi
  omega

/-! ### All-Base (`b ≥ 2`) Pure-Order Overtake Uniqueness, `(With Scene) vs. (Without Scene)`
        Unbounded Planar-Tree & Coalescing-Diamond Inward Continuation, and Multi-Base
        Prismatic Exclusivity Interlock -/

/-- Canonical base-`b` fair-game accelerated map on `Nat` (`b ≥ 2`):
    divides multiples of `b` by `b`, and maps `x = b * m + r` (`1 ≤ r < b`) to
    `((b + 1) * x + (b - (x % b))) / b = (b + 1) * m + r + 1`. -/
def TbNat (b x : Nat) : Nat :=
  if x % b = 0 then x / b else ((b + 1) * x + (b - (x % b))) / b

/-- Canonical base-`b` fair-game accelerated map on `Int` (`b ≥ 2`, Euclidean residue `0 ≤ x % b < b`),
    together with its base-free complement conjugate `TbConjInt b x := -1 - TbInt b (-1 - x)`. -/
def TbInt (b x : Int) : Int :=
  if x % b = 0 then x / b else (b + 1) * (x / b) + (x % b) + 1

def TbConjInt (b x : Int) : Int :=
  -1 - TbInt b (-1 - x)

/-- Ordered interior defect chord of a planar binary tree `T` under delayed observation `h : X -> Int`,
    retaining the postorder list of local operation defects before summation or quotienting (`UT3`). -/
def defectChord {A Sigma X : Type} (op : A -> X -> X -> X) (iota : Sigma -> X) (h : X -> Int) :
    PlanarTree A Sigma -> List Int
  | .leaf _ => []
  | .node a l r =>
      let lv := evalTree op iota l
      let rv := evalTree op iota r
      defectChord op iota h l ++ defectChord op iota h r ++ [h (op a lv rv) - h lv - h rv]

/-- Sum of an integer list (used to connect the full ordered inward `defectChord` to `defectSum`). -/
def intListSum : List Int -> Int
  | [] => 0
  | d :: ds => d + intListSum ds

private theorem intListSum_append (xs ys : List Int) :
    intListSum (xs ++ ys) = intListSum xs + intListSum ys := by
  induction xs with
  | nil => simp [intListSum]
  | cons x rest ih =>
      simp only [List.cons_append, intListSum, ih]
      omega

private theorem intListSum_defectChord {A Sigma X : Type}
    (op : A -> X -> X -> X) (iota : Sigma -> X) (h : X -> Int) (T : PlanarTree A Sigma) :
    intListSum (defectChord op iota h T) = defectSum op iota h T := by
  induction T with
  | leaf _ => simp [defectChord, defectSum, intListSum]
  | node a l r ihl ihr =>
      simp only [defectChord, defectSum, intListSum_append, intListSum]
      omega

private theorem TbNat_mult_eq (b k : Nat) (hb : 0 < b) :
    TbNat b (b * k) = k := by
  unfold TbNat
  have hmod : (b * k) % b = 0 := Nat.mul_mod_right b k
  simp only [hmod, ↓reduceIte]
  exact Nat.mul_div_right k hb

private theorem TbNat_nonmult_num (b m r : Nat) (_hr1 : 1 ≤ r) (hrb : r < b) :
    (b + 1) * (b * m + r) + (b - r) = b * ((b + 1) * m + r + 1) := by
  have h1 : (b + 1) * (b * m + r) = (b + 1) * (b * m) + (b + 1) * r :=
    Nat.mul_add (b + 1) (b * m) r
  have h2 : (b + 1) * (b * m) = b * ((b + 1) * m) :=
    Nat.mul_left_comm (b + 1) b m
  have h3 : (b + 1) * r + (b - r) = b * (r + 1) := by
    rw [Nat.add_mul b 1 r, Nat.one_mul, Nat.mul_add b r 1, Nat.mul_one]
    omega
  have h4 : b * ((b + 1) * m + r + 1) = b * ((b + 1) * m) + b * (r + 1) := by
    have ha : (b + 1) * m + r + 1 = (b + 1) * m + (r + 1) := by omega
    rw [ha, Nat.mul_add]
  omega

private theorem TbNat_nonmult_eq (b m r : Nat) (hr1 : 1 ≤ r) (hrb : r < b) :
    TbNat b (b * m + r) = (b + 1) * m + r + 1 := by
  have hb : 0 < b := by omega
  have hmod : (b * m + r) % b = r := by
    rw [Nat.add_comm (b * m) r, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hrb]
  have hr_ne : r ≠ 0 := by omega
  unfold TbNat
  rw [hmod]
  simp only [hr_ne, ↓reduceIte]
  rw [TbNat_nonmult_num b m r hr1 hrb, Nat.mul_div_right _ hb]

private theorem TbNat_strict_mono_nonmult (b x y : Nat) (hb : 2 ≤ b)
    (hx : x % b ≠ 0) (hy : y % b ≠ 0) (hlt : x < y) :
    TbNat b x < TbNat b y := by
  have hb0 : 0 < b := by omega
  have hrx_lt : x % b < b := Nat.mod_lt x hb0
  have hry_lt : y % b < b := Nat.mod_lt y hb0
  have hrx1 : 1 ≤ x % b := by omega
  have hry1 : 1 ≤ y % b := by omega
  have hxeq : x = b * (x / b) + x % b := (Nat.div_add_mod x b).symm
  have hyeq : y = b * (y / b) + y % b := (Nat.div_add_mod y b).symm
  generalize x / b = mx at hxeq
  generalize x % b = rx at hxeq hrx_lt hrx1
  generalize y / b = my at hyeq
  generalize y % b = ry at hyeq hry_lt hry1
  rw [hxeq, hyeq, TbNat_nonmult_eq b mx rx hrx1 hrx_lt, TbNat_nonmult_eq b my ry hry1 hry_lt]
  by_cases hmeq : mx = my
  · rw [hmeq] at hxeq ⊢
    omega
  · have hmle : mx + 1 ≤ my := by
      by_cases hmlt : mx < my
      · omega
      · have hmy_le : my + 1 ≤ mx := by omega
        have hmul_le : b * (my + 1) ≤ b * mx := Nat.mul_le_mul_left b hmy_le
        rw [Nat.mul_add, Nat.mul_one] at hmul_le
        omega
    have hmul_le : (b + 1) * (mx + 1) ≤ (b + 1) * my := Nat.mul_le_mul_left (b + 1) hmle
    rw [Nat.mul_add, Nat.mul_one] at hmul_le
    omega

private def multHits (b m r fx s : Nat) : Nat :=
  let q := (r + s) / b
  let cap := fx - (m + 1)
  if q ≤ cap then q else cap

private theorem countOvertakesIn_ge_mult (b : Nat) (hb : 2 ≤ b)
    (F : Nat -> Nat) (hmult : ∀ k, 0 < k -> F (b * k) = k)
    (m r : Nat) (_hr1 : 1 ≤ r) (hrb : r < b) :
    ∀ s : Nat, multHits b m r (F (b * m + r)) s ≤ countOvertakesIn F (b * m + r) s := by
  have hb0 : 0 < b := by omega
  intro s
  induction s with
  | zero =>
      simp only [multHits, countOvertakesIn, Nat.add_zero]
      rw [Nat.div_eq_of_lt hrb]
      simp
  | succ t ih =>
      simp only [countOvertakesIn]
      have hdm : b * ((r + t) / b) + (r + t) % b = r + t := Nat.div_add_mod (r + t) b
      have hrem_lt : (r + t) % b < b := Nat.mod_lt (r + t) hb0
      generalize hq0 : (r + t) / b = q0 at hdm
      generalize hrem : (r + t) % b = rem at hdm hrem_lt
      by_cases hhit : rem + 1 = b
      · have hrt1 : r + (t + 1) = b * (q0 + 1) := by
          rw [Nat.mul_add, Nat.mul_one]
          omega
        have hdiv1 : (r + (t + 1)) / b = q0 + 1 := by
          rw [hrt1, Nat.mul_div_right _ hb0]
        have hy : b * m + r + t + 1 = b * (m + q0 + 1) := by
          have ha : m + q0 + 1 = m + (q0 + 1) := by omega
          rw [ha, Nat.mul_add b m (q0 + 1), Nat.mul_add b q0 1, Nat.mul_one]
          omega
        have hk_pos : 0 < m + q0 + 1 := by omega
        rw [hy, hmult (m + q0 + 1) hk_pos]
        simp only [multHits, hdiv1, hq0] at ih ⊢
        by_cases hlt : m + q0 + 1 < F (b * m + r)
        · simp only [hlt, ↓reduceIte]
          split <;> split at ih <;> omega
        · simp only [hlt, ↓reduceIte]
          split <;> split at ih <;> omega
      · have hrem1_lt : rem + 1 < b := by omega
        have hrt1 : r + (t + 1) = (rem + 1) + b * q0 := by omega
        have hdiv1 : (r + (t + 1)) / b = q0 := by
          rw [hrt1, Nat.add_mul_div_left _ _ hb0, Nat.div_eq_of_lt hrem1_lt, Nat.zero_add]
        simp only [multHits, hdiv1, hq0] at ih ⊢
        exact Nat.le_trans ih (Nat.le_add_right _ _)

private theorem countOvertakesIn_eq_mult_of_no_nonmult (b : Nat) (hb : 2 ≤ b)
    (F : Nat -> Nat) (hmult : ∀ k, 0 < k -> F (b * k) = k)
    (m r : Nat) (_hr1 : 1 ≤ r) (hrb : r < b)
    (hno_nonmult : ∀ y, b * m + r < y -> y % b ≠ 0 -> ¬ (F y < F (b * m + r))) :
    ∀ s : Nat, countOvertakesIn F (b * m + r) s = multHits b m r (F (b * m + r)) s := by
  have hb0 : 0 < b := by omega
  intro s
  induction s with
  | zero =>
      simp only [multHits, countOvertakesIn, Nat.add_zero]
      rw [Nat.div_eq_of_lt hrb]
      simp
  | succ t ih =>
      simp only [countOvertakesIn, ih]
      have hdm : b * ((r + t) / b) + (r + t) % b = r + t := Nat.div_add_mod (r + t) b
      have hrem_lt : (r + t) % b < b := Nat.mod_lt (r + t) hb0
      generalize hq0 : (r + t) / b = q0 at hdm
      generalize hrem : (r + t) % b = rem at hdm hrem_lt
      by_cases hhit : rem + 1 = b
      · have hrt1 : r + (t + 1) = b * (q0 + 1) := by
          rw [Nat.mul_add, Nat.mul_one]
          omega
        have hdiv1 : (r + (t + 1)) / b = q0 + 1 := by
          rw [hrt1, Nat.mul_div_right _ hb0]
        have hy : b * m + r + t + 1 = b * (m + q0 + 1) := by
          have ha : m + q0 + 1 = m + (q0 + 1) := by omega
          rw [ha, Nat.mul_add b m (q0 + 1), Nat.mul_add b q0 1, Nat.mul_one]
          omega
        have hk_pos : 0 < m + q0 + 1 := by omega
        rw [hy, hmult (m + q0 + 1) hk_pos]
        simp only [multHits, hdiv1, hq0]
        by_cases hlt : m + q0 + 1 < F (b * m + r)
        · simp only [hlt, ↓reduceIte]
          split <;> split <;> omega
        · simp only [hlt, ↓reduceIte]
          split <;> split <;> omega
      · have hrem1_lt : rem + 1 < b := by omega
        have hrt1 : r + (t + 1) = (rem + 1) + b * q0 := by omega
        have hdiv1 : (r + (t + 1)) / b = q0 := by
          rw [hrt1, Nat.add_mul_div_left _ _ hb0, Nat.div_eq_of_lt hrem1_lt, Nat.zero_add]
        have hymod : (b * m + r + t + 1) % b ≠ 0 := by
          have hyeq : b * m + r + t + 1 = (rem + 1) + b * (m + q0) := by
            rw [Nat.mul_add]
            omega
          rw [hyeq, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hrem1_lt]
          omega
        have hnlt : ¬ (F (b * m + r + t + 1) < F (b * m + r)) :=
          hno_nonmult (b * m + r + t + 1) (by omega) hymod
        simp only [hnlt, ↓reduceIte, Nat.add_zero, multHits, hdiv1, hq0]

/-- All-Base (`b ≥ 2`) Unrestricted Pure-Order Overtake Uniqueness (dissolving base-2 bias in
    Proposition 5A(d) with ZERO affine or monotonicity hypothesis):
    for EVERY radix `b ≥ 2` and EVERY map `F : Nat -> Nat` satisfying ONLY `∀ k > 0, F(b * k) = k`,
    the downward overtake count on every `x > 0` not divisible by `b` stabilizes to `x`
    (`∀ x > 0, x % b ≠ 0 -> ∃ S, ∀ s ≥ S, countOvertakesIn F x s = x`)
    **if and only if** `∀ x > 0, F x = TbNat b x`. -/
theorem all_base_pure_order_overtake_uniqueness (b : Nat) (hb : 2 ≤ b)
    (F : Nat -> Nat) (hmult : ∀ k, 0 < k -> F (b * k) = k) :
    (∀ x : Nat, 0 < x -> x % b ≠ 0 -> ∃ S : Nat, ∀ s : Nat, S ≤ s -> countOvertakesIn F x s = x) ↔
    (∀ x : Nat, 0 < x -> F x = TbNat b x) := by
  have hb0 : 0 < b := by omega
  constructor
  · intro hinv
    have hub : ∀ x : Nat, 0 < x -> x % b ≠ 0 -> F x ≤ TbNat b x := by
      intro x hx hxm
      have hrb : x % b < b := Nat.mod_lt x hb0
      have hr1 : 1 ≤ x % b := by omega
      have hxeq : x = b * (x / b) + x % b := (Nat.div_add_mod x b).symm
      rcases hinv x hx hxm with ⟨S, hS⟩
      let s := max S (b * F x)
      have hs1 : S ≤ s := Nat.le_max_left S _
      have hs2 : b * F x ≤ s := Nat.le_max_right S _
      have hcnt : countOvertakesIn F x s = x := hS s hs1
      generalize x / b = m at hxeq
      generalize x % b = r at hxeq hrb hr1
      subst hxeq
      have hge := countOvertakesIn_ge_mult b hb F hmult m r hr1 hrb s
      have hq_ge : F (b * m + r) ≤ (r + s) / b := by
        have hle : b * F (b * m + r) ≤ r + s := by omega
        have h1 := Nat.div_le_div_right (c := b) hle
        rw [Nat.mul_div_right _ hb0] at h1
        exact h1
      simp only [multHits] at hge
      generalize (r + s) / b = qv at hge hq_ge
      have hsub : F (b * m + r) - (m + 1) ≤ b * m + r := by
        split at hge <;> omega
      rw [TbNat_nonmult_eq b m r hr1 hrb]
      have hbm : (b + 1) * m = b * m + m := by rw [Nat.add_mul, Nat.one_mul]
      omega
    have hno_lt : ∀ (v : Nat), ∀ x : Nat, 0 < x -> x % b ≠ 0 -> F x = v -> ¬ (v < TbNat b x) := by
      intro v
      induction v using Nat.strongRecOn with
      | ind v ih =>
          intro x hx hxm hfv hlt
          have hrb : x % b < b := Nat.mod_lt x hb0
          have hr1 : 1 ≤ x % b := by omega
          have hxeq : x = b * (x / b) + x % b := (Nat.div_add_mod x b).symm
          have hno_nonmult_x : ∀ y, x < y -> y % b ≠ 0 -> ¬ (F y < F x) := by
            intro y hylt hym hfy
            have htb_lt : TbNat b x < TbNat b y :=
              TbNat_strict_mono_nonmult b x y hb hxm hym hylt
            have hy_pos : 0 < y := by omega
            have hfy_tb : F y < TbNat b y := by omega
            have hfy_v : F y < v := by omega
            exact ih (F y) hfy_v y hy_pos hym rfl hfy_tb
          rcases hinv x hx hxm with ⟨S, hS⟩
          let s := max S (b * F x)
          have hs1 : S ≤ s := Nat.le_max_left S _
          have hs2 : b * F x ≤ s := Nat.le_max_right S _
          have hcnt : countOvertakesIn F x s = x := hS s hs1
          generalize x / b = m at hxeq
          generalize x % b = r at hxeq hrb hr1
          subst hxeq
          have heq := countOvertakesIn_eq_mult_of_no_nonmult b hb F hmult m r hr1 hrb hno_nonmult_x s
          have hq_ge : F (b * m + r) ≤ (r + s) / b := by
            have hle : b * F (b * m + r) ≤ r + s := by omega
            have h1 := Nat.div_le_div_right (c := b) hle
            rw [Nat.mul_div_right _ hb0] at h1
            exact h1
          simp only [multHits] at heq
          generalize (r + s) / b = qv at heq hq_ge
          rw [TbNat_nonmult_eq b m r hr1 hrb] at hlt
          have hbm : (b + 1) * m = b * m + m := by rw [Nat.add_mul, Nat.one_mul]
          split at heq <;> omega
    intro x hx
    by_cases hxm : x % b = 0
    · have hxeq : x = b * (x / b) := by
        have hdm := Nat.div_add_mod x b
        rw [hxm, Nat.add_zero] at hdm
        exact hdm.symm
      generalize x / b = k at hxeq
      match k with
      | 0 =>
          rw [Nat.mul_zero] at hxeq
          omega
      | k' + 1 =>
          rw [hxeq, hmult (k' + 1) (by omega), TbNat_mult_eq b (k' + 1) hb0]
    · have hle := hub x hx hxm
      have hnlt := hno_lt (F x) x hx hxm rfl
      omega
  · intro hfeq x hx hxm
    have hrb : x % b < b := Nat.mod_lt x hb0
    have hr1 : 1 ≤ x % b := by omega
    have hxeq : x = b * (x / b) + x % b := (Nat.div_add_mod x b).symm
    have hno_nonmult_x : ∀ y, x < y -> y % b ≠ 0 -> ¬ (F y < F x) := by
      intro y hylt hym
      have hy_pos : 0 < y := by omega
      rw [hfeq y hy_pos, hfeq x hx]
      have htb_lt := TbNat_strict_mono_nonmult b x y hb hxm hym hylt
      omega
    refine ⟨b * TbNat b x, ?_⟩
    intro s hs
    have hfx_eq : F x = TbNat b x := hfeq x hx
    generalize x / b = m at hxeq
    generalize x % b = r at hxeq hrb hr1
    subst hxeq
    have heq := countOvertakesIn_eq_mult_of_no_nonmult b hb F hmult m r hr1 hrb hno_nonmult_x s
    have hq_ge : F (b * m + r) ≤ (r + s) / b := by
      have hle : b * F (b * m + r) ≤ r + s := by rw [hfx_eq]; omega
      have h1 := Nat.div_le_div_right (c := b) hle
      rw [Nat.mul_div_right _ hb0] at h1
      exact h1
    rw [heq]
    simp only [multHits]
    generalize (r + s) / b = qv at hq_ge ⊢
    rw [hfx_eq, TbNat_nonmult_eq b m r hr1 hrb] at hq_ge ⊢
    have hbm : (b + 1) * m = b * m + m := by rw [Nat.add_mul, Nat.one_mul]
    split <;> omega

/-- `(With Scene) vs. (Without Scene)` Unbounded Planar-Tree Tessellation, Prismatic Return Decomposition,
    & Inward Coalescing-Diamond Continuation (`Theorem 2E` + `HPR1–HPR5` + All-Base Root Diamond):
    (1) Comparing full scene evaluation `(op, iota)` against any early-masked `"without-scene"` recursion
        `(opMask, iotaMask)` yields exact comparator drift `(leafSum - leafSum_mask) + (defectSum - defectSum_mask)`,
        where `defectSum` is the sum of the retained ordered interior `defectChord`;
    (2) Under outward coalescence (`evalTree T1 = evalTree T2` and `leafSum T1 = leafSum T2`, so outward
        endpoint difference `0` and net defect difference `0` are masked to zero), the inward `defectChord`
        remains un-masked (`[1, 0] ≠ [0, 1]` on `(1 + 1) + 2` vs. `1 + (1 + 2)` under `h(x) = x / 2`);
    (3) Whenever two trajectory branches `(W_x, M_x, C_x)` and `(W_w, M_w, C_w)` coalesce at a shared
        outward state `z` (`W_x * z = M_x * x + C_x`, `W_w * z = M_w * w + C_w`), eliminating `z` sends
        continuation inward into `W_w * M_x * x - W_x * M_w * w = W_x * C_w - W_w * C_x`, realized across
        EVERY radix `b ≥ 2` by the universal all-base root diamond `TbNat b (TbNat b (TbNat b (b^2 * w + (b - 1)))) = TbNat b w`
        for `w = b * k + (b - 1)`;
    (4) Under 6-return prismatic normalization (`A1 + A2 + A3 + A6 = 6I`), the common displacement channel
        vanishes identically while the three transverse channels reconstruct `6 * (x1 - x0)` without division. -/
theorem with_vs_without_scene_tessellation_and_inward_coalescence
    {A Sigma X : Type}
    (op opMask : A -> X -> X -> X) (iota iotaMask : Sigma -> X) (h : X -> Int)
    (T : PlanarTree A Sigma)
    (Wx Mx Cx Ww Mw Cw x w z : Int)
    (hcoal_x : Wx * z = Mx * x + Cx) (hcoal_w : Ww * z = Mw * w + Cw)
    (b k : Nat) (hb : 2 ≤ b)
    (p0 p1 p2 p3 p4 p5 : Int) :
    (h (evalTree op iota T) - h (evalTree opMask iotaMask T) =
        (leafSum h iota T - leafSum h iotaMask T) +
        (defectSum op iota h T - defectSum opMask iotaMask h T) ∧
      intListSum (defectChord op iota h T) = defectSum op iota h T) ∧
    (let addOp : Unit -> Int -> Int -> Int := fun _ u v => u + v
     let idIota : Int -> Int := fun s => s
     let halfObs : Int -> Int := fun u => u / 2
     let T1 : PlanarTree Unit Int := .node () (.node () (.leaf 1) (.leaf 1)) (.leaf 2)
     let T2 : PlanarTree Unit Int := .node () (.leaf 1) (.node () (.leaf 1) (.leaf 2))
     evalTree addOp idIota T1 = evalTree addOp idIota T2 ∧
     defectSum addOp idIota halfObs T1 = defectSum addOp idIota halfObs T2 ∧
     defectChord addOp idIota halfObs T1 = [1, 0] ∧
     defectChord addOp idIota halfObs T2 = [0, 1] ∧
     defectChord addOp idIota halfObs T1 ≠ defectChord addOp idIota halfObs T2) ∧
    (Ww * Mx * x - Wx * Mw * w = Wx * Cw - Ww * Cx ∧
     let wb := b * k + (b - 1)
     TbNat b (TbNat b (TbNat b (b * b * wb + (b - 1)))) = TbNat b wb) ∧
    (let a1 := p0 + p1 + p2 + p3 + p4 + p5
     let a2 := p0 - p1 + p2 - p3 + p4 - p5
     let a3 := 2 * p0 - p1 - p2 + 2 * p3 - p4 - p5
     let a6 := 2 * p0 + p1 - p2 - 2 * p3 - p4 + p5
     let d0 := p1 - p0; let d1 := p2 - p1; let d2 := p3 - p2
     let d3 := p4 - p3; let d4 := p5 - p4; let d5 := p0 - p5
     a1 + a2 + a3 + a6 = 6 * p0 ∧
     (d0 + d1 + d2 + d3 + d4 + d5) = 0 ∧
     ((d0 - d1 + d2 - d3 + d4 - d5) +
      (2 * d0 - d1 - d2 + 2 * d3 - d4 - d5) +
      (2 * d0 + d1 - d2 - 2 * d3 - d4 + d5)) = 6 * (p1 - p0)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · have ht1 := planar_tree_root_telescoping op iota h T
    have ht2 := planar_tree_root_telescoping opMask iotaMask h T
    have hch := intListSum_defectChord op iota h T
    exact ⟨by omega, hch⟩
  · decide
  · refine ⟨?_, ?_⟩
    · have h1 : Ww * (Wx * z) = Ww * (Mx * x + Cx) := by rw [hcoal_x]
      have h2 : Wx * (Ww * z) = Wx * (Mw * w + Cw) := by rw [hcoal_w]
      have hcomm : Ww * (Wx * z) = Wx * (Ww * z) := by
        rw [← Int.mul_assoc, Int.mul_comm Ww Wx, Int.mul_assoc]
      rw [hcomm] at h1
      have heq : Ww * (Mx * x + Cx) = Wx * (Mw * w + Cw) := h1.symm.trans h2
      rw [Int.mul_add, Int.mul_add, ← Int.mul_assoc, ← Int.mul_assoc] at heq
      omega
    · dsimp only
      have hb0 : 0 < b := by omega
      have hbm1_ge : 1 ≤ b - 1 := by omega
      have hbm1_lt : b - 1 < b := by omega
      let wb := b * k + (b - 1)
      have hstep1 : TbNat b (b * b * wb + (b - 1)) = b * ((b + 1) * wb + 1) := by
        have harg : b * b * wb + (b - 1) = b * (b * wb) + (b - 1) := by rw [Nat.mul_assoc]
        rw [harg, TbNat_nonmult_eq b (b * wb) (b - 1) hbm1_ge hbm1_lt]
        have h1 : (b + 1) * (b * wb) = b * ((b + 1) * wb) := Nat.mul_left_comm (b + 1) b wb
        have h3 : (b + 1) * (b * wb) + (b - 1) + 1 = b * ((b + 1) * wb) + b := by omega
        rw [h3, Nat.mul_add b ((b + 1) * wb) 1, Nat.mul_one b]
      have hstep2 : TbNat b (b * ((b + 1) * wb + 1)) = (b + 1) * wb + 1 :=
        TbNat_mult_eq b ((b + 1) * wb + 1) hb0
      have hwb_mul : (b + 1) * wb + 1 = b * ((b + 1) * k + b) := by
        dsimp [wb]
        rw [Nat.mul_add (b + 1) (b * k) (b - 1)]
        have h1 : (b + 1) * (b * k) = b * ((b + 1) * k) := Nat.mul_left_comm (b + 1) b k
        have h2 : (b + 1) * (b - 1) + 1 = b * b := by
          rw [Nat.add_mul b 1 (b - 1), Nat.one_mul, Nat.mul_sub_left_distrib, Nat.mul_one]
          have hb_le : b ≤ b * b := by
            have := Nat.mul_le_mul_left b (by omega : 1 ≤ b)
            rw [Nat.mul_one] at this
            exact this
          omega
        rw [Nat.mul_add b ((b + 1) * k) b]
        omega
      have hstep3 : TbNat b (b * ((b + 1) * k + b)) = (b + 1) * k + b :=
        TbNat_mult_eq b ((b + 1) * k + b) hb0
      have hrhs : TbNat b wb = (b + 1) * k + b := by
        dsimp [wb]
        rw [TbNat_nonmult_eq b k (b - 1) hbm1_ge hbm1_lt]
        omega
      rw [hstep1, hstep2, hwb_mul, hstep3, hrhs]
  · dsimp only
    omega

private theorem pow2_sub_pow3_not_div2_div3 (L k : Nat) (hL : 1 ≤ L) (hk : 1 ≤ k) :
    (((2 : Int) ^ L - (3 : Int) ^ k) % 2 ≠ 0) ∧
    (((2 : Int) ^ L - (3 : Int) ^ k) % 3 ≠ 0) := by
  have h2_ev : ((2 : Int) ^ L) % 2 = 0 := by
    cases L with
    | zero => omega
    | succ t =>
        rw [Int.pow_succ, Int.mul_emod]
        simp
  have h3_odd : ∀ n : Nat, ((3 : Int) ^ n) % 2 = 1 := by
    intro n
    induction n with
    | zero => decide
    | succ t ih =>
        rw [Int.pow_succ, Int.mul_emod, ih]
        decide
  have h3_div3 : ((3 : Int) ^ k) % 3 = 0 := by
    cases k with
    | zero => omega
    | succ t =>
        rw [Int.pow_succ, Int.mul_emod]
        simp
  have h2_ndiv3 : ∀ n : Nat, ((2 : Int) ^ n) % 3 = 1 ∨ ((2 : Int) ^ n) % 3 = 2 := by
    intro n
    induction n with
    | zero => left; decide
    | succ t ih =>
        rw [Int.pow_succ, Int.mul_emod]
        rcases ih with h1 | h2
        · right; rw [h1]; decide
        · left; rw [h2]; decide
  have hodd := h3_odd k
  have hnd3 := h2_ndiv3 L
  omega

private theorem int_ediv_zero_of_lt (a b : Int) (ha : 0 ≤ a) (hb : a < b) :
    a / b = 0 :=
  Int.ediv_eq_zero_of_lt ha hb

/-- Open Multiplicity-of-Exclusivity Interlock Across Variable Interactivities `(b ≥ 2, a, q, L, k)`
    (zero-`gcd`, zero base-2 bias):
    (1) Base-`b` universal null-lever identity `1 + (b - 1) * (b + 1) = b * b`, two-step top-residue
        descent `TbNat b (TbNat b (b^2 * m + (b - 1))) = (b + 1) * m + 1 < b^2 * m + (b - 1)` (for `x > 1`),
        and universal seam-offset law `TbNat b (b * ((b + 1) * m + r + 1)) = TbNat b (b * m + r)` and
        `TbNat b (b^2 * m + b * r + (b - 1)) = b * TbNat b (b * m + r) + r` (`1 ≤ r < b`), showing
        `(4, 6, 16, 24)` is `(b^2, b(b+1), b^4, b^3(b+1))` at `b = 2, r = 1`;
    (2) Selecting `b = 2` uniquely among all `{T_b}_{b ≥ 2}` via four independent interlocking conditions:
        (i) unit shift torque `b * (b - 1) = 2 ↔ b = 2` and shift-complement equivariance
            `(∀ 1 ≤ r < b, ∀ z : Int, -1 - (b * z + (b - r)) = b * (-1 - z)) ↔ b = 2`;
        (ii) `b^3(b + 1)` seam-zero collapse `TbNat b^4(b^4 * i + b^2 - 1) = TbNat b^3(b^3 * i + (b - 1))`
             holds iff `b = 2` (since `TbNat b^3(b^4 * i + b^2 - 1) = b * ((b + 1)^2 * i + 1) + 2`);
        (iii) negative fixed-point set `TbInt b (-s) = -s` for all `1 ≤ s < b` (singleton `{-1} ↔ b = 2`),
              global linear prismatic balance `TbInt 2 x + TbConjInt 2 x = 2 * x` (`∀ x : Int`) at `b = 2`,
              and interior double-expansion break `TbInt b 1 + TbConjInt b 1 = 3` (`b * 3 ≠ b + 2`) for `b ≥ 3`;
    (3) At `b = 2, a = 3, q = 1`: scale-gap non-divisibility `2 ∤ (2^L - 3^k)` and `3 ∤ (2^L - 3^k)` (`L, k ≥ 1`)
        plus unique positive prismatic zero `(0 < n ∧ -1 - T3q 1 (-1 - n) = 0) ↔ n = 1`. -/
theorem multiplicity_of_exclusivity_interlock
    (b m r i L k : Nat) (hb : 2 ≤ b) (hr1 : 1 ≤ r) (hrb : r < b)
    (hL : 1 ≤ L) (hk : 1 ≤ k) (x n : Int) :
    (1 + (b - 1) * (b + 1) = b * b ∧
      TbNat b (TbNat b (b * b * m + (b - 1))) = (b + 1) * m + 1 ∧
      (1 < b * b * m + (b - 1) -> (b + 1) * m + 1 < b * b * m + (b - 1)) ∧
      TbNat b (b * ((b + 1) * m + r + 1)) = TbNat b (b * m + r) ∧
      TbNat b (b * b * m + b * r + (b - 1)) = b * TbNat b (b * m + r) + r) ∧
    ((b * (b - 1) = 2 ↔ b = 2) ∧
      ((∀ r' : Nat, 1 ≤ r' -> r' < b -> ∀ z : Int,
          -1 - ((b : Int) * z + ((b - r' : Nat) : Int)) = (b : Int) * (-1 - z)) ↔ b = 2) ∧
      TbNat b (TbNat b (TbNat b (b * b * b * i + (b - 1)))) = (b + 1) * (b + 1) * i + 2 ∧
      TbNat b (TbNat b (TbNat b (b * b * b * b * i + (b * b - 1)))) =
        b * ((b + 1) * (b + 1) * i + 1) + 2 ∧
      (TbNat b (TbNat b (TbNat b (TbNat b (b * b * b * b * i + (b * b - 1))))) =
        TbNat b (TbNat b (TbNat b (b * b * b * i + (b - 1)))) ↔ b = 2) ∧
      TbInt (b : Int) (-(r : Int)) = -(r : Int) ∧
      TbInt 2 x + TbConjInt 2 x = 2 * x ∧
      (3 ≤ b -> TbInt (b : Int) 1 + TbConjInt (b : Int) 1 = 3 ∧ (b : Int) * 3 ≠ (b : Int) + 2)) ∧
    ((((2 : Int) ^ L - (3 : Int) ^ k) % 2 ≠ 0) ∧
      (((2 : Int) ^ L - (3 : Int) ^ k) % 3 ≠ 0) ∧
      ((0 < n ∧ -1 - T3q 1 (-1 - n) = 0) ↔ n = 1)) := by
  have hb0 : 0 < b := by omega
  have hbm1_ge : 1 ≤ b - 1 := by omega
  have hbm1_lt : b - 1 < b := by omega
  have hb_sq_ge : b ≤ b * b := by
    have := Nat.mul_le_mul_left b (by omega : 1 ≤ b)
    rw [Nat.mul_one] at this
    exact this
  refine ⟨?_, ?_, ?_⟩
  · -- Part (1): Base-b null lever, two-step top-residue descent, and universal seam-offset law
    have hnull : 1 + (b - 1) * (b + 1) = b * b := by
      rw [Nat.sub_mul, Nat.one_mul, Nat.mul_add, Nat.mul_one]
      omega
    have htop1 : TbNat b (b * b * m + (b - 1)) = b * ((b + 1) * m + 1) := by
      have harg : b * b * m + (b - 1) = b * (b * m) + (b - 1) := by rw [Nat.mul_assoc]
      rw [harg, TbNat_nonmult_eq b (b * m) (b - 1) hbm1_ge hbm1_lt]
      have h1 : (b + 1) * (b * m) = b * ((b + 1) * m) := Nat.mul_left_comm (b + 1) b m
      have h2 : (b + 1) * (b * m) + (b - 1) + 1 = b * ((b + 1) * m) + b := by omega
      rw [h2, Nat.mul_add, Nat.mul_one]
    have htop2 : TbNat b (TbNat b (b * b * m + (b - 1))) = (b + 1) * m + 1 := by
      rw [htop1, TbNat_mult_eq b ((b + 1) * m + 1) hb0]
    have htop_lt : 1 < b * b * m + (b - 1) -> (b + 1) * m + 1 < b * b * m + (b - 1) := by
      intro hgt1
      by_cases hm0 : m = 0
      · subst hm0
        simp only [Nat.mul_zero, Nat.zero_add] at hgt1 ⊢
        omega
      · have hm1 : 1 ≤ m := by omega
        have hbb : b + 1 < b * b := by
          have hge2 : 2 * b ≤ b * b := Nat.mul_le_mul_right b hb
          omega
        have hmul_lt : (b + 1) * m < (b * b) * m := Nat.mul_lt_mul_of_pos_right hbb (by omega)
        omega
    have hcoll : TbNat b (b * ((b + 1) * m + r + 1)) = TbNat b (b * m + r) := by
      rw [TbNat_mult_eq b ((b + 1) * m + r + 1) hb0, TbNat_nonmult_eq b m r hr1 hrb]
    have hseam : TbNat b (b * b * m + b * r + (b - 1)) = b * TbNat b (b * m + r) + r := by
      have harg : b * b * m + b * r + (b - 1) = b * (b * m + r) + (b - 1) := by
        rw [Nat.mul_assoc, ← Nat.mul_add]
      rw [harg, TbNat_nonmult_eq b (b * m + r) (b - 1) hbm1_ge hbm1_lt,
          TbNat_nonmult_eq b m r hr1 hrb]
      rw [Nat.mul_add (b + 1) (b * m) r, Nat.mul_left_comm (b + 1) b m,
          Nat.add_mul b 1 r, Nat.one_mul]
      rw [Nat.mul_add b ((b + 1) * m + r) 1, Nat.mul_add b ((b + 1) * m) r, Nat.mul_one]
      omega
    exact ⟨hnull, htop2, htop_lt, hcoll, hseam⟩
  · -- Part (2): 4-way multi-base exclusivity selecting b = 2
    have htorque : b * (b - 1) = 2 ↔ b = 2 := by
      constructor
      · intro h
        by_cases hb2 : b = 2
        · exact hb2
        · have hb3 : 3 ≤ b := by omega
          have hbm2 : 2 ≤ b - 1 := by omega
          have hge : 3 * 2 ≤ b * (b - 1) := Nat.mul_le_mul hb3 hbm2
          omega
      · intro h; subst h; rfl
    have hshift :
        (∀ r' : Nat, 1 ≤ r' -> r' < b -> ∀ z : Int,
          -1 - ((b : Int) * z + ((b - r' : Nat) : Int)) = (b : Int) * (-1 - z)) ↔ b = 2 := by
      constructor
      · intro hall
        by_cases hb2 : b = 2
        · exact hb2
        · have hb3 : 3 ≤ b := by omega
          have h2 := hall 2 (by omega) hb3 0
          omega
      · intro hb2
        subst hb2
        intro r' hr1' hrb' z
        have hr_eq : r' = 1 := by omega
        subst hr_eq
        omega
    -- yb = b^3 * i + (b - 1)
    have hyb3 : TbNat b (TbNat b (TbNat b (b * b * b * i + (b - 1)))) = (b + 1) * (b + 1) * i + 2 := by
      have hy1 : TbNat b (b * b * b * i + (b - 1)) = b * ((b + 1) * b * i + 1) := by
        have harg : b * b * b * i + (b - 1) = b * (b * b * i) + (b - 1) := by ac_rfl
        rw [harg, TbNat_nonmult_eq b (b * b * i) (b - 1) hbm1_ge hbm1_lt]
        have h1 : (b + 1) * (b * b * i) = b * ((b + 1) * b * i) := by ac_rfl
        have h2 : (b + 1) * (b * b * i) + (b - 1) + 1 = b * ((b + 1) * b * i) + b := by omega
        rw [h2, Nat.mul_add, Nat.mul_one]
      have hy2 : TbNat b (b * ((b + 1) * b * i + 1)) = b * ((b + 1) * i) + 1 := by
        rw [TbNat_mult_eq b ((b + 1) * b * i + 1) hb0]
        have h1 : (b + 1) * b * i = b * ((b + 1) * i) := by ac_rfl
        rw [h1]
      have hy3 : TbNat b (b * ((b + 1) * i) + 1) = (b + 1) * (b + 1) * i + 2 := by
        rw [TbNat_nonmult_eq b ((b + 1) * i) 1 (by omega) (by omega)]
        have h1 : (b + 1) * ((b + 1) * i) = (b + 1) * (b + 1) * i := by ac_rfl
        omega
      rw [hy1, hy2, hy3]
    -- xb = b^4 * i + (b^2 - 1)
    have hxb3 : TbNat b (TbNat b (TbNat b (b * b * b * b * i + (b * b - 1)))) =
        b * ((b + 1) * (b + 1) * i + 1) + 2 := by
      have hbb1 : b * b - 1 = b * (b - 1) + (b - 1) := by
        rw [Nat.mul_sub_left_distrib, Nat.mul_one]
        omega
      have hx1 : TbNat b (b * b * b * b * i + (b * b - 1)) =
          b * ((b + 1) * b * b * i + b) + (b - 1) := by
        have harg : b * b * b * b * i + (b * b - 1) =
            b * (b * b * b * i + (b - 1)) + (b - 1) := by
          rw [hbb1, Nat.mul_add]
          have : b * (b * b * b * i) = b * b * b * b * i := by ac_rfl
          omega
        rw [harg, TbNat_nonmult_eq b (b * b * b * i + (b - 1)) (b - 1) hbm1_ge hbm1_lt]
        rw [Nat.mul_add (b + 1) (b * b * b * i) (b - 1)]
        have h1 : (b + 1) * (b * b * b * i) = b * ((b + 1) * b * b * i) := by ac_rfl
        have h2 : (b + 1) * (b - 1) + (b - 1) + 1 = b * b + (b - 1) := by
          rw [Nat.add_mul b 1 (b - 1), Nat.one_mul]
          omega
        rw [Nat.mul_add b ((b + 1) * b * b * i) b]
        omega
      have hx2 : TbNat b (b * ((b + 1) * b * b * i + b) + (b - 1)) =
          b * (b * ((b + 1) * (b + 1) * i + 1) + 2) := by
        rw [TbNat_nonmult_eq b ((b + 1) * b * b * i + b) (b - 1) hbm1_ge hbm1_lt]
        rw [Nat.mul_add (b + 1) ((b + 1) * b * b * i) b]
        have h1 : (b + 1) * ((b + 1) * b * b * i) = b * (b * ((b + 1) * (b + 1) * i)) := by ac_rfl
        have h2 : (b + 1) * b + (b - 1) + 1 = b * (b + 2) := by
          rw [Nat.add_mul b 1 b, Nat.one_mul, Nat.mul_add b b 2]
          omega
        rw [Nat.mul_add b (b * ((b + 1) * (b + 1) * i + 1)) 2,
            Nat.mul_add b ((b + 1) * (b + 1) * i) 1, Nat.mul_one,
            Nat.mul_add b (b * ((b + 1) * (b + 1) * i)) b,
            Nat.mul_add b b 2] at *
        omega
      have hx3 : TbNat b (b * (b * ((b + 1) * (b + 1) * i + 1) + 2)) =
          b * ((b + 1) * (b + 1) * i + 1) + 2 :=
        TbNat_mult_eq b (b * ((b + 1) * (b + 1) * i + 1) + 2) hb0
      rw [hx1, hx2, hx3]
    have hseam24_iff :
        (TbNat b (TbNat b (TbNat b (TbNat b (b * b * b * b * i + (b * b - 1))))) =
          TbNat b (TbNat b (TbNat b (b * b * b * i + (b - 1)))) ↔ b = 2) := by
      rw [hxb3, hyb3]
      constructor
      · intro heq
        by_cases hb2 : b = 2
        · exact hb2
        · have hb3 : 3 ≤ b := by omega
          have hgt : TbNat b (b * ((b + 1) * (b + 1) * i + 1) + 2) =
              (b + 1) * ((b + 1) * (b + 1) * i + 1) + 3 :=
            TbNat_nonmult_eq b ((b + 1) * (b + 1) * i + 1) 2 (by omega) hb3
          rw [hgt, Nat.mul_add (b + 1) _ 1, Nat.mul_one] at heq
          have hge : (b + 1) * (b + 1) * i ≤ (b + 1) * ((b + 1) * (b + 1) * i) := by
            have := Nat.mul_le_mul_right ((b + 1) * (b + 1) * i) (by omega : 1 ≤ b + 1)
            rw [Nat.one_mul] at this
            exact this
          omega
      · intro hb2
        subst hb2
        have harg : 2 * ((2 + 1) * (2 + 1) * i + 1) + 2 = 2 * ((2 + 1) * (2 + 1) * i + 2) := by omega
        rw [harg, TbNat_mult_eq 2 ((2 + 1) * (2 + 1) * i + 2) (by omega)]
    -- Negative fixed points & prismatic complement balance on Int
    have hneg_fix : TbInt (b : Int) (-(r : Int)) = -(r : Int) := by
      unfold TbInt
      have hb_ne : (b : Int) ≠ 0 := by omega
      have hrem0 : (0 : Int) ≤ (b : Int) - (r : Int) := by omega
      have hrem_lt : (b : Int) - (r : Int) < (b : Int) := by omega
      have hrepr : -(r : Int) = ((b : Int) - (r : Int)) + (b : Int) * (-1) := by omega
      have hmod : (-(r : Int)) % (b : Int) = (b : Int) - (r : Int) := by
        rw [hrepr, Int.add_mul_emod_self_left, Int.emod_eq_of_lt hrem0 hrem_lt]
      have hdiv : (-(r : Int)) / (b : Int) = -1 := by
        rw [hrepr, Int.add_mul_ediv_left _ _ hb_ne, int_ediv_zero_of_lt _ _ hrem0 hrem_lt]
        omega
      have hrem_ne : (b : Int) - (r : Int) ≠ 0 := by omega
      rw [hmod, hdiv]
      simp only [hrem_ne, ↓reduceIte]
      omega
    have hprism2 : TbInt 2 x + TbConjInt 2 x = 2 * x := by
      unfold TbConjInt TbInt
      by_cases hpar : x % 2 = 0
      · have hneg_ne : (-1 - x) % 2 ≠ 0 := by omega
        simp only [hpar, hneg_ne, ↓reduceIte]
        omega
      · have hx1 : x % 2 = 1 := by omega
        have hneg_par : (-1 - x) % 2 = 0 := by omega
        have h1ne : (1 : Int) ≠ 0 := by decide
        rw [hx1, hneg_par]
        simp only [h1ne, ↓reduceIte]
        omega
    have hprism_ge3 : 3 ≤ b ->
        TbInt (b : Int) 1 + TbConjInt (b : Int) 1 = 3 ∧ (b : Int) * 3 ≠ (b : Int) + 2 := by
      intro hb3
      have hb_ne : (b : Int) ≠ 0 := by omega
      have h1_mod : (1 : Int) % (b : Int) = 1 := Int.emod_eq_of_lt (by omega) (by omega)
      have h1_div : (1 : Int) / (b : Int) = 0 := int_ediv_zero_of_lt 1 (b : Int) (by omega) (by omega)
      have h1_ne : (1 : Int) ≠ 0 := by decide
      have hm2_repr : (-2 : Int) = ((b : Int) - 2) + (b : Int) * (-1) := by omega
      have hm2_mod : (-2 : Int) % (b : Int) = (b : Int) - 2 := by
        rw [hm2_repr, Int.add_mul_emod_self_left, Int.emod_eq_of_lt (by omega) (by omega)]
      have hm2_div : (-2 : Int) / (b : Int) = -1 := by
        rw [hm2_repr, Int.add_mul_ediv_left _ _ hb_ne, int_ediv_zero_of_lt _ _ (by omega) (by omega)]
        omega
      have hm2_ne : (b : Int) - 2 ≠ 0 := by omega
      unfold TbConjInt TbInt
      have h_m1_1 : (-1 - (1 : Int)) = -2 := by decide
      rw [h_m1_1, h1_mod, h1_div, hm2_mod, hm2_div]
      simp only [h1_ne, hm2_ne, ↓reduceIte]
      omega
    exact ⟨htorque, hshift, hyb3, hxb3, hseam24_iff, hneg_fix, hprism2, hprism_ge3⟩
  · -- Part (3): Zero-gcd (2^L - 3^k) non-divisibility by 2 and 3 + unique positive prism-zero n = 1
    rcases pow2_sub_pow3_not_div2_div3 L k hL hk with ⟨hnd2, hnd3⟩
    refine ⟨hnd2, hnd3, ?_⟩
    unfold T3q
    by_cases hpar : (-1 - n) % 2 = 0
    · simp only [hpar, ↓reduceIte]; omega
    · simp only [hpar, ↓reduceIte]; omega

/-! ### Post-Duality Multi-Branch Cumulative Inward Coalescence, 4-Branch `(a, q, z)`
        Self-Reconstruction, & Infinite Dyadic Adjacent-Coalescence Tower -/

private theorem T31Nat_even (u : Nat) : T31Nat (2 * u) = u := by
  unfold T31Nat
  have hev : (2 * u) % 2 = 0 := by omega
  simp only [hev, ↓reduceIte]
  omega

private theorem T31Nat_odd (u : Nat) : T31Nat (2 * u + 1) = 3 * u + 2 := by
  unfold T31Nat
  have hodd : (2 * u + 1) % 2 ≠ 0 := by omega
  simp only [hodd, ↓reduceIte]
  omega

private theorem pow2_pos_nat (n : Nat) : 0 < 2 ^ n := by
  induction n with
  | zero => decide
  | succ k ih => rw [Nat.pow_succ]; omega

private theorem pow3_pos_nat (n : Nat) : 0 < 3 ^ n := by
  induction n with
  | zero => decide
  | succ k ih => rw [Nat.pow_succ]; omega

private theorem pow3_mod4_nat (n : Nat) : (3 ^ n) % 4 = if n % 2 = 0 then 1 else 3 := by
  induction n with
  | zero => decide
  | succ k ih =>
      rw [Nat.pow_succ, Nat.mul_mod, ih]
      by_cases hk : k % 2 = 0
      · have hk1 : (k + 1) % 2 ≠ 0 := by omega
        simp [hk, hk1]
      · have hk1 : (k + 1) % 2 = 0 := by omega
        simp [hk, hk1]

private theorem iterMap_T31_mersenne_run :
    ∀ (m a : Nat), 0 < a -> iterMap T31Nat m (2 ^ m * a - 1) = 3 ^ m * a - 1 := by
  intro m
  induction m with
  | zero =>
      intro a _
      simp [iterMap]
  | succ k ih =>
      intro a ha
      have hp2 : 0 < 2 ^ k := pow2_pos_nat k
      have hpa : 1 ≤ 2 ^ k * a := Nat.mul_le_mul hp2 ha
      have hx_eq : 2 ^ (k + 1) * a - 1 = 2 * (2 ^ k * a - 1) + 1 := by
        rw [Nat.pow_succ, Nat.mul_right_comm (2 ^ k) 2 a]
        omega
      have h1 : T31Nat (2 ^ (k + 1) * a - 1) = 2 ^ k * (3 * a) - 1 := by
        rw [hx_eq, T31Nat_odd]
        have hmul : 2 ^ k * (3 * a) = 3 * (2 ^ k * a) := by ac_rfl
        omega
      have hstep : iterMap T31Nat (k + 1) (2 ^ (k + 1) * a - 1) =
          iterMap T31Nat k (T31Nat (2 ^ (k + 1) * a - 1)) :=
        iterMap_add T31Nat k 1 (2 ^ (k + 1) * a - 1)
      rw [hstep, h1, ih (3 * a) (by omega)]
      have h3 : 3 ^ k * (3 * a) = 3 ^ (k + 1) * a := by
        rw [Nat.pow_succ]
        ac_rfl
      rw [h3]

private theorem sumRange_add_co (n : Nat) (f g : Nat -> Int) :
    sumRange n (fun r => f r + g r) = sumRange n f + sumRange n g := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih => simp only [sumRange, ih]; omega

private theorem sumRange_mul_right_co (n : Nat) (f : Nat -> Int) (c : Int) :
    sumRange n (fun r => f r * c) = sumRange n f * c := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih => simp only [sumRange, ih, Int.add_mul]

private theorem sumRange_mul_left_co (n : Nat) (c : Int) (f : Nat -> Int) :
    sumRange n (fun r => c * f r) = c * sumRange n f := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih => simp only [sumRange, ih, Int.mul_add]

/-- Multi-Way Cumulative Inward Coalescence, 4-Branch `(a, q, z)` Self-Reconstruction,
    & Infinite Dyadic Adjacent-Coalescence Tower (dissolving 2-branch duality in inward continuation):
    (1) Arbitrary-`m`-branch barycentric inward elimination: across `m` branches coalescing at `z`
        (`M_r * x_r + q * C_r = W_r * z` for `r < m`), ANY integer weight vector `alpha` with
        `∑_{r < m} alpha_r * W_r = 0` eliminates `z` simultaneously into
        `∑_{r < m} alpha_r * M_r * x_r + q * ∑_{r < m} alpha_r * C_r = 0`;
    (2) Post-duality `m ≥ 3` syzygy vs. `m = 2` underdetermination:
        - pairwise residuals `d01, d12, d20` obey weighted cyclic holonomy `W2 * d01 + W0 * d12 + W1 * d20 = 0`;
        - `m = 2` branches admit rational `(q, z)` for ANY `(x0, x1)` when `W0 * C1 ≠ W1 * C0` (zero self-check);
        - `m ≥ 3` branches eliminate BOTH `(q, z)` simultaneously via the `3 × 3` determinantal syzygy
          `M0*x0*(C1*W2 - C2*W1) + M1*x1*(C2*W0 - C0*W2) + M2*x2*(C0*W1 - C1*W0) = 0`;
    (3) 4-branch full `(a, q, z)` self-reconstruction inside `im(q_mask)`: on the depth-4 inward starts
        `(18*i + 4, 6*i + 1, 24*i + 5, 16*i + 3)` (`∀ i : Int`), simultaneous coalescence along words
        `(0, 1, 100, 1100)` holds **if and only if** `a = 3 ∧ q = 1 ∧ z = 9*i + 2`;
    (4) Infinite cumulative dyadic adjacent-coalescence & depth-7 anti-symmetric syzygy tower:
        - for EVERY scale `k ≥ 1` and `i : Nat`, `x_{k,i} = 2^k * t_{k,i} - 2` and `x_{k,i} + 1` stay
          strictly separated at horizon `k + 1` by `3^(k-1) * t_{k,i} > 0` and coalesce identically at
          horizon `k + 2` to `(3^k * t_{k,i} - 1) / 4`;
        - at horizon `7`, `T_{3,1}^7(256*m + 75) = 54*m + 16` and `T_{3,1}^6(128*m + 37) = 54*m + 17`
          force `b_{6*(64*m+18)+4} = -b_{6*(9*m+2)+4}`, closing `b_{24*(64*j+36)+16} = 0` (`m = 4*j + 2`)
          and anti-symmetrically pairing `b_{24*(64*j+4)+16} = -b_{24*(9*j)+16}` (`m = 4*j`). -/
theorem multiway_cumulative_inward_coalescence_and_dyadic_tower
    (m_br : Nat) (W M C x_br alpha : Nat -> Int) (q_sh z_hub : Int)
    (hcoal_all : ∀ r, r < m_br -> M r * x_br r + q_sh * C r = W r * z_hub)
    (hw_zero : sumRange m_br (fun r => alpha r * W r) = 0)
    (M0 C0 W0 x0 M1 C1 W1 x1 M2 C2 W2 x2 u0 u1 u2 : Int)
    (h0 : M0 * x0 + q_sh * C0 = W0 * z_hub)
    (h1 : M1 * x1 + q_sh * C1 = W1 * z_hub)
    (h2 : M2 * x2 + q_sh * C2 = W2 * z_hub)
    (a_sl q_sl z_sl i_hub : Int)
    (k_sc i_sc m_syz j_syz : Nat) (hk_sc : 1 ≤ k_sc)
    (f : Nat -> Int) (hfinv : ∀ u : Nat, 0 < u -> f (T31Nat u) = f u) :
    (sumRange m_br (fun r => alpha r * (M r * x_br r)) +
       q_sh * sumRange m_br (fun r => alpha r * C r) = 0) ∧
    (let d01 := W1 * u0 - W0 * u1
     let d12 := W2 * u1 - W1 * u2
     let d20 := W0 * u2 - W2 * u0
     let detCW := W0 * C1 - W1 * C0
     let q_num := W1 * (M0 * u0) - W0 * (M1 * u1)
     let z_num := C1 * (M0 * u0) - C0 * (M1 * u1)
     W2 * d01 + W0 * d12 + W1 * d20 = 0 ∧
     detCW * (M0 * u0) + q_num * C0 = W0 * z_num ∧
     detCW * (M1 * u1) + q_num * C1 = W1 * z_num ∧
     (M0 * x0) * (C1 * W2 - C2 * W1) +
       (M1 * x1) * (C2 * W0 - C0 * W2) +
       (M2 * x2) * (C0 * W1 - C1 * W0) = 0) ∧
    ((18 * i_hub + 4 = 2 * z_sl ∧
      a_sl * (6 * i_hub + 1) + q_sl = 2 * z_sl ∧
      a_sl * (24 * i_hub + 5) + q_sl = 8 * z_sl ∧
      a_sl * a_sl * (16 * i_hub + 3) + q_sl * (a_sl + 2) = 16 * z_sl) ↔
     (a_sl = 3 ∧ q_sl = 1 ∧ z_sl = 9 * i_hub + 2)) ∧
    (let t_ki := if k_sc % 2 = 0 then 4 * i_sc + 1 else 4 * i_sc + 3
     let x_ki := 2 ^ k_sc * t_ki - 2
     let bF : Nat -> Int := fun n => f (n + 1) - f n
     0 < 3 ^ (k_sc - 1) * t_ki ∧
     iterMap T31Nat (k_sc + 1) (x_ki + 1) - iterMap T31Nat (k_sc + 1) x_ki =
       3 ^ (k_sc - 1) * t_ki ∧
     iterMap T31Nat (k_sc + 2) (x_ki + 1) = (3 ^ k_sc * t_ki - 1) / 4 ∧
     iterMap T31Nat (k_sc + 2) x_ki = (3 ^ k_sc * t_ki - 1) / 4 ∧
     iterMap T31Nat 7 (256 * m_syz + 75) = 54 * m_syz + 16 ∧
     iterMap T31Nat 6 (128 * m_syz + 37) = 54 * m_syz + 17 ∧
     bF (6 * (64 * m_syz + 18) + 4) = - bF (6 * (9 * m_syz + 2) + 4) ∧
     bF (24 * (64 * j_syz + 36) + 16) = 0 ∧
     bF (24 * (64 * j_syz + 4) + 16) = - bF (24 * (9 * j_syz) + 16)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- Part (1): Arbitrary-m-branch barycentric z-elimination
    have hpt : sumRange m_br (fun r => alpha r * (M r * x_br r + q_sh * C r)) =
        sumRange m_br (fun r => (alpha r * W r) * z_hub) := by
      apply sumRange_congr
      intro r hr
      rw [hcoal_all r hr, Int.mul_assoc]
    have hlhs : sumRange m_br (fun r => alpha r * (M r * x_br r + q_sh * C r)) =
        sumRange m_br (fun r => alpha r * (M r * x_br r)) +
        q_sh * sumRange m_br (fun r => alpha r * C r) := by
      have h1 : (fun r => alpha r * (M r * x_br r + q_sh * C r)) =
          (fun r => alpha r * (M r * x_br r) + q_sh * (alpha r * C r)) := by
        funext r
        rw [Int.mul_add]
        have : alpha r * (q_sh * C r) = q_sh * (alpha r * C r) := by ac_rfl
        rw [this]
      rw [h1, sumRange_add_co, sumRange_mul_left_co]
    rw [← hlhs, hpt, sumRange_mul_right_co, hw_zero, Int.zero_mul]
  · -- Part (2): 3-branch cyclic holonomy, 2-branch underdetermination, & 3x3 determinantal syzygy
    dsimp only
    refine ⟨by grind, by grind, by grind, ?_⟩
    have e0 : M0 * x0 = W0 * z_hub - q_sh * C0 := by omega
    have e1 : M1 * x1 = W1 * z_hub - q_sh * C1 := by omega
    have e2 : M2 * x2 = W2 * z_hub - q_sh * C2 := by omega
    rw [e0, e1, e2]
    grind
  · -- Part (3): 4-branch full (a, q, z) self-reconstruction inside im(q_mask)
    constructor
    · rintro ⟨hz2, hb1, hb3, _⟩
      have hz_eq : z_sl = 9 * i_hub + 2 := by omega
      have hdiff : a_sl * (18 * i_hub + 4) = 3 * (18 * i_hub + 4) := by
        have hsub : (a_sl * (24 * i_hub + 5) + q_sl) - (a_sl * (6 * i_hub + 1) + q_sl) =
            8 * z_sl - 2 * z_sl := by omega
        have hl : (a_sl * (24 * i_hub + 5) + q_sl) - (a_sl * (6 * i_hub + 1) + q_sl) =
            a_sl * (18 * i_hub + 4) := by grind
        rw [hl, hz_eq] at hsub
        omega
      have hpos : 18 * i_hub + 4 ≠ 0 := by omega
      have hfac : (a_sl - 3) * (18 * i_hub + 4) = 0 := by grind
      have ha_eq : a_sl = 3 := by
        rcases Int.mul_eq_zero.mp hfac with ha0 | hp0
        · omega
        · exact False.elim (hpos hp0)
      have hq_eq : q_sl = 1 := by
        rw [ha_eq, hz_eq] at hb1
        omega
      exact ⟨ha_eq, hq_eq, hz_eq⟩
    · rintro ⟨rfl, rfl, rfl⟩
      refine ⟨by omega, by omega, by omega, by omega⟩
  · -- Part (4): Infinite dyadic adjacent-coalescence tower & depth-7 anti-symmetric syzygy
    dsimp only
    let m := k_sc - 1
    have hkm : k_sc = m + 1 := by omega
    let t_ki := if k_sc % 2 = 0 then 4 * i_sc + 1 else 4 * i_sc + 3
    have ht_pos : 0 < t_ki := by dsimp [t_ki]; split <;> omega
    have h3m_pos : 0 < 3 ^ m := pow3_pos_nat m
    have hsep_pos : 0 < 3 ^ m * t_ki := Nat.mul_pos h3m_pos ht_pos
    have hmod3m : (3 ^ m * t_ki) % 4 = 3 := by
      rw [Nat.mul_mod, pow3_mod4_nat m]
      dsimp [t_ki]
      by_cases hmev : m % 2 = 0
      · have hkod : k_sc % 2 ≠ 0 := by omega
        simp [hmev, hkod]
      · have hkev : k_sc % 2 = 0 := by omega
        simp [hmev, hkev]
    let q := (3 ^ m * t_ki) / 4
    have h3m_eq : 3 ^ m * t_ki = 4 * q + 3 := by
      have hdm := Nat.div_add_mod (3 ^ m * t_ki) 4
      rw [hmod3m] at hdm
      dsimp [q]
      omega
    have h3k_eq : 3 ^ k_sc * t_ki = 12 * q + 9 := by
      rw [hkm, Nat.pow_succ]
      have hmul : (3 ^ m * 3) * t_ki = 3 * (3 ^ m * t_ki) := by ac_rfl
      rw [hmul, h3m_eq]
      omega
    have hp2m : 1 ≤ 2 ^ m * t_ki := Nat.mul_le_mul (pow2_pos_nat m) ht_pos
    have hp2k : 2 ≤ 2 ^ k_sc * t_ki := by
      rw [hkm, Nat.pow_succ]
      have : 2 ^ m * 2 * t_ki = 2 * (2 ^ m * t_ki) := by ac_rfl
      omega
    have hx1_eq : (2 ^ k_sc * t_ki - 2) + 1 = 2 ^ k_sc * t_ki - 1 := by omega
    have hx1_k : iterMap T31Nat k_sc ((2 ^ k_sc * t_ki - 2) + 1) = 12 * q + 8 := by
      rw [hx1_eq, iterMap_T31_mersenne_run k_sc t_ki ht_pos, h3k_eq]
      omega
    have hx1_k1 : iterMap T31Nat (k_sc + 1) ((2 ^ k_sc * t_ki - 2) + 1) = 6 * q + 4 := by
      change T31Nat (iterMap T31Nat k_sc ((2 ^ k_sc * t_ki - 2) + 1)) = 6 * q + 4
      rw [hx1_k]
      have h12 : 12 * q + 8 = 2 * (6 * q + 4) := by omega
      rw [h12, T31Nat_even]
    have hx1_k2 : iterMap T31Nat (k_sc + 2) ((2 ^ k_sc * t_ki - 2) + 1) = 3 * q + 2 := by
      have hk2 : k_sc + 2 = (k_sc + 1) + 1 := by omega
      rw [hk2]
      change T31Nat (iterMap T31Nat (k_sc + 1) ((2 ^ k_sc * t_ki - 2) + 1)) = 3 * q + 2
      rw [hx1_k1]
      have h6 : 6 * q + 4 = 2 * (3 * q + 2) := by omega
      rw [h6, T31Nat_even]
    have hx0_eq : 2 ^ k_sc * t_ki - 2 = 2 * (2 ^ m * t_ki - 1) := by
      rw [hkm, Nat.pow_succ]
      have : 2 ^ m * 2 * t_ki = 2 * (2 ^ m * t_ki) := by ac_rfl
      omega
    have hx0_k : iterMap T31Nat k_sc (2 ^ k_sc * t_ki - 2) = 4 * q + 2 := by
      rw [hkm, iterMap_add T31Nat m 1]
      change iterMap T31Nat m (T31Nat (2 ^ (m + 1) * t_ki - 2)) = 4 * q + 2
      rw [← hkm, hx0_eq, T31Nat_even, iterMap_T31_mersenne_run m t_ki ht_pos, h3m_eq]
      omega
    have hx0_k1 : iterMap T31Nat (k_sc + 1) (2 ^ k_sc * t_ki - 2) = 2 * q + 1 := by
      change T31Nat (iterMap T31Nat k_sc (2 ^ k_sc * t_ki - 2)) = 2 * q + 1
      rw [hx0_k]
      have h4 : 4 * q + 2 = 2 * (2 * q + 1) := by omega
      rw [h4, T31Nat_even]
    have hx0_k2 : iterMap T31Nat (k_sc + 2) (2 ^ k_sc * t_ki - 2) = 3 * q + 2 := by
      have hk2 : k_sc + 2 = (k_sc + 1) + 1 := by omega
      rw [hk2]
      change T31Nat (iterMap T31Nat (k_sc + 1) (2 ^ k_sc * t_ki - 2)) = 3 * q + 2
      rw [hx0_k1, T31Nat_odd]
    have hdiv4 : (3 ^ k_sc * t_ki - 1) / 4 = 3 * q + 2 := by
      rw [h3k_eq]; omega
    have h75 : ∀ u : Nat, iterMap T31Nat 7 (256 * u + 75) = 54 * u + 16 := by
      intro u
      simp only [iterMap]
      have s1 : 256 * u + 75 = 2 * (128 * u + 37) + 1 := by omega
      rw [s1, T31Nat_odd]
      have s2 : 3 * (128 * u + 37) + 2 = 2 * (192 * u + 56) + 1 := by omega
      rw [s2, T31Nat_odd]
      have s3 : 3 * (192 * u + 56) + 2 = 2 * (288 * u + 85) := by omega
      rw [s3, T31Nat_even]
      have s4 : 288 * u + 85 = 2 * (144 * u + 42) + 1 := by omega
      rw [s4, T31Nat_odd]
      have s5 : 3 * (144 * u + 42) + 2 = 2 * (216 * u + 64) := by omega
      rw [s5, T31Nat_even]
      have s6 : 216 * u + 64 = 2 * (108 * u + 32) := by omega
      rw [s6, T31Nat_even]
      have s7 : 108 * u + 32 = 2 * (54 * u + 16) := by omega
      rw [s7, T31Nat_even]
    have h37 : ∀ u : Nat, iterMap T31Nat 6 (128 * u + 37) = 54 * u + 17 := by
      intro u
      simp only [iterMap]
      have s1 : 128 * u + 37 = 2 * (64 * u + 18) + 1 := by omega
      rw [s1, T31Nat_odd]
      have s2 : 3 * (64 * u + 18) + 2 = 2 * (96 * u + 28) := by omega
      rw [s2, T31Nat_even]
      have s3 : 96 * u + 28 = 2 * (48 * u + 14) := by omega
      rw [s3, T31Nat_even]
      have s4 : 48 * u + 14 = 2 * (24 * u + 7) := by omega
      rw [s4, T31Nat_even]
      have s5 : 24 * u + 7 = 2 * (12 * u + 3) + 1 := by omega
      rw [s5, T31Nat_odd]
      have s6 : 3 * (12 * u + 3) + 2 = 2 * (18 * u + 5) + 1 := by omega
      rw [s6, T31Nat_odd]
      omega
    have hf_iter : ∀ (t u : Nat), 0 < u -> f (iterMap T31Nat t u) = f u := by
      intro t
      induction t with
      | zero => intro _ _; rfl
      | succ s ih =>
          intro u hu
          have hpos_T : ∀ w, 0 < w -> 0 < T31Nat w := by
            intro w hw; unfold T31Nat; split <;> omega
          have hs_pos : 0 < iterMap T31Nat s u := iterMap_pos T31Nat hpos_T s u hu
          simp only [iterMap]
          rw [hfinv _ hs_pos, ih u hu]
    have hb6k4 : ∀ k : Nat, f (6 * k + 4 + 1) - f (6 * k + 4) = f (4 * k + 3) - f (2 * k + 1) := by
      intro k
      have h1 : T31Nat (4 * k + 3) = 6 * k + 5 := by
        have : 4 * k + 3 = 2 * (2 * k + 1) + 1 := by omega
        rw [this, T31Nat_odd]; omega
      have h2 : T31Nat (6 * k + 4) = 3 * k + 2 := by
        have : 6 * k + 4 = 2 * (3 * k + 2) := by omega
        rw [this, T31Nat_even]
      have h3 : T31Nat (2 * k + 1) = 3 * k + 2 := T31Nat_odd k
      have f1 := hfinv (4 * k + 3) (by omega)
      have f2 := hfinv (6 * k + 4) (by omega)
      have f3 := hfinv (2 * k + 1) (by omega)
      rw [h1] at f1
      rw [h2] at f2
      rw [h3] at f3
      have h65 : 6 * k + 4 + 1 = 6 * k + 5 := by omega
      rw [h65, ← f1, ← f2, f3]
    have hb24i4 : ∀ i' : Nat, f (24 * i' + 4 + 1) - f (24 * i' + 4) = 0 := by
      intro i'
      have hrew : 24 * i' + 4 = 6 * (4 * i') + 4 := by omega
      rw [hrew, hb6k4 (4 * i')]
      have c1 : iterMap T31Nat 4 (16 * i' + 3) = 9 * i' + 2 := by
        simp only [iterMap]
        have a1 : 16 * i' + 3 = 2 * (8 * i' + 1) + 1 := by omega
        rw [a1, T31Nat_odd]
        have a2 : 3 * (8 * i' + 1) + 2 = 2 * (12 * i' + 2) + 1 := by omega
        rw [a2, T31Nat_odd]
        have a3 : 3 * (12 * i' + 2) + 2 = 2 * (18 * i' + 4) := by omega
        rw [a3, T31Nat_even]
        have a4 : 18 * i' + 4 = 2 * (9 * i' + 2) := by omega
        rw [a4, T31Nat_even]
      have c2 : iterMap T31Nat 3 (8 * i' + 1) = 9 * i' + 2 := by
        simp only [iterMap]
        have a1 : 8 * i' + 1 = 2 * (4 * i') + 1 := by omega
        rw [a1, T31Nat_odd]
        have a2 : 3 * (4 * i') + 2 = 2 * (6 * i' + 1) := by omega
        rw [a2, T31Nat_even]
        have a3 : 6 * i' + 1 = 2 * (3 * i') + 1 := by omega
        rw [a3, T31Nat_odd]
        omega
      have f1 := hf_iter 4 (16 * i' + 3) (by omega)
      have f2 := hf_iter 3 (8 * i' + 1) (by omega)
      rw [c1] at f1
      rw [c2] at f2
      have k1 : 4 * (4 * i') + 3 = 16 * i' + 3 := by omega
      have k2 : 2 * (4 * i') + 1 = 8 * i' + 1 := by omega
      rw [k1, k2, ← f1, ← f2]
      omega
    have hsyz : ∀ u : Nat,
        f (6 * (64 * u + 18) + 4 + 1) - f (6 * (64 * u + 18) + 4) =
        -(f (6 * (9 * u + 2) + 4 + 1) - f (6 * (9 * u + 2) + 4)) := by
      intro u
      rw [hb6k4 (64 * u + 18)]
      have k1 : 4 * (64 * u + 18) + 3 = 256 * u + 75 := by omega
      have k2 : 2 * (64 * u + 18) + 1 = 128 * u + 37 := by omega
      rw [k1, k2]
      have f1 := hf_iter 7 (256 * u + 75) (by omega)
      have f2 := hf_iter 6 (128 * u + 37) (by omega)
      rw [h75 u] at f1
      rw [h37 u] at f2
      rw [← f1, ← f2]
      have h54 : 6 * (9 * u + 2) + 4 = 54 * u + 16 := by omega
      have h55 : 54 * u + 16 + 1 = 54 * u + 17 := by omega
      rw [h54, h55]
      omega
    refine ⟨hsep_pos, ?_, ?_, ?_, h75 m_syz, h37 m_syz, hsyz m_syz, ?_, ?_⟩
    · change iterMap T31Nat (k_sc + 1) ((2 ^ k_sc * t_ki - 2) + 1) -
        iterMap T31Nat (k_sc + 1) (2 ^ k_sc * t_ki - 2) = 3 ^ m * t_ki
      rw [hx1_k1, hx0_k1, h3m_eq]
      omega
    · change iterMap T31Nat (k_sc + 2) ((2 ^ k_sc * t_ki - 2) + 1) = (3 ^ k_sc * t_ki - 1) / 4
      rw [hx1_k2, hdiv4]
    · change iterMap T31Nat (k_sc + 2) (2 ^ k_sc * t_ki - 2) = (3 ^ k_sc * t_ki - 1) / 4
      rw [hx0_k2, hdiv4]
    · have hl : 24 * (64 * j_syz + 36) + 16 = 6 * (64 * (4 * j_syz + 2) + 18) + 4 := by omega
      have hr : 6 * (9 * (4 * j_syz + 2) + 2) + 4 = 24 * (9 * j_syz + 5) + 4 := by omega
      rw [hl, hsyz (4 * j_syz + 2), hr, hb24i4 (9 * j_syz + 5)]
      omega
    · have hl : 24 * (64 * j_syz + 4) + 16 = 6 * (64 * (4 * j_syz) + 18) + 4 := by omega
      have hr : 6 * (9 * (4 * j_syz) + 2) + 4 = 24 * (9 * j_syz) + 16 := by omega
      rw [hl, hsyz (4 * j_syz), hr]

/-- Odd/even `(u, 3u + 1)` collapse of `T31Nat` (zero seam, zero modular grids, zero extra constructs):
1. For every `u ≥ 1`:
   - if `u` is odd, `T31Nat u = T31Nat (3 * u + 1)` (1-step coalescence);
   - if `u = 2 * y` is even, `T31Nat (2 * y) = y` and `T31Nat (6 * y + 1) = 9 * y + 2`
     (1-step landing on the 4-branch self-reconstruction hub `9 * y + 2`).
2. For every `m ≥ 1`, there exist `r` and `u ≥ 1` such that
   `iterMap T31Nat (r + 2) (2 * m) = u` and `iterMap T31Nat (r + 2) (2 * m + 1) = 3 * u + 1`.
3. Consequently, for any `T31Nat`-invariant poset reading `L : Nat -> V` anchored at `L 1 = bot`
   (with bottom `bot ≤ v` and antisymmetry `a ≤ b -> b ≤ a -> a = b`),
     `(∀ y ≥ 1, L (6 * y + 1) ≤ L y) ↔ (∀ x ≥ 1, L x = bot)`,
   and identically `(∀ y ≥ 1, L (9 * y + 2) ≤ L y) ↔ (∀ x ≥ 1, L x = bot)`.
4. Direct classical-convergence corollary & `3x - 1` failing twin:
   - `(∀ y ≥ 1, ∃ s t, iterMap T31Nat s (6 * y + 1) = iterMap T31Nat t y) ↔ (∀ x ≥ 1, ∃ t, iterMap T31Nat t x = 1)`;
   - on `T3m1(2n) = n, T3m1(2n+1) = 3n+1`, the mirror `9*1 - 2 = 7` sits on the `{5, 7, 10}` cycle (`T3m1^3 7 = 7`) disjoint from `1` (`T3m1 1 = 1`).
-/
theorem odd_even_pair_collapse_T31 :
    (∀ u : Nat, u % 2 = 1 -> T31Nat u = T31Nat (3 * u + 1)) ∧
    (∀ y : Nat, T31Nat (2 * y) = y ∧ T31Nat (6 * y + 1) = 9 * y + 2) ∧
    (∀ m : Nat, 1 ≤ m -> ∃ r u : Nat, 1 ≤ u ∧
      iterMap T31Nat (r + 2) (2 * m) = u ∧
      iterMap T31Nat (r + 2) (2 * m + 1) = 3 * u + 1) ∧
    (∀ (V : Type) (le : V -> V -> Prop) (bot : V) (L : Nat -> V),
      (∀ v, le bot v) ->
      (∀ a b, le a b -> le b a -> a = b) ->
      (∀ x, 1 ≤ x -> L (T31Nat x) = L x) ->
      L 1 = bot ->
      (((∀ y, 1 ≤ y -> le (L (6 * y + 1)) (L y)) ↔ (∀ x, 1 ≤ x -> L x = bot)) ∧
       ((∀ y, 1 ≤ y -> le (L (9 * y + 2)) (L y)) ↔ (∀ x, 1 ≤ x -> L x = bot)))) ∧
    (((∀ y : Nat, 1 ≤ y -> ∃ s t : Nat, iterMap T31Nat s (6 * y + 1) = iterMap T31Nat t y) ↔
      (∀ x : Nat, 1 ≤ x -> ∃ t : Nat, iterMap T31Nat t x = 1)) ∧
     (let T3m1 : Nat -> Nat := fun n => if n % 2 = 0 then n / 2 else (3 * n - 1) / 2
      T3m1 1 = 1 ∧ T3m1 7 = 10 ∧ T3m1 10 = 5 ∧ T3m1 5 = 7)) := by
  have hodd : ∀ u : Nat, u % 2 = 1 -> T31Nat u = T31Nat (3 * u + 1) := by
    intro u hu
    have hk : u = 2 * (u / 2) + 1 := by omega
    have h3 : 3 * u + 1 = 2 * (3 * (u / 2) + 2) := by omega
    rw [hk, T31Nat_odd, ← hk, h3, T31Nat_even]
  have heven : ∀ y : Nat, T31Nat (2 * y) = y ∧ T31Nat (6 * y + 1) = 9 * y + 2 := by
    intro y
    refine ⟨T31Nat_even y, ?_⟩
    have h6 : 6 * y + 1 = 2 * (3 * y) + 1 := by omega
    rw [h6, T31Nat_odd]
    omega
  have hpow2_pos : ∀ k : Nat, 1 ≤ 2 ^ k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih => rw [Nat.pow_succ]; omega
  have hpow3_odd : ∀ k : Nat, 3 ^ k % 2 = 1 := by
    intro k
    induction k with
    | zero => simp
    | succ k ih => rw [Nat.pow_succ]; omega
  have hpow3_pos : ∀ k : Nat, 1 ≤ 3 ^ k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih => rw [Nat.pow_succ]; omega
  have hshift : ∀ s x : Nat, iterMap T31Nat (s + 1) x = iterMap T31Nat s (T31Nat x) := by
    intro s
    induction s with
    | zero => intro x; rfl
    | succ s ihs => intro x; exact congrArg T31Nat (ihs x)
  have hadd : ∀ a b x : Nat, iterMap T31Nat (a + b) x = iterMap T31Nat a (iterMap T31Nat b x) := by
    intro a b x
    induction a with
    | zero => simp [iterMap]
    | succ a iha =>
        have : a + 1 + b = (a + b) + 1 := by omega
        rw [this]
        simp only [iterMap]
        exact congrArg T31Nat iha
  have htrail : ∀ (r t : Nat), 1 ≤ t ->
      iterMap T31Nat r (2 ^ r * t - 1) = 3 ^ r * t - 1 := by
    intro r
    induction r with
    | zero =>
        intro t _
        simp [iterMap]
    | succ r ih =>
        intro t ht
        have h2r : 1 ≤ 2 ^ r := hpow2_pos r
        have h2rt : 1 ≤ 2 ^ r * t := Nat.mul_pos h2r ht
        have h2r1 : 2 ^ (r + 1) * t = 2 * (2 ^ r * t) := by
          rw [Nat.pow_succ, Nat.mul_right_comm, Nat.mul_comm (2 ^ r * t) 2]
        have hsplit : 2 ^ (r + 1) * t - 1 = 2 * (2 ^ r * t - 1) + 1 := by
          rw [h2r1]; omega
        have hstep : T31Nat (2 ^ (r + 1) * t - 1) = 3 * (2 ^ r * t - 1) + 2 := by
          rw [hsplit, T31Nat_odd]
        rw [hshift r, hstep]
        have h3eq : 3 * (2 ^ r * t - 1) + 2 = 2 ^ r * (3 * t) - 1 := by
          have : 2 ^ r * (3 * t) = 3 * (2 ^ r * t) := by
            rw [Nat.mul_left_comm]
          omega
        rw [h3eq, ih (3 * t) (by omega)]
        rw [Nat.pow_succ, Nat.mul_assoc, Nat.mul_comm 3 t]
  have hfactor : ∀ n : Nat, 1 ≤ n -> ∃ r t : Nat, t % 2 = 1 ∧ n = 2 ^ r * t := by
    intro n
    refine Nat.strongRecOn n ?_
    intro n ih hn
    by_cases hpar : n % 2 = 1
    · exact ⟨0, n, hpar, by simp⟩
    · have hq : 1 ≤ n / 2 := by omega
      have hlt : n / 2 < n := by omega
      rcases ih (n / 2) hlt hq with ⟨r, t, ht_odd, hqt⟩
      refine ⟨r + 1, t, ht_odd, ?_⟩
      rw [Nat.pow_succ, Nat.mul_right_comm, ← hqt]
      omega
  have hpair : ∀ m : Nat, 1 ≤ m -> ∃ r u : Nat, 1 ≤ u ∧
      iterMap T31Nat (r + 2) (2 * m) = u ∧
      iterMap T31Nat (r + 2) (2 * m + 1) = 3 * u + 1 := by
    intro m hm
    rcases hfactor (m + 1) (by omega) with ⟨r, t, ht_odd, hmt⟩
    have ht_pos : 1 ≤ t := by omega
    have h3r_odd : 3 ^ r % 2 = 1 := hpow3_odd r
    have h3rt_odd : (3 ^ r * t) % 2 = 1 := by
      rw [Nat.mul_mod, h3r_odd, ht_odd]
    have h3rt_ge3 : 3 ≤ 3 ^ r * t := by
      cases r with
      | zero =>
          simp only [Nat.pow_zero, Nat.one_mul] at hmt ⊢
          omega
      | succ r' =>
          have h3p : 1 ≤ 3 ^ r' := hpow3_pos r'
          rw [Nat.pow_succ]
          have : 3 * 1 ≤ 3 ^ r' * 3 := by omega
          exact Nat.le_trans this (Nat.le_mul_of_pos_right _ ht_pos)
    refine ⟨r, (3 ^ r * t - 1) / 2, by omega, ?_, ?_⟩
    · have h1 : iterMap T31Nat (r + 2) (2 * m) = T31Nat (iterMap T31Nat (r + 1) (2 * m)) := rfl
      rw [h1, hshift r (2 * m), T31Nat_even m]
      have hm_eq : m = 2 ^ r * t - 1 := by omega
      rw [hm_eq, htrail r t ht_pos]
      have hev : 3 ^ r * t - 1 = 2 * ((3 ^ r * t - 1) / 2) := by omega
      have hT2 := T31Nat_even ((3 ^ r * t - 1) / 2)
      rw [← hev] at hT2
      exact hT2
    · have h1 : iterMap T31Nat (r + 2) (2 * m + 1) = T31Nat (iterMap T31Nat (r + 1) (2 * m + 1)) := rfl
      rw [h1]
      have h2r1 : 2 ^ (r + 1) * t = 2 * (2 ^ r * t) := by
        rw [Nat.pow_succ, Nat.mul_right_comm, Nat.mul_comm (2 ^ r * t) 2]
      have hm1_eq : 2 * m + 1 = 2 ^ (r + 1) * t - 1 := by
        rw [h2r1]; omega
      rw [hm1_eq, htrail (r + 1) t ht_pos]
      have h3r1 : 3 ^ (r + 1) * t = 3 * (3 ^ r * t) := by
        rw [Nat.pow_succ, Nat.mul_right_comm, Nat.mul_comm (3 ^ r * t) 3]
      have hev : 3 ^ (r + 1) * t - 1 = 2 * (3 * ((3 ^ r * t - 1) / 2) + 1) := by
        rw [h3r1]; omega
      rw [hev, T31Nat_even]
  have hposet :
      ∀ (V : Type) (le : V -> V -> Prop) (bot : V) (L : Nat -> V),
        (∀ v, le bot v) ->
        (∀ a b, le a b -> le b a -> a = b) ->
        (∀ x, 1 ≤ x -> L (T31Nat x) = L x) ->
        L 1 = bot ->
        (((∀ y, 1 ≤ y -> le (L (6 * y + 1)) (L y)) ↔ (∀ x, 1 ≤ x -> L x = bot)) ∧
         ((∀ y, 1 ≤ y -> le (L (9 * y + 2)) (L y)) ↔ (∀ x, 1 ≤ x -> L x = bot))) := by
    intro V le bot L hbot hanti hLinv hL1
    have hL_iter : ∀ t x : Nat, 1 ≤ x -> L (iterMap T31Nat t x) = L x := by
      intro t
      induction t with
      | zero => intro _ _; rfl
      | succ t ih =>
          intro x hx
          have hpos_T : ∀ w, 0 < w -> 0 < T31Nat w := by
            intro w hw; unfold T31Nat; split <;> omega
          have htx : 1 ≤ iterMap T31Nat t x := iterMap_pos T31Nat hpos_T t x hx
          simp only [iterMap]
          rw [hLinv _ htx, ih x hx]
    have h69 : ∀ y : Nat, 1 ≤ y -> L (9 * y + 2) = L (6 * y + 1) := by
      intro y hy
      have := hLinv (6 * y + 1) (by omega)
      rw [(heven y).2] at this
      exact this
    have h6_iff : (∀ y, 1 ≤ y -> le (L (6 * y + 1)) (L y)) ↔ (∀ x, 1 ≤ x -> L x = bot) := by
      constructor
      · intro h6 x
        refine Nat.strongRecOn x ?_
        intro x ih hx
        by_cases hx1 : x = 1
        · rw [hx1]; exact hL1
        · by_cases hpar : x % 2 = 0
          · have hm_pos : 1 ≤ x / 2 := by omega
            have hm_lt : x / 2 < x := by omega
            have hx_eq : x = 2 * (x / 2) := by omega
            have hstep := hLinv (2 * (x / 2)) (by omega)
            rw [T31Nat_even] at hstep
            rw [hx_eq, ← hstep, ih (x / 2) hm_lt hm_pos]
          · have hm_pos : 1 ≤ x / 2 := by omega
            have hm_lt : x / 2 < x := by omega
            have hx_eq : x = 2 * (x / 2) + 1 := by omega
            rcases hpair (x / 2) hm_pos with ⟨r, u, hu_pos, h2m, h2m1⟩
            have hL2m : L (2 * (x / 2)) = bot := by
              have hstep := hLinv (2 * (x / 2)) (by omega)
              rw [T31Nat_even] at hstep
              rw [← hstep, ih (x / 2) hm_lt hm_pos]
            have hLu : L u = bot := by
              have := hL_iter (r + 2) (2 * (x / 2)) (by omega)
              rw [h2m] at this
              rw [this, hL2m]
            have hLx : L x = L (3 * u + 1) := by
              have := hL_iter (r + 2) (2 * (x / 2) + 1) (by omega)
              rw [h2m1] at this
              rw [hx_eq, ← this]
            by_cases hu_par : u % 2 = 1
            · have h1 := hLinv u hu_pos
              have h2 := hLinv (3 * u + 1) (by omega)
              rw [hodd u hu_par] at h1
              rw [hLx, ← h2, h1, hLu]
            · have hy_pos : 1 ≤ u / 2 := by omega
              have hu_eq : u = 2 * (u / 2) := by omega
              have hLy : L (u / 2) = bot := by
                have hstep := hLinv (2 * (u / 2)) (by omega)
                rw [T31Nat_even] at hstep
                rw [hstep, ← hu_eq, hLu]
              have h3u1 : 3 * u + 1 = 6 * (u / 2) + 1 := by omega
              have hle : le (L x) bot := by
                rw [hLx, h3u1, ← hLy]
                exact h6 (u / 2) hy_pos
              exact hanti (L x) bot hle (hbot (L x))
      · intro hall y hy
        rw [hall (6 * y + 1) (by omega), hall y hy]
        exact hbot bot
    refine ⟨h6_iff, ?_⟩
    constructor
    · intro h9
      apply h6_iff.mp
      intro y hy
      rw [← h69 y hy]
      exact h9 y hy
    · intro hall y hy
      rw [hall (9 * y + 2) (by omega), hall y hy]
      exact hbot bot
  -- Direct classical-convergence corollary via Bool reading `reaches1 x := (∃ t, iterMap T31Nat t x = 1)`
  have h1_cyc : ∀ k : Nat, iterMap T31Nat (2 * k) 1 = 1 := by
    intro k
    induction k with
    | zero => rfl
    | succ k ihk =>
        have hstep2 : iterMap T31Nat 2 1 = 1 := by decide
        have : 2 * (k + 1) = 2 + 2 * k := by omega
        rw [this, hadd 2 (2 * k) 1, ihk, hstep2]
  have hreach_inv : ∀ x : Nat, 1 ≤ x ->
      ((∃ t : Nat, iterMap T31Nat t (T31Nat x) = 1) ↔ (∃ t : Nat, iterMap T31Nat t x = 1)) := by
    intro x _
    constructor
    · rintro ⟨t, ht⟩
      exact ⟨t + 1, by rw [hshift t x]; exact ht⟩
    · rintro ⟨t, ht⟩
      cases t with
      | zero =>
          simp only [iterMap] at ht
          rw [ht]
          exact ⟨1, by decide⟩
      | succ t' =>
          rw [hshift t' x] at ht
          exact ⟨t', ht⟩
  have hreach_coal : ∀ a b : Nat,
      (∃ s t : Nat, iterMap T31Nat s a = iterMap T31Nat t b) ->
      (∃ t : Nat, iterMap T31Nat t b = 1) ->
      (∃ t : Nat, iterMap T31Nat t a = 1) := by
    intro a b ⟨s, t, hst⟩ ⟨tb, htb⟩
    by_cases hle : t ≤ tb
    · refine ⟨(tb - t) + s, ?_⟩
      rw [hadd (tb - t) s a, hst, ← hadd (tb - t) t b]
      have : tb - t + t = tb := by omega
      rw [this, htb]
    · have hlt : tb ≤ t := by omega
      -- Since iterMap T31Nat tb b = 1, iterMap T31Nat t b is either 1 or 2, so in ≤ 1 more step it hits 1!
      have h12 : ∀ d : Nat, iterMap T31Nat d 1 = 1 ∨ iterMap T31Nat d 1 = 2 := by
        intro d
        induction d with
        | zero => left; rfl
        | succ d ihd =>
            simp only [iterMap]
            rcases ihd with h1 | h2
            · right; rw [h1]; decide
            · left; rw [h2]; decide
      have htb_step : iterMap T31Nat t b = iterMap T31Nat (t - tb) 1 := by
        have hdt : (t - tb) + tb = t := by omega
        calc iterMap T31Nat t b = iterMap T31Nat ((t - tb) + tb) b := by rw [hdt]
          _ = iterMap T31Nat (t - tb) (iterMap T31Nat tb b) := hadd (t - tb) tb b
          _ = iterMap T31Nat (t - tb) 1 := by rw [htb]
      rcases h12 (t - tb) with h1 | h2
      · exact ⟨s, by rw [hst, htb_step, h1]⟩
      · refine ⟨1 + s, ?_⟩
        rw [hadd 1 s a, hst, htb_step, h2]
        decide
  have hclassical :
      (∀ y : Nat, 1 ≤ y -> ∃ s t : Nat, iterMap T31Nat s (6 * y + 1) = iterMap T31Nat t y) ↔
      (∀ x : Nat, 1 ≤ x -> ∃ t : Nat, iterMap T31Nat t x = 1) := by
    constructor
    · intro hcoal
      let L : Nat -> Prop := fun x => ∃ t : Nat, iterMap T31Nat t x = 1
      -- Use reverse implication on `Prop` (`bot := True`, `le p q := q -> p`)
      have hmain := (hposet Prop (fun p q => q -> p) True L
        (fun _ _ => trivial)
        (fun a b hab hba => propext ⟨hba, hab⟩)
        (fun x hx => propext (hreach_inv x hx))
        (propext ⟨fun _ => trivial, fun _ => ⟨0, rfl⟩⟩)).1
      have hall : ∀ x, 1 ≤ x -> L x = True := hmain.mp (fun y hy => hreach_coal (6 * y + 1) y (hcoal y hy))
      intro x hx
      exact (of_eq_true (hall x hx))
    · intro hall y hy
      rcases hall (6 * y + 1) (by omega) with ⟨s, hs⟩
      rcases hall y hy with ⟨t, ht⟩
      exact ⟨s, t, by rw [hs, ht]⟩
  refine ⟨hodd, heven, hpair, hposet, hclassical, ?_⟩
  decide

/-- Strictly descending `+1`-weighted sum of `b(6k+4)` along the 3-branch reduction `R31Nat`. -/
def sumR31B (b : Nat -> Int) (x : Nat) : Int :=
  if x ≤ 1 then 0
  else if x % 2 = 0 then
    sumR31B b (x / 2)
  else if x % 4 = 1 then
    sumR31B b ((3 * x + 1) / 4)
  else
    b (6 * ((x - 3) / 4) + 4) + sumR31B b ((x - 1) / 2)
termination_by x
decreasing_by all_goals omega

/-- Oriented Boundary-Field Reconstruction & `3x - 1` Sign-Flip Theorem (`b_{6k+4} ≤ 0 ↔ f ≡ 0`):
    for ANY `T31Nat`-invariant `f : Nat -> Int` anchored at `f 1 = 0` (`∀ x ≥ 1, f (T31Nat x) = f x`)
    with difference field `b n := f (n + 1) - f n`:
    (1) `b (6 * k + 4) = f (4 * k + 3) - f (2 * k + 1)` identically for all `k : Nat`;
    (2) `f x = sumR31B b x` for every `x ≥ 1` (exact finite `+1`-coefficient reconstruction);
    (3) if `∀ x ≥ 1, 0 ≤ f x`, then one-sided `(∀ k, b (6 * k + 4) ≤ 0) ↔ (∀ x ≥ 1, f x = 0)`;
    (4) on `T3m1Nat`, the generator flips to `(4k+1, 2k+1)` (`T3m1Nat 5 = 7`, `T3m1Nat 8 = 4 = T3m1Nat 3`),
        reversing the inequality to `b_{6k+1} ≥ 0`, broken immediately at `k = 1` (`b5 7 = -1 < 0`). -/
theorem oriented_b6k4_reconstruction_T31
    (f : Nat -> Int) (hf1 : f 1 = 0) (hfinv : ∀ x : Nat, 1 ≤ x -> f (T31Nat x) = f x) :
    let b : Nat -> Int := fun n => f (n + 1) - f n
    (∀ k : Nat, b (6 * k + 4) = f (4 * k + 3) - f (2 * k + 1)) ∧
    (∀ x : Nat, 1 ≤ x -> f x = sumR31B b x) ∧
    ((∀ x : Nat, 1 ≤ x -> 0 ≤ f x) ->
      ((∀ k : Nat, b (6 * k + 4) ≤ 0) ↔ (∀ x : Nat, 1 ≤ x -> f x = 0))) ∧
    (let f5 : Nat -> Int := fun n => if n = 5 ∨ n = 7 ∨ n = 10 then 1 else 0
     T3m1Nat 5 = 7 ∧ T3m1Nat 8 = 4 ∧ T3m1Nat 3 = 4 ∧ f5 8 - f5 7 = -1) := by
  intro b
  have hgen : ∀ k : Nat, b (6 * k + 4) = f (4 * k + 3) - f (2 * k + 1) := by
    intro k
    dsimp [b]
    have h1 : T31Nat (4 * k + 3) = 6 * k + 5 := by
      have : 4 * k + 3 = 2 * (2 * k + 1) + 1 := by omega
      rw [this, T31Nat_odd]; omega
    have h2 : T31Nat (6 * k + 4) = 3 * k + 2 := by
      have : 6 * k + 4 = 2 * (3 * k + 2) := by omega
      rw [this, T31Nat_even]
    have h3 : T31Nat (2 * k + 1) = 3 * k + 2 := T31Nat_odd k
    have f1 := hfinv (4 * k + 3) (by omega)
    have f2 := hfinv (6 * k + 4) (by omega)
    have f3 := hfinv (2 * k + 1) (by omega)
    rw [h1] at f1
    rw [h2] at f2
    rw [h3] at f3
    have h65 : 6 * k + 4 + 1 = 6 * k + 5 := by omega
    rw [h65, ← f1, ← f2, f3]
  have hrec : ∀ x : Nat, 1 ≤ x -> f x = sumR31B b x := by
    intro x
    refine Nat.strongRecOn x ?_
    intro x ih hx
    rw [sumR31B]
    by_cases h1 : x ≤ 1
    · have hx1 : x = 1 := by omega
      simp only [h1, ↓reduceIte]
      rw [hx1, hf1]
    · simp only [h1, ↓reduceIte]
      by_cases h2 : x % 2 = 0
      · simp only [h2, ↓reduceIte]
        have hx_eq : x = 2 * (x / 2) := by omega
        have hstep := hfinv (2 * (x / 2)) (by omega)
        rw [T31Nat_even] at hstep
        rw [← ih (x / 2) (by omega) (by omega), hstep, ← hx_eq]
      · simp only [h2, ↓reduceIte]
        by_cases h4 : x % 4 = 1
        · simp only [h4, ↓reduceIte]
          let k := x / 4
          have hx_eq : x = 4 * k + 1 := by omega
          have hq_eq : (3 * x + 1) / 4 = 3 * k + 1 := by omega
          have ht1 : T31Nat (4 * k + 1) = 6 * k + 2 := by
            have : 4 * k + 1 = 2 * (2 * k) + 1 := by omega
            rw [this, T31Nat_odd]; omega
          have ht2 : T31Nat (6 * k + 2) = 3 * k + 1 := by
            have : 6 * k + 2 = 2 * (3 * k + 1) := by omega
            rw [this, T31Nat_even]
          have f1 := hfinv (4 * k + 1) (by omega)
          have f2 := hfinv (6 * k + 2) (by omega)
          rw [ht1] at f1
          rw [ht2] at f2
          rw [← ih ((3 * x + 1) / 4) (by omega) (by omega), hq_eq, f2, f1, ← hx_eq]
        · simp only [h4, ↓reduceIte]
          let k := (x - 3) / 4
          have hx_eq : x = 4 * k + 3 := by omega
          have hr_eq : (x - 1) / 2 = 2 * k + 1 := by omega
          have hih := ih ((x - 1) / 2) (by omega) (by omega)
          rw [← hih, hr_eq, hgen k, ← hx_eq]
          omega
  have hsum_le0 : (∀ k : Nat, b (6 * k + 4) ≤ 0) -> ∀ x : Nat, sumR31B b x ≤ 0 := by
    intro hle x
    refine Nat.strongRecOn x ?_
    intro x ih
    rw [sumR31B]
    by_cases h1 : x ≤ 1
    · simp only [h1, ↓reduceIte]; omega
    · simp only [h1, ↓reduceIte]
      by_cases h2 : x % 2 = 0
      · simp only [h2, ↓reduceIte]; exact ih (x / 2) (by omega)
      · simp only [h2, ↓reduceIte]
        by_cases h4 : x % 4 = 1
        · simp only [h4, ↓reduceIte]; exact ih ((3 * x + 1) / 4) (by omega)
        · simp only [h4, ↓reduceIte]
          have hb0 := hle ((x - 3) / 4)
          have hih := ih ((x - 1) / 2) (by omega)
          omega
  refine ⟨hgen, hrec, ?_, by decide⟩
  intro hnonneg
  constructor
  · intro hle x hx
    have h1 := hrec x hx
    have h2 := hsum_le0 hle x
    have h3 := hnonneg x hx
    omega
  · intro hzero k
    rw [hgen k, hzero (4 * k + 3) (by omega), hzero (2 * k + 1) (by omega)]
    omega

end ResidualObstruction
