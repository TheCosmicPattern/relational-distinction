# Cross-Kernel Formal Map — All 16 `TheCosmicPattern` Repositories

This map connects the unified bare-`Init` Lean 4 core in [`ResidualObstruction/SceneClosureCommon.lean`](ResidualObstruction/SceneClosureCommon.lean) (together with the 7 core modules in [`ResidualObstruction/`](ResidualObstruction/)) to every repository in the `TheCosmicPattern` workshop. All 16 repositories read co-present aspects of **one scene closure** (`P_s + Q_s = I`, sequential remainder-product closure, omitted-channel commutation, opposition closure, and remainder eversion) with zero Mathlib and zero `sorry` (`leanprover/lean4:v4.36.0`, `warningAsError = true`).

## 16/16 Repository Coverage

| # | Repository | Native Lean 4 Kernel | Shared `ResidualObstruction` / `SceneClosureCommon` Theorems | Core Mathematical Law |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `relational-distinction` | `ResidualObstruction` (`8` modules, `171` headline theorems) | All `171` headline + `39` supporting theorems | Four-face obstruction calculus, `P_s + Q_s = I`, Honda valuation, pure-order Collatz, `V_4` projectors, prime flux |
| 2 | `TheCosmicPattern` | Shared via `SceneClosureCommon` | `coarsened_sum_false_join_count`, `typed_absence_non_collapse`, `complement_polarized_horn_exact` | Workshop atlas: `m^(n-1)` false joins under coarsened sum interfaces; non-collapsed typed absence |
| 3 | `exact-residuals` | `PRCTOne` (`9` modules) | `smith_determinant_separation`, `complement_polarized_horn_exact`, `exact_order_invariant_sum` | Exact `Z`/`Q` Smith vs. determinant separation; complement-doubled zero-hallucination closure |
| 4 | `navier-stokes` | `NavierStokesKernel/HelicalInvolution.lean` | `chiral_surplus_one_half_closure`, `homochiral_vanishing_and_heterochiral_sign_lock` | Chiral-surplus balance `(ApT - AmT) + (intDp - intDm) = Ap0 - Am0` and one-half closure bound |
| 5 | `yang-mills` | `YangMillsKernel/SweepAndCommutator.lean` | `sweep_margin_color_free_bound`, `weyl_casimir_lagrange_packing` | Color-count-free sweep margin `1 - q <= B(1 + q)` and traceless Weyl–Casimir Lagrange packing |
| 6 | `bsd` | `BSDKernel/HomotopyAndWalls.lean` | `chain_homotopy_annihilator_int`, `bezout_annihilator_combination`, `binary_height_wall_exponent_two` | Chain-homotopy annihilation, Bezout torsion elimination, and exponent-2 bi-additive height wall |
| 7 | `hodge` | `HodgeKernel/FrameAndTrace.lean` | `finite_flat_trace_split_exact`, `smith_determinant_separation`, `honda_height_gain_identity` | Normalized finite-flat trace split `N*r = q*t + delta` and 3-sheet integral divisibility obstruction |
| 8 | `p-vs-np` | `BooleanKernel/IncidenceAndCollapse.lean` | `boolean_law2_and_polar_collapse`, `complement_polarized_horn_exact`, `arbitrary_arity_parity_bit_retention` | Law-2 single-polarity `AND` 3-to-1 collapse vs. exact complement-doubled Horn closure |
| 9 | `collatz` | Shared via `CollatzOrder` + `SceneClosureCommon` | `collatz_carry_chord_coalescence`, `all_base_root_diamond_identity`, `pure_order_halving_uniqueness_unrestricted`, `poset_seam_collapse_T31` | Carry-chord `4k+1 -> 3k+1` drop vs. `4k+3` seam, all-base root diamond, pure-order uniqueness |
| 10 | `axioms` | Shared via `SceneClosureCommon` | `arbitrary_arity_parity_bit_retention`, `typed_absence_non_collapse`, `coarsened_sum_false_join_count` | Arbitrary-arity 1-bit parity retention (`xorFold`) and strict typed-absence separation (`0 != False != () != VOID`) |
| 11 | `prismatic-lens` | Shared via `SceneClosureCommon` | `hamming_grammar_uniqueness_r3`, `hamming7_chart_bijection_16_vs_128` | Unique self-dual balanced Hamming length `2^r - 1 = 2r + 1 <-> r = 3` (`[7,4,3]`) |
| 12 | `Rubicon` | Shared via `SceneClosureCommon` | `hamming7_chart_bijection_16_vs_128`, `rubicon_c3_carrier_bias_separation` | `128 = 16 * 8` unique radius-1 decoding and `C3` distance-1 carrier-bias separation (`1` vs `7`, `16` vs `112`) |
| 13 | `dossiers` | Shared via `SceneClosureCommon` | `cographic_cut_distance_repair_bound`, `fock_parity_even_odd_balance`, `complement_polarized_horn_exact` | `E3` cographic cut-distance `2t < lam` unique repair and `E2` even/odd Fock parity balance `2^(n-1)` |
| 14 | `notes` | Shared via `SceneClosureCommon` | `cographic_cut_distance_repair_bound`, `rectangular_bbp_exact_rational_witness`, `honda_height_gain_identity` | `E3` graph-cut uniqueness and `B1` exact rational rectangular BBP (`M=16, N=9 -> eta^2 = 49/50`) |
| 15 | `kernels` | Shared via `SceneClosureCommon` | `exact_order_invariant_sum`, `smith_determinant_separation` | Order-invariant exact integer summation (zero floating-point associativity drift) |
| 16 | `mathlint` | Shared via `SceneClosureCommon` | `typed_absence_non_collapse`, `coarsened_sum_false_join_count` | Type-safe distinction audit (`0`, `False`, `()`, `VOID` non-collapse) and false-join detection |

## Cross-Repository Verification Command

```bash
cd lean && lake build && lake env lean Main.lean
```

Every theorem in `SceneClosureCommon.lean` is axiom-audited in [`Main.lean`](Main.lean) alongside the 7 original modules, allowing only Lean's standard axioms (`propext`, `Classical.choice`, `Quot.sound`) with zero `sorry`.
