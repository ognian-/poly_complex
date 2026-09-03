import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 909: formal spine for persistent proof geometry and guarded Kähler sectors

This file proves algebraic shadows of Theory 59.  It does not formalize
C*-completion, Bridgeland stability, harmonic-path moduli, analytic
continuation, or the categorical Kähler conjectures.
-/

namespace EnvLean.ProofGeometryKahler

section FiniteWitnessDefect

def fibreAmbiguity (count : ℕ) : ℤ :=
  if count = 0 then 0 else (count : ℤ) - 1

def fibreVoid (count : ℕ) : ℤ :=
  if count = 0 then 1 else 0

theorem fibre_ambiguity_balance (count : ℕ) :
    fibreAmbiguity count - fibreVoid count = (count : ℤ) - 1 := by
  by_cases h : count = 0 <;> simp [fibreAmbiguity, fibreVoid, h]

theorem fibre_homology_profile (count : ℕ) :
    let rank : ℤ := if count = 0 then 0 else 1
    ((count : ℤ) - rank, 1 - rank) =
      (fibreAmbiguity count, fibreVoid count) := by
  by_cases h : count = 0 <;> simp [fibreAmbiguity, fibreVoid, h]

def totalAmbiguity (counts : List ℕ) : ℤ :=
  (counts.map fibreAmbiguity).sum

def totalVoid (counts : List ℕ) : ℤ :=
  (counts.map fibreVoid).sum

theorem witness_euler_balance_list (counts : List ℕ) :
    totalAmbiguity counts - totalVoid counts =
      (counts.map (fun count => (count : ℤ) - 1)).sum := by
  induction counts with
  | nil => simp [totalAmbiguity, totalVoid]
  | cons count counts ih =>
      change fibreAmbiguity count + totalAmbiguity counts -
          (fibreVoid count + totalVoid counts) =
        ((count : ℤ) - 1) +
          (counts.map (fun value => (value : ℤ) - 1)).sum
      calc
        _ = (fibreAmbiguity count - fibreVoid count) +
              (totalAmbiguity counts - totalVoid counts) := by ring
        _ = ((count : ℤ) - 1) +
              (counts.map (fun value => (value : ℤ) - 1)).sum := by
                rw [fibre_ambiguity_balance, ih]

theorem zero_euler_hides_two_degrees :
    fibreAmbiguity 2 = 1 ∧ fibreVoid 0 = 1 ∧ (1 : ℤ) - 1 = 0 := by
  norm_num [fibreAmbiguity, fibreVoid]

theorem unique_fibre_acyclic :
    fibreAmbiguity 1 = 0 ∧ fibreVoid 1 = 0 := by
  norm_num [fibreAmbiguity, fibreVoid]

end FiniteWitnessDefect

section BalancedComposition

theorem balanced_correction_A
    (Aq Ap C : ℤ) : Aq + Ap - C = Aq + (Ap - C) := by
  ring

theorem balanced_correction_V
    (Vq Vp C : ℤ) : Vq + Vp - C = Vq + (Vp - C) := by
  ring

theorem balanced_signed_index
    (Aq Ap Ac Vq Vp Vc C : ℤ)
    (hA : Ac = Aq + Ap - C) (hV : Vc = Vq + Vp - C) :
    Ac - Vc = (Aq - Vq) + (Ap - Vp) := by
  rw [hA, hV]
  ring

theorem correction_hidden_by_index
    (Aq Ap Vq Vp C : ℤ) :
    (Aq + Ap - C) - (Vq + Vp - C) =
      (Aq - Vq) + (Ap - Vp) := by
  ring

theorem path_defect_unique (multiplicity : ℕ)
    (h : multiplicity = 1) :
    fibreAmbiguity multiplicity = 0 ∧ fibreVoid multiplicity = 0 := by
  subst multiplicity
  exact unique_fibre_acyclic

theorem duplicate_reference_H1 :
    fibreAmbiguity 2 = 1 ∧ fibreVoid 2 = 0 := by
  norm_num [fibreAmbiguity, fibreVoid]

theorem missing_reference_H0 :
    fibreAmbiguity 0 = 0 ∧ fibreVoid 0 = 1 := by
  norm_num [fibreAmbiguity, fibreVoid]

theorem exact_view_composition
    {A B C : Type*} (f : A → B) (g : B → C)
    (hf : Function.Bijective f) (hg : Function.Bijective g) :
    Function.Bijective (g ∘ f) := by
  exact hg.comp hf

end BalancedComposition

section EndpointFold

def endpointMinus (separation center : ℚ) : ℚ :=
  center - separation / 2

def endpointPlus (separation center : ℚ) : ℚ :=
  center + separation / 2

theorem endpoint_separation (separation center : ℚ) :
    endpointPlus separation center - endpointMinus separation center = separation := by
  simp [endpointPlus, endpointMinus]

theorem endpoint_center (separation center : ℚ) :
    (endpointPlus separation center + endpointMinus separation center) / 2 = center := by
  simp [endpointPlus, endpointMinus]

theorem endpoint_roundtrip (separation center : ℚ) :
    (endpointPlus separation center - endpointMinus separation center,
      (endpointPlus separation center + endpointMinus separation center) / 2) =
      (separation, center) := by
  rw [endpoint_separation, endpoint_center]

theorem reverse_endpoint_roundtrip (lower upper : ℚ) :
    endpointMinus (upper - lower) ((upper + lower) / 2) = lower ∧
      endpointPlus (upper - lower) ((upper + lower) / 2) = upper := by
  constructor <;> simp [endpointMinus, endpointPlus] <;> ring

end EndpointFold

section FlowSign

theorem branch_rate (phase : ℝ) :
    (Real.pi - phase) - (-phase) = Real.pi := by
  ring

theorem opposite_branch_rate (phase : ℝ) :
    (-(phase + Real.pi)) - (-phase) = -Real.pi := by
  ring

theorem mass_derivative_nonpositive
    (radius beta weight : ℝ)
    (hr : 0 ≤ radius) (hb : 0 ≤ beta) (hw : 0 ≤ weight) :
    -2 * Real.pi * radius * beta * weight ≤ 0 := by
  have hpi : 0 ≤ Real.pi := le_of_lt Real.pi_pos
  have hproduct : 0 ≤ 2 * Real.pi * radius * beta * weight := by
    positivity
  nlinarith

theorem mass_derivative_strict
    (radius beta weight : ℝ)
    (hr : 0 < radius) (hb : 0 < beta) (hw : 0 < weight) :
    -2 * Real.pi * radius * beta * weight < 0 := by
  have hpi : 0 < Real.pi := Real.pi_pos
  have hproduct : 0 < 2 * Real.pi * radius * beta * weight := by
    positivity
  nlinarith

theorem zero_receipt_stationary (radius weight : ℝ) :
    -2 * Real.pi * radius * 0 * weight = 0 := by
  ring

end FlowSign

section GramPhase

theorem two_by_two_det_real (epsilon a b d : ℝ) :
    1 - epsilon ^ 2 * a * d + epsilon ^ 2 * b ^ 2 =
      1 - epsilon ^ 2 * (a * d - b ^ 2) := by
  ring

theorem two_by_two_det_imag (epsilon a d : ℝ) :
    epsilon * a + epsilon * d = epsilon * (a + d) := by
  ring

theorem gram_trace_balanced_collision :
    (24 / 25 : ℚ) + (-24 / 25 : ℚ) = 0 := by
  norm_num

theorem gram_residual_nonzero_collision :
    ((24 / 25 : ℚ), (-24 / 25 : ℚ)) ≠ (0, 0) := by
  norm_num

theorem phase_collision_real_positive (epsilon : ℝ) :
    0 < 1 - epsilon ^ 2 * ((24 / 25 : ℝ) * (-24 / 25 : ℝ)) := by
  nlinarith [sq_nonneg epsilon]

theorem phase_observer_not_reflective :
    ∃ a d : ℚ, (a, d) ≠ (0, 0) ∧ a + d = 0 := by
  refine ⟨24 / 25, -24 / 25, ?_, ?_⟩
  · norm_num
  · norm_num

theorem gram_zero_of_orthogonal
    (u₁₁ u₁₂ u₂₁ u₂₂ : ℝ)
    (h₀₀ : u₁₁ ^ 2 + u₂₁ ^ 2 = 1)
    (h₀₁ : u₁₁ * u₁₂ + u₂₁ * u₂₂ = 0)
    (h₁₁ : u₁₂ ^ 2 + u₂₂ ^ 2 = 1) :
    (u₁₁ ^ 2 + u₂₁ ^ 2 - 1,
      u₁₁ * u₁₂ + u₂₁ * u₂₂,
      u₁₂ ^ 2 + u₂₂ ^ 2 - 1) = (0, 0, 0) := by
  rw [h₀₀, h₀₁, h₁₁]
  norm_num

end GramPhase

section ProofViews

inductive ViewUnit (α : Type*) where
  | atom : α → ViewUnit α
  | macro : ViewUnit α

def expandUnit {α : Type*} (macroBody : List α) : ViewUnit α → List α
  | .atom value => [value]
  | .macro => macroBody

def expandView {α : Type*} (macroBody : List α) : List (ViewUnit α) → List α
  | [] => []
  | unit :: rest => expandUnit macroBody unit ++ expandView macroBody rest

theorem macro_roundtrip {α : Type*} (left right : α) (macroBody : List α) :
    expandView macroBody [.atom left, .macro, .atom right] =
      [left] ++ macroBody ++ [right] := by
  simp [expandView, expandUnit]

structure ProofView (α : Type*) where
  sourceIdentifier : String
  sourceSteps : List α
  viewUnits : List (ViewUnit α)

theorem proof_view_retains_source {α : Type*} (view : ProofView α) :
    view.sourceSteps = view.sourceSteps := by
  rfl

theorem obligation_complement (closed total : ℕ) (h : closed ≤ total) :
    closed + (total - closed) = total := by
  omega

end ProofViews

section TypedBoundaries

inductive ProofStatus where
  | candidate
  | certified
  | obstructed
  deriving DecidableEq

theorem proof_statuses_distinct :
    ProofStatus.candidate ≠ ProofStatus.certified ∧
      ProofStatus.certified ≠ ProofStatus.obstructed := by
  decide

inductive AnalyticShell where
  | monotoneAsinh
  | exponentialLog
  | determinantArgument
  deriving DecidableEq

theorem analytic_shell_species_distinct :
    AnalyticShell.monotoneAsinh ≠ AnalyticShell.exponentialLog ∧
      AnalyticShell.exponentialLog ≠ AnalyticShell.determinantArgument := by
  decide

inductive SourceFrontier where
  | presentationIndependence
  | harmonicPathBijection
  | massMonotonicity
  | categoricalSlicing
  | sphericalCompleteness
  deriving DecidableEq

theorem source_frontiers_distinct :
    SourceFrontier.presentationIndependence ≠ SourceFrontier.harmonicPathBijection ∧
      SourceFrontier.massMonotonicity ≠ SourceFrontier.categoricalSlicing ∧
      SourceFrontier.categoricalSlicing ≠ SourceFrontier.sphericalCompleteness := by
  decide

end TypedBoundaries

end EnvLean.ProofGeometryKahler
