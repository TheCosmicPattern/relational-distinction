namespace ResidualObstruction

/-!
# Theorem 2A & Corollary 2A.1: Residual Obstruction Calculus

Self-contained Lean 4 core formalization (no Mathlib, zero `sorry`) of:
- `(2.5a)` two-step comparative transport & upper-triangular 2x2 block multiplication
- Remainder telescoping `x_0 = sum_{j < N} (x_j - x_{j+1}) + x_N`
- `(2.6)` composition cocycle and `(2.7)` section-change coboundary
- Theorem 2A(b) Differential Cancellation Law on affine maps
- Theorem 2A(c)(1)–(3) subset-quantified preservation/reflection & `E-34` counterexample
- Theorem 2A(c)(4) adjoint saturation triple (`exists_f -| f* -| forall_f`) & 3-cell partition
- Corollary 2A.1 `(2.8)` homological bridge & target-section cancellation
-/

/-- Recursive integer sum over `[0, n)` (since `Nat.sum` is not in Lean 4 core). -/
def sumRange (n : Nat) (f : Nat -> Int) : Int :=
  match n with
  | 0 => 0
  | k + 1 => sumRange k f + f k

/-- `(2.5a)` Two-step comparative transport: `F (g (g x)) - F x` splits into consecutive steps. -/
theorem two_step_comparative_transport {X : Type} (F : X -> Int) (g : X -> X) (x : X) :
    F (g (g x)) - F x = (F (g (g x)) - F (g x)) + (F (g x) - F x) := by
  omega

/-- Upper-triangular 2x2 block matrix `[[b, a], [0, 1]]` action on `(x, 1)`. -/
def blockMul (b2 a2 b1 a1 : Int) : Int × Int :=
  (b2 * b1, b2 * a1 + a2)

theorem blockMul_action (b2 a2 b1 a1 x : Int) :
    let (b, a) := blockMul b2 a2 b1 a1
    b * x + a = b2 * (b1 * x + a1) + a2 := by
  simp [blockMul]
  rw [Int.mul_add, Int.mul_assoc]
  omega

/-- Remainder telescoping: `x 0 = sum_{j < N} (x j - x (j + 1)) + x N`. -/
theorem residual_split_telescoping (x : Nat -> Int) :
    ∀ N : Nat, x 0 = sumRange N (fun j => x j - x (j + 1)) + x N := by
  intro N
  induction N with
  | zero =>
      simp [sumRange]
  | succ k ih =>
      simp [sumRange]
      omega

/-- Clean `Int`-valued `(2.6)` composition cocycle over `Z`-modules/linear sections:
    if `g` is `Int`-linear (`g (a - b) = g a - g b`), then
    `g (f x) - sZ_gf = g (f x - sY_f) + (g sY_f - sZ_gf)`. -/
theorem composition_cocycle_int {X Y : Type}
    (f : X -> Int) (g : Int -> Int)
    (g_sub : ∀ u v : Int, g (u - v) = g u - g v)
    (sY_f : X -> Int) (sZ_gf : Y -> Int) (pi : X -> Y) (x : X) :
    g (f x) - sZ_gf (pi x) = g (f x - sY_f x) + (g (sY_f x) - sZ_gf (pi x)) := by
  rw [g_sub]
  omega

/-- `(2.7)` Section-change coboundary: changing section `s` to `s' = s + h` shifts the residual by `-h`. -/
theorem section_change_coboundary {X Y : Type}
    (f : X -> Int) (pi : X -> Y) (s h : Y -> Int) (x : X) :
    (f x - (s (pi x) + h (pi x))) = (f x - s (pi x)) - h (pi x) := by
  omega

/-- Theorem 2A(b): Differential Cancellation Law on any affine map `f(x) = a * x + b`. -/
theorem differential_cancellation_linear (a b c x : Int) :
    (a * (x + c) + b) - (a * x + b) = a * c := by
  rw [Int.mul_add]
  omega

theorem second_diff_vanishes (a b c1 c2 x : Int) :
    ((a * ((x + c1) + c2) + b) - (a * (x + c1) + b)) -
    ((a * (x + c2) + b) - (a * x + b)) = 0 := by
  rw [differential_cancellation_linear a b c2 (x + c1)]
  rw [differential_cancellation_linear a b c2 x]
  omega

/-- Theorem 2A(c)(1): Obstruction preservation is equivalent to subset-quantified contrapositive. -/
theorem preservation_iff_subset_contrapositive {X Y : Type}
    (f : X -> Y) (O_X : X -> Prop) (O_Y : Y -> Prop) :
    (∀ x, O_X x -> O_Y (f x)) ↔
    (∀ A : X -> Prop, (∀ x, A x -> ¬ O_Y (f x)) -> (∀ x, A x -> ¬ O_X x)) := by
  constructor
  · intro hpres A hnoY x hAx hOx
    exact hnoY x hAx (hpres x hOx)
  · intro hsub x hOx
    have h := hsub (fun z => z = x)
    -- If `¬ O_Y (f x)`, then `∀ z, z = x -> ¬ O_Y (f z)`, giving `¬ O_X x`, contradiction.
    by_cases hy : O_Y (f x)
    · exact hy
    · exfalso
      apply h
      · intro z hz
        subst hz
        exact hy
      · rfl
      · exact hOx

/-- Theorem 2A(c)(2): Obstruction reflection is equivalent to subset-quantified forward clean transport. -/
theorem reflection_iff_subset_forward {X Y : Type}
    (f : X -> Y) (O_X : X -> Prop) (O_Y : Y -> Prop) :
    (∀ x, O_Y (f x) -> O_X x) ↔
    (∀ A : X -> Prop, (∀ x, A x -> ¬ O_X x) -> (∀ x, A x -> ¬ O_Y (f x))) := by
  constructor
  · intro hrefl A hnoX x hAx hy
    exact hnoX x hAx (hrefl x hy)
  · intro hsub x hy
    by_cases hx : O_X x
    · exact hx
    · exfalso
      apply hsub (fun z => z = x)
      · intro z hz
        subst hz
        exact hx
      · rfl
      · exact hy

/-- `E-34` Counterexample: for fixed `X`, `(∀ x, ¬ O_Y (f x)) -> (∀ x, ¬ O_X x)` can hold vacuously
    while preservation `∀ x, O_X x -> O_Y (f x)` is FALSE. -/
theorem fixed_X_converse_false_E34 :
    ∃ (f : Bool -> Bool) (O_X O_Y : Bool -> Prop),
      ((∀ x, ¬ O_Y (f x)) -> (∀ x, ¬ O_X x)) ∧ ¬ (∀ x, O_X x -> O_Y (f x)) := by
  refine ⟨id, (fun _ => True), (fun b => b = true), ?_, ?_⟩
  · intro hnoY x _
    exact hnoY true rfl
  · intro hpres
    have hfalse : false = true := hpres false trivial
    cases hfalse

/-- Theorem 2A(c)(4): Adjoint saturation triple `exists_f -| f* -| forall_f`. -/
def existsImg {X Y : Type} (f : X -> Y) (A : X -> Prop) : Y -> Prop :=
  fun y => ∃ x, f x = y ∧ A x

def pullbackImg {X Y : Type} (f : X -> Y) (B : Y -> Prop) : X -> Prop :=
  fun x => B (f x)

def forallImg {X Y : Type} (f : X -> Y) (A : X -> Prop) : Y -> Prop :=
  fun y => ∀ x, f x = y -> A x

theorem exists_adj_pullback {X Y : Type} (f : X -> Y) (A : X -> Prop) (B : Y -> Prop) :
    (∀ y, existsImg f A y -> B y) ↔ (∀ x, A x -> pullbackImg f B x) := by
  constructor
  · intro h x hAx
    exact h (f x) ⟨x, rfl, hAx⟩
  · intro h y ⟨x, hfx, hAx⟩
    subst hfx
    exact h x hAx

theorem pullback_adj_forall {X Y : Type} (f : X -> Y) (B : Y -> Prop) (A : X -> Prop) :
    (∀ x, pullbackImg f B x -> A x) ↔ (∀ y, B y -> forallImg f A y) := by
  constructor
  · intro h y hBy x hfx
    subst hfx
    exact h x hBy
  · intro h x hBfx
    exact h (f x) hBfx x rfl

/-- Three-cell partition of `existsImg f (fun _ => True)`:
    every image point `y` lies in exactly one of:
    1. clean: `forallImg f (fun x => ¬ O_X x) y`
    2. mixed: `existsImg f O_X y ∧ existsImg f (fun x => ¬ O_X x) y`
    3. pure-obstructed: `forallImg f O_X y` -/
theorem three_cell_partition {X Y : Type} (f : X -> Y) (O_X : X -> Prop) (y : Y)
    (_him : existsImg f (fun _ => True) y) :
    (forallImg f (fun x => ¬ O_X x) y ∨
     (existsImg f O_X y ∧ existsImg f (fun x => ¬ O_X x) y) ∨
     forallImg f O_X y) := by
  by_cases h1 : existsImg f O_X y
  · by_cases h2 : existsImg f (fun x => ¬ O_X x) y
    · exact Or.inr (Or.inl ⟨h1, h2⟩)
    · refine Or.inr (Or.inr ?_)
      intro x hfx
      by_cases hx : O_X x
      · exact hx
      · exfalso
        exact h2 ⟨x, hfx, hx⟩
  · refine Or.inl ?_
    intro x hfx hx
    exact h1 ⟨x, hfx, hx⟩

theorem three_cell_disjoint_clean_mixed {X Y : Type} (f : X -> Y) (O_X : X -> Prop) (y : Y) :
    ¬ (forallImg f (fun x => ¬ O_X x) y ∧ existsImg f O_X y) := by
  rintro ⟨hclean, ⟨x, hfx, hOx⟩⟩
  exact hclean x hfx hOx

theorem three_cell_disjoint_pure_mixed {X Y : Type} (f : X -> Y) (O_X : X -> Prop) (y : Y) :
    ¬ (forallImg f O_X y ∧ existsImg f (fun x => ¬ O_X x) y) := by
  rintro ⟨hpure, ⟨x, hfx, hnOx⟩⟩
  exact hnOx (hpure x hfx)

/-- Corollary 2A.1 `(2.8)`: Homological bridge and target-section cancellation for additive `f`. -/
theorem homological_bridge_cor2A1 (f : Int -> Int)
    (f_add : ∀ u v : Int, f (u + v) = f u + f v)
    (x r : Int) :
    f (x + r) - f x = f r := by
  rw [f_add]
  omega

/-- Theorem 2A(b)(3): Base-refinement orthogonal rank split `d * m - 1 = m * (d - 1) + (m - 1)`. -/
theorem base_refinement_rank_split (d m : Int) :
    d * m - 1 = m * (d - 1) + (m - 1) := by
  rw [Int.mul_sub, Int.mul_one, Int.mul_comm d m]
  omega

/-- §2 Base incidental: Adjacent-base `(n - 1, n)` Bezout coprimality and alternating-sign square identity. -/
theorem adjacent_base_duality (n : Int) :
    1 * n - 1 * (n - 1) = 1 ∧ (n - 1) + 1 = n ∧ (n - 1) * (n - 1) - 1 = n * (n - 2) := by
  refine ⟨by omega, by omega, ?_⟩
  have h1 : (n - 1) * (n - 1) = n * n - n - n + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
    omega
  have h2 : n * (n - 2) = n * n - n * 2 := Int.mul_sub n n 2
  have h3 : n * 2 = n + n := by
    rw [Int.mul_comm]
    omega
  omega

/-- §2 Base incidental: Base-reversal involution `V_b(r) = (b - 1) - r` has a fixed center iff `b` is odd. -/
theorem base_reversal_involution (b r : Int) :
    (b - 1) - ((b - 1) - r) = r ∧ ((b - 1) - r = r ↔ 2 * r = b - 1) := by
  constructor
  · omega
  · omega

/-- Theorem 2A(b)(2) invariant inner product (`G`-averaging): for ANY involution `T` on `Z^2`
    (`T (T v) = v`, including non-unitary `T = [[1,1],[0,-1]]`), the `G`-averaged inner product
    `<u, v>_G = <u, v> + <T u, T v>` makes `I + T` and `I - T` strictly orthogonal:
    `<u + T u, v - T v>_G = 0`. -/
def dot2 (u v : Int × Int) : Int :=
  u.1 * v.1 + u.2 * v.2

def add2 (u v : Int × Int) : Int × Int :=
  (u.1 + v.1, u.2 + v.2)

def sub2 (u v : Int × Int) : Int × Int :=
  (u.1 - v.1, u.2 - v.2)

def invDot2 (T : Int × Int -> Int × Int) (u v : Int × Int) : Int :=
  dot2 u v + dot2 (T u) (T v)

theorem invariant_inner_product_ortho
    (T : Int × Int -> Int × Int)
    (hadd : ∀ a b, T (add2 a b) = add2 (T a) (T b))
    (hsub : ∀ a b, T (sub2 a b) = sub2 (T a) (T b))
    (hinv : ∀ a, T (T a) = a)
    (u v : Int × Int) :
    invDot2 T (add2 u (T u)) (sub2 v (T v)) = 0 := by
  have hTu : T (add2 u (T u)) = add2 (T u) u := by
    rw [hadd, hinv]
  have hTv : T (sub2 v (T v)) = sub2 (T v) v := by
    rw [hsub, hinv]
  unfold invDot2
  rw [hTu, hTv]
  simp only [dot2, add2, sub2]
  have h1 : (u.1 + (T u).1) * (v.1 - (T v).1) + ((T u).1 + u.1) * ((T v).1 - v.1) = 0 := by
    have hc : (T u).1 + u.1 = u.1 + (T u).1 := by omega
    rw [hc, ← Int.mul_add]
    have hz : (v.1 - (T v).1) + ((T v).1 - v.1) = 0 := by omega
    rw [hz, Int.mul_zero]
  have h2 : (u.2 + (T u).2) * (v.2 - (T v).2) + ((T u).2 + u.2) * ((T v).2 - v.2) = 0 := by
    have hc : (T u).2 + u.2 = u.2 + (T u).2 := by omega
    rw [hc, ← Int.mul_add]
    have hz : (v.2 - (T v).2) + ((T v).2 - v.2) = 0 := by omega
    rw [hz, Int.mul_zero]
  omega

/-- Theorem 2A(d) Level 3 — Quantitative Obstruction Transport composition:
    if `c_f * d_X(x) <= d_Y(f x) <= C_f * d_X(x)` and `c_g * d_Y(y) <= d_Z(g y) <= C_g * d_Y(y)`
    with nonnegative constants, then `(c_g * c_f) * d_X(x) <= d_Z(g (f x)) <= (C_g * C_f) * d_X(x)`. -/
theorem quantitative_obstruction_compose {X Y Z : Type}
    (f : X -> Y) (g : Y -> Z)
    (dX : X -> Int) (dY : Y -> Int) (dZ : Z -> Int)
    (cf Cf cg Cg : Int)
    (hcg : cg ≥ 0) (hCg : Cg ≥ 0)
    (hf : ∀ x, cf * dX x ≤ dY (f x) ∧ dY (f x) ≤ Cf * dX x)
    (hg : ∀ y, cg * dY y ≤ dZ (g y) ∧ dZ (g y) ≤ Cg * dY y)
    (x : X) :
    (cg * cf) * dX x ≤ dZ (g (f x)) ∧ dZ (g (f x)) ≤ (Cg * Cf) * dX x := by
  rcases hf x with ⟨hf1, hf2⟩
  rcases hg (f x) with ⟨hg1, hg2⟩
  constructor
  · have hmul : cg * (cf * dX x) ≤ cg * dY (f x) := Int.mul_le_mul_of_nonneg_left hf1 hcg
    rw [Int.mul_assoc]
    exact Int.le_trans hmul hg1
  · have hmul : Cg * dY (f x) ≤ Cg * (Cf * dX x) := Int.mul_le_mul_of_nonneg_left hf2 hCg
    rw [Int.mul_assoc]
    exact Int.le_trans hg2 hmul

/-- Upper-triangular fiber-quotient operator `T_f(r, u) = (f r + tau_f u, fbar u)`
    and unipotent shear `U(h)(r, u) = (r - h u, u)` (`Uinv(h)(r, u) = (r + h u, u)`). -/
def triAct {SX SY : Type} (f : Int -> Int) (tau : SX -> Int) (fbar : SX -> SY)
    (p : Int × SX) : Int × SY :=
  (f p.1 + tau p.2, fbar p.2)

def unipShear {S : Type} (h : S -> Int) (p : Int × S) : Int × S :=
  (p.1 - h p.2, p.2)

def unipShearInv {S : Type} (h : S -> Int) (p : Int × S) : Int × S :=
  (p.1 + h p.2, p.2)

/-- Theorem 2A(a): Functorial upper-triangular composition `T_g o T_f = T_{g o f}` AND
    unipotent residual-homotopy conjugation `U(h_Y) o T_f o U(h_X)^{-1}` reproducing `(2.6)`–`(2.7)`. -/
theorem residual_homotopy_conjugation {SX SY SZ : Type}
    (f g : Int -> Int)
    (hf_add : ∀ a b : Int, f (a + b) = f a + f b)
    (hg_add : ∀ a b : Int, g (a + b) = g a + g b)
    (tau_f : SX -> Int) (tau_g : SY -> Int)
    (fbar : SX -> SY) (gbar : SY -> SZ)
    (hX : SX -> Int) (hY : SY -> Int)
    (r : Int) (u : SX) :
    triAct g tau_g gbar (triAct f tau_f fbar (r, u)) =
      triAct (fun x => g (f x)) (fun s => g (tau_f s) + tau_g (fbar s)) (fun s => gbar (fbar s)) (r, u) ∧
    unipShear hY (triAct f tau_f fbar (unipShearInv hX (r, u))) =
      triAct f (fun s => tau_f s + f (hX s) - hY (fbar s)) fbar (r, u) := by
  constructor
  · simp only [triAct, hg_add]
    have h1 : g (f r) + g (tau_f u) + tau_g (fbar u) = g (f r) + (g (tau_f u) + tau_g (fbar u)) := by omega
    rw [h1]
  · simp only [triAct, unipShear, unipShearInv, hf_add]
    have h2 : f r + f (hX u) + tau_f u - hY (fbar u) = f r + (tau_f u + f (hX u) - hY (fbar u)) := by omega
    rw [h2]

/-- Theorem 2A(a)(3): Parallel-morphism torsor — if `f0, f1` share quotient map `fbar` and
    agree on every kernel residual `x - sX(piX x)`, then `(f1 - f0)(x) = (tau_{f1} - tau_{f0})(piX x)`
    independently of the target section `sY`. -/
theorem parallel_morphism_torsor {SX SY : Type}
    (piX : Int -> SX) (sX : SX -> Int) (sY : SY -> Int)
    (f0 f1 : Int -> Int) (fbar : SX -> SY)
    (hf0_add : ∀ a b : Int, f0 (a + b) = f0 a + f0 b)
    (hf1_add : ∀ a b : Int, f1 (a + b) = f1 a + f1 b)
    (hker : ∀ x : Int, f0 (x - sX (piX x)) = f1 (x - sX (piX x)))
    (x : Int) :
    let u := piX x
    let tau0 := fun s => f0 (sX s) - sY (fbar s)
    let tau1 := fun s => f1 (sX s) - sY (fbar s)
    f1 x - f0 x = tau1 u - tau0 u := by
  intro u tau0 tau1
  have hsplit : x = sX u + (x - sX u) := by omega
  have h0 : f0 x = f0 (sX u) + f0 (x - sX u) := by
    conv => lhs; rw [hsplit]
    exact hf0_add (sX u) (x - sX u)
  have h1 : f1 x = f1 (sX u) + f1 (x - sX u) := by
    conv => lhs; rw [hsplit]
    exact hf1_add (sX u) (x - sX u)
  have hk : f0 (x - sX u) = f1 (x - sX u) := hker x
  simp only [tau0, tau1]
  omega

/-- Mixed-fiber ambiguity boundary `B(f, H) = exists_f H ∩ exists_f (¬ H)`. -/
def ambBoundary {X Y : Type} (f : X -> Y) (H : X -> Prop) : Y -> Prop :=
  fun y => existsImg f H y ∧ existsImg f (fun x => ¬ H x) y

/-- Theorem 2A(c)(4) `(2.7a)`: Exact two-stage Composed Ambiguity Boundary law
    for surjective `p : X ->> Y`:
    `B(R o p, H) = exists_R(B(p, H)) ∪ (exists_R(forall_p H) ∩ exists_R(forall_p (¬ H)))`. -/
theorem composed_ambiguity_boundary {X Y Z : Type}
    (p : X -> Y) (R : Y -> Z) (H : X -> Prop)
    (hp : ∀ y : Y, ∃ x : X, p x = y) (z : Z) :
    ambBoundary (fun x => R (p x)) H z ↔
      existsImg R (ambBoundary p H) z ∨
      (existsImg R (forallImg p H) z ∧ existsImg R (forallImg p (fun x => ¬ H x)) z) := by
  constructor
  · rintro ⟨⟨x1, hx1, hH1⟩, ⟨x2, hx2, hnH2⟩⟩
    by_cases h1mix : existsImg p (fun x => ¬ H x) (p x1)
    · exact Or.inl ⟨p x1, hx1, ⟨⟨x1, rfl, hH1⟩, h1mix⟩⟩
    · by_cases h2mix : existsImg p H (p x2)
      · exact Or.inl ⟨p x2, hx2, ⟨h2mix, ⟨x2, rfl, hnH2⟩⟩⟩
      · refine Or.inr ⟨⟨p x1, hx1, ?_⟩, ⟨p x2, hx2, ?_⟩⟩
        · intro x hpx
          by_cases hx : H x
          · exact hx
          · exfalso; exact h1mix ⟨x, hpx, hx⟩
        · intro x hpx hx
          exact h2mix ⟨x, hpx, hx⟩
  · rintro (⟨y, hy, ⟨x1, hx1, hH1⟩, ⟨x2, hx2, hnH2⟩⟩ | ⟨⟨y1, hy1, hall1⟩, ⟨y2, hy2, hall2⟩⟩)
    · refine ⟨⟨x1, ?_, hH1⟩, ⟨x2, ?_, hnH2⟩⟩
      · dsimp only; rw [hx1, hy]
      · dsimp only; rw [hx2, hy]
    · rcases hp y1 with ⟨x1, hx1⟩
      rcases hp y2 with ⟨x2, hx2⟩
      refine ⟨⟨x1, ?_, hall1 x1 hx1⟩, ⟨x2, ?_, hall2 x2 hx2⟩⟩
      · dsimp only; rw [hx1, hy1]
      · dsimp only; rw [hx2, hy2]

/-- Theorem 2A(a): Arbitrary-arity modulation conjugation `E'_a = U ∘ E_a ∘ U⁻¹` on a conserved
    whole preserves idempotence (`E_a ∘ E_a = E_a`), pairwise disjointness (`E_a ∘ E_b = 0`),
    and exact similarity of operator actions, unifying directed triangular, symmetric two-way,
    and open-arity dynamic-base splittings with no fixed binary parent. -/
theorem modulation_conjugation_preserves_partition {X Omega : Type}
    (U Uinv : X -> X) (E : Omega -> X -> X) (zero : X)
    (hUUinv : ∀ x, U (Uinv x) = x)
    (hUinvU : ∀ x, Uinv (U x) = x)
    (hU0 : U zero = zero)
    (hidem : ∀ a x, E a (E a x) = E a x)
    (hdisj : ∀ a b, a ≠ b -> ∀ x, E a (E b x) = zero) :
    let E' := fun a x => U (E a (Uinv x))
    (∀ a x, E' a (E' a x) = E' a x) ∧
    (∀ a b, a ≠ b -> ∀ x, E' a (E' b x) = zero) ∧
    (∀ x, U (Uinv x) = x) := by
  intro E'
  refine ⟨?_, ?_, hUUinv⟩
  · intro a x
    simp only [E', hUinvU, hidem]
  · intro a b hab x
    simp only [E', hUinvU, hdisj a b hab, hU0]

/-- Theorems D3-0+(3)(d) & D3-M(1),(3): Sign-free unsigned channel conservation over `Nat`
    (zero negative numbers in the type): whenever `E + C_cross = D + C_same`,
    `E <= D <-> C_same <= C_cross` and `E < D <-> C_same < C_cross` identically
    (cancelling `D` with zero signed differences). -/
theorem unsigned_channel_conservation (E D C_same C_cross : Nat)
    (hcons : E + C_cross = D + C_same) :
    (E ≤ D ↔ C_same ≤ C_cross) ∧ (E < D ↔ C_same < C_cross) := by
  constructor <;> constructor <;> intro h <;> omega

/-- §2 Sign-Free Continuum & Theorem 2A(b)(1): Unsigned Grothendieck-pair bulk cancellation
    and order transitivity over `Nat` (zero negative numbers in the type): adding any shared
    nonnegative bulk `C` preserves both order and equality of unsigned channel pairs `(A, B)`,
    and channel order composes transitively without subtraction. -/
theorem grothendieck_unsigned_pair_cancellation
    (A1 B1 A2 B2 A3 B3 C : Nat) :
    (A1 + B2 ≤ A2 + B1 ↔ (A1 + C) + B2 ≤ (A2 + C) + B1) ∧
    (A1 + B2 = A2 + B1 ↔ (A1 + C) + B2 = (A2 + C) + B1) ∧
    (A1 + B2 ≤ A2 + B1 → A2 + B3 ≤ A3 + B2 → A1 + B3 ≤ A3 + B1) := by
  refine ⟨⟨by omega, by omega⟩, ⟨by omega, by omega⟩, by omega⟩

/-- Proposition 6A.1(2): Base-free affine offset rerouting and barycentric moment isolation
    over any commutative ring (proven over `Int`): with pinned syndrome `s_a = m - a * p`,
    (1) rerouting between any two offset anchors `a, b` cancels `m` identically
        (`s_a - s_b = (b - a) * p`);
    (2) any barycentric relation `c1 + c2 + c3 = 1` with `c1 * a1 + c2 * a2 + c3 * a3 = 0`
        isolates `m` independently of `p` (`c1 * s_{a1} + c2 * s_{a2} + c3 * s_{a3} = m`). -/
theorem minimal_packing_pin_rerouting
    (m p a b c1 c2 c3 a1 a2 a3 : Int)
    (hsum : c1 + c2 + c3 = 1)
    (hbary : c1 * a1 + c2 * a2 + c3 * a3 = 0) :
    (m - a * p) - (m - b * p) = (b - a) * p ∧
    c1 * (m - a1 * p) + c2 * (m - a2 * p) + c3 * (m - a3 * p) = m := by
  constructor
  · rw [Int.sub_mul]
    omega
  · rw [Int.mul_sub, Int.mul_sub, Int.mul_sub]
    have hm : c1 * m + c2 * m + c3 * m = (c1 + c2 + c3) * m := by
      rw [Int.add_mul, Int.add_mul]
    have hp : c1 * (a1 * p) + c2 * (a2 * p) + c3 * (a3 * p) =
        (c1 * a1 + c2 * a2 + c3 * a3) * p := by
      rw [← Int.mul_assoc, ← Int.mul_assoc, ← Int.mul_assoc, Int.add_mul, Int.add_mul]
    rw [hsum, Int.one_mul] at hm
    rw [hbary, Int.zero_mul] at hp
    omega

/-- Theorem 2A(a0)(1): Rectangular-square interoperation transport.
    For arbitrary maps `F : X -> Y`, `G : Y -> Z`, `S : X -> X'`, `T : Y -> Y'`,
    `U : Z -> Int`, `F' : X' -> Y'`, `G' : Y' -> Int` with defects
    `δ_F := T ∘ F - F' ∘ S` and `δ_G := U ∘ G - G' ∘ T`:
    (1) With ZERO additivity hypotheses on any map, the exact secant identity holds:
        `U (G (F x)) - G' (F' (S x)) = (U (G (F x)) - G' (T (F x))) + (G' (T (F x)) - G' (F' (S x)))`.
    (2) When `Y' = Int` and ONLY `G'` is additive (`G' (a - b) = G' a - G' b`), it collapses
        identically to `δ_{GF} x = δ_G (F x) + G' (δ_F x)`. -/
theorem rectangular_homotopy_leibniz {X Y Z X' : Type}
    (F : X -> Y) (G : Y -> Z) (S : X -> X') (T : Y -> Int) (U : Z -> Int)
    (F' : X' -> Int) (G' : Int -> Int)
    (hG' : ∀ a b : Int, G' (a - b) = G' a - G' b) (x : X) :
    (U (G (F x)) - G' (F' (S x)) =
      (U (G (F x)) - G' (T (F x))) + (G' (T (F x)) - G' (F' (S x)))) ∧
    (U (G (F x)) - G' (F' (S x)) =
      (U (G (F x)) - G' (T (F x))) + G' (T (F x) - F' (S x))) := by
  constructor
  · omega
  · rw [hG']
    omega

/-- Sign factor `(-1)^k` on integer grading degrees. -/
def gradSgn (k : Int) : Int := if k % 2 = 0 then 1 else -1

/-- Graded map differential `(δ_k F)(x) = dY (F x) - (-1)^k * F (dX x)`. -/
def gradedMapDiff (k : Int) (dX dY F : Int -> Int) : Int -> Int :=
  fun x => dY (F x) - gradSgn k * F (dX x)

private theorem gradSgn_succ (k : Int) : gradSgn (k + 1) = -gradSgn k := by
  unfold gradSgn
  by_cases h : k % 2 = 0
  · have h1 : (k + 1) % 2 ≠ 0 := by omega
    simp [h, h1]
  · have h1 : (k + 1) % 2 = 0 := by omega
    simp [h, h1]

private theorem gradSgn_add (l k : Int) : gradSgn (l + k) = gradSgn l * gradSgn k := by
  unfold gradSgn
  by_cases hl : l % 2 = 0 <;> by_cases hk : k % 2 = 0
  · have hlk : (l + k) % 2 = 0 := by omega
    simp [hl, hk, hlk]
  · have hlk : (l + k) % 2 ≠ 0 := by omega
    simp [hl, hk, hlk]
  · have hlk : (l + k) % 2 ≠ 0 := by omega
    simp [hl, hk, hlk]
  · have hlk : (l + k) % 2 = 0 := by omega
    simp [hl, hk, hlk]

/-- Theorem 2A(a0)(2): Graded cochain differential on maps (`δ^2 = 0` and graded Leibniz law).
    For additive differentials `dX, dY, dZ` with `d^2 = 0` and additive maps `F, G`:
    (1) `δ_{k+1} (δ_k F) = 0` (nilpotence across all integer degrees `k`);
    (2) `δ_{l+k} (G ∘ F) x = (δ_l G)(F x) + (-1)^l * G((δ_k F) x)`. -/
theorem graded_cochain_leibniz
    (dX dY dZ F G : Int -> Int)
    (hdX_sq : ∀ x, dX (dX x) = 0)
    (hdY_sq : ∀ y, dY (dY y) = 0)
    (hdY_sub : ∀ a b, dY (a - b) = dY a - dY b)
    (hdY_smul : ∀ c a, dY (c * a) = c * dY a)
    (hF0 : F 0 = 0)
    (hG_sub : ∀ a b, G (a - b) = G a - G b)
    (hG_smul : ∀ c a, G (c * a) = c * G a)
    (k l x : Int) :
    gradedMapDiff (k + 1) dX dY (gradedMapDiff k dX dY F) x = 0 ∧
    gradedMapDiff (l + k) dX dZ (fun u => G (F u)) x =
      gradedMapDiff l dY dZ G (F x) + gradSgn l * G (gradedMapDiff k dX dY F x) := by
  constructor
  · unfold gradedMapDiff
    rw [hdY_sub, hdY_sq, hdY_smul, hdX_sq, hF0, gradSgn_succ]
    rw [Int.mul_zero, Int.sub_zero, Int.neg_mul, Int.sub_neg]
    omega
  · unfold gradedMapDiff
    dsimp only
    rw [hG_sub, hG_smul, gradSgn_add]
    rw [Int.mul_sub, Int.mul_assoc]
    omega

/-- Theorem 2A(b)(3) & Theorem 8A(a): Multiplicative character convolution law on `V_4`.
    For any two functions `f, g : Bool -> Bool -> Int` with scaled `V_4` character projections
    `P_pp, P_pm, P_mp, P_mm` (`4 * P_χ`), pointwise multiplication convolves character channels:
    `4 * P_mm(fg) = P_pp(f)P_mm(g) + P_mm(f)P_pp(g) + P_pm(f)P_mp(g) + P_mp(f)P_pm(g)` and
    `4 * P_pp(fg) = P_pp(f)P_pp(g) + P_pm(f)P_pm(g) + P_mp(f)P_mp(g) + P_mm(f)P_mm(g)`. -/
theorem character_convolution_v4 (f00 f01 f10 f11 g00 g01 g10 g11 : Int) :
    let f_pp := f00 + f01 + f10 + f11
    let f_pm := f00 - f01 + f10 - f11
    let f_mp := f00 + f01 - f10 - f11
    let f_mm := f00 - f01 - f10 + f11
    let g_pp := g00 + g01 + g10 + g11
    let g_pm := g00 - g01 + g10 - g11
    let g_mp := g00 + g01 - g10 - g11
    let g_mm := g00 - g01 - g10 + g11
    let fg_pp := f00 * g00 + f01 * g01 + f10 * g10 + f11 * g11
    let fg_mm := f00 * g00 - f01 * g01 - f10 * g10 + f11 * g11
    4 * fg_mm = f_pp * g_mm + f_mm * g_pp + f_pm * g_mp + f_mp * g_pm ∧
    4 * fg_pp = f_pp * g_pp + f_pm * g_pm + f_mp * g_mp + f_mm * g_mm := by
  dsimp only
  constructor <;> (simp only [Int.add_mul, Int.sub_mul, Int.mul_add, Int.mul_sub]; omega)

/-- Theorem 2A(d)(2): Compositional Schur elimination on the space of quadratic forms.
    For a 3-variable symmetric form `Q(x, y, z) = a x^2 + 2 b x y + 2 c x z + d y^2 + 2 e y z + f z^2`,
    with `Δ = a * d - b^2` and `det3 = a * d * f + 2 * b * c * e - a * e^2 - d * c^2 - f * b^2`:
    eliminating `x` then `y` equals joint `(x, y)` elimination identically:
    `a * Δ * Q(x, y, z) = Δ * (a x + b y + c z)^2 + (Δ y + (a e - b c) z)^2 + a * det3 * z^2`. -/
theorem schur_form_composition_identity (a b c d e f x y z : Int) :
    let Q := a * x * x + 2 * b * x * y + 2 * c * x * z + d * y * y + 2 * e * y * z + f * z * z
    let Δ := a * d - b * b
    let S1 := Δ * y * y + 2 * (a * e - b * c) * y * z + (a * f - c * c) * z * z
    let det3 := a * d * f + 2 * b * c * e - a * e * e - d * c * c - f * b * b
    a * Q = (a * x + b * y + c * z) * (a * x + b * y + c * z) + S1 ∧
    Δ * S1 = (Δ * y + (a * e - b * c) * z) * (Δ * y + (a * e - b * c) * z) + a * det3 * z * z := by
  dsimp only
  constructor <;> grind

/-- Theorem 2A(1) — Set/relational root law (free of `dim`/`ker`/`coker` restrictions).
    For arbitrary types `α, β, γ` and arbitrary maps `f : α → β`, `g : β → γ`, and readings `π₁, π₂`:
    (1) joint fiber-pair relation intersects: `E_{(π₁,π₂)} = E_{π₁} ∩ E_{π₂}`;
    (2) composed fiber-pair pullback: `E_{g ∘ f} = (f × f)⁻¹(E_g)`;
    (3) unsigned disjoint omitted-target partition:
        `Z \ (g ∘ f)(X) = (Z \ g(Y)) ⊔ (g(Y) \ (g ∘ f)(X))`. -/
def relFiberPair {α β : Type} (h : α → β) (x x' : α) : Prop := h x = h x'

def inImg {α β : Type} (h : α → β) (y : β) : Prop := ∃ x : α, h x = y

theorem rel_composition_omission_partition
    {α β γ σ₁ σ₂ : Type}
    (π₁ : α → σ₁) (π₂ : α → σ₂) (f : α → β) (g : β → γ)
    (x x' : α) (z : γ) :
    (relFiberPair (fun u => (π₁ u, π₂ u)) x x' ↔ relFiberPair π₁ x x' ∧ relFiberPair π₂ x x') ∧
    (relFiberPair (fun u => g (f u)) x x' ↔ relFiberPair g (f x) (f x')) ∧
    (¬ inImg (fun u => g (f u)) z ↔
      (¬ inImg g z ∨ (inImg g z ∧ ¬ inImg (fun u => g (f u)) z))) ∧
    ¬ (¬ inImg g z ∧ (inImg g z ∧ ¬ inImg (fun u => g (f u)) z)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · simp [relFiberPair]
  · unfold relFiberPair
    exact Iff.rfl
  · constructor
    · intro hngf
      by_cases hg : inImg g z
      · exact Or.inr ⟨hg, hngf⟩
      · exact Or.inl hg
    · intro h
      rcases h with hng | ⟨_, hngf⟩
      · intro ⟨u, hu⟩
        exact hng ⟨f u, hu⟩
      · exact hngf
  · intro ⟨hng, hg, _⟩
    exact hng hg

end ResidualObstruction
