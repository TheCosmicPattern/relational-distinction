import ResidualObstruction.ObstructionCalculus
import ResidualObstruction.V4Projectors
import ResidualObstruction.CollatzOrder
import ResidualObstruction.PositiveTransfer
import ResidualObstruction.EulerCocycle
import ResidualObstruction.RelationalDifference
import ResidualObstruction.NonsymmetricPrimeFlux
import ResidualObstruction.SceneClosureCommon

/-!
# ResidualObstruction — Zero-Mathlib Lean 4 Algebraic Core

Self-contained Lean 4 formalization (`Init` only, zero `sorry`, `warningAsError = true`) backing the
algebraic/integer core of `RH_UNIFIED_MANUSCRIPT.md` and `shipping_pack/*.tex`:
- `ObstructionCalculus`: Theorem 2A(1)–(4) incl. the four-face tetrad, fibre State `(1, 0)` vs. `(1, 1)` decision,
  and count law, Theorems 2B–2G, Corollary 2G.1 (arbitrary-dimension packing-distance cleavage & Midy vinculum complement),
  Corollary 2A.1 `(2.8)`, Proposition 4.1 (three-route section-change cancellation & top-slope sharpness),
  Prop. 6A.1, Theorem 6A.2 (base-`b` & bit-flip ruler cancellation, $q = 1$ clause, cookie-cutter lengths),
  Theorem 8B, Theorem E(d)(1) hyperbolic floor, & unsigned channel laws
- `V4Projectors`: Theorem 8A(a)–(b) $V_4$ projectors & quadratic syzygy, Theorem 8 exclusion independence
- `CollatzOrder`: Pure-order well-founded descent equivalence, cone-free partial-order antisymmetry seam collapse,
  universal coalescence lens `π_0(T)`, virtual-lens transport, zero-`gcd` scene exclusion, Theorem 5, Theorem 5B,
  Proposition 5A(a) & all-map pure-order 5A(d), Proposition 5C, variable-word transport, & unipotent diagonalization
- `PositiveTransfer`: Theorem T nonnegative-weight congruence transfer
- `EulerCocycle`: Theorem E divisor-poset resolvent, cumulants, & 2×2 Schur completion
- `RelationalDifference`: Theorem E(d) 3-point difference reading & Toeplitz pair minor
- `NonsymmetricPrimeFlux`: Proposition D1 & Theorems P1, P2, P2+ prime-lattice / theta-cell flux
- `SceneClosureCommon`: Unified bare-`Init` common core bridging all 16 `TheCosmicPattern` repositories
  (integral/rational annihilators & trace obstructions, moving-carrier/changing-clock returns,
  arbitrary-arity joint compatibility & coarsened false-join counts, and `[7,4,3]`/cographic/Fock/BBP bridges)
-/
