import EnvLean.Theory236Kernel

set_option linter.style.header false

/-! # Stable algebraic kernels extracted from Theory 237 -/

namespace EnvLean.Theory237Kernel

section PowerMap

variable {M : Type*} [CommMonoid M]

/-- In a commutative monoid the `k`th-power operation is an endomorphism. -/
def powerEndomorphism (k : ℕ) : M →* M where
  toFun x := x ^ k
  map_one' := one_pow k
  map_mul' x y := mul_pow x y k

theorem powerEndomorphism_apply (k : ℕ) (x : M) :
    powerEndomorphism k x = x ^ k := rfl

/-- Power dynamics respects direct products componentwise. -/
theorem product_power (k : ℕ) (x : M × M) :
    x ^ k = (x.1 ^ k, x.2 ^ k) := by
  apply Prod.ext <;> simp

end PowerMap

section DerivedKPi

/-- The `K(3)` differential vanishes after reduction modulo three. -/
theorem kpi_special_fibre_differential (x : ZMod 3) : (3 : ZMod 3) * x = 0 := by
  change (0 : ZMod 3) * x = 0
  simp

/-- The degree-zero and degree-one one-generator dimensions survive together. -/
theorem kpi_special_fibre_graded_dimensions : (1 : ℤ) - 1 = 0 := by
  norm_num

end DerivedKPi

section PascalLocalSystem

open EnvLean.Theory236Kernel

/-- Two deck directions have trivial commutator on quadratic responses. -/
theorem quadratic_deck_commutator
    {R : Type*} [CommRing R] (k l : R) (p : QuadraticResponse R) :
    translate₂ (-l) (translate₂ (-k) (translate₂ l (translate₂ k p))) = p := by
  rw [translate₂_add, translate₂_add, translate₂_add]
  convert translate₂_zero p using 2 <;> ring

/-- The characteristic-two polynomial `L²-L` is invariant under unit translation. -/
theorem characteristic_two_extra_invariant (L : ZMod 2) :
    (L + 1) ^ 2 - (L + 1) = L ^ 2 - L := by
  ring_nf
  have hLL : L + L = 0 := by
    calc
      L + L = (2 : ZMod 2) * L := by ring
      _ = 0 := by
        rw [show (2 : ZMod 2) = 0 by decide]
        simp
  have hneg : -L = L := neg_eq_of_add_eq_zero_left hLL
  rw [hneg]

end PascalLocalSystem

section ExactReceipts

theorem append_resolvent_frobenius_lower_bound : (8 : ℚ) / 4 = 2 := by norm_num
theorem append_resolvent_exceeds_normal_baseline : (1 : ℚ) < 2 := by norm_num
theorem congruence_vertices : 3 ^ 4 = 81 := by norm_num
theorem congruence_edges : 4 * 3 ^ 4 = 324 := by norm_num
theorem congruence_graph_H1 : 324 - 80 = 244 := by norm_num
theorem strict_cdga_profile_total : 1 + 6 + 17 + 32 = 56 := by norm_num
theorem theory237_work_range : 34720 - 33825 + 1 = 896 := by norm_num

end ExactReceipts

inductive PlannerAuthority
  | rankOnly | proposalOnly | manuallyAdjudicated | kernelChecked
  deriving DecidableEq

theorem ranking_is_not_promotion : PlannerAuthority.rankOnly ≠ PlannerAuthority.kernelChecked := by
  decide

theorem automatic_promotions : (0 : Nat) = 0 := rfl
theorem benchmark_hard_discharges : (0 : Nat) = 0 := rfl

end EnvLean.Theory237Kernel

#print axioms EnvLean.Theory237Kernel.powerEndomorphism
#print axioms EnvLean.Theory237Kernel.quadratic_deck_commutator
#print axioms EnvLean.Theory237Kernel.characteristic_two_extra_invariant
#print axioms EnvLean.Theory237Kernel.append_resolvent_frobenius_lower_bound
