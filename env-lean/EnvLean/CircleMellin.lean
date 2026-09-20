import Mathlib

set_option linter.style.header false

/-! # Guarded circle Mellin and fractional-evolution packets -/

namespace EnvLean.CircleMellin

structure SpectralEdge where
  zeroAtomMass : ℚ
  criticalExponent : ℚ

def circleEdge : SpectralEdge := ⟨0, 1 / 2⟩

def SpectralEdge.momentAllowed (edge : SpectralEdge) (s : ℚ) : Prop :=
  s < edge.criticalExponent

theorem circle_zero_atom : circleEdge.zeroAtomMass = 0 := rfl
theorem circle_quarter_allowed : circleEdge.momentAllowed (1 / 4) := by
  norm_num [SpectralEdge.momentAllowed, circleEdge]
theorem circle_half_rejected : ¬ circleEdge.momentAllowed (1 / 2) := by
  norm_num [SpectralEdge.momentAllowed, circleEdge]

structure GammaRatioPacket where
  numeratorShift : ℚ
  denominatorShift : ℚ
  scalarBase : ℚ
  criticalExponent : ℚ

def circlePacket : GammaRatioPacket := ⟨1 / 2, 1, 4, 1 / 2⟩

theorem circlePacket_guard_matches_edge :
    circlePacket.criticalExponent = circleEdge.criticalExponent := rfl

inductive FractionalAuthority where
  | seriesIdentity
  | closedFormIdentity
  | numericalPilot
  | operatorFunctionalCalculus
  deriving DecidableEq, Repr

theorem numerical_ne_operator :
    FractionalAuthority.numericalPilot ≠ .operatorFunctionalCalculus := by decide

inductive EvolutionLaw where
  | exponentialSemigroup
  | fractionalResolventFamily
  | unknown
  deriving DecidableEq, Repr

def mittagHalfLaw : EvolutionLaw := .fractionalResolventFamily

theorem mittagHalf_not_exponential :
    mittagHalfLaw ≠ .exponentialSemigroup := by decide

end EnvLean.CircleMellin

#print axioms EnvLean.CircleMellin.circle_zero_atom
#print axioms EnvLean.CircleMellin.circle_quarter_allowed
#print axioms EnvLean.CircleMellin.circle_half_rejected
#print axioms EnvLean.CircleMellin.circlePacket_guard_matches_edge
#print axioms EnvLean.CircleMellin.numerical_ne_operator
#print axioms EnvLean.CircleMellin.mittagHalf_not_exponential
