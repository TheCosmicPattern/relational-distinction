import ResidualObstruction.ObstructionCalculus
import ResidualObstruction.V4Projectors
import ResidualObstruction.CollatzOrder
import ResidualObstruction.PositiveTransfer
import ResidualObstruction.EulerCocycle
import ResidualObstruction.RelationalDifference
import ResidualObstruction.NonsymmetricPrimeFlux
import ResidualObstruction.SceneClosureCommon
import ResidualObstruction.JointReciprocity
import Lean

/-!
# ResidualObstruction Kernel Axiom Audit Entry Point

`lake build` prints the exact Lean 4 axioms used by every headline theorem below
(confirming zero `sorryAx` and zero custom axioms); `lake exe check` prints the
verified summary count checked by `scripts/audit_consistency.py`.

The named reports below cover the catalogue. A theorem that is not named there
would escape them, so the compiler also walks every theorem of the imported
`ResidualObstruction` modules, generated lemmas included, and stops the build
at the first one that depends on anything other than `propext`,
`Classical.choice` or `Quot.sound`.

A theorem belongs to the walk when its name, or the name it was written under,
begins with `ResidualObstruction`, or when one of the `ResidualObstruction`
modules declares it. The second and third tests are needed: a `private theorem`
is compiled under a name that begins with `_private`, so a test of the compiled
name alone passes over all of them, and a theorem written before a file's
`namespace` line carries no prefix at all.
-/

open Lean in
elab "compiledTheoremAudit" : term => do
  let env ← getEnv
  let ours : Name → Bool := fun name =>
    (`ResidualObstruction).isPrefixOf ((privateToUserName? name).getD name) ||
    (match env.getModuleIdxFor? name with
     | some idx => (`ResidualObstruction).isPrefixOf env.header.moduleNames[idx.toNat]!
     | none => false)
  let mut checked : Nat := 0
  for (name, info) in env.constants do
    if info.isTheorem && ours name then
      for ax in ← collectAxioms name do
        unless [`propext, `Classical.choice, `Quot.sound].contains ax do
          throwError "unapproved dependency {ax} in {(privateToUserName? name).getD name}"
      checked := checked + 1
  if checked == 0 then throwError "no ResidualObstruction theorem declarations imported"
  logInfo m!"Checked axiom dependencies for {checked} compiled ResidualObstruction theorems"
  return mkNatLit checked

private def auditedCount : Nat := compiledTheoremAudit

-- Theorem 2A(1)–(4), Corollary 2A.1, & Proposition 6A.1
#print axioms ResidualObstruction.two_step_comparative_transport
#print axioms ResidualObstruction.residual_split_telescoping
#print axioms ResidualObstruction.composition_cocycle_int
#print axioms ResidualObstruction.differential_cancellation_linear
#print axioms ResidualObstruction.preservation_iff_subset_contrapositive
#print axioms ResidualObstruction.reflection_iff_subset_forward
#print axioms ResidualObstruction.fixed_X_converse_false_E34
#print axioms ResidualObstruction.three_cell_partition
#print axioms ResidualObstruction.homological_bridge_cor2A1
#print axioms ResidualObstruction.base_refinement_rank_split
#print axioms ResidualObstruction.adjacent_base_duality
#print axioms ResidualObstruction.base_reversal_involution
#print axioms ResidualObstruction.invariant_inner_product_ortho
#print axioms ResidualObstruction.quantitative_obstruction_compose
#print axioms ResidualObstruction.residual_homotopy_conjugation
#print axioms ResidualObstruction.parallel_morphism_torsor
#print axioms ResidualObstruction.composed_ambiguity_boundary
#print axioms ResidualObstruction.modulation_conjugation_preserves_partition
#print axioms ResidualObstruction.unsigned_channel_conservation
#print axioms ResidualObstruction.grothendieck_unsigned_pair_cancellation
#print axioms ResidualObstruction.minimal_packing_pin_rerouting
#print axioms ResidualObstruction.rectangular_homotopy_leibniz
#print axioms ResidualObstruction.graded_cochain_leibniz
#print axioms ResidualObstruction.character_convolution_v4
#print axioms ResidualObstruction.schur_form_composition_identity
#print axioms ResidualObstruction.rel_composition_omission_partition
#print axioms ResidualObstruction.hilbert_displacement_cauchy_schwarz
#print axioms ResidualObstruction.joint_gram_schur_increment_nonneg
#print axioms ResidualObstruction.nested_scope_pythagorean_conservation
#print axioms ResidualObstruction.unitary_involution_reflection_defect
#print axioms ResidualObstruction.additivity_defect_leibniz
#print axioms ResidualObstruction.residual_homotopy_2cat_interchange
#print axioms ResidualObstruction.hilbert_plaquette_conservation
#print axioms ResidualObstruction.residual_circuit_complementarity_and_saturation
#print axioms ResidualObstruction.zoom_induced_collision_decomposition
#print axioms ResidualObstruction.dynamic_base_interaction_annihilation
#print axioms ResidualObstruction.planar_tree_root_telescoping
#print axioms ResidualObstruction.delayed_observation_congruence_iff
#print axioms ResidualObstruction.reassociation_displacement_identity
#print axioms ResidualObstruction.dynamic_self_feedback_telescoping
#print axioms ResidualObstruction.complement_carry_bit_flip_ruler
#print axioms ResidualObstruction.self_expanding_hamming_cookie_cutter
#print axioms ResidualObstruction.hyperbolic_even_channel_floor
#print axioms ResidualObstruction.exact_four_face_tetrad_bijection
#print axioms ResidualObstruction.four_face_count_law
#print axioms ResidualObstruction.stride_image_is_kernel_annihilator
#print axioms ResidualObstruction.uniform_fibre_count

-- Theorem 2F (Holistic foundations: implicit lens, flat delta-cancellation, cavitation, lensing, preorder, Dalzell)
#print axioms ResidualObstruction.projector_residual_complement
#print axioms ResidualObstruction.flat_delta_cancellation
#print axioms ResidualObstruction.flat_delta_phase_sum_zero
#print axioms ResidualObstruction.cascade_cavitation_monotone_and_return
#print axioms ResidualObstruction.lensing_aliasing_growth
#print axioms ResidualObstruction.non_topographic_gradient_split
#print axioms ResidualObstruction.directed_preorder_recovers_kernel
#print axioms ResidualObstruction.nonradial_dalzell_polynomial_identity
#print axioms ResidualObstruction.self_dual_calibration_lock_and_transported_lens
#print axioms ResidualObstruction.two_reading_metric_orthogonal_invariant
#print axioms ResidualObstruction.two_reading_det_reflection_separation
#print axioms ResidualObstruction.two_reading_composition_transport
#print axioms ResidualObstruction.full_operator_family_transport_and_kinematic_lock
#print axioms ResidualObstruction.distinction_cotransitive_and_contravariant
#print axioms ResidualObstruction.sequential_defect_product_law
#print axioms ResidualObstruction.complementary_excursion_commutator
#print axioms ResidualObstruction.galois_opposition_triple_not_and_commutator
#print axioms ResidualObstruction.two_stage_bound_false_fit_partition
#print axioms ResidualObstruction.parity_torsion_inertia_order_reversal
#print axioms ResidualObstruction.odd_cycle_alternating_sum_inverse
#print axioms ResidualObstruction.relative_torsion_exact_sequence_balance
#print axioms ResidualObstruction.circuit_nilpotence_index_and_path_exponent
#print axioms ResidualObstruction.harmonic_packing_distance_cleavage
#print axioms ResidualObstruction.midy_vinculum_half_period_complement
#print axioms ResidualObstruction.fibre_state10_iff_failure_cover
#print axioms ResidualObstruction.section_coboundary_three_route_cancel_and_top_slope
#print axioms ResidualObstruction.base_b_complement_carry_and_legendre_step
#print axioms ResidualObstruction.primordial_role_swap_and_over_under_binomial
#print axioms ResidualObstruction.three_axis_independence_no_conflation
#print axioms ResidualObstruction.vantage_eversion_cayley_bridge
#print axioms ResidualObstruction.cumulative_relational_observability_and_distinction
#print axioms ResidualObstruction.all_base_multiway_unattained_joint_distinction
#print axioms ResidualObstruction.cumulative_pythagorean_observability_tower

-- Theorem 8A & Theorem 8
#print axioms ResidualObstruction.v4_completeness
#print axioms ResidualObstruction.v4_quadratic_syzygy
#print axioms ResidualObstruction.j_amb_vanishing_iff
#print axioms ResidualObstruction.j_pair_vanishing_iff
#print axioms ResidualObstruction.v4_mutual_not_exclusion
#print axioms ResidualObstruction.even_weight_parity_blindness

-- Theorem 5, Theorem 5B, Proposition 5A, & Proposition 5C (Pure-Order, Virtual-Lens, & Zero-gcd Closure)
#print axioms ResidualObstruction.affine_commutator_constant
#print axioms ResidualObstruction.involution_duality_iff_q_eq_1
#print axioms ResidualObstruction.general_involution_duality_parity_cancel
#print axioms ResidualObstruction.complement_pair_conservation_general
#print axioms ResidualObstruction.complement_pair_conservation_iff_3x_plus_1
#print axioms ResidualObstruction.adjacent_offset_alias
#print axioms ResidualObstruction.theorem5_scope_factorization
#print axioms ResidualObstruction.theorem5_descent_bound
#print axioms ResidualObstruction.prop5A_d_sum
#print axioms ResidualObstruction.collatz_variable_word_triangular
#print axioms ResidualObstruction.collatz_unipotent_diagonalization
#print axioms ResidualObstruction.pure_order_overtake_characterization
#print axioms ResidualObstruction.pure_order_halving_uniqueness
#print axioms ResidualObstruction.pure_order_halving_uniqueness_unrestricted
#print axioms ResidualObstruction.strict_descent_iff_reaches_one
#print axioms ResidualObstruction.well_founded_strict_descent_iff_reaches_unit
#print axioms ResidualObstruction.pure_order_antisymmetry_seam_collapse
#print axioms ResidualObstruction.universal_coalescence_lens_collapse
#print axioms ResidualObstruction.virtual_lens_order_faithful_collapse
#print axioms ResidualObstruction.poset_seam_collapse_T31
#print axioms ResidualObstruction.zero_gcd_scene_floor_and_remainder_exclusion
#print axioms ResidualObstruction.alternate_odd_shift_subunit_and_torsion_trap
#print axioms ResidualObstruction.zero_carry_high_bit_quotient_step
#print axioms ResidualObstruction.collatz_all_splits_return_equation
#print axioms ResidualObstruction.all_base_pure_order_overtake_uniqueness
#print axioms ResidualObstruction.with_vs_without_scene_tessellation_and_inward_coalescence
#print axioms ResidualObstruction.multiplicity_of_exclusivity_interlock
#print axioms ResidualObstruction.multiway_cumulative_inward_coalescence_and_dyadic_tower
#print axioms ResidualObstruction.odd_even_pair_collapse_T31

-- Theorem T
#print axioms ResidualObstruction.theorem_T_positivity_transfer
#print axioms ResidualObstruction.theorem_T_witness_transfer
#print axioms ResidualObstruction.theorem_T_magnitude_bound

-- Theorem E (Euler cocycle, cumulants, Schur completion, & Collatz two-face)
#print axioms ResidualObstruction.euler_cocycle_biprime
#print axioms ResidualObstruction.euler_cocycle_superposition_rank1
#print axioms ResidualObstruction.euler_cocycle_superposition_zero_iff
#print axioms ResidualObstruction.psd_cone_closed_under_addition
#print axioms ResidualObstruction.non_interlacing_fold_sign_flip
#print axioms ResidualObstruction.cumulant_order3_superposition
#print axioms ResidualObstruction.cumulant_order3_equal_weight_zero
#print axioms ResidualObstruction.schur_2x2_completion
#print axioms ResidualObstruction.resolvent_mixture_identity
#print axioms ResidualObstruction.collatz_two_face_odd_step
#print axioms ResidualObstruction.collatz_two_face_even_step

-- Theorem E(d) (Relational Difference Reading)
#print axioms ResidualObstruction.diff012_reconstruct_lo
#print axioms ResidualObstruction.diff012_reconstruct_hi
#print axioms ResidualObstruction.even_multiplier_unit_modulus
#print axioms ResidualObstruction.skew_joint_null_unit
#print axioms ResidualObstruction.toeplitz_2x2_pair_minor
#print axioms ResidualObstruction.skew_m2_cubic_factorization
#print axioms ResidualObstruction.skew_m2_off_unit_witness
#print axioms ResidualObstruction.diff2_constant_annihilated
#print axioms ResidualObstruction.diff2_additive
#print axioms ResidualObstruction.toeplitz_online_2x2_psd
#print axioms ResidualObstruction.chain_nonchain_split_exact

-- Proposition D1 & Theorems P1, P2, P2+
#print axioms ResidualObstruction.four_sample_distinct_split
#print axioms ResidualObstruction.four_sample_related_split
#print axioms ResidualObstruction.four_sample_rank1_at_coincidence
#print axioms ResidualObstruction.two_copy_baseline_conservation
#print axioms ResidualObstruction.local_positivity_nogo_minor
#print axioms ResidualObstruction.vandermonde_2x2_signature
#print axioms ResidualObstruction.conjugate_pair_neg_square
#print axioms ResidualObstruction.alternant_r2_factorization
#print axioms ResidualObstruction.alternant_r3_concrete_1494
#print axioms ResidualObstruction.alternant_P1_P2_pos_int

-- Unified Scene-Closure Common Core (bridging all 16 TheCosmicPattern repositories)
#print axioms ResidualObstruction.chain_homotopy_annihilator_int
#print axioms ResidualObstruction.bezout_annihilator_combination
#print axioms ResidualObstruction.binary_height_wall_exponent_two
#print axioms ResidualObstruction.smith_determinant_separation
#print axioms ResidualObstruction.finite_flat_trace_split_exact
#print axioms ResidualObstruction.honda_height_gain_identity
#print axioms ResidualObstruction.chiral_surplus_one_half_closure
#print axioms ResidualObstruction.homochiral_vanishing_and_heterochiral_sign_lock
#print axioms ResidualObstruction.sweep_margin_color_free_bound
#print axioms ResidualObstruction.weyl_casimir_lagrange_packing
#print axioms ResidualObstruction.collatz_carry_chord_coalescence
#print axioms ResidualObstruction.all_base_root_diamond_identity
#print axioms ResidualObstruction.arbitrary_arity_parity_bit_retention
#print axioms ResidualObstruction.typed_absence_non_collapse
#print axioms ResidualObstruction.coarsened_sum_false_join_count
#print axioms ResidualObstruction.complement_polarized_horn_exact
#print axioms ResidualObstruction.boolean_law2_and_polar_collapse
#print axioms ResidualObstruction.exact_order_invariant_sum
#print axioms ResidualObstruction.hamming_grammar_uniqueness_r3
#print axioms ResidualObstruction.hamming7_chart_bijection_16_vs_128
#print axioms ResidualObstruction.rubicon_c3_carrier_bias_separation
#print axioms ResidualObstruction.cographic_cut_distance_repair_bound
#print axioms ResidualObstruction.fock_parity_even_odd_balance
#print axioms ResidualObstruction.rectangular_bbp_exact_rational_witness
#print axioms ResidualObstruction.bbp_shrinkage_loss_vs_signal_inversion
#print axioms ResidualObstruction.ym_three_link_sweep_gap_trichotomy
#print axioms ResidualObstruction.ns_equal_length_sign_placement_dichotomy
#print axioms ResidualObstruction.hodge_e4_degree_four_action_split
#print axioms ResidualObstruction.axioms_signed_vs_absolute_reconstruction_41
#print axioms ResidualObstruction.axioms_polar_torsion_vs_metric_residual
#print axioms ResidualObstruction.prismatic_21_gcd_vs_retained_factors_and_sum999_twin
#print axioms ResidualObstruction.bounded_graph_five_vs_six_link_repair_collapse
#print axioms ResidualObstruction.binary_midy_pointwise_affine_barrier
#print axioms ResidualObstruction.abelian_order_census_xor_mod4_trichotomy
#print axioms ResidualObstruction.unbounded_order_witness_prime_divisor
#print axioms ResidualObstruction.stereoscopic_sum_diff_coboundary_and_local_shift_separation
#print axioms ResidualObstruction.binary_power_radices_trapped_on_plane_A_vs_decimal_exchange
#print axioms ResidualObstruction.desarguesian_spread_saturation_unique_d3
#print axioms ResidualObstruction.mask61_visible_zero_full_carry_and_five_component_involution
#print axioms ResidualObstruction.composite_readout_complement_kernel_identity

/-!
## SUPPORTING THEOREMS (axiom-audited; not counted among the headline theorems)

Every other public theorem of the nine modules. The private lemmas have no report of their own here;
the compiled walk above reaches them.
The first group are clauses the manuscript states and whose headline form is audited above; the second
group are the lemmas those proofs rest on.
-/

-- stated clauses: (2.4) section change; the adjunction behind `(2.7a)`; three-cell disjointness; Theorem 8A(a)
-- idempotents and orthogonality; J_pair on the real axis; Theorem 8(a) both directions; the affine commutator's
-- suffix scaling; gamma conservation of Proposition 5A(a); both halves of Proposition 5A(d)
#print axioms ResidualObstruction.section_change_coboundary
#print axioms ResidualObstruction.exists_adj_pullback
#print axioms ResidualObstruction.pullback_adj_forall
#print axioms ResidualObstruction.three_cell_disjoint_clean_mixed
#print axioms ResidualObstruction.three_cell_disjoint_pure_mixed
#print axioms ResidualObstruction.second_diff_vanishes
#print axioms ResidualObstruction.v4_idempotent_PP
#print axioms ResidualObstruction.v4_idempotent_PM
#print axioms ResidualObstruction.v4_idempotent_MP
#print axioms ResidualObstruction.v4_idempotent_MM
#print axioms ResidualObstruction.v4_orth_PP_PM
#print axioms ResidualObstruction.v4_orth_PP_MP
#print axioms ResidualObstruction.v4_orth_PP_MM
#print axioms ResidualObstruction.v4_orth_PM_MP
#print axioms ResidualObstruction.v4_orth_PM_MM
#print axioms ResidualObstruction.v4_orth_MP_MM
#print axioms ResidualObstruction.j_pair_separates_real_axis
#print axioms ResidualObstruction.exclusions_independent_inj_not_surj
#print axioms ResidualObstruction.exclusions_independent_surj_not_inj
#print axioms ResidualObstruction.bijection_iff_both_empty
#print axioms ResidualObstruction.affine_commutator_suffix_scaling
#print axioms ResidualObstruction.affine_conservation_gamma
#print axioms ResidualObstruction.prop5A_d_even_zero
#print axioms ResidualObstruction.prop5A_d_odd_count
#print axioms ResidualObstruction.oriented_b6k4_reconstruction_T31
#print axioms ResidualObstruction.unattained_cell_xor_obstruction
#print axioms ResidualObstruction.three_modulus_reciprocity_and_apposition
#print axioms ResidualObstruction.step_order_commutator_exact
#print axioms ResidualObstruction.mod24_nonsquare_mass
#print axioms ResidualObstruction.one_bit_horizon_parity_uniqueness
#print axioms ResidualObstruction.complement_inversion_commutator
#print axioms ResidualObstruction.factor3_boundary_sharpening_and_twins
#print axioms ResidualObstruction.two_scene_eversion_armature
#print axioms ResidualObstruction.precipitated_offset_differential_spine
#print axioms ResidualObstruction.first_equal_slope_zero_branch
#print axioms ResidualObstruction.first_equal_slope_telescoping_identity
#print axioms ResidualObstruction.first_equal_slope_strict_flip_sign
#print axioms ResidualObstruction.first_equal_slope_d1_mod9_mod6
#print axioms ResidualObstruction.first_equal_slope_six_flip_families_and_mirror
#print axioms ResidualObstruction.oddIndices3q_majorize_of_lead
#print axioms ResidualObstruction.first_equal_slope_trajectory_flip
#print axioms ResidualObstruction.first_equal_slope_flip_from_start
#print axioms ResidualObstruction.hammingFold_xor
#print axioms ResidualObstruction.hammingFold_zero
#print axioms ResidualObstruction.hammingFold_single_bit
#print axioms ResidualObstruction.hamming_single_error_decode
#print axioms ResidualObstruction.three_link_sweep_gap_bound
#print axioms ResidualObstruction.odd_modulus_signed_vs_absolute_separation
#print axioms ResidualObstruction.carry_ring_base_free_involution

-- lemmas
#print axioms ResidualObstruction.bezout_nat
#print axioms ResidualObstruction.blockMul_action
#print axioms ResidualObstruction.geomSum_mul
#print axioms ResidualObstruction.xorPrefix_congr
#print axioms ResidualObstruction.xorPrefix_flip
#print axioms ResidualObstruction.xorPrefix_unit0
#print axioms ResidualObstruction.all_zero_of_sum_zero
#print axioms ResidualObstruction.sumRange_le_sumNat
#print axioms ResidualObstruction.sumRange_mul_const
#print axioms ResidualObstruction.sumRange_nonneg
#print axioms ResidualObstruction.sumRange_zero_of_all_zero
#print axioms ResidualObstruction.sumRange_sub
#print axioms ResidualObstruction.sumRange_congr
#print axioms ResidualObstruction.sumRange_shift_one
#print axioms ResidualObstruction.sumRange_cyclic_shift

def main : IO Unit := do
  IO.println "Lean 4 ResidualObstruction kernel: all 190 headline theorems verified (zero sorry)."
  IO.println s!"Dependencies checked at build time for {auditedCount} compiled ResidualObstruction theorems. To replay: lake env lean Main.lean"
