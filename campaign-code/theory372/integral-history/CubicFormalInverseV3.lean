import Mathlib.RingTheory.PowerSeries.Substitution
import Mathlib.Data.ZMod.Basic

namespace Theory372
open PowerSeries

variable {R : Type*} [CommRing R]

noncomputable def cubic : PowerSeries R := X + X ^ 3

lemma cubic_constant : (cubic (R := R)).constantCoeff = 0 := by
  simp [cubic]

lemma cubic_linear : (cubic (R := R)).coeff 1 = 1 := by
  simp [cubic, coeff_X_pow]

lemma cubic_linear_unit : IsUnit ((cubic (R := R)).coeff 1) := by
  rw [cubic_linear]
  exact isUnit_one

noncomputable def cubicInverse : PowerSeries R :=
  (cubic (R := R)).substInvOfIsUnit cubic_linear_unit

lemma cubic_inverse_constant : (cubicInverse (R := R)).constantCoeff = 0 := by
  exact constantCoeff_substInvOfIsUnit _ _

lemma cubic_inverse_right : (cubic (R := R)).subst (cubicInverse (R := R)) = (X : PowerSeries R) := by
  exact subst_substInvOfIsUnit_right (cubic (R := R)) (cubic_constant (R := R)) (cubic_linear_unit (R := R))

lemma cubic_inverse_left : (cubicInverse (R := R)).subst (cubic (R := R)) = (X : PowerSeries R) := by
  exact subst_substInvOfIsUnit_left (cubic (R := R)) (cubic_constant (R := R)) (cubic_linear_unit (R := R))

-- No divisions by 2, 3 or coefficient index occur. Specialize the same
-- theorem to characteristics 2 and 3, including non-domain Z/6Z.
example : (cubic (R := ZMod 2)).subst (cubicInverse (R := ZMod 2)) = (X : PowerSeries (ZMod 2)) := cubic_inverse_right (R := ZMod 2)
example : (cubic (R := ZMod 3)).subst (cubicInverse (R := ZMod 3)) = (X : PowerSeries (ZMod 3)) := cubic_inverse_right (R := ZMod 3)
example : (cubic (R := ZMod 6)).subst (cubicInverse (R := ZMod 6)) = (X : PowerSeries (ZMod 6)) := cubic_inverse_right (R := ZMod 6)

-- The genuine necessary jet guard in the general ring theorem.
theorem formal_inverse_with_unit_jet (P : PowerSeries R)
    (h0 : P.constantCoeff = 0) (h1 : IsUnit (P.coeff 1)) :
    ∃ Q : PowerSeries R, Q.constantCoeff = 0 ∧ P.subst Q = X ∧ Q.subst P = X := by
  refine ⟨P.substInvOfIsUnit h1, constantCoeff_substInvOfIsUnit _ _, ?_, ?_⟩
  · exact subst_substInvOfIsUnit_right P h0 h1
  · exact subst_substInvOfIsUnit_left P h0 h1

#print axioms cubic_inverse_right
#print axioms cubic_inverse_left
#print axioms formal_inverse_with_unit_jet
end Theory372
