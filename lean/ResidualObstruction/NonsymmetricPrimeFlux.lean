namespace ResidualObstruction

/-!
# Nonsymmetric Differential & Prime-Lattice Flux Identities (Lean 4 Pure Core)

Self-contained Lean 4 formalization over `Int` (no Mathlib, zero `sorry`)
backing Proposition D1 and Theorems P1, P2, and P2+:
1. `four_sample_distinct_split` & `four_sample_related_split`
2. `four_sample_rank1_at_coincidence`
3. `two_copy_baseline_conservation`
4. `local_positivity_nogo_minor`
5. `vandermonde_2x2_signature`
6. `conjugate_pair_neg_square`
7. `alternant_r2_factorization`
8. `alternant_r3_concrete_1494`
9. `alternant_P1_P2_pos_int`
-/

/-- Four-sample nonsymmetric distinct split:
    `(E+O)(E*-O*) - (E-O)(E*+O*) = 2*(O*E* - E*O*)`. -/
theorem four_sample_distinct_split (E O Es Os : Int) :
    (E + O) * (Es - Os) - (E - O) * (Es + Os) = 2 * (O * Es - E * Os) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  omega

/-- Four-sample nonsymmetric related split:
    `(E+O)(E*-O*) + (E-O)(E*+O*) = 2*(E*E* - O*O*)`. -/
theorem four_sample_related_split (E O Es Os : Int) :
    (E + O) * (Es - Os) + (E - O) * (Es + Os) = 2 * (E * Es - O * Os) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  omega

/-- At norm one (`delta = 0`) or coincidence (`w = w*`), `A = B` and `C = D`
    drop the sample matrix to rank 1 (`AD - BC = 0`). -/
theorem four_sample_rank1_at_coincidence (A B C D : Int)
    (h1 : A = B) (h2 : C = D) : A * D - B * C = 0 := by
  subst h1
  subst h2
  rw [Int.mul_comm]
  omega

/-- Two-copy baseline conservation: `(W0 + S) + (W0 - S) = 2 * W0`. -/
theorem two_copy_baseline_conservation (W0 S : Int) :
    (W0 + S) + (W0 - S) = 2 * W0 := by
  omega

/-- Local-positivity no-go (Theorem P1(2)): for any nonzero `c : Int`, the local `2x2`
    principal minors `det [[1, c], [c, 0]] = -c^2 < 0` and `det [[0, c], [c, 0]] = -c^2 < 0`
    are strictly negative (specializing to `-1` at `c = 1` for `Q_{b,p}^{(2)}`). -/
theorem local_positivity_nogo_minor (c : Int) (hc : c ≠ 0) :
    1 * 0 - c * c < 0 ∧ 0 * 0 - c * c < 0 := by
  have hsq : 0 < c * c := by
    rcases Int.lt_trichotomy c 0 with hlt | heq | hgt
    · exact Int.mul_pos_of_neg_of_neg hlt hlt
    · exact absurd heq hc
    · exact Int.mul_pos hgt hgt
  omega

/-- Exact `2x2` Vandermonde-signature identity:
    `(w1 + w2)*(w1*t1^2 + w2*t2^2) - (w1*t1 + w2*t2)^2 = w1*w2*(t1 - t2)^2`. -/
theorem vandermonde_2x2_signature (w1 w2 t1 t2 : Int) :
    (w1 + w2) * (w1 * (t1 * t1) + w2 * (t2 * t2)) - (w1 * t1 + w2 * t2) * (w1 * t1 + w2 * t2)
      = w1 * w2 * ((t1 - t2) * (t1 - t2)) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  have m1 : w1 * (w1 * (t1 * t1)) = w1 * t1 * (w1 * t1) := by ac_rfl
  have m2 : w2 * (w2 * (t2 * t2)) = w2 * t2 * (w2 * t2) := by ac_rfl
  have m3 : w1 * (w2 * (t2 * t2)) = w1 * w2 * (t2 * t2) := by ac_rfl
  have m4 : w2 * (w1 * (t1 * t1)) = w1 * w2 * (t1 * t1) := by ac_rfl
  have m5 : w1 * t1 * (w2 * t2) = w1 * w2 * (t1 * t2) := by ac_rfl
  have m6 : w2 * t2 * (w1 * t1) = w1 * w2 * (t1 * t2) := by ac_rfl
  have m7 : w1 * w2 * (t1 * t2) = w1 * w2 * (t2 * t1) := by ac_rfl
  have m8 : w1 * w2 * (t1 * t1 - t1 * t2 - (t2 * t1 - t2 * t2)) =
      w1 * w2 * (t1 * t1) - w1 * w2 * (t1 * t2) - (w1 * w2 * (t2 * t1) - w1 * w2 * (t2 * t2)) := by
    simp only [Int.mul_sub]
  omega

/-- For a conjugate pair `t_± = a ± i b` the Vandermonde square `(t_+ - t_-)^2` is `-4 b^2`; this is
    the sign of that value: `-4 b^2 < 0` for `b ≠ 0`. -/
theorem conjugate_pair_neg_square (b : Int) (hb : b ≠ 0) : -(4 * b * b) < 0 := by
  have hsq : 0 < b * b := by
    rcases Int.lt_trichotomy b 0 with hlt | heq | hgt
    · exact Int.mul_pos_of_neg_of_neg hlt hlt
    · exact absurd heq hb
    · exact Int.mul_pos hgt hgt
  have h4 : 4 * b * b = 4 * (b * b) := by ac_rfl
  omega

/-- Order-2 theta-cell alternant factorization (Theorem P2 at `r = 2`, §5.2B). -/
theorem alternant_r2_factorization (a1 a2 X : Int) :
    (2 * a1 * X - 3) * (a2 * (5 - 2 * a2 * X))
      - (2 * a2 * X - 3) * (a1 * (5 - 2 * a1 * X))
      = (a1 - a2) * (4 * a1 * a2 * X * X - 6 * (a1 + a2) * X + 15) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  have e1 : 2 * a1 * X * (a2 * 5) = 10 * (a1 * a2 * X) := by ac_rfl
  have e2 : 2 * a2 * X * (a1 * 5) = 10 * (a1 * a2 * X) := by ac_rfl
  have e3 : 2 * a1 * X * (a2 * (2 * a2 * X)) = 4 * (a1 * a2 * a2 * (X * X)) := by ac_rfl
  have e4 : 2 * a2 * X * (a1 * (2 * a1 * X)) = 4 * (a1 * a1 * a2 * (X * X)) := by ac_rfl
  have e5 : 3 * (a2 * 5) = 15 * a2 := by ac_rfl
  have e6 : 3 * (a1 * 5) = 15 * a1 := by ac_rfl
  have e7 : 3 * (a2 * (2 * a2 * X)) = 6 * (a2 * a2 * X) := by ac_rfl
  have e8 : 3 * (a1 * (2 * a1 * X)) = 6 * (a1 * a1 * X) := by ac_rfl
  have e9 : a1 * (4 * a1 * a2 * X * X) = 4 * (a1 * a1 * a2 * (X * X)) := by ac_rfl
  have e10 : a2 * (4 * a1 * a2 * X * X) = 4 * (a1 * a2 * a2 * (X * X)) := by ac_rfl
  have e11 : a1 * (6 * a1 * X) = 6 * (a1 * a1 * X) := by ac_rfl
  have e12 : a1 * (6 * a2 * X) = 6 * (a1 * a2 * X) := by ac_rfl
  have e13 : a2 * (6 * a1 * X) = 6 * (a1 * a2 * X) := by ac_rfl
  have e14 : a2 * (6 * a2 * X) = 6 * (a2 * a2 * X) := by ac_rfl
  have e15 : a1 * 15 = 15 * a1 := by ac_rfl
  have e16 : a2 * 15 = 15 * a2 := by ac_rfl
  omega

/-- Concrete order-2 and order-3 alternant polynomial values at `a = (1, 4, 9)`, `X = 4`:
    `P_2(1,4;4) = 151`, `P_3(1,4,9;4) = 10599`, and the exact `r = 3` alternant factorization. -/
theorem alternant_r3_concrete_1494 :
    let a1 : Int := 1
    let a2 : Int := 4
    let a3 : Int := 9
    let X : Int := 4
    let g1 := fun a : Int => 2 * a * X - 3
    let g2 := fun a : Int => a * (5 - 2 * a * X)
    let g3 := fun a : Int => -(a * a) * (7 - 2 * a * X)
    let det3 :=
      g1 a1 * (g2 a2 * g3 a3 - g2 a3 * g3 a2)
      - g1 a2 * (g2 a1 * g3 a3 - g2 a3 * g3 a1)
      + g1 a3 * (g2 a1 * g3 a2 - g2 a2 * g3 a1)
    let P2 := 4 * a1 * a2 * X * X - 6 * (a1 + a2) * X + 15
    let P3 := 8 * (a1 * a2 * a3) * X * X * X
      - 12 * (a1 * a2 + a1 * a3 + a2 * a3) * X * X
      + 30 * (a1 + a2 + a3) * X - 105
    P2 = 151 ∧ det3 = (a1 - a2) * (a1 - a3) * (a2 - a3) * P3 ∧ P3 = 10599 := by
  decide

/-- Positivity of `P_1` and `P_2` for all integers `a1, a2 >= 1` and `X >= 4` (`> pi^2 / 4`):
    `2*a1*X - 3 > 0` and `4*a1*a2*X^2 - 6*(a1+a2)*X + 15 > 0`. -/
theorem alternant_P1_P2_pos_int (a1 a2 X : Int)
    (h1 : 1 ≤ a1) (h2 : 1 ≤ a2) (hX : 4 ≤ X) :
    0 < 2 * a1 * X - 3 ∧ 0 < 4 * a1 * a2 * X * X - 6 * (a1 + a2) * X + 15 := by
  have hx0 : 0 ≤ X := by omega
  have ha10 : 0 ≤ a1 - 1 := by omega
  have ha20 : 0 ≤ a2 - 1 := by omega
  have hprod : 0 ≤ (a1 - 1) * (a2 - 1) := Int.mul_nonneg ha10 ha20
  have hprodX : 0 ≤ 4 * (a1 - 1) * (a2 - 1) * X * X := by
    have t1 : 0 ≤ 4 * ((a1 - 1) * (a2 - 1)) := by omega
    have t2 : 0 ≤ 4 * ((a1 - 1) * (a2 - 1)) * X := Int.mul_nonneg t1 hx0
    have t3 : 0 ≤ 4 * ((a1 - 1) * (a2 - 1)) * X * X := Int.mul_nonneg t2 hx0
    have hassoc : 4 * ((a1 - 1) * (a2 - 1)) * X * X = 4 * (a1 - 1) * (a2 - 1) * X * X := by ac_rfl
    omega
  have hX2 : 0 ≤ 4 * X * X - 6 * X := by
    have t : 0 ≤ X * (4 * X - 6) := Int.mul_nonneg hx0 (by omega)
    have heq : X * (4 * X - 6) = 4 * X * X - 6 * X := by
      rw [Int.mul_sub]
      have a : X * (4 * X) = 4 * X * X := by ac_rfl
      have b : X * 6 = 6 * X := by ac_rfl
      omega
    omega
  have hsumX : 0 ≤ ((a1 - 1) + (a2 - 1)) * (4 * X * X - 6 * X) :=
    Int.mul_nonneg (by omega) hX2
  have hsq : 0 ≤ (2 * X - 3) * (2 * X - 3) := by
    rcases Int.le_total 0 (2 * X - 3) with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  have hdecomp :
      4 * a1 * a2 * X * X - 6 * (a1 + a2) * X + 15
        = (2 * X - 3) * (2 * X - 3) + 6
          + ((a1 - 1) + (a2 - 1)) * (4 * X * X - 6 * X)
          + 4 * (a1 - 1) * (a2 - 1) * X * X := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
    have m1 : 4 * a1 * a2 * X * X = 4 * (a1 * a2 * (X * X)) := by ac_rfl
    have m2 : 6 * a1 * X = 6 * (a1 * X) := by ac_rfl
    have m3 : 6 * a2 * X = 6 * (a2 * X) := by ac_rfl
    have m4 : 2 * X * (2 * X) = 4 * (X * X) := by ac_rfl
    have m5 : 2 * X * 3 = 6 * X := by ac_rfl
    have m6 : 3 * (2 * X) = 6 * X := by ac_rfl
    have m7 : a1 * (4 * X * X) = 4 * (a1 * (X * X)) := by ac_rfl
    have m8 : a2 * (4 * X * X) = 4 * (a2 * (X * X)) := by ac_rfl
    have m9 : a1 * (6 * X) = 6 * (a1 * X) := by ac_rfl
    have m10 : a2 * (6 * X) = 6 * (a2 * X) := by ac_rfl
    have m12 : 4 * a1 * X * X = 4 * (a1 * (X * X)) := by ac_rfl
    have m13 : 4 * a2 * X * X = 4 * (a2 * (X * X)) := by ac_rfl
    have m14 : 4 * (X * X) = 4 * X * X := by ac_rfl
    omega
  have hp1 : 0 < 2 * a1 * X - 3 := by
    have hax : 0 ≤ (a1 - 1) * (2 * X) := Int.mul_nonneg ha10 (by omega)
    have heq : (a1 - 1) * (2 * X) = 2 * a1 * X - 2 * X := by
      rw [Int.sub_mul, Int.one_mul]
      have : a1 * (2 * X) = 2 * a1 * X := by ac_rfl
      omega
    omega
  exact ⟨hp1, by omega⟩

end ResidualObstruction
