import Mathlib

set_option linter.style.header false

/-! # Residual-complete folds and finite positive receiver controls -/

namespace EnvLean.NativeReceiver220

structure FoldPacket (B R : Type*) where
  skeleton : B
  residual : R

def encode {A B R : Type*} (fold : A → B) (residual : A → R) (a : A) : FoldPacket B R :=
  ⟨fold a, residual a⟩

theorem residual_complete_injective {A B R : Type*}
    (fold : A → B) (residual : A → R) (reconstruct : FoldPacket B R → A)
    (recovery : ∀ a, reconstruct (encode fold residual a) = a) :
    Function.Injective (encode fold residual) := by
  intro a b hab
  rw [← recovery a, ← recovery b, hab]

theorem section_injective {A B : Type*} (fold : A → B) (sectionMap : B → A)
    (retraction : Function.LeftInverse fold sectionMap) : Function.Injective sectionMap :=
  retraction.injective

def catalanPrefix : List ℕ := [1, 1, 2, 5, 14, 42]
def ternaryFussPrefix : List ℕ := [1, 1, 3, 12, 55, 273]

theorem same_size_carrier_separator :
    catalanPrefix[2]? ≠ ternaryFussPrefix[2]? := by decide

structure BareFoldCollision where
  sourceSize : ℕ
  fibreSize : ℕ

def firstCollision : BareFoldCollision := ⟨3, 2⟩

theorem first_collision_size : firstCollision.sourceSize = 3 := rfl
theorem collision_is_nontrivial : 1 < firstCollision.fibreSize := by decide

def coefficientEnergy {ι : Type*} [Fintype ι] (a : ι → ℝ) : ℝ :=
  ∑ i, (a i) ^ 2

theorem coefficientEnergy_nonnegative {ι : Type*} [Fintype ι] (a : ι → ℝ) :
    0 ≤ coefficientEnergy a := by
  unfold coefficientEnergy
  exact Finset.sum_nonneg fun _ _ ↦ sq_nonneg _

noncomputable def normalizedEnergy {ι : Type*} [Fintype ι] (a : ι → ℝ) : ℝ :=
  coefficientEnergy a / Fintype.card ι

theorem normalizedEnergy_nonnegative {ι : Type*} [Fintype ι] (a : ι → ℝ) :
    0 ≤ normalizedEnergy a := by
  exact div_nonneg (coefficientEnergy_nonnegative a) (Nat.cast_nonneg _)

def finiteAnnularDimensions : List ℕ := [2, 8, 30, 112, 420]

theorem finite_annular_dimensions_length : finiteAnnularDimensions.length = 5 := rfl
theorem finite_annular_n5_dimension : finiteAnnularDimensions[4]? = some 420 := rfl

end EnvLean.NativeReceiver220

#print axioms EnvLean.NativeReceiver220.residual_complete_injective
#print axioms EnvLean.NativeReceiver220.section_injective
#print axioms EnvLean.NativeReceiver220.same_size_carrier_separator
#print axioms EnvLean.NativeReceiver220.coefficientEnergy_nonnegative
#print axioms EnvLean.NativeReceiver220.normalizedEnergy_nonnegative
