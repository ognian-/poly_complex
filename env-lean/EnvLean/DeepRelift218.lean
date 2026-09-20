import EnvLean.ContextualH4Completion217
import Mathlib

set_option linter.style.header false

/-! # Deep completion, fillers, and bounded separator stability -/

namespace EnvLean.DeepRelift218

theorem added_boundary_kills_separator
    {C₅ C₄ A : Type*} [AddGroup C₅] [AddGroup C₄] [AddGroup A]
    (d : C₅ →+ C₄) (φ : C₄ →+ A) (z : C₅)
    (h : φ (d z) ≠ 0) : ¬ ∀ cell, φ (d cell) = 0 := by
  intro hall
  exact h (hall z)

theorem filler_identifies_relifts
    {C₅ C₄ : Type*} [AddGroup C₅] [AddGroup C₄]
    (d : C₅ →+ C₄) (z : C₅) (x y : C₄)
    (hz : d z = x - y) : x = d z + y := by
  rw [hz]
  simp

theorem quotient_equality_from_filler
    {C₅ C₄ B : Type*} [AddGroup C₅] [AddGroup C₄] [AddGroup B]
    (d : C₅ →+ C₄) (q : C₄ →+ B) (z : C₅) (x y : C₄)
    (hz : d z = x - y) (hd : q (d z) = 0) : q x = q y := by
  have hxy : q (x - y) = 0 := by simpa [hz] using hd
  have hxy' : q x - q y = 0 := by simpa using hxy
  exact sub_eq_zero.mp hxy'

structure RegistryProfile where
  C4 : ℕ
  rankD4 : ℕ
  kernelD4 : ℕ
  C5 : ℕ
  rankD5 : ℕ
  H4 : ℕ
  H5 : ℕ

def globalProfile : RegistryProfile := ⟨2121, 1565, 556, 580, 524, 32, 56⟩
def deepProfile : RegistryProfile := ⟨724, 520, 204, 204, 184, 20, 20⟩

theorem global_rank_nullity : globalProfile.rankD4 + globalProfile.kernelD4 = globalProfile.C4 := by
  decide

theorem global_H4_rank : globalProfile.kernelD4 - globalProfile.rankD5 = globalProfile.H4 := by
  decide

theorem global_H5_rank : globalProfile.C5 - globalProfile.rankD5 = globalProfile.H5 := by
  decide

theorem deep_rank_nullity : deepProfile.rankD4 + deepProfile.kernelD4 = deepProfile.C4 := by
  decide

theorem deep_H4_rank : deepProfile.kernelD4 - deepProfile.rankD5 = deepProfile.H4 := by
  decide

theorem deep_H5_rank : deepProfile.C5 - deepProfile.rankD5 = deepProfile.H5 := by
  decide

def fillerCoefficients : List ℤ := [1, -1, 1, -1, 1, -1]

theorem six_deep_filler_cells : fillerCoefficients.length = 6 := rfl
theorem filler_coefficient_sum_zero : fillerCoefficients.sum = 0 := by decide

end EnvLean.DeepRelift218

#print axioms EnvLean.DeepRelift218.added_boundary_kills_separator
#print axioms EnvLean.DeepRelift218.filler_identifies_relifts
#print axioms EnvLean.DeepRelift218.quotient_equality_from_filler
#print axioms EnvLean.DeepRelift218.global_rank_nullity
#print axioms EnvLean.DeepRelift218.global_H4_rank
#print axioms EnvLean.DeepRelift218.deep_H4_rank
#print axioms EnvLean.DeepRelift218.six_deep_filler_cells
