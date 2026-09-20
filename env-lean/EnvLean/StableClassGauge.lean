import Mathlib

set_option linter.style.header false

/-!
# Stable-class detectors and comparison gauges

This is the reusable linear-algebra kernel behind the integral dual cocycles
and the Markov-gauge stopping object of Theory209.
-/

namespace EnvLean.StableClassGauge

universe u v w

/-- A normalized functional that annihilates every native boundary detects a
genuinely non-boundary class. -/
theorem detected_nonboundary {K : Type u} {Cell : Type v} {Chain : Type w}
    [Field K] [AddCommGroup Cell] [Module K Cell]
    [AddCommGroup Chain] [Module K Chain]
    (boundary : Cell →ₗ[K] Chain) (detector : Chain →ₗ[K] K) (residue : Chain)
    (annihilates : ∀ cell, detector (boundary cell) = 0)
    (normalized : detector residue = 1) :
    residue ∉ LinearMap.range boundary := by
  intro membership
  rcases membership with ⟨cell, rfl⟩
  have oneIsZero : (1 : K) = 0 := normalized.symm.trans (annihilates cell)
  exact one_ne_zero oneIsZero

/-- Adding a detector-valued correction does not change a map on registered
boundaries when the detector annihilates them. -/
theorem correction_vanishes_on_boundaries
    {K : Type u} {Cell : Type v} {Chain Target : Type w}
    [Field K] [AddCommGroup Cell] [Module K Cell]
    [AddCommGroup Chain] [Module K Chain]
    [AddCommGroup Target] [Module K Target]
    (boundary : Cell →ₗ[K] Chain) (map : Chain →ₗ[K] Target)
    (detector : Chain →ₗ[K] K) (base : Target)
    (annihilates : ∀ cell, detector (boundary cell) = 0) (cell : Cell) :
    map (boundary cell) + detector (boundary cell) • base = map (boundary cell) := by
  rw [annihilates]
  simp

/-- A normalized detector changes the residue image by exactly the selected
target base class. -/
theorem correction_on_residue
    {K : Type u} {Chain Target : Type w}
    [Field K] [AddCommGroup Chain] [Module K Chain]
    [AddCommGroup Target] [Module K Target]
    (map : Chain →ₗ[K] Target) (detector : Chain →ₗ[K] K)
    (residue : Chain) (base : Target) (normalized : detector residue = 1) :
    map residue + detector residue • base = map residue + base := by
  rw [normalized]
  simp

/-- Authority of a numerical homology profile is explicit data. -/
inductive RankAuthority where
  | exactRational
  | modularProbe
  | sourceAuthorized
  | conjecturalPattern
  deriving DecidableEq, Repr

theorem exact_ne_modular : RankAuthority.exactRational ≠ .modularProbe := by decide

theorem modular_ne_conjectural : RankAuthority.modularProbe ≠ .conjecturalPattern := by decide

/-- The remaining comparison horn keeps generation and nonvanishing separate. -/
structure StableComparisonContract where
  transportExistence : Prop
  nativeAuthority : Prop
  strictChoiceCoherence : Prop
  quotientGeneration : Prop
  stableNonvanishing : Prop

def StableComparisonContract.complete (contract : StableComparisonContract) : Prop :=
  contract.transportExistence ∧ contract.nativeAuthority ∧
    contract.strictChoiceCoherence ∧ contract.quotientGeneration ∧
    contract.stableNonvanishing

theorem complete_has_generation (contract : StableComparisonContract)
    (complete : contract.complete) : contract.quotientGeneration :=
  complete.2.2.2.1

theorem complete_has_nonvanishing (contract : StableComparisonContract)
    (complete : contract.complete) : contract.stableNonvanishing :=
  complete.2.2.2.2

end EnvLean.StableClassGauge

#print axioms EnvLean.StableClassGauge.detected_nonboundary
#print axioms EnvLean.StableClassGauge.correction_vanishes_on_boundaries
#print axioms EnvLean.StableClassGauge.correction_on_residue
