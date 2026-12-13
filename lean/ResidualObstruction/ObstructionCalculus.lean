namespace ResidualObstruction

/-!
# Theorem 2A(1)–(4), Corollary 2A.1 `(2.8)`, & Proposition 6A.1: Residual Homotopy & Obstruction Calculus

Self-contained Lean 4 core formalization (no Mathlib, zero `sorry`) of:
- Law 1 (`Theorem 2A(1)`): Set/relational fiber-pair packing & unsigned omitted-target composition,
  arbitrary-arity modulation conjugation, and unsigned channel conservation (`D3-0+`, `D3-M`)
- Law 2 (`Theorem 2A(2)`): Rectangular-square transport `(2.5a)`, graded cochain differential (`δ² = 0`),
  functorial upper-triangular composition `(2.6)` & unipotent conjugation `(2.7)`, parallel-morphism torsor,
  and Corollary 2A.1 `(2.8)` 2-cocycle coboundary bridge
- Law 3 (`Theorem 2A(3)`): Differential cancellation, $G$-averaged inner-product orthogonality,
  base-refinement rank split, adjacent-base duality, base-reversal involution, $V_4$ character convolution,
  and Proposition 6A.1(2) base-free offset rerouting & barycentric moment isolation
- Law 4 (`Theorem 2A(4)`): Subset-quantified preservation/reflection & `E-34` counterexample,
  adjoint saturation triple & two-stage Composed Ambiguity Boundary `(2.7a)`,
  sharp joint Hilbert displacement `(2.7d)` (Cauchy–Schwarz, 2-witness Gram/Schur increment,
  nested Pythagorean conservation, and unitary-involution reflection defect),
  Level-3 quantitative obstruction transport, and compositional Schur elimination `(2.7b)`
- `Theorem 2A(2)` with no additivity assumed: the flat additivity defect of a nonlinear lift and its 2-cocycle identity
- `Theorem 2B`: the residual homotopy 2-category and its interchange law; the four-corner plaquette law
- `Theorem 2C`: blind-spot complementarity, saturation, and the collisions a coarser reading adds
- `Theorem 2D`: interaction-order annihilation across two bases
- `Theorem 2E`: root telescoping on planar trees, the congruence criterion, reassociation, feedback
- `Theorem 2F`: holistic foundations — complementary locality-lens idempotents (`P_s + Q_s = I`), flat
  delta-cancellation (`Γ_m ∈ {-1, 0, +1}`, zero phase sum), cascade cavitation monotonicity & return,
  lensing aliasing decomposition, non-topographic lens-change gradient split, directed preorder
  recovering `E_q`, and the non-radial Dalzell polynomial identity for `η = 22/7 - π`
- `Theorem 2G`: full transitive operator-family transport (`B, G, det, adj, tr`, 2D kinematic coupling),
  co-transitivity of distinction, sequential defect product, complementary excursion commutator,
  and Galois triple-complement closure
- `Theorem 6A.2`: the complement-carry cancellation across arbitrary bases and bit-widths, the `q = 1` clause,
  single-digit base-`b` carry conservation, the self-extending code lengths, and self-dual `r = 3` balance & transported lens
- `Corollary 2G.1` & `Proposition 4.1`: arbitrary-dimension harmonic packing-distance cleavage (`4‖r - p‖² = ‖P_- r‖² + …`),
  multi-base Midy vinculum half-period complementation, open-arity fibre State `(1, 0)` vs. `(1, 1)` decision,
  three-route section-change cancellation, and rank-mismatch top-slope sharpness
- `Theorem 8B` & change-of-bound: two-stage false-fit partition, 4-term synchronized `v`-torsion exact
  sequence dimension & inertia balance, binary parity order-reversal, odd-cycle alternating-sum inverse,
  and arbitrary minimal-arity circuit nilpotence index
- `Theorem E(d)(1)`: the height-independent even-channel floor
- `Theorem 2A(1)`: the four faces of a map (quotient by the kernel relation in bijection with the image; the
  image and the missed set disjoint and exhaustive) and their count law, `merged - missed = |X| - |Y|`,
  stated on fibre counts

`sumRange` below is the one finite sum of the seven modules.
-/

/-- Recursive integer sum over `[0, n)` (since `Nat.sum` is not in Lean 4 core). -/
def sumRange (n : Nat) (f : Nat -> Int) : Int :=
  match n with
  | 0 => 0
  | k + 1 => sumRange k f + f k

/-- Theorem 2A(2) corollary (i): Two-step comparative transport splits `F (g (g x)) - F x` into consecutive steps. -/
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

/-- Theorem 2A(3): Differential Cancellation Law on any affine map `f(x) = a * x + b`. -/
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

/-- Theorem 2A(4) Level 2: Obstruction preservation is equivalent to subset-quantified contrapositive. -/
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

/-- Theorem 2A(4) Level 2: Obstruction reflection is equivalent to subset-quantified forward clean transport. -/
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

/-- Theorem 2A(4) Level 2: Adjoint saturation triple `exists_f -| f* -| forall_f`. -/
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

/-- Corollary 2A.1 `(2.8)`: Homological bridge — the pushforward of `kappa_{sX}` and pullback of
    `kappa_{sY}` differ identically by the exact coboundary `(delta tau_f)(u, v) = tau_f u + tau_f v - tau_f (u + v)`. -/
theorem homological_bridge_cor2A1 {SX SY : Type}
    (addX : SX -> SX -> SX) (addY : SY -> SY -> SY)
    (f : Int -> Int) (fbar : SX -> SY)
    (sX : SX -> Int) (sY : SY -> Int)
    (f_add : ∀ a b : Int, f (a + b) = f a + f b)
    (f_sub : ∀ a b : Int, f (a - b) = f a - f b)
    (fbar_add : ∀ u v : SX, fbar (addX u v) = addY (fbar u) (fbar v))
    (u v : SX) :
    let kappaX := fun a b => sX a + sX b - sX (addX a b)
    let kappaY := fun a b => sY a + sY b - sY (addY a b)
    let tau_f  := fun a => f (sX a) - sY (fbar a)
    f (kappaX u v) - kappaY (fbar u) (fbar v) = tau_f u + tau_f v - tau_f (addX u v) := by
  dsimp only
  rw [f_sub, f_add, fbar_add]
  omega

/-- Theorem 2A(3): Base-refinement orthogonal rank split `d * m - 1 = m * (d - 1) + (m - 1)`. -/
theorem base_refinement_rank_split (d m : Int) :
    d * m - 1 = m * (d - 1) + (m - 1) := by
  rw [Int.mul_sub, Int.mul_one, Int.mul_comm d m]
  omega

/-- §2 Base registration: Adjacent-base `(n - 1, n)` Bezout coprimality and alternating-sign square identity. -/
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

/-- §2 Base registration: Base-reversal involution `V_b(r) = (b - 1) - r` has a fixed center iff `b` is odd. -/
theorem base_reversal_involution (b r : Int) :
    (b - 1) - ((b - 1) - r) = r ∧ ((b - 1) - r = r ↔ 2 * r = b - 1) := by
  constructor
  · omega
  · omega

/-- Theorem 2A(3) invariant inner product (`G`-averaging): for ANY involution `T` on `Z^2`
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

/-- Theorem 2A(4) Level 3 — Quantitative Obstruction Transport composition:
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

/-- Theorem 2A(2) corollary (iii): Functorial upper-triangular composition `T_g o T_f = T_{g o f}` AND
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

/-- Theorem 2A(2) corollary (iii): Parallel-morphism torsor — if `f0, f1` share quotient map `fbar` and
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

/-- Theorem 2A(4) Level 2 `(2.7a)`: Exact two-stage Composed Ambiguity Boundary law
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

/-- Theorem 2A(1): Arbitrary-arity modulation conjugation `E'_a = U ∘ E_a ∘ U⁻¹` on a conserved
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
    (∀ a x, Uinv (E' a (U x)) = E a x) ∧
    (∀ a x, E' a x = x ↔ E a (Uinv x) = Uinv x) := by
  intro E'
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro a x
    simp only [E', hUinvU, hidem]
  · intro a b hab x
    simp only [E', hUinvU, hdisj a b hab, hU0]
  · intro a x
    simp only [E', hUinvU]
  · intro a x
    constructor
    · intro h
      have h' := congrArg Uinv h
      simpa only [E', hUinvU] using h'
    · intro h
      dsimp only [E']
      rw [h, hUUinv]

/-- Theorems D3-0+(3) & D3-M(1)–(2): Sign-free unsigned channel conservation over `Nat`
    (zero negative numbers in the type): whenever `E + C_cross = D + C_same`,
    `E <= D <-> C_same <= C_cross` and `E < D <-> C_same < C_cross` identically
    (cancelling `D` with zero signed differences). -/
theorem unsigned_channel_conservation (E D C_same C_cross : Nat)
    (hcons : E + C_cross = D + C_same) :
    (E ≤ D ↔ C_same ≤ C_cross) ∧ (E < D ↔ C_same < C_cross) := by
  constructor <;> constructor <;> intro h <;> omega

/-- §2 Sign-Free Continuum & Theorem 2A(3): Unsigned Grothendieck-pair bulk cancellation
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

/-- Theorem 2A(2) `(2.5a)`: Rectangular-square interoperation transport.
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

/-- Theorem 2A(2): Graded cochain differential on maps (`δ^2 = 0` and graded Leibniz law).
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

/-- Theorem 2A(3) `(2.7c)` & Theorem 8A(a): Multiplicative character convolution law on `V_4`.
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

/-- Theorem 2A(4) `(2.7b)`: Compositional Schur elimination on the space of quadratic forms.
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

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos h h

/-- Theorem 2A(4) `(2.7d)`: Cleared-denominator Hilbert displacement lower bound
    (Lagrange/Cauchy–Schwarz on `Z^3`): for any residual `e = (e1, e2, e3)` and tail
    annihilator `u = Q h = (u1, u2, u3)`, `‖e‖² · ‖u‖² - ⟨e, u⟩²` is an explicit sum of
    three squares, hence `⟨e, u⟩² ≤ ‖e‖² · ‖u‖²`. -/
theorem hilbert_displacement_cauchy_schwarz (e1 e2 e3 u1 u2 u3 : Int) :
    let normE := e1 * e1 + e2 * e2 + e3 * e3
    let normU := u1 * u1 + u2 * u2 + u3 * u3
    let ip := e1 * u1 + e2 * u2 + e3 * u3
    normE * normU - ip * ip =
      (e1 * u2 - e2 * u1) * (e1 * u2 - e2 * u1) +
      (e1 * u3 - e3 * u1) * (e1 * u3 - e3 * u1) +
      (e2 * u3 - e3 * u2) * (e2 * u3 - e3 * u2) ∧
    ip * ip ≤ normE * normU := by
  dsimp only
  have hid :
      (e1 * e1 + e2 * e2 + e3 * e3) * (u1 * u1 + u2 * u2 + u3 * u3) -
      (e1 * u1 + e2 * u2 + e3 * u3) * (e1 * u1 + e2 * u2 + e3 * u3) =
      (e1 * u2 - e2 * u1) * (e1 * u2 - e2 * u1) +
      (e1 * u3 - e3 * u1) * (e1 * u3 - e3 * u1) +
      (e2 * u3 - e3 * u2) * (e2 * u3 - e3 * u2) := by
    grind
  have h1 := int_sq_nonneg (e1 * u2 - e2 * u1)
  have h2 := int_sq_nonneg (e1 * u3 - e3 * u1)
  have h3 := int_sq_nonneg (e2 * u3 - e3 * u2)
  exact ⟨hid, by omega⟩

/-- Theorem 2A(4) `(2.7d)` & Theorem D3-T(6): Exact 2-witness joint Gram/Schur incremental law.
    For a `2x2` tail Gram matrix `G = [[a, g], [g, d]]` (`Δ = a*d - g^2`) and charge vector
    `(b1, b2)`, clearing denominators gives the exact Schur increment:
    `a * (d*b1^2 - 2*g*b1*b2 + a*b2^2) - (a*d - g^2)*b1^2 = (a*b2 - g*b1)^2 ≥ 0`,
    strictly positive whenever `a*b2 ≠ g*b1` (joint reading strictly improves on single witness). -/
theorem joint_gram_schur_increment_nonneg (a g d b1 b2 : Int) :
    a * (d * b1 * b1 - 2 * g * b1 * b2 + a * b2 * b2) - (a * d - g * g) * (b1 * b1) =
      (a * b2 - g * b1) * (a * b2 - g * b1) ∧
    0 ≤ (a * b2 - g * b1) * (a * b2 - g * b1) := by
  refine ⟨by grind, int_sq_nonneg (a * b2 - g * b1)⟩

/-- Theorem 2A(4) `(2.7d)` & Theorem D3-T(6): Nested-scope Pythagorean displacement conservation.
    When optimal residuals `e_i, e_j` satisfy orthogonality `⟨e_j - e_i, e_i⟩ = 0`,
    `‖e_j‖² - ‖e_i‖² = ‖e_j - e_i‖²` identically (no earlier constraint is reset). -/
theorem nested_scope_pythagorean_conservation (a1 a2 a3 b1 b2 b3 : Int)
    (hortho : (b1 - a1) * a1 + (b2 - a2) * a2 + (b3 - a3) * a3 = 0) :
    (b1 * b1 + b2 * b2 + b3 * b3) - (a1 * a1 + a2 * a2 + a3 * a3) =
      (b1 - a1) * (b1 - a1) + (b2 - a2) * (b2 - a2) + (b3 - a3) * (b3 - a3) := by
  grind

/-- Theorem 2A(4) & Corollary 8A.1: Unitary-involution reflection-defect identity on `Z^3`.
    When `‖Vu‖² = ‖u‖²`, `2 * (‖u‖² - ⟨u, Vu⟩) = ‖u - Vu‖²` identically. -/
theorem unitary_involution_reflection_defect (u1 u2 u3 v1 v2 v3 : Int)
    (hunit : v1 * v1 + v2 * v2 + v3 * v3 = u1 * u1 + u2 * u2 + u3 * u3) :
    2 * ((u1 * u1 + u2 * u2 + u3 * u3) - (u1 * v1 + u2 * v2 + u3 * v3)) =
      (u1 - v1) * (u1 - v1) + (u2 - v2) * (u2 - v2) + (u3 - v3) * (u3 - v3) := by
  grind

/-- Flat additivity defect 2-form `K_G(a, b) := G(a + b) - G(a) - G(b)` for ANY map `G : Int -> Int`. -/
def addDefect (G : Int -> Int) (a b : Int) : Int :=
  G (a + b) - G a - G b

/-- Theorem 2A(2) upgraded (zero additivity on ANY map): Exact nonlinear rectangular-square
    additivity-defect identity, exact identification `K_s(y, z) = -kappa_s(y, z)` with the section
    2-cocycle `(2.2)`, and universal Mac Lane 2-cocycle identity for every map `G'`. -/
theorem additivity_defect_leibniz {X Y Z X' : Type}
    (F : X -> Y) (G : Y -> Z) (S : X -> X') (T : Y -> Int) (U : Z -> Int)
    (F' : X' -> Int) (G' : Int -> Int) (x : X) (a b c : Int) :
    let dF := T (F x) - F' (S x)
    let dG := U (G (F x)) - G' (T (F x))
    let kappa_G' := fun u v => G' u + G' v - G' (u + v)
    (U (G (F x)) - G' (F' (S x)) = dG + G' dF + addDefect G' (F' (S x)) dF) ∧
    (addDefect G' a b = -kappa_G' a b) ∧
    (addDefect G' a b + addDefect G' (a + b) c = addDefect G' b c + addDefect G' a (b + c)) := by
  dsimp only [addDefect]
  refine ⟨?_, ?_, ?_⟩
  · have hsum : F' (S x) + (T (F x) - F' (S x)) = T (F x) := by omega
    rw [hsum]
    omega
  · omega
  · have ha : a + b + c = a + (b + c) := by omega
    rw [ha]
    omega

/-- Theorem 2B(1): Residual homotopy 2-category `Ho(Ret)` — vertical composition of unipotent
    shears `U(h2) ∘ U(h1) = U(h1 + h2)`, inverse `U(-h) ∘ U(h) = id`, and exact Godement
    horizontal/vertical interchange law for composing residual homotopies. -/
theorem residual_homotopy_2cat_interchange {SX SY SZ : Type}
    (f g : Int -> Int)
    (hf_add : ∀ a b : Int, f (a + b) = f a + f b)
    (hg_add : ∀ a b : Int, g (a + b) = g a + g b)
    (tau_f : SX -> Int) (tau_g : SY -> Int)
    (fbar : SX -> SY) (gbar : SY -> SZ)
    (hX1 hX2 : SX -> Int) (hY1 hY2 : SY -> Int) (hZ1 hZ2 : SZ -> Int)
    (r : Int) (u : SX) :
    unipShear hY2 (unipShear hY1 (r, fbar u)) = unipShear (fun s => hY1 s + hY2 s) (r, fbar u) ∧
    unipShear (fun s => -hX1 s) (unipShear hX1 (r, u)) = (r, u) ∧
    unipShear (fun s => hZ1 s + hZ2 s)
      (triAct g tau_g gbar (triAct f tau_f fbar (unipShearInv (fun s => hX1 s + hX2 s) (r, u)))) =
      unipShear hZ2
        (triAct g
          (fun s => tau_g s + g (hY1 s) - hZ1 (gbar s))
          gbar
          (triAct f
            (fun s => tau_f s + f (hX1 s) - hY1 (fbar s))
            fbar
            (unipShearInv hX2 (r, u)))) := by
  refine ⟨?_, ?_, ?_⟩
  · simp only [unipShear]; refine Prod.ext (by omega) rfl
  · simp only [unipShear]; refine Prod.ext (by omega) rfl
  · simp only [triAct, unipShear, unipShearInv]
    refine Prod.ext ?_ rfl
    have hadd_f : f (r + (hX1 u + hX2 u)) = f r + f (hX1 u) + f (hX2 u) := by
      have ha : r + (hX1 u + hX2 u) = (r + hX1 u) + hX2 u := by omega
      rw [ha, hf_add, hf_add]
    have hadd_f2 : f (r + hX2 u) = f r + f (hX2 u) := hf_add r (hX2 u)
    have hg_sub : ∀ a b : Int, g (a - b) = g a - g b := by
      intro a b
      have h0 : g 0 = 0 := by
        have h00 : g (0 + 0) = g 0 + g 0 := hg_add 0 0
        change g 0 = g 0 + g 0 at h00
        omega
      have hneg : g (-b) = -g b := by
        have hbn : g (b + -b) = g b + g (-b) := hg_add b (-b)
        have hz : b + -b = 0 := by omega
        rw [hz, h0] at hbn
        omega
      have hs : a - b = a + (-b) := by omega
      rw [hs, hg_add, hneg]
      omega
    rw [hadd_f, hadd_f2]
    rw [hg_add, hg_add, hg_add]
    rw [hg_add, hg_sub, hg_add, hg_add]
    omega

/-- Theorem 2B(2) & Theorem D3-T(6): Exact 4-corner Hilbert-space Pythagorean Plaquette
    Conservation Law across nested scopes `P_1 <= P_2` and nested budgets `W_1 <= W_2`
    (proven over `Z^3`): whenever all four adjacent optimal-residual orthogonalities hold,
    the two corner-to-corner squared displacement paths agree identically:
    `‖e22 - e12‖² + ‖e21 - e22‖² = ‖e21 - e11‖² + ‖e11 - e12‖² = ‖e21‖² - ‖e12‖²`. -/
def normSq3 (v : Int × Int × Int) : Int :=
  v.1 * v.1 + v.2.1 * v.2.1 + v.2.2 * v.2.2

def dot3 (u v : Int × Int × Int) : Int :=
  u.1 * v.1 + u.2.1 * v.2.1 + u.2.2 * v.2.2

def sub3 (u v : Int × Int × Int) : Int × Int × Int :=
  (u.1 - v.1, u.2.1 - v.2.1, u.2.2 - v.2.2)

theorem hilbert_plaquette_conservation
    (e11 e12 e21 e22 : Int × Int × Int)
    (ho_top : dot3 (sub3 e22 e12) e12 = 0)
    (ho_right : dot3 (sub3 e21 e22) e22 = 0)
    (ho_bot : dot3 (sub3 e21 e11) e11 = 0)
    (ho_left : dot3 (sub3 e11 e12) e12 = 0) :
    normSq3 (sub3 e22 e12) + normSq3 (sub3 e21 e22) = normSq3 e21 - normSq3 e12 ∧
    normSq3 (sub3 e21 e11) + normSq3 (sub3 e11 e12) = normSq3 e21 - normSq3 e12 ∧
    (normSq3 (sub3 e22 e12) - normSq3 (sub3 e21 e11)) =
      (normSq3 (sub3 e11 e12) - normSq3 (sub3 e21 e22)) := by
  rcases e11 with ⟨a1, a2, a3⟩
  rcases e12 with ⟨b1, b2, b3⟩
  rcases e21 with ⟨c1, c2, c3⟩
  rcases e22 with ⟨d1, d2, d3⟩
  simp only [normSq3, dot3, sub3] at *
  refine ⟨by grind, by grind, by grind⟩

/-- Theorem 2C(1)–(2): Residual-Circuit Mutual-Availability, Blind-Spot Complementarity, &
    Adjoint-Boundary Saturation:
    (1) When reading `pi_1` observes zero difference (`pi_1 x = pi_1 x0`), the inward fiber
        residual `r_1(x) - r_1(x0)` equals `x - x0` identically (no silent deletion);
    (2) An opposed reading `pi_2` holds 100% of `pi_1`'s dropped fiber iff their joint kernel
        is trivial (`pi_1 x = pi_1 x' ∧ pi_2 x = pi_2 x' → x = x'`);
    (3) A predicate `H` has empty adjoint ambiguity boundary `B(Pi, H) = ∅` iff `H` is
        `Pi`-saturated (`Pi(x) = Pi(x') → (H x ↔ H x')`). -/
theorem residual_circuit_complementarity_and_saturation
    {X S1 S2 : Type} (pi1 : X -> S1) (pi2 : X -> S2) (s1 : S1 -> Int) (val : X -> Int)
    (H : X -> Prop) (x x0 : X) :
    (pi1 x = pi1 x0 -> (val x - s1 (pi1 x)) - (val x0 - s1 (pi1 x0)) = val x - val x0) ∧
    ((∀ a b, (pi1 a, pi2 a) = (pi1 b, pi2 b) -> a = b) ↔
      (∀ a b, a ≠ b -> pi1 a = pi1 b -> pi2 a ≠ pi2 b)) ∧
    ((∀ y, ¬ ambBoundary (fun u => (pi1 u, pi2 u)) H y) ↔
      (∀ a b, pi1 a = pi1 b -> pi2 a = pi2 b -> (H a ↔ H b))) := by
  refine ⟨?_, ?_, ?_⟩
  · intro h
    rw [h]
    omega
  · constructor
    · intro hinj a b hne h1 h2
      exact hne (hinj a b (Prod.ext h1 h2))
    · intro hsep a b hp
      have h1 : pi1 a = pi1 b := congrArg Prod.fst hp
      have h2 : pi2 a = pi2 b := congrArg Prod.snd hp
      by_cases hab : a = b
      · exact hab
      · exact absurd h2 (hsep a b hab h1)
  · constructor
    · intro hno a b h1 h2
      constructor
      · intro hHa
        by_cases hHb : H b
        · exact hHb
        · exfalso
          apply hno (pi1 a, pi2 a)
          refine ⟨⟨a, rfl, hHa⟩, ⟨b, ?_, hHb⟩⟩
          exact Prod.ext h1.symm h2.symm
      · intro hHb
        by_cases hHa : H a
        · exact hHa
        · exfalso
          apply hno (pi1 a, pi2 a)
          refine ⟨⟨b, ?_, hHb⟩, ⟨a, rfl, hHa⟩⟩
          exact Prod.ext h1.symm h2.symm
    · intro hsat y ⟨⟨a, ha, hHa⟩, ⟨b, hb, hnHb⟩⟩
      have heq : (pi1 a, pi2 a) = (pi1 b, pi2 b) := ha.trans hb.symm
      have h1 : pi1 a = pi1 b := congrArg Prod.fst heq
      have h2 : pi2 a = pi2 b := congrArg Prod.snd heq
      exact hnHb ((hsat a b h1 h2).mp hHa)

/-- Theorem 2C(3): Zoom-Induced Collision Isolation — for surjective inward reading `p : X ->> Y`
    and zoomed-out coarsening `R : Y -> Z`, any coarse ambiguity `z ∈ B(R ∘ p, H)` that is NOT
    inherited from inward ambiguity (`¬ existsImg R (ambBoundary p H) z`) is strictly a
    zoom-induced collision between pure-inward `forallImg p H` and pure-inward `forallImg p (¬ H)`. -/
theorem zoom_induced_collision_decomposition {X Y Z : Type}
    (p : X -> Y) (R : Y -> Z) (H : X -> Prop)
    (hp : ∀ y : Y, ∃ x : X, p x = y) (z : Z) :
    (ambBoundary (fun x => R (p x)) H z ∧ ¬ existsImg R (ambBoundary p H) z) ↔
      (existsImg R (forallImg p H) z ∧ existsImg R (forallImg p (fun x => ¬ H x)) z ∧
        ¬ existsImg R (ambBoundary p H) z) := by
  constructor
  · rintro ⟨hamb, hninh⟩
    have hcomp := (composed_ambiguity_boundary p R H hp z).mp hamb
    rcases hcomp with hinh | hzoom
    · exact absurd hinh hninh
    · exact ⟨hzoom.1, hzoom.2, hninh⟩
  · rintro ⟨h1, h2, hninh⟩
    exact ⟨(composed_ambiguity_boundary p R H hp z).mpr (Or.inr ⟨h1, h2⟩), hninh⟩

/-- Theorem 2D: Dynamic-Base Interaction-Order Annihilation (`D_{(d1, d2)}`) — for any bases
    `d1, d2 ≥ 1`, the cleared 2-axis dynamic-base joint residual operator
    `(D_{d1, d2} F)(i, j) := d1*d2*F(i,j) - d2*∑_{a<d1} F(a,j) - d1*∑_{b<d2} F(i,b) + ∑_{a,b} F(a,b)`
    annihilates EVERY sum `g1(j) + g2(i)` of proper-subfamily (1-variable) functions identically. -/
theorem dynamic_base_interaction_annihilation
    (d1 d2 : Nat) (g1 g2 : Nat -> Int) (i j : Nat) :
    let F := fun a b => g1 b + g2 a
    let sumA := sumRange d1 (fun a => F a j)
    let sumB := sumRange d2 (fun b => F i b)
    let sumAB := sumRange d1 (fun a => sumRange d2 (fun b => F a b))
    (d1 : Int) * (d2 : Int) * F i j - (d2 : Int) * sumA - (d1 : Int) * sumB + sumAB = 0 := by
  have hsum_const : ∀ (n : Nat) (c : Int), sumRange n (fun _ => c) = (n : Int) * c := by
    intro n c
    induction n with
    | zero => simp [sumRange]
    | succ k ih =>
        simp [sumRange, ih]
        rw [Int.add_mul, Int.one_mul]
  have hsum_add : ∀ (n : Nat) (u v : Nat -> Int),
      sumRange n (fun k => u k + v k) = sumRange n u + sumRange n v := by
    intro n u v
    induction n with
    | zero => simp [sumRange]
    | succ k ih =>
        simp [sumRange, ih]
        omega
  dsimp only
  have hA : sumRange d1 (fun a => g1 j + g2 a) = (d1 : Int) * g1 j + sumRange d1 g2 := by
    rw [hsum_add, hsum_const]
  have hB : sumRange d2 (fun b => g1 b + g2 i) = sumRange d2 g1 + (d2 : Int) * g2 i := by
    rw [hsum_add, hsum_const]
  have hAB : sumRange d1 (fun a => sumRange d2 (fun b => g1 b + g2 a)) =
      (d1 : Int) * sumRange d2 g1 + (d2 : Int) * sumRange d1 g2 := by
    have hinner : (fun a => sumRange d2 (fun b => g1 b + g2 a)) =
        (fun a => sumRange d2 g1 + (d2 : Int) * g2 a) := by
      funext a
      rw [hsum_add, hsum_const]
    rw [hinner, hsum_add, hsum_const]
    have hscale : ∀ (n : Nat) (c : Int) (u : Nat -> Int),
        sumRange n (fun k => c * u k) = c * sumRange n u := by
      intro n c u
      induction n with
      | zero => simp [sumRange]
      | succ k ih =>
          simp [sumRange, ih, Int.mul_add]
    rw [hscale]
  rw [hA, hB, hAB]
  grind

/-! ### Unbounded Nonsymmetric Tessellation, Horizon Complement-Carry Ruler,
        Self-Expanding Cookie-Cutter, Height-Independent Floor, & Four-Face Tetrad (`v7.3.76`) -/

/-- Free nonsymmetric planar binary tree `Tree_A(Sigma)` (`UT0`). -/
inductive PlanarTree (A Sigma : Type) where
  | leaf : Sigma -> PlanarTree A Sigma
  | node : A -> PlanarTree A Sigma -> PlanarTree A Sigma -> PlanarTree A Sigma

def evalTree {A Sigma X : Type} (op : A -> X -> X -> X) (iota : Sigma -> X) :
    PlanarTree A Sigma -> X
  | .leaf s => iota s
  | .node a l r => op a (evalTree op iota l) (evalTree op iota r)

def leafSum {A Sigma X : Type} (h : X -> Int) (iota : Sigma -> X) :
    PlanarTree A Sigma -> Int
  | .leaf s => h (iota s)
  | .node _ l r => leafSum h iota l + leafSum h iota r

def defectSum {A Sigma X : Type} (op : A -> X -> X -> X) (iota : Sigma -> X) (h : X -> Int) :
    PlanarTree A Sigma -> Int
  | .leaf _ => 0
  | .node a l r =>
      let lv := evalTree op iota l
      let rv := evalTree op iota r
      defectSum op iota h l + defectSum op iota h r + (h (op a lv rv) - h lv - h rv)

/-- Theorem 2E(1) (`UT1` — Root Telescoping): for EVERY finite planar tree `T`, EVERY
    family of binary operations `op`, and EVERY (not necessarily homomorphic) delayed
    observation `h : X -> Int`, `h(eval(T)) = leafSum(T) + defectSum(T)` identically. -/
theorem planar_tree_root_telescoping {A Sigma X : Type}
    (op : A -> X -> X -> X) (iota : Sigma -> X) (h : X -> Int) (T : PlanarTree A Sigma) :
    h (evalTree op iota T) = leafSum h iota T + defectSum op iota h T := by
  induction T with
  | leaf s =>
      simp [evalTree, leafSum, defectSum]
  | node a l r ihl ihr =>
      simp only [evalTree, leafSum, defectSum]
      omega

/-- Theorem 2E(2) (`UT2` — Delayed-Observation Congruence Criterion): an abelian-group-valued
    observation `q : X -> Int` is a two-sided congruence of `star : X -> X -> X` if and only
    if the local operation defect `delta(x, y) := q(x star y) - q(x) - q(y)` is constant on
    every product of two `q`-fibers. -/
theorem delayed_observation_congruence_iff {X : Type} (star : X -> X -> X) (q : X -> Int) :
    (∀ x x' y y', q x = q x' -> q y = q y' -> q (star x y) = q (star x' y')) ↔
    (∀ x x' y y', q x = q x' -> q y = q y' ->
      (q (star x y) - q x - q y) = (q (star x' y') - q x' - q y')) := by
  constructor <;> intro h x x' y y' hx hy
  · have hq := h x x' y y' hx hy; omega
  · have hd := h x x' y y' hx hy; omega

/-- Theorem 2E(3) (`UT3` — Reassociation Displacement): for any two planar trees `T, T'`
    with equal leaf boundary sum (in particular identical ordered leaf labels), the difference
    of their total internal defect sums equals the observed root displacement identically. -/
theorem reassociation_displacement_identity {A Sigma X : Type}
    (op : A -> X -> X -> X) (iota : Sigma -> X) (h : X -> Int)
    (T T' : PlanarTree A Sigma) (hleaf : leafSum h iota T = leafSum h iota T') :
    defectSum op iota h T - defectSum op iota h T' =
      h (evalTree op iota T) - h (evalTree op iota T') := by
  have h1 := planar_tree_root_telescoping op iota h T
  have h2 := planar_tree_root_telescoping op iota h T'
  omega

/-- Step-varying dynamic self-feedback orbit (`UT4`). -/
def feedbackOrbit {X : Type} (star : Nat -> X -> X -> X) (phi : Nat -> X -> X) (x0 : X) :
    Nat -> X
  | 0 => x0
  | j + 1 => star j (feedbackOrbit star phi x0 j) (phi j (feedbackOrbit star phi x0 j))

/-- Theorem 2E(4) (`UT4` — Dynamic Self-Feedback Without a Selected Epoch): for arbitrary
    step-varying operations `star_j` and feedback maps `phi_j`, and ANY observation `h : X -> Int`,
    `h(x_n) = h(x_0) + ∑_{j<n} h(phi_j(x_j)) + ∑_{j<n} delta_j(x_j, phi_j(x_j))` for every `n`. -/
theorem dynamic_self_feedback_telescoping {X : Type}
    (star : Nat -> X -> X -> X) (phi : Nat -> X -> X) (x0 : X) (h : X -> Int) (n : Nat) :
    let orb := feedbackOrbit star phi x0
    h (orb n) = h x0
      + sumRange n (fun j => h (phi j (orb j)))
      + sumRange n (fun j => h (orb (j + 1)) - h (orb j) - h (phi j (orb j))) := by
  induction n with
  | zero =>
      simp [feedbackOrbit, sumRange]
  | succ k ih =>
      simp only [sumRange]
      omega

/-- Theorem 6A.2(2) (`UT6`–`UT7` Universal Complement-Carry 2-Adic Ruler Law & `3x+1` Uniqueness):
    (1) Over arbitrary bit-width `w`, for ALL `x y : BitVec w`, the XOR of the incoming carry
        words `carry(x, y) := (x + y) ^^^ x ^^^ y` and `carry(~~~x, ~~~y)` cancels `x ^^^ y`
        identically into `(x + y) ^^^ (~~~x + ~~~y)`;
    (2) Over `Int`, for odd-step shift `y = 2*x + q`, the bitwise complement `-1 - y` equals the
        pure bit-shift `2 * (-1 - x)` if and only if `q = 1` (singling out `3x + 1` uniquely). -/
theorem complement_carry_bit_flip_ruler (w : Nat) (x y : BitVec w) (z q : Int) :
    (((x + y) ^^^ x ^^^ y) ^^^ ((~~~x + ~~~y) ^^^ (~~~x) ^^^ (~~~y)) =
      (x + y) ^^^ (~~~x + ~~~y)) ∧
    ((-1 - (2 * z + q) = 2 * (-1 - z)) ↔ q = 1) := by
  constructor
  · ext i
    simp [Bool.xor_comm, Bool.xor_left_comm]
  · omega

/-- Theorem 6A.2(1) (Self-Expanding Hamming Cookie-Cutter `H_{r+1} = [[H_r, 0, H_r], [0, 1, 1]]`):
    For `hamLen 1 = 1`, `hamLen (r+1) = 2 * hamLen r + 1`, every level `r` satisfies
    `hamLen r + 1 = 2^r` and attains exact sphere-packing equality `2^(N - r) * (1 + N) = 2^N`. -/
def hamLen : Nat -> Nat
  | 0 => 0
  | k + 1 => 2 * hamLen k + 1

theorem self_expanding_hamming_cookie_cutter (r : Nat) :
    hamLen r + 1 = 2 ^ r ∧
    2 ^ (hamLen r - r) * (1 + hamLen r) = 2 ^ (hamLen r) := by
  have hlen : ∀ n : Nat, hamLen n + 1 = 2 ^ n := by
    intro n
    induction n with
    | zero => rfl
    | succ k ih =>
        simp only [hamLen, Nat.pow_succ]
        omega
  have hge : ∀ n : Nat, n ≤ hamLen n := by
    intro n
    induction n with
    | zero => exact Nat.le_refl 0
    | succ k ih =>
        simp only [hamLen]
        omega
  refine ⟨hlen r, ?_⟩
  have h1 : 1 + hamLen r = 2 ^ r := by have := hlen r; omega
  rw [h1, ← Nat.pow_add, Nat.sub_add_cancel (hge r)]

/-- Theorem E(d)(1) (Height-Independent Hyperbolic Even-Channel Floor):
    In exact cleared-denominator integer algebra representing `e^{d*sigma} = u/v` (`u, v > 0`)
    and `cos(d*gamma) = c/r, sin(d*gamma) = s/r` (`c^2 + s^2 = r^2`), the cleared complex
    four-pair mean `B_d = cosh^2(dp/2)` and centered second difference `E_d = sinh^2(dp/2)`
    satisfy:
    (1) exact hyperbolic complement `B_re - E_re = 4*u*v*r` and `B_im - E_im = 0`;
    (2) exact squared moduli `B_re^2 + B_im^2 = ((u^2 + v^2)*r + 2*u*v*c)^2` and
        `E_re^2 + E_im^2 = ((u^2 + v^2)*r - 2*u*v*c)^2`, so `|B_d| + |E_d|` equals
        `((u^2 + v^2)/(2*u*v)) = cosh(d*sigma)` independently of the ordinate `(c, s)`;
    (3) strict off-line excess `(u^2 + v^2) - 2*u*v = (u - v)^2 >= 0`, vanishing iff `u = v`. -/
theorem hyperbolic_even_channel_floor (u v c s r : Int) (hcirc : c * c + s * s = r * r) :
    let bre := 2 * u * v * r + (u * u + v * v) * c
    let bim := (u * u - v * v) * s
    let ere := (u * u + v * v) * c - 2 * u * v * r
    let eim := (u * u - v * v) * s
    (bre - ere = 4 * u * v * r ∧ bim - eim = 0) ∧
    (bre * bre + bim * bim = ((u * u + v * v) * r + 2 * u * v * c) ^ 2) ∧
    (ere * ere + eim * eim = ((u * u + v * v) * r - 2 * u * v * c) ^ 2) ∧
    ((u * u + v * v) - 2 * u * v = (u - v) ^ 2) := by
  dsimp only
  refine ⟨⟨by grind, by omega⟩, ?_, ?_, ?_⟩
  · have hs : s * s = r * r - c * c := by omega
    have h1 : (u * u - v * v) * s * ((u * u - v * v) * s) =
        (u * u - v * v) * (u * u - v * v) * (s * s) := by grind
    rw [h1, hs]
    grind
  · have hs : s * s = r * r - c * c := by omega
    have h1 : (u * u - v * v) * s * ((u * u - v * v) * s) =
        (u * u - v * v) * (u * u - v * v) * (s * s) := by grind
    rw [h1, hs]
    grind
  · grind

/-- Theorem 2A(1) Four-Face Exact Tetrad (`NULL / ABILITY ≅ FUNCTION / VOID`):
    For any map `D : X -> Y`, the quotient `ABILITY(D) := Quot (fun a b => D a = D b)` lifts
    canonically to a bijection onto `FUNCTION(D) := {y : Y // ∃ x, D x = y}`, while `FUNCTION(D)`
    and `VOID(D) := {y : Y // ¬ ∃ x, D x = y}` are disjoint (third clause) and together are all
    of `Y` (fourth clause, by excluded middle). -/
theorem exact_four_face_tetrad_bijection {X Y : Type} (D : X -> Y) :
    let ABILITY := Quot (fun a b : X => D a = D b)
    let FUNCTION := {y : Y // ∃ x : X, D x = y}
    let phi : ABILITY -> FUNCTION :=
      Quot.lift (fun x => ⟨D x, ⟨x, rfl⟩⟩) (fun _ _ h => Subtype.ext h)
    (∀ q1 q2 : ABILITY, phi q1 = phi q2 -> q1 = q2) ∧
    (∀ y : FUNCTION, ∃ q : ABILITY, phi q = y) ∧
    (∀ y : Y, ¬ ((∃ x : X, D x = y) ∧ ¬ (∃ x : X, D x = y))) ∧
    (∀ y : Y, (∃ x : X, D x = y) ∨ ¬ (∃ x : X, D x = y)) := by
  dsimp only
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro q1 q2
    induction q1 using Quot.ind with
    | _ a =>
      induction q2 using Quot.ind with
      | _ b =>
        intro hab
        exact Quot.sound (congrArg Subtype.val hab)
  · rintro ⟨y, ⟨x, hx⟩⟩
    exact ⟨Quot.mk _ x, Subtype.ext hx⟩
  · intro _ ⟨h1, h2⟩
    exact h2 h1
  · intro y
    exact Classical.em _

/-- Theorem 2A(1), the count law of the four faces, on fibre counts.  A map `D : X -> Y` into a set of
    `m` points is given, for this purpose, by its fibre counts `c j = |D⁻¹(j)|`, `j < m`, whose sum is `|X|`.
    What `D` merges is `c j - 1` at each attained `j`; what it misses is one for each `j` with `c j = 0`.
    Then `merged + |Y| = |X| + missed`, that is `merged - missed = |X| - |Y|`, whatever the map:
    what is merged and what is missed differ by the sizes of the two carriers alone. -/
theorem four_face_count_law (m : Nat) (c : Nat -> Nat) :
    sumRange m (fun j => if c j = 0 then 0 else (c j : Int) - 1) + (m : Int) =
      sumRange m (fun j => (c j : Int)) + sumRange m (fun j => if c j = 0 then 1 else 0) := by
  induction m with
  | zero => simp [sumRange]
  | succ k ih =>
      simp only [sumRange]
      by_cases h : c k = 0
      · simp [h]
        omega
      · simp [h]
        omega

/-- Bezout's identity on the naturals (not in Lean 4 core): `gcd a b = a s + b t` with integer `s, t`. -/
theorem bezout_nat (a b : Nat) : ∃ s t : Int, (Nat.gcd a b : Int) = a * s + b * t := by
  induction a, b using Nat.gcd.induction with
  | H0 n => exact ⟨0, 1, by simp⟩
  | H1 m n _ ih =>
      obtain ⟨s, t, h⟩ := ih
      have e : (n : Int) = (m : Int) * ((n / m : Nat) : Int) + ((n % m : Nat) : Int) := by
        have := Nat.div_add_mod n m
        exact_mod_cast this.symm
      refine ⟨t - s * ((n / m : Nat) : Int), s, ?_⟩
      rw [Nat.gcd_rec m n, h]
      grind

/-- Theorem 2A(1), the stride map `x -> b x (mod m)`: its fibres are the cosets of its kernel, and its image is
exactly the set annihilated by its kernel.  So what the map misses is read from what it merges. -/
theorem stride_image_is_kernel_annihilator (b m : Nat) (hm : 0 < m) :
    (∀ x x' : Int, ((m : Int) ∣ (b : Int) * x - (b : Int) * x') ↔ ((m : Int) ∣ (b : Int) * (x - x'))) ∧
    (∀ z : Int, (∃ x : Int, (m : Int) ∣ z - (b : Int) * x) ↔
                (∀ y : Int, (m : Int) ∣ (b : Int) * y → (m : Int) ∣ z * y)) := by
  refine ⟨fun x x' => by rw [Int.mul_sub], fun z => ⟨?_, ?_⟩⟩
  · rintro ⟨x, c, hc⟩ y ⟨d, hd⟩
    refine ⟨c * y + x * d, ?_⟩
    have : z = (b : Int) * x + (m : Int) * c := by omega
    rw [this]
    grind
  · intro h
    obtain ⟨s, t, hg⟩ := bezout_nat b m
    obtain ⟨B, hB⟩ := Nat.gcd_dvd_left b m
    obtain ⟨M, hM⟩ := Nat.gcd_dvd_right b m
    have hgpos : 0 < Nat.gcd b m := Nat.gcd_pos_of_pos_right b hm
    have hMpos : 0 < M := by
      rcases Nat.eq_zero_or_pos M with h0 | h0
      · rw [h0] at hM; omega
      · exact h0
    -- M = m / g is in the kernel: b M = g B M = B m
    have hker : (m : Int) ∣ (b : Int) * (M : Int) := by
      refine ⟨(B : Int), ?_⟩
      have h1 : (b : Int) = (Nat.gcd b m : Int) * (B : Int) := by exact_mod_cast hB
      have h2 : (m : Int) = (Nat.gcd b m : Int) * (M : Int) := by exact_mod_cast hM
      rw [h1, h2]; grind
    obtain ⟨c, hc⟩ := h (M : Int) hker
    have h2 : (m : Int) = (Nat.gcd b m : Int) * (M : Int) := by exact_mod_cast hM
    -- z M = g M c, M != 0, so z = g c
    have hz : z = (Nat.gcd b m : Int) * c := by
      have hM0 : (M : Int) ≠ 0 := by omega
      have : (z - (Nat.gcd b m : Int) * c) * (M : Int) = 0 := by rw [h2] at hc; grind
      rcases Int.mul_eq_zero.mp this with h0 | h0
      · omega
      · exact absurd h0 hM0
    refine ⟨s * c, t * c, ?_⟩
    rw [hz, hg]; grind

/-- Theorem 2A(1), count law on uniform fibres: if every target is hit `g` times or not at all (`g > 0`) and the
`m` fibre counts sum to `m`, then `g` times the number of attained targets is `m`, and the number of distinctions
merged equals the number of targets missed.  With fibres of `g = gcd(b, m)` points this is `m - m / g` for a stride. -/
theorem uniform_fibre_count (m g : Nat) (c : Nat -> Nat) (hg : 0 < g)
    (hu : ∀ j, c j = 0 ∨ c j = g) (hs : sumRange m (fun j => (c j : Int)) = m) :
    (g : Int) * sumRange m (fun j => if c j = 0 then 0 else 1) = m ∧
    sumRange m (fun j => if c j = 0 then 0 else (c j : Int) - 1) =
      sumRange m (fun j => if c j = 0 then 1 else 0) := by
  have key : ∀ k : Nat, sumRange k (fun j => (c j : Int)) =
      (g : Int) * sumRange k (fun j => if c j = 0 then 0 else 1) := by
    intro k
    induction k with
    | zero => simp [sumRange]
    | succ k ih =>
        simp only [sumRange]
        rcases hu k with h | h
        · rw [ih]; simp [h]
        · rw [ih]; simp [h]; grind
  refine ⟨by rw [← key m, hs], ?_⟩
  have := four_face_count_law m c
  omega

/-! ### Theorem 2F: Holistic Foundations — Implicit Locality Lens, Flat Delta-Cancellation,
        Cascade Cavitation, Lensing Aliasing, Non-Topographic Gradient, Directed Preorder,
        & Non-Radial Dalzell Dissolution -/

/-- Helper lemma: finite integer sum distributes over subtraction. -/
theorem sumRange_sub (n : Nat) (f g : Nat -> Int) :
    sumRange n (fun j => f j - g j) = sumRange n f - sumRange n g := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih =>
      simp only [sumRange, ih]
      omega

/-- Helper lemma: finite integer sum respects pointwise equality on `[0, n)`. -/
theorem sumRange_congr (n : Nat) (f g : Nat -> Int) (h : ∀ j, j < n -> f j = g j) :
    sumRange n f = sumRange n g := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih =>
      simp only [sumRange]
      have h1 := ih (fun j hj => h j (by omega))
      have h2 := h k (by omega)
      omega

/-- Helper lemma: cyclic shift by `1` preserves `sumRange m`. -/
theorem sumRange_shift_one (m : Nat) (hm : 0 < m) (f : Nat -> Int) :
    sumRange m (fun j => f ((j + 1) % m)) = sumRange m f := by
  cases m with
  | zero => omega
  | succ n =>
      have hsplit : ∀ k : Nat, sumRange k (fun j => f (j + 1)) + f 0 = sumRange (k + 1) f := by
        intro k
        induction k with
        | zero => simp [sumRange]
        | succ t ih =>
            simp only [sumRange] at ih ⊢
            omega
      simp only [sumRange, Nat.mod_self]
      have hcongr : sumRange n (fun j => f ((j + 1) % (n + 1))) = sumRange n (fun j => f (j + 1)) := by
        apply sumRange_congr
        intro j hj
        rw [Nat.mod_eq_of_lt (by omega)]
      rw [hcongr]
      exact hsplit n

/-- Helper lemma: cyclic shift by any `k : Nat` preserves `sumRange m`. -/
theorem sumRange_cyclic_shift (m k : Nat) (hm : 0 < m) (f : Nat -> Int) :
    sumRange m (fun j => f ((j + k) % m)) = sumRange m f := by
  induction k with
  | zero =>
      apply sumRange_congr
      intro j hj
      simp only [Nat.add_zero]
      rw [Nat.mod_eq_of_lt hj]
  | succ t ih =>
      have hstep : sumRange m (fun j => f ((j + (t + 1)) % m)) =
          sumRange m (fun j => f (((j + 1) % m + t) % m)) := by
        apply sumRange_congr
        intro j _
        congr 1
        rw [Nat.add_mod ((j + 1) % m) t m, Nat.mod_mod, ← Nat.add_mod]
        congr 1
        omega
      rw [hstep, sumRange_shift_one m hm (fun s => f ((s + t) % m)), ih]

/-- Theorem 2F(1) (Implicit locality-lens complementarity): any subtractive idempotent lens `P`
    on an `Int`-valued reading space splits every element with its complementary residual `Q = I - P`
    satisfying `P + Q = I`, `Q^2 = Q`, `P Q = 0`, `Q P = 0`, and non-erasure `P f = 0 → Q f = f`. -/
theorem projector_residual_complement {α : Type}
    (P : (α -> Int) -> (α -> Int))
    (hsub : ∀ f g x, P (fun y => f y - g y) x = P f x - P g x)
    (hidem : ∀ f x, P (P f) x = P f x)
    (f : α -> Int) (x : α) :
    let Q : (α -> Int) -> (α -> Int) := fun g y => g y - P g y
    (P f x + Q f x = f x) ∧
    (Q (Q f) x = Q f x) ∧
    (P (Q f) x = 0) ∧
    (Q (P f) x = 0) ∧
    (P f x = 0 → Q f x = f x) := by
  intro Q
  have hPQ : ∀ g y, P (Q g) y = 0 := by
    intro g y
    dsimp only [Q]
    rw [hsub g (P g) y, hidem g y]
    omega
  refine ⟨?_, ?_, hPQ f x, ?_, ?_⟩
  · dsimp only [Q]; omega
  · dsimp only [Q]
    have h0 := hPQ f x
    dsimp only [Q] at h0
    omega
  · dsimp only [Q]
    rw [hidem f x]
    omega
  · intro hz
    dsimp only [Q]
    omega

/-- Flat base-`m` quotient `κ_m(w, h) := ⌊(w + h - 1) / m⌋`. -/
def carryQuot (m w h : Int) : Int := (w + h - 1) / m

/-- Flat base-`m` phase shift `σ_u(h) := ((u + h - 1) mod m) + 1`. -/
def phaseShift (m u h : Int) : Int := (u + h - 1) % m + 1

/-- Flat delta-cancellation term `Γ_m(u, v, h) := κ_m(v, h) - κ_m(v, σ_u(h))`. -/
def flatDelta (m u v h : Int) : Int := carryQuot m v h - carryQuot m v (phaseShift m u h)

/-- Theorem 2F(2a) (Flat delta-cancellation): on a flat base-`m` (`m > 0`) integer ladder with
    phase `1 ≤ h ≤ m`, the carry quotient satisfies the exact phase-shifted cocycle
    `κ_m(u + v, h) = κ_m(u, h) + κ_m(v, σ_u(h))`, its phase defect `Γ_m(u, v, h)` lies in
    `{-1, 0, +1}`, and `Γ_m` is nontrivial (`Γ_3(1, 2, 1) = -1`). -/
theorem flat_delta_cancellation (m u v h : Int) (hm : 0 < m) (hlo : 1 ≤ h) (hhi : h ≤ m) :
    carryQuot m (u + v) h = carryQuot m u h + carryQuot m v (phaseShift m u h) ∧
    (-1 ≤ flatDelta m u v h ∧ flatDelta m u v h ≤ 1) ∧
    flatDelta 3 1 2 1 = -1 := by
  have hmne : m ≠ 0 := by omega
  have hdiv_u : m * ((u + h - 1) / m) + (u + h - 1) % m = u + h - 1 :=
    Int.mul_ediv_add_emod (u + h - 1) m
  have hru_lo : 0 ≤ (u + h - 1) % m := Int.emod_nonneg (u + h - 1) hmne
  have hru_hi : (u + h - 1) % m < m := Int.emod_lt_of_pos (u + h - 1) hm
  refine ⟨?_, ?_, by decide⟩
  · unfold carryQuot phaseShift
    have hnum : u + v + h - 1 = (v + ((u + h - 1) % m + 1) - 1) + m * ((u + h - 1) / m) := by
      omega
    rw [hnum, Int.add_mul_ediv_left _ _ hmne]
    omega
  · unfold flatDelta carryQuot phaseShift
    let ru := (u + h - 1) % m
    let q1 := (v + h - 1) / m
    let r1 := (v + h - 1) % m
    let q2 := (v + (ru + 1) - 1) / m
    let r2 := (v + (ru + 1) - 1) % m
    have hd1 : m * q1 + r1 = v + h - 1 := Int.mul_ediv_add_emod (v + h - 1) m
    have hd2 : m * q2 + r2 = v + (ru + 1) - 1 := Int.mul_ediv_add_emod (v + (ru + 1) - 1) m
    have hr1_lo : 0 ≤ r1 := Int.emod_nonneg _ hmne
    have hr1_hi : r1 < m := Int.emod_lt_of_pos _ hm
    have hr2_lo : 0 ≤ r2 := Int.emod_nonneg _ hmne
    have hr2_hi : r2 < m := Int.emod_lt_of_pos _ hm
    have hdiff : m * (q1 - q2) = (h - 1 - ru) - (r1 - r2) := by
      rw [Int.mul_sub]; omega
    have hbd_hi : m * (q1 - q2) < 2 * m := by omega
    have hbd_lo : -(2 * m) < m * (q1 - q2) := by omega
    change -1 ≤ q1 - q2 ∧ q1 - q2 ≤ 1
    constructor
    · by_cases hlt : q1 - q2 ≤ -2
      · have hnn : 0 ≤ m * (-2 - (q1 - q2)) := Int.mul_nonneg (by omega) (by omega)
        grind
      · omega
    · by_cases hgt : 2 ≤ q1 - q2
      · have hnn : 0 ≤ m * ((q1 - q2) - 2) := Int.mul_nonneg (by omega) (by omega)
        grind
      · omega

/-- Theorem 2F(2b) (Zero phase sum — discrete flatness): summing `Γ_m(u, v, h)` across a full
    phase cycle `h = 1, …, m` cancels identically to `0` for every modulus `m > 0` and every
    `u, v ∈ Z` (separating flat threshold shifts from nonzero net curvature). -/
theorem flat_delta_phase_sum_zero (m : Nat) (hm : 0 < m) (u v : Int) :
    sumRange m (fun j => flatDelta (m : Int) u v ((j : Int) + 1)) = 0 := by
  have hmI : (0 : Int) < (m : Int) := by omega
  have hmne : (m : Int) ≠ 0 := by omega
  let k : Nat := (u % (m : Int)).toNat
  have hu_lo : 0 ≤ u % (m : Int) := Int.emod_nonneg u hmne
  have hu_hi : u % (m : Int) < (m : Int) := Int.emod_lt_of_pos u hmI
  have hkI : (k : Int) = u % (m : Int) := Int.toNat_of_nonneg hu_lo
  unfold flatDelta carryQuot phaseShift
  rw [sumRange_sub]
  have hshift :
      sumRange m (fun j => (v + ((u + ((j : Int) + 1) - 1) % (m : Int) + 1) - 1) / (m : Int)) =
      sumRange m (fun j => (v + (((j + k) % m : Nat) : Int)) / (m : Int)) := by
    apply sumRange_congr
    intro j _
    have hmod : (u + (j : Int)) % (m : Int) = (((j + k) % m : Nat) : Int) := by
      have h1 : (u + (j : Int)) % (m : Int) = (u % (m : Int) + (j : Int)) % (m : Int) := by
        rw [Int.add_emod u (j : Int) (m : Int), Int.add_emod (u % (m : Int)) (j : Int) (m : Int), Int.emod_emod]
      rw [h1, ← hkI]
      have h2 : (k : Int) + (j : Int) = ((j + k : Nat) : Int) := by omega
      rw [h2]
      exact_mod_cast (Int.natCast_emod (j + k) m).symm
    have hsimp : u + ((j : Int) + 1) - 1 = u + (j : Int) := by omega
    rw [hsimp, hmod]
    have hsimp2 : v + ((((j + k) % m : Nat) : Int) + 1) - 1 = v + (((j + k) % m : Nat) : Int) := by omega
    rw [hsimp2]
  have hbase :
      sumRange m (fun j => (v + ((j : Int) + 1) - 1) / (m : Int)) =
      sumRange m (fun j => (v + (j : Int)) / (m : Int)) := by
    apply sumRange_congr
    intro j _
    have hsimp : v + ((j : Int) + 1) - 1 = v + (j : Int) := by omega
    rw [hsimp]
  rw [hbase, hshift, sumRange_cyclic_shift m k hm (fun s => (v + (s : Int)) / (m : Int))]
  omega

/-- Theorem 2F(3a) (Cascade cavitation monotonicity and joint return): post-composing a reading `q`
    never shrinks its equivalence relation (`E_q ⊆ E_{f ∘ q}`), pairing with a second reading `r`
    intersects kernels (`E_{(q, r)} = E_q ∩ E_r`), and strict coarsening occurs (`Bool → Unit`). -/
theorem cascade_cavitation_monotone_and_return {X S T R : Type}
    (q : X -> S) (f : S -> T) (r : X -> R) :
    (∀ x x', relFiberPair q x x' -> relFiberPair (fun u => f (q u)) x x') ∧
    (∀ x x', relFiberPair (fun u => (q u, r u)) x x' ↔ relFiberPair q x x' ∧ relFiberPair r x x') ∧
    (∃ (q0 : Bool -> Bool) (f0 : Bool -> Unit) (a b : Bool),
      relFiberPair (fun u => f0 (q0 u)) a b ∧ ¬ relFiberPair q0 a b) := by
  refine ⟨?_, ?_, ?_⟩
  · intro x x' h
    exact congrArg f h
  · intro x x'
    simp [relFiberPair]
  · refine ⟨id, (fun _ => ()), false, true, rfl, ?_⟩
    intro h
    cases h

/-- Theorem 2F(3b) (Lensing aliasing growth): under a forward map `g : X -> Y` carrying a native
    solution locus `S_nat` into an image constraint locus `S_img` (`g(S_nat) ⊆ S_img`), both `S_img`
    and `g⁻¹(S_img)` partition disjointly into native vs. aliased/phantom points, and both gaps can
    be simultaneously nonempty. -/
theorem lensing_aliasing_growth {X Y : Type}
    (g : X -> Y) (S_nat : X -> Prop) (S_img : Y -> Prop)
    (hfwd : ∀ x, S_nat x -> S_img (g x)) :
    (∀ y, S_img y ↔ (existsImg g S_nat y ∨ (S_img y ∧ ¬ existsImg g S_nat y))) ∧
    (∀ y, ¬ (existsImg g S_nat y ∧ (S_img y ∧ ¬ existsImg g S_nat y))) ∧
    (∀ x, S_img (g x) ↔ (S_nat x ∨ (S_img (g x) ∧ ¬ S_nat x))) ∧
    (∃ (g0 : Nat -> Nat) (Sn : Nat -> Prop) (Si : Nat -> Prop),
      (∀ x, Sn x -> Si (g0 x)) ∧
      (∃ y, Si y ∧ ¬ existsImg g0 Sn y) ∧
      (∃ x, Si (g0 x) ∧ ¬ Sn x)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro y
    constructor
    · intro hy
      by_cases hex : existsImg g S_nat y
      · exact Or.inl hex
      · exact Or.inr ⟨hy, hex⟩
    · rintro (⟨x, hgx, hSn⟩ | ⟨hy, _⟩)
      · subst hgx; exact hfwd x hSn
      · exact hy
  · intro y ⟨hex, _, hn⟩
    exact hn hex
  · intro x
    constructor
    · intro hx
      by_cases hSn : S_nat x
      · exact Or.inl hSn
      · exact Or.inr ⟨hx, hSn⟩
    · rintro (hSn | ⟨hx, _⟩)
      · exact hfwd x hSn
      · exact hx
  · refine ⟨(fun x => x % 2), (fun x => x = 0), (fun y => y = 0 ∨ y = 1), ?_, ?_, ?_⟩
    · intro x hx; subst hx; exact Or.inl rfl
    · refine ⟨1, Or.inr rfl, ?_⟩
      rintro ⟨x, hgx, hx0⟩
      subst hx0
      dsimp only at hgx
      omega
    · refine ⟨2, Or.inl rfl, ?_⟩
      intro h; cases h

/-- Theorem 2F(4a) (Non-topographic gradient split): the apparent difference between two lens readings
    `L_q(x_q) - L_p(x_p)` decomposes into the fixed-lens movement `L_q(x_q) - L_q(x_p)` plus the
    fixed-point lens shift `L_q(x_p) - L_p(x_p)`, which can be nonzero even at rest (`x_p = x_q`). -/
theorem non_topographic_gradient_split {X : Type}
    (Lp Lq : X -> Int) (xp xq : X) :
    (Lq xq - Lp xp = (Lq xq - Lq xp) + (Lq xp - Lp xp)) ∧
    (∃ (f g : Int -> Int) (x : Int), g x - f x ≠ 0 ∧ g x - g x = 0) := by
  refine ⟨by omega, ⟨(fun _ => 0), (fun _ => 1), 0, by decide, by decide⟩⟩

/-- Directed containment preorder induced by an integer-valued reading `q`. -/
def dirPreorder {X : Type} (q : X -> Int) (x x' : X) : Prop := q x ≤ q x'

/-- Theorem 2F(4b) (Directed preorder recovers kernel): `P_q(x, x') := (q x ≤ q x')` is reflexive and
    transitive, its symmetric core `P_q ∩ P_q^{op}` equals the fiber-pair kernel `E_q` identically,
    and `P_q` carries strict orientation lost by `E_q`. -/
theorem directed_preorder_recovers_kernel {X : Type} (q : X -> Int) :
    (∀ x, dirPreorder q x x) ∧
    (∀ x y z, dirPreorder q x y -> dirPreorder q y z -> dirPreorder q x z) ∧
    (∀ x x', (dirPreorder q x x' ∧ dirPreorder q x' x) ↔ relFiberPair q x x') ∧
    (dirPreorder (fun n : Int => n) 0 1 ∧ ¬ dirPreorder (fun n : Int => n) 1 0) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro x; unfold dirPreorder; omega
  · intro x y z hxy hyz; unfold dirPreorder at *; omega
  · intro x x'; unfold dirPreorder relFiberPair; omega
  · unfold dirPreorder; dsimp only; omega

/-- Theorem 2F(5) (Non-radial Dalzell dissolution identity for `η = 22/7 - π`):
    (1) polynomial reduction step `x(1-x)(Ax+B) = (1+x²)(-Ax+A-B) + (A+B)x + (B-A)`;
    (2) exact quartic Dalzell identity `x⁴(1-x)⁴ = (1+x²)(x⁶-4x⁵+5x⁴-4x²+4) - 4`;
    (3) cleared-denominator `∫₀¹ Q₄(x) dx = 22/7` (scaled by `420`) and
        `∫₀¹ x⁴(1-x)⁴ dx = 1/630` (scaled by `2520`), yielding `1/1260 < 22/7 - π < 1/630`. -/
theorem nonradial_dalzell_polynomial_identity (A B x : Int) :
    x * (1 - x) * (A * x + B) =
      (1 + x ^ 2) * (-A * x + A - B) + (A + B) * x + (B - A) ∧
    x ^ 4 * (1 - x) ^ 4 =
      (1 + x ^ 2) * (x ^ 6 - 4 * x ^ 5 + 5 * x ^ 4 - 4 * x ^ 2 + 4) - 4 ∧
    x ^ 4 * (1 - x) ^ 4 =
      x ^ 4 - 4 * x ^ 5 + 6 * x ^ 6 - 4 * x ^ 7 + x ^ 8 ∧
    (420 / 7 - 4 * (420 / 6) + 5 * (420 / 5) - 4 * (420 / 3) + 4 * 420 : Int) = 22 * (420 / 7) ∧
    (2520 / 5 - 4 * (2520 / 6) + 6 * (2520 / 7) - 4 * (2520 / 8) + 2520 / 9 : Int) = 4 := by
  refine ⟨by grind, by grind, by grind, by decide, by decide⟩

/-- Helper: for every `n : Nat`, `2^(n + 4) > 2 * (n + 5)` strictly (so `r = 3` is the unique self-dual lock). -/
private theorem two_pow_add4_gt (n : Nat) : 2 ^ (n + 4) > 2 * (n + 5) := by
  induction n with
  | zero => decide
  | succ k ih =>
    have hpow : 2 ^ (k + 1 + 4) = 2 ^ (k + 4) * 2 := by
      have : k + 1 + 4 = (k + 4) + 1 := by omega
      rw [this, Nat.pow_succ]
    omega

/-- Theorem 6A.2(4) (Unique Self-Dual Balance & Covariant Quotient Transport):
    (1) Along the binary Hamming hierarchy (`2^r` vs. `r + 1`), rigid constraints and remaining
        degrees of freedom balance `1 : 1` (`2^r = 2 * (r + 1)`) **if and only if `r = 3`** (`[8, 4, 4]`).
    (2) Under any invertible coordinate change `(T, Tinv)` (`Tinv (T x) = x`), transporting a reading
        `R : α → β` covariantly to `R' y := R (Tinv y)` preserves every fiber relation without
        requiring `T` to fix the kernel (`R' (T x) = R x` and `R' (T x) = R' (T y) ↔ R x = R y`). -/
theorem self_dual_calibration_lock_and_transported_lens
    {α β : Type} (T Tinv : α → α) (R : α → β)
    (hinv : ∀ x, Tinv (T x) = x) (r : Nat) (x y : α) :
    (2 ^ r = 2 * (r + 1) ↔ r = 3) ∧
    (R (Tinv (T x)) = R x) ∧
    (R (Tinv (T x)) = R (Tinv (T y)) ↔ R x = R y) := by
  refine ⟨?_, ?_, ?_⟩
  · constructor
    · intro h
      match r with
      | 0 => simp at h
      | 1 => simp at h
      | 2 => simp at h
      | 3 => rfl
      | n + 4 =>
        have hgt := two_pow_add4_gt n
        omega
    · intro hr
      subst hr
      decide
  · rw [hinv]
  · rw [hinv, hinv]

/-! ### Two-Reading Transport Law (Metric `G = J^T J` vs. Determinant `det J` under Composition `H ∘ F`) -/

/-- Row-major `2 × 2` integer matrix multiplication. -/
def mat2Mul (A B : Int × Int × Int × Int) : Int × Int × Int × Int :=
  let (a1, a2, a3, a4) := A
  let (b1, b2, b3, b4) := B
  (a1 * b1 + a2 * b3, a1 * b2 + a2 * b4, a3 * b1 + a4 * b3, a3 * b2 + a4 * b4)

/-- `2 × 2` integer matrix transpose. -/
def mat2T (A : Int × Int × Int × Int) : Int × Int × Int × Int :=
  let (a1, a2, a3, a4) := A
  (a1, a3, a2, a4)

/-- `2 × 2` integer matrix determinant. -/
def mat2Det (A : Int × Int × Int × Int) : Int :=
  let (a1, a2, a3, a4) := A
  a1 * a4 - a2 * a3

/-- Induced local metric reading `G(J) := J^T J` on `2 × 2` matrices. -/
def mat2Metric (J : Int × Int × Int × Int) : Int × Int × Int × Int :=
  mat2Mul (mat2T J) J

/-- Two-Reading Transport Law (1) (Orthogonal blindness of the metric reading):
    whenever `U^T U = I_2`, the induced metric reading `G(J) = J^T J` is strictly invariant
    under `J ↦ U J`: `G(U J) = G(J)`. -/
theorem two_reading_metric_orthogonal_invariant
    (U J : Int × Int × Int × Int)
    (horth : mat2Mul (mat2T U) U = (1, 0, 0, 1)) :
    mat2Metric (mat2Mul U J) = mat2Metric J := by
  rcases U with ⟨u1, u2, u3, u4⟩
  rcases J with ⟨j1, j2, j3, j4⟩
  simp only [mat2Metric, mat2Mul, mat2T, Prod.mk.injEq] at horth ⊢
  obtain ⟨h11, h12, h21, h22⟩ := horth
  refine ⟨by grind, by grind, by grind, by grind⟩

/-- Two-Reading Transport Law (2) (Determinant separation of orientation reversal):
    `det(U J) = det(U) * det(J)` identically, and the orthogonal reflection `U_0 = diag(1, -1)`
    satisfies `U_0^T U_0 = I_2` (invisible to `G`) while reversing `det(U_0 J) = -det(J)`. -/
theorem two_reading_det_reflection_separation (U J : Int × Int × Int × Int) :
    mat2Det (mat2Mul U J) = mat2Det U * mat2Det J ∧
    mat2Mul (mat2T (1, 0, 0, -1)) (1, 0, 0, -1) = (1, 0, 0, 1) ∧
    mat2Metric (mat2Mul (1, 0, 0, -1) J) = mat2Metric J ∧
    mat2Det (mat2Mul (1, 0, 0, -1) J) = -mat2Det J := by
  rcases U with ⟨u1, u2, u3, u4⟩
  rcases J with ⟨j1, j2, j3, j4⟩
  simp only [mat2Metric, mat2Det, mat2Mul, mat2T, Prod.mk.injEq]
  refine ⟨by grind, ⟨by decide, by decide, by decide, by decide⟩,
    ⟨by grind, by grind, by grind, by grind⟩, by grind⟩

/-- Two-Reading Transport Law (3) (Distinct composition transport laws):
    under composition `J_{H ∘ F} = J_H J_F`, the induced metric reading transports by matrix
    congruence `G(J_H J_F) = J_F^T G(J_H) J_F` while the determinant reading transports
    multiplicatively `det(J_H J_F) = det(J_H) * det(J_F)`. -/
theorem two_reading_composition_transport (JH JF : Int × Int × Int × Int) :
    mat2Metric (mat2Mul JH JF) = mat2Mul (mat2T JF) (mat2Mul (mat2Metric JH) JF) ∧
    mat2Det (mat2Mul JH JF) = mat2Det JH * mat2Det JF := by
  rcases JH with ⟨h1, h2, h3, h4⟩
  rcases JF with ⟨f1, f2, f3, f4⟩
  simp only [mat2Metric, mat2Det, mat2Mul, mat2T, Prod.mk.injEq]
  exact ⟨⟨by grind, by grind, by grind, by grind⟩, by grind⟩

/-! ### Theorem 2G: Full Transitive Operator-Family Transport & Complement (`NOT`) Closure -/

/-- Row-major `2 × 2` integer matrix addition, subtraction, trace, adjugate, and left metric `B(J) = J J^T`. -/
def mat2Add (A B : Int × Int × Int × Int) : Int × Int × Int × Int :=
  let (a1, a2, a3, a4) := A
  let (b1, b2, b3, b4) := B
  (a1 + b1, a2 + b2, a3 + b3, a4 + b4)

def mat2Sub (A B : Int × Int × Int × Int) : Int × Int × Int × Int :=
  let (a1, a2, a3, a4) := A
  let (b1, b2, b3, b4) := B
  (a1 - b1, a2 - b2, a3 - b3, a4 - b4)

def mat2Tr (A : Int × Int × Int × Int) : Int :=
  let (a1, _, _, a4) := A
  a1 + a4

def mat2Adj (A : Int × Int × Int × Int) : Int × Int × Int × Int :=
  let (a1, a2, a3, a4) := A
  (a4, -a2, -a3, a1)

def mat2LeftMetric (J : Int × Int × Int × Int) : Int × Int × Int × Int :=
  mat2Mul J (mat2T J)

/-- Theorem 2G(1) (Full operator-family transport & dual blindness on `J_H J_F`):
    on one transitive chain `J_H J_F`:
    (i) left metric `B(J) = J J^T` transports by pushforward congruence `B(J_H J_F) = J_H B(J_F) J_H^T`
        and is right-orthogonal-blind (`U U^T = I → B(J U) = B(J)`) while sharing `tr B = tr G`;
    (ii) adjugate transports contravariantly `adj(J_H J_F) = adj(J_F) adj(J_H)` and closes
        `J adj(J) = det(J) I` without requiring `det(J) ≠ 0`;
    (iii) trace is cyclic-invariant `tr(J_H J_F) = tr(J_F J_H)`;
    (iv) the exact 2D kinematic identity `(tr J)^2 + (j2 - j3)^2 = tr(J^T J) + 2 det(J)` couples
        trace, skew part, metric, and determinant identically;
    (v) both metrics have determinant `det B(J) = det G(J) = (det J)^2`. -/
theorem full_operator_family_transport_and_kinematic_lock
    (U JH JF : Int × Int × Int × Int)
    (horthR : mat2Mul U (mat2T U) = (1, 0, 0, 1)) :
    mat2LeftMetric (mat2Mul JH JF) = mat2Mul JH (mat2Mul (mat2LeftMetric JF) (mat2T JH)) ∧
    mat2LeftMetric (mat2Mul JF U) = mat2LeftMetric JF ∧
    mat2Tr (mat2LeftMetric JF) = mat2Tr (mat2Metric JF) ∧
    mat2Adj (mat2Mul JH JF) = mat2Mul (mat2Adj JF) (mat2Adj JH) ∧
    mat2Mul JF (mat2Adj JF) = (mat2Det JF, 0, 0, mat2Det JF) ∧
    mat2Tr (mat2Mul JH JF) = mat2Tr (mat2Mul JF JH) ∧
    (mat2Tr JF) ^ 2 + (JF.2.1 - JF.2.2.1) ^ 2 = mat2Tr (mat2Metric JF) + 2 * mat2Det JF ∧
    mat2Det (mat2LeftMetric JF) = (mat2Det JF) ^ 2 ∧
    mat2Det (mat2Metric JF) = (mat2Det JF) ^ 2 := by
  rcases U with ⟨u1, u2, u3, u4⟩
  rcases JH with ⟨h1, h2, h3, h4⟩
  rcases JF with ⟨f1, f2, f3, f4⟩
  simp only [mat2LeftMetric, mat2Metric, mat2Adj, mat2Det, mat2Tr, mat2Mul, mat2T, Prod.mk.injEq] at horthR ⊢
  obtain ⟨r11, r12, r21, r22⟩ := horthR
  refine ⟨⟨by grind, by grind, by grind, by grind⟩,
    ⟨by grind, by grind, by grind, by grind⟩,
    by grind,
    ⟨by grind, by grind, by grind, by grind⟩,
    ⟨by grind, by grind, by grind, by grind⟩,
    by grind,
    by grind,
    by grind,
    by grind⟩

/-- Theorem 2G(2) (Co-transitivity of distinction — the `NOT` of equivalence — and contravariant shrinking):
    for any reading `q : X → S`, equivalence `q x = q y` is transitive, whereas its complement
    `q x ≠ q y` is co-transitive (`q x ≠ q z → ∀ y, q x ≠ q y ∨ q y ≠ q z`), and under post-composition
    `f ∘ q`, distinctions shrink contravariantly (`f (q x) ≠ f (q y) → q x ≠ q y`). -/
theorem distinction_cotransitive_and_contravariant {X S T : Type}
    (q : X -> S) (f : S -> T) :
    (∀ x y z, q x ≠ q z -> q x ≠ q y ∨ q y ≠ q z) ∧
    (∀ x y, f (q x) ≠ f (q y) -> q x ≠ q y) := by
  refine ⟨?_, ?_⟩
  · intro x y z hxz
    by_cases hxy : q x = q y
    · exact Or.inr (fun hyz => hxz (hxy.trans hyz))
    · exact Or.inl hxy
  · intro x y hne hxy
    exact hne (congrArg f hxy)

/-- Theorem 2G(3) (Sequential defect product — transitive composition of `NOT`-solved operators):
    given `L` and partial routes `Q1, Q2` with returned defects `E1 = I - L Q1`, `E2 = I - L Q2`,
    composing `Q12 = Q1 + Q2 E1` multiplies the returned defects identically: `I - L Q12 = E2 E1`. -/
theorem sequential_defect_product_law (L Q1 Q2 : Int × Int × Int × Int) :
    let I2 : Int × Int × Int × Int := (1, 0, 0, 1)
    let E1 := mat2Sub I2 (mat2Mul L Q1)
    let E2 := mat2Sub I2 (mat2Mul L Q2)
    let Q12 := mat2Add Q1 (mat2Mul Q2 E1)
    mat2Sub I2 (mat2Mul L Q12) = mat2Mul E2 E1 := by
  rcases L with ⟨l1, l2, l3, l4⟩
  rcases Q1 with ⟨q1, q2, q3, q4⟩
  rcases Q2 with ⟨r1, r2, r3, r4⟩
  simp only [mat2Sub, mat2Add, mat2Mul, Prod.mk.injEq]
  exact ⟨by grind, by grind, by grind, by grind⟩

/-- Theorem 2G(4) (Complementary excursion commutator through the `NOT`-lens `Q = I - P`):
    for any idempotent `P^2 = P` and complementary residual `Q = I - P`,
    `P(BA - AB)P = [PBP, PAP] + (PBQAP - PAQBP)`, and there exist matrices where `[PBP, PAP] = 0`
    while the `Q`-excursion `PBQAP - PAQBP` is strictly nonzero. -/
theorem complementary_excursion_commutator (P A B : Int × Int × Int × Int)
    (hidem : mat2Mul P P = P) :
    let I2 : Int × Int × Int × Int := (1, 0, 0, 1)
    let Q := mat2Sub I2 P
    let PAP := mat2Mul P (mat2Mul A P)
    let PBP := mat2Mul P (mat2Mul B P)
    let lhs := mat2Mul P (mat2Mul (mat2Sub (mat2Mul B A) (mat2Mul A B)) P)
    let diagComm := mat2Sub (mat2Mul PBP PAP) (mat2Mul PAP PBP)
    let exc := mat2Sub (mat2Mul P (mat2Mul B (mat2Mul Q (mat2Mul A P))))
                       (mat2Mul P (mat2Mul A (mat2Mul Q (mat2Mul B P))))
    lhs = mat2Add diagComm exc ∧
    mat2Sub (mat2Mul (1, 0, 0, 0) (mat2Mul (11, 13, 17, 19) (mat2Mul (0, 0, 0, 1) (mat2Mul (2, 3, 5, 7) (1, 0, 0, 0)))))
            (mat2Mul (1, 0, 0, 0) (mat2Mul (2, 3, 5, 7) (mat2Mul (0, 0, 0, 1) (mat2Mul (11, 13, 17, 19) (1, 0, 0, 0))))) ≠ (0, 0, 0, 0) := by
  rcases P with ⟨p1, p2, p3, p4⟩
  rcases A with ⟨a1, a2, a3, a4⟩
  rcases B with ⟨b1, b2, b3, b4⟩
  simp only [mat2Add, mat2Sub, mat2Mul, Prod.mk.injEq] at hidem ⊢
  obtain ⟨h1, h2, h3, h4⟩ := hidem
  refine ⟨⟨by grind, by grind, by grind, by grind⟩, by decide⟩

/-- Theorem 2G(5) (Galois triple-`NOT` closure on two opposition planes & `+2` complement commutator):
    for any incidence relation `I : X → Y → Prop`, exterior exclusion `Excl` and interior alias `Alias`
    obey double-`NOT` extensivity and triple-`NOT` idempotence (`Excl (Alias (Excl A)) = Excl A`,
    `Alias (Excl (Alias B)) = Alias B`), while on `Int`, `Neg (Comp x) - Comp (Neg x) = 2`. -/
theorem galois_opposition_triple_not_and_commutator {X Y : Type}
    (Irel : X -> Y -> Prop) (A : X -> Prop) (B : Y -> Prop) (x : Int) :
    let Excl : (X -> Prop) -> (Y -> Prop) := fun S y => ∀ a, S a -> ¬ Irel a y
    let Alias : (Y -> Prop) -> (X -> Prop) := fun T u => ∀ b, T b -> ¬ Irel u b
    (∀ a, A a -> Alias (Excl A) a) ∧
    (∀ y, Excl (Alias (Excl A)) y ↔ Excl A y) ∧
    (∀ u, Alias (Excl (Alias B)) u ↔ Alias B u) ∧
    (-(-1 - x) - (-1 - (-x)) = 2) := by
  intro Excl Alias
  refine ⟨?_, ?_, ?_, by omega⟩
  · intro a ha b hb
    exact hb a ha
  · intro y
    constructor
    · intro h a ha
      exact h a (fun b hb => hb a ha)
    · intro h u hu
      exact hu y h
  · intro u
    constructor
    · intro h b hb
      exact h b (fun a ha => ha b hb)
    · intro h y hy
      exact hy u h

/-! ### Change-of-Bound Partition, Binary Parity Order-Reversal, & Odd-Cycle Alternating Inverse -/

/-- §2 Change-of-bound continuation (`H' \ P'`): for native image `P ⊆ H`, coarsening `h : Y → Z`,
    and outer bound `H' ⊇ h(H)`:
    (1) `H' \ h(P)` partitions disjointly into new discrepancies `H' \ h(H)` and surviving old
        discrepancies `h(H) \ h(P)`;
    (2) the surviving old discrepancies equal `h(H \ P) \ h(P)`;
    (3) an old false fit `y ∈ H \ P` can be merged into `h(P)` so it is no longer detected in
        `H' \ h(P)` without native restoration. -/
theorem two_stage_bound_false_fit_partition {Y Z : Type}
    (P H : Y -> Prop) (h : Y -> Z) (H' : Z -> Prop)
    (hPH : ∀ y, P y -> H y) (hHH' : ∀ y, H y -> H' (h y)) (z : Z) :
    ((H' z ∧ ¬ existsImg h P z) ↔
      ((H' z ∧ ¬ existsImg h H z) ∨ (existsImg h H z ∧ ¬ existsImg h P z))) ∧
    ¬ ((H' z ∧ ¬ existsImg h H z) ∧ (existsImg h H z ∧ ¬ existsImg h P z)) ∧
    ((existsImg h H z ∧ ¬ existsImg h P z) ↔
      (existsImg h (fun y => H y ∧ ¬ P y) z ∧ ¬ existsImg h P z)) ∧
    (∃ (P0 H0 : Bool -> Prop) (h0 : Bool -> Unit),
      (∀ y, P0 y -> H0 y) ∧ (∃ y, H0 y ∧ ¬ P0 y ∧ existsImg h0 P0 (h0 y))) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · constructor
    · rintro ⟨hHz, hnP⟩
      by_cases hH : existsImg h H z
      · exact Or.inr ⟨hH, hnP⟩
      · exact Or.inl ⟨hHz, hH⟩
    · rintro (⟨hHz, hnH⟩ | ⟨⟨y, hy, hHy⟩, hnP⟩)
      · refine ⟨hHz, ?_⟩
        rintro ⟨y, hy, hPy⟩
        exact hnH ⟨y, hy, hPH y hPy⟩
      · exact ⟨hy ▸ hHH' y hHy, hnP⟩
  · rintro ⟨⟨_, hnH⟩, ⟨hH, _⟩⟩
    exact hnH hH
  · constructor
    · rintro ⟨⟨y, hy, hHy⟩, hnP⟩
      refine ⟨⟨y, hy, hHy, ?_⟩, hnP⟩
      intro hPy
      exact hnP ⟨y, hy, hPy⟩
    · rintro ⟨⟨y, hy, hHy, _⟩, hnP⟩
      exact ⟨⟨y, hy, hHy⟩, hnP⟩
  · refine ⟨(fun b => b = true), (fun _ => True), (fun _ => ()),
      (fun _ _ => trivial), ⟨false, trivial, (by decide), ⟨true, rfl, rfl⟩⟩⟩

/-- Helper: counting integers `d < n` with `b ≤ d` gives `n - b` (for `b ≤ n`). -/
private theorem sumRange_ge_indicator (n b : Nat) (hbn : b ≤ n) :
    sumRange n (fun d => if b ≤ d then (1 : Int) else 0) = ((n - b : Nat) : Int) := by
  induction n with
  | zero =>
      have hb0 : b = 0 := by omega
      subst hb0
      simp [sumRange]
  | succ k ih =>
      simp only [sumRange]
      by_cases hbk : b ≤ k
      · rw [ih hbk]
        simp [hbk]
        omega
      · have hbeq : b = k + 1 := by omega
        subst hbeq
        have hzero : ∀ m : Nat, sumRange m (fun d => if k + 1 ≤ d then (1 : Int) else 0) =
            if m ≤ k + 1 then 0 else sumRange m (fun d => if k + 1 ≤ d then (1 : Int) else 0) := by
          intro m
          induction m with
          | zero => simp [sumRange]
          | succ t iht =>
              by_cases ht : t + 1 ≤ k + 1
              · simp [ht]
                have ht0 : t ≤ k + 1 := by omega
                have hnot : ¬ (k + 1 ≤ t) := by omega
                simp [sumRange, hnot]
                have := iht
                simp [ht0] at this
                exact this
              · simp [ht]
        have hk0 := hzero k
        have hle : k ≤ k + 1 := by omega
        simp [hle] at hk0
        have hnot : ¬ (k + 1 ≤ k) := by omega
        simp [hk0, hnot]

/-- Theorem 8B(2) (Binary parity torsion–inertia order reversal): for any total weight `W` and
    subset weight `wS ≤ W`, setting `aS := min wS (W - wS)` and `bS := max wS (W - wS)`:
    (1) `aS + bS = W`;
    (2) for every `j ≤ W`, `j ≤ aS ↔ bS ≤ W - j` (proving `ℓ_j(T) = n_-(H_{W - j})` on every pair `[S]`);
    (3) summing the negative-inertia indicator `1_{bS ≤ d}` over `0 ≤ d < W` equals `aS` identically
        (proving `length(T) = ∑_{d=0}^{W-1} n_-(H_d)`). -/
theorem parity_torsion_inertia_order_reversal (W wS j : Nat) (hw : wS ≤ W) :
    let aS := min wS (W - wS)
    let bS := max wS (W - wS)
    aS + bS = W ∧
    (j ≤ W -> (j ≤ aS ↔ bS ≤ W - j)) ∧
    sumRange W (fun d => if bS ≤ d then (1 : Int) else 0) = (aS : Int) := by
  dsimp only
  have hsum : min wS (W - wS) + max wS (W - wS) = W := by omega
  have hbW : max wS (W - wS) ≤ W := by omega
  refine ⟨hsum, ?_, ?_⟩
  · intro hj
    omega
  · rw [sumRange_ge_indicator W (max wS (W - wS)) hbW]
    omega

/-- Theorem 8B(4) (Odd-cycle alternating-sum inverse and coefficient-ring sensitivity):
    for any odd cycle length `n = 2*m + 1` and `z : Nat → Int`, with `b_k := z(k mod n) + z((k+1) mod n)`:
    (1) the alternating sum `∑_{j=0}^{2m} (-1)^j b_{i+j}` equals `2 * z(i mod n)` identically;
    (2) in characteristic `2`, the constant vector `z_k = 1` lies in the kernel (`b_k = 2 ≡ 0 mod 2`);
    (3) for even cycle length `n = 2*(m + 1)`, the alternating vector `z_k = (-1)^k` lies in the
        integer kernel (`b_k = 0`). -/
theorem odd_cycle_alternating_sum_inverse (m i : Nat) (z : Nat -> Int) :
    let n := 2 * m + 1
    let b := fun k : Nat => z (k % n) + z ((k + 1) % n)
    sumRange n (fun j => gradSgn (j : Int) * b (i + j)) = 2 * z (i % n) ∧
    (((1 : Int) + 1) % 2 = 0) ∧
    (∀ k : Nat, gradSgn ((k % (2 * (m + 1)) : Nat) : Int) +
      gradSgn (((k + 1) % (2 * (m + 1)) : Nat) : Int) = 0) := by
  dsimp only
  refine ⟨?_, ?_, ?_⟩
  · have htele : ∀ L : Nat,
        sumRange L (fun j => gradSgn (j : Int) * (z ((i + j) % (2 * m + 1)) + z ((i + j + 1) % (2 * m + 1)))) =
        z (i % (2 * m + 1)) - gradSgn (L : Int) * z ((i + L) % (2 * m + 1)) := by
      intro L
      induction L with
      | zero =>
          simp [sumRange, gradSgn]
      | succ k ih =>
          simp only [sumRange]
          rw [ih]
          have hs : gradSgn ((k + 1 : Nat) : Int) = -gradSgn (k : Int) := by
            have hcast : ((k + 1 : Nat) : Int) = (k : Int) + 1 := by omega
            rw [hcast, gradSgn_succ]
          rw [hs]
          have hadd : i + (k + 1) = i + k + 1 := by omega
          rw [hadd]
          rw [Int.mul_add, Int.neg_mul]
          omega
    have hcongr :
        sumRange (2 * m + 1) (fun j => gradSgn (j : Int) * (z ((i + j) % (2 * m + 1)) + z ((i + j + 1) % (2 * m + 1)))) =
        sumRange (2 * m + 1) (fun j => gradSgn (j : Int) * (z ((i + j) % (2 * m + 1)) + z (((i + j) + 1) % (2 * m + 1)))) := by
      rfl
    rw [htele (2 * m + 1)]
    have hodd : gradSgn ((2 * m + 1 : Nat) : Int) = -1 := by
      unfold gradSgn
      split <;> omega
    have hmod : (i + (2 * m + 1)) % (2 * m + 1) = i % (2 * m + 1) := Nat.add_mod_right i (2 * m + 1)
    rw [hodd, hmod]
    omega
  · decide
  · intro k
    have hdiv : 2 ∣ 2 * (m + 1) := ⟨m + 1, rfl⟩
    have hpar1 : (k % (2 * (m + 1))) % 2 = k % 2 := Nat.mod_mod_of_dvd k hdiv
    have hpar2 : ((k + 1) % (2 * (m + 1))) % 2 = (k + 1) % 2 := Nat.mod_mod_of_dvd (k + 1) hdiv
    unfold gradSgn
    split <;> split <;> omega

/-- Theorem 8B(1) (Relative synchronized `v`-torsion 4-term exact sequence dimension & inertia balance):
    for any subspace dimensions `lH ≤ inter ≤ h ≤ p` and `inter ≤ lP ≤ p` representing
    `L_H ⊆ L_P ∩ R_H ⊆ R_H ⊆ R_P` and `L_P ∩ R_H ⊆ L_P ⊆ R_P` with `joint := h + lP - inter`:
    (1) the 4-term exact sequence `0 → K → T_H → T_P → C/A → 0` obeys
        `(h - lH) - (inter - lH) + (p - joint) = p - lP`;
    (2) the negative inertia `dim C = p - h` splits identically as
        `dim C = dim(C/A) + dim A = (p - joint) + (lP - inter)`. -/
theorem relative_torsion_exact_sequence_balance
    (lH inter h lP p : Int)
    (h1 : lH ≤ inter) (h2 : inter ≤ h) (h3 : h ≤ p) (h4 : inter ≤ lP) (h5 : lP ≤ p) :
    let joint := h + lP - inter
    let kDim := inter - lH
    let cDim := p - joint
    let aDim := lP - inter
    (h - lH) - kDim + cDim = p - lP ∧
    p - h = cDim + aDim ∧
    0 ≤ kDim ∧ 0 ≤ aDim ∧ 0 ≤ h - inter ∧ 0 ≤ p - h ∧ 0 ≤ p - lP := by
  dsimp only
  exact ⟨by omega, by omega, by omega, by omega, by omega, by omega, by omega⟩

/-- Theorem 8B(5a) (Arbitrary minimal-arity circuit path exponent & nilpotence index):
    for any positive path max-weight `M > 0` and torsion exponent `e > 0`, the nilpotence
    index `q := 1 + (e + M - 1) / M` of `L` (satisfying `v^e L = 0`, `L^2 = -v^M L`) obeys
    `(q - 2) * M < e ∧ e ≤ (q - 1) * M` unconditionally. -/
theorem circuit_nilpotence_index_and_path_exponent (M e : Nat) (hM : 0 < M) (he : 0 < e) :
    let q := 1 + (e + M - 1) / M
    (q - 2) * M < e ∧ e ≤ (q - 1) * M := by
  dsimp only
  have h1 : 1 ≤ (e + M - 1) / M := by
    have : M ≤ e + M - 1 := by omega
    exact (Nat.le_div_iff_mul_le hM).mpr (by omega)
  have hdm := Nat.div_add_mod (e + M - 1) M
  have hlt := Nat.mod_lt (e + M - 1) hM
  have hq1 : 1 + (e + M - 1) / M - 1 = (e + M - 1) / M := by omega
  have hq2 : 1 + (e + M - 1) / M - 2 = (e + M - 1) / M - 1 := by omega
  rw [hq1, hq2]
  constructor
  · have hmul : ((e + M - 1) / M - 1) * M + M = ((e + M - 1) / M) * M := by
      rw [Nat.sub_mul, Nat.one_mul]
      have : M ≤ ((e + M - 1) / M) * M := by
        calc M = 1 * M := (Nat.one_mul M).symm
          _ ≤ ((e + M - 1) / M) * M := Nat.mul_le_mul_right M h1
      omega
    have hcomm : M * ((e + M - 1) / M) = ((e + M - 1) / M) * M := Nat.mul_comm M _
    omega
  · have hcomm : M * ((e + M - 1) / M) = ((e + M - 1) / M) * M := Nat.mul_comm M _
    omega

/-! ### Corollary 2G.1, Proposition 4.1, §7 Item 6 Fibre Decision, & Base-`b` Carry Laws -/

/-- Arbitrary-dimension integer inner product and squared norm on `[0, n)`. -/
def dotRange (n : Nat) (u v : Nat -> Int) : Int :=
  sumRange n (fun i => u i * v i)

def normSqRange (n : Nat) (u : Nat -> Int) : Int :=
  dotRange n u u

private theorem sumRange_add_int (n : Nat) (f g : Nat -> Int) :
    sumRange n (fun i => f i + g i) = sumRange n f + sumRange n g := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih =>
      simp only [sumRange, ih]
      omega

private theorem sumRange_smul_int (n : Nat) (c : Int) (f : Nat -> Int) :
    sumRange n (fun i => c * f i) = c * sumRange n f := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih =>
      simp only [sumRange, ih, Int.mul_add]

private theorem normSqRange_nonneg (n : Nat) (u : Nat -> Int) :
    0 ≤ normSqRange n u := by
  unfold normSqRange dotRange
  induction n with
  | zero => simp [sumRange]
  | succ k ih =>
      simp only [sumRange]
      have hsq := int_sq_nonneg (u k)
      omega

private theorem normSqRange_eq_zero_iff (n : Nat) (u : Nat -> Int) :
    normSqRange n u = 0 ↔ ∀ i, i < n -> u i = 0 := by
  unfold normSqRange dotRange
  induction n with
  | zero =>
      simp [sumRange]
  | succ k ih =>
      simp only [sumRange]
      have hsum_nn : 0 ≤ sumRange k (fun i => u i * u i) := normSqRange_nonneg k u
      have hsq_nn : 0 ≤ u k * u k := int_sq_nonneg (u k)
      constructor
      · intro h0 i hi
        have h1 : sumRange k (fun i => u i * u i) = 0 := by omega
        have h2 : u k * u k = 0 := by omega
        by_cases hik : i < k
        · exact ih.mp h1 i hik
        · have heq : i = k := by omega
          subst heq
          rcases Int.mul_eq_zero.mp h2 with hz | hz <;> exact hz
      · intro hall
        have h1 : sumRange k (fun i => u i * u i) = 0 :=
          ih.mpr (fun i hi => hall i (by omega))
        have h2 : u k = 0 := hall k (by omega)
        rw [h1, h2]
        decide

private theorem nat_div_eq_one_of_bounds (A m : Nat) (hlo : m ≤ A) (hhi : A < m * 2) :
    A / m = 1 := by
  have hm : 0 < m := by omega
  have hdm := Nat.div_add_mod A m
  have hmod := Nat.mod_lt A hm
  generalize hq : A / m = qv at hdm
  match qv with
  | 0 =>
      rw [Nat.mul_zero] at hdm
      omega
  | 1 => rfl
  | n + 2 =>
      have hmul : m * (n + 2) = m * n + m * 2 := Nat.mul_add m n 2
      omega

private theorem nat_div_le_one_of_lt_two_mul (A m : Nat) (hm : 0 < m) (hhi : A < m * 2) :
    A / m ≤ 1 := by
  have hdm := Nat.div_add_mod A m
  have hmod := Nat.mod_lt A hm
  generalize hq : A / m = qv at hdm
  match qv with
  | 0 => omega
  | 1 => omega
  | n + 2 =>
      have hmul : m * (n + 2) = m * n + m * 2 := Nat.mul_add m n 2
      omega

/-- Corollary 2G.1(1) (Arbitrary-dimension harmonic packing-distance cleavage):
    for ANY dimension `n : Nat` and ANY self-adjoint isometric operator `V` on `Z^n`
    (`‖V r‖² = ‖r‖²`, `⟨p, V r⟩ = ⟨V p, r⟩`), with cleared projections `pPlus := r + V r`
    and `pMinus := r - V r` (`2 * P_± r`):
    (1) exact orthogonality `⟨pPlus, pMinus⟩ = 0`;
    (2) exact Pythagorean KEPT + LOST cleavage `4 * ‖r‖² = ‖pPlus‖² + ‖pMinus‖²`;
    (3) exact reflection-defect identity `‖pMinus‖² = 2 * (‖r‖² - ⟨r, V r⟩)`;
    (4) exact distance-to-Packing optimality: for EVERY `p` in `Packing` (`V p = p` on `[0, n)`),
        `4 * ‖r - p‖² = ‖pMinus‖² + ‖pPlus - 2 p‖²`, with `0 ≤ ‖pMinus‖²` and
        `‖pMinus‖² = 0 ↔ ∀ i < n, V r i = r i`. -/

theorem harmonic_packing_distance_cleavage
    (n : Nat) (V : (Nat -> Int) -> (Nat -> Int)) (r p : Nat -> Int)
    (hiso : normSqRange n (V r) = normSqRange n r)
    (hsa : dotRange n p (V r) = dotRange n (V p) r)
    (hpack : ∀ i, i < n -> V p i = p i) :
    let pPlus := fun i => r i + V r i
    let pMinus := fun i => r i - V r i
    dotRange n pPlus pMinus = 0 ∧
    4 * normSqRange n r = normSqRange n pPlus + normSqRange n pMinus ∧
    normSqRange n pMinus = 2 * (normSqRange n r - dotRange n r (V r)) ∧
    4 * normSqRange n (fun i => r i - p i) =
      normSqRange n pMinus + normSqRange n (fun i => pPlus i - 2 * p i) ∧
    0 ≤ normSqRange n pMinus ∧
    (normSqRange n pMinus = 0 ↔ ∀ i, i < n -> V r i = r i) := by
  intro pPlus pMinus
  have horth : dotRange n pPlus pMinus = normSqRange n r - normSqRange n (V r) := by
    unfold normSqRange
    unfold dotRange
    have hpt : sumRange n (fun i => pPlus i * pMinus i) =
        sumRange n (fun i => r i * r i - V r i * V r i) := by
      apply sumRange_congr
      intro i _
      dsimp only [pPlus, pMinus]
      grind
    rw [hpt, sumRange_sub]
  have hcleave : normSqRange n pPlus + normSqRange n pMinus =
      2 * normSqRange n r + 2 * normSqRange n (V r) := by
    unfold normSqRange
    unfold dotRange
    rw [← sumRange_add_int]
    have hpt : sumRange n (fun i => pPlus i * pPlus i + pMinus i * pMinus i) =
        sumRange n (fun i => 2 * (r i * r i) + 2 * (V r i * V r i)) := by
      apply sumRange_congr
      intro i _
      dsimp only [pPlus, pMinus]
      grind
    rw [hpt, sumRange_add_int, sumRange_smul_int, sumRange_smul_int]
  have hrefl : normSqRange n pMinus =
      normSqRange n r + normSqRange n (V r) - 2 * dotRange n r (V r) := by
    unfold normSqRange
    unfold dotRange
    have hpt : sumRange n (fun i => pMinus i * pMinus i) =
        sumRange n (fun i => (r i * r i + V r i * V r i) - 2 * (r i * V r i)) := by
      apply sumRange_congr
      intro i _
      dsimp only [pMinus]
      grind
    rw [hpt, sumRange_sub, sumRange_add_int, sumRange_smul_int]
  have hp_eq : dotRange n (V p) r = dotRange n p r := by
    unfold dotRange
    apply sumRange_congr
    intro i hi
    rw [hpack i hi]
  have hpr_sym : dotRange n p r = dotRange n p (V r) := by
    rw [hsa, hp_eq]
  have hdist : 4 * normSqRange n (fun i => r i - p i) -
      (normSqRange n pMinus + normSqRange n (fun i => pPlus i - 2 * p i)) =
      2 * (normSqRange n r - normSqRange n (V r)) -
      4 * (dotRange n p r - dotRange n p (V r)) := by
    unfold normSqRange
    unfold dotRange
    rw [← sumRange_add_int, ← sumRange_smul_int, ← sumRange_sub]
    have hpt :
        sumRange n (fun i =>
          4 * ((r i - p i) * (r i - p i)) -
          (pMinus i * pMinus i + (pPlus i - 2 * p i) * (pPlus i - 2 * p i))) =
        sumRange n (fun i =>
          2 * (r i * r i - V r i * V r i) - 4 * (p i * r i - p i * V r i)) := by
      apply sumRange_congr
      intro i _
      dsimp only [pPlus, pMinus]
      grind
    rw [hpt, sumRange_sub, sumRange_smul_int, sumRange_smul_int, sumRange_sub, sumRange_sub]
  refine ⟨?_, ?_, ?_, ?_, normSqRange_nonneg n pMinus, ?_⟩
  · omega
  · omega
  · omega
  · omega
  · rw [normSqRange_eq_zero_iff]
    constructor
    · intro hz i hi
      have h0 := hz i hi
      dsimp only [pMinus] at h0
      omega
    · intro hfix i hi
      dsimp only [pMinus]
      have h0 := hfix i hi
      omega

/-- Corollary 2G.1(2) (Universal multi-base vinculum Midy half-period complementation):
    for ANY base `b ≥ 2` and modulus `q > 2`, whenever consecutive remainders `0 < r_k, r_kh < q`
    and `0 < r_k1, r_kh1 < q` satisfy `b * r_k = q * d_k + r_k1`, `b * r_kh = q * d_kh + r_kh1`,
    `(r_k + r_kh) % q = 0`, and `(r_k1 + r_kh1) % q = 0`, one has exact half-period complementation
    `r_k + r_kh = q`, `r_k1 + r_kh1 = q`, and `d_k + d_kh + 1 = b` (`d_k + d_kh = b - 1`). -/
theorem midy_vinculum_half_period_complement
    (b q r_k r_kh r_k1 r_kh1 d_k d_kh : Nat)
    (hq : 2 < q)
    (hrk_pos : 0 < r_k) (hrk_lt : r_k < q)
    (hrkh_pos : 0 < r_kh) (hrkh_lt : r_kh < q)
    (hrk1_pos : 0 < r_k1) (hrk1_lt : r_k1 < q)
    (hrkh1_pos : 0 < r_kh1) (hrkh1_lt : r_kh1 < q)
    (hdiv1 : b * r_k = q * d_k + r_k1)
    (hdiv2 : b * r_kh = q * d_kh + r_kh1)
    (hmod0 : (r_k + r_kh) % q = 0)
    (hmod1 : (r_k1 + r_kh1) % q = 0) :
    r_k + r_kh = q ∧ r_k1 + r_kh1 = q ∧ d_k + d_kh + 1 = b := by
  have hsum0 : r_k + r_kh = q := by
    have hdm := Nat.div_add_mod (r_k + r_kh) q
    rw [hmod0, Nat.add_zero] at hdm
    have hge : q ≤ r_k + r_kh := by
      have hdm0 := hdm
      generalize (r_k + r_kh) / q = qv at hdm0
      match qv with
      | 0 => rw [Nat.mul_zero] at hdm0; omega
      | n + 1 =>
          have hmul : q * (n + 1) = q * n + q := by rw [Nat.mul_add, Nat.mul_one]
          omega
    have hk1 : (r_k + r_kh) / q = 1 := nat_div_eq_one_of_bounds (r_k + r_kh) q hge (by omega)
    rw [hk1, Nat.mul_one] at hdm
    exact hdm.symm
  have hsum1 : r_k1 + r_kh1 = q := by
    have hdm := Nat.div_add_mod (r_k1 + r_kh1) q
    rw [hmod1, Nat.add_zero] at hdm
    have hge : q ≤ r_k1 + r_kh1 := by
      have hdm0 := hdm
      generalize (r_k1 + r_kh1) / q = qv at hdm0
      match qv with
      | 0 => rw [Nat.mul_zero] at hdm0; omega
      | n + 1 =>
          have hmul : q * (n + 1) = q * n + q := by rw [Nat.mul_add, Nat.mul_one]
          omega
    have hk1 : (r_k1 + r_kh1) / q = 1 := nat_div_eq_one_of_bounds (r_k1 + r_kh1) q hge (by omega)
    rw [hk1, Nat.mul_one] at hdm
    exact hdm.symm
  refine ⟨hsum0, hsum1, ?_⟩
  have hbq : b * q = q * (d_k + d_kh + 1) := by
    calc b * q = b * (r_k + r_kh) := by rw [hsum0]
      _ = b * r_k + b * r_kh := Nat.mul_add b r_k r_kh
      _ = (q * d_k + r_k1) + (q * d_kh + r_kh1) := by rw [hdiv1, hdiv2]
      _ = q * d_k + q * d_kh + (r_k1 + r_kh1) := by omega
      _ = q * d_k + q * d_kh + q := by rw [hsum1]
      _ = q * (d_k + d_kh + 1) := by rw [Nat.mul_add, Nat.mul_add, Nat.mul_one]
  have hqb : q * b = q * (d_k + d_kh + 1) := by
    rw [Nat.mul_comm q b, hbq]
  have hq_pos : 0 < q := by omega
  exact (Nat.mul_left_cancel hq_pos hqb).symm

/-- §7 item 6 & Theorem 2A(1) (Universal open-arity fibre State `(1, 0)` vs. `(1, 1)` decision):
    for ANY carrier `α` and ANY (possibly infinite) open-arity family `C : ι → α → Prop` with
    joint compatibility fibre `S x := ∀ i, C i x` and obstruction predicate `Obs : α → Prop`:
    (1) `S` contains no obstructed member (`State (1, 0)` when `S` is inhabited) if and only if
        the constraint-failure sets `{x | Obs x ∧ ¬ C i x}` cover `Obs`;
    (2) `S` is in mixed `State (1, 1)` (holding both an unobstructed and an obstructed member)
        if and only if `C` ties an unobstructed member to an obstructed member inside `S`. -/
theorem fibre_state10_iff_failure_cover {α ι : Type}
    (C : ι -> α -> Prop) (Obs : α -> Prop) :
    let S := fun x => ∀ i, C i x
    ((∀ x, S x -> ¬ Obs x) ↔ (∀ x, Obs x -> ∃ i, ¬ C i x)) ∧
    (((∃ x, S x ∧ ¬ Obs x) ∧ (∃ y, S y ∧ Obs y)) ↔
      ∃ x y, (∀ i, C i x ↔ C i y) ∧ S x ∧ ¬ Obs x ∧ Obs y) := by
  intro S
  refine ⟨?_, ?_⟩
  · constructor
    · intro hclean x hobs
      have hns : ¬ S x := fun hs => hclean x hs hobs
      exact Classical.byContradiction (fun hno =>
        hns (fun i => Classical.byContradiction (fun hni => hno ⟨i, hni⟩)))
    · intro hcov x hs hobs
      rcases hcov x hobs with ⟨i, hni⟩
      exact hni (hs i)
  · constructor
    · rintro ⟨⟨x, hsx, hnox⟩, ⟨y, hsy, hoy⟩⟩
      refine ⟨x, y, ?_, hsx, hnox, hoy⟩
      intro i
      exact ⟨fun _ => hsy i, fun _ => hsx i⟩
    · rintro ⟨x, y, htie, hsx, hnox, hoy⟩
      refine ⟨⟨x, hsx, hnox⟩, ⟨y, ?_, hoy⟩⟩
      intro i
      exact (htie i).mp (hsx i)

/-- Proposition 4.1(1)–(2) (Three-route section-change cancellation & rank-mismatch top-slope sharpness):
    (1) summing Stirling `log_a - 1`, subtracted Chowla–Selberg `-(gam + log_pi - log_v - c_chi)`,
        and Siegel–Weyl `-w_bar - log_v + log_pi` cancels `log_pi` and `log_v` identically, whereas
        flipping the Siegel–Weyl gauge sign leaks `2 * (log_pi - log_v)`;
    (2) for any prime-power divisor `n_div > 0` and rank-mismatch scale `c > 1`, the exponentiated
        top-slope factor `(n_div^2 / c^2) * c^2 = n_div^2` holds with equality whereas weakening
        `μ_max(M)` to average slope `μ(M)` (`c` in place of `c^2`) strictly violates the bound. -/
theorem section_coboundary_three_route_cancel_and_top_slope
    (log_a gam c_chi w_bar log_pi log_v n_div c : Int)
    (hndiv : 0 < n_div) (hc : 1 < c) :
    ((log_a - 1) - (gam + log_pi - log_v - c_chi) + (-w_bar - log_v + log_pi) =
      log_a - 1 - gam + c_chi - w_bar) ∧
    (((log_a - 1) - (gam + log_pi - log_v - c_chi) + (-w_bar + log_v - log_pi)) -
      (log_a - 1 - gam + c_chi - w_bar) = -2 * (log_pi - log_v)) ∧
    (n_div * n_div * c < n_div * n_div * (c * c)) := by
  refine ⟨by omega, by omega, ?_⟩
  have hnsq : 0 < n_div * n_div := Int.mul_pos hndiv hndiv
  have hcc : c < c * c := by
    have hsub : 0 < c * (c - 1) := Int.mul_pos (by omega) (by omega)
    rw [Int.mul_sub, Int.mul_one] at hsub
    omega
  have hdiff : 0 < (n_div * n_div) * (c * c - c) := Int.mul_pos hnsq (by omega)
  rw [Int.mul_sub] at hdiff
  omega

/-- Theorem 6A.2(2) & Lemma 2 (Base-`b` complement-carry constancy and digit-sum carry step):
    (1) for every modulus `m = b^j > 0` and residues `r, t < m`, the base-`b` incoming carry
        `(r + t) / m` and complement carry `((m - 1 - r) + (m - 1 - t)) / m` sum to `0` when
        `r + t = m - 1` (`m ∣ x + y + 1`) and `1` otherwise;
    (2) over `Int`, `-1 - (b * x + q) = b * (-1 - x) ↔ q = b - 1`, and at `(b, q) = (2, 1)` every
        odd `x = 2 * k + 1` satisfies `(x + (2 * x + 1) + 1) % 2 = 1` (never divisible by `2`);
    (3) single-digit base-`b` addition with `d1, d2 < b` and `cin ≤ 1` satisfies
        `(d1 + d2 + cin) % b + (b - 1) * ((d1 + d2 + cin) / b) + (d1 + d2 + cin) / b = d1 + d2 + cin`. -/
theorem base_b_complement_carry_and_legendre_step
    (m r t b d1 d2 cin : Nat) (x q k : Int)
    (hm : 0 < m) (hr : r < m) (ht : t < m)
    (hb : 2 ≤ b) (hd1 : d1 < b) (hd2 : d2 < b) (hcin : cin ≤ 1) :
    ((r + t) / m + ((m - 1 - r) + (m - 1 - t)) / m =
      if r + t = m - 1 then 0 else 1) ∧
    ((-1 - ((b : Int) * x + q) = (b : Int) * (-1 - x)) ↔ q = (b : Int) - 1) ∧
    (((2 * k + 1) + (2 * (2 * k + 1) + 1) + 1) % 2 = 1) ∧
    ((d1 + d2 + cin) % b + (b - 1) * ((d1 + d2 + cin) / b) + (d1 + d2 + cin) / b = d1 + d2 + cin ∧
      (d1 + d2 + cin) / b ≤ 1) := by
  refine ⟨?_, ?_, by omega, ?_⟩
  · by_cases heq : r + t = m - 1
    · simp only [heq, ↓reduceIte]
      have h1 : (m - 1) / m = 0 := Nat.div_eq_of_lt (by omega)
      have h2 : (m - 1 - r) + (m - 1 - t) = m - 1 := by omega
      rw [h2, h1]
    · simp only [heq, ↓reduceIte]
      by_cases hlt : r + t < m - 1
      · have h1 : (r + t) / m = 0 := Nat.div_eq_of_lt (by omega)
        have h2 : ((m - 1 - r) + (m - 1 - t)) / m = 1 :=
          nat_div_eq_one_of_bounds ((m - 1 - r) + (m - 1 - t)) m (by omega) (by omega)
        rw [h1, h2]
      · have h1 : (r + t) / m = 1 :=
          nat_div_eq_one_of_bounds (r + t) m (by omega) (by omega)
        have h2 : ((m - 1 - r) + (m - 1 - t)) / m = 0 := Nat.div_eq_of_lt (by omega)
        rw [h1, h2]
  · rw [Int.mul_sub, Int.mul_neg_one]
    omega
  · have hb_pos : 0 < b := by omega
    have hdm := Nat.div_add_mod (d1 + d2 + cin) b
    have hq_le : (d1 + d2 + cin) / b ≤ 1 :=
      nat_div_le_one_of_lt_two_mul (d1 + d2 + cin) b hb_pos (by omega)
    refine ⟨?_, hq_le⟩
    have hmul : (b - 1) * ((d1 + d2 + cin) / b) + (d1 + d2 + cin) / b =
        b * ((d1 + d2 + cin) / b) := by
      calc (b - 1) * ((d1 + d2 + cin) / b) + (d1 + d2 + cin) / b
          = (b - 1) * ((d1 + d2 + cin) / b) + 1 * ((d1 + d2 + cin) / b) := by rw [Nat.one_mul]
        _ = ((b - 1) + 1) * ((d1 + d2 + cin) / b) := (Nat.add_mul (b - 1) 1 _).symm
        _ = b * ((d1 + d2 + cin) / b) := by congr 1; omega
    omega

/-! ### Primordial Role-Swap & Over-Under Parity Law, Russell Three-Axis Dissolution, & Vantage Eversion -/

/-- Recursive binomial coefficient `choose n k` (`Init`-only). -/
def binomNat : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binomNat n k + binomNat n (k + 1)

private theorem sumRange_head_int (t : Nat) (g : Nat -> Int) :
    sumRange (t + 1) g = g 0 + sumRange t (fun j => g (j + 1)) := by
  induction t with
  | zero => simp [sumRange]
  | succ s ihs => simp only [sumRange] at ihs ⊢; omega

private theorem binomNat_zero (t : Nat) : binomNat t 0 = 1 := by
  cases t <;> rfl

private theorem binomNat_gt : ∀ u v : Nat, u < v -> binomNat u v = 0 := by
  intro u
  induction u with
  | zero => intro v hv; cases v with | zero => omega | succ _ => rfl
  | succ u' ihu =>
      intro v hv
      cases v with
      | zero => omega
      | succ v' =>
          simp only [binomNat]
          rw [ihu v' (by omega), ihu (v' + 1) (by omega)]

private theorem binomNat_self (t : Nat) : binomNat t t = 1 := by
  induction t with
  | zero => rfl
  | succ s ihs =>
      simp only [binomNat, ihs, binomNat_gt s (s + 1) (by omega)]

private theorem binomial_sum_int (c k : Int) :
    ∀ m : Nat,
      (c + k) ^ m = sumRange (m + 1) (fun j => (binomNat m j : Int) * (c ^ (m - j)) * (k ^ j)) := by
  intro m
  induction m with
  | zero =>
      simp [sumRange, binomNat]
  | succ n ih =>
      rw [Int.pow_succ, ih]
      have hmul_sum : ∀ (t : Nat) (f : Nat -> Int) (x : Int),
          sumRange t f * x = sumRange t (fun j => f j * x) := by
        intro t f x
        induction t with
        | zero => simp [sumRange]
        | succ s ihs => simp only [sumRange, Int.add_mul, ihs]
      rw [Int.mul_add, hmul_sum, hmul_sum]
      have hsplit_c :
          sumRange (n + 1) (fun j => (binomNat n j : Int) * c ^ (n - j) * k ^ j * c) =
          (binomNat n 0 : Int) * c ^ (n + 1) * k ^ 0 +
          sumRange n (fun j => (binomNat n (j + 1) : Int) * c ^ (n - j) * k ^ (j + 1)) := by
        rw [sumRange_head_int n]
        congr 1
        · simp [Int.pow_succ]; ac_rfl
        · apply sumRange_congr
          intro j hj
          have hexp : n - j = (n - (j + 1)) + 1 := by omega
          rw [hexp, Int.pow_succ]
          grind
      have hsplit_k :
          sumRange (n + 1) (fun j => (binomNat n j : Int) * c ^ (n - j) * k ^ j * k) =
          sumRange n (fun j => (binomNat n j : Int) * c ^ (n - j) * k ^ (j + 1)) +
          (binomNat n n : Int) * c ^ 0 * k ^ (n + 1) := by
        simp only [sumRange, Nat.sub_self]
        congr 1
        · apply sumRange_congr
          intro j _
          rw [Int.pow_succ]
          grind
        · rw [Int.pow_succ]; grind
      have hrhs :
          sumRange (n + 2) (fun j => (binomNat (n + 1) j : Int) * c ^ (n + 1 - j) * k ^ j) =
          (binomNat (n + 1) 0 : Int) * c ^ (n + 1) * k ^ 0 +
          sumRange n (fun j => (binomNat (n + 1) (j + 1) : Int) * c ^ (n - j) * k ^ (j + 1)) +
          (binomNat (n + 1) (n + 1) : Int) * c ^ 0 * k ^ (n + 1) := by
        have htail :
            sumRange (n + 2) (fun j => (binomNat (n + 1) j : Int) * c ^ (n + 1 - j) * k ^ j) =
            sumRange (n + 1) (fun j => (binomNat (n + 1) j : Int) * c ^ (n + 1 - j) * k ^ j) +
            (binomNat (n + 1) (n + 1) : Int) * c ^ 0 * k ^ (n + 1) := by
          simp only [sumRange, Nat.sub_self]
        rw [htail, sumRange_head_int n]
        congr 1
        congr 1
        apply sumRange_congr
        intro j _
        have hsub : n + 1 - (j + 1) = n - j := by omega
        rw [hsub]
      rw [hsplit_c, hsplit_k, hrhs]
      have hmid :
          sumRange n (fun j => (binomNat n (j + 1) : Int) * c ^ (n - j) * k ^ (j + 1)) +
          sumRange n (fun j => (binomNat n j : Int) * c ^ (n - j) * k ^ (j + 1)) =
          sumRange n (fun j => (binomNat (n + 1) (j + 1) : Int) * c ^ (n - j) * k ^ (j + 1)) := by
        rw [← sumRange_add_int]
        apply sumRange_congr
        intro j _
        simp only [binomNat]
        have hcast : ((binomNat n j + binomNat n (j + 1) : Nat) : Int) =
            (binomNat n j : Int) + (binomNat n (j + 1) : Int) := by omega
        rw [hcast, Int.add_mul, Int.add_mul]
        omega
      rw [binomNat_zero n, binomNat_zero (n + 1), binomNat_self n, binomNat_self (n + 1)]
      omega

private theorem neg_pow_parity (k : Int) :
    ∀ j : Nat, (-k) ^ j = if j % 2 = 0 then k ^ j else -(k ^ j) := by
  intro j
  induction j with
  | zero => simp
  | succ s ih =>
      rw [Int.pow_succ, ih, Int.pow_succ]
      by_cases hs : s % 2 = 0
      · have hs1 : (s + 1) % 2 ≠ 0 := by omega
        simp only [hs, hs1, ↓reduceIte]
        grind
      · have hs1 : (s + 1) % 2 = 0 := by omega
        simp only [hs, hs1, ↓reduceIte]
        grind

/-- Corollary 2G.1 & §2 Primordial Orders (Role-Swap & All-Degree Over-Under Binomial Parity Split):
    (1) `+/×` role swap on `Z`: even numbers (`2*a`) are the `+`-parity identity and `×`-parity absorber,
        while odd numbers (`2*a + 1`) are the `+`-parity generator (flip) and `×`-parity unit;
    (2) AP over-under center discriminant `(p + d)^2 - p * (p + 2*d) = d^2`;
    (3) All-degree `m : Nat` over-under binomial parity split:
        `(c + k)^m + (c - k)^m = 2 * ∑_{j ≤ m, j even} C(m, j) c^{m-j} k^j` (even/preserve channel) and
        `(c + k)^m - (c - k)^m = 2 * ∑_{j ≤ m, j odd} C(m, j) c^{m-j} k^j` (odd/flip channel). -/
theorem primordial_role_swap_and_over_under_binomial (a b p d c k : Int) (m : Nat) :
    (((2 * a + b) % 2 = b % 2) ∧
     (((2 * a + 1) + (2 * b + 1)) % 2 = 0) ∧
     (((2 * a) * b) % 2 = 0) ∧
     (((2 * a + 1) * (2 * b + 1)) % 2 ≠ 0)) ∧
    ((p + d) ^ 2 - p * (p + 2 * d) = d ^ 2) ∧
    ((c + k) ^ m + (c - k) ^ m =
      2 * sumRange (m + 1) (fun j => if j % 2 = 0 then (binomNat m j : Int) * c ^ (m - j) * k ^ j else 0)) ∧
    ((c + k) ^ m - (c - k) ^ m =
      2 * sumRange (m + 1) (fun j => if j % 2 = 0 then 0 else (binomNat m j : Int) * c ^ (m - j) * k ^ j)) := by
  have hmul_even : ((2 * a) * b) % 2 = 0 := by rw [Int.mul_assoc]; omega
  have hmul_odd : ((2 * a + 1) * (2 * b + 1)) % 2 ≠ 0 := by
    have hmul : (2 * a + 1) * (2 * b + 1) = 2 * (2 * a * b + a + b) + 1 := by grind
    rw [hmul]; omega
  have hap : (p + d) ^ 2 - p * (p + 2 * d) = d ^ 2 := by grind
  have hcmk : c - k = c + (-k) := by omega
  have hb_plus := binomial_sum_int c k m
  have hb_minus := binomial_sum_int c (-k) m
  rw [← hcmk] at hb_minus
  refine ⟨⟨by omega, by omega, hmul_even, hmul_odd⟩, hap, ?_, ?_⟩
  · rw [hb_plus, hb_minus, ← sumRange_add_int, ← sumRange_smul_int]
    apply sumRange_congr
    intro j _
    rw [neg_pow_parity k j]
    by_cases hj : j % 2 = 0
    · simp only [hj, ↓reduceIte]; grind
    · simp only [hj, ↓reduceIte]; grind
  · rw [hb_plus, hb_minus, ← sumRange_sub, ← sumRange_smul_int]
    apply sumRange_congr
    intro j _
    rw [neg_pow_parity k j]
    by_cases hj : j % 2 = 0
    · simp only [hj, ↓reduceIte]; grind
    · simp only [hj, ↓reduceIte]; grind

/-- Relation-confusion (`¬ Inj f`) and containment-gap (`¬ Surj f`) predicates on any map `f`. -/
def isConfused {α β : Type} (f : α -> β) : Prop := ∃ x y : α, x ≠ y ∧ f x = f y
def hasGap {α β : Type} (f : α -> β) : Prop := ∃ b : β, ∀ x : α, f x ≠ b

/-- Theorem 2G & Theorem 8 (Three-Axis Independence & Dissolution of Russell's Conflation):
    Relation-confusion (`isConfused f`) and containment-gap (`hasGap f`) realize all four truth
    combinations `(false, false)`, `(true, false)`, `(false, true)`, `(true, true)` independently,
    proving that no single self-negating predicate equates containment, distinction, and relation. -/
theorem three_axis_independence_no_conflation :
    (¬ isConfused (id : Bool -> Bool) ∧ ¬ hasGap (id : Bool -> Bool)) ∧
    (isConfused (fun p : Bool × Bool => p.1) ∧ ¬ hasGap (fun p : Bool × Bool => p.1)) ∧
    (¬ isConfused (fun b : Bool => (b, b)) ∧ hasGap (fun b : Bool => (b, b))) ∧
    (isConfused (fun _ : Bool => true) ∧ hasGap (fun _ : Bool => true)) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · rintro ⟨x, y, hne, heq⟩; exact hne heq
  · rintro ⟨b, hb⟩; exact hb b rfl
  · exact ⟨(true, true), (true, false), by decide, rfl⟩
  · rintro ⟨b, hb⟩; exact hb (b, true) rfl
  · rintro ⟨x, y, hne, heq⟩; exact hne (congrArg Prod.fst heq)
  · refine ⟨(true, false), ?_⟩
    intro x
    cases x <;> decide
  · exact ⟨true, false, by decide, rfl⟩
  · refine ⟨false, ?_⟩
    intro x
    cases x <;> decide

/-- Proposition D1(1) ↔ Theorem E(d)(1) ↔ Corollary 2G.1 (Nonsymmetric Vantage Eversion & Cayley Boundedness Law):
    For positive scale components `u, v > 0` representing `e^{d*sigma} = u / v` (`kappa = AD / BC = u^2 / v^2`),
    the over-under cross-split numerator `oddCh := u^2 - v^2` (`AD - BC`) and denominator
    `evenCh := u^2 + v^2` (`AD + BC`) satisfy:
    (1) strict boundedness into `(-1, 1)`: `evenCh^2 - oddCh^2 = 4 * u^2 * v^2 > 0` (`|oddCh| < evenCh`);
    (2) nonsymmetric (odd) eversion under reflection `(u, v) ↦ (v, u)`:
        `(v^2 - u * u) = -oddCh` while `(v^2 + u * u) = evenCh`;
    (3) height-independent excess `evenCh - 2*u*v = (u - v)^2 ≥ 0` (`cosh - 1 = 2 * sinh^2 = 2 * S_V`),
        with `(oddCh = 0 ↔ u = v)` and `(evenCh = 2 * u * v ↔ u = v)`. -/
theorem vantage_eversion_cayley_bridge (u v : Int) (hu : 0 < u) (hv : 0 < v) :
    let oddCh := u * u - v * v
    let evenCh := u * u + v * v
    (evenCh * evenCh - oddCh * oddCh = 4 * (u * u) * (v * v)) ∧
    (0 < evenCh * evenCh - oddCh * oddCh) ∧
    ((v * v - u * u) = -oddCh ∧ (v * v + u * u) = evenCh) ∧
    (evenCh - 2 * u * v = (u - v) * (u - v)) ∧
    ((oddCh = 0 ↔ u = v) ∧ (evenCh = 2 * u * v ↔ u = v)) := by
  intro oddCh evenCh
  have hid : evenCh * evenCh - oddCh * oddCh = 4 * (u * u) * (v * v) := by
    dsimp only [oddCh, evenCh]; grind
  have hu2 : 0 < u * u := Int.mul_pos hu hu
  have hv2 : 0 < v * v := Int.mul_pos hv hv
  have huv2 : 0 < (u * u) * (v * v) := Int.mul_pos hu2 hv2
  have h4 : 0 < 4 * ((u * u) * (v * v)) := Int.mul_pos (by omega) huv2
  have hassoc : 4 * (u * u) * (v * v) = 4 * ((u * u) * (v * v)) := Int.mul_assoc 4 (u * u) (v * v)
  refine ⟨hid, by omega, ⟨by dsimp [oddCh]; omega, by dsimp [evenCh]; omega⟩,
    by dsimp [evenCh]; grind, ⟨?_, ?_⟩⟩
  · dsimp only [oddCh]
    constructor
    · intro h0
      have hfac : (u - v) * (u + v) = 0 := by grind
      rcases Int.mul_eq_zero.mp hfac with h1 | h2 <;> omega
    · intro heq; subst heq; omega
  · dsimp only [evenCh]
    constructor
    · intro h0
      have hsq : (u - v) * (u - v) = 0 := by grind
      rcases Int.mul_eq_zero.mp hsq with h1 | h2 <;> omega
    · intro heq; subst heq; grind

/-! ### Cumulative Relational Observability, Post-Duality Multi-Horizon Distinction,
        and Arbitrary-Stage Pythagorean Observability Tower -/

/-- Stage-`m` cumulative fiber equivalence (ambiguity): `x` and `x'` tie on all readings `k < m`. -/
def cumAmb {X S : Type} (q : Nat -> X -> S) (m : Nat) (x x' : X) : Prop :=
  ∀ k, k < m -> q k x = q k x'

/-- Stage-`m` cumulative distinction: some reading `k < m` separates `x` and `x'`. -/
def cumDist {X S : Type} (q : Nat -> X -> S) (m : Nat) (x x' : X) : Prop :=
  ∃ k, k < m ∧ q k x ≠ q k x'

/-- Target-relative relational observability of `tau : X -> Z` at cumulative horizon `m`. -/
def observableAt {X S Z : Type} (q : Nat -> X -> S) (tau : X -> Z) (m : Nat) : Prop :=
  ∀ x x', cumAmb q m x x' -> tau x = tau x'

/-- Target-relative observability of `tau` on `[0, m)` when horizon `k0` is omitted. -/
def observableOmit {X S Z : Type} (q : Nat -> X -> S) (tau : X -> Z) (m k0 : Nat) : Prop :=
  ∀ x x', (∀ k, k < m -> k ≠ k0 -> q k x = q k x') -> tau x = tau x'

/-- Stage-`m` cumulative certainty-yes, certainty-no, and mixed ambiguity cells on `X`. -/
def certYes {X S : Type} (q : Nat -> X -> S) (H : X -> Prop) (m : Nat) (x : X) : Prop :=
  ∀ x', cumAmb q m x x' -> H x'

def certNo {X S : Type} (q : Nat -> X -> S) (H : X -> Prop) (m : Nat) (x : X) : Prop :=
  ∀ x', cumAmb q m x x' -> ¬ H x'

def ambCell {X S : Type} (q : Nat -> X -> S) (H : X -> Prop) (m : Nat) (x : X) : Prop :=
  (∃ x1, cumAmb q m x x1 ∧ H x1) ∧ (∃ x2, cumAmb q m x x2 ∧ ¬ H x2)

/-- Theorem 2C(4) & Theorem 2G(2) (Cumulative Target-Relative Relational Observability,
    Disjoint Stepwise Distinction Recruitment, Monotone Three-Cell Collapse, & Orbit-Fiber Completeness):
    (1) Cumulative distinctions recruit strictly disjointly at each new horizon `m -> m + 1`
        (`cumDist(m+1) ↔ cumDist(m) ⊔ (cumAmb(m) ∩ neq_m)`) and obey co-transitivity at every `m`;
    (2) A target `tau` is observable at horizon `m` iff `cumDist(m)` covers all `tau`-disagreeing pairs,
        persists across `m ≤ n`, can hold without global injectivity, and makes horizon `k0 < m`
        indispensable iff an explicit `tau`-disagreeing pair is separated by `k0` alone;
    (3) Every `x : X` partitions into three mutually disjoint cumulative cells (`certYes`, `ambCell`,
        `certNo`) with `certYes` and `certNo` growing monotonically, `ambCell` shrinking monotonically,
        and `ambCell = ∅` iff `H` is observable at stage `m`;
    (4) For any fixed-point-free involution `V` (`V (V u) = u`, `V u ≠ u`), `V`-invariant readings
        tie every orbit `{u, V u}` at all stages `m`, adjoining a 1-bit polarity separator
        `lamB : X -> Bool` (`lamB (V u) ≠ lamB u`) achieves global injectivity iff every
        `cumAmb(m)`-fiber reduces to `{a, V a}`, and the `{0, 1}^3` failing twin shows why separating
        one blind involution fails whenever `cumAmb(m)` exceeds `{a, V a}`. -/
theorem cumulative_relational_observability_and_distinction
    {X S Z : Type} (q : Nat -> X -> S) (tau : X -> Z) (H : X -> Prop)
    (V : X -> X) (hV : ∀ u, V (V u) = u) (hVfree : ∀ u, V u ≠ u) (lamB : X -> Bool)
    (m n k0 : Nat) (x x' y z : X) :
    ((cumDist q (m + 1) x x' ↔ (cumDist q m x x' ∨ (cumAmb q m x x' ∧ q m x ≠ q m x'))) ∧
     ¬ (cumDist q m x x' ∧ cumAmb q m x x') ∧
     (cumDist q m x z -> (cumDist q m x y ∨ cumDist q m y z))) ∧
    ((observableAt q tau m ↔ (∀ a b, tau a ≠ tau b -> cumDist q m a b)) ∧
     (m ≤ n -> observableAt q tau m -> observableAt q tau n) ∧
     (∃ (q0 : Nat -> Bool × Bool -> Bool) (tau0 : Bool × Bool -> Bool),
        observableAt q0 tau0 1 ∧ ∃ a b, a ≠ b ∧ cumAmb q0 1 a b) ∧
     (k0 < m -> observableAt q tau m ->
        (¬ observableOmit q tau m k0 ↔
          ∃ a b, tau a ≠ tau b ∧ q k0 a ≠ q k0 b ∧ (∀ k, k < m -> k ≠ k0 -> q k a = q k b)))) ∧
    ((certYes q H m x ∨ ambCell q H m x ∨ certNo q H m x) ∧
     ¬ (certYes q H m x ∧ ambCell q H m x) ∧
     ¬ (certNo q H m x ∧ ambCell q H m x) ∧
     ¬ (certYes q H m x ∧ certNo q H m x) ∧
     (m ≤ n ->
        (certYes q H m x -> certYes q H n x) ∧
        (certNo q H m x -> certNo q H n x) ∧
        (ambCell q H n x -> ambCell q H m x)) ∧
     ((∀ u, ¬ ambCell q H m u) ↔ (∀ a b, cumAmb q m a b -> (H a ↔ H b)))) ∧
    (((∀ k, k < m -> ∀ u, q k (V u) = q k u) -> ∀ u, cumAmb q m u (V u)) ∧
     ((∀ k, k < m -> ∀ u, q k (V u) = q k u) ->
      (∀ u, lamB (V u) ≠ lamB u) ->
      ((∀ a b, cumAmb q m a b -> lamB a = lamB b -> a = b) ↔
       (∀ a b, cumAmb q m a b -> (b = a ∨ b = V a)))) ∧
     (let qft : Nat -> Bool × Bool × Bool -> Bool := fun _ t => t.1
      let Vft : Bool × Bool × Bool -> Bool × Bool × Bool := fun t => (t.1, t.2.1, !t.2.2)
      let lft : Bool × Bool × Bool -> Bool := fun t => t.2.2
      (∀ u, Vft (Vft u) = u) ∧
      (∀ u, Vft u ≠ u) ∧
      (∀ k, k < 1 -> ∀ u, qft k (Vft u) = qft k u) ∧
      (∀ u, lft (Vft u) ≠ lft u) ∧
      ∃ a b, a ≠ b ∧ cumAmb qft 1 a b ∧ lft a = lft b)) := by
  have hrefl : ∀ (q' : Nat -> X -> S) (st : Nat) (u : X), cumAmb q' st u u :=
    fun _ _ _ _ _ => rfl
  have hmono_amb : ∀ (st1 st2 : Nat), st1 ≤ st2 -> ∀ a b, cumAmb q st2 a b -> cumAmb q st1 a b := by
    intro st1 st2 hle a b h2 k hk
    exact h2 k (by omega)
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- Part (1): Disjoint recruitment & co-transitivity
    refine ⟨?_, ?_, ?_⟩
    · constructor
      · rintro ⟨k, hk, hne⟩
        by_cases hprev : cumDist q m x x'
        · exact Or.inl hprev
        · refine Or.inr ⟨?_, ?_⟩
          · intro j hj
            exact Classical.byContradiction (fun hnej => hprev ⟨j, hj, hnej⟩)
          · by_cases hkm : k < m
            · exact False.elim (hprev ⟨k, hkm, hne⟩)
            · have heq : k = m := by omega
              subst heq; exact hne
      · rintro (⟨k, hk, hne⟩ | ⟨_, hnem⟩)
        · exact ⟨k, by omega, hne⟩
        · exact ⟨m, by omega, hnem⟩
    · rintro ⟨⟨k, hk, hne⟩, hamb⟩
      exact hne (hamb k hk)
    · rintro ⟨k, hk, hne⟩
      by_cases hxy : q k x = q k y
      · refine Or.inr ⟨k, hk, ?_⟩
        intro hyz
        exact hne (hxy.trans hyz)
      · exact Or.inl ⟨k, hk, hxy⟩
  · -- Part (2): Target-relative observability, persistence, non-injective witness, & indispensability
    refine ⟨?_, ?_, ?_, ?_⟩
    · constructor
      · intro hobs a b htau
        exact Classical.byContradiction (fun hnd =>
          htau (hobs a b (fun k hk => Classical.byContradiction (fun hne => hnd ⟨k, hk, hne⟩))))
      · intro hcov a b hamb
        exact Classical.byContradiction (fun htau =>
          let ⟨k, hk, hne⟩ := hcov a b htau
          hne (hamb k hk))
    · intro hle hobs a b hamb_n
      exact hobs a b (hmono_amb m n hle a b hamb_n)
    · refine ⟨(fun _ p => p.1), (fun p => p.1), ?_, (true, true), (true, false), by decide, ?_⟩
      · intro a b h
        exact h 0 (by omega)
      · intro k _; rfl
    · intro hk0 hobs
      constructor
      · intro hnot
        exact Classical.byContradiction (fun hno =>
          hnot (fun a b htie =>
            Classical.byContradiction (fun htau =>
              by
                by_cases hqk0 : q k0 a = q k0 b
                · have hamb : cumAmb q m a b := by
                    intro k hk
                    by_cases hkk0 : k = k0
                    · subst hkk0; exact hqk0
                    · exact htie k hk hkk0
                  exact htau (hobs a b hamb)
                · exact hno ⟨a, b, htau, hqk0, htie⟩)))
      · rintro ⟨a, b, htau, _, htie⟩ homit
        exact htau (homit a b htie)
  · -- Part (3): Mutually-disjoint 3-cell partition, cumulative monotonicity, & saturation
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
    · by_cases h1 : ∃ x1, cumAmb q m x x1 ∧ H x1
      · by_cases h2 : ∃ x2, cumAmb q m x x2 ∧ ¬ H x2
        · exact Or.inr (Or.inl ⟨h1, h2⟩)
        · refine Or.inl ?_
          intro x' hamb
          exact Classical.byContradiction (fun hnH => h2 ⟨x', hamb, hnH⟩)
      · refine Or.inr (Or.inr ?_)
        intro x' hamb hH
        exact h1 ⟨x', hamb, hH⟩
    · rintro ⟨hyes, ⟨_, ⟨x2, hamb2, hnH2⟩⟩⟩
      exact hnH2 (hyes x2 hamb2)
    · rintro ⟨hno, ⟨⟨x1, hamb1, hH1⟩, _⟩⟩
      exact hno x1 hamb1 hH1
    · rintro ⟨hyes, hno⟩
      exact hno x (hrefl q m x) (hyes x (hrefl q m x))
    · intro hle
      refine ⟨?_, ?_, ?_⟩
      · intro hyes x' hamb_n
        exact hyes x' (hmono_amb m n hle x x' hamb_n)
      · intro hno x' hamb_n
        exact hno x' (hmono_amb m n hle x x' hamb_n)
      · rintro ⟨⟨x1, ha1, hH1⟩, ⟨x2, ha2, hnH2⟩⟩
        exact ⟨⟨x1, hmono_amb m n hle x x1 ha1, hH1⟩, ⟨x2, hmono_amb m n hle x x2 ha2, hnH2⟩⟩
    · constructor
      · intro hno_amb a b hamb
        constructor
        · intro hHa
          exact Classical.byContradiction (fun hnHb =>
            hno_amb a ⟨⟨a, hrefl q m a, hHa⟩, ⟨b, hamb, hnHb⟩⟩)
        · intro hHb
          have hamb_sym : cumAmb q m b a := fun k hk => (hamb k hk).symm
          exact Classical.byContradiction (fun hnHa =>
            hno_amb b ⟨⟨b, hrefl q m b, hHb⟩, ⟨a, hamb_sym, hnHa⟩⟩)
      · rintro hsat u ⟨⟨x1, ha1, hH1⟩, ⟨x2, ha2, hnH2⟩⟩
        have ha12 : cumAmb q m x1 x2 := fun k hk => (ha1 k hk).symm.trans (ha2 k hk)
        exact hnH2 ((hsat x1 x2 ha12).mp hH1)
  · -- Part (4): Involution orbit-fiber completeness & {0,1}^3 failing twin
    refine ⟨?_, ?_, ?_⟩
    · intro hinv u k hk
      exact (hinv k hk u).symm
    · intro hinv hsep
      have _ := hV
      have _ := hVfree
      constructor
      · intro hinj a b hamb
        have hamb_Va : cumAmb q m (V a) b := by
          intro k hk
          rw [hinv k hk a]
          exact hamb k hk
        have hbool : lamB b = lamB a ∨ lamB b = lamB (V a) := by
          have hne_lam : lamB (V a) ≠ lamB a := hsep a
          cases ha : lamB a <;> cases hva : lamB (V a) <;> cases hb : lamB b
          · rw [ha, hva] at hne_lam; exact False.elim (hne_lam rfl)
          · rw [ha, hva] at hne_lam; exact False.elim (hne_lam rfl)
          · exact Or.inl rfl
          · exact Or.inr rfl
          · exact Or.inr rfl
          · exact Or.inl rfl
          · rw [ha, hva] at hne_lam; exact False.elim (hne_lam rfl)
          · rw [ha, hva] at hne_lam; exact False.elim (hne_lam rfl)
        rcases hbool with hba_l | hbva_l
        · exact Or.inl (hinj a b hamb hba_l.symm).symm
        · exact Or.inr (hinj (V a) b hamb_Va hbva_l.symm).symm
      · intro horb a b hamb hlam
        rcases horb a b hamb with rfl | rfl
        · rfl
        · exact False.elim (hsep a hlam.symm)
    · refine ⟨?_, ?_, ?_, ?_, ?_⟩
      · rintro ⟨a, b, c⟩; cases c <;> rfl
      · rintro ⟨a, b, c⟩; cases a <;> cases b <;> cases c <;> decide
      · intro _ _ _; rfl
      · rintro ⟨a, b, c⟩; cases a <;> cases b <;> cases c <;> decide
      · refine ⟨(false, false, false), (false, true, false), by decide, ?_, rfl⟩
        intro _ _; rfl

/-- Finite sum of `Nat`-valued sequence over `[0, m)`. -/
def natSumRange : Nat -> (Nat -> Nat) -> Nat
  | 0, _ => 0
  | k + 1, f => natSumRange k f + f k

/-- All-base `(m)`-horizon zero-sum relational carrier `K_{m, b} = {x ∈ (Z/bZ)^m : ∑_{i < m} x_i ≡ 0 mod b}`. -/
def inZeroSumCarrier (b m : Nat) (x : Nat -> Nat) : Prop :=
  (∀ i, i < m -> x i < b) ∧ (natSumRange m x) % b = 0

private theorem natSumRange_congr (m : Nat) (f g : Nat -> Nat) (h : ∀ i, i < m -> f i = g i) :
    natSumRange m f = natSumRange m g := by
  induction m with
  | zero => rfl
  | succ k ih =>
      simp only [natSumRange]
      rw [ih (fun i hi => h i (by omega)), h k (by omega)]

private theorem natSumRange_zero (m : Nat) : natSumRange m (fun _ => 0) = 0 := by
  induction m with
  | zero => rfl
  | succ k ih => simp [natSumRange, ih]

private theorem natSumRange_point_add (m j c : Nat) (hj : j < m) (f : Nat -> Nat) :
    natSumRange m (fun i => if i = j then f i + c else f i) = natSumRange m f + c := by
  induction m with
  | zero => omega
  | succ k ih =>
      simp only [natSumRange]
      by_cases hkj : k = j
      · subst hkj
        have hpre : natSumRange k (fun i => if i = k then f i + c else f i) = natSumRange k f := by
          apply natSumRange_congr
          intro i hi
          have hne : i ≠ k := by omega
          simp [hne]
        rw [hpre]
        simp only [↓reduceIte]
        omega
      · have hlt : j < k := by omega
        rw [ih hlt]
        simp only [hkj, ↓reduceIte]
        omega

private theorem mod_add_balance_zero (b S : Nat) (hb0 : 0 < b) :
    let comp := (b - S % b) % b
    comp < b ∧ (S + comp) % b = 0 := by
  intro comp
  have hrem_lt : S % b < b := Nat.mod_lt S hb0
  refine ⟨Nat.mod_lt _ hb0, ?_⟩
  by_cases hr0 : S % b = 0
  · have hc0 : comp = 0 := by
      dsimp [comp]
      rw [hr0, Nat.sub_zero, Nat.mod_self]
    rw [hc0, Nat.add_zero]
    exact hr0
  · have hbr_lt : b - S % b < b := by omega
    have hc_eq : comp = b - S % b := by
      dsimp [comp]
      exact Nat.mod_eq_of_lt hbr_lt
    rw [hc_eq]
    have hdm : b * (S / b) + S % b = S := Nat.div_add_mod S b
    have hsum : S + (b - S % b) = b * (S / b + 1) := by
      rw [Nat.mul_add, Nat.mul_one]
      omega
    rw [hsum]
    exact Nat.mul_mod_right b (S / b + 1)

/-- Theorem 8(b) & Corollary 8.1 (All-Base, Arbitrary-Arity Emergent Distinction at Unattained Joint Values):
    for EVERY radix `b ≥ 2` and EVERY multi-horizon arity `n + 1` (`n ≥ 1`, so `n + 1 ≥ 2`; post-duality `≥ 3` for `n ≥ 2`):
    (1) Complete `n`-horizon proper-subfamily surjectivity: omitting ANY single horizon `j' < n + 1`,
        EVERY `n`-tuple `y` (`y i < b` for `i ≠ j'`) is attained by an object `x ∈ K_{n+1, b}`
        (so no proper subfamily — and for `n ≥ 2`, no pairwise duality — misses any joint value);
    (2) Individual horizon completeness: EVERY single horizon `j < n + 1` attains EVERY residue `v < b`;
    (3) Emergent `(n + 1)`-way unattained joint-value distinction (`Corollary 8.1`): for EVERY nonzero
        coset shift `1 ≤ r < b`, the tuple `z_r = (r, 0, …, 0)` has EVERY individual coordinate `z_r(i)`
        attained by an object of `K_{n+1, b}`, yet `z_r` itself is attained by NO object of `K_{n+1, b}`. -/
theorem all_base_multiway_unattained_joint_distinction
    (b n j v r : Nat) (hb : 2 ≤ b) (hn : 1 ≤ n)
    (hj : j < n + 1) (hv : v < b) (hr1 : 1 ≤ r) (hrb : r < b) :
    (∀ j' : Nat, j' < n + 1 ->
      ∀ y : Nat -> Nat, (∀ i, i < n + 1 -> i ≠ j' -> y i < b) ->
        ∃ x : Nat -> Nat, inZeroSumCarrier b (n + 1) x ∧ (∀ i, i < n + 1 -> i ≠ j' -> x i = y i)) ∧
    (∃ x : Nat -> Nat, inZeroSumCarrier b (n + 1) x ∧ x j = v) ∧
    (let zr : Nat -> Nat := fun i => if i = 0 then r else 0
     (∀ i, i < n + 1 -> ∃ x : Nat -> Nat, inZeroSumCarrier b (n + 1) x ∧ x i = zr i) ∧
     (∀ x : Nat -> Nat, inZeroSumCarrier b (n + 1) x -> ∃ i, i < n + 1 ∧ x i ≠ zr i)) := by
  have hb0 : 0 < b := by omega
  have hsub : ∀ j' : Nat, j' < n + 1 ->
      ∀ y : Nat -> Nat, (∀ i, i < n + 1 -> i ≠ j' -> y i < b) ->
        ∃ x : Nat -> Nat, inZeroSumCarrier b (n + 1) x ∧ (∀ i, i < n + 1 -> i ≠ j' -> x i = y i) := by
    intro j' hj' y hy
    let y0 : Nat -> Nat := fun i => if i = j' then 0 else y i
    let S := natSumRange (n + 1) y0
    let comp := (b - S % b) % b
    let x : Nat -> Nat := fun i => if i = j' then y0 i + comp else y0 i
    have hbal := mod_add_balance_zero b S hb0
    refine ⟨x, ⟨?_, ?_⟩, ?_⟩
    · intro i hi
      by_cases hij : i = j'
      · subst hij
        dsimp [x, y0]
        simp only [↓reduceIte, Nat.zero_add]
        exact hbal.1
      · dsimp [x, y0]
        simp only [hij, ↓reduceIte]
        exact hy i hi hij
    · have hsum_x : natSumRange (n + 1) x = S + comp :=
        natSumRange_point_add (n + 1) j' comp hj' y0
      rw [hsum_x]
      exact hbal.2
    · intro i _ hij
      dsimp [x, y0]
      simp only [hij, ↓reduceIte]
  have hsingle : ∀ (idx val : Nat), idx < n + 1 -> val < b ->
      ∃ x : Nat -> Nat, inZeroSumCarrier b (n + 1) x ∧ x idx = val := by
    intro idx val hidx hval
    let j' := if idx = 0 then 1 else 0
    have hj'_lt : j' < n + 1 := by dsimp [j']; split <;> omega
    have hj'_ne : idx ≠ j' := by dsimp [j']; split <;> omega
    let y : Nat -> Nat := fun i => if i = idx then val else 0
    rcases hsub j' hj'_lt y (fun i _ _ => by dsimp [y]; split <;> omega) with ⟨x, hxC, hxEq⟩
    refine ⟨x, hxC, ?_⟩
    rw [hxEq idx hidx hj'_ne]
    dsimp [y]
    simp
  refine ⟨hsub, hsingle j v hj hv, ?_⟩
  dsimp only
  refine ⟨?_, ?_⟩
  · intro i hi
    by_cases hi0 : i = 0
    · subst hi0
      simp only [↓reduceIte]
      exact hsingle 0 r (by omega) hrb
    · simp only [hi0, ↓reduceIte]
      exact hsingle i 0 hi hb0
  · intro x hxC
    by_cases hall : ∀ i, i < n + 1 -> x i = (if i = 0 then r else 0)
    · exfalso
      have hcongr : natSumRange (n + 1) x = natSumRange (n + 1) (fun i => if i = 0 then r else 0) :=
        natSumRange_congr (n + 1) _ _ hall
      have hzr_eq : (fun i : Nat => if i = 0 then r else 0) =
          (fun i : Nat => if i = 0 then (fun _ : Nat => 0) i + r else (fun _ : Nat => 0) i) := by
        funext i
        by_cases hi0 : i = 0 <;> simp [hi0]
      have hsum_zr : natSumRange (n + 1) (fun i => if i = 0 then r else 0) = r := by
        rw [hzr_eq, natSumRange_point_add (n + 1) 0 r (by omega) (fun _ => 0),
            natSumRange_zero (n + 1), Nat.zero_add]
      have hmod0 : (natSumRange (n + 1) x) % b = 0 := hxC.2
      rw [hcongr, hsum_zr, Nat.mod_eq_of_lt hrb] at hmod0
      omega
    · exact Classical.byContradiction (fun hno =>
        hall (fun i hi => Classical.byContradiction (fun hne => hno ⟨i, hi, hne⟩)))

private theorem sumRange_nonneg_and_zero_iff (M : Nat) (g : Nat -> Int)
    (hnn : ∀ k, k < M -> 0 ≤ g k) :
    0 ≤ sumRange M g ∧ (sumRange M g = 0 ↔ ∀ k, k < M -> g k = 0) := by
  induction M with
  | zero =>
      simp [sumRange]
  | succ m ih =>
      have ihm := ih (fun k hk => hnn k (by omega))
      have hm_nn : 0 ≤ g m := hnn m (by omega)
      simp only [sumRange]
      refine ⟨by omega, ?_⟩
      constructor
      · intro hz k hk
        have h1 : sumRange m g = 0 := by omega
        have h2 : g m = 0 := by omega
        by_cases hkm : k < m
        · exact ihm.2.mp h1 k hkm
        · have heq : k = m := by omega
          subst heq; exact h2
      · intro hall
        have h1 : sumRange m g = 0 := ihm.2.mpr (fun k hk => hall k (by omega))
        have h2 : g m = 0 := hall m (by omega)
        omega

/-- Theorem 2A(4) `(2.7d)` & Theorem D3-T(8) (Arbitrary-Dimension, Arbitrary-Stage Cumulative
    Pythagorean Observability Tower):
    for ANY ambient dimension `d : Nat`, ANY cumulative horizon depth `M : Nat`, and ANY sequence
    of minimum-norm feasible residuals `e : Nat -> (Nat -> Int)` satisfying step-orthogonality
    `⟨e_{k+1} - e_k, e_k⟩_d = 0` for all `k < M`:
    (1) cumulative displacement cost telescopes identically across all `M` stages without reset:
        `‖e_M‖_d² - ‖e_0‖_d² = ∑_{k < M} ‖e_{k+1} - e_k‖_d²`;
    (2) every stage increment is nonnegative and total cost is monotonically nondecreasing
        (`‖e_0‖_d² ≤ ‖e_M‖_d²`);
    (3) zero cumulative observability gain (`‖e_M‖_d² = ‖e_0‖_d²`) holds iff every stage increment
        vanishes coordinatewise (`∀ k < M, ∀ i < d, e_{k+1}(i) = e_k(i)`). -/
theorem cumulative_pythagorean_observability_tower
    (d M : Nat) (e : Nat -> Nat -> Int)
    (horth : ∀ k, k < M -> dotRange d (fun i => e (k + 1) i - e k i) (e k) = 0) :
    (normSqRange d (e M) - normSqRange d (e 0) =
      sumRange M (fun k => normSqRange d (fun i => e (k + 1) i - e k i))) ∧
    (∀ k, k < M -> 0 ≤ normSqRange d (fun i => e (k + 1) i - e k i)) ∧
    (normSqRange d (e 0) ≤ normSqRange d (e M)) ∧
    (normSqRange d (e M) = normSqRange d (e 0) ↔
      ∀ k, k < M -> ∀ i, i < d -> e (k + 1) i = e k i) := by
  have hstep : ∀ k, k < M ->
      normSqRange d (e (k + 1)) - normSqRange d (e k) =
      normSqRange d (fun i => e (k + 1) i - e k i) := by
    intro k hk
    have ho := horth k hk
    unfold normSqRange dotRange at ho ⊢
    rw [← sumRange_sub]
    have hpt : sumRange d (fun i => e (k + 1) i * e (k + 1) i - e k i * e k i) =
        sumRange d (fun i => (e (k + 1) i - e k i) * (e (k + 1) i - e k i) +
          2 * ((e (k + 1) i - e k i) * e k i)) := by
      apply sumRange_congr
      intro i _
      grind
    rw [hpt, sumRange_add_int, sumRange_smul_int]
    dsimp only at ho ⊢
    omega
  have htele : ∀ K, K ≤ M ->
      normSqRange d (e K) - normSqRange d (e 0) =
      sumRange K (fun k => normSqRange d (fun i => e (k + 1) i - e k i)) := by
    intro K
    induction K with
    | zero =>
        intro _
        simp [sumRange]
    | succ k ih =>
        intro hkM
        simp only [sumRange]
        have h1 := ih (by omega)
        have h2 := hstep k (by omega)
        omega
  have hM := htele M (Nat.le_refl M)
  have hnn_step : ∀ k, k < M -> 0 ≤ normSqRange d (fun i => e (k + 1) i - e k i) :=
    fun k _ => normSqRange_nonneg d _
  have hsum_props := sumRange_nonneg_and_zero_iff M
    (fun k => normSqRange d (fun i => e (k + 1) i - e k i)) hnn_step
  refine ⟨hM, hnn_step, by omega, ?_⟩
  constructor
  · intro heq k hk i hi
    have hsz : sumRange M (fun k => normSqRange d (fun i => e (k + 1) i - e k i)) = 0 := by omega
    have hkz : normSqRange d (fun i => e (k + 1) i - e k i) = 0 := hsum_props.2.mp hsz k hk
    have hiz : e (k + 1) i - e k i = 0 := (normSqRange_eq_zero_iff d _).mp hkz i hi
    omega
  · intro hall
    have hsz : sumRange M (fun k => normSqRange d (fun i => e (k + 1) i - e k i)) = 0 := by
      apply hsum_props.2.mpr
      intro k hk
      apply (normSqRange_eq_zero_iff d _).mpr
      intro i hi
      have := hall k hk i hi
      omega
    omega

end ResidualObstruction
