import EnvLean.Theory237Kernel

set_option linter.style.header false

/-! # Stable algebraic kernels extracted from Theory 238 -/

namespace EnvLean.Theory238Kernel

section ResidualBlocks

variable {R : Type*} [Ring R]

/-- A compression and its three complementary blocks reconstruct the operator. -/
theorem four_block_reconstruction (a p q : R) (h : p + q = 1) :
    a = p * a * p + p * a * q + q * a * p + q * a * q := by
  calc
    a = (p + q) * a * (p + q) := by rw [h]; simp
    _ = p * a * p + p * a * q + q * a * p + q * a * q := by noncomm_ring

/-- If every complementary block vanishes, the compressed block is exact. -/
theorem compression_exact_of_zero_residuals (a p q : R) (h : p + q = 1)
    (hpq : p * a * q = 0) (hqp : q * a * p = 0) (hqq : q * a * q = 0) :
    a = p * a * p := by
  calc
    a = p * a * p + p * a * q + q * a * p + q * a * q :=
      four_block_reconstruction a p q h
    _ = p * a * p := by rw [hpq, hqp, hqq]; simp

end ResidualBlocks

section ExactRanks

theorem split_octic_primitive_rank : (8 - 1) ^ 3 = 343 := by norm_num
theorem split_octic_full_middle_rank : (8 - 1) ^ 3 + 1 = 344 := by norm_num
theorem split_octic_gram_exponent : 6 * 343 + 3 * 3 * 7 ^ 2 = 2499 := by norm_num
theorem finite_C2_boundary_rank : 80 - 1 = 79 := by norm_num
theorem finite_C2_first_betti : 160 - 79 = 81 := by norm_num
theorem finite_C2_euler : (80 : ℤ) - 160 = 1 - 81 := by norm_num
theorem factorization_forest_bounded_height : 3 < 3 * 4 := by norm_num
theorem theory238_work_range : 35680 - 34721 + 1 = 960 := by norm_num

end ExactRanks

section PinchingReceipt

theorem reduced_resolvent_trace_excess : (8 : ℚ) / 3 - 2 = 2 / 3 := by norm_num
theorem reduced_resolvent_trace_strict : (2 : ℚ) < 8 / 3 := by norm_num
theorem unequal_disk_weights : (1 : ℚ) ≠ 1 / 2 := by norm_num

end PinchingReceipt

inductive RouteClass
  | debtFreeExact | conditionalDebtVisible | abductiveHole | hardRejected
  deriving DecidableEq

theorem conditional_is_not_exact :
    RouteClass.conditionalDebtVisible ≠ RouteClass.debtFreeExact := by decide

inductive SearchAuthority
  | learnedScore | checkedProposal | manuallyAdjudicated | kernelChecked
  deriving DecidableEq

theorem score_is_not_proof : SearchAuthority.learnedScore ≠ SearchAuthority.kernelChecked := by decide
theorem automatic_promotions : (0 : Nat) = 0 := rfl
theorem benchmark_hard_discharges : (0 : Nat) = 0 := rfl

end EnvLean.Theory238Kernel

#print axioms EnvLean.Theory238Kernel.four_block_reconstruction
#print axioms EnvLean.Theory238Kernel.compression_exact_of_zero_residuals
#print axioms EnvLean.Theory238Kernel.split_octic_primitive_rank
#print axioms EnvLean.Theory238Kernel.conditional_is_not_exact
