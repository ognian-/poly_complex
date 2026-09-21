import Mathlib

set_option linter.style.header false

/-! # Bounded licensed planar-completion profile for Theory226 -/

namespace EnvLean.PlanarCompletion226

structure CompletionProfile where
  criticalPairs : ℕ
  initiallyUnjoinable : ℕ
  derivedEdges : ℕ
  finallyUnjoinable : ℕ
  nativeComponents : ℕ
  semanticClasses : ℕ

def frozenProfile : CompletionProfile := ⟨1124, 58, 50, 0, 788, 302⟩

def completionShapes : List (String × ℕ) :=
  [("cup-cup-cube", 16), ("cup-rotation-prism", 28),
   ("cap-rotation-prism", 6)]

theorem completion_edge_count :
    (completionShapes.map Prod.snd).sum = frozenProfile.derivedEdges := by
  decide

theorem bounded_confluent_but_not_semantic_presentation :
    frozenProfile.finallyUnjoinable = 0 ∧
    frozenProfile.nativeComponents > frozenProfile.semanticClasses := by
  decide

end EnvLean.PlanarCompletion226

#print axioms EnvLean.PlanarCompletion226.completion_edge_count
#print axioms EnvLean.PlanarCompletion226.bounded_confluent_but_not_semantic_presentation
