import Mathlib.Data.Matrix.Basic
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 1773: controlled decomposition and response formal spine

This file formalizes stable algebraic identities used in Works 1737--1772.
It does not formalize Bing's theorem, Edwards' theorem, the analytic matrix
functional calculus, global grammar completeness, or any heuristic search.
-/

namespace EnvLean.ControlledDecompositionResponse

section ControlledShrink

noncomputable def coreSlope (delta a : ℝ) : ℝ := delta / a

noncomputable def collarSlope (delta a b : ℝ) : ℝ := (b - delta) / (b - a)

theorem coreSlope_pos {delta a : ℝ}
    (deltaPositive : 0 < delta) (deltaBelowCore : delta < a) :
    0 < coreSlope delta a := by
  exact div_pos deltaPositive (lt_trans deltaPositive deltaBelowCore)

theorem coreSlope_lt_one {delta a : ℝ}
    (deltaPositive : 0 < delta) (deltaBelowCore : delta < a) :
    coreSlope delta a < 1 := by
  rw [coreSlope, div_lt_one (lt_trans deltaPositive deltaBelowCore)]
  exact deltaBelowCore

theorem collarSlope_pos {delta a b : ℝ}
    (deltaBelowCore : delta < a)
    (coreBelowCollar : a < b) :
    0 < collarSlope delta a b := by
  exact div_pos (by linarith) (by linarith)

theorem collarSlope_gt_one {delta a b : ℝ}
    (deltaBelowCore : delta < a)
    (coreBelowCollar : a < b) :
    1 < collarSlope delta a b := by
  have denominatorPositive : 0 < b - a := by linarith
  have differenceIdentity :
      collarSlope delta a b - 1 = (a - delta) / (b - a) := by
    simp only [collarSlope]
    field_simp [ne_of_gt denominatorPositive]
    ring
  have differencePositive : 0 < collarSlope delta a b - 1 := by
    rw [differenceIdentity]
    exact div_pos (by linarith) denominatorPositive
  linarith

theorem collarCore_compensation {delta a b : ℝ}
    (coreNonzero : a ≠ 0) (collarWidthNonzero : b - a ≠ 0) :
    2 * (b - a) * (collarSlope delta a b - 1) +
      2 * a * (coreSlope delta a - 1) = 0 := by
  simp only [collarSlope, coreSlope]
  field_simp [coreNonzero, collarWidthNonzero]
  ring

theorem endpointFixed_nonexpanding_rigidity_control :
    ¬ (1 : ℝ) < 1 := by
  norm_num

end ControlledShrink

section Reconstruction

variable {R : Type*} [CommRing R]
variable {n : Type*} [DecidableEq n]

def hermitianComplement (p : R) (P : Matrix n n R) : Matrix n n R :=
  p • (1 : Matrix n n R) - P

theorem hermitianComplement_reconstructs (p : R) (P : Matrix n n R) :
    P + hermitianComplement p P = p • (1 : Matrix n n R) := by
  simp [hermitianComplement]

theorem sumDifference_reconstructs (S D : ℚ) :
    (S + D) / 2 + (S - D) / 2 = S ∧
      (S + D) / 2 - (S - D) / 2 = D := by
  constructor <;> ring

theorem noFixedStateDependentShift :
    ¬ ∃ c : ℝ, ∀ p : ℝ, c = p := by
  rintro ⟨c, fixed⟩
  have zeroCase := fixed 0
  have oneCase := fixed 1
  linarith

end Reconstruction

section ResponseJet

variable {K : Type*} [Field K]

def projectorJet (gap thetaDifference commutator : K) : K :=
  -(thetaDifference * commutator) / gap ^ 2

theorem projectorJet_gapIdentity
    (gap thetaDifference commutator : K) (gapNonzero : gap ≠ 0) :
    gap ^ 2 * projectorJet gap thetaDifference commutator =
      -(thetaDifference * commutator) := by
  have squareNonzero : gap ^ 2 ≠ 0 := pow_ne_zero 2 gapNonzero
  simp only [projectorJet]
  field_simp [squareNonzero]

theorem collision_doesNotDetermineProjectorJet :
    ∃ left right : ℤ, left ≠ right ∧
      (0 : ℤ) ^ 2 * left = (0 : ℤ) ^ 2 * right := by
  exact ⟨0, 1, by norm_num, by norm_num⟩

end ResponseJet

section MassAggregation

theorem massTerms_nonpositive (values : List ℝ)
    (nonpositive : ∀ value ∈ values, value ≤ 0) :
    values.sum ≤ 0 := by
  induction values with
  | nil => simp
  | cons head tail inductionHypothesis =>
      simp only [List.sum_cons]
      have headNonpositive : head ≤ 0 := nonpositive head (by simp)
      have tailNonpositive : tail.sum ≤ 0 := inductionHypothesis (by
        intro value membership
        exact nonpositive value (by simp [membership]))
      linarith

theorem oneLiveMassTerm_strict {live residual : ℝ}
    (liveNegative : live < 0) (residualNonpositive : residual ≤ 0) :
    live + residual < 0 := by
  linarith

end MassAggregation

section SpectralResidue

open Matrix

abbrev Mat2 (R : Type*) := Matrix (Fin 2) (Fin 2) R

def trace2 {R : Type*} [Add R] (A : Mat2 R) : R := A 0 0 + A 1 1

def det2 {R : Type*} [CommRing R] (A : Mat2 R) : R :=
  A 0 0 * A 1 1 - A 0 1 * A 1 0

def phasePlus : Mat2 ℤ := !![1, 1; 1, 1]

def phaseMinus : Mat2 ℤ := !![1, -1; -1, 1]

theorem phaseResidues_sameCharacteristicData :
    trace2 phasePlus = trace2 phaseMinus ∧
      det2 phasePlus = det2 phaseMinus := by
  norm_num [trace2, det2, phasePlus, phaseMinus]

theorem phaseResidues_distinct : phasePlus ≠ phaseMinus := by
  intro equality
  have entryEquality := congrFun (congrFun equality (0 : Fin 2)) (1 : Fin 2)
  norm_num [phasePlus, phaseMinus] at entryEquality

end SpectralResidue

section ProofGeometry

inductive ShrinkOrder where
  | leftThenRight
  | rightThenLeft
  deriving DecidableEq

def evaluateShrinkOrder (_order : ShrinkOrder) (point : ℚ × ℚ) : ℚ × ℚ :=
  (point.1 / 2, point.2 / 3)

theorem disjointOrders_evaluateEqually (point : ℚ × ℚ) :
    evaluateShrinkOrder .leftThenRight point =
      evaluateShrinkOrder .rightThenLeft point := by
  rfl

theorem disjointOrders_remainDistinct :
    ShrinkOrder.leftThenRight ≠ ShrinkOrder.rightThenLeft := by
  decide

theorem filledSquare_retainsBoundaryHistory (point : ℚ × ℚ) :
    evaluateShrinkOrder .leftThenRight point =
        evaluateShrinkOrder .rightThenLeft point ∧
      ShrinkOrder.leftThenRight ≠ ShrinkOrder.rightThenLeft := by
  exact ⟨disjointOrders_evaluateEqually point, disjointOrders_remainDistinct⟩

inductive RuleAuthority where
  | nativeProof
  | sourcedTransport
  | obstruction
  | residual
  | heuristicCandidate
  deriving DecidableEq

def promotable : RuleAuthority → Bool
  | .nativeProof | .sourcedTransport | .obstruction | .residual => true
  | .heuristicCandidate => false

theorem heuristicCandidate_notPromotable :
    promotable .heuristicCandidate = false := by
  rfl

end ProofGeometry

end EnvLean.ControlledDecompositionResponse
