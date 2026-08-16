import EnvLean.GeometricKernelReduction

set_option linter.style.header false

/-!
# Work 88: the frozen aggregate path obstruction

This file formalizes the path-induction core of the selected Work-88 branch.
An adapter supplies actual certified `GBall` inhabitants and their literal raw
semantic boundaries.  The aggregate relation then allows arbitrary
fixed-boundary vertical carrier steps and a deliberately broader structural
step carrying only profile equality.  The constant-incidence profile is preserved by every finite
path, so an adapter whose distinguished endpoints are the exact `K0` and
`G(empty)` boundaries cannot connect them.

The existence of an adapter for the executable certified Python inhabitants
is intentionally not postulated here.  Nor does this file state an all-finite-
locality diagonal theorem or an all-degree formal section theorem.
-/

namespace EnvLean.GeometricKernel

universe u

open EnvLean.ArithmeticMacroball
open EnvLean.GeometricKernelReduction

/-! ## Boundary-faithful certified-object adapter -/

/-- The exact data needed to interpret the formal aggregate relation on an
external certified `GBall` type.  Python Work 87 supplies executable
inhabitants; Lean keeps this bridge as an explicit hypothesis. -/
structure FrozenAggregateAdapter (GBall : Type u) where
  boundary : GBall → RawSemanticBoundary
  k0 : GBall
  gEmpty : GBall
  k0Boundary : boundary k0 = allZeroTetraBoundary
  gEmptyBoundary : boundary gEmpty = canonicalZeroBoundary

/-! ## The frozen aggregate path relation -/

/-- An over-approximation of one exact frozen aggregate step.  The vertical
case may change arbitrary carrier data but fixes the semantic boundary
literally.  The structural case deliberately asks only for the invariant
profile equality.  This admits, in particular, the face-list permutations and
positive cyclic-start changes introduced by Python boundary canonicalization;
it does not claim a raw-boundary projection of the executable Egeom witness. -/
inductive FrozenAggregateStep {GBall : Type u}
    (adapter : FrozenAggregateAdapter GBall) : GBall → GBall → Prop where
  | vertical (source target : GBall)
      (literalBoundary : adapter.boundary source = adapter.boundary target) :
      FrozenAggregateStep adapter source target
  | structural (source target : GBall)
      (profileEquality :
        constantIncidenceProfile (adapter.boundary source) =
          constantIncidenceProfile (adapter.boundary target)) :
      FrozenAggregateStep adapter source target

abbrev FrozenAggregatePath {GBall : Type u}
    (adapter : FrozenAggregateAdapter GBall) :=
  Relation.ReflTransGen (FrozenAggregateStep adapter)

theorem frozenAggregateStep_profile {GBall : Type u}
    (adapter : FrozenAggregateAdapter GBall)
    {source target : GBall}
    (step : FrozenAggregateStep adapter source target) :
    constantIncidenceProfile (adapter.boundary source) =
      constantIncidenceProfile (adapter.boundary target) := by
  cases step with
  | vertical literalBoundary =>
      rw [literalBoundary]
  | structural profileEquality =>
      exact profileEquality

/-! A regression for the representation seam: this boundary is the all-zero
tetrahedron with a nontrivial face-list permutation and a positive cyclic
change of every chosen face start. -/

def reorderedRotatedAllZeroBoundary : RawSemanticBoundary :=
  { faces :=
      [ { faceName := 3
          vertices := [allZeroVertex 2, allZeroVertex 1, allZeroVertex 0]
          orientation := .forward },
        { faceName := 1
          vertices := [allZeroVertex 3, allZeroVertex 2, allZeroVertex 0]
          orientation := .forward },
        { faceName := 0
          vertices := [allZeroVertex 2, allZeroVertex 3, allZeroVertex 1]
          orientation := .forward },
        { faceName := 2
          vertices := [allZeroVertex 1, allZeroVertex 3, allZeroVertex 0]
          orientation := .forward } ] }

@[simp] theorem reorderedRotatedAllZeroBoundary_profile :
    constantIncidenceProfile reorderedRotatedAllZeroBoundary =
      constantIncidenceProfile allZeroTetraBoundary := by
  rfl

inductive ReorderRegressionBall where
  | k0
  | gEmpty
  | reordered

def reorderRegressionAdapter :
    FrozenAggregateAdapter ReorderRegressionBall where
  boundary
    | .k0 => allZeroTetraBoundary
    | .gEmpty => canonicalZeroBoundary
    | .reordered => reorderedRotatedAllZeroBoundary
  k0 := .k0
  gEmpty := .gEmpty
  k0Boundary := rfl
  gEmptyBoundary := rfl

/-- Presentation reordering and cyclic-start change are admitted from the
invariant consequence alone; no literal face-list equality is required. -/
theorem reorderedRotated_structural_regression :
    FrozenAggregateStep reorderRegressionAdapter .k0 .reordered := by
  apply FrozenAggregateStep.structural
  exact reorderedRotatedAllZeroBoundary_profile.symm

/-- The profile theorem has no path-length or intermediate-size bound. -/
theorem frozenAggregatePath_profile {GBall : Type u}
    (adapter : FrozenAggregateAdapter GBall)
    {source target : GBall}
    (path : FrozenAggregatePath adapter source target) :
    constantIncidenceProfile (adapter.boundary source) =
      constantIncidenceProfile (adapter.boundary target) := by
  induction path with
  | refl => rfl
  | tail path step inductionHypothesis =>
      exact inductionHypothesis.trans
        (frozenAggregateStep_profile adapter step)

/-! ## Conditional certified endpoint obstruction -/

theorem no_frozenAggregatePath_K0_to_GEmpty {GBall : Type u}
    (adapter : FrozenAggregateAdapter GBall) :
    ¬ FrozenAggregatePath adapter adapter.k0 adapter.gEmpty := by
  intro path
  have profileEquality := frozenAggregatePath_profile adapter path
  rw [adapter.k0Boundary, adapter.gEmptyBoundary,
    allZeroTetraBoundary_profile_exact,
    canonicalZeroBoundary_profile_exact] at profileEquality
  cases profileEquality

theorem adapter_endpoints_equal_Phi {GBall : Type u}
    (adapter : FrozenAggregateAdapter GBall) :
    semanticPhi (adapter.boundary adapter.k0) =
      semanticPhi (adapter.boundary adapter.gEmpty) := by
  calc
    semanticPhi (adapter.boundary adapter.k0) = 0 := by
      rw [adapter.k0Boundary]
      exact semanticPhi_allZeroTetraBoundary
    _ = semanticPhi (adapter.boundary adapter.gEmpty) := by
      rw [adapter.gEmptyBoundary]
      exact zero_fibre_replay.2.2.2.symm

/-- Conditional formal branch theorem.  It proves failure of connectivity for
the one frozen aggregate relation after a boundary-faithful certified adapter
is supplied; it does not quantify over other finite presentations. -/
theorem frozenAggregate_counterexample {GBall : Type u}
    (adapter : FrozenAggregateAdapter GBall) :
    ∃ source target : GBall,
      semanticPhi (adapter.boundary source) =
        semanticPhi (adapter.boundary target) ∧
      ¬ FrozenAggregatePath adapter source target := by
  exact ⟨adapter.k0, adapter.gEmpty,
    adapter_endpoints_equal_Phi adapter,
    no_frozenAggregatePath_K0_to_GEmpty adapter⟩

/-! ## Machine branch and explicit nonpromotion -/

inductive GeometricKernelVerdict where
  | positive
  | negativeForMTotal
  | open
deriving DecidableEq, Repr

def selectedVerdict : GeometricKernelVerdict :=
  .negativeForMTotal

@[simp] theorem selectedVerdict_exact :
    selectedVerdict = .negativeForMTotal := by
  rfl

/-- No `b`-indexed diagonal theorem was supplied, so this flag remains
definitionally false. -/
def negativeForAllFiniteLocality : Bool := false

@[simp] theorem negativeForAllFiniteLocality_exact :
    negativeForAllFiniteLocality = false := by
  rfl

end EnvLean.GeometricKernel

#print axioms EnvLean.GeometricKernel.frozenAggregateStep_profile
#print axioms EnvLean.GeometricKernel.frozenAggregatePath_profile
#print axioms EnvLean.GeometricKernel.reorderedRotated_structural_regression
#print axioms EnvLean.GeometricKernel.no_frozenAggregatePath_K0_to_GEmpty
#print axioms EnvLean.GeometricKernel.adapter_endpoints_equal_Phi
#print axioms EnvLean.GeometricKernel.frozenAggregate_counterexample
#print axioms EnvLean.GeometricKernel.selectedVerdict_exact
#print axioms EnvLean.GeometricKernel.negativeForAllFiniteLocality_exact
