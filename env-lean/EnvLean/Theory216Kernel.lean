import EnvLean.TypedConstruction216
import EnvLean.ContextLensH4
import EnvLean.PlanarMellin216

set_option linter.style.header false

/-! # Theory216 synthesis kernel -/

namespace EnvLean.Theory216Kernel

inductive Lane where
  | language | grammar | synthesis | calibration | disconnected
  | automata | h4 | planar | mellin | closure
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.language, .grammar, .synthesis, .calibration, .disconnected,
   .automata, .h4, .planar, .mellin, .closure]

theorem lane_count : lanes.length = 10 := rfl

structure CampaignSummary where
  works : ℕ
  blindedRecoveries : ℕ
  hostileRejections : ℕ
  oldH4 : ℕ
  newH4 : ℕ

def summary : CampaignSummary := ⟨320, 6, 8, 7, 3⟩

theorem work_count : summary.works = 320 := rfl
theorem H4_gain : summary.oldH4 - summary.newH4 = 4 := by decide
theorem calibration_count : summary.blindedRecoveries + summary.hostileRejections = 14 := by decide

def learnedRuleAuthority : TypedConstruction216.Authority := .proposal

theorem learned_rule_not_native :
    learnedRuleAuthority ≠ .nativeExact := by decide

end EnvLean.Theory216Kernel

#print axioms EnvLean.Theory216Kernel.lane_count
#print axioms EnvLean.Theory216Kernel.work_count
#print axioms EnvLean.Theory216Kernel.H4_gain
#print axioms EnvLean.Theory216Kernel.calibration_count
#print axioms EnvLean.Theory216Kernel.learned_rule_not_native
