import Mathlib

set_option linter.style.header false

/- # Stage-I verification (theory-1.md, §25.13 trusted verification layer)

Sanity checks that Lean 4 + Mathlib is wired up, exercising objects central to
the paper: the polynomial ring `ℤ[X]` (§1.1) and the distributivity identity
`a * (b + c) = a * b + a * c` (§8). -/

namespace EnvLean

open Polynomial

-- §1.1 : `Polynomial ℤ` realises the free commutative ring ℤ[X] on one variable.
#synth Semiring (Polynomial ℤ)
#synth CommRing (Polynomial ℤ)

-- §8 : distributivity holds in every commutative (semi)ring, hence in ℤ[X].
example (R : Type*) [CommSemiring R] (a b c : R) : a * (b + c) = a * b + a * c := by
  ring

-- §2.3 / Prop 2.1 : formal polynomial equality is decidable by coefficient
-- comparison.
example (p q : Polynomial ℤ) : Decidable (p = q) := inferInstance

end EnvLean
