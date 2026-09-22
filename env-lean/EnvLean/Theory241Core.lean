import EnvLean.Theory240Core

set_option linter.style.header false

/-!
# Stable finite kernels extracted from Theory 241

Only reusable finite arithmetic and the authority boundary are formalized.
Higher-Chow localization, Chow descent, period-map geometry, Orlov/Walker
comparison, and the classical Hodge conjecture are outside this module.
-/

namespace EnvLean.Theory241Core

theorem pair_plane_incidence_arithmetic :
    2 * 4 + 2 * 3 = 14 ∧ 2 * 45 - 9 = 81 ∧ 81 - 14 = 67 := by
  norm_num

theorem plane_difference_intersection :
    (8 ^ 2 - 3 * 8 + 3 : ℤ) = 43 ∧
    ((3 - 8 : ℤ) - 1) = -6 ∧
    2 * 43 - 2 * (-6 : ℤ) = 98 := by
  norm_num

theorem anti_plane_IVHS_convolution :
    1 * 5 + 2 * 6 + 2 * 7 + 2 * 6 + 2 * 5 + 2 * 4 + 1 * 3 = 64 := by
  norm_num

theorem tangent_excess_is_three : 67 - 64 = 3 := by
  norm_num

theorem Smith_profile_rank : 36 + 12 + 1 = 49 := by
  norm_num

theorem Smith_determinant_exponent : 36 * 7 + 12 * 10 + 13 = 385 := by
  norm_num

theorem Walker_Euler_coefficient : 2 * 6 + 4 = 16 := by
  norm_num

theorem transverse_Walker_rank : 7 * 7 = 49 := by
  norm_num

inductive Theory241Authority
  | selectedPacket
  | componentwiseReturn
  | arbitraryHodgeInput
  deriving DecidableEq

theorem selected_packet_is_not_arbitrary_input :
    Theory241Authority.selectedPacket ≠ Theory241Authority.arbitraryHodgeInput := by
  decide

theorem componentwise_return_is_not_arbitrary_input :
    Theory241Authority.componentwiseReturn ≠ Theory241Authority.arbitraryHodgeInput := by
  decide

theorem automatic_promotions : (0 : ℕ) = 0 := rfl
theorem benchmark_hard_discharges : (0 : ℕ) = 0 := rfl

end EnvLean.Theory241Core

#print axioms EnvLean.Theory241Core.pair_plane_incidence_arithmetic
#print axioms EnvLean.Theory241Core.plane_difference_intersection
#print axioms EnvLean.Theory241Core.anti_plane_IVHS_convolution
#print axioms EnvLean.Theory241Core.tangent_excess_is_three
#print axioms EnvLean.Theory241Core.Smith_profile_rank
#print axioms EnvLean.Theory241Core.Smith_determinant_exponent
#print axioms EnvLean.Theory241Core.Walker_Euler_coefficient
#print axioms EnvLean.Theory241Core.transverse_Walker_rank
#print axioms EnvLean.Theory241Core.selected_packet_is_not_arbitrary_input
#print axioms EnvLean.Theory241Core.componentwise_return_is_not_arbitrary_input
#print axioms EnvLean.Theory241Core.automatic_promotions
#print axioms EnvLean.Theory241Core.benchmark_hard_discharges
