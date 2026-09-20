import EnvLean.FactorFiberTransport
import EnvLean.StableClassGauge

set_option linter.style.header false

/-! # Theory209 factorization-natural comparison kernel barrel -/

namespace EnvLean.Theory209Kernel

inductive Lane where
  | JonesFactorization
  | factorFibreCylinder
  | adjacentSlotPrism
  | nativeTransport
  | rankIdealLocalization
  | stableGauge
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.JonesFactorization, .factorFibreCylinder, .adjacentSlotPrism,
    .nativeTransport, .rankIdealLocalization, .stableGauge]

theorem lanes_length : lanes.length = 6 := rfl

theorem authority_separation :
    StableClassGauge.RankAuthority.exactRational ≠ .modularProbe ∧
    StableClassGauge.RankAuthority.modularProbe ≠ .conjecturalPattern := by
  exact ⟨StableClassGauge.exact_ne_modular,
    StableClassGauge.modular_ne_conjectural⟩

end EnvLean.Theory209Kernel

#print axioms EnvLean.Theory209Kernel.lanes_length
#print axioms EnvLean.Theory209Kernel.authority_separation
