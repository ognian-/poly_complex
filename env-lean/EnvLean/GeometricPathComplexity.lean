import EnvLean.GeometricKernel

set_option linter.style.header false

/-!
# Work 90: geometric path measures and bounded-change lower bounds

The selected Work-88 branch contains an equal-`Phi` pair with no path in the
frozen aggregate relation.  Consequently there is no valid *total* finite
upper-bound specification for all equal-`Phi` certified pairs: validity of
such a specification includes a path witness.  This is not an infinite-
distance convention and does not say that distances inside connected
components are unbounded.

The second half is the abstract Lipschitz argument used by the executable
tetrahedron potential.  It is conditional on an actual length-indexed path.
-/

namespace EnvLean.GeometricPathComplexity

universe u v

open EnvLean.ArithmeticMacroball
open EnvLean.GeometricKernel

/-! ## Frozen, noninterchangeable measure coordinates -/

/-- Endpoint coordinates.  The semantic cell census is the ordered triple
given by the first three fields; it is not added to the other coordinates. -/
structure EndpointMeasures where
  semanticVertices : Nat
  semanticEdges : Nat
  semanticFaces : Nat
  maximumFaceValence : Nat
  meshVertices : Nat
  tetrahedra : Nat
  labelBitSize : Nat
deriving DecidableEq, Repr

/-- Intermediate-size bounds are coordinatewise maxima, never a hidden
weighted sum. -/
structure MaximumIntermediateMeasures where
  semanticVertices : Nat
  semanticEdges : Nat
  semanticFaces : Nat
  maximumFaceValence : Nat
  meshVertices : Nat
  tetrahedra : Nat
  labelBitSize : Nat
deriving DecidableEq, Repr

/-- Path length, coordinatewise intermediate maxima, and stored proof-DAG
nodes remain distinct measures.  Unrolling is recorded separately because a
shared DAG may be smaller than its ordinary path. -/
structure PathCertificateMeasures where
  pathLength : Nat
  maximumIntermediate : MaximumIntermediateMeasures
  storedProofDAGNodes : Nat
  unrolledGroundSteps : Nat
deriving DecidableEq, Repr

/-! ## A total finite upper-bound specification cannot inhabit this branch -/

/-- A deliberately weak validity interface for total finite upper bounds.
Any stronger specification must at least supply `connectsEqualPhi`; the three
numeric functions alone do not make a bound valid. -/
structure TotalFiniteUpperBounds {GBall : Type u}
    (adapter : FrozenAggregateAdapter GBall) where
  endpointMeasures : GBall → EndpointMeasures
  pathLengthUpper : EndpointMeasures → EndpointMeasures → Nat
  maximumIntermediateUpper :
    EndpointMeasures → EndpointMeasures → MaximumIntermediateMeasures
  proofDAGUpper : EndpointMeasures → EndpointMeasures → Nat
  connectsEqualPhi : ∀ source target,
    semanticPhi (adapter.boundary source) =
      semanticPhi (adapter.boundary target) →
    Nonempty (FrozenAggregatePath adapter source target)

/-- No valid all-equal-`Phi` total finite bound exists for the selected frozen
presentation, because its required path witness fails at `K0/G(empty)`. -/
theorem noTotalFiniteUpperBounds {GBall : Type u}
    (adapter : FrozenAggregateAdapter GBall) :
    ¬ Nonempty (TotalFiniteUpperBounds adapter) := by
  rintro ⟨bounds⟩
  rcases bounds.connectsEqualPhi adapter.k0 adapter.gEmpty
      (adapter_endpoints_equal_Phi adapter) with ⟨path⟩
  exact no_frozenAggregatePath_K0_to_GEmpty adapter path

/-! ## Length-indexed paths and a general bounded-change theorem -/

inductive LengthIndexedPath {α : Type v} (Step : α → α → Prop) :
    α → α → Nat → Prop where
  | refl (point : α) : LengthIndexedPath Step point point 0
  | tail {source middle target : α} {length : Nat} :
      LengthIndexedPath Step source middle length →
      Step middle target →
      LengthIndexedPath Step source target (length + 1)

/-- A triangle-compatible variation bounded by `C` on each ground step is at
most `C * length` along every length-indexed path. -/
theorem boundedChange_path_variation_le {α : Type v}
    {Step : α → α → Prop}
    (variation : α → α → Nat)
    (C : Nat)
    (variationRefl : ∀ point, variation point point = 0)
    (variationTriangle : ∀ source middle target,
      variation source target ≤
        variation source middle + variation middle target)
    (stepBound : ∀ {source target}, Step source target →
      variation source target ≤ C)
    {source target : α} {length : Nat}
    (path : LengthIndexedPath Step source target length) :
    variation source target ≤ C * length := by
  induction path with
  | refl =>
      simpa using variationRefl source
  | @tail middle target length path step inductionHypothesis =>
      calc
        variation _ target ≤
            variation _ middle + variation middle target :=
          variationTriangle _ middle target
        _ ≤ C * length + C :=
          Nat.add_le_add inductionHypothesis (stepBound step)
        _ = C * (length + 1) := by simp [Nat.mul_succ]

/-- Exact natural-number ceiling form of the Lipschitz lower bound.
Positivity of `C` is explicit, so a conserved quantity with constant zero
cannot be divided into a spurious distance bound. -/
theorem lipschitz_path_length_lower_bound {α : Type v}
    {Step : α → α → Prop}
    (variation : α → α → Nat)
    (C : Nat)
    (positiveConstant : 0 < C)
    (variationRefl : ∀ point, variation point point = 0)
    (variationTriangle : ∀ source middle target,
      variation source target ≤
        variation source middle + variation middle target)
    (stepBound : ∀ {source target}, Step source target →
      variation source target ≤ C)
    {source target : α} {length : Nat}
    (path : LengthIndexedPath Step source target length) :
    variation source target ⌈/⌉ C ≤ length := by
  rw [ceilDiv_le_iff_le_mul positiveConstant]
  exact boundedChange_path_variation_le variation C variationRefl
    variationTriangle stepBound path

/-- The exact formula serialized by Python for the promoted constant `3`. -/
theorem tetrahedron_path_length_lower_bound_formula {α : Type v}
    {Step : α → α → Prop}
    (variation : α → α → Nat)
    (variationRefl : ∀ point, variation point point = 0)
    (variationTriangle : ∀ source middle target,
      variation source target ≤
        variation source middle + variation middle target)
    (stepBound : ∀ {source target}, Step source target →
      variation source target ≤ 3)
    {source target : α} {length : Nat}
    (path : LengthIndexedPath Step source target length) :
    (variation source target + 3 - 1) / 3 ≤ length := by
  rw [← Nat.ceilDiv_eq_add_pred_div]
  exact lipschitz_path_length_lower_bound variation 3 (by decide)
    variationRefl variationTriangle stepBound path

/-- Nondivisible endpoint variations are rounded upward, not downward. -/
theorem tetrahedron_ceiling_remainder_regression :
    1 ⌈/⌉ 3 = 1 ∧ 2 ⌈/⌉ 3 = 1 := by
  decide

/-! ## The frozen tetrahedron-count constant -/

/-- Signed tetrahedron changes of the four vertical schemas in their frozen
order: `1->4`, `4->1`, `2->3`, `3->2`. -/
def tetrahedralSchemaSignedChanges : List Int :=
  [3, -3, 1, -1]

/-- Every vertical schema changes tetrahedron count by at most three.  The
executable certificate additionally binds these four rows to the exact schema
identifiers and records zero change for structural reindexing. -/
theorem tetrahedralSchemaChangeBound :
    ∀ change ∈ tetrahedralSchemaSignedChanges, change.natAbs ≤ 3 := by
  decide

end EnvLean.GeometricPathComplexity

#print axioms EnvLean.GeometricPathComplexity.noTotalFiniteUpperBounds
#print axioms EnvLean.GeometricPathComplexity.boundedChange_path_variation_le
#print axioms EnvLean.GeometricPathComplexity.lipschitz_path_length_lower_bound
#print axioms EnvLean.GeometricPathComplexity.tetrahedron_path_length_lower_bound_formula
#print axioms EnvLean.GeometricPathComplexity.tetrahedron_ceiling_remainder_regression
#print axioms EnvLean.GeometricPathComplexity.tetrahedralSchemaChangeBound
