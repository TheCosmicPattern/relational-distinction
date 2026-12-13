import ResidualObstruction.ObstructionCalculus

namespace ResidualObstruction

/-!
# Pure-Order Well-Founded Descent, Cone-Free Virtual-Lens Seam Collapse, Zero-gcd Scene Exclusion, Theorem 5, Theorem 5B, Proposition 5A, and Proposition 5C.

Self-contained Lean 4 core formalization (`Init` only, zero Mathlib, zero `sorry`):
carrier-free well-founded descent equivalence on arbitrary `(X, ≺, u)`, cone-free partial-order
antisymmetry seam collapse on arbitrary `(V, ⊑, ⊥)`, universal coalescence lens `π_0(T)`,
order-faithful virtual-lens transport (complement-fiber inclusion, multi-reader product lattice,
Cayley bounded aperture, zero-arithmetic bitwise mask), and zero-`gcd` native scene exclusion.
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
        (`1 < q` and `1 < T_{3,q}(1)`), leaving `1` permanently non-descending before any cycle test;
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
    (1 < qPos ∧ 1 < T3q qPos 1) ∧
    ((W_w * x_0 = M_w * x_0 + q * C_w ↔ mu_w * x_0 = q * C_w) ∧
     (1 : Int) * 2363 = 139 * 17 ∧
     ¬ (∃ d : Int, 1 < d ∧ d ∣ (1 : Int))) ∧
    (R3m1Nat 5 = 3 ∧ ¬ Coalesces T3m1Nat 5 1 ∧ ¬ Coalesces T3m1Nat 5 3 ∧
     ¬ CoalLe T3m1Nat 1 5 (R3m1Nat 5)) := by
  intro qPos mu_w
  refine ⟨?_, ?_, ?_⟩
  · refine ⟨by dsimp [qPos]; omega, ?_⟩
    unfold T3q; dsimp [qPos]; omega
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

end ResidualObstruction
