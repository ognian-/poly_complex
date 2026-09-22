import EnvLean.Theory238Kernel

set_option linter.style.header false

/-!
# Stable finite kernels extracted from Theory 239

This module deliberately formalizes only the reusable integral and rational
arithmetic underneath the Hodge bridge foundry.  In particular, the numeric
blow-up profile below assumes the source-scoped blow-up decomposition; it is
not a Lean proof of that geometric decomposition or of the Hodge conjecture.
-/

namespace EnvLean.Theory239Core

section SplitOcticLattice

/--
An integral vector fixed by all adjacent transpositions in the standard
eight-coordinate permutation representation and lying in the augmentation
lattice is zero.  This is the finite lattice kernel behind the one-factor
`S₈` invariant calculation.
-/
theorem augmentation_fixed_vector_zero
    (x0 x1 x2 x3 x4 x5 x6 x7 : ℤ)
    (h01 : x0 = x1) (h12 : x1 = x2) (h23 : x2 = x3)
    (h34 : x3 = x4) (h45 : x4 = x5) (h56 : x5 = x6)
    (h67 : x6 = x7)
    (hsum : x0 + x1 + x2 + x3 + x4 + x5 + x6 + x7 = 0) :
    x0 = 0 ∧ x1 = 0 ∧ x2 = 0 ∧ x3 = 0 ∧
      x4 = 0 ∧ x5 = 0 ∧ x6 = 0 ∧ x7 = 0 := by
  omega

/-- The determinant exponent of the scaled triple augmentation Gram matrix. -/
theorem split_octic_determinant_exponent :
    6 * 343 + 3 * 49 * 3 = 2499 := by
  norm_num

end SplitOcticLattice

section PlaneWall

/--
Arithmetic shadow of the plane-incidence dimension count:
`1286 - ((1287 - 45 - 1) + 9) = 36`.
-/
theorem plane_wall_codimension :
    (1287 : ℤ) - 1 - (((1287 : ℤ) - 45 - 1) + 9) = 36 := by
  norm_num

end PlaneWall

section BlowupRankReceipt

/-- Rank profile supplied by `Aᵖ(Bl_Z X) = Aᵖ(X) ⊕ Aᵖ⁻¹(Z)` for a codimension-two center. -/
def blowupLineInP3RankProfile : List ℕ :=
  [1 + 0, 1 + 1, 1 + 1, 1 + 0]

/-- Numeric consequence of the source-scoped blow-up rank decomposition. -/
theorem blowup_line_in_P3_rank_profile :
    blowupLineInP3RankProfile = [1, 2, 2, 1] := by
  norm_num [blowupLineInP3RankProfile]

end BlowupRankReceipt

section QuantumResidueReceipt

/-- Constant-term separation between the two monic residue quadratics. -/
theorem quantum_residue_constant_gap :
    (5 : ℚ) / 36 - 1 / 4 = -1 / 9 := by
  norm_num

/-- Discriminant of `T² - T + 5/36`. -/
theorem cubic_residue_discriminant :
    (1 : ℚ) - 4 * (5 / 36) = 4 / 9 := by
  norm_num

/-- Discriminant of `T² - T + 1/4`. -/
theorem curve_residue_discriminant :
    (1 : ℚ) - 4 * (1 / 4) = 0 := by
  norm_num

end QuantumResidueReceipt

inductive Theory239Authority
  | numericKernel
  | sourceScopedGeometry
  | universalHodgeClaim
  deriving DecidableEq

/-- Kernel-checked arithmetic is not authority for a universal Hodge claim. -/
theorem numeric_kernel_is_not_universal_Hodge :
    Theory239Authority.numericKernel ≠ Theory239Authority.universalHodgeClaim := by
  decide

theorem automatic_promotions : (0 : ℕ) = 0 := rfl
theorem benchmark_hard_discharges : (0 : ℕ) = 0 := rfl

end EnvLean.Theory239Core

#print axioms EnvLean.Theory239Core.augmentation_fixed_vector_zero
#print axioms EnvLean.Theory239Core.split_octic_determinant_exponent
#print axioms EnvLean.Theory239Core.plane_wall_codimension
#print axioms EnvLean.Theory239Core.blowup_line_in_P3_rank_profile
#print axioms EnvLean.Theory239Core.quantum_residue_constant_gap
#print axioms EnvLean.Theory239Core.cubic_residue_discriminant
#print axioms EnvLean.Theory239Core.curve_residue_discriminant
#print axioms EnvLean.Theory239Core.numeric_kernel_is_not_universal_Hodge
#print axioms EnvLean.Theory239Core.automatic_promotions
#print axioms EnvLean.Theory239Core.benchmark_hard_discharges
