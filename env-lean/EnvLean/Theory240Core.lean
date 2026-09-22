import EnvLean.Theory239Core

set_option linter.style.header false

/-!
# Stable finite kernels extracted from Theory 240

Only the integral collision-address algebra and finite arithmetic are formalized
here.  The nearby-cycle, limiting-Hodge, Chow-specialization, and Orlov
interpretations remain outside this module's authority.
-/

namespace EnvLean.Theory240Core

section CollisionAddress

/-- Coordinate kernel of the first-factor merge
`(x₀,...,x₆) ↦ (x₀+x₁,x₂,...,x₆)` on augmentation bases. -/
theorem merge_kernel_form
    (x0 x1 x2 x3 x4 x5 x6 : ℤ)
    (h0 : x0 + x1 = 0) (h2 : x2 = 0) (h3 : x3 = 0)
    (h4 : x4 = 0) (h5 : x5 = 0) (h6 : x6 = 0) :
    x1 = -x0 ∧ x2 = 0 ∧ x3 = 0 ∧ x4 = 0 ∧ x5 = 0 ∧ x6 = 0 := by
  omega

/-- The coordinate merge is integrally surjective. -/
theorem merge_surjective_coordinates
    (y0 y1 y2 y3 y4 y5 : ℤ) :
    ∃ x0 x1 x2 x3 x4 x5 x6 : ℤ,
      x0 + x1 = y0 ∧ x2 = y1 ∧ x3 = y2 ∧ x4 = y3 ∧ x5 = y4 ∧ x6 = y5 := by
  exact ⟨y0, 0, y1, y2, y3, y4, y5, by simp⟩

/-- Ranks in the tensor collision exact sequence. -/
theorem collision_address_ranks :
    7 ^ 3 = 343 ∧ 1 * 7 ^ 2 = 49 ∧ 6 * 7 ^ 2 = 294 ∧ 49 + 294 = 343 := by
  norm_num

/-- The local Brieskorn--Pham Jacobian algebra has Milnor rank 2401. -/
theorem split_octic_collision_Milnor_rank :
    (2 - 1) * (8 - 1) ^ 4 = 2401 := by
  norm_num

end CollisionAddress

section IntegralResidual

/-- Multiplicities in the Smith profile of invariants-to-coinvariants. -/
theorem invariant_coinvariant_profile :
    245 + 49 = 294 ∧ 2 ^ 49 > (0 : ℕ) := by
  norm_num

/-- Arithmetic exponent of the restricted anti-block Gram determinant. -/
theorem anti_block_Gram_determinant_exponent :
    49 * 7 + 2 * 7 * 3 = 385 := by
  norm_num

/-- The three minus-one spectral bands total 301 dimensions. -/
theorem minus_one_band_total :
    35 + 231 + 35 = 301 := by
  norm_num

/-- The selected algebraic packet is proper inside the middle band. -/
theorem selected_packet_is_proper :
    49 < 231 ∧ 231 - 49 = 182 := by
  norm_num

/-- Raw exceptional intersections and the row-relation-forced diagonal. -/
theorem exceptional_intersection_profile :
    (1 + 1 : ℤ) = 2 ∧
    (-3 - 3 - 4 - 4 : ℤ) = -14 ∧
    (-7) * (-14 : ℤ) = 98 := by
  norm_num

/-- Fifteen row/column relations leave the 49-dimensional packet. -/
theorem exceptional_relation_rank :
    8 * 8 - (8 + 8 - 1) = 49 ∧ 128 * 4 = 512 := by
  norm_num

end IntegralResidual

inductive Theory240Authority
  | finiteKernel
  | mixedSourceLMHS
  | universalHodgeClaim
  deriving DecidableEq

/-- Finite kernel checking cannot promote a universal Hodge claim. -/
theorem finite_kernel_is_not_universal_Hodge :
    Theory240Authority.finiteKernel ≠ Theory240Authority.universalHodgeClaim := by
  decide

theorem automatic_promotions : (0 : ℕ) = 0 := rfl
theorem benchmark_hard_discharges : (0 : ℕ) = 0 := rfl

end EnvLean.Theory240Core

#print axioms EnvLean.Theory240Core.merge_kernel_form
#print axioms EnvLean.Theory240Core.merge_surjective_coordinates
#print axioms EnvLean.Theory240Core.collision_address_ranks
#print axioms EnvLean.Theory240Core.split_octic_collision_Milnor_rank
#print axioms EnvLean.Theory240Core.invariant_coinvariant_profile
#print axioms EnvLean.Theory240Core.anti_block_Gram_determinant_exponent
#print axioms EnvLean.Theory240Core.minus_one_band_total
#print axioms EnvLean.Theory240Core.selected_packet_is_proper
#print axioms EnvLean.Theory240Core.exceptional_intersection_profile
#print axioms EnvLean.Theory240Core.exceptional_relation_rank
#print axioms EnvLean.Theory240Core.finite_kernel_is_not_universal_Hodge
#print axioms EnvLean.Theory240Core.automatic_promotions
#print axioms EnvLean.Theory240Core.benchmark_hard_discharges
