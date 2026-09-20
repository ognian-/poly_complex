import Mathlib
import EnvLean.RelativeGreenHomology

set_option linter.style.header false

/-!
# Cap-stable primitive cocycles

The finite clients have a relative chain map and coefficientwise cocycle
restriction.  This file proves the abstract consequence: such a cap map is
injective on the rank-one integral relative quotient.
-/

namespace EnvLean.CapStableCocycle

universe u v w

open RelativeGreenHomology

variable {Small : Type u} {Big : Type v}
  [AddCommGroup Small] [Module ℤ Small]
  [AddCommGroup Big] [Module ℤ Big]

/-- A cap comparison retains both integral generation certificates and states
the two naturality laws needed by the induced relative-homology map. -/
structure CapComparison (Small : Type u) (Big : Type v)
    [AddCommGroup Small] [Module ℤ Small]
    [AddCommGroup Big] [Module ℤ Big] where
  small : IntegralGenerator Small
  big : IntegralGenerator Big
  cap : Small →ₗ[ℤ] Big
  maps_native : ∀ cycle ∈ small.native, cap cycle ∈ big.native
  maps_residue : cap small.residue = big.residue
  restrict_detector : big.detector.comp cap = small.detector

/-- Naturality sends the normalized residue to a detected target residue. -/
theorem cap_residue_detected (comparison : CapComparison Small Big) :
    comparison.big.detector (comparison.cap comparison.small.residue) = 1 := by
  rw [comparison.maps_residue, comparison.big.normalized]

/-- The target detector restricted along the cap equals the source detector
pointwise. -/
theorem detector_naturality (comparison : CapComparison Small Big)
    (cycle : Small) :
    comparison.big.detector (comparison.cap cycle) = comparison.small.detector cycle := by
  have equality := LinearMap.congr_fun comparison.restrict_detector cycle
  exact equality

/-- A cap-natural normalized cocycle reflects native boundaries.  This is the
integral injectivity kernel for the induced relative H2 map. -/
theorem cap_reflects_native (comparison : CapComparison Small Big)
    {cycle : Small} (targetNative : comparison.cap cycle ∈ comparison.big.native) :
    cycle ∈ comparison.small.native := by
  rw [RelativeGreenHomology.mem_native_iff_detector_zero comparison.small]
  rw [← detector_naturality comparison cycle]
  exact comparison.big.native_zero (comparison.cap cycle) targetNative

/-- Equality modulo target-native boundaries reflects equality modulo
source-native boundaries. -/
theorem cap_reflects_relative_equality (comparison : CapComparison Small Big)
    {first second : Small}
    (targetEquality : comparison.cap first - comparison.cap second ∈ comparison.big.native) :
    first - second ∈ comparison.small.native := by
  apply cap_reflects_native comparison
  simpa using targetEquality

/-- Product of two linear detectors, represented as a bilinear map before any
collision fold. -/
def productDetector {R : Type w} {Left : Type u} {Right : Type v}
    [CommRing R] [AddCommGroup Left] [Module R Left]
    [AddCommGroup Right] [Module R Right]
    (left : Left →ₗ[R] R) (right : Right →ₗ[R] R) :
    Left →ₗ[R] Right →ₗ[R] R where
  toFun value := (left value) • right
  map_add' first second := by
    ext value
    simp [add_mul]
  map_smul' scalar value := by
    ext target
    simp [mul_assoc]

/-- Two normalized one-sided detectors give a normalized product detector.
Descent through a concrete incidence fold remains a separate premise. -/
theorem productDetector_normalized {R : Type w} {Left : Type u} {Right : Type v}
    [CommRing R] [AddCommGroup Left] [Module R Left]
    [AddCommGroup Right] [Module R Right]
    (left : Left →ₗ[R] R) (right : Right →ₗ[R] R)
    (leftResidue : Left) (rightResidue : Right)
    (leftNormalized : left leftResidue = 1)
    (rightNormalized : right rightResidue = 1) :
    productDetector left right leftResidue rightResidue = 1 := by
  simp [productDetector, leftNormalized, rightNormalized]

/-- Separate rank-three and rank-four bases plus two-step propagation cover
every rank at least three. -/
theorem parity_tower_induction (Property : ℕ → Prop)
    (baseOdd : Property 3) (baseEven : Property 4)
    (step : ∀ n, 3 ≤ n → Property n → Property (n + 2)) :
    ∀ n, 3 ≤ n → Property n := by
  intro n
  induction n using Nat.strong_induction_on with
  | h n inductionHypothesis =>
      intro lowerBound
      by_cases atThree : n = 3
      · simpa [atThree] using baseOdd
      by_cases atFour : n = 4
      · simpa [atFour] using baseEven
      have atLeastFive : 5 ≤ n := by omega
      have previousBound : 3 ≤ n - 2 := by omega
      have previousSmaller : n - 2 < n := by omega
      have previous := inductionHypothesis (n - 2) previousSmaller previousBound
      have propagated := step (n - 2) previousBound previous
      convert propagated using 1
      omega

end EnvLean.CapStableCocycle

#print axioms EnvLean.CapStableCocycle.cap_reflects_native
#print axioms EnvLean.CapStableCocycle.cap_reflects_relative_equality
#print axioms EnvLean.CapStableCocycle.productDetector_normalized
#print axioms EnvLean.CapStableCocycle.parity_tower_induction
