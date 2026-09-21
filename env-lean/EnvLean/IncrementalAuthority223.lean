import Mathlib

set_option linter.style.header false

/-! # Incremental-resynthesis and authority firewalls for Theory223 -/

namespace EnvLean.IncrementalAuthority223

inductive RuleStatus where
  | strict | staged | proposal
  deriving DecidableEq, Repr

inductive Authority where
  | heuristic | proposal | conditional | exact | kernelChecked
  deriving DecidableEq, Repr

def automaticPromotion (_ : RuleStatus) : Option Authority := none

theorem no_meta_rule_automatically_promotes (status : RuleStatus) :
    automaticPromotion status = none := rfl

structure ResynthesisSummary where
  totalOutputs : ℕ
  markovAffected : ℕ
  mobiusAffected : ℕ
  contourAffected : ℕ

def summary : ResynthesisSummary := ⟨11, 5, 4, 2⟩

theorem every_recorded_event_is_selective :
    summary.markovAffected < summary.totalOutputs ∧
    summary.mobiusAffected < summary.totalOutputs ∧
    summary.contourAffected < summary.totalOutputs := by decide

theorem affected_outputs_are_nonempty :
    0 < summary.markovAffected ∧ 0 < summary.mobiusAffected ∧
    0 < summary.contourAffected := by decide

end EnvLean.IncrementalAuthority223

#print axioms EnvLean.IncrementalAuthority223.no_meta_rule_automatically_promotes
#print axioms EnvLean.IncrementalAuthority223.every_recorded_event_is_selective
