import Mathlib

set_option linter.style.header false

/-! # Split maps and nonunital corner projections for Theory224 -/

namespace EnvLean.PlanarCorner224

variable {R V W : Type*} [CommRing R]
  [AddCommGroup V] [Module R V] [AddCommGroup W] [Module R W]

structure SplitLinearPair where
  inclusion : V →ₗ[R] W
  retraction : W →ₗ[R] V
  split : retraction.comp inclusion = LinearMap.id

def corner (pair : SplitLinearPair (R := R) (V := V) (W := W)) : W →ₗ[R] W :=
  pair.inclusion.comp pair.retraction

theorem inclusion_injective (pair : SplitLinearPair (R := R) (V := V) (W := W)) :
    Function.Injective pair.inclusion := by
  intro x y h
  have hx : pair.retraction (pair.inclusion x) = x := by
    have hsplit := LinearMap.congr_fun pair.split x
    simpa [LinearMap.comp_apply] using hsplit
  have hy : pair.retraction (pair.inclusion y) = y := by
    have hsplit := LinearMap.congr_fun pair.split y
    simpa [LinearMap.comp_apply] using hsplit
  calc
    x = pair.retraction (pair.inclusion x) := hx.symm
    _ = pair.retraction (pair.inclusion y) := congrArg pair.retraction h
    _ = y := hy

theorem retraction_surjective (pair : SplitLinearPair (R := R) (V := V) (W := W)) :
    Function.Surjective pair.retraction := by
  intro v
  refine ⟨pair.inclusion v, ?_⟩
  have h := LinearMap.congr_fun pair.split v
  simpa using h

theorem corner_idempotent (pair : SplitLinearPair (R := R) (V := V) (W := W)) :
    (corner pair).comp (corner pair) = corner pair := by
  ext w
  have h := LinearMap.congr_fun pair.split (pair.retraction w)
  simpa [corner, LinearMap.comp_apply] using congrArg pair.inclusion h

theorem corner_fixes_range (pair : SplitLinearPair (R := R) (V := V) (W := W)) (v : V) :
    corner pair (pair.inclusion v) = pair.inclusion v := by
  have h := LinearMap.congr_fun pair.split v
  simpa [corner, LinearMap.comp_apply] using congrArg pair.inclusion h

structure ReceiverReadiness where
  boundedRelations : Bool
  positiveFiniteGram : Bool
  compatibleAllDegreeTrace : Bool
  closedLaplacian : Bool
  determinantClass : Bool

def theory224FiniteReceiver : ReceiverReadiness := ⟨true, true, false, false, false⟩

def analyticReady (r : ReceiverReadiness) : Bool :=
  r.boundedRelations && r.positiveFiniteGram && r.compatibleAllDegreeTrace &&
    r.closedLaplacian && r.determinantClass

theorem finite_corner_is_not_analytic_completion :
    analyticReady theory224FiniteReceiver = false := by decide

end EnvLean.PlanarCorner224

#print axioms EnvLean.PlanarCorner224.corner_idempotent
#print axioms EnvLean.PlanarCorner224.corner_fixes_range
#print axioms EnvLean.PlanarCorner224.finite_corner_is_not_analytic_completion
