import Mathlib
import EnvLean.RegistryStability219

set_option linter.style.header false

/-! # Certificate and obstruction lifetime bars -/

namespace EnvLean.ObstructionBarcode220

structure LifetimeBar where
  certificateFailure : ℕ
  obstructionFill : ℕ
  terminalRank : ℕ

def gap (bar : LifetimeBar) : ℕ := bar.obstructionFill - bar.certificateFailure

theorem failure_not_after_fill (bar : LifetimeBar)
    (h : bar.certificateFailure ≤ bar.obstructionFill) :
    bar.certificateFailure + gap bar = bar.obstructionFill := by
  simpa [gap, Nat.add_comm] using Nat.sub_add_cancel h

def bars : List LifetimeBar :=
  [⟨89, 119, 184⟩, ⟨14, 105, 184⟩, ⟨89, 119, 184⟩,
   ⟨14, 105, 184⟩, ⟨8, 166, 184⟩, ⟨16, 83, 184⟩,
   ⟨45, 166, 184⟩, ⟨29, 143, 184⟩, ⟨11, 177, 184⟩]

theorem nine_filtration_bars : bars.length = 9 := rfl

theorem operation_gap_exact : gap bars[4] = 158 := by decide
theorem hash_gap_exact : gap bars[8] = 166 := by decide

theorem every_terminal_rank_is_184 : ∀ bar ∈ bars, bar.terminalRank = 184 := by
  decide

theorem every_certificate_fails_before_fill :
    ∀ bar ∈ bars, bar.certificateFailure < bar.obstructionFill := by
  decide

end EnvLean.ObstructionBarcode220

#print axioms EnvLean.ObstructionBarcode220.failure_not_after_fill
#print axioms EnvLean.ObstructionBarcode220.operation_gap_exact
#print axioms EnvLean.ObstructionBarcode220.every_terminal_rank_is_184
#print axioms EnvLean.ObstructionBarcode220.every_certificate_fails_before_fill
