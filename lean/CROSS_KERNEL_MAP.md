# Cross-Kernel Formal Map — All 16 `TheCosmicPattern` Repositories

This map connects the unified bare-`Init` Lean 4 core in [`ResidualObstruction/SceneClosureCommon.lean`](ResidualObstruction/SceneClosureCommon.lean) (together with the 7 core modules in [`ResidualObstruction/`](ResidualObstruction/)) to every repository in the `TheCosmicPattern` workshop. All 16 repositories read co-present aspects of **one scene closure** (`P_s + Q_s = I`, sequential remainder-product closure, omitted-channel commutation, opposition closure, and remainder eversion) with zero Mathlib and zero `sorry` (`leanprover/lean4:v4.36.0`, `warningAsError = true`).

## 16/16 Repository Coverage

| # | Repository | Native Lean 4 Kernel | Shared `ResidualObstruction` / `SceneClosureCommon` Theorems | Core Mathematical Law |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `relational-distinction` | `ResidualObstruction` (`9` modules, `183` headline theorems) | All `183` headline + `46` supporting theorems | Four-face obstruction calculus, `P_s + Q_s = I`, Honda valuation, pure-order Collatz, `V_4` projectors, prime flux, base-free channel separation |
| 2 | `TheCosmicPattern` | Shared via `SceneClosureCommon` | `coarsened_sum_false_join_count`, `typed_absence_non_collapse`, `complement_polarized_horn_exact`, `bbp_shrinkage_loss_vs_signal_inversion`, `binary_midy_pointwise_affine_barrier`, `stereoscopic_sum_diff_coboundary_and_local_shift_separation` | Workshop atlas: `m^(n-1)` false joins under coarsened sum interfaces; Frobenius loss vs. signal-gain inversion; base-2 affine barrier & stereoscopic coboundary |
| 3 | `exact-residuals` | `PRCTOne` (`9` modules) | `smith_determinant_separation`, `complement_polarized_horn_exact`, `exact_order_invariant_sum`, `bounded_graph_five_vs_six_link_repair_collapse`, `stereoscopic_sum_diff_coboundary_and_local_shift_separation` | Exact `Z`/`Q` Smith vs. determinant separation; 5-link (2-repair) vs. 6-link (0-repair) bounded-graph collapse; `(Σ, Δ)` exact reconstruction |
| 4 | `navier-stokes` | `NavierStokesKernel/HelicalInvolution.lean` | `chiral_surplus_one_half_closure`, `homochiral_vanishing_and_heterochiral_sign_lock`, `ns_equal_length_sign_placement_dichotomy` | Chiral-surplus balance `(ApT - AmT) + (intDp - intDm) = Ap0 - Am0` and `(5,5,8)` sign-placement weight dichotomy |
| 5 | `yang-mills` | `YangMillsKernel/SweepAndCommutator.lean` | `sweep_margin_color_free_bound`, `weyl_casimir_lagrange_packing`, `ym_three_link_sweep_gap_trichotomy` | Color-count-free sweep margin `1 - q <= B(1 + q)`, Casimir packing, and YM5 `1/3, 1/6, 0` sweep-gap trichotomy |
| 6 | `bsd` | `BSDKernel/HomotopyAndWalls.lean` | `chain_homotopy_annihilator_int`, `bezout_annihilator_combination`, `binary_height_wall_exponent_two` | Chain-homotopy annihilation, Bezout torsion elimination, and exponent-2 bi-additive height wall |
| 7 | `hodge` | `HodgeKernel/FrameAndTrace.lean` | `finite_flat_trace_split_exact`, `smith_determinant_separation`, `honda_height_gain_identity`, `hodge_e4_degree_four_action_split` | Normalized finite-flat trace split `N*r = q*t + delta` and `E^4` degree-4 `38/70` vs. `32/70` pullback-vs.-Weil split |
| 8 | `p-vs-np` | `BooleanKernel/IncidenceAndCollapse.lean` | `boolean_law2_and_polar_collapse`, `complement_polarized_horn_exact`, `arbitrary_arity_parity_bit_retention` | Law-2 single-polarity `AND` 3-to-1 collapse vs. exact complement-doubled Horn closure |
| 9 | `collatz` | Shared via `CollatzOrder` + `SceneClosureCommon` | `collatz_carry_chord_coalescence`, `all_base_root_diamond_identity`, `pure_order_halving_uniqueness_unrestricted`, `poset_seam_collapse_T31` | Carry-chord `4k+1 -> 3k+1` drop vs. `4k+3` seam, all-base root diamond, pure-order uniqueness |
| 10 | `axioms` | Shared via `SceneClosureCommon` | `arbitrary_arity_parity_bit_retention`, `typed_absence_non_collapse`, `axioms_signed_vs_absolute_reconstruction_41`, `axioms_polar_torsion_vs_metric_residual`, `binary_midy_pointwise_affine_barrier` | Arbitrary-arity 1-bit parity retention, signed-vs.-absolute `41` separation, polar `-2r` metric residual, and base-2 pointwise affine barrier |
| 11 | `prismatic-lens` | Shared via `SceneClosureCommon` | `hamming_grammar_uniqueness_r3`, `hamming7_chart_bijection_16_vs_128`, `prismatic_21_gcd_vs_retained_factors_and_sum999_twin`, `binary_midy_pointwise_affine_barrier`, `abelian_order_census_xor_mod4_trichotomy`, `unbounded_order_witness_prime_divisor`, `stereoscopic_sum_diff_coboundary_and_local_shift_separation` | Unique `[7,4,3]` grammar, base-2 Midy barrier vs. `b ≥ 3` quadratic de-nulling, universal finite-abelian XOR mod-4 trichotomy, unbounded-order witness primes, and `(Σ, Δ)` / local-shift zeta separation |
| 12 | `Rubicon` | Shared via `SceneClosureCommon` | `hamming7_chart_bijection_16_vs_128`, `rubicon_c3_carrier_bias_separation` | `128 = 16 * 8` unique radius-1 decoding and `C3` distance-1 carrier-bias separation (`1` vs `7`, `16` vs `112`) |
| 13 | `dossiers` | Shared via `SceneClosureCommon` | `cographic_cut_distance_repair_bound`, `fock_parity_even_odd_balance`, `complement_polarized_horn_exact`, `abelian_order_census_xor_mod4_trichotomy`, `stereoscopic_sum_diff_coboundary_and_local_shift_separation` | `E3` cographic cut-distance `2t < lam` unique repair, `E2` Fock parity balance `2^(n-1)`, finite-abelian XOR trichotomy, and `(Σ, Δ)` coboundary reconstruction |
| 14 | `notes` | Shared via `SceneClosureCommon` | `cographic_cut_distance_repair_bound`, `rectangular_bbp_exact_rational_witness`, `bbp_shrinkage_loss_vs_signal_inversion`, `unbounded_order_witness_prime_divisor` | `E3` graph-cut uniqueness, `16 x 9` BBP shrinkage (`52 -> 751/50` loss vs. `7/16 -> 49/800` signal gain), and unbounded-order witness primes |
| 15 | `kernels` | Shared via `SceneClosureCommon` | `exact_order_invariant_sum`, `smith_determinant_separation` | Order-invariant exact integer summation (zero floating-point associativity drift) |
| 16 | `mathlint` | Shared via `SceneClosureCommon` | `typed_absence_non_collapse`, `coarsened_sum_false_join_count` | Type-safe distinction audit (`0`, `False`, `()`, `VOID` non-collapse) and false-join detection |

## Cross-Repository Scene-Closure Syntheses

### 1. Moving-Carrier & Changing-Clock Return (`navier-stokes`, `yang-mills`, `collatz`, `relational-distinction`)

Across continuous PDEs, lattice gauge sweeps, and discrete arithmetic trajectories, an invertible or norm-preserving observation $y = T_t(x)$ of $x' = F_t(x)$ retains the exact carrier-motion residual $y' - G_t(y) = \partial_t T_t(x) + DT_t(x) F_t(x) - G_t(T_t(x))$:
- **Fluid helical involution (`navier-stokes`):** `chiral_surplus_one_half_closure` and `homochiral_vanishing_and_heterochiral_sign_lock` prove that controlling one complementary channel ($A_-(T) + \int D_- \le M$) bounds total energy and dissipation by $(A_+(0) - A_-(0)) + 2M$.
- **Gauge sweep & Casimir packing (`yang-mills`):** `sweep_margin_color_free_bound` ($1 - q \le B(1 + q)$) removes exponential rank penalties, while `weyl_casimir_lagrange_packing` isolates the traceless Casimir square sum.
- **Discrete carry-chord return (`collatz`):** `collatz_carry_chord_coalescence` ($4k+1 \to 3k+1 < 4k+1$ vs. $4k+3 \to 6k+5$) and `all_base_root_diamond_identity` separate contracting branches from the rising seam without assuming a single static base.
- **Operator-level closure (`relational-distinction`):** `sequential_defect_product_law` ($I - LQ^{[k]} = E_k \cdots E_1$) and `complementary_excursion_commutator` ($P(BA-AB)P = [PBP, PAP] + PBQAP - PAQBP$) show how omitted channels carry order-dependence across every moving carrier.

### 2. Unified Integral-vs.-Rational Torsion & Trace Lifting (`bsd`, `hodge`, `exact-residuals`, `relational-distinction`)

Equal rational determinants or rational vanishing can conceal nontrivial integral ($\mathbb{Z}$) obstructions across arithmetic geometry, algebraic cycles, and linear systems:
- **Integral annihilators & height walls (`bsd`):** `chain_homotopy_annihilator_int`, `bezout_annihilator_combination` (coprime annihilators kill torsion, whereas non-coprime pairs allow surviving torsion), and `binary_height_wall_exponent_two` (bi-additive pairings vanish on exponent-2 torsion).
- **Smith Normal Form vs. determinant (`exact-residuals`, `bsd`):** `smith_determinant_separation` exhibits $\mathrm{diag}(1,4)$ and $\mathrm{diag}(2,2)$ sharing $\det = 4$ and rational solvability while $(1,0)$ lifts integrally only for $\mathrm{diag}(1,4)$.
- **Finite-flat trace & Honda height gain (`hodge`, `relational-distinction`):** `finite_flat_trace_split_exact` separates 3-sheet integral divisibility ($3 \mid x+y+z$) from the obstructed twin $(1,0,0)$, while `honda_height_gain_identity` ($p^2 - p = p(p-1) > p - 1$ for $p \ge 2$) captures the transition from height-1 ordinary stall to height-2 supersingular derivative gain.

## Cross-Repository Verification Command

```bash
cd lean && lake build && lake env lean Main.lean
```

Every theorem in `SceneClosureCommon.lean` is axiom-audited in [`Main.lean`](Main.lean) alongside the 7 original modules, allowing only Lean's standard axioms (`propext`, `Classical.choice`, `Quot.sound`) with zero `sorry`.
