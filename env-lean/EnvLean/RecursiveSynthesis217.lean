import EnvLean.TypedConstruction216

set_option linter.style.header false

/-! # Recursive checker-feedback authority kernel -/

namespace EnvLean.RecursiveSynthesis217

inductive FeedbackStatus where
  | proposed | checkerRequested | validatedAdapter | refusedOpen | fixedPoint
  deriving DecidableEq, Repr

inductive MissingSort where
  | planarTangleAction | symmetricEnvelope
  deriving DecidableEq, Repr

def fussMissing : List MissingSort := [.planarTangleAction, .symmetricEnvelope]

theorem fuss_has_two_missing_sorts : fussMissing.length = 2 := rfl

def feedbackIterations : List FeedbackStatus :=
  [.checkerRequested, .validatedAdapter, .fixedPoint]

theorem fixed_point_in_three : feedbackIterations.length = 3 := rfl

def maskedRecoveries : ℕ := 4

theorem four_masked_recoveries : maskedRecoveries = 4 := rfl

def metaRuleAuthority : EnvLean.TypedConstruction216.Authority := .proposal

theorem meta_rule_not_native :
    metaRuleAuthority ≠ .nativeExact := by decide

theorem refused_ne_validated :
    FeedbackStatus.refusedOpen ≠ .validatedAdapter := by decide

end EnvLean.RecursiveSynthesis217

#print axioms EnvLean.RecursiveSynthesis217.fuss_has_two_missing_sorts
#print axioms EnvLean.RecursiveSynthesis217.fixed_point_in_three
#print axioms EnvLean.RecursiveSynthesis217.four_masked_recoveries
#print axioms EnvLean.RecursiveSynthesis217.meta_rule_not_native
#print axioms EnvLean.RecursiveSynthesis217.refused_ne_validated
