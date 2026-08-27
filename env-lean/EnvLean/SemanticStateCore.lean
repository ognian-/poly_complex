import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Semantic state: the local-diamond core

This is the generic formal surface of Work 182.  Pairwise commuting event
updates are invariant under adjacent swaps and hence under permutation of a
route.  Conversely, a supplied thin functor restricts to commuting diamonds.
The file does not identify semantic targets or manufacture proof cells.
-/

namespace EnvLean.SemanticStateCore

open Function

universe u v

/-- Execute a route from left to right.  Event occurrences remain in the
input word even when their displayed updates happen to coincide. -/
def applyRoute {Event : Type u} {State : Type v}
    (step : Event → State → State) : List Event → State → State
  | [], state => state
  | event :: tail, state => applyRoute step tail (step event state)

/-- One supplied local diamond makes one adjacent route swap invisible to
the composite state update. -/
theorem applyRoute_swap {Event : Type u} {State : Type v}
    (step : Event → State → State)
    (commute : ∀ left right state,
      step right (step left state) = step left (step right state))
    (left right : Event) (tail : List Event) (state : State) :
    applyRoute step (left :: right :: tail) state =
      applyRoute step (right :: left :: tail) state := by
  simp only [applyRoute]
  rw [commute]

/-- Local diamonds propagate through the adjacent-swap presentation of list
permutation. -/
theorem applyRoute_perm {Event : Type u} {State : Type v}
    (step : Event → State → State)
    (commute : ∀ left right state,
      step right (step left state) = step left (step right state))
    {left right : List Event} (permutation : left.Perm right)
    (state : State) :
    applyRoute step left state = applyRoute step right state := by
  induction permutation generalizing state with
  | nil => rfl
  | cons event _ inductionHypothesis =>
      simp only [applyRoute]
      exact inductionHypothesis (step event state)
  | swap first second tail =>
      exact (applyRoute_swap step commute first second tail state).symm
  | trans _ _ firstHypothesis secondHypothesis =>
      exact (firstHypothesis state).trans (secondHypothesis state)

/-- Route independence is the endpoint form used by the semantic-state
extension theorem. -/
theorem routeIndependent {Event : Type u} {State : Type v}
    (step : Event → State → State)
    (commute : ∀ left right state,
      step right (step left state) = step left (step right state))
    (left right : List Event) (sameEvents : left.Perm right) :
    applyRoute step left = applyRoute step right := by
  funext state
  exact applyRoute_perm step commute sameEvents state

/-- A minimal thin-category functor interface.  Work 182 uses only identity
and composition; sector-specific objects and guards live outside this common
formal kernel. -/
structure ThinFunctorData (Object : Type u) (State : Type v) where
  map : Object → Object → State → State
  map_id : ∀ object, map object object = id
  map_comp : ∀ source middle target,
    map middle target ∘ map source middle = map source target

/-- A supplied functor gives the local diamond between the two insertion
orders.  No proof-relevant 2-cell is inferred from this equality. -/
theorem functorSuppliesDiamond {Event : Type u} [DecidableEq Event]
    {State : Type v} (F : ThinFunctorData (Finset Event) State)
    (ideal : Finset Event) (left right : Event) (state : State) :
    F.map (insert left ideal) (insert right (insert left ideal))
        (F.map ideal (insert left ideal) state) =
      F.map (insert right ideal) (insert left (insert right ideal))
        (F.map ideal (insert right ideal) state) := by
  calc
    F.map (insert left ideal) (insert right (insert left ideal))
        (F.map ideal (insert left ideal) state) =
        F.map ideal (insert right (insert left ideal)) state := by
          simpa [Function.comp_apply] using congrFun
            (F.map_comp ideal (insert left ideal)
              (insert right (insert left ideal))) state
    _ = F.map ideal (insert left (insert right ideal)) state := by
          rw [Finset.insert_comm left right]
    _ = F.map (insert right ideal) (insert left (insert right ideal))
        (F.map ideal (insert right ideal) state) := by
          symm
          simpa [Function.comp_apply] using congrFun
            (F.map_comp ideal (insert right ideal)
              (insert left (insert right ideal))) state

/-- Guards are occurrence data, not a projection of the displayed value. -/
structure GuardedValue where
  value : Nat
  guard : Bool
  deriving DecidableEq

def eraseGuard (entry : GuardedValue) : Nat := entry.value

/-- Two guarded values can have one display.  Consequently equality after
guard erasure cannot justify equality of partial maps. -/
theorem guardErasureNotInjective : ¬Injective eraseGuard := by
  intro injective
  have equality : (GuardedValue.mk 0 false) = GuardedValue.mk 0 true :=
    injective rfl
  have guards : false = true := congrArg GuardedValue.guard equality
  exact Bool.false_ne_true guards

end EnvLean.SemanticStateCore

#print axioms EnvLean.SemanticStateCore.applyRoute_swap
#print axioms EnvLean.SemanticStateCore.applyRoute_perm
#print axioms EnvLean.SemanticStateCore.routeIndependent
#print axioms EnvLean.SemanticStateCore.functorSuppliesDiamond
#print axioms EnvLean.SemanticStateCore.guardErasureNotInjective
