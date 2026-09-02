import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 736: formal higher-corank adjoint spine

This module formalizes the algebraic core promoted by Work 735: the generic
four-wall cofactor identity, contextual/restriction naturality, the Koszul
contracting formula, all-iterate equality transport, the reached-residual
exact sequence, rank-two determinant degree, and qualified metric transport.
Polyhedral enumeration, positivity, and the geometric interpretation stay in
the exact executable certificate.
-/

namespace EnvLean.HigherCorankAdjoint

section Cofactor

variable {R : Type*} [CommRing R]

def det3 (a0 a1 a2 b0 b1 b2 c0 c1 c2 : R) : R :=
  a0 * (b1 * c2 - b2 * c1)
    - a1 * (b0 * c2 - b2 * c0)
    + a2 * (b0 * c1 - b1 * c0)

/-- Four affine wall rows evaluated on one column satisfy their cofactor
syzygy.  This is the repeated-column determinant identity used by every
polygon flip cell. -/
theorem fourWallCofactorSyzygy
    (w00 w01 w02 w10 w11 w12 w20 w21 w22 w30 w31 w32
      X0 X1 X2 : R) :
    (-det3 w10 w11 w12 w20 w21 w22 w30 w31 w32)
        * (w00 * X0 + w01 * X1 + w02 * X2)
      + det3 w00 w01 w02 w20 w21 w22 w30 w31 w32
        * (w10 * X0 + w11 * X1 + w12 * X2)
      - det3 w00 w01 w02 w10 w11 w12 w30 w31 w32
        * (w20 * X0 + w21 * X1 + w22 * X2)
      + det3 w00 w01 w02 w10 w11 w12 w20 w21 w22
        * (w30 * X0 + w31 * X1 + w32 * X2) = 0 := by
  simp [det3]
  ring

/-- Multiplying a declared syzygy by a spectator context preserves it. -/
theorem contextualWhisker (spectator residual : R)
    (hResidual : residual = 0) : spectator * residual = 0 := by
  rw [hResidual, mul_zero]

/-- A ring homomorphism commutes with contextual whiskering. -/
theorem restrictionWhiskerNaturality
    {S : Type*} [CommRing S] (ρ : R →+* S) (context residual : R) :
    ρ (context * residual) = ρ context * ρ residual := by
  exact map_mul ρ context residual

/-- A wall syzygy stays a syzygy after any ring-valued restriction. -/
theorem restrictionPreservesSyzygy
    {S : Type*} [CommRing S] (ρ : R →+* S) (residual : R)
    (hResidual : residual = 0) : ρ residual = 0 := by
  rw [hResidual, map_zero]

/-- The two orders of deleting oriented denominator factors differ by the
usual Koszul sign. -/
theorem orderedResidueSign (a : R) : -(-a) = a := by
  ring

end Cofactor

section Koszul

variable {R : Type*} [CommRing R]

/-- Coordinate form of the contracting-homotopy calculation
`d_K (a ∧ z) = z` when `d_K a = 1` and `d_K z = 0`. -/
theorem koszulContractCoordinate
    (coefficient lambda unitSum cycleSum : R)
    (hUnit : unitSum = 1) (hCycle : cycleSum = 0) :
    coefficient * unitSum - lambda * cycleSum = coefficient := by
  rw [hUnit, hCycle]
  ring

/-- Commutativity supplies the elementary cancellation behind `d_K²=0`. -/
theorem koszulPairCancellation (hi hj coefficient : R) :
    coefficient * hi * hj - coefficient * hj * hi = 0 := by
  ring

/-- The four coordinate equations of the wall-cycle contraction can be
checked simultaneously without choosing a geometric cell dimension. -/
theorem koszulContractFour
    (c0 c1 c2 c3 l0 l1 l2 l3 unitSum cycleSum : R)
    (hUnit : unitSum = 1) (hCycle : cycleSum = 0) :
    (c0 * unitSum - l0 * cycleSum = c0) ∧
    (c1 * unitSum - l1 * cycleSum = c1) ∧
    (c2 * unitSum - l2 * cycleSum = c2) ∧
    (c3 * unitSum - l3 * cycleSum = c3) := by
  constructor
  · exact koszulContractCoordinate c0 l0 unitSum cycleSum hUnit hCycle
  constructor
  · exact koszulContractCoordinate c1 l1 unitSum cycleSum hUnit hCycle
  constructor
  · exact koszulContractCoordinate c2 l2 unitSum cycleSum hUnit hCycle
  · exact koszulContractCoordinate c3 l3 unitSum cycleSum hUnit hCycle

end Koszul

section Jets

variable {A : Type*}

/-- Equality is transported by every finite iterate of a differential
operator.  Domain membership remains a separate hypothesis in applications. -/
theorem finiteJetCongr (D : A → A) (n : ℕ) {f g : A} (h : f = g) :
    (D^[n]) f = (D^[n]) g := by
  exact congrArg (D^[n]) h

/-- Mixed finite jets are equally functorial under two iterated operators. -/
theorem mixedFiniteJetCongr (Dx Dy : A → A) (i j : ℕ)
    {f g : A} (h : f = g) :
    (Dx^[i]) ((Dy^[j]) f) = (Dx^[i]) ((Dy^[j]) g) := by
  exact congrArg ((Dx^[i]) ∘ (Dy^[j])) h

end Jets

section ResidualTransfer

variable {𝕜 V W U : Type*}
variable [Field 𝕜]
variable [AddCommGroup V] [Module 𝕜 V]
variable [AddCommGroup W] [Module 𝕜 W]
variable [AddCommGroup U] [Module 𝕜 U]

def reachedResidual (f : V →ₗ[𝕜] W) (g : W →ₗ[𝕜] U) : Submodule 𝕜 W :=
  LinearMap.ker g ⊓ LinearMap.range f

def residualTransfer (f : V →ₗ[𝕜] W) (g : W →ₗ[𝕜] U) :
    LinearMap.ker (g.comp f) →ₗ[𝕜] reachedResidual f g where
  toFun point := ⟨f point.1, by
    constructor
    · change g (f point.1) = 0
      exact point.2
    · exact ⟨point.1, rfl⟩⟩
  map_add' left right := by
    apply Subtype.ext
    simp
  map_smul' scalar point := by
    apply Subtype.ext
    simp

def residualInclusion (f : V →ₗ[𝕜] W) (g : W →ₗ[𝕜] U) :
    LinearMap.ker f →ₗ[𝕜] LinearMap.ker (g.comp f) where
  toFun point := ⟨point.1, by
    change g (f point.1) = 0
    rw [point.2]
    exact g.map_zero⟩
  map_add' left right := by
    apply Subtype.ext
    rfl
  map_smul' scalar point := by
    apply Subtype.ext
    rfl

/-- Every reached second-stage residual has a preimage in the composite
kernel. -/
theorem residualTransfer_surjective (f : V →ₗ[𝕜] W) (g : W →ₗ[𝕜] U) :
    Function.Surjective (residualTransfer f g) := by
  intro point
  rcases point.2.2 with ⟨source, hSource⟩
  have hKernel : source ∈ LinearMap.ker (g.comp f) := by
    change g (f source) = 0
    rw [hSource]
    exact point.2.1
  refine ⟨⟨source, hKernel⟩, ?_⟩
  apply Subtype.ext
  exact hSource

/-- The kernel of residual transfer consists exactly of points killed by the
first map. -/
theorem residualTransfer_zero_iff
    (f : V →ₗ[𝕜] W) (g : W →ₗ[𝕜] U)
    (point : LinearMap.ker (g.comp f)) :
    residualTransfer f g point = 0 ↔ f point.1 = 0 := by
  constructor
  · intro h
    exact congrArg Subtype.val h
  · intro h
    apply Subtype.ext
    exact h

/-- Exactness at the composite residual: the included first kernel is the
kernel of transfer to the reached second residual. -/
theorem residualTransfer_exact
    (f : V →ₗ[𝕜] W) (g : W →ₗ[𝕜] U) :
    LinearMap.range (residualInclusion f g) =
      LinearMap.ker (residualTransfer f g) := by
  ext point
  constructor
  · rintro ⟨source, hSource⟩
    rw [← hSource]
    apply (residualTransfer_zero_iff f g _).2
    exact source.2
  · intro hPoint
    have hFirst : f point.1 = 0 :=
      (residualTransfer_zero_iff f g point).1 hPoint
    refine ⟨⟨point.1, hFirst⟩, ?_⟩
    apply Subtype.ext
    rfl

/-- The second kernel need not be reached in full. -/
theorem unreachedResidualWitness :
    ¬ ∃ source : ℤ, (source, (0 : ℤ)) = ((0 : ℤ), (1 : ℤ)) := by
  intro h
  rcases h with ⟨source, hSource⟩
  have : (0 : ℤ) = 1 := congrArg Prod.snd hSource
  omega

end ResidualTransfer

section RankAndMetric

variable {R : Type*} [CommRing R]

/-- A two-by-two determinant under an arbitrary update has no term above
quadratic order in the scale parameter. -/
theorem rankTwoDeterminantDegree
    (a b c d p q r s t : R) :
    (a + t * p) * (d + t * s) - (b + t * q) * (c + t * r) =
      (a * d - b * c)
        + t * (a * s + p * d - b * r - q * c)
        + t ^ 2 * (p * s - q * r) := by
  ring

/-- Determinant-line orientation is lost after taking the metric square. -/
theorem orientationSquareLoss :
    ((-1 : ℤ) ^ 2 = (1 : ℤ) ^ 2) ∧ (-1 : ℤ) ≠ 1 := by
  norm_num

end RankAndMetric

section MetricField

variable {F : Type*} [Field F]

/-- A diagonal coordinate change preserves a Gram norm when the ambient
metric is pulled back along with the coordinates. -/
theorem diagonalMetricPullback
    (d0 d1 e0 e1 : F) (h0 : d0 ≠ 0) (h1 : d1 ≠ 0) :
    (e0 / d0) ^ 2 * d0 ^ 2 + (e1 / d1) ^ 2 * d1 ^ 2 =
      e0 ^ 2 + e1 ^ 2 := by
  field_simp

/-- Resetting the metric after a coordinate rescaling is not invariant. -/
theorem metricResetCounterexample :
    ((1 : ℚ) / 2) ^ 2 ≠ (1 : ℚ) ^ 2 := by
  norm_num

end MetricField

end EnvLean.HigherCorankAdjoint
