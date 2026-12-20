# Lean 4 Formal Core — Manuscript-to-Lean Proposition Ledger

Self-contained Lean 4 (`leanprover/lean4:v4.36.0`) formalization built strictly over Lean's core `Init` library (**zero Mathlib, zero `sorry`, `warningAsError = true`**).

```bash
cd lean && lake build && lake env lean Main.lean
```

The last command replays the audit even after a cached build. It rejects a theorem in the imported `ResidualObstruction` namespace if its dependencies include an axiom other than `propext`, `Classical.choice` or `Quot.sound`. The printed compiler count includes generated lemmas. The individual `#print axioms` reports below cover the manuscript catalogue. From the repository root, `python3 scripts/audit_consistency.py` checks its counts and public source names.

---

## Scope Boundary (Read First)

This kernel machine-checks the **algebraic, relational, order-theoretic, and finite-witness core** of [`RH_UNIFIED_MANUSCRIPT.md`](../RH_UNIFIED_MANUSCRIPT.md) and [`shipping_pack/`](../shipping_pack/):

- **147 headline theorems** + **39 supporting public theorems** (`186` total axiom-audited declarations in [`Main.lean`](Main.lean)).
- **Not formalized in Lean here:** complex-analytic continuation, infinite-order convergence, global prime-side RH fibre evaluation (`§7 item 6`, [Issue #1](https://github.com/TheCosmicPattern/relational-distinction/issues/1)), and universal Collatz variable-word trajectory exhaustion (`§6`, `§7 item 3`, [Issue #2](https://github.com/TheCosmicPattern/relational-distinction/issues/2)). Those analytic proofs live in prose in `RH_UNIFIED_MANUSCRIPT.md`, and the open frontiers remain explicitly isolated in [`RESULTS.md`](../RESULTS.md).

---

## Module-by-Module Proposition Ledger

| Module | Headline Count | Manuscript Sections | Key Inference Theorems (What Changes What You Can Conclude) | Key Supporting Pieces (Audited Separately) |
| :--- | :---: | :--- | :--- | :--- |
| **[`ObstructionCalculus.lean`](ResidualObstruction/ObstructionCalculus.lean)** | **80** | `§2, §4, §5.2, §6A, §6B, §8.1` | Set/relational composition omission partition (`rel_composition_omission_partition`), four-face tetrad bijection & count law (`exact_four_face_tetrad_bijection`, `four_face_count_law`), subset preservation/reflection equivalence + `E-34` counterexample (`preservation_iff_subset_contrapositive`, `fixed_X_converse_false_E34`), strict `2`-category interchange & Hilbert plaquette conservation (`residual_homotopy_2cat_interchange`, `hilbert_plaquette_conservation`), Theorem 2F holistic foundations (`flat_delta_cancellation`, `directed_preorder_recovers_kernel`, `nonradial_dalzell_polynomial_identity`), Theorem 2G operator transport & sequential defect product (`full_operator_family_transport_and_kinematic_lock`, `sequential_defect_product_law`), Corollary 2G.1 harmonic packing cleavage (`harmonic_packing_distance_cleavage`), Theorem 2C(4) cumulative relational observability (`cumulative_relational_observability_and_distinction`), Theorem 6A.2 complement-carry ruler (`complement_carry_bit_flip_ruler`, `base_b_complement_carry_and_legendre_step`), Theorem 8B torsion–inertia exact sequence & parity reversal (`relative_torsion_exact_sequence_balance`, `parity_torsion_inertia_order_reversal`), and Theorem E(d)(1) hyperbolic even-channel floor (`hyperbolic_even_channel_floor`). | Section-change coboundary (`section_change_coboundary`), adjunction pair (`exists_adj_pullback`, `pullback_adj_forall`), three-cell disjointness, and arithmetic sum/XOR lemmas (see the supporting reports in [`Main.lean`](Main.lean), beginning at `section_change_coboundary`). |
| **[`CollatzOrder.lean`](ResidualObstruction/CollatzOrder.lean)** | **26** | `§6, §6A` | **Arbitrary-map pure-order uniqueness** (`pure_order_halving_uniqueness_unrestricted`, `all_base_pure_order_overtake_uniqueness`: identifies `T_b` among *all* positive-integer maps from inversion counts alone, with no monotonicity premise); **well-founded descent equivalence** (`strict_descent_iff_reaches_one`, `well_founded_strict_descent_iff_reaches_unit`); **cone-free seam & virtual-lens collapse** (`pure_order_antisymmetry_seam_collapse`, `virtual_lens_order_faithful_collapse`, `poset_seam_collapse_T31`); **zero-seam odd/even pair collapse** (`odd_even_pair_collapse_T31`, reducing convergence to `forall y >= 1, exists s, t, T^s(6y+1) = T^t(y)`); **all-base 4-way exclusivity interlock** (`multiplicity_of_exclusivity_interlock`); **involution duality uniqueness** (`involution_duality_iff_q_eq_1`, `general_involution_duality_parity_cancel`); and variable-word triangular transport (`collatz_variable_word_triangular`). | Fixed-branch arithmetic counts (`prop5A_d_even_zero`, `prop5A_d_odd_count`), oriented `b_{6k+4}` reconstruction (`oriented_b6k4_reconstruction_T31`), and affine suffix scaling (`affine_commutator_suffix_scaling`, `affine_conservation_gamma`) — kept separate from the unrestricted arbitrary-map uniqueness theorem above. |
| **[`EulerCocycle.lean`](ResidualObstruction/EulerCocycle.lean)** | **11** | `§5.2, §6` | Zero-`gcd` biprime Euler cocycle and rank-1 superposition zero criterion (`euler_cocycle_biprime`, `euler_cocycle_superposition_zero_iff`), order-3 cumulant superposition & equal-weight cancellation (`cumulant_order3_superposition`, `cumulant_order3_equal_weight_zero`), PSD cone closure & non-interlacing fold sign flip (`non_interlacing_fold_sign_flip`), `2×2` Schur completion (`schur_2x2_completion`), resolvent mixture identity, and Collatz two-face odd/even steps. | — |
| **[`RelationalDifference.lean`](ResidualObstruction/RelationalDifference.lean)** | **11** | `§5.2` (`Theorem E(d)`) | Exact 3-point relational difference reconstruction (`diff012_reconstruct_lo`, `diff012_reconstruct_hi`), even-multiplier unit-modulus lock (`even_multiplier_unit_modulus`), on-line `2×2` Toeplitz PSD vs. off-unit skewed cubic witness (`toeplitz_online_2x2_psd`, `skew_m2_cubic_factorization`, `skew_m2_off_unit_witness`), and exact chain/non-chain split (`chain_nonchain_split_exact`). | — |
| **[`NonsymmetricPrimeFlux.lean`](ResidualObstruction/NonsymmetricPrimeFlux.lean)** | **10** | `§5.2A–§5.2B` (`Prop. D1`, `Thms P1–P2+`) | Four-sample distinct vs. related split and coincidence rank-1 collapse (`four_sample_distinct_split`, `four_sample_rank1_at_coincidence`), two-copy baseline conservation, single-prime local-positivity no-go minor (`local_positivity_nogo_minor`), Vandermonde `2×2` signature, conjugate-pair negative square, and theta-cell alternant factorizations (`alternant_r2_factorization`, `alternant_r3_concrete_1494`, `alternant_P1_P2_pos_int`). | — |
| **[`V4Projectors.lean`](ResidualObstruction/V4Projectors.lean)** | **6** | `§6B, §8.1` (`Thm 8`, `Thm 8A`) | `V_4` projector completeness & quadratic syzygy `P_{-,-} t = -2(P_{+,-} rho)(P_{-,+} rho)` (`v4_completeness`, `v4_quadratic_syzygy`), compatibility vs. pair-obstruction separation (`j_amb_vanishing_iff`, `j_pair_vanishing_iff`, `v4_mutual_not_exclusion`), and arbitrary-`n` even-weight parity blindness (`even_weight_parity_blindness`). | All 10 projector idempotence/orthogonality identities (`v4_idempotent_*`, `v4_orth_*`), `j_pair_separates_real_axis`, and both directions of Theorem 8(a) (`exclusions_independent_*`, `bijection_iff_both_empty`). |
| **[`PositiveTransfer.lean`](ResidualObstruction/PositiveTransfer.lean)** | **3** | `§5.3` (`Theorem T`) | Nonnegative-weight congruence positivity transfer (`theorem_T_positivity_transfer`), contrapositive negative-witness transfer (`theorem_T_witness_transfer`), and quantitative magnitude bound (`theorem_T_magnitude_bound`). | — |

---

## How to Audit a Single Claim

1. Find the declaration name in the table above (or in [`Main.lean`](Main.lean)).
2. Open the linked `.lean` module to inspect its exact type signature, hypotheses, and proof body.
3. Run the commands above and find the declaration’s named dependency report. A theorem may use none of the permitted axioms. The build rejects a dependency outside the permitted set even when its theorem has no individual report.
4. Cross-check the corresponding finite-instance failing twin in [`RESULTS.md`](../RESULTS.md).
