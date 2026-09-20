import Mathlib

set_option linter.style.header false

/-!
# Integral relative Green-layer generation

The computational clients produce a native boundary lattice, a primitive
residue, and an integral detector.  This file isolates the reusable theorem:
these data identify every relative class by one integer coefficient.
-/

namespace EnvLean.RelativeGreenHomology

universe u

variable {Cycle : Type u} [AddCommGroup Cycle] [Module ℤ Cycle]

/-- An integral rank-one relative generation certificate.  `decompose` is the
abstract output of the unit-pivot elimination; no field rank is substituted
for its integral content. -/
structure IntegralGenerator (Cycle : Type u) [AddCommGroup Cycle] [Module ℤ Cycle] where
  native : Submodule ℤ Cycle
  residue : Cycle
  detector : Cycle →ₗ[ℤ] ℤ
  native_zero : ∀ cycle ∈ native, detector cycle = 0
  normalized : detector residue = 1
  decompose : ∀ cycle, ∃ nativeCycle ∈ native, ∃ coefficient : ℤ,
    cycle = nativeCycle + coefficient • residue

/-- The normalized residue cannot already be a native boundary. -/
theorem residue_not_native (certificate : IntegralGenerator Cycle) :
    certificate.residue ∉ certificate.native := by
  intro membership
  have zeroValue := certificate.native_zero certificate.residue membership
  have oneIsZero : (1 : ℤ) = 0 := certificate.normalized.symm.trans zeroValue
  exact one_ne_zero oneIsZero

/-- The detector reads the integer coefficient in every certified
native-plus-residue decomposition. -/
theorem detector_reads_coefficient (certificate : IntegralGenerator Cycle)
    {cycle nativeCycle : Cycle} {coefficient : ℤ}
    (nativeMembership : nativeCycle ∈ certificate.native)
    (decomposition : cycle = nativeCycle + coefficient • certificate.residue) :
    certificate.detector cycle = coefficient := by
  rw [decomposition, map_add, map_zsmul, certificate.native_zero nativeCycle nativeMembership,
    certificate.normalized]
  simp

/-- Vanishing of the primitive detector is equivalent to native-boundary
membership once integral generation is known. -/
theorem mem_native_iff_detector_zero (certificate : IntegralGenerator Cycle)
    (cycle : Cycle) :
    cycle ∈ certificate.native ↔ certificate.detector cycle = 0 := by
  constructor
  · exact certificate.native_zero cycle
  · intro detectorZero
    obtain ⟨nativeCycle, nativeMembership, coefficient, decomposition⟩ :=
      certificate.decompose cycle
    have coefficientZero : coefficient = 0 := by
      rw [detector_reads_coefficient certificate nativeMembership decomposition] at detectorZero
      exact detectorZero
    rw [decomposition, coefficientZero, zero_smul, add_zero]
    exact nativeMembership

/-- Primitivity/saturation kernel: no nonzero integral multiple of the
normalized residue is native. -/
theorem residue_multiple_native_iff_zero (certificate : IntegralGenerator Cycle)
    (coefficient : ℤ) :
    coefficient • certificate.residue ∈ certificate.native ↔ coefficient = 0 := by
  rw [mem_native_iff_detector_zero]
  simp [certificate.normalized]

/-- Two decompositions have the same residue coefficient. -/
theorem coefficient_unique (certificate : IntegralGenerator Cycle)
    {cycle firstNative secondNative : Cycle} {first second : ℤ}
    (firstMembership : firstNative ∈ certificate.native)
    (secondMembership : secondNative ∈ certificate.native)
    (firstDecomposition : cycle = firstNative + first • certificate.residue)
    (secondDecomposition : cycle = secondNative + second • certificate.residue) :
    first = second := by
  have firstValue := detector_reads_coefficient certificate firstMembership firstDecomposition
  have secondValue := detector_reads_coefficient certificate secondMembership secondDecomposition
  exact firstValue.symm.trans secondValue

/-- The finite-dimensional rank arithmetic used by the rational shadow of the
relative computation. -/
theorem relative_rank_one
    {cyclesRank nativeRank quotientRank : ℕ}
    (rankSplit : nativeRank + quotientRank = cyclesRank)
    (oneMore : cyclesRank = nativeRank + 1) : quotientRank = 1 := by
  omega

end EnvLean.RelativeGreenHomology

#print axioms EnvLean.RelativeGreenHomology.residue_not_native
#print axioms EnvLean.RelativeGreenHomology.mem_native_iff_detector_zero
#print axioms EnvLean.RelativeGreenHomology.residue_multiple_native_iff_zero
#print axioms EnvLean.RelativeGreenHomology.coefficient_unique
