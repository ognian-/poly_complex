import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# A bounded common coefficient target for Work2 and current histories

The two source coefficient objects remain different.  They map to the common
target `ZMod 2` by one selected coordinate functional.  These maps preserve
addition and guarded reversal and send the released nonzero samples to `1`.
The final theorem records why a nonzero direct additive map in the opposite
direction—from the exponent-two Work2 object to the torsion-free current
object—cannot exist.
-/

namespace EnvLean.CoefficientMicroAdapter

abbrev Work2Coeff := Fin 4 → ZMod 2
abbrev CurrentCoeff := Fin 3 → Int
abbrev CommonCoeff := ZMod 2

/-- A selected admissible Work2 functional, the first coordinate `1000`. -/
def work2Projection (value : Work2Coeff) : CommonCoeff :=
  value 0

/-- A selected admissible current functional, the first coordinate `100`,
followed by reduction modulo two. -/
def currentProjection (value : CurrentCoeff) : CommonCoeff :=
  (value 0 : ZMod 2)

def work2Defect : Work2Coeff := ![1, 0, 1, 1]
def currentA : CurrentCoeff := ![-3, 3, 0]
def currentB : CurrentCoeff := ![-1, -1, 2]

theorem work2Projection_zero :
    work2Projection (0 : Work2Coeff) = 0 := by
  rfl

theorem work2Projection_add (left right : Work2Coeff) :
    work2Projection (left + right) =
      work2Projection left + work2Projection right := by
  rfl

theorem currentProjection_zero :
    currentProjection (0 : CurrentCoeff) = 0 := by
  rfl

theorem currentProjection_add (left right : CurrentCoeff) :
    currentProjection (left + right) =
      currentProjection left + currentProjection right := by
  simp [currentProjection]

theorem work2_sample_nonzero :
    work2Projection work2Defect = 1 := by
  decide

theorem current_A_nonzero :
    currentProjection currentA = 1 := by
  decide

theorem current_B_nonzero :
    currentProjection currentB = 1 := by
  decide

/-- The selected Work2 guarded inverse pair has equal weight and cancels in
the common exponent-two target. -/
theorem work2_inverse_pair_cancels :
    work2Projection work2Defect + work2Projection work2Defect = 0 := by
  decide

/-- Both current two-step paths have zero common total. -/
theorem current_path_total_cancels :
    currentProjection currentA + currentProjection currentB = 0 := by
  decide

/-- Negating a current weight does not change its mod-two image, so every
typed forward/reverse pair cancels after projection. -/
theorem currentProjection_neg (value : CurrentCoeff) :
    currentProjection (-value) = currentProjection value := by
  simp [currentProjection]

/-- Every additive map from the exponent-two Work2 coefficient group to the
torsion-free current coefficient group is zero.  Thus the nonzero bridge must
use a common quotient (or another object with two-torsion), not a direct map
to `Int^3`. -/
theorem work2_to_current_addHom_zero
    (hom : Work2Coeff →+ CurrentCoeff) : hom = 0 := by
  apply AddMonoidHom.ext
  intro value
  funext coordinate
  have sourceDouble : value + value = 0 := by
    funext index
    exact CharTwo.add_self_eq_zero (value index)
  have targetDouble : hom value + hom value = 0 := by
    calc
      hom value + hom value = hom (value + value) :=
        (hom.map_add value value).symm
      _ = hom 0 := congrArg hom sourceDouble
      _ = 0 := hom.map_zero
  have coordinateDouble := congrFun targetDouble coordinate
  simp only [Pi.add_apply, Pi.zero_apply] at coordinateDouble
  change hom value coordinate = 0
  omega

end EnvLean.CoefficientMicroAdapter
