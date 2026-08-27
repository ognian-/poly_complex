import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.LinearAlgebra.Matrix.DotProduct

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Typed carrier metric controls

This file records the construction-generic formal surface used by Work 142.
It deliberately separates carrier metrics, decorations, common-region
pullbacks, marked cell structures, dual-path lengths, and ambient chords.

The finite Work-55 and Work-134 inventories live in executable certificates,
not here.  In particular, this file contains no curvature theorem, no
classification of triangulations, and no converse turning semantic equality
or an unfilled boundary into a geometric cell.
-/

namespace EnvLean.CarrierMetricControls

open Matrix

universe u v w x y

/-! ## Decoration-independent carrier metrics -/

/-- A carrier with a separately typed decoration. -/
structure DecoratedCarrier (Carrier : Type u) (Decoration : Type v) where
  carrier : Carrier
  decoration : Decoration

/-- Exact distance data indexed only by the carrier, never by its decoration.
The metric axioms, when needed by a concrete realization, are separate
evidence; the comparison lemmas below only use exact distance preservation. -/
structure DecorationIndependentMetric
    (Carrier : Type u) (Point : Type v) (Distance : Type w) where
  distance : Carrier → Point → Point → Distance

/-- An exact isometry record for distance data with a common codomain. -/
structure ExactIsometry
    {Source : Type u} {Target : Type v} {Distance : Type w}
    (sourceDistance : Source → Source → Distance)
    (targetDistance : Target → Target → Distance) where
  toEquiv : Source ≃ Target
  map_distance : ∀ left right,
    targetDistance (toEquiv left) (toEquiv right) =
      sourceDistance left right

/-- A literal carrier equality gives an identity isometry for every metric
family which does not inspect decorations. -/
def carrierIdentityIsometry
    {Carrier : Type u} {Decoration : Type v} {Point : Type w}
    {Distance : Type x}
    (metric : DecorationIndependentMetric Carrier Point Distance)
    (source target : DecoratedCarrier Carrier Decoration)
    (carrier_eq : source.carrier = target.carrier) :
    ExactIsometry
      (metric.distance source.carrier)
      (metric.distance target.carrier) where
  toEquiv := Equiv.refl Point
  map_distance := by
    intro left right
    simp only [Equiv.refl_apply]
    rw [carrier_eq]

/-- The marked identity preserves a decorated carrier only when it preserves
both the literal carrier and its decoration. -/
def DecoratedIdentity
    {Carrier : Type u} {Decoration : Type v}
    (source target : DecoratedCarrier Carrier Decoration) : Prop :=
  source.carrier = target.carrier ∧ source.decoration = target.decoration

/-- Changing the decoration blocks the decorated identity, even if a
decoration-independent carrier metric is unchanged. -/
theorem not_decoratedIdentity_of_decoration_ne
    {Carrier : Type u} {Decoration : Type v}
    (source target : DecoratedCarrier Carrier Decoration)
    (decoration_ne : source.decoration ≠ target.decoration) :
    ¬ DecoratedIdentity source target := by
  intro identity
  exact decoration_ne identity.2

/-! ## Collapsed carrier projections and common-region pullbacks -/

/-- If a projection identifies two distinct states, it has no left inverse
and hence no two-sided inverse. -/
theorem no_leftInverse_of_projection_identifies
    {State : Type u} {Carrier : Type v}
    (projection : State → Carrier) {left right : State}
    (different : left ≠ right)
    (identified : projection left = projection right) :
    ¬ ∃ inverse : Carrier → State, Function.LeftInverse inverse projection := by
  rintro ⟨inverse, inverse_left⟩
  apply different
  rw [← inverse_left left, ← inverse_left right, identified]

/-- In particular, an identified pair prevents a two-sided inverse. -/
theorem no_twoSidedInverse_of_projection_identifies
    {State : Type u} {Carrier : Type v}
    (projection : State → Carrier) {left right : State}
    (different : left ≠ right)
    (identified : projection left = projection right) :
    ¬ ∃ inverse : Carrier → State,
      Function.LeftInverse inverse projection ∧
        Function.RightInverse inverse projection := by
  rintro ⟨inverse, inverse_left, _inverse_right⟩
  apply no_leftInverse_of_projection_identifies projection different identified
  exact ⟨inverse, inverse_left⟩

/-- Pull distance data back along a representation map. -/
def pullbackDistance
    {Source : Type u} {Region : Type v} {Distance : Type w}
    (regionDistance : Region → Region → Distance)
    (representation : Source → Region) : Source → Source → Distance :=
  fun left right => regionDistance (representation left) (representation right)

/-- Two representations bijective onto one common region are exactly
isometric when both metrics are defined by pullback from that region. -/
def commonRegionPullbackIsometry
    {Source : Type u} {Target : Type v} {Region : Type w}
    {Distance : Type x}
    (regionDistance : Region → Region → Distance)
    (sourceRepresentation : Source ≃ Region)
    (targetRepresentation : Target ≃ Region) :
    ExactIsometry
      (pullbackDistance regionDistance sourceRepresentation)
      (pullbackDistance regionDistance targetRepresentation) where
  toEquiv := sourceRepresentation.trans targetRepresentation.symm
  map_distance := by
    intro left right
    simp [pullbackDistance]

/-! ## Marked cell structures and diagonal exchange -/

/-- Only the marked one-skeleton needed to state the cheap cellular control. -/
structure MarkedOneSkeleton (Vertex : Type u) where
  edge : Vertex → Vertex → Prop

/-- The literal marked identity is cellular exactly when it preserves the
edge predicate in both directions. -/
def MarkedCellularIdentity {Vertex : Type u}
    (source target : MarkedOneSkeleton Vertex) : Prop :=
  ∀ left right, source.edge left right ↔ target.edge left right

/-- Removing one marked diagonal is enough to refute marked cellularity of
the identity map.  No assertion is made about an unmarked symmetry. -/
theorem diagonalExchange_not_markedCellular
    {Vertex : Type u} (source target : MarkedOneSkeleton Vertex)
    {oldLeft oldRight newLeft newRight : Vertex}
    (old_in_source : source.edge oldLeft oldRight)
    (old_not_target : ¬ target.edge oldLeft oldRight)
    (_new_in_target : target.edge newLeft newRight)
    (_new_not_source : ¬ source.edge newLeft newRight) :
    ¬ MarkedCellularIdentity source target := by
  intro cellular
  exact old_not_target ((cellular oldLeft oldRight).1 old_in_source)

/-! ## Adjacent-triangle barycenter identities over exact fields -/

/-- Coordinatewise barycenter of a triangle. -/
def triangleBarycenter
    {Index : Type u} {R : Type v} [Field R]
    (first second third : Index → R) : Index → R :=
  fun index => (first index + second index + third index) / 3

/-- Adjacent triangles with common vertices `a,b` have barycenter difference
one third of the difference of their opposite vertices. -/
theorem triangleBarycenter_sub
    {Index : Type u} {R : Type v} [Field R] [CharZero R]
    (a b c d : Index → R) :
    triangleBarycenter a b c - triangleBarycenter a b d =
      fun index => (c index - d index) / 3 := by
  funext index
  simp only [triangleBarycenter, Pi.sub_apply]
  ring

/-- Exact squared barycenter-distance formula.  It applies in particular over
`ℚ` and `ℝ`; no square root or inverse cosine is introduced. -/
theorem triangleBarycenter_sub_dotProduct
    {Index : Type u} {R : Type v}
    [Fintype Index] [Field R] [CharZero R]
    (a b c d : Index → R) :
    let difference := triangleBarycenter a b c - triangleBarycenter a b d
    difference ⬝ᵥ difference = ((c - d) ⬝ᵥ (c - d)) / 9 := by
  classical
  simp only [triangleBarycenter_sub a b c d]
  simp only [dotProduct, Pi.sub_apply]
  calc
    ∑ index, (c index - d index) / 3 * ((c index - d index) / 3) =
        ∑ index ∈ Finset.univ,
          ((c index - d index) * (c index - d index)) * (9 : R)⁻¹ := by
      apply Finset.sum_congr rfl
      intro index _
      ring
    _ = (∑ index ∈ Finset.univ,
          (c index - d index) * (c index - d index)) * (9 : R)⁻¹ :=
      (Finset.sum_mul Finset.univ
        (fun index => (c index - d index) * (c index - d index))
        (9 : R)⁻¹).symm
    _ = (∑ index, (c index - d index) * (c index - d index)) / 9 := by
      rw [div_eq_mul_inv]

/-! ## Coordinate-free unit regular tetrahedron Gram data -/

/-- Centered Gram matrix of a regular tetrahedron with unit edge lengths.
No external coordinate realization is chosen. -/
def regularTetrahedronGram (left right : Fin 4) : ℚ :=
  if left = right then 3 / 8 else -1 / 8

/-- Squared distance derived from a Gram kernel. -/
def gramDistanceSq {Vertex : Type u} {R : Type v} [Ring R]
    (gram : Vertex → Vertex → R) (left right : Vertex) : R :=
  gram left left + gram right right - 2 * gram left right

/-- Every distinct pair of regular-tetrahedron vertices has squared distance
one. -/
theorem regularTetrahedron_edgeSq
    {left right : Fin 4} (different : left ≠ right) :
    gramDistanceSq regularTetrahedronGram left right = 1 := by
  simp [gramDistanceSq, regularTetrahedronGram, different]
  norm_num

/-- Inner product of two edge vectors derived solely from a Gram kernel. -/
def gramEdgeInner {Vertex : Type u} {R : Type v} [Ring R]
    (gram : Vertex → Vertex → R) (base left right : Vertex) : R :=
  gram left right - gram left base - gram base right + gram base base

/-- Two distinct unit edges in one regular-tetrahedron face have inner
product `1/2`.  Together with unit edge squares this is the exact Gram/angle
ratio certificate for an equilateral face. -/
theorem regularTetrahedron_faceEdgeInner
    {base left right : Fin 4}
    (base_ne_left : base ≠ left)
    (base_ne_right : base ≠ right)
    (left_ne_right : left ≠ right) :
    gramEdgeInner regularTetrahedronGram base left right = 1 / 2 := by
  have left_ne_base : left ≠ base := Ne.symm base_ne_left
  simp [gramEdgeInner, regularTetrahedronGram, base_ne_right,
    left_ne_base, left_ne_right]
  norm_num

/-- Edge Gram matrix at one vertex of a unit equilateral face. -/
def regularTriangleEdgeGram : Matrix (Fin 2) (Fin 2) ℚ :=
  !![(1 : ℚ), 1 / 2;
     1 / 2, 1]

/-- Edge Gram matrix at one vertex of a unit regular tetrahedron. -/
def regularTetrahedronEdgeGram : Matrix (Fin 3) (Fin 3) ℚ :=
  !![(1 : ℚ), 1 / 2, 1 / 2;
     1 / 2, 1, 1 / 2;
     1 / 2, 1 / 2, 1]

theorem regularTriangleEdgeGram_det :
    regularTriangleEdgeGram.det = 3 / 4 := by
  rw [Matrix.det_fin_two]
  norm_num [regularTriangleEdgeGram]

theorem regularTetrahedronEdgeGram_det :
    regularTetrahedronEdgeGram.det = 1 / 2 := by
  rw [Matrix.det_fin_three]
  change
    (1 : ℚ) * 1 * 1 - 1 * (1 / 2) * (1 / 2)
      - (1 / 2) * (1 / 2) * 1 + (1 / 2) * (1 / 2) * (1 / 2)
      + (1 / 2) * (1 / 2) * (1 / 2) - (1 / 2) * 1 * (1 / 2) = 1 / 2
  norm_num

/-- Squared area obtained from the actual two-by-two face Gram determinant
and the factor `(2!)²`. -/
theorem regularTetrahedron_faceAreaSq :
    regularTriangleEdgeGram.det / 4 = 3 / 16 := by
  rw [regularTriangleEdgeGram_det]
  norm_num

/-- Squared volume obtained from the actual regular-tetrahedron edge Gram
determinant and the factor `(3!)²`. -/
theorem regularTetrahedron_volumeSq :
    regularTetrahedronEdgeGram.det / 36 = 1 / 72 := by
  rw [regularTetrahedronEdgeGram_det]
  norm_num

/-! ## Incidence-count deficit algebra -/

/-- Formal incidence-count deficit.  `fullAngle` is `2π` for an interior
hinge and normally `π` for a boundary hinge. -/
def incidenceDeficit
    {R : Type u} [Ring R] (fullAngle cellAngle : R) (incidence : ℕ) : R :=
  fullAngle - incidence * cellAngle

/-- Adding one incident regular cell subtracts exactly one cell angle. -/
theorem incidenceDeficit_succ
    {R : Type u} [Ring R] (fullAngle cellAngle : R) (incidence : ℕ) :
    incidenceDeficit fullAngle cellAngle (incidence + 1) =
      incidenceDeficit fullAngle cellAngle incidence - cellAngle := by
  simp only [incidenceDeficit, Nat.cast_add, Nat.cast_one, add_mul, one_mul]
  abel

/-- Boundary-vertex deficit for unit regular triangles. -/
noncomputable def regularTriangleBoundaryDeficit (incidence : ℕ) : ℝ :=
  incidenceDeficit Real.pi (Real.pi / 3) incidence

/-- Interior-vertex deficit for unit regular triangles. -/
noncomputable def regularTriangleInteriorDeficit (incidence : ℕ) : ℝ :=
  incidenceDeficit (2 * Real.pi) (Real.pi / 3) incidence

/-- The regular-tetrahedron internal dihedral angle, retained symbolically. -/
noncomputable def regularTetrahedronDihedral : ℝ :=
  Real.arccos (1 / 3)

/-- Boundary-hinge Regge deficit under the declared `π` convention. -/
noncomputable def regularTetrahedronBoundaryDeficit (incidence : ℕ) : ℝ :=
  incidenceDeficit Real.pi regularTetrahedronDihedral incidence

/-- Interior-hinge Regge deficit under the declared `2π` convention. -/
noncomputable def regularTetrahedronInteriorDeficit (incidence : ℕ) : ℝ :=
  incidenceDeficit (2 * Real.pi) regularTetrahedronDihedral incidence

theorem regularTriangleBoundaryDeficit_succ (incidence : ℕ) :
    regularTriangleBoundaryDeficit (incidence + 1) =
      regularTriangleBoundaryDeficit incidence - Real.pi / 3 := by
  exact incidenceDeficit_succ Real.pi (Real.pi / 3) incidence

theorem regularTetrahedronInteriorDeficit_succ (incidence : ℕ) :
    regularTetrahedronInteriorDeficit (incidence + 1) =
      regularTetrahedronInteriorDeficit incidence -
        regularTetrahedronDihedral := by
  exact incidenceDeficit_succ (2 * Real.pi)
    regularTetrahedronDihedral incidence

/-! ## Intrinsic dual paths and ambient chords are different types -/

/-- Squared length of a path constrained to the intrinsic dual carrier. -/
structure IntrinsicDualPathSq (R : Type u) where
  value : R

/-- Squared length of an ambient straight chord. -/
structure AmbientChordSq (R : Type u) where
  value : R

/-- Boundary-barycentric dual path between two adjacent faces of the abstract
unit regular tetrahedron. -/
def regularTetrahedronIntrinsicDualPathSq : IntrinsicDualPathSq ℚ :=
  ⟨1 / 3⟩

/-- Straight ambient chord between the same two face barycenters, allowed to
pass through the tetrahedron. -/
def regularTetrahedronAmbientFaceChordSq : AmbientChordSq ℚ :=
  ⟨1 / 9⟩

/-- Even their underlying rational values differ; their wrappers additionally
prevent accidental type-level identification. -/
theorem regularTetrahedron_dualPath_ne_ambientChord :
    regularTetrahedronIntrinsicDualPathSq.value ≠
      regularTetrahedronAmbientFaceChordSq.value := by
  norm_num [regularTetrahedronIntrinsicDualPathSq,
    regularTetrahedronAmbientFaceChordSq]

end EnvLean.CarrierMetricControls

#print axioms EnvLean.CarrierMetricControls.carrierIdentityIsometry
#print axioms EnvLean.CarrierMetricControls.no_twoSidedInverse_of_projection_identifies
#print axioms EnvLean.CarrierMetricControls.commonRegionPullbackIsometry
#print axioms EnvLean.CarrierMetricControls.diagonalExchange_not_markedCellular
#print axioms EnvLean.CarrierMetricControls.triangleBarycenter_sub_dotProduct
#print axioms EnvLean.CarrierMetricControls.regularTetrahedron_edgeSq
#print axioms EnvLean.CarrierMetricControls.regularTetrahedron_faceEdgeInner
#print axioms EnvLean.CarrierMetricControls.regularTetrahedronEdgeGram_det
#print axioms EnvLean.CarrierMetricControls.regularTetrahedron_volumeSq
#print axioms EnvLean.CarrierMetricControls.incidenceDeficit_succ
#print axioms EnvLean.CarrierMetricControls.regularTetrahedron_dualPath_ne_ambientChord
