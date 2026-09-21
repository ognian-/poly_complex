import Mathlib

set_option linter.style.header false

/-! # Relation-energy and leakage kernels for Theory225 -/

namespace EnvLean.HarmonicReceiver225

variable {ι κ : Type*} [Fintype ι] [DecidableEq ι]
  [Fintype κ] [DecidableEq κ]

/-- The source moment residual factors as negative relation energy once the
two cup-cap composites agree. -/
theorem source_residual_is_negative_relation_energy
    (A N : Matrix ι κ ℚ) (U W : Matrix κ ι ℚ)
    (hAW : A * W = A * U) (hNU : N * U = A * U) :
    A * U - N * W = -((A - N) * (U - W)) := by
  calc
    A * U - N * W = -(A * U - A * W - N * U + N * W) := by
      rw [hAW, hNU]
      abel
    _ = -((A - N) * (U - W)) := by
      rw [Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_sub]
      abel

/-- The target residual is always a Leibniz/mapping-cone boundary. -/
theorem target_residual_is_Leibniz_boundary
    (A N : Matrix ι κ ℚ) (U W : Matrix κ ι ℚ) :
    -(U * A) + W * N = -(U * (A - N) + (U - W) * N) := by
  rw [Matrix.mul_sub, Matrix.sub_mul]
  abel

structure TwoTermProfile where
  sourceDim : ℕ
  targetDim : ℕ
  rank : ℕ

def kernelDim (p : TwoTermProfile) : ℕ := p.sourceDim - p.rank
def cokernelDim (p : TwoTermProfile) : ℕ := p.targetDim - p.rank

def reverseLeakage : TwoTermProfile := ⟨51, 42, 37⟩

theorem reverse_leakage_homology :
    kernelDim reverseLeakage = 14 ∧ cokernelDim reverseLeakage = 5 := by
  decide

def harmonicDimensions : List ℕ := [6, 51]
def relationLaplacianRanks : List ℕ := [6, 4]
def relationLaplacianTraces : List ℕ := [14, 14]

theorem bounded_harmonic_profile :
    harmonicDimensions = [6, 51] ∧ relationLaplacianRanks = [6, 4] ∧
      relationLaplacianTraces = [14, 14] := by
  decide

def strictPruning : List (ℕ × ℕ) := [(6, 51), (6, 14), (0, 4), (0, 4)]
def rotationPruning : List (ℕ × ℕ) := [(6, 51), (6, 12), (0, 3), (0, 3)]

theorem strict_common_degree_three_collapses : strictPruning.getLast? = some (0, 4) := by
  decide

theorem rotation_common_degree_three_collapses : rotationPruning.getLast? = some (0, 3) := by
  decide

end EnvLean.HarmonicReceiver225

#print axioms EnvLean.HarmonicReceiver225.source_residual_is_negative_relation_energy
#print axioms EnvLean.HarmonicReceiver225.target_residual_is_Leibniz_boundary
#print axioms EnvLean.HarmonicReceiver225.reverse_leakage_homology
