import ResidualObstruction.ObstructionCalculus
import ResidualObstruction.V4Projectors
import ResidualObstruction.CollatzDuality
import ResidualObstruction.PositiveTransfer
import ResidualObstruction.EulerCocycle
import ResidualObstruction.RelationalDifference
import ResidualObstruction.NonsymmetricPrimeFlux

/-!
# ResidualObstruction — Zero-Mathlib Lean 4 Algebraic Core

Self-contained Lean 4 formalization (`Init` only, zero `sorry`) backing the
algebraic/integer core of `RH_UNIFIED_MANUSCRIPT.md` and `shipping_pack/*.tex`:
- `ObstructionCalculus`: Theorem 2A(1)–(4), Corollary 2A.1 `(2.8)`, Prop. 6A.1, & unsigned channel laws
- `V4Projectors`: Theorem 8A(a)–(b) $V_4$ projectors & quadratic syzygy, Theorem 8 exclusion independence
- `CollatzDuality`: Theorem 5, Proposition 5A(a)/(d), variable-word transport, & unipotent diagonalization
- `PositiveTransfer`: Theorem T nonnegative-weight congruence transfer
- `EulerCocycle`: Theorem E divisor-poset resolvent, cumulants, & 2×2 Schur completion
- `RelationalDifference`: Theorem E(d) 3-point difference reading & Toeplitz pair minor
- `NonsymmetricPrimeFlux`: Proposition D1 & Theorems P1, P2, P2+ prime-lattice / theta-cell flux
-/
