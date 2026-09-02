import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 815: formal spine for exact-ranked and local-system reflection

Only stable algebraic consequences independently reconstructed in Work 814
are included. Finite search, analytic branch selection, spectral heuristics,
and global completeness are deliberately outside this file.
-/

open scoped BigOperators

namespace EnvLean.ExactRankedReflection

section RankCoordinates

structure RankedCell where
  dimension : ℕ
  realRank : ℚ

theorem realRank_canBeNonintegral :
    ∃ cell : RankedCell, cell.dimension = 0 ∧ cell.realRank = 1 / 2 := by
  exact ⟨⟨0, 1 / 2⟩, rfl, rfl⟩

theorem rankGap_translationInvariant (a b shift : ℚ) :
    (a + shift) - (b + shift) = a - b := by
  ring

theorem rankGap_positiveScale (a b scale : ℚ) :
    scale * a - scale * b = scale * (a - b) := by
  ring

end RankCoordinates

section GapConvolution

variable {R ι : Type*} [CommRing R] [Fintype ι]

theorem weightedPacket_factor
    (left right term : ι → R) (common : R)
    (character : ∀ index, left index * right index = common) :
    ∑ index, (left index * right index) * term index =
      common * ∑ index, term index := by
  simp_rw [character]
  exact (Finset.mul_sum Finset.univ term common).symm

theorem weightedPacket_vanishes
    (left right term : ι → R) (common : R)
    (character : ∀ index, left index * right index = common)
    (packet : ∑ index, term index = 0) :
    ∑ index, (left index * right index) * term index = 0 := by
  rw [weightedPacket_factor left right term common character, packet, mul_zero]

theorem powerWeight_multiplicative (base : R) (a b : ℕ) :
    base ^ a * base ^ b = base ^ (a + b) := by
  exact (pow_add base a b).symm

theorem affineWeight_notCharacter :
    ((1 + 1 : ℤ) * (1 + 3)) ≠ (1 + 2) * (1 + 2) := by
  norm_num

end GapConvolution

section Deformation

variable {R : Type*} [Ring R]

def commutator (X B : R) : R := X * B - B * X

theorem deformedSquare_expand (B A : R) :
    (B + A) ^ 2 = B ^ 2 + (B * A + A * B) + A ^ 2 := by
  simp only [pow_two]
  noncomm_ring

theorem tangentSquare_obstruction (B A : R)
    (baseExact : B ^ 2 = 0) (tangent : B * A + A * B = 0) :
    (B + A) ^ 2 = A ^ 2 := by
  rw [deformedSquare_expand, baseExact, tangent]
  simp

theorem squareZeroTangent_integrates (B A : R)
    (baseExact : B ^ 2 = 0) (tangent : B * A + A * B = 0)
    (higher : A ^ 2 = 0) :
    (B + A) ^ 2 = 0 := by
  rw [tangentSquare_obstruction B A baseExact tangent, higher]

theorem gaugeTangent_isCycle (X B : R) (baseExact : B ^ 2 = 0) :
    B * commutator X B + commutator X B * B = 0 := by
  have productExact : B * B = 0 := by simpa [pow_two] using baseExact
  calc
    B * commutator X B + commutator X B * B =
        -(B * B) * X + X * (B * B) := by
          simp only [commutator]
          noncomm_ring
    _ = 0 := by rw [productExact]; simp

theorem conjugationPreservesSquareZero (U V B : R)
    (inverse : V * U = 1) (baseExact : B ^ 2 = 0) :
    (U * B * V) ^ 2 = 0 := by
  have productExact : B * B = 0 := by simpa [pow_two] using baseExact
  rw [pow_two]
  calc
    (U * B * V) * (U * B * V) = U * B * (V * U) * B * V := by
      noncomm_ring
    _ = U * (B * B) * V := by rw [inverse]; simp [mul_assoc]
    _ = 0 := by rw [productExact]; simp

theorem zeroBase_tangentNeedNotIntegrate :
    ((0 : ℤ) * 1 + 1 * 0 = 0) ∧ (0 + 1) ^ 2 ≠ 0 := by
  norm_num

end Deformation

section FoxAndObjectsPerDimension

variable {R : Type*} [CommRing R]

theorem foxFactorization (z : R) : ∀ degree : ℕ,
    (z - 1) * (∑ index ∈ Finset.range degree, z ^ index) =
      z ^ degree - 1 := by
  intro degree
  induction degree with
  | zero => simp
  | succ degree inductionHypothesis =>
      rw [Finset.sum_range_succ, mul_add, inductionHypothesis, pow_succ]
      ring

structure BoundaryPair where
  d10 : R
  d21 : R

def BoundaryPair.curvature (boundary : BoundaryPair (R := R)) : R :=
  boundary.d10 * boundary.d21

def foxBoundary (z : R) (degree : ℕ) : BoundaryPair (R := R) where
  d10 := z - 1
  d21 := ∑ index ∈ Finset.range degree, z ^ index

theorem foxBoundary_curvature (z : R) (degree : ℕ) :
    (foxBoundary z degree).curvature = z ^ degree - 1 := by
  exact foxFactorization z degree

theorem nestedFoxFactorization (z : R) (outer inner : ℕ) :
    (z ^ outer - 1) *
        (∑ index ∈ Finset.range inner, z ^ (outer * index)) =
      z ^ (outer * inner) - 1 := by
  simpa [pow_mul] using foxFactorization (z ^ outer) inner

def HomologyAdmissible (curvature : R) : Prop := curvature = 0

theorem nonzeroCurvature_notHomologyAdmissible (curvature : R)
    (nonzero : curvature ≠ 0) : ¬ HomologyAdmissible curvature := by
  exact nonzero

end FoxAndObjectsPerDimension

section CyclicAnnihilation

theorem cyclicExtension_iff_dvd (order exponent : ℕ) :
    exponent % order = 0 ↔ order ∣ exponent := by
  exact Nat.dvd_iff_mod_eq_zero.symm

theorem reducedRootExtension_iff_dvd
    (numerator denominator winding : ℕ)
    (reducedOrder : ℕ)
    (orderDefinition : reducedOrder = denominator / denominator.gcd numerator) :
    winding % reducedOrder = 0 ↔ reducedOrder ∣ winding := by
  subst reducedOrder
  exact Nat.dvd_iff_mod_eq_zero.symm

theorem phaseOrder_notDifferentialNilpotency : (3 : ℕ) ≠ 2 := by
  norm_num

end CyclicAnnihilation

section PhaseAndPath

variable {G : Type*} [Group G]

theorem potentialTriangle_hasTrivialHolonomy (a b c : G) :
    (a * b⁻¹) * (b * c⁻¹) * (c * a⁻¹) = 1 := by
  group

variable {A : Type*} [CommGroup A]

theorem abelianCharacter_killsCommutator (a b : A) :
    a * b * a⁻¹ * b⁻¹ = 1 := by
  calc
    a * b * a⁻¹ * b⁻¹ = a * a⁻¹ * (b * b⁻¹) := by ac_rfl
    _ = 1 := by simp

end PhaseAndPath

section FoldDescent

variable {R : Type*} [Ring R]

theorem conjugatedFold_of_coefficientDescent
    (T Q B D Dinv E Einv : R)
    (fold : T * Q = Q * B)
    (sourceDescent : Dinv * Q = Q * Einv)
    (targetDescent : D * Q = Q * E) :
    (D * T * Dinv) * Q = Q * (E * B * Einv) := by
  calc
    (D * T * Dinv) * Q = D * T * (Dinv * Q) := by noncomm_ring
    _ = D * T * (Q * Einv) := by rw [sourceDescent]
    _ = D * (T * Q) * Einv := by noncomm_ring
    _ = D * (Q * B) * Einv := by rw [fold]
    _ = (D * Q) * B * Einv := by noncomm_ring
    _ = (Q * E) * B * Einv := by rw [targetDescent]
    _ = Q * (E * B * Einv) := by noncomm_ring

theorem exactFold_iterates (T Q B : R) (fold : T * Q = Q * B) :
    ∀ exponent : ℕ, T ^ exponent * Q = Q * B ^ exponent := by
  intro exponent
  induction exponent with
  | zero => simp
  | succ exponent inductionHypothesis =>
      calc
        T ^ (exponent + 1) * Q = (T ^ exponent * T) * Q := by rw [pow_succ]
        _ = T ^ exponent * (T * Q) := by simp [mul_assoc]
        _ = T ^ exponent * (Q * B) := by rw [fold]
        _ = (T ^ exponent * Q) * B := by simp [mul_assoc]
        _ = (Q * B ^ exponent) * B := by rw [inductionHypothesis]
        _ = Q * (B ^ exponent * B) := by simp [mul_assoc]
        _ = Q * B ^ (exponent + 1) := by rw [pow_succ]

theorem operatorFold_doesNotImplyCoefficientDescent :
    (((-1 : ℤ) * 0 * (-1)) * 1 = 1 * (1 * 0 * 1)) ∧
      ¬ ((-1 : ℤ) * 1 = 1 * 1) := by
  norm_num

end FoldDescent

section OptionalWitnessPacking

structure ChartBase where
  separator : List ℕ
  objectSort : ℕ
  coefficientSort : ℕ
  guards : List ℕ
  deriving DecidableEq

structure RankedLens where
  rankFrame : Option ℕ
  phaseClass : Option ℕ
  coefficientResidual : Option ℕ
  operatorResidual : Option ℕ
  factorPresentation : Option ℕ
  deriving DecidableEq

structure ChartKey where
  base : ChartBase
  lens : RankedLens
  deriving DecidableEq

def forgetLens (key : ChartKey) : ChartBase := key.base

theorem forgetLens_preservesBase (key : ChartKey) :
    forgetLens key = key.base := by
  rfl

theorem unequalCoefficientResidual_notPackable
    (left right : ChartKey)
    (different : left.lens.coefficientResidual ≠
      right.lens.coefficientResidual) :
    left ≠ right := by
  intro equality
  exact different (congrArg (fun key => key.lens.coefficientResidual) equality)

theorem sameOperatorResidual_doesNotForcePacking
    (left right : ChartKey)
    (different : left.lens.coefficientResidual ≠
      right.lens.coefficientResidual)
    (_sameOperator : left.lens.operatorResidual = right.lens.operatorResidual) :
    left ≠ right := by
  exact unequalCoefficientResidual_notPackable left right different

end OptionalWitnessPacking

section ExactnessControls

theorem nearZero_isNotZero : (1 : ℚ) / 1000000 ≠ 0 := by
  norm_num

theorem rankPhase_isNotOrientationSign : (0 : ℤ) ≠ 1 := by
  norm_num

end ExactnessControls

end EnvLean.ExactRankedReflection
