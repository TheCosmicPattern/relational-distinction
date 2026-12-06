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
  let (a, b, c, d) := v; let s := a + b - c - d; (s, s, -s, -s)

def opMM (v : V4Tuple) : V4Tuple :=
  let (a, b, c, d) := v; let s := a - b - c + d; (s, -s, -s, s)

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
  rcases v with ⟨a, b, c, d⟩; simp [opPM, opMP]

theorem v4_orth_PM_MM (v : V4Tuple) : opPM (opMM v) = (0, 0, 0, 0) := by
  rcases v with ⟨a, b, c, d⟩; simp [opPM, opMM]; omega

theorem v4_orth_MP_MM (v : V4Tuple) : opMP (opMM v) = (0, 0, 0, 0) := by
  rcases v with ⟨a, b, c, d⟩; simp [opMP, opMM]; omega

/-- Complex numbers over `Int` as `(re, im)`. -/
def cmul (z w : Int × Int) : Int × Int :=
  (z.1 * w.1 - z.2 * w.2, z.1 * w.2 + z.2 * w.1)

/-- Theorem 8A(a): Quadratic syzygy `P_{-,-}(t) = -2 P_{+,-}(rho) P_{-,+}(rho)`
    in doubled coordinates `u = 2a - 1`, `v = 2b` (so `4 * P_{-,-}(4t) = (0, -32 u v)`). -/
theorem v4_quadratic_syzygy (u v : Int) :
    let rhoRe : V4Tuple := (1 + u, 1 - u, 1 + u, 1 - u)   -- 2 * Re on V4 orbit
    let rhoIm : V4Tuple := (v, -v, -v, v)                 -- 2 * Im on V4 orbit
    let tIm   : V4Tuple := (-2 * u * v, -2 * u * v, 2 * u * v, 2 * u * v) -- 4 * Im(-(rho - 1/2)^2)
    let pPM_rho := ((opPM rhoRe).1, (opPM rhoIm).1)       -- 8 * P_{+,-}(rho)
    let pMP_rho := ((opMP rhoRe).1, (opMP rhoIm).1)       -- 8 * P_{-,+}(rho)
    let pMM_tIm := (opMM tIm).1                           -- 16 * Im(P_{-,-}(t))
    (0, 4 * pMM_tIm) = cmul (-2, 0) (cmul pPM_rho pMP_rho) := by
  simp [opPM, opMP, opMM, cmul]
  constructor
  · omega
  · have h1 : (1 + u - (1 - u) + (1 + u) - (1 - u)) = 4 * u := by omega
    have h2 : (v - -v - -v + v) = 4 * v := by omega
    -- RHS.2 = (-2) * (4*u * 4*v) = -32 * u * v; LHS.2 = 4 * (-8 * u * v) = -32 * u * v
    omega

/-- Theorem 8A(b): `J_amb` and `J_pair` vanishing characterization (`u = 2a - 1`, `v = 2b`). -/
theorem j_amb_vanishing_iff (u v : Int) :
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
  rw [j_amb_vanishing_iff]
  constructor
  · intro h; rcases h with hu | hv0; exact hu; exact False.elim (hv hv0)
  · intro hu; exact Or.inl hu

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

/-- Theorem 8(c): `Pi` is a bijection iff both exclusions are empty. -/
def Bijective {A B : Type} (f : A -> B) : Prop :=
  Function.Injective f ∧ Function.Surjective f

theorem bijection_iff_both_empty {A B : Type} (f : A -> B) :
    Bijective f ↔ (Function.Injective f ∧ Function.Surjective f) :=
  Iff.rfl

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
