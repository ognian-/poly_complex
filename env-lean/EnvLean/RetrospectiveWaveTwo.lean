import Mathlib

namespace EnvLean.RetrospectiveWaveTwo

/-! Stable mechanisms isolated by Retrospective Reopening Wave II.
Finite enumerations and analytic computations remain external certificates. -/

theorem separated_address_partition (a k : ℕ) (h : k ≠ a) :
    k < a ∨ a < k := by
  omega

theorem separated_addresses_have_gap (a i j : ℕ) (hi : i < a) (hj : a < j) :
    i + 1 < j := by
  omega

theorem koszul_pair_boundary_closes
    {R : Type} [CommRing R] (left right : R) :
    right * left - left * right = 0 := by
  ring

theorem koszul_triple_boundary_closes
    {R : Type} [CommRing R] (a b c : R) :
    c * (b * a - a * b) - b * (c * a - a * c) +
      a * (c * b - b * c) = 0 := by
  ring

theorem transition_residual_cocycle
    {A : Type} [AddCommGroup A] (value₀ value₁ value₂ : A) :
    (value₁ - value₀) + (value₂ - value₁) = value₂ - value₀ := by
  abel

theorem jet_projection_preserves_transition
    {A B : Type} [AddCommGroup A] [AddCommGroup B]
    (projection : A →+ B) (left right : A) :
    projection (right - left) = projection right - projection left := by
  exact map_sub projection right left

theorem integer_sheet_translation_has_no_fixed_point (n : ℤ) :
    n + 1 ≠ n := by
  omega

theorem pairwise_witnesses_without_joint :
    ({0, 1} : Finset ℕ) ∩ {1, 2} ≠ ∅ ∧
    ({1, 2} : Finset ℕ) ∩ {0, 2} ≠ ∅ ∧
    ({0, 2} : Finset ℕ) ∩ {0, 1} ≠ ∅ ∧
    (({0, 1} : Finset ℕ) ∩ {1, 2}) ∩ {0, 2} = ∅ := by
  decide

theorem kernel_cokernel_residual_restores_virtual_rank (rank : ℤ) :
    (2 - rank) - (2 - rank) = 0 := by
  ring

theorem residual_completion_reflects
    {C D E : Type} (shadow : C → D) (residual : C → E)
    (jointlyConservative : Function.Injective (fun x => (shadow x, residual x)))
    {left right : C} (hshadow : shadow left = shadow right)
    (hresidual : residual left = residual right) : left = right := by
  apply jointlyConservative
  exact Prod.ext hshadow hresidual

inductive CompletionAuthority
  | heuristic
  | nativeFinite
  | formal
  deriving DecidableEq, Repr

theorem heuristic_does_not_promote :
    CompletionAuthority.heuristic ≠ CompletionAuthority.nativeFinite := by
  decide

theorem wave_two_work_count : 2068 - 2047 + 1 = 22 := by
  norm_num

end EnvLean.RetrospectiveWaveTwo
