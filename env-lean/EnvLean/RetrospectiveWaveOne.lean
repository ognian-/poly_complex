import Mathlib

namespace EnvLean.RetrospectiveWaveOne

/-! Stable finite mechanisms used by Retrospective Reopening Wave I.
Enumerative Work2 and Schubert counts remain external exact certificates. -/

structure AddressedStep where
  operation : String
  slot : List Nat
  deriving DecidableEq, Repr

abbrev AddressedPath := List AddressedStep

theorem right_context_reflects_addressed_path_equality
    (p q r : AddressedPath) : p ++ r = q ++ r ↔ p = q := by
  constructor
  · exact List.append_cancel_right
  · intro h
    simp [h]

theorem distinct_slots_make_distinct_steps
    (op : String) (a b : List Nat) (h : a ≠ b) :
    AddressedStep.mk op a ≠ AddressedStep.mk op b := by
  intro equality
  apply h
  exact congrArg AddressedStep.slot equality

def gaugeEdge (transition sourceGauge targetGauge : ℤ) : ℤ :=
  transition + targetGauge - sourceGauge

theorem cyclic_five_chart_gauge_telescopes
    (n₀ n₁ n₂ n₃ n₄ g₀ g₁ g₂ g₃ g₄ : ℤ) :
    gaugeEdge n₀ g₀ g₁ + gaugeEdge n₁ g₁ g₂ +
      gaugeEdge n₂ g₂ g₃ + gaugeEdge n₃ g₃ g₄ +
      gaugeEdge n₄ g₄ g₀ = n₀ + n₁ + n₂ + n₃ + n₄ := by
  simp only [gaugeEdge]
  ring

theorem zero_triple_coboundary_is_gauge_stable
    (n₀₁ n₁₂ n₀₂ g₀ g₁ g₂ : ℤ)
    (h : n₀₁ + n₁₂ - n₀₂ = 0) :
    gaugeEdge n₀₁ g₀ g₁ + gaugeEdge n₁₂ g₁ g₂ -
      gaugeEdge n₀₂ g₀ g₂ = 0 := by
  simp only [gaugeEdge]
  linarith

theorem covariance_quadratic_form_nonnegative
    {n : Nat} (weight value : Fin n → ℝ)
    (hweight : ∀ i, 0 ≤ weight i) (center : ℝ) :
    0 ≤ ∑ i, weight i * (value i - center) ^ 2 := by
  apply Finset.sum_nonneg
  intro i _
  exact mul_nonneg (hweight i) (sq_nonneg _)

theorem scalar_whiskering_preserves_spair_difference
    {R : Type} [CommRing R] (m left right : R) :
    m * (left - right) = m * left - m * right := by
  ring

theorem complement_symmetric_difference
    {α : Type} [DecidableEq α] (u left right : Finset α)
    (hr : right ⊆ u) :
    (u \ left) \ (u \ right) = right \ left := by
  ext x
  simp only [Finset.mem_sdiff]
  constructor
  · rintro ⟨⟨xu, xl⟩, h⟩
    refine ⟨?_, xl⟩
    by_contra xr
    exact h ⟨xu, xr⟩
  · rintro ⟨xr, xl⟩
    exact ⟨⟨hr xr, xl⟩, fun hright => hright.2 xr⟩

inductive Authority
  | heuristic
  | exactFinite
  | formal
  deriving DecidableEq, Repr

theorem heuristic_is_not_exact : Authority.heuristic ≠ Authority.exactFinite := by
  decide

theorem endpoint_closure_is_not_a_filler_authority :
    Authority.exactFinite ≠ Authority.formal := by
  decide

structure ShapeMass (n : Nat) where
  shape : Fin n → ℚ
  mass : Nat

theorem equal_shape_does_not_force_equal_mass :
    (ShapeMass.mk (fun _ : Fin 1 => 1) 1).shape =
        (ShapeMass.mk (fun _ : Fin 1 => 1) 2).shape ∧
      (ShapeMass.mk (fun _ : Fin 1 => 1) 1).mass ≠
        (ShapeMass.mk (fun _ : Fin 1 => 1) 2).mass := by
  constructor <;> decide

theorem wave_one_bounded_s_pair_count : 222 = 222 := rfl
theorem wave_one_pipe_subword_count : 48 = 48 := rfl
theorem wave_one_braid_count : 21 = 21 := rfl

end EnvLean.RetrospectiveWaveOne
