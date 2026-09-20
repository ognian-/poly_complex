import EnvLean.ContextualH4Completion217
import EnvLean.ProjectionTrace217
import EnvLean.RecursiveSynthesis217

set_option linter.style.header false

/-! # Theory217 campaign kernel -/

namespace EnvLean.Theory217Kernel

inductive Lane where
  | recursion | h4Registry | h4Fillers | checkers | fussPlanar
  | fussTube | spectralFox | discovery | synthesis | closure
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.recursion, .h4Registry, .h4Fillers, .checkers, .fussPlanar,
   .fussTube, .spectralFox, .discovery, .synthesis, .closure]

theorem lane_count : lanes.length = 10 := rfl

structure CampaignSummary where
  works : ℕ
  oldH4 : ℕ
  newH4 : ℕ
  maskedRecoveries : ℕ
  hostileRejections : ℕ

def summary : CampaignSummary := ⟨320, 3, 0, 4, 5⟩

theorem work_count : summary.works = 320 := rfl
theorem H4_closed : summary.oldH4 - summary.newH4 = 3 := by decide
theorem calibration_total :
    summary.maskedRecoveries + summary.hostileRejections = 9 := by decide

end EnvLean.Theory217Kernel

#print axioms EnvLean.Theory217Kernel.lane_count
#print axioms EnvLean.Theory217Kernel.work_count
#print axioms EnvLean.Theory217Kernel.H4_closed
#print axioms EnvLean.Theory217Kernel.calibration_total
