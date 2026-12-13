namespace ResidualObstruction

/-!
# Theorem 8A(a)–(b) & Theorem 8: V4 Projectors, Quadratic Syzygy & Independence of Exclusions

Self-contained Lean 4 core formalization (no Mathlib, zero `sorry`).
-/

/-- A 4-tuple of `Int` values on the Klein-four orbit `(rho, 1 - rho, conj rho, 1 - conj rho)`. -/
abbrev V4Tuple := Int × Int × Int × Int

def opPP (v : V4Tuple) : V4Tuple :=
  let (a, b, c, d) := v; let s := a + b + c + d; (s, s, s, s)

def opPM (v : V4Tuple) : V4Tuple :=
  let (a, b, c, d) := v; let s := a - b + c - d; (s, -s, s, -s)

def opMP (v : V4Tuple) : V4Tuple :=
  let (a, b, c, d) := v; let s := a - b - c + d; (s, -s, -s, s)

def opMM (v : V4Tuple) : V4Tuple :=
  let (a, b, c, d) := v; let s := a + b - c - d; (s, s, -s, -s)

def scale4 (v : V4Tuple) : V4Tuple :=
  let (a, b, c, d) := v; (4 * a, 4 * b, 4 * c, 4 * d)

def addV4 (u v : V4Tuple) : V4Tuple :=
  (u.1 + v.1, u.2.1 + v.2.1, u.2.2.1 + v.2.2.1, u.2.2.2 + v.2.2.2)

theorem v4_completeness (v : V4Tuple) :
    addV4 (addV4 (opPP v) (opPM v)) (addV4 (opMP v) (opMM v)) = scale4 v := by
  rcases v with ⟨a, b, c, d⟩
  simp [addV4, opPP, opPM, opMP, opMM, scale4]
  refine ⟨by omega, by omega, by omega, by omega⟩

theorem v4_idempotent_PP (v : V4Tuple) : opPP (opPP v) = scale4 (opPP v) := by
  rcases v with ⟨a, b, c, d⟩; simp [opPP, scale4]; omega

theorem v4_idempotent_PM (v : V4Tuple) : opPM (opPM v) = scale4 (opPM v) := by
  rcases v with ⟨a, b, c, d⟩; simp [opPM, scale4]; refine ⟨by omega, by omega, by omega, by omega⟩

theorem v4_idempotent_MP (v : V4Tuple) : opMP (opMP v) = scale4 (opMP v) := by
  rcases v with ⟨a, b, c, d⟩; simp [opMP, scale4]; all_goals omega

theorem v4_idempotent_MM (v : V4Tuple) : opMM (opMM v) = scale4 (opMM v) := by
  rcases v with ⟨a, b, c, d⟩; simp [opMM, scale4]; all_goals omega

theorem v4_orth_PP_PM (v : V4Tuple) : opPP (opPM v) = (0, 0, 0, 0) := by
  rcases v with ⟨a, b, c, d⟩; simp [opPP, opPM]; omega

theorem v4_orth_PP_MP (v : V4Tuple) : opPP (opMP v) = (0, 0, 0, 0) := by
  rcases v with ⟨a, b, c, d⟩; simp [opPP, opMP]; omega

theorem v4_orth_PP_MM (v : V4Tuple) : opPP (opMM v) = (0, 0, 0, 0) := by
  rcases v with ⟨a, b, c, d⟩; simp [opPP, opMM]; omega

theorem v4_orth_PM_MP (v : V4Tuple) : opPM (opMP v) = (0, 0, 0, 0) := by
  rcases v with ⟨a, b, c, d⟩; simp [opPM, opMP]; omega

theorem v4_orth_PM_MM (v : V4Tuple) : opPM (opMM v) = (0, 0, 0, 0) := by
  rcases v with ⟨a, b, c, d⟩; simp [opPM, opMM]

theorem v4_orth_MP_MM (v : V4Tuple) : opMP (opMM v) = (0, 0, 0, 0) := by
  rcases v with ⟨a, b, c, d⟩; simp [opMP, opMM]; omega

/-- Complex numbers over `Int` as `(re, im)`. -/
def cmul (z w : Int × Int) : Int × Int :=
  (z.1 * w.1 - z.2 * w.2, z.1 * w.2 + z.2 * w.1)

/-- Theorem 8A(a): Quadratic syzygy `P_{-,-}(t) = -2 P_{+,-}(rho) P_{-,+}(rho)`
    in doubled coordinates `u = 2a - 1`, `v = 2b`, with explicit non-vacuity checks
    confirming `pPM_rho = (4*u, 0)`, `pMP_rho = (0, 4*v)`, and `pMM_tIm = -8*u*v`. -/
theorem v4_quadratic_syzygy (u v : Int) :
    let rhoRe : V4Tuple := (1 + u, 1 - u, 1 + u, 1 - u)   -- 2 * Re on V4 orbit
    let rhoIm : V4Tuple := (v, -v, -v, v)                 -- 2 * Im on V4 orbit
    let tIm   : V4Tuple := (-2 * u * v, -2 * u * v, 2 * u * v, 2 * u * v) -- 4 * Im(-(rho - 1/2)^2)
    let pPM_rho := ((opPM rhoRe).1, (opPM rhoIm).1)       -- 8 * P_{+,-}(rho)
    let pMP_rho := ((opMP rhoRe).1, (opMP rhoIm).1)       -- 8 * P_{-,+}(rho)
    let pMM_tIm := (opMM tIm).1                           -- 16 * Im(P_{-,-}(t))
    pPM_rho = (4 * u, 0) ∧
    pMP_rho = (0, 4 * v) ∧
    pMM_tIm = -8 * u * v ∧
    (0, 4 * pMM_tIm) = cmul (-2, 0) (cmul pPM_rho pMP_rho) := by
  dsimp only [opPM, opMP, opMM, cmul]
  refine ⟨?_, ?_, ?_, ?_⟩
  · refine Prod.ext (by omega) (by omega)
  · refine Prod.ext (by omega) (by omega)
  · grind
  · have hpmRe : 1 + u - (1 - u) + (1 + u) - (1 - u) = 4 * u := by omega
    have hpmIm : v - -v + -v - v = 0 := by omega
    have hmpRe : 1 + u - (1 - u) - (1 + u) + (1 - u) = 0 := by omega
    have hmpIm : v - -v - -v + v = 4 * v := by omega
    have hmmIm : -2 * u * v + -2 * u * v - 2 * u * v - 2 * u * v = -8 * u * v := by grind
    rw [hpmRe, hpmIm, hmpRe, hmpIm, hmmIm]
    refine Prod.ext (by simp) ?_
    simp only [Int.mul_zero, Int.zero_mul, Int.sub_zero, Int.add_zero]
    have h1 : 4 * u * (4 * v) = 16 * (u * v) := by ac_rfl
    have h2 : (-2 : Int) * (16 * (u * v)) = -32 * (u * v) := by
      rw [← Int.mul_assoc]; rfl
    have h3 : 4 * (-8 * u * v) = -32 * (u * v) := by
      have ha : -8 * u * v = (-8) * (u * v) := Int.mul_assoc (-8) u v
      rw [ha, ← Int.mul_assoc]; rfl
    rw [h1, h2, h3]

/-- Theorem 8A(b): Ambient compatibility functional `J_amb(y) = (2*y4 - 1)^2 + (y3 + 2*y1*y2)^2`
    (cleared of the `1/2` denominator) vanishes iff `2*y4 = 1 ∧ y3 = -2*y1*y2`. -/
theorem j_amb_vanishing_iff (y1 y2 y3 y4 : Int) :
    (2 * y4 - 1) * (2 * y4 - 1) + (y3 + 2 * y1 * y2) * (y3 + 2 * y1 * y2) = 0 ↔
    (2 * y4 = 1 ∧ y3 = -(2 * y1 * y2)) := by
  constructor
  · intro h
    have hsq1 : 0 ≤ (2 * y4 - 1) * (2 * y4 - 1) := by
      rcases Int.le_total 0 (2 * y4 - 1) with h1 | h1
      · exact Int.mul_nonneg h1 h1
      · exact Int.mul_nonneg_of_nonpos_of_nonpos h1 h1
    have hsq2 : 0 ≤ (y3 + 2 * y1 * y2) * (y3 + 2 * y1 * y2) := by
      rcases Int.le_total 0 (y3 + 2 * y1 * y2) with h2 | h2
      · exact Int.mul_nonneg h2 h2
      · exact Int.mul_nonneg_of_nonpos_of_nonpos h2 h2
    have h1z : (2 * y4 - 1) * (2 * y4 - 1) = 0 := by omega
    have h2z : (y3 + 2 * y1 * y2) * (y3 + 2 * y1 * y2) = 0 := by omega
    have ha : 2 * y4 - 1 = 0 := by rcases Int.mul_eq_zero.mp h1z with h' | h' <;> exact h'
    have hb : y3 + 2 * y1 * y2 = 0 := by rcases Int.mul_eq_zero.mp h2z with h' | h' <;> exact h'
    exact ⟨by omega, by omega⟩
  · rintro ⟨h4, h3⟩
    have ha : 2 * y4 - 1 = 0 := by omega
    have hb : y3 + 2 * y1 * y2 = 0 := by omega
    rw [ha, hb]
    simp

/-- Theorem 8A(b): Conjugate-pair obstruction functional `-J_pair = -(4*u*v)^2`
    vanishes iff `u = 0 ∨ v = 0` (`u = 2a - 1`, `v = 2b`). -/
theorem j_pair_vanishing_iff (u v : Int) :
    -(4 * u * v) * (4 * u * v) = 0 ↔ (u = 0 ∨ v = 0) := by
  constructor
  · intro h
    have hsq : (4 * u * v) * (4 * u * v) = 0 := by
      have : -((4 * u * v) * (4 * u * v)) = 0 := by rw [← Int.neg_mul]; exact h
      omega
    have h0 : 4 * u * v = 0 := by
      rcases Int.mul_eq_zero.mp hsq with h | h <;> exact h
    rcases Int.mul_eq_zero.mp h0 with h4u | hv
    · rcases Int.mul_eq_zero.mp h4u with h4 | hu
      · cases h4
      · exact Or.inl hu
    · exact Or.inr hv
  · intro h
    rcases h with hu | hv
    · subst hu; simp
    · subst hv; simp

theorem j_pair_separates_real_axis (u v : Int) (hv : v ≠ 0) :
    (-(4 * u * v) * (4 * u * v) = 0) ↔ u = 0 := by
  rw [j_pair_vanishing_iff]
  constructor
  · intro h; rcases h with hu | hv0; exact hu; exact False.elim (hv hv0)
  · intro hu; exact Or.inl hu

/-- Mutual-NOT exclusion on `V4Tuple`: no single projector component excludes
    an off-line / non-real witness on its own (`opPM` vanishes at `(0, 1)`,
    `opMP` vanishes at `(1, 0)`, and `opMM` vanishes at both `(1, 0)` and `(0, 1)`),
    whereas jointly `opPM ≠ 0` and `opMP ≠ 0` force `opMM ≠ 0` (so `opMM = 0`
    together with `opMP ≠ 0` forces `opPM = 0`, i.e. `u = 0`). -/
theorem v4_mutual_not_exclusion :
    (let rhoRe0 : V4Tuple := (1 + 0, 1 - 0, 1 + 0, 1 - 0)
     let rhoIm1 : V4Tuple := (1, -1, -1, 1)
     let tIm10  : V4Tuple := (0, 0, 0, 0)
     (opPM rhoRe0).1 = 0 ∧ (opMP rhoIm1).1 ≠ 0 ∧ (opMM tIm10).1 = 0) ∧
    (let rhoRe1 : V4Tuple := (1 + 1, 1 - 1, 1 + 1, 1 - 1)
     let rhoIm0 : V4Tuple := (0, 0, 0, 0)
     let tIm01  : V4Tuple := (0, 0, 0, 0)
     (opPM rhoRe1).1 ≠ 0 ∧ (opMP rhoIm0).1 = 0 ∧ (opMM tIm01).1 = 0) ∧
    (∀ u v : Int,
      let rhoRe : V4Tuple := (1 + u, 1 - u, 1 + u, 1 - u)
      let rhoIm : V4Tuple := (v, -v, -v, v)
      let tIm   : V4Tuple := (-2 * u * v, -2 * u * v, 2 * u * v, 2 * u * v)
      ((opMM tIm).1 = 0 ∧ (opMP rhoIm).1 ≠ 0 → (opPM rhoRe).1 = 0 ∧ u = 0)) := by
  refine ⟨?_, ?_, ?_⟩
  · simp [opPM, opMP, opMM]
  · simp [opPM, opMP, opMM]
  · intro u v
    dsimp only [opPM, opMP, opMM]
    rintro ⟨hmm, hmp⟩
    have hv0 : v ≠ 0 := by
      intro hv
      subst hv
      simp at hmp
    have huv : -8 * u * v = 0 := by grind
    have h8uv : 8 * (u * v) = 0 := by
      have ha : -8 * u * v = (-8) * (u * v) := Int.mul_assoc (-8) u v
      omega
    have hu : u = 0 := by
      rcases Int.mul_eq_zero.mp h8uv with h8 | huv0
      · cases h8
      · rcases Int.mul_eq_zero.mp huv0 with hu0 | hv'
        · exact hu0
        · exact False.elim (hv0 hv')
    refine ⟨by omega, hu⟩

/-- Theorem 8(a): Injectivity and surjectivity onto product of marginals are independent. -/
theorem exclusions_independent_inj_not_surj :
    let Pi : Bool -> Bool × Bool := fun x => (x, x)
    Function.Injective Pi ∧ ¬ Function.Surjective Pi := by
  refine ⟨?_, ?_⟩
  · intro a b h
    have h1 := congrArg Prod.fst h
    exact h1
  · intro hsurj
    rcases hsurj (true, false) with ⟨x, hx⟩
    have h1 := congrArg Prod.fst hx
    have h2 := congrArg Prod.snd hx
    cases x <;> simp_all

theorem exclusions_independent_surj_not_inj :
    let Pi : Bool × Bool -> Bool := Prod.fst
    Function.Surjective Pi ∧ ¬ Function.Injective Pi := by
  refine ⟨?_, ?_⟩
  · intro b
    exact ⟨(b, true), rfl⟩
  · intro hinj
    have h := @hinj (true, true) (true, false) rfl
    have h2 := congrArg Prod.snd h
    cases h2

/-- Theorem 8(c): `Pi` is a bijection iff both exclusions are empty: no two distinct points collide,
    and no target is missed. -/
def Bijective {A B : Type} (f : A -> B) : Prop :=
  Function.Injective f ∧ Function.Surjective f

theorem bijection_iff_both_empty {A B : Type} (f : A -> B) :
    Bijective f ↔ ((¬ ∃ a b : A, a ≠ b ∧ f a = f b) ∧ (¬ ∃ y : B, ¬ ∃ x : A, f x = y)) := by
  constructor
  · rintro ⟨hinj, hsurj⟩
    refine ⟨?_, ?_⟩
    · rintro ⟨a, b, hne, hab⟩
      exact hne (hinj hab)
    · rintro ⟨y, hy⟩
      exact hy (hsurj y)
  · rintro ⟨hcol, hom⟩
    refine ⟨?_, ?_⟩
    · intro a b hab
      by_cases h : a = b
      · exact h
      · exact absurd ⟨a, b, h, hab⟩ hcol
    · intro y
      by_cases h : ∃ x : A, f x = y
      · exact h
      · exact absurd ⟨y, h⟩ hom

/-- XOR sum over `Fin n -> Bool`. -/
def xorPrefix (n : Nat) (f : Nat -> Bool) : Bool :=
  match n with
  | 0 => false
  | k + 1 => xor (xorPrefix k f) (f k)

theorem xorPrefix_congr (n : Nat) (f g : Nat -> Bool) (h : ∀ i, i < n -> f i = g i) :
    xorPrefix n f = xorPrefix n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
      simp [xorPrefix]
      rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h k (Nat.lt_succ_self k)]

/-- Flipping coordinate `j < n` flips `xorPrefix n`. -/
theorem xorPrefix_flip (n j : Nat) (hj : j < n) (f : Nat -> Bool) :
    xorPrefix n (fun i => if i = j then !f i else f i) = !(xorPrefix n f) := by
  induction n with
  | zero =>
      omega
  | succ k ih =>
      simp [xorPrefix]
      by_cases hjk : j = k
      · subst hjk
        have heq : xorPrefix j (fun i => if i = j then !f i else f i) = xorPrefix j f := by
          apply xorPrefix_congr
          intro i hi
          have hne : i ≠ j := by omega
          simp [hne]
        rw [heq]
        simp
      · have hjk_lt : j < k := by omega
        have hne : k ≠ j := by omega
        rw [ih hjk_lt]
        simp [hne]

theorem xorPrefix_unit0 (n : Nat) :
    xorPrefix (n + 1) (fun i => if i = 0 then true else false) = true := by
  induction n with
  | zero => rfl
  | succ k ih =>
      change xor (xorPrefix (k + 1) (fun i => if i = 0 then true else false)) (if k + 1 = 0 then true else false) = true
      rw [ih]
      rfl

/-- Theorem 8(b): On even-weight `n+1`-bit words (`xorPrefix (n+1) x = false`),
    every `n`-bit marginal (omitting any coordinate `j < n + 1`) is fully attained,
    while the full `n+1`-bit map misses the odd-weight tuple `(true, false, false, ...)`. -/
theorem even_weight_parity_blindness (n : Nat) :
    (∀ (j : Nat), j < n + 1 -> ∀ (y : Nat -> Bool),
      ∃ (x : Nat -> Bool), xorPrefix (n + 1) x = false ∧ (∀ i, i ≠ j -> x i = y i)) ∧
    (∃ (z : Nat -> Bool), ∀ (x : Nat -> Bool), xorPrefix (n + 1) x = false ->
      ∃ i, i < n + 1 ∧ x i ≠ z i) := by
  constructor
  · intro j hj y
    by_cases hp : xorPrefix (n + 1) y = false
    · exact ⟨y, hp, fun _ _ => rfl⟩
    · refine ⟨(fun i => if i = j then !y i else y i), ?_, ?_⟩
      · rw [xorPrefix_flip (n + 1) j hj y]
        cases hval : xorPrefix (n + 1) y
        · exact absurd hval hp
        · rfl
      · intro i hij
        simp [hij]
  · refine ⟨(fun i => if i = 0 then true else false), ?_⟩
    intro x hx
    by_cases hall : ∀ i, i < n + 1 -> x i = (if i = 0 then true else false)
    · exfalso
      have h1 : xorPrefix (n + 1) x = xorPrefix (n + 1) (fun i => if i = 0 then true else false) :=
        xorPrefix_congr (n + 1) _ _ hall
      have h2 : xorPrefix (n + 1) (fun i => if i = 0 then true else false) = true :=
        xorPrefix_unit0 n
      rw [h1, h2] at hx
      cases hx
    · have hex : ∃ i, i < n + 1 ∧ x i ≠ (if i = 0 then true else false) := by
        clear hx
        induction n with
        | zero =>
            refine ⟨0, Nat.zero_lt_succ 0, ?_⟩
            intro heq
            apply hall
            intro i hi
            have : i = 0 := by omega
            subst this
            exact heq
        | succ k ih =>
            by_cases hlast : x (k + 1) = (if k + 1 = 0 then true else false)
            · have hk : ¬ ∀ i, i < k + 1 -> x i = (if i = 0 then true else false) := by
                intro hpre
                apply hall
                intro i hi
                by_cases hik : i = k + 1
                · subst hik; exact hlast
                · exact hpre i (by omega)
              rcases ih hk with ⟨i, hi, hne⟩
              exact ⟨i, Nat.lt_succ_of_lt hi, hne⟩
            · exact ⟨k + 1, Nat.lt_succ_self (k + 1), hlast⟩
      exact hex

end ResidualObstruction
