import EnvLean.MellinPacket

set_option linter.style.header false

/-! # Finite residue-jet bookkeeping -/

namespace EnvLean.ResidueJetFinite

def requiredDegree (multiplicity : ℕ) : ℕ := multiplicity - 1

theorem requiredDegree_succ (order : ℕ) :
    requiredDegree (order + 1) = order := by
  simp [requiredDegree]

/-- A finite regular jet carries exactly the coefficients through the required degree. -/
structure ResidueJet (R : Type*) where
  multiplicity : ℕ
  coefficients : List R
  complete : coefficients.length = multiplicity

def topCoefficient? {R : Type*} (jet : ResidueJet R) : Option R :=
  jet.coefficients[jet.multiplicity - 1]?

theorem simpleJet_degree : requiredDegree 1 = 0 := by decide
theorem sixthOrderJet_degree : requiredDegree 6 = 5 := by decide

/-- Truncated convolution is the coefficient law for multiplying regular jets. -/
def convolutionCoefficient [Semiring R] (left right : ℕ → R) (degree : ℕ) : R :=
  ∑ index ∈ Finset.range (degree + 1), left index * right (degree - index)

theorem convolutionCoefficient_zero [Semiring R] (left right : ℕ → R) :
    convolutionCoefficient left right 0 = left 0 * right 0 := by
  simp [convolutionCoefficient]

structure PoleWindow where
  depth : ℕ
  lowerWall : ℤ
  upperWall : ℤ
  ordered : lowerWall ≤ upperWall

def depthEightWindow : PoleWindow := ⟨8, -5, 5, by decide⟩

theorem depthEightWindow_width :
    depthEightWindow.upperWall - depthEightWindow.lowerWall = 10 := by decide

inductive JetAuthority where
  | formalRecurrence
  | exactCoefficient
  | numericalContour
  | sourceScopedAnalysis
  deriving DecidableEq, Repr

theorem numerical_ne_exact :
    JetAuthority.numericalContour ≠ .exactCoefficient := by decide

end EnvLean.ResidueJetFinite

#print axioms EnvLean.ResidueJetFinite.requiredDegree_succ
#print axioms EnvLean.ResidueJetFinite.simpleJet_degree
#print axioms EnvLean.ResidueJetFinite.sixthOrderJet_degree
#print axioms EnvLean.ResidueJetFinite.convolutionCoefficient_zero
#print axioms EnvLean.ResidueJetFinite.depthEightWindow_width
#print axioms EnvLean.ResidueJetFinite.numerical_ne_exact
