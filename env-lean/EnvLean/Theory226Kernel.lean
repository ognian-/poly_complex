import EnvLean.HarmonicNative226
import EnvLean.SlotMetric226
import EnvLean.PlanarCompletion226
import EnvLean.BuildingPair226

set_option linter.style.header false

/-! # Selective reusable kernel export for Theory226 -/

namespace EnvLean.Theory226Kernel

def authorityTiers : List String :=
  ["kernel-checked", "exact-computational", "source-scoped", "manual-scoped", "proposal-only"]

theorem authority_tiers_distinct : authorityTiers.Nodup := by decide

end EnvLean.Theory226Kernel

#print axioms EnvLean.Theory226Kernel.authority_tiers_distinct
