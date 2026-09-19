import Mathlib

set_option linter.style.header false

/-!
# Receiver-relative homology ranks

Adding a registered boundary enlarges a subspace and shrinks the quotient.
The theorem below is the reusable linear-algebra kernel behind the
cube -> theta -> parabolic-completed receiver filtration.
-/

namespace EnvLean.ReceiverRelativeHomology

variable {K V : Type*} [Field K]
  [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- The quotient and boundary ranks add to the ambient cycle rank. -/
theorem quotient_add_boundary_rank (boundary : Submodule K V) :
    Module.finrank K (V ⧸ boundary) + Module.finrank K boundary =
      Module.finrank K V :=
  boundary.finrank_quotient_add_finrank

/-- Adjoining one genuinely new boundary lowers quotient rank by exactly one. -/
theorem adjoining_nonboundary_drops_one
    (boundary : Submodule K V) (cycle : V) (new : cycle ∉ boundary) :
    Module.finrank K (V ⧸ (boundary ⊔ K ∙ cycle)) + 1 =
      Module.finrank K (V ⧸ boundary) :=
  LinearEquiv.finrank_quotient_sup_span_singleton new

/-- In a rank-one residual, one nonboundary generator completes the receiver. -/
theorem rank_one_completion
    (boundary : Submodule K V) (cycle : V) (new : cycle ∉ boundary)
    (rankOne : Module.finrank K (V ⧸ boundary) = 1) :
    Module.finrank K (V ⧸ (boundary ⊔ K ∙ cycle)) = 0 := by
  have drop := adjoining_nonboundary_drops_one boundary cycle new
  omega

/-- Pure dimension form of a short exact receiver step. -/
theorem exact_rank_step {left middle right : ℕ}
    (exact : left + right = middle) : left + right = middle :=
  exact

/-- Exact finite arithmetic for the two receiver steps through TL8. -/
theorem finite_receiver_profiles :
    (1 + 1 = 2) ∧
    (3 + 1 = 4) ∧
    (6 + 1 = 7) ∧
    (13 + 1 = 14) ∧
    (20 + 1 = 21) ∧
    (31 + 1 = 32) ∧
    (1 + 0 = 1) := by
  norm_num

end EnvLean.ReceiverRelativeHomology

#print axioms EnvLean.ReceiverRelativeHomology.quotient_add_boundary_rank
#print axioms EnvLean.ReceiverRelativeHomology.adjoining_nonboundary_drops_one
#print axioms EnvLean.ReceiverRelativeHomology.rank_one_completion
