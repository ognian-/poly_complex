import Mathlib
import EnvLean.ThreeCellLift

set_option linter.style.header false

/-!
# Coherence obstruction and filler authority

A dual cocycle converts non-discovery into an exact nonmembership theorem.
The authority type separately records observer closure, free attachment,
base-native attachment, and attachment native only after an explicit extension.
-/

namespace EnvLean.CoherenceAuthority

universe uK uV

variable {K : Type uK} [Field K]
variable {V : Type uV} [AddCommGroup V] [Module K V]

/-- A functional vanishing on every generator vanishes on their span. -/
theorem functional_vanishes_on_span
    (functional : V →ₗ[K] K) (generators : Set V)
    (vanishes : ∀ generator ∈ generators, functional generator = 0) :
    Submodule.span K generators ≤ LinearMap.ker functional := by
  apply Submodule.span_le.mpr
  intro generator membership
  simpa [LinearMap.mem_ker] using vanishes generator membership

/-- A nonzero pairing with a dual cocycle proves that a closed candidate is
not in the admitted boundary span. -/
theorem not_mem_span_of_dual_obstruction
    (functional : V →ₗ[K] K) (generators : Set V) (sphere : V)
    (vanishes : ∀ generator ∈ generators, functional generator = 0)
    (detects : functional sphere ≠ 0) :
    sphere ∉ Submodule.span K generators := by
  intro membership
  have inKernel := functional_vanishes_on_span functional generators vanishes membership
  exact detects (by simpa [LinearMap.mem_ker] using inKernel)

/-- Four-coordinate arithmetic shadow of the exact Theory207 obstruction:
the first selected face alone pairs nontrivially with the sphere. -/
def obstructionFunctional : (Fin 4 → ℚ) →ₗ[ℚ] ℚ where
  toFun vector := -vector 0 + vector 1 + vector 2 - vector 3
  map_add' left right := by simp; ring
  map_smul' scalar vector := by simp; ring

def sphereShadow (index : Fin 4) : ℚ :=
  if index = 0 then -1 else 0

theorem obstruction_detects_sphere : obstructionFunctional sphereShadow = 1 := by
  have two_ne_zero : (2 : Fin 4) ≠ 0 := by decide
  have three_ne_zero : (3 : Fin 4) ≠ 0 := by decide
  simp [obstructionFunctional, sphereShadow, two_ne_zero, three_ne_zero]

inductive FillerAuthority where
  | observerClosed
  | freelyAdjoined
  | baseNative
  | extensionNative
  deriving DecidableEq, Repr

theorem observerClosed_ne_baseNative :
    FillerAuthority.observerClosed ≠ .baseNative := by decide

theorem freelyAdjoined_ne_baseNative :
    FillerAuthority.freelyAdjoined ≠ .baseNative := by decide

theorem extensionNative_ne_baseNative :
    FillerAuthority.extensionNative ≠ .baseNative := by decide

/-- Closure of a two-cycle does not manufacture a native three-cell. -/
theorem closed_does_not_force_native :
    ∃ (boundary₂ boundary₃ : ℚ →ₗ[ℚ] ℚ) (cycle : ℚ),
      boundary₂ cycle = 0 ∧ ¬ ∃ volume, boundary₃ volume = cycle :=
  ThreeCellLift.two_cycle_without_native_three_filler

end EnvLean.CoherenceAuthority

#print axioms EnvLean.CoherenceAuthority.not_mem_span_of_dual_obstruction
#print axioms EnvLean.CoherenceAuthority.obstruction_detects_sphere
#print axioms EnvLean.CoherenceAuthority.closed_does_not_force_native
