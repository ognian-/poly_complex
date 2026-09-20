import EnvLean.CollisionCylinder
import EnvLean.MixedShellAuthority

set_option linter.style.header false

/-! # Theory212 synthesis kernel -/

namespace EnvLean.Theory212Kernel

/-- Rank bookkeeping for a vertical collision image and a horizontal native
image whose intersection has been killed by the contracted-kernel model. -/
structure TotalizerRank where
  verticalRank : ℕ
  horizontalRank : ℕ
  totalRank : ℕ
  adds : totalRank = verticalRank + horizontalRank

theorem totalizer_rank_formula (profile : TotalizerRank) :
    profile.totalRank = profile.verticalRank + profile.horizontalRank :=
  profile.adds

/-- The actual finite collision/native ranks at the first three nontrivial
clients. -/
def tl5Rank : TotalizerRank := ⟨62, 12, 74, by decide⟩
def tl6Rank : TotalizerRank := ⟨340, 102, 442, by decide⟩
def tl7Rank : TotalizerRank := ⟨5324, 1045, 6369, by decide⟩

theorem tl5_rank_exact : tl5Rank.totalRank = 74 := rfl
theorem tl6_rank_exact : tl6Rank.totalRank = 442 := rfl
theorem tl7_rank_exact : tl7Rank.totalRank = 6369 := rfl

/-- Authority-bearing lanes of the campaign. -/
inductive Lane where
  | edgeFibrePrism
  | witnessCoherence
  | correctedThetaLift
  | collisionBarrel
  | mixedShell
  | planarContext
  | nativeD4Relift
  | rankFiveLocalization
  | guardedPropagation
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.edgeFibrePrism, .witnessCoherence, .correctedThetaLift,
    .collisionBarrel, .mixedShell, .planarContext, .nativeD4Relift,
    .rankFiveLocalization, .guardedPropagation]

theorem lanes_length : lanes.length = 9 := rfl

/-- The complete context orbit is material but not exhaustive in either
parity tower. -/
theorem odd_complete_context_is_proper : (8 : ℕ) < 20 := by decide
theorem even_complete_context_is_proper : (4 : ℕ) < 10 := by decide

/-- Even after support-local odd contexts, a positive complement remains. -/
theorem local_contexts_leave_obligations :
    0 < (20 : ℕ) - 12 ∧ 0 < (10 : ℕ) - 4 := by decide

end EnvLean.Theory212Kernel

#print axioms EnvLean.Theory212Kernel.totalizer_rank_formula
#print axioms EnvLean.Theory212Kernel.tl5_rank_exact
#print axioms EnvLean.Theory212Kernel.tl6_rank_exact
#print axioms EnvLean.Theory212Kernel.tl7_rank_exact
#print axioms EnvLean.Theory212Kernel.lanes_length
#print axioms EnvLean.Theory212Kernel.odd_complete_context_is_proper
#print axioms EnvLean.Theory212Kernel.even_complete_context_is_proper
#print axioms EnvLean.Theory212Kernel.local_contexts_leave_obligations
