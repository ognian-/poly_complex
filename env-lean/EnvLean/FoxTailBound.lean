import Mathlib

set_option linter.style.header false

/-! # Authority-separated Fox H tail envelopes -/

namespace EnvLean.FoxTailBound

noncomputable def exponentialTail (constant decay height : ℝ) : ℝ :=
  constant * Real.exp (-decay * height)

theorem exponentialTail_pos {constant decay height : ℝ}
    (constant_pos : 0 < constant) :
    0 < exponentialTail constant decay height := by
  unfold exponentialTail
  exact mul_pos constant_pos (Real.exp_pos _)

theorem exponentialTail_decreases {constant decay first second : ℝ}
    (constant_pos : 0 < constant) (decay_pos : 0 < decay)
    (height_lt : first < second) :
    exponentialTail constant decay second < exponentialTail constant decay first := by
  unfold exponentialTail
  apply mul_lt_mul_of_pos_left _ constant_pos
  apply Real.exp_lt_exp.mpr
  nlinarith

structure ContourBudget where
  certifiedTail : ℝ
  observedMeshDifference : ℝ
  tailNonnegative : 0 ≤ certifiedTail
  meshNonnegative : 0 ≤ observedMeshDifference

inductive AnalyticAuthority where
  | exactPoleLattice
  | analyticTailBound
  | numericalQuadrature
  | operatorProposal
  deriving DecidableEq, Repr

theorem quadrature_ne_tail :
    AnalyticAuthority.numericalQuadrature ≠ .analyticTailBound := by decide

theorem scalar_ne_operator :
    AnalyticAuthority.exactPoleLattice ≠ .operatorProposal := by decide

structure RationalPole where
  numerator : ℤ
  denominator : ℕ
  denominatorPositive : 0 < denominator

def collisionJetOrder (multiplicity : ℕ) : ℕ := multiplicity - 1

theorem collisionJetOrder_succ (n : ℕ) : collisionJetOrder (n + 1) = n := by
  simp [collisionJetOrder]

end EnvLean.FoxTailBound

#print axioms EnvLean.FoxTailBound.exponentialTail_pos
#print axioms EnvLean.FoxTailBound.exponentialTail_decreases
#print axioms EnvLean.FoxTailBound.quadrature_ne_tail
#print axioms EnvLean.FoxTailBound.scalar_ne_operator
#print axioms EnvLean.FoxTailBound.collisionJetOrder_succ
