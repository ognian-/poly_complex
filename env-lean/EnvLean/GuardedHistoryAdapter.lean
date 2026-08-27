import EnvLean.FaceWordGeneratorScreen
import EnvLean.ShieldedDegreeThreeRelabel
import EnvLean.CarrierMetricControls
import EnvLean.RepresentationDistortion
import Mathlib.Tactic

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Guarded history adapter

This file isolates the construction-generic mathematics behind Work 145.
The executable certificate keeps the large frozen Work2 censuses and the
four current integral occurrences as finite evidence.  Here we prove only
the reusable surface: typed histories, their weights, guarded inverse
round-trips, common-sink whiskering, and the metric/filler obstructions that
prevent endpoint agreement from being mistaken for higher coherence.
-/

namespace EnvLean.GuardedHistoryAdapter

universe u v w

/-! ## Weights on endpoint-typed histories -/

/-- Fold edge weights along a typed walk.  The algebra is supplied explicitly:
the definition does not identify XOR, integral addition, or composition. -/
def walkWeight
    {Vertex : Type u} {Edge : Vertex → Vertex → Type v} {Weight : Type w}
    (zero : Weight) (combine : Weight → Weight → Weight)
    (edgeWeight : ∀ {source target}, Edge source target → Weight) :
    {source target : Vertex} →
      RepresentationDistortion.Walk Edge source target → Weight
  | _, _, .nil _ => zero
  | _, _, .cons edge tail =>
      combine (edgeWeight edge) (walkWeight zero combine edgeWeight tail)

@[simp] theorem walkWeight_nil
    {Vertex : Type u} {Edge : Vertex → Vertex → Type v} {Weight : Type w}
    (zero : Weight) (combine : Weight → Weight → Weight)
    (edgeWeight : ∀ {source target}, Edge source target → Weight)
    (vertex : Vertex) :
    walkWeight zero combine edgeWeight
      (RepresentationDistortion.Walk.nil (Edge := Edge) vertex) = zero := rfl

@[simp] theorem walkWeight_cons
    {Vertex : Type u} {Edge : Vertex → Vertex → Type v} {Weight : Type w}
    (zero : Weight) (combine : Weight → Weight → Weight)
    (edgeWeight : ∀ {source target}, Edge source target → Weight)
    {source middle target : Vertex} (edge : Edge source middle)
    (tail : RepresentationDistortion.Walk Edge middle target) :
    walkWeight zero combine edgeWeight
      (RepresentationDistortion.Walk.cons (Edge := Edge) edge tail) =
      combine (edgeWeight edge) (walkWeight zero combine edgeWeight tail) := rfl

/-- Concatenation preserves weight whenever the chosen combination law has a
left unit and is associative. -/
theorem walkWeight_append
    {Vertex : Type u} {Edge : Vertex → Vertex → Type v} {Weight : Type w}
    (zero : Weight) (combine : Weight → Weight → Weight)
    (edgeWeight : ∀ {source target}, Edge source target → Weight)
    (leftUnit : ∀ weight, combine zero weight = weight)
    (associative : ∀ first second third,
      combine (combine first second) third =
        combine first (combine second third))
    {source middle target : Vertex}
    (left : RepresentationDistortion.Walk Edge source middle)
    (right : RepresentationDistortion.Walk Edge middle target) :
    walkWeight zero combine edgeWeight (left.append right) =
      combine (walkWeight zero combine edgeWeight left)
        (walkWeight zero combine edgeWeight right) := by
  induction left with
  | nil =>
      simpa [RepresentationDistortion.Walk.append, walkWeight] using
        (leftUnit (walkWeight zero combine edgeWeight right)).symm
  | cons edge tail inductionHypothesis =>
      simp only [RepresentationDistortion.Walk.append, walkWeight,
        inductionHypothesis]
      exact (associative _ _ _).symm

/-! ## Common sinks and guarded inverses -/

/-- Two explicitly typed histories, together with continuations to one sink.
The sink is data; equality of a coarser invariant does not construct it. -/
structure CommonSink
    {Vertex : Type u} (Edge : Vertex → Vertex → Type v)
    (source : Vertex) where
  leftMiddle : Vertex
  rightMiddle : Vertex
  sink : Vertex
  left : RepresentationDistortion.Walk Edge source leftMiddle
  right : RepresentationDistortion.Walk Edge source rightMiddle
  leftContinuation : RepresentationDistortion.Walk Edge leftMiddle sink
  rightContinuation : RepresentationDistortion.Walk Edge rightMiddle sink

namespace CommonSink

/-- Prefix both branches by one endpoint-compatible history. -/
def whisker
    {Vertex : Type u} {Edge : Vertex → Vertex → Type v}
    {prefixSource source : Vertex}
    (prefixPath : RepresentationDistortion.Walk Edge prefixSource source)
    (frame : CommonSink Edge source) : CommonSink Edge prefixSource where
  leftMiddle := frame.leftMiddle
  rightMiddle := frame.rightMiddle
  sink := frame.sink
  left := prefixPath.append frame.left
  right := prefixPath.append frame.right
  leftContinuation := frame.leftContinuation
  rightContinuation := frame.rightContinuation

@[simp] theorem whisker_left_length
    {Vertex : Type u} {Edge : Vertex → Vertex → Type v}
    {prefixSource source : Vertex}
    (prefixPath : RepresentationDistortion.Walk Edge prefixSource source)
    (frame : CommonSink Edge source) :
    (frame.whisker prefixPath).left.length =
      prefixPath.length + frame.left.length := by
  simp [whisker, RepresentationDistortion.Walk.length_append]

@[simp] theorem whisker_right_length
    {Vertex : Type u} {Edge : Vertex → Vertex → Type v}
    {prefixSource source : Vertex}
    (prefixPath : RepresentationDistortion.Walk Edge prefixSource source)
    (frame : CommonSink Edge source) :
    (frame.whisker prefixPath).right.length =
      prefixPath.length + frame.right.length := by
  simp [whisker, RepresentationDistortion.Walk.length_append]

end CommonSink

/-- A guarded forward edge and its separately typed reverse edge. -/
structure GuardedInversePair
    {Vertex : Type u} (Edge : Vertex → Vertex → Type v)
    (source target : Vertex) where
  Guard : Prop
  guardHolds : Guard
  forward : Edge source target
  reverse : Edge target source

namespace GuardedInversePair

/-- The literal forward/reverse round-trip. -/
def roundTrip
    {Vertex : Type u} {Edge : Vertex → Vertex → Type v}
    {source target : Vertex} (pair : GuardedInversePair Edge source target) :
    RepresentationDistortion.Walk Edge source source :=
  .cons pair.forward (.cons pair.reverse (.nil source))

@[simp] theorem roundTrip_length
    {Vertex : Type u} {Edge : Vertex → Vertex → Type v}
    {source target : Vertex} (pair : GuardedInversePair Edge source target) :
    pair.roundTrip.length = 2 := rfl

/-- Explicit inverse-weight cancellation.  This theorem is neutral about the
coefficient object: the caller supplies right unitality and cancellation. -/
theorem roundTrip_weight_zero
    {Vertex : Type u} {Edge : Vertex → Vertex → Type v} {Weight : Type w}
    {source target : Vertex} (pair : GuardedInversePair Edge source target)
    (zero : Weight) (combine : Weight → Weight → Weight)
    (edgeWeight : ∀ {first last}, Edge first last → Weight)
    (rightUnit : ∀ weight, combine weight zero = weight)
    (cancels : combine (edgeWeight pair.forward)
      (edgeWeight pair.reverse) = zero) :
    walkWeight zero combine edgeWeight pair.roundTrip = zero := by
  simpa [roundTrip, walkWeight, rightUnit] using cancels

/-- Equal forward and reverse weights cancel in any additive exponent-two
commutative monoid, the abstract pattern behind the frozen XOR evidence. -/
theorem roundTrip_weight_zero_of_equal_exponentTwo
    {Vertex : Type u} {Edge : Vertex → Vertex → Type v} {Weight : Type w}
    [AddCommMonoid Weight]
    {source target : Vertex} (pair : GuardedInversePair Edge source target)
    (edgeWeight : ∀ {first last}, Edge first last → Weight)
    (exponentTwo : ∀ weight : Weight, weight + weight = 0)
    (equalWeight : edgeWeight pair.forward = edgeWeight pair.reverse) :
    walkWeight 0 (fun first second => first + second) edgeWeight
      pair.roundTrip = 0 := by
  apply pair.roundTrip_weight_zero 0 (fun first second => first + second)
    edgeWeight (fun weight => add_zero weight)
  rw [equalWeight]
  exact exponentTwo _

end GuardedInversePair

/-! ## The exact four-edge integral diamond -/

inductive DiamondVertex where
  | source
  | left
  | right
  | sink
deriving DecidableEq, Repr

inductive DiamondEdge : DiamondVertex → DiamondVertex → Type where
  | sourceLeft : DiamondEdge .source .left
  | leftSink : DiamondEdge .left .sink
  | sourceRight : DiamondEdge .source .right
  | rightSink : DiamondEdge .right .sink

def leftPath : RepresentationDistortion.Walk DiamondEdge .source .sink :=
  RepresentationDistortion.Walk.cons (Edge := DiamondEdge)
    DiamondEdge.sourceLeft
    (RepresentationDistortion.Walk.cons (Edge := DiamondEdge)
      DiamondEdge.leftSink
      (RepresentationDistortion.Walk.nil (Edge := DiamondEdge)
        DiamondVertex.sink))

def rightPath : RepresentationDistortion.Walk DiamondEdge .source .sink :=
  RepresentationDistortion.Walk.cons (Edge := DiamondEdge)
    DiamondEdge.sourceRight
    (RepresentationDistortion.Walk.cons (Edge := DiamondEdge)
      DiamondEdge.rightSink
      (RepresentationDistortion.Walk.nil (Edge := DiamondEdge)
        DiamondVertex.sink))

def diamondEdgeWeight : ∀ {first last},
    DiamondEdge first last → FaceWordGeneratorScreen.FaceVector
  | _, _, .sourceLeft => FaceWordGeneratorScreen.columnA
  | _, _, .leftSink => FaceWordGeneratorScreen.columnB
  | _, _, .sourceRight => FaceWordGeneratorScreen.columnA
  | _, _, .rightSink => FaceWordGeneratorScreen.columnB

theorem leftPath_length : leftPath.length = 2 := by
  rfl

theorem rightPath_length : rightPath.length = 2 := by
  rfl

theorem leftPath_weight :
    walkWeight ⟨0, 0, 0⟩ FaceWordGeneratorScreen.add
      diamondEdgeWeight leftPath = FaceWordGeneratorScreen.target := by
  norm_num [leftPath, walkWeight, diamondEdgeWeight,
    FaceWordGeneratorScreen.add, FaceWordGeneratorScreen.columnA,
    FaceWordGeneratorScreen.columnB, FaceWordGeneratorScreen.target]

theorem rightPath_weight :
    walkWeight ⟨0, 0, 0⟩ FaceWordGeneratorScreen.add
      diamondEdgeWeight rightPath = FaceWordGeneratorScreen.target := by
  norm_num [rightPath, walkWeight, diamondEdgeWeight,
    FaceWordGeneratorScreen.add, FaceWordGeneratorScreen.columnA,
    FaceWordGeneratorScreen.columnB, FaceWordGeneratorScreen.target]

/-- Equal face-word totals do not identify the two occurrence histories. -/
def firstBranch :
    RepresentationDistortion.Walk DiamondEdge .source .sink → Bool
  | .cons .sourceLeft _ => false
  | .cons .sourceRight _ => true

theorem leftPath_ne_rightPath : leftPath ≠ rightPath := by
  intro equality
  have branchEquality := congrArg firstBranch equality
  simp [firstBranch, leftPath, rightPath] at branchEquality

inductive DiamondOccurrence where
  | leftA
  | leftB
  | rightA
  | rightB
deriving DecidableEq, Repr

def occurrenceColumn : DiamondOccurrence → FaceWordGeneratorScreen.FaceVector
  | .leftA | .rightA => FaceWordGeneratorScreen.columnA
  | .leftB | .rightB => FaceWordGeneratorScreen.columnB

theorem same_A_column :
    occurrenceColumn .leftA = occurrenceColumn .rightA := rfl

theorem same_B_column :
    occurrenceColumn .leftB = occurrenceColumn .rightB := rfl

theorem leftA_ne_rightA :
    DiamondOccurrence.leftA ≠ DiamondOccurrence.rightA := by decide

theorem leftB_ne_rightB :
    DiamondOccurrence.leftB ≠ DiamondOccurrence.rightB := by decide

/-! ## Constant-carrier projection and missing fillers -/

inductive ConstantCarrier where
  | point
deriving DecidableEq, Repr

def carrierProjection : DiamondVertex → ConstantCarrier := fun _ => .point

def operationDistance : DiamondVertex → DiamondVertex → ℕ
  | first, second =>
      if first = second then 0
      else if (first = .source ∧ second = .sink) ∨
          (first = .sink ∧ second = .source) ∨
          (first = .left ∧ second = .right) ∨
          (first = .right ∧ second = .left) then 2
      else 1

def carrierDistance : ConstantCarrier → ConstantCarrier → ℕ :=
  fun _ _ => 0

theorem source_sink_operationDistance :
    operationDistance .source .sink = 2 := by decide

theorem source_sink_carrierDistance :
    carrierDistance (carrierProjection .source) (carrierProjection .sink) = 0 := rfl

theorem source_ne_sink : DiamondVertex.source ≠ DiamondVertex.sink := by decide

/-- Collapsing all four states to one carrier object has no left inverse. -/
theorem carrierProjection_noLeftInverse :
    ¬ ∃ inverse : ConstantCarrier → DiamondVertex,
      Function.LeftInverse inverse carrierProjection :=
  RepresentationDistortion.identifiedFiber_noLeftInverse
    carrierProjection source_ne_sink rfl

/-- The same positive-distance fiber rules out every positive integral
co-Lipschitz lower bound. -/
theorem carrierProjection_noPositiveCoLipschitz :
    ¬ RepresentationDistortion.PositiveNatCoLipschitz
      operationDistance carrierDistance
      carrierProjection := by
  apply RepresentationDistortion.identifiedFiber_noPositiveNatCoLipschitz
    operationDistance carrierDistance carrierProjection
    (first := DiamondVertex.source) (last := DiamondVertex.sink)
  · simp [operationDistance]
  · intro target
    rfl
  · rfl

/-- A type with no constructors models the presently undeclared filler. -/
inductive DeclaredDiamondFiller : Type

theorem no_declaredDiamondFiller : ¬ Nonempty DeclaredDiamondFiller := by
  rintro ⟨filler⟩
  exact nomatch filler

/-- Parallel paths are only boundary data.  Even when both are supplied,
they cannot manufacture an inhabitant of an independently empty filler type. -/
theorem parallelHistories_doNotManufactureFiller
    {Vertex : Type u} {Edge : Vertex → Vertex → Type v}
    {source target : Vertex}
    (_left _right : RepresentationDistortion.Walk Edge source target)
    {Filler : Type w} [IsEmpty Filler] : ¬ Nonempty Filler := by
  rintro ⟨filler⟩
  exact isEmptyElim filler

theorem diamond_parallel_without_filler :
    Nonempty (RepresentationDistortion.Walk DiamondEdge .source .sink) ∧
      ¬ Nonempty DeclaredDiamondFiller :=
  ⟨⟨leftPath⟩, no_declaredDiamondFiller⟩

#print axioms walkWeight_append
#print axioms CommonSink.whisker_left_length
#print axioms GuardedInversePair.roundTrip_weight_zero
#print axioms GuardedInversePair.roundTrip_weight_zero_of_equal_exponentTwo
#print axioms leftPath_weight
#print axioms rightPath_weight
#print axioms leftPath_ne_rightPath
#print axioms carrierProjection_noLeftInverse
#print axioms carrierProjection_noPositiveCoLipschitz
#print axioms parallelHistories_doNotManufactureFiller

end EnvLean.GuardedHistoryAdapter
