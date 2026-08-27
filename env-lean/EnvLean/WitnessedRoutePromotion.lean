import EnvLean.RouteCellCore
import EnvLean.ExactFirstPromotion

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Witnessed route promotion

This file formalizes the generic implications and the free counterexample
fixtures promoted in Work 179.  A supplied dependency square is deliberately
not a proof-comparison cell, and supplied pairwise squares deliberately do not
construct a cube.  The imported `corner_count` and `route_count` theorems are
the finite Boolean-route count surface.
-/

namespace EnvLean.WitnessedRoutePromotion

open Function
open EnvLean.RouteCellCore

universe u v

/-- Every complete route reaches the full Boolean endpoint. -/
theorem prefixRouteEndpoint {q : Nat} (route : Route q) :
    routePrefix route q = Finset.univ :=
  routePrefix_full route

/-- Adjacent routes, indeed all routes of one supplied Boolean cell, have the
same full endpoint.  Adjacency is extra dual-cell data, not needed here. -/
theorem adjacentSwapEndpoint {q : Nat} (left right : Route q) :
    routePrefix left q = routePrefix right q := by
  rw [routePrefix_full, routePrefix_full]

/-- The dependency relation is deliberately data, not inferred from a graph
whose edges might have another meaning. -/
structure Dependency (α : Type u) where
  before : α → α → Prop

def IsIdeal {α : Type u} [DecidableEq α]
    (P : Dependency α) (I : Finset α) : Prop :=
  ∀ ⦃lower upper : α⦄, P.before lower upper → upper ∈ I → lower ∈ I

def Enabled {α : Type u} [DecidableEq α]
    (P : Dependency α) (I : Finset α) (event : α) : Prop :=
  event ∉ I ∧ ∀ predecessor, P.before predecessor event → predecessor ∈ I

/-- Executing an enabled event preserves the order-ideal condition. -/
theorem insertEnabledIdeal {α : Type u} [DecidableEq α]
    (P : Dependency α) (I : Finset α) (event : α)
    (ideal : IsIdeal P I) (enabled : Enabled P I event) :
    IsIdeal P (insert event I) := by
  intro lower upper relation membership
  simp only [Finset.mem_insert] at membership ⊢
  rcases membership with equality | old
  · subst upper
    exact Or.inr (enabled.2 lower relation)
  · exact Or.inr (ideal relation old)

/-- Two distinct events enabled at one ideal give the same opposite corner
after either execution order, and the resulting corner remains an ideal. -/
theorem enabledPairSquare {α : Type u} [DecidableEq α]
    (P : Dependency α) (I : Finset α) (left right : α)
    (ideal : IsIdeal P I) (different : left ≠ right)
    (leftEnabled : Enabled P I left) (rightEnabled : Enabled P I right) :
    IsIdeal P (insert right (insert left I)) ∧
      insert right (insert left I) = insert left (insert right I) := by
  have afterLeft : IsIdeal P (insert left I) :=
    insertEnabledIdeal P I left ideal leftEnabled
  have rightNotInserted : right ∉ insert left I := by
    simp only [Finset.mem_insert]
    rintro (equality | old)
    · exact different equality.symm
    · exact rightEnabled.1 old
  have rightStillEnabled : Enabled P (insert left I) right := by
    constructor
    · exact rightNotInserted
    · intro predecessor relation
      exact Finset.mem_insert_of_mem (rightEnabled.2 predecessor relation)
  constructor
  · exact insertEnabledIdeal P (insert left I) right afterLeft rightStillEnabled
  · exact Finset.insert_comm right left I

/-- Any explicitly supplied reindexing equivalence is bijective. -/
theorem equivMap_bijective {α : Type u} {β : Type v} (e : α ≃ β) :
    Bijective e :=
  e.bijective

/-- At the induced homology level, explicit mutually inverse maps are an
isomorphism.  Work 173 supplies these maps from integral chain maps and its
integral homotopy; no rank or rational-nullity premise appears here. -/
theorem homologyMap_bijective_of_inverse {A : Type u} {B : Type v}
    (T : A → B) (R : B → A) (left : LeftInverse R T)
    (right : RightInverse R T) : Bijective T :=
  ⟨left.injective, right.surjective⟩

theorem signedCancels : (1 : ℤ) + (-1) = 0 := by
  norm_num

theorem unsignedDoesNotCancel : (1 : ℤ) + 1 ≠ 0 := by
  norm_num

def tokenForget (_token : Bool) : Unit := ()

/-- Display erasure is not injective even in the smallest two-token fixture. -/
theorem tokenForgetNotInjective : ¬Injective tokenForget := by
  intro injective
  have equality : false = true := injective rfl
  exact Bool.false_ne_true equality

structure PairwiseSquares where
  xy : Unit
  yz : Unit
  xz : Unit

/-- No constructor is supplied: this is the free missing-filler fixture. -/
inductive JointCube : Type

theorem squaresDoNotConstructCube (_boundary : PairwiseSquares) :
    ¬Nonempty JointCube := by
  rintro ⟨cube⟩
  cases cube

structure StateSquare where
  witness : Unit

/-- Proof comparison cells are a separate empty type in the control. -/
inductive ProofComparisonCell : Type

theorem scheduleDoesNotSupplyProofCell (_square : StateSquare) :
    ¬Nonempty ProofComparisonCell := by
  rintro ⟨cell⟩
  cases cell

abbrev StateCorner := Fin 8
abbrev RouteVertex := Fin 6
abbrev RouteDualEdge := Fin 6
abbrev EndpointCechEdge := Fin 15

theorem stateRouteCardDistinct :
    Fintype.card StateCorner ≠ Fintype.card RouteVertex := by
  decide

theorem dualCechEdgeCountDistinct :
    Fintype.card RouteDualEdge ≠ Fintype.card EndpointCechEdge := by
  decide

inductive ScheduleEvent where
  | load
  | reduce
  | store
  deriving DecidableEq, Repr

def LegalSchedule (schedule : List ScheduleEvent) : Prop :=
  schedule = [.load, .reduce, .store]

theorem reverseScheduleIllegal :
    ¬LegalSchedule [.store, .reduce, .load] := by
  simp [LegalSchedule]

structure BranchToken where
  radicand : Nat
  sheet : Bool
  deriving DecidableEq

def branchErase (token : BranchToken) : Nat := token.radicand

def positiveBranch : BranchToken := ⟨1, true⟩
def negativeBranch : BranchToken := ⟨1, false⟩

theorem branchEraseNotInjective : ¬Injective branchErase := by
  intro injective
  have equality : positiveBranch = negativeBranch := injective rfl
  have sheets : positiveBranch.sheet = negativeBranch.sheet := congrArg BranchToken.sheet equality
  simp [positiveBranch, negativeBranch] at sheets

/-- The displayed Q4 metric values already rule out one intrinsic metric. -/
theorem metricValuesDistinct :
    (4 : Nat) ≠ 1 ∧ (2 : Nat) ≠ 1 ∧ (6 : Nat) ≠ 1 := by
  norm_num

def lineageFold (_route : Bool) : Unit := ()

/-- The EML occurrence-to-sharing fold has a two-to-one route control. -/
theorem lineageFoldNotInjective : ¬Injective lineageFold := by
  intro injective
  have equality : false = true := injective rfl
  exact Bool.false_ne_true equality

end EnvLean.WitnessedRoutePromotion

#print axioms EnvLean.WitnessedRoutePromotion.prefixRouteEndpoint
#print axioms EnvLean.WitnessedRoutePromotion.adjacentSwapEndpoint
#print axioms EnvLean.WitnessedRoutePromotion.insertEnabledIdeal
#print axioms EnvLean.WitnessedRoutePromotion.enabledPairSquare
#print axioms EnvLean.WitnessedRoutePromotion.equivMap_bijective
#print axioms EnvLean.WitnessedRoutePromotion.homologyMap_bijective_of_inverse
#print axioms EnvLean.WitnessedRoutePromotion.signedCancels
#print axioms EnvLean.WitnessedRoutePromotion.unsignedDoesNotCancel
#print axioms EnvLean.WitnessedRoutePromotion.tokenForgetNotInjective
#print axioms EnvLean.WitnessedRoutePromotion.squaresDoNotConstructCube
#print axioms EnvLean.WitnessedRoutePromotion.scheduleDoesNotSupplyProofCell
#print axioms EnvLean.WitnessedRoutePromotion.stateRouteCardDistinct
#print axioms EnvLean.WitnessedRoutePromotion.dualCechEdgeCountDistinct
#print axioms EnvLean.WitnessedRoutePromotion.reverseScheduleIllegal
#print axioms EnvLean.WitnessedRoutePromotion.branchEraseNotInjective
#print axioms EnvLean.WitnessedRoutePromotion.metricValuesDistinct
#print axioms EnvLean.WitnessedRoutePromotion.lineageFoldNotInjective
