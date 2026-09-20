import Mathlib

set_option linter.style.header false

/-! # Planar trace, tube, and spectral bookkeeping -/

namespace EnvLean.PlanarTraceSpectral

structure SpectralEdge where
  zeroAtom : ℚ
  MellinThreshold : ℚ
  novikovShubin : ℚ

def circle : SpectralEdge := ⟨0, 1 / 2, 1⟩
def halfLine : SpectralEdge := ⟨0, 3 / 2, 3⟩

theorem same_zero_atom : circle.zeroAtom = halfLine.zeroAtom := rfl
theorem different_Mellin_threshold : circle.MellinThreshold ≠ halfLine.MellinThreshold := by
  norm_num [circle, halfLine]
theorem different_novikovShubin : circle.novikovShubin ≠ halfLine.novikovShubin := by
  norm_num [circle, halfLine]

structure TLTraceProfile where
  carrierDimension : ℕ
  functionalRank : ℕ
  kernelDimension : ℕ
  witnessTrace : ℚ
  witnessEnergy : ℚ

def tl3 : TLTraceProfile := ⟨5, 1, 4, 0, 3 / 2⟩

theorem tl3_rank_nullity : tl3.functionalRank + tl3.kernelDimension = tl3.carrierDimension := by
  decide
theorem tl3_witness_trace_zero : tl3.witnessTrace = 0 := rfl
theorem tl3_witness_energy_positive : 0 < tl3.witnessEnergy := by
  norm_num [tl3]

structure AtomicMeasure where
  zeroMass : ℚ
  positiveLocation : ℚ
  positiveMass : ℚ

def tlDifference : AtomicMeasure := ⟨1 / 2, 3, 1 / 2⟩
def pointedTube : AtomicMeasure := ⟨1 / 2, 4, 1 / 2⟩

theorem same_zero_different_positive :
    tlDifference.zeroMass = pointedTube.zeroMass ∧
      tlDifference.positiveLocation ≠ pointedTube.positiveLocation := by
  norm_num [tlDifference, pointedTube]

theorem periodic_comp_minus_plus {A : Type*} [Ring A] (rotation : A)
    (rotation_sq : rotation * rotation = 1) :
    (1 - rotation) * (1 + rotation) = 0 := by
  calc
    (1 - rotation) * (1 + rotation) = 1 - rotation * rotation := by noncomm_ring
    _ = 0 := by simp [rotation_sq]

theorem periodic_comp_plus_minus {A : Type*} [Ring A] (rotation : A)
    (rotation_sq : rotation * rotation = 1) :
    (1 + rotation) * (1 - rotation) = 0 := by
  calc
    (1 + rotation) * (1 - rotation) = 1 - rotation * rotation := by noncomm_ring
    _ = 0 := by simp [rotation_sq]

inductive TraceCarrier where
  | principalGraphRoot
  | tubeCanonical
  | MarkovClosure
  deriving DecidableEq, Repr

theorem graph_ne_tube : TraceCarrier.principalGraphRoot ≠ .tubeCanonical := by decide
theorem Markov_ne_tube : TraceCarrier.MarkovClosure ≠ .tubeCanonical := by decide

end EnvLean.PlanarTraceSpectral

#print axioms EnvLean.PlanarTraceSpectral.same_zero_atom
#print axioms EnvLean.PlanarTraceSpectral.different_Mellin_threshold
#print axioms EnvLean.PlanarTraceSpectral.different_novikovShubin
#print axioms EnvLean.PlanarTraceSpectral.tl3_rank_nullity
#print axioms EnvLean.PlanarTraceSpectral.tl3_witness_energy_positive
#print axioms EnvLean.PlanarTraceSpectral.same_zero_different_positive
#print axioms EnvLean.PlanarTraceSpectral.periodic_comp_minus_plus
#print axioms EnvLean.PlanarTraceSpectral.periodic_comp_plus_minus
#print axioms EnvLean.PlanarTraceSpectral.graph_ne_tube
#print axioms EnvLean.PlanarTraceSpectral.Markov_ne_tube
