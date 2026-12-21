# Map of files and references

Follow a reference to find the file a passage names. Comments and documentation count here. For repeated filenames, a bare name refers to a file in the same directory if available, otherwise to the root file. For evidence that a check ran, consult its runner and output. Regenerate this map with `python3 scripts/build_map.py` or compare it with the source using `--check`.

77 files. Entry points: `verify.py`, `verify_all.py`, `.github/workflows/verify.yml`, `lean/Main.lean`. Every program occurs on a chain of references from these files.

## The work (1)

| file | what it is | names | named by |
|---|---|---|---|
| `RH_UNIFIED_MANUSCRIPT.md` | Residual Continuation, Residual Homotopy, and Constructive Obstruction: A Unified Calculus of Arithmetic Compatibility, Spectral Positivity, and Global Closure | — | `standing-label.yml`, `release-pdfs.yml`, `build_tex.py`, `ResidualObstruction.lean`, `audit_consistency.py`, `build_map.py`, `verify_measured_record_reproduction.py`, `verify_notes_exact.py` |

## Extracts (sections of the work, kept as standalone papers) (7)

| file | what it is | names | named by |
|---|---|---|---|
| `shipping_pack/collatz_continuation_duality_and_order.tex` | Collatz continuation, involution duality, and pure-order inversions | — | `audit_consistency.py` |
| `shipping_pack/heat_plane_folds_and_column_tables.tex` | Heat-plane differential laws, fold enclosures, and column tables | — | — |
| `shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex` | An exact Honda valuation and the exclusion of fixed tiles | — | `audit_consistency.py` |
| `shipping_pack/obstruction_calculus_and_finite_witnesses.tex` | Residual homotopy calculus, $V_4$ syzygies, and finite witnesses | — | `audit_consistency.py` |
| `shipping_pack/obstruction_persistence_and_gram_phase.tex` | Three kinds of obstruction and the Gram-phase threshold | — | `audit_consistency.py`, `verify_notes_exact.py` |
| `shipping_pack/stieltjes_jacobi_chain_identities.tex` | The Stieltjes--Jacobi chain of a symmetric measure | — | `verify_chain_identities_exact.py` |
| `shipping_pack/theta_cell_flux_and_euler_mellin.tex` | Radix-cycle Euler--Mellin junction and all-order theta-cell flux | — | — |

## Build (1)

| file | what it is | names | named by |
|---|---|---|---|
| `bin/build_tex.py` | build_tex.py -- generate a TeX source from RH_UNIFIED_MANUSCRIPT.md. | `RH_UNIFIED_MANUSCRIPT.md` | `release-pdfs.yml`, `verify.yml`, `audit_consistency.py` |

## Runners and gates (4)

| file | what it is | names | named by |
|---|---|---|---|
| `scripts/audit_consistency.py` | Stdlib-only programmatic manuscript-to-verifier consistency & boundary auditor. | `verify.yml`, `AGENTS.md`, `AI_USE.md`, `CHANGELOG.md`, `CITATION.cff`, `CONTRIBUTING.md`, `ERRATA.md`, `FOR_REVIEWERS.md`, `MAP.md`, `NOTATION.md`, `NOTICE`, `OUTSIDE_REPORTS.md`, `PROVENANCE_AND_STANDING.md`, `README.md`, `RESULTS.md`, `RH_UNIFIED_MANUSCRIPT.md`, `SECURITY.md`, `build_tex.py`, `Main.lean`, `lean/README.md`, `lakefile.toml`, `requirements.txt`, `build_map.py`, `heat_plane.py`, `verify_arb_certified.py`, `verify_collatz_duality_and_order_exact.py`, `verify_notes_exact.py`, `verify_obstruction_calculus_exact.py`, `verify_pari_arithmetic.gp`, `verify_prime_lattice_flux_exact.py`, `verify_relational_arithmetic.py`, `verify_z3_adversarial.py`, `collatz_continuation_duality_and_order.tex`, `honda_valuation_and_fixed_tile_exclusion.tex`, `obstruction_calculus_and_finite_witnesses.tex`, `obstruction_persistence_and_gram_phase.tex`, `sources/README.md`, `verify.py`, `verify_all.py` | `release-pdfs.yml`, `verify.yml`, `Main.lean`, `build_map.py`, `verify.py` |
| `scripts/build_map.py` | Build MAP.md from file descriptions and textual references. | `config.yml`, `counterexample.yml`, `standing-label.yml`, `verifier-defect.yml`, `release-pdfs.yml`, `verify.yml`, `.gitignore`, `CITATION.cff`, `LICENSE`, `MAP.md`, `NOTICE`, `RH_UNIFIED_MANUSCRIPT.md`, `Main.lean`, `lake-manifest.json`, `lakefile.toml`, `lean-toolchain`, `requirements.txt`, `audit_consistency.py`, `verify.py`, `verify_all.py` | `audit_consistency.py` |
| `verify.py` | The one entry point: | `abscissa.py`, `audit_consistency.py`, `chain.py`, `developments.py`, `heat_plane.py`, `honda_height_h_exact.py`, `tiles.py`, `verify_arb_certified.py`, `verify_chain_identities_exact.py`, `verify_collatz_duality_and_order_exact.py`, `verify_measured_record_reproduction.py`, `verify_notes_exact.py`, `verify_obstruction_calculus_exact.py`, `verify_obstruction_transfer_exact.py`, `verify_pari_arithmetic.gp`, `verify_prime_lattice_flux_exact.py`, `verify_relational_arithmetic.py`, `verify_rh_joins.py`, `verify_z3_adversarial.py`, `worked_example.py`, `verify_all.py` | `release-pdfs.yml`, `verify.yml`, `audit_consistency.py`, `build_map.py`, `verify_all.py` |
| `verify_all.py` | Core verification suite (B1..B15; invoked by verify.py). | `tiles.py`, `verify_collatz_duality_and_order_exact.py`, `verify.py` | `verify.yml`, `audit_consistency.py`, `build_map.py`, `honda_height_h_exact.py`, `tiles.py`, `verify_collatz_duality_and_order_exact.py`, `verify.py` |

## Formal proofs (16)

| file | what it is | names | named by |
|---|---|---|---|
| `lean/CROSS_KERNEL_MAP.md` | Cross-Kernel Formal Map — All 16 `TheCosmicPattern` Repositories | — | — |
| `lean/Main.lean` | ResidualObstruction Kernel Axiom Audit Entry Point | `ResidualObstruction.lean`, `CollatzOrder.lean`, `EulerCocycle.lean`, `JointReciprocity.lean`, `NonsymmetricPrimeFlux.lean`, `ObstructionCalculus.lean`, `PositiveTransfer.lean`, `RelationalDifference.lean`, `SceneClosureCommon.lean`, `V4Projectors.lean`, `audit_consistency.py` | `verify.yml`, `audit_consistency.py`, `build_map.py` |
| `lean/README.md` | Lean 4 Formal Core — Manuscript-to-Lean Proposition Ledger | — | `audit_consistency.py` |
| `lean/ResidualObstruction.lean` | ResidualObstruction — Zero-Mathlib Lean 4 Algebraic Core | `RH_UNIFIED_MANUSCRIPT.md`, `CollatzOrder.lean`, `EulerCocycle.lean`, `JointReciprocity.lean`, `NonsymmetricPrimeFlux.lean`, `ObstructionCalculus.lean`, `PositiveTransfer.lean`, `RelationalDifference.lean`, `SceneClosureCommon.lean`, `V4Projectors.lean` | `Main.lean`, `CollatzOrder.lean`, `PositiveTransfer.lean` |
| `lean/ResidualObstruction/CollatzOrder.lean` | Pure-Order Well-Founded Descent, Cone-Free Virtual-Lens Seam Collapse, Zero-gcd Scene Exclusion, Theorem 5, Theorem 5B, Proposition 5A, and Proposition 5C. | `ResidualObstruction.lean`, `EulerCocycle.lean`, `ObstructionCalculus.lean` | `Main.lean`, `ResidualObstruction.lean` |
| `lean/ResidualObstruction/EulerCocycle.lean` | Theorem E: | — | `Main.lean`, `ResidualObstruction.lean`, `CollatzOrder.lean`, `RelationalDifference.lean` |
| `lean/ResidualObstruction/JointReciprocity.lean` | ResidualObstruction.JointReciprocity | — | `Main.lean`, `ResidualObstruction.lean` |
| `lean/ResidualObstruction/NonsymmetricPrimeFlux.lean` | Nonsymmetric Differential & Prime-Lattice Flux Identities (Lean 4 Pure Core) | — | `release-pdfs.yml`, `Main.lean`, `ResidualObstruction.lean` |
| `lean/ResidualObstruction/ObstructionCalculus.lean` | Theorem 2A(1)–(4), Corollary 2A.1 `(2.8)`, & Proposition 6A.1: | — | `Main.lean`, `ResidualObstruction.lean`, `CollatzOrder.lean`, `PositiveTransfer.lean` |
| `lean/ResidualObstruction/PositiveTransfer.lean` | Theorem T: | `ResidualObstruction.lean`, `ObstructionCalculus.lean` | `Main.lean`, `ResidualObstruction.lean` |
| `lean/ResidualObstruction/RelationalDifference.lean` | Relational Difference Reading: | `EulerCocycle.lean` | `Main.lean`, `ResidualObstruction.lean` |
| `lean/ResidualObstruction/SceneClosureCommon.lean` | Unified Scene-Closure Common Core (`SceneClosureCommon.lean`) | — | `Main.lean`, `ResidualObstruction.lean` |
| `lean/ResidualObstruction/V4Projectors.lean` | Theorem 8A(a)–(b) & Theorem 8: | — | `Main.lean`, `ResidualObstruction.lean` |
| `lean/lake-manifest.json` | Lake manifest. | — | `build_map.py` |
| `lean/lakefile.toml` | Lake build file. | — | `audit_consistency.py`, `build_map.py` |
| `lean/lean-toolchain` | Lean toolchain pin. | — | `build_map.py` |

## Programs (19)

| file | what it is | names | named by |
|---|---|---|---|
| `scripts/abscissa.py` | Where the zeros sit, read nine ways: | `heat_plane.json`, `heat_plane.py`, `verify_obstruction_transfer_exact.py` | `verify.yml`, `chain.py`, `verify_measured_record_reproduction.py`, `verify_obstruction_transfer_exact.py`, `verify.py` |
| `scripts/chain.py` | The chain of the whole (section 5.4): | `abscissa.py`, `heat_plane.py`, `tiles.py`, `verify_chain_identities_exact.py`, `whole_chain_1300_70.json` | `release-pdfs.yml`, `verify_measured_record_reproduction.py`, `verify.py` |
| `scripts/developments.py` | Companion examples for sections 4 to 6B, one check for each statement, grouped by subject. | `verify_obstruction_transfer_exact.py` | `verify.yml`, `verify.py` |
| `scripts/heat_plane.py` | The heat plane of section 5.5, read from its stored points: | `heat_plane.json` | `verify.yml`, `abscissa.py`, `audit_consistency.py`, `chain.py`, `tiles.py`, `verify_arb_certified.py`, `verify_measured_record_reproduction.py`, `verify.py` |
| `scripts/honda_height_h_exact.py` | Lemma 2, Corollary 2.1 and Proposition 3 (section 4A), checked exactly (zero float, Fraction + int): | `verify_all.py` | `verify.py` |
| `scripts/tiles.py` | Hankel towers of the zeta measure and where they first fail: | `heat_plane.py`, `verify_arb_certified.py`, `verify_all.py` | `verify.yml`, `chain.py`, `verify_measured_record_reproduction.py`, `verify.py`, `verify_all.py` |
| `scripts/verify_arb_certified.py` | C-speed Arb ball-arithmetic certified verifier (python-flint 0.6.0 / FLINT 3 + Arb). | `heat_plane.json`, `heat_plane.py` | `verify.yml`, `audit_consistency.py`, `tiles.py`, `verify.py` |
| `scripts/verify_chain_identities_exact.py` | Exact checks for shipping_pack/stieltjes_jacobi_chain_identities.tex. | `verify_obstruction_transfer_exact.py`, `stieltjes_jacobi_chain_identities.tex` | `chain.py`, `verify.py` |
| `scripts/verify_collatz_duality_and_order_exact.py` | Exact integer verification of Theorem 5 (all-scope continuation), Proposition 5A (duality and order), Theorem 5B (scene law and cycle reduction), and Proposition 5C (carrier-free,  | `RESULTS.md`, `verify_obstruction_calculus_exact.py`, `verify_all.py` | `audit_consistency.py`, `verify.py`, `verify_all.py` |
| `scripts/verify_measured_record_reproduction.py` | Check the 21 archived measurements (M01–M16) and two later manuscript results (M17–M18). | `RH_UNIFIED_MANUSCRIPT.md`, `abscissa.py`, `chain.py`, `heat_plane.py`, `tiles.py` | `verify.py` |
| `scripts/verify_notes_exact.py` | Exact checks of section 6B, behind shipping_pack/obstruction_persistence_and_gram_phase.tex. | `RH_UNIFIED_MANUSCRIPT.md`, `verify_obstruction_transfer_exact.py`, `obstruction_persistence_and_gram_phase.tex` | `verifier-defect.yml`, `release-pdfs.yml`, `audit_consistency.py`, `verify.py` |
| `scripts/verify_obstruction_calculus_exact.py` | Exact rational/integer verification of Theorems 2A, 2B, 2C, 2D, 2E, 2F, 2G, E, 8, 8A, 8B, Proposition 6A.1, Theorem 6A.2, Corollary 8A.1 and Corollary A.3 (sections 2, 5.2, 6A, 6B, | `NOTATION.md`, `verify_obstruction_transfer_exact.py` | `audit_consistency.py`, `verify_collatz_duality_and_order_exact.py`, `verify.py` |
| `scripts/verify_obstruction_transfer_exact.py` | Exact-arithmetic verifier for the obstruction-transfer block of section 5. | `abscissa.py` | `abscissa.py`, `developments.py`, `verify_chain_identities_exact.py`, `verify_notes_exact.py`, `verify_obstruction_calculus_exact.py`, `verify_prime_lattice_flux_exact.py`, `verify.py` |
| `scripts/verify_pari_arithmetic.gp` | PARI/GP Independent Arithmetic Cross-Check (`scripts/verify_pari_arithmetic.gp`) | — | `audit_consistency.py`, `verify.py` |
| `scripts/verify_prime_lattice_flux_exact.py` | Standard-library verifier (exact Fraction + composite quadrature + live prime/Mobius checks) for Lemma D0, Proposition D1, Remark P2.1, Theorems P1, P2, P2+, D3-L, D3-0+ (subsuming | `verify_obstruction_transfer_exact.py` | `release-pdfs.yml`, `audit_consistency.py`, `verify.py` |
| `scripts/verify_relational_arithmetic.py` | Prime-side relational arithmetic verifier (`RA1`–`RA5`, zero zeros used). | — | `audit_consistency.py`, `verify.py` |
| `scripts/verify_rh_joins.py` | Join checks: | — | `verify.py` |
| `scripts/verify_z3_adversarial.py` | Automated Z3 SMT Adversarial Referee (z3-solver). | — | `verify.yml`, `audit_consistency.py`, `verify.py` |
| `scripts/worked_example.py` | The whole idea on one example anyone can check: | — | `verify.py` |

## Stored data (2)

| file | what it is | names | named by |
|---|---|---|---|
| `scripts/heat_plane.json` | Stored data (zeros, folds, survivors). | — | `abscissa.py`, `heat_plane.py`, `verify_arb_certified.py` |
| `scripts/whole_chain_1300_70.json` | Stored data (dps, nmax, h0, b, moments, tower_step). | — | `chain.py` |

## Views, record and house rules (27)

| file | what it is | names | named by |
|---|---|---|---|
| `.github/ISSUE_TEMPLATE/config.yml` | Issue chooser config (links Discussions, Pages, ERRATA). | `ERRATA.md` | `build_map.py` |
| `.github/ISSUE_TEMPLATE/counterexample.yml` | Issue form for counterexamples or proof gaps. | `RESULTS.md` | `build_map.py` |
| `.github/ISSUE_TEMPLATE/standing-label.yml` | Issue form for standing-label challenges. | `RH_UNIFIED_MANUSCRIPT.md` | `build_map.py` |
| `.github/ISSUE_TEMPLATE/verifier-defect.yml` | Issue form for broken or vacuous verifiers. | `verify_notes_exact.py` | `build_map.py` |
| `.github/workflows/release-pdfs.yml` | Release PDF & checksum workflow. | `RH_UNIFIED_MANUSCRIPT.md`, `build_tex.py`, `NonsymmetricPrimeFlux.lean`, `audit_consistency.py`, `chain.py`, `verify_notes_exact.py`, `verify_prime_lattice_flux_exact.py`, `verify.py` | `build_map.py` |
| `.github/workflows/verify.yml` | CI workflow. | `build_tex.py`, `Main.lean`, `abscissa.py`, `audit_consistency.py`, `developments.py`, `heat_plane.py`, `tiles.py`, `verify_arb_certified.py`, `verify_z3_adversarial.py`, `verify.py`, `verify_all.py` | `audit_consistency.py`, `build_map.py` |
| `.gitignore` | Ignore rules. | — | `build_map.py` |
| `AGENTS.md` | Working in this repository | — | `audit_consistency.py` |
| `AI_USE.md` | AI use in this repository | — | `audit_consistency.py` |
| `CHANGELOG.md` | Changelog | — | `audit_consistency.py` |
| `CITATION.cff` | Citation metadata. | — | `audit_consistency.py`, `build_map.py` |
| `CODE_OF_CONDUCT.md` | Contributor Covenant Code of Conduct | — | — |
| `CONTRIBUTING.md` | Contributing | — | `audit_consistency.py` |
| `ERRATA.md` | Errata — Relational Distinction | — | `config.yml`, `audit_consistency.py` |
| `FOR_REVIEWERS.md` | For Reviewers — What Stands Alone, What Is Cited, What Is Companion | — | `audit_consistency.py` |
| `LICENSE` | License. | — | `build_map.py` |
| `MAP.md` | This map (generated). | — | `audit_consistency.py`, `build_map.py` |
| `NOTATION.md` | Notation index | — | `audit_consistency.py`, `verify_obstruction_calculus_exact.py` |
| `NOTICE` | Notice. | — | `audit_consistency.py`, `build_map.py` |
| `OUTSIDE_REPORTS.md` | Found a Problem? — Relational Distinction | — | `audit_consistency.py` |
| `PROVENANCE_AND_STANDING.md` | Revision Lineage, Retired Draft Tags, and Historical Archive | — | `audit_consistency.py` |
| `README.md` | Relational Distinction — Mathematics of Admissible Relations | — | `audit_consistency.py` |
| `REFERENCES.md` | References — external cited work | — | — |
| `RESULTS.md` | Results — what is proved, what is open, and how each part is tested | — | `counterexample.yml`, `audit_consistency.py`, `verify_collatz_duality_and_order_exact.py` |
| `SECURITY.md` | Security Policy | — | `audit_consistency.py` |
| `requirements.txt` | Python requirements. | — | `audit_consistency.py`, `build_map.py` |
| `sources/README.md` | Primary sources — archival historical comparator register (not redistributed) | — | `audit_consistency.py` |

<a id="results-named-by-the-programs-that-check-them"></a>

## Results named in program descriptions

Names come from Python module docstrings and the opening text of Lean and PARI/GP files. For a numbered range, the table includes each intervening result in the same sequence. Consult the cited program for the cases it actually checks.

| result | programs |
|---|---|
| Theorem 1 | `verify_measured_record_reproduction.py` |
| Corollary 1.1 | `verify_measured_record_reproduction.py` |
| Theorem 1A | `verify_obstruction_transfer_exact.py` |
| Theorem 1′ | `abscissa.py`, `audit_consistency.py` |
| Lemma 2 | `honda_height_h_exact.py`, `verify_pari_arithmetic.gp` |
| Corollary 2.1 | `honda_height_h_exact.py` |
| Theorem 2A | `Main.lean`, `ResidualObstruction.lean`, `ObstructionCalculus.lean`, `audit_consistency.py`, `verify_obstruction_calculus_exact.py`, `verify_prime_lattice_flux_exact.py`, `verify_z3_adversarial.py` |
| Corollary 2A.1 | `Main.lean`, `ResidualObstruction.lean`, `ObstructionCalculus.lean`, `verify_obstruction_calculus_exact.py` |
| Theorem 2B | `ResidualObstruction.lean`, `ObstructionCalculus.lean`, `verify_obstruction_calculus_exact.py` |
| Theorem 2C | `ResidualObstruction.lean`, `ObstructionCalculus.lean`, `verify_obstruction_calculus_exact.py`, `worked_example.py` |
| Theorem 2D | `ResidualObstruction.lean`, `ObstructionCalculus.lean`, `verify_collatz_duality_and_order_exact.py`, `verify_obstruction_calculus_exact.py` |
| Theorem 2E | `ResidualObstruction.lean`, `ObstructionCalculus.lean`, `verify_obstruction_calculus_exact.py` |
| Theorem 2F | `Main.lean`, `ResidualObstruction.lean`, `ObstructionCalculus.lean`, `audit_consistency.py`, `verify_obstruction_calculus_exact.py` |
| Theorem 2G | `ResidualObstruction.lean`, `ObstructionCalculus.lean`, `verify_obstruction_calculus_exact.py` |
| Corollary 2G.1 | `ResidualObstruction.lean`, `ObstructionCalculus.lean`, `verify_obstruction_calculus_exact.py` |
| Proposition 3 | `honda_height_h_exact.py` |
| Theorem 4 | `tiles.py`, `verify_arb_certified.py`, `verify_measured_record_reproduction.py`, `verify_all.py` |
| Proposition 4.1 | `ResidualObstruction.lean`, `ObstructionCalculus.lean`, `verify_obstruction_calculus_exact.py` |
| Remark 4.1 | `verify_all.py` |
| Theorem 5 | `ResidualObstruction.lean`, `CollatzOrder.lean`, `verify_collatz_duality_and_order_exact.py` |
| Remark 5.1 | `verify_all.py` |
| Proposition 5.4.1 | `chain.py`, `verify_chain_identities_exact.py` |
| Theorem 5.4.2 | `chain.py`, `verify_chain_identities_exact.py` |
| Theorem 5.4.3 | `chain.py`, `verify_chain_identities_exact.py` |
| Theorem 5.4.4 | `chain.py`, `verify_chain_identities_exact.py` |
| Theorem 5.4.5 | `chain.py`, `verify_chain_identities_exact.py` |
| Proposition 5.4.6 | `verify_obstruction_transfer_exact.py` |
| Proposition 5.4.7 | `verify_chain_identities_exact.py`, `verify_measured_record_reproduction.py` |
| Theorem 5.5.1 | `heat_plane.py` |
| Theorem 5.5.2 | `heat_plane.py`, `verify_notes_exact.py` |
| Proposition 5.5.3 | `verify_chain_identities_exact.py` |
| Proposition 5.5.4 | `verify_chain_identities_exact.py`, `verify_measured_record_reproduction.py` |
| Proposition 5A | `ResidualObstruction.lean`, `CollatzOrder.lean`, `audit_consistency.py`, `verify_collatz_duality_and_order_exact.py`, `verify_obstruction_calculus_exact.py`, `verify_z3_adversarial.py` |
| Theorem 5B | `ResidualObstruction.lean`, `CollatzOrder.lean`, `verify_collatz_duality_and_order_exact.py` |
| Proposition 5C | `ResidualObstruction.lean`, `CollatzOrder.lean`, `verify_collatz_duality_and_order_exact.py`, `verify_obstruction_calculus_exact.py` |
| Theorem 6 | `developments.py`, `verify_all.py` |
| Proposition 6A.1 | `Main.lean`, `ResidualObstruction.lean`, `ObstructionCalculus.lean`, `verify_obstruction_calculus_exact.py` |
| Theorem 6A.2 | `ResidualObstruction.lean`, `ObstructionCalculus.lean`, `verify_obstruction_calculus_exact.py` |
| Proposition 6B.1 | `verify_notes_exact.py` |
| Theorem 6B.2 | `verify_notes_exact.py` |
| Theorem 6B.3 | `verify_notes_exact.py` |
| Theorem 6B.4 | `verify_notes_exact.py` |
| Theorem 7 | `verify_obstruction_transfer_exact.py` |
| Theorem 8 | `ResidualObstruction.lean`, `V4Projectors.lean`, `audit_consistency.py`, `verify_notes_exact.py`, `verify_obstruction_calculus_exact.py`, `worked_example.py` |
| Corollary 8.1 | `verify_notes_exact.py`, `verify_obstruction_calculus_exact.py` |
| Theorem 8A | `ResidualObstruction.lean`, `V4Projectors.lean`, `verify_obstruction_calculus_exact.py`, `verify_z3_adversarial.py` |
| Corollary 8A.1 | `verify_obstruction_calculus_exact.py` |
| Theorem 8B | `ResidualObstruction.lean`, `ObstructionCalculus.lean`, `verify_obstruction_calculus_exact.py` |
| Theorem A | `developments.py`, `tiles.py`, `verify_obstruction_transfer_exact.py` |
| Theorem A+ | `tiles.py` |
| Lemma A.0 | `tiles.py`, `verify_obstruction_calculus_exact.py`, `verify_pari_arithmetic.gp` |
| Corollary A.1 | `verify_obstruction_transfer_exact.py` |
| Corollary A.2 | `verify_obstruction_transfer_exact.py` |
| Corollary A.3 | `verify_obstruction_calculus_exact.py` |
| Theorem C | `verify_obstruction_transfer_exact.py` |
| Lemma D0 | `verify_prime_lattice_flux_exact.py` |
| Proposition D1 | `ResidualObstruction.lean`, `NonsymmetricPrimeFlux.lean`, `verify_prime_lattice_flux_exact.py` |
| Theorem D3-0+ | `audit_consistency.py`, `verify_prime_lattice_flux_exact.py` |
| Theorem D3-L | `verify_prime_lattice_flux_exact.py` |
| Theorem D3-M | `audit_consistency.py`, `verify_prime_lattice_flux_exact.py` |
| Theorem D3-T | `verify_obstruction_calculus_exact.py`, `verify_prime_lattice_flux_exact.py` |
| Proposition D3.1 | `verify_prime_lattice_flux_exact.py` |
| Theorem E | `ResidualObstruction.lean`, `EulerCocycle.lean`, `ObstructionCalculus.lean`, `RelationalDifference.lean`, `verify_arb_certified.py`, `verify_obstruction_calculus_exact.py`, `verify_pari_arithmetic.gp`, `verify_relational_arithmetic.py`, `verify_z3_adversarial.py` |
| Theorem F | `abscissa.py` |
| Theorem N | `abscissa.py`, `developments.py`, `verify_notes_exact.py`, `verify_obstruction_transfer_exact.py` |
| Theorem N+ | `verify_obstruction_transfer_exact.py` |
| Theorem P1 | `ResidualObstruction.lean`, `NonsymmetricPrimeFlux.lean`, `verify_obstruction_calculus_exact.py`, `verify_prime_lattice_flux_exact.py` |
| Theorem P2 | `ResidualObstruction.lean`, `NonsymmetricPrimeFlux.lean`, `verify_prime_lattice_flux_exact.py` |
| Theorem P2+ | `ResidualObstruction.lean`, `NonsymmetricPrimeFlux.lean`, `verify_prime_lattice_flux_exact.py` |
| Remark P2.1 | `verify_prime_lattice_flux_exact.py` |
| Theorem R | `verify_obstruction_transfer_exact.py` |
| Theorem T | `ResidualObstruction.lean`, `PositiveTransfer.lean`, `verify_obstruction_transfer_exact.py` |
| Corollary T.1 | `verify_obstruction_transfer_exact.py` |

## Stated in the manuscript and named by no program's description

By name only: a result can still be checked by a program that describes it in other words. These are the places to look first.

none

## Named in a program's description and not a result heading of the manuscript

| name | programs |
|---|---|
| Theorem 1 | `verify_measured_record_reproduction.py` |
| Remark 4.1 | `verify_all.py` |
| Proposition D3.1 (an earlier name the manuscript records as subsumed) | `verify_prime_lattice_flux_exact.py` |

## Derivation ledger: which law each proof uses

Read from the proofs themselves. A law is listed where the proof names it at the step where it acts; "classical" marks a step the proof itself calls classical. A result listed with no law is produced by classical means, and the calculus reads its statement.

68 results. Law 1 is used in 10; Law 2 is used in 23; Law 3 is used in 21; Law 4 is used in 24. 58 proofs use a law, or a result of the monograph that is one (Theorem T, R, C; Lemma D0), at a named step; 10 use none.

| result | laws named in the proof | through | classical step named |
|---|---|---|---|
| Theorem 2A | 1, 2, 3, 4 | Theorem T | — |
| Corollary 2A.1 | 2 | — | — |
| Theorem 2B | 2, 4 | — | — |
| Theorem 2C | 1, 4 | — | — |
| Theorem 2D | 3 | — | — |
| Theorem 2E | 2 | — | — |
| Theorem 2F | 1, 2, 3 | — | — |
| Theorem 2G | 1, 2, 4 | — | — |
| Corollary 2G.1 | 2, 3, 4 | — | — |
| Theorem 1′ | — | — | yes |
| Corollary 1.1 | — | — | yes |
| Theorem F | — | — | yes |
| Theorem 1A | 3 | — | — |
| Lemma 2 | 2 | — | yes |
| Corollary 2.1 | 2 | — | — |
| Proposition 3 | 2 | — | — |
| Proposition 4.1 | 2, 3 | — | yes |
| Theorem 4 | — | — | yes |
| Lemma A.0 | — | — | yes |
| Theorem A | 4 | Theorem R, Theorem T | — |
| Corollary A.1 | — | Theorem C | — |
| Corollary A.2 | 4 | Theorem T | — |
| Theorem A+ | 4 | Theorem T | — |
| Corollary A.3 | 4 | Theorem R | yes |
| Theorem E | 2 | — | yes |
| Lemma D0 | — | — | yes |
| Proposition D1 | 3 | Lemma D0 | yes |
| Theorem D3-L | 2 | Lemma D0 | yes |
| Theorem D3-0+ | 3 | Lemma D0 | yes |
| Theorem D3-M | — | Lemma D0 | yes |
| Theorem D3-T | 2, 3, 4 | — | yes |
| Theorem P1 | 3 | — | yes |
| Theorem P2 | — | — | yes |
| Theorem P2+ | — | — | yes |
| Remark P2.1 | 4 | — | — |
| Theorem T | 4 | — | — |
| Corollary T.1 | — | Theorem T | — |
| Master Spectral Obstruction Theorem | 3 | — | yes |
| Proposition 5.4.1 | 3, 4 | — | — |
| Theorem 5.4.2 | 4 | — | yes |
| Theorem 5.4.3 | 4 | — | yes |
| Theorem 5.4.4 | 4 | — | yes |
| Theorem 5.4.5 | — | Theorem R | yes |
| Proposition 5.4.6 | 3 | Theorem R | — |
| Proposition 5.4.7 | 3 | Theorem R | — |
| Theorem 5.5.1 | 2 | — | — |
| Theorem 5.5.2 | 2 | — | yes |
| Proposition 5.5.3 | — | — | yes |
| Proposition 5.5.4 | 4 | — | yes |
| Theorem 5 | 2 | — | — |
| Proposition 5A | 1, 3 | — | — |
| Theorem 5B | 2 | — | yes |
| Proposition 5C | 1, 2, 3 | — | yes |
| Proposition 6A.1 | 1, 3 | — | — |
| Theorem 6A.2 | 2 | — | — |
| Theorem 6 | 4 | — | yes |
| Theorem 7 | 2, 4 | Theorem T | — |
| Theorem 8 | 1, 3 | — | — |
| Corollary 8.1 | 1 | — | — |
| Proposition 6B.1 | 2, 4 | — | — |
| Theorem 6B.2 | 2 | — | yes |
| Theorem 6B.3 | 3 | — | — |
| Theorem 6B.4 | 4 | — | — |
| Theorem 8B | 1, 3, 4 | — | yes |
| Lemma A.0$_\chi$ | — | — | yes |
| Theorem A$_\chi$ | 4 | Theorem R, Theorem T | — |
| Corollary 8A.1 | 4 | — | — |
| Theorem 8A | 3 | Theorem R, Theorem T | yes |
