import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 876: formal spine for curved metric witness geometry

This file formalizes only the stable algebraic shadows promoted by
Theory 57.  It does not formalize the source paper's categorical Kahler
program, analytic continuation, stability conditions, Grothendieck
fibrations, Matrix--Tree theory, or spectral-network conjectures.
-/

namespace EnvLean.CurvedMetricWitnessGeometry

open Matrix

section CurvatureSpan

variable {R : Type*} [Ring R]

def innerCurvature (F a : R) : R := F * a - a * F

theorem innerCurvature_zero_of_central (F a : R)
    (central : F * a = a * F) : innerCurvature F a = 0 := by
  simp [innerCurvature, central]

theorem centralCurvatures_sameOperator :
    (fun a : ℤ => innerCurvature 0 a) =
        (fun a : ℤ => innerCurvature 2 a) ∧
      (0 : ℤ) ≠ 2 := by
  constructor
  · funext a
    simp [innerCurvature]
    ring
  · norm_num

def twistedCurvature (F dDelta delta : R) : R :=
  F + dDelta + delta * delta

theorem twistCurvature_keepsLinearAndQuadratic
    (F dDelta delta : R) :
    twistedCurvature F dDelta delta = F + dDelta + delta * delta := by
  rfl

theorem successiveTwists
    (F dDelta dEpsilon delta epsilon : R) :
    twistedCurvature (twistedCurvature F dDelta delta)
        (dEpsilon + delta * epsilon + epsilon * delta) epsilon =
      twistedCurvature F (dDelta + dEpsilon) (delta + epsilon) := by
  simp [twistedCurvature]
  noncomm_ring

def compressedCurvature (p F dp : R) : R :=
  p * (F + dp * dp) * p

theorem compressionReceipt (p F dp : R) :
    compressedCurvature p F dp =
      p * F * p + p * (dp * dp) * p := by
  simp [compressedCurvature]
  noncomm_ring

end CurvatureSpan

section PhaseMassSpan

variable {R : Type*} [CommRing R]

def phaseEnergy (mass chargeNorm : R) : R :=
  mass ^ 2 - chargeNorm ^ 2

def bpsGap (mass chargeNorm : R) : R := mass - chargeNorm

def triangleDeficit (boundaryMass middleMass : R) : R :=
  boundaryMass - middleMass

theorem phaseEnergy_factor (mass chargeNorm : R) :
    phaseEnergy mass chargeNorm =
      bpsGap mass chargeNorm * (mass + chargeNorm) := by
  simp [phaseEnergy, bpsGap]
  ring

theorem boundaryGap_decomposes (boundaryMass middleMass chargeNorm : R) :
    bpsGap boundaryMass chargeNorm =
      triangleDeficit boundaryMass middleMass +
        bpsGap middleMass chargeNorm := by
  simp [bpsGap, triangleDeficit]

theorem trianglePhaseEnergy_drop
    (boundaryMass middleMass chargeNorm : R) :
    phaseEnergy boundaryMass chargeNorm -
        phaseEnergy middleMass chargeNorm =
      triangleDeficit boundaryMass middleMass *
        (boundaryMass + middleMass) := by
  simp [phaseEnergy, triangleDeficit]
  ring

theorem gap_eq_triangleDeficit_of_middleMass_eq_chargeNorm
    (boundaryMass middleMass chargeNorm : R)
    (middleMass_eq : middleMass = chargeNorm) :
    bpsGap boundaryMass chargeNorm =
      triangleDeficit boundaryMass middleMass := by
  simp [bpsGap, triangleDeficit, middleMass_eq]

theorem witnessPhaseEnergy (q : R) :
    phaseEnergy (2 * q + 1) 1 = 4 * q * (q + 1) := by
  simp [phaseEnergy]
  ring

theorem witnessGap (q : R) :
    bpsGap (2 * q + 1) 1 = 2 * q := by
  simp [bpsGap]

end PhaseMassSpan

theorem realPhaseEnergy_nonnegative
    (mass chargeNorm : ℝ) (charge_nonnegative : 0 ≤ chargeNorm)
    (bps : chargeNorm ≤ mass) : 0 ≤ phaseEnergy mass chargeNorm := by
  rw [phaseEnergy_factor]
  exact mul_nonneg (sub_nonneg.mpr bps) (add_nonneg (le_trans charge_nonnegative bps) charge_nonnegative)

theorem realTriangleEnergyDrop_nonnegative
    (boundaryMass middleMass chargeNorm : ℝ)
    (middle_nonnegative : 0 ≤ middleMass)
    (mass_triangle : middleMass ≤ boundaryMass) :
    0 ≤ phaseEnergy boundaryMass chargeNorm -
      phaseEnergy middleMass chargeNorm := by
  rw [trianglePhaseEnergy_drop]
  exact mul_nonneg (sub_nonneg.mpr mass_triangle)
    (add_nonneg (le_trans middle_nonnegative mass_triangle) middle_nonnegative)

section IncidenceSpan

section GenericGram

variable {R : Type*} [CommRing R]
variable {Edge Vertex : Type*} [Fintype Edge] [Fintype Vertex]

def incidenceGram
    (B : Matrix Edge Vertex R) (W : Matrix Edge Edge R) :
    Matrix Vertex Vertex R := B.transpose * W * B

theorem incidenceGram_kernel_of_incidenceKernel
    (B : Matrix Edge Vertex R) (W : Matrix Edge Edge R)
    (v : Vertex → R) (flat : B *ᵥ v = 0) :
    incidenceGram B W *ᵥ v = 0 := by
  rw [incidenceGram, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
  simp [flat]

theorem incidenceGram_constantKernel
    (B : Matrix Edge Vertex R) (W : Matrix Edge Edge R)
    (incidence : B *ᵥ (fun _ => 1) = 0) :
    incidenceGram B W *ᵥ (fun _ => 1) = 0 := by
  exact incidenceGram_kernel_of_incidenceKernel B W _ incidence

end GenericGram

def triangleIncidenceEnergy
    (w01 w12 w20 x0 x1 x2 : ℝ) : ℝ :=
  w01 * (x1 - x0) ^ 2 +
  w12 * (x2 - x1) ^ 2 +
  w20 * (x0 - x2) ^ 2

theorem incidenceEnergy_shiftInvariant
    (w01 w12 w20 x0 x1 x2 shift : ℝ) :
    triangleIncidenceEnergy w01 w12 w20
        (x0 + shift) (x1 + shift) (x2 + shift) =
      triangleIncidenceEnergy w01 w12 w20 x0 x1 x2 := by
  simp [triangleIncidenceEnergy]

theorem incidenceEnergy_ofConstant
    (w01 w12 w20 x : ℝ) :
    triangleIncidenceEnergy w01 w12 w20 x x x = 0 := by
  simp [triangleIncidenceEnergy]

theorem incidenceEnergy_nonnegative
    (w01 w12 w20 x0 x1 x2 : ℝ)
    (h01 : 0 ≤ w01) (h12 : 0 ≤ w12) (h20 : 0 ≤ w20) :
    0 ≤ triangleIncidenceEnergy w01 w12 w20 x0 x1 x2 := by
  dsimp [triangleIncidenceEnergy]
  positivity

def treePolynomial (w01 w12 w20 : ℝ) : ℝ :=
  w01 * w12 + w12 * w20 + w20 * w01

theorem treePolynomial_nonnegative
    (w01 w12 w20 : ℝ)
    (h01 : 0 ≤ w01) (h12 : 0 ≤ w12) (h20 : 0 ≤ w20) :
    0 ≤ treePolynomial w01 w12 w20 := by
  dsimp [treePolynomial]
  positivity

theorem determinantValuation_collision :
    (1 : ℕ) + 3 = 2 + 2 := by
  norm_num

theorem lowerProfile_separatesCollision :
    min (1 : ℕ) 3 ≠ min 2 2 := by
  norm_num

end IncidenceSpan

section RelativeFoldSpan

def twoDegreeEulerIndex (a b ambient : ℤ) : ℤ := a + b - ambient

theorem twoDegreeEulerReceipt
    (hLow hHigh a b ambient sumDimension : ℤ)
    (intersectionBalance : hLow + sumDimension = a + b)
    (quotientBalance : sumDimension + hHigh = ambient) :
    hLow - hHigh = twoDegreeEulerIndex a b ambient := by
  dsimp [twoDegreeEulerIndex]
  omega

theorem twoDegreeEulerIndex_symmetric (a b ambient : ℤ) :
    twoDegreeEulerIndex a b ambient = twoDegreeEulerIndex b a ambient := by
  simp [twoDegreeEulerIndex, add_comm]

theorem equalEuler_doesNotFixDegreePair :
    (1 : ℤ) - 1 = 0 ∧ (2 : ℤ) - 2 = 0 ∧
      ((1 : ℤ), (1 : ℤ)) ≠ ((2 : ℤ), (2 : ℤ)) := by
  norm_num

end RelativeFoldSpan

section GaugeSpan

variable {R : Type*} [CommRing R]

theorem contragredientGauge
    (scale : Rˣ) (incoming outgoing : R) :
    (outgoing * (↑(scale⁻¹) : R)) * ((↑scale : R) * incoming) =
      outgoing * incoming := by
  simp [mul_assoc]

end GaugeSpan

theorem nonunitPivot_control :
    (2 : ZMod 4) ≠ 0 ∧ ¬ IsUnit (2 : ZMod 4) := by
  decide

section TypedBoundaries

inductive HarmonicRegime where
  | kingMomentMap
  | nonarchAssociatedGraded
  | nonexpansive
  | lozengeFlat
  | categoricalOnePhase
  deriving DecidableEq

theorem harmonicRegimes_notIdentified :
    HarmonicRegime.kingMomentMap ≠ HarmonicRegime.lozengeFlat ∧
      HarmonicRegime.nonexpansive ≠ HarmonicRegime.categoricalOnePhase := by
  decide

inductive RelativeReceiptRole where
  | overlap
  | survivingQuotient
  | coherenceWitness
  deriving DecidableEq

theorem relativeReceiptRoles_distinct :
    RelativeReceiptRole.overlap ≠ RelativeReceiptRole.survivingQuotient ∧
      RelativeReceiptRole.survivingQuotient ≠
        RelativeReceiptRole.coherenceWitness := by
  decide

structure WitnessPacket where
  semanticBase : ℕ
  witnessLevel : ℕ
  receipt : ℕ
  deriving DecidableEq

def forgetWitness (packet : WitnessPacket) : ℕ := packet.semanticBase

theorem forgetWitness_preservesBase (packet : WitnessPacket) :
    forgetWitness packet = packet.semanticBase := by
  rfl

theorem equalBase_doesNotFixWitness :
    let left : WitnessPacket := ⟨1, 0, 0⟩
    let right : WitnessPacket := ⟨1, 1, 2⟩
    forgetWitness left = forgetWitness right ∧ left ≠ right := by
  decide

end TypedBoundaries

end EnvLean.CurvedMetricWitnessGeometry
