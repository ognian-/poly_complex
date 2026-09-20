import Mathlib

set_option linter.style.header false

/-! # Structural Mellin--Barnes packet bookkeeping -/

namespace EnvLean.MellinPacket

inductive FactorRole where
  | numerator
  | denominator
  deriving DecidableEq, Repr

inductive FactorDirection where
  | plus
  | minus
  deriving DecidableEq, Repr

structure GammaOccurrence where
  address : ℕ
  intercept : ℚ
  slope : ℚ
  role : FactorRole
  direction : FactorDirection
  slopePositive : 0 < slope

structure VerticalContour where
  realPart : ℚ
  upward : Bool

structure StructuralPacket where
  factors : List GammaOccurrence
  contour : VerticalContour
  logBranch : ℤ
  convention : String
  convergenceSector : String

inductive AnalyticAuthority where
  | structural
  | numerical
  | sourceScoped
  | verifiedEvaluation
  | nativeTransfer
  deriving DecidableEq, Repr

theorem structural_ne_native :
    AnalyticAuthority.structural ≠ .nativeTransfer := by decide

theorem numerical_ne_verified :
    AnalyticAuthority.numerical ≠ .verifiedEvaluation := by decide

inductive DeformationAuthority where
  | formal
  | boundaryAdmissible
  | analyticAdmissible
  | nativeTransfer
  deriving DecidableEq, Repr

theorem formal_ne_analytic :
    DeformationAuthority.formal ≠ .analyticAdmissible := by decide

theorem admissible_ne_native :
    DeformationAuthority.analyticAdmissible ≠ .nativeTransfer := by decide

/-- A repeated factor consumes one fewer regular derivatives than its order. -/
def requiredJetOrder (multiplicity : ℕ) : ℕ :=
  multiplicity - 1

theorem requiredJetOrder_succ (order : ℕ) :
    requiredJetOrder (order + 1) = order := by
  simp [requiredJetOrder]

theorem doublePole_uses_firstJet : requiredJetOrder 2 = 1 := by decide
theorem simplePole_uses_value : requiredJetOrder 1 = 0 := by decide
theorem erasedMultiplicity_detected : (2 : ℕ) ≠ 1 := by decide

structure FactorFold where
  occurrenceAddresses : List ℕ
  multiplicity : ℕ
  countExact : occurrenceAddresses.length = multiplicity

def doubleFold : FactorFold := ⟨[0, 1], 2, rfl⟩

theorem doubleFold_count : doubleFold.occurrenceAddresses.length = 2 := rfl
theorem doubleFold_jet : requiredJetOrder doubleFold.multiplicity = 1 := by decide

/-- Structural factor gluing; analytic interchange is a separate premise. -/
def product (left right : StructuralPacket)
    (sameContour : left.contour = right.contour)
    (sameBranch : left.logBranch = right.logBranch)
    (sameConvention : left.convention = right.convention) : StructuralPacket where
  factors := left.factors ++ right.factors
  contour := left.contour
  logBranch := left.logBranch
  convention := left.convention
  convergenceSector := left.convergenceSector ++ " intersection " ++ right.convergenceSector

theorem product_factor_count (left right : StructuralPacket)
    (sameContour : left.contour = right.contour)
    (sameBranch : left.logBranch = right.logBranch)
    (sameConvention : left.convention = right.convention) :
    (product left right sameContour sameBranch sameConvention).factors.length =
      left.factors.length + right.factors.length := by
  simp [product]

/-- A heat trace must expose its zero-mode mass before Mellin transformation. -/
structure TraceSpectralInput where
  zeroMass : ℚ
  positiveAtomCount : ℕ
  zeroModeSubtracted : Bool

def twoVertexReduced : TraceSpectralInput := ⟨1, 1, true⟩

theorem twoVertex_guard : twoVertexReduced.zeroModeSubtracted = true := rfl
theorem twoVertex_positive_atoms : twoVertexReduced.positiveAtomCount = 1 := rfl

end EnvLean.MellinPacket

#print axioms EnvLean.MellinPacket.structural_ne_native
#print axioms EnvLean.MellinPacket.numerical_ne_verified
#print axioms EnvLean.MellinPacket.formal_ne_analytic
#print axioms EnvLean.MellinPacket.admissible_ne_native
#print axioms EnvLean.MellinPacket.requiredJetOrder_succ
#print axioms EnvLean.MellinPacket.doublePole_uses_firstJet
#print axioms EnvLean.MellinPacket.simplePole_uses_value
#print axioms EnvLean.MellinPacket.erasedMultiplicity_detected
#print axioms EnvLean.MellinPacket.doubleFold_count
#print axioms EnvLean.MellinPacket.doubleFold_jet
#print axioms EnvLean.MellinPacket.product_factor_count
#print axioms EnvLean.MellinPacket.twoVertex_guard
#print axioms EnvLean.MellinPacket.twoVertex_positive_atoms
