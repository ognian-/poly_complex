import EnvLean.EquationalMicroAtlas

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 126: proof-relevant derivations for the selected equational panel

This file adds a deliberately small, free-magma proof surface above the exact
eight laws frozen in Work 125.  A one-step witness records a source-law
instance, a simultaneous substitution, a direction, and a typed one-hole
binary context.  Paths retain their steps and have endpoints in their type.

The construction is semantic-sound but intentionally not a quotient: parallel
paths remain distinct data.  In particular, the two E4 associativity paths and
the two E46 Peiffer siblings below are not equated.  The only declared 2-cell
is the explicit definition-expansion cell for one named E4 macro.
-/

namespace EnvLean.DimensionalEquational.ProofRelevantDerivations

open EquationalMicroAtlas

/-! ## Free magma terms, substitutions, and occurrence addresses -/

/-- The intrinsically one-sorted free-magma term type on `Variable`. -/
inductive FreeMagmaTerm (Variable : Type u) where
  | var (name : Variable)
  | mul (left right : FreeMagmaTerm Variable)
deriving DecidableEq, Repr

namespace FreeMagmaTerm

/-- Simultaneous substitution of all variables in a free-magma term. -/
def substitute (replacement : Source → FreeMagmaTerm Target) :
    FreeMagmaTerm Source → FreeMagmaTerm Target
  | .var name => replacement name
  | .mul left right =>
      .mul (left.substitute replacement) (right.substitute replacement)

/-- Evaluation of a free-magma term in a Work-125 magma algebra. -/
def evaluate (algebra : TotalAlgebra magmaSignature)
    (valuation : Variable → algebra.Carrier 0) :
    FreeMagmaTerm Variable → algebra.Carrier 0
  | .var name => valuation name
  | .mul left right =>
      multiply algebra (left.evaluate algebra valuation)
        (right.evaluate algebra valuation)

/-- Evaluation commutes with simultaneous substitution. -/
theorem evaluate_substitute (algebra : TotalAlgebra magmaSignature)
    (valuation : Target → algebra.Carrier 0)
    (replacement : Source → FreeMagmaTerm Target)
    (term : FreeMagmaTerm Source) :
    (term.substitute replacement).evaluate algebra valuation =
      term.evaluate algebra
        (fun name => (replacement name).evaluate algebra valuation) := by
  induction term with
  | var name => rfl
  | mul left right leftIH rightIH =>
      simp only [substitute, evaluate, leftIH, rightIH]

end FreeMagmaTerm

/-- A direction in a literal binary occurrence address. -/
inductive Slot where
  | left
  | right
deriving DecidableEq, Repr

/-- Literal occurrence addresses retain the binary tree. -/
abbrev Address := List Slot

/-- Lookup at a literal occurrence address. -/
def subterm? : FreeMagmaTerm Variable → Address → Option (FreeMagmaTerm Variable)
  | term, [] => some term
  | .mul left _, .left :: rest => subterm? left rest
  | .mul _ right, .right :: rest => subterm? right rest
  | .var _, _ :: _ => none

/-- An intrinsically one-sorted one-hole binary context. -/
inductive OneHoleContext (Variable : Type u) where
  | hole
  | mulLeft (context : OneHoleContext Variable)
      (right : FreeMagmaTerm Variable)
  | mulRight (left : FreeMagmaTerm Variable)
      (context : OneHoleContext Variable)
deriving DecidableEq, Repr

namespace OneHoleContext

/-- Fill the unique hole of a context. -/
def fill : OneHoleContext Variable → FreeMagmaTerm Variable →
    FreeMagmaTerm Variable
  | .hole, term => term
  | .mulLeft context right, term => .mul (context.fill term) right
  | .mulRight left context, term => .mul left (context.fill term)

/-- The literal address of a context's hole. -/
def address : OneHoleContext Variable → Address
  | .hole => []
  | .mulLeft context _ => .left :: context.address
  | .mulRight _ context => .right :: context.address

/-- Looking up the hole address after filling recovers the inserted term. -/
theorem subterm_fill (context : OneHoleContext Variable)
    (term : FreeMagmaTerm Variable) :
    subterm? (context.fill term) context.address = some term := by
  induction context with
  | hole => simp [fill, address, subterm?]
  | mulLeft context right ih => exact ih
  | mulRight left context ih => exact ih

/-- Equal evaluations at the hole remain equal after contextual whiskering. -/
theorem evaluate_fill_eq (algebra : TotalAlgebra magmaSignature)
    (valuation : Variable → algebra.Carrier 0)
    (context : OneHoleContext Variable) {left right : FreeMagmaTerm Variable}
    (equal : left.evaluate algebra valuation = right.evaluate algebra valuation) :
    (context.fill left).evaluate algebra valuation =
      (context.fill right).evaluate algebra valuation := by
  induction context with
  | hole => exact equal
  | mulLeft context fixed ih =>
      simp only [fill, FreeMagmaTerm.evaluate]
      rw [ih]
  | mulRight fixed context ih =>
      simp only [fill, FreeMagmaTerm.evaluate]
      rw [ih]

end OneHoleContext

/-! ## The exact eight schemas and directed contextual steps -/

/-- The fixed four-variable schema context, ordered `x,y,z,w`. -/
abbrev SchemaVariable := Fin 4

private abbrev x : FreeMagmaTerm SchemaVariable := .var 0
private abbrev y : FreeMagmaTerm SchemaVariable := .var 1
private abbrev z : FreeMagmaTerm SchemaVariable := .var 2
private abbrev w : FreeMagmaTerm SchemaVariable := .var 3

/-- The selected orientation's left side for each exact Work-125 law. -/
def schemaLeft : LawId → FreeMagmaTerm SchemaVariable
  | .e3 => x
  | .e4 => x
  | .e5 => x
  | .e40 => .mul x x
  | .e43 => .mul x y
  | .e46 => .mul x y
  | .e3722 => .mul x y
  | .e4512 => .mul x (.mul y z)

/-- The selected orientation's right side for each exact Work-125 law. -/
def schemaRight : LawId → FreeMagmaTerm SchemaVariable
  | .e3 => .mul x x
  | .e4 => .mul x y
  | .e5 => .mul y x
  | .e40 => .mul y y
  | .e43 => .mul y x
  | .e46 => .mul z w
  | .e3722 => .mul (.mul x y) (.mul x y)
  | .e4512 => .mul (.mul x y) z

/-- A rewrite direction.  Both orientations remain available as path data. -/
inductive Direction where
  | forward
  | backward
deriving DecidableEq, Repr

/-- The input side selected by a rewrite direction. -/
def inputSide (direction : Direction) (law : LawId) :
    FreeMagmaTerm SchemaVariable :=
  match direction with
  | .forward => schemaLeft law
  | .backward => schemaRight law

/-- The output side selected by a rewrite direction. -/
def outputSide (direction : Direction) (law : LawId) :
    FreeMagmaTerm SchemaVariable :=
  match direction with
  | .forward => schemaRight law
  | .backward => schemaLeft law

/-- One proof-relevant contextual instance of a source law.  Endpoint
equalities are fields rather than endpoint inference, so replay checks the
literal substitution, direction, and context stored by the witness. -/
structure RuleStep (law : LawId) (source target : FreeMagmaTerm Variable) where
  direction : Direction
  replacement : SchemaVariable → FreeMagmaTerm Variable
  context : OneHoleContext Variable
  source_eq : source = context.fill ((inputSide direction law).substitute replacement)
  target_eq : target = context.fill ((outputSide direction law).substitute replacement)

/-- Construct a forward contextual rule instance with definitional endpoints. -/
def forwardStep (law : LawId)
    (replacement : SchemaVariable → FreeMagmaTerm Variable)
    (context : OneHoleContext Variable := .hole) :
    RuleStep law
      (context.fill ((schemaLeft law).substitute replacement))
      (context.fill ((schemaRight law).substitute replacement)) where
  direction := .forward
  replacement := replacement
  context := context
  source_eq := rfl
  target_eq := rfl

/-- Construct a backward contextual rule instance with definitional endpoints. -/
def backwardStep (law : LawId)
    (replacement : SchemaVariable → FreeMagmaTerm Variable)
    (context : OneHoleContext Variable := .hole) :
    RuleStep law
      (context.fill ((schemaRight law).substitute replacement))
      (context.fill ((schemaLeft law).substitute replacement)) where
  direction := .backward
  replacement := replacement
  context := context
  source_eq := rfl
  target_eq := rfl

/-! ## Endpoint-indexed paths and semantic replay -/

/-- A path is proof-relevant step data whose source and target occur in its
type.  Composition can therefore join only matching endpoints. -/
inductive Path (law : LawId) : FreeMagmaTerm Variable →
    FreeMagmaTerm Variable → Type u where
  | nil (term : FreeMagmaTerm Variable) : Path law term term
  | cons {first second third : FreeMagmaTerm Variable}
      (step : RuleStep law first second) (tail : Path law second third) :
      Path law first third

namespace Path

/-- The singleton path containing one literal rule step. -/
def single (step : RuleStep law source target) : Path law source target :=
  .cons step (.nil target)

/-- Endpoint-safe path composition. -/
def append : Path law first second → Path law second third →
    Path law first third
  | .nil _, suffix => suffix
  | .cons step tail, suffix => .cons step (tail.append suffix)

/-- Number of stored generator occurrences. -/
def length : Path law source target → Nat
  | .nil _ => 0
  | .cons _ tail => tail.length + 1

/-- The ordered literal context addresses used by the stored steps. -/
def addressTrace : Path law source target → List Address
  | .nil _ => []
  | .cons step tail => step.context.address :: tail.addressTrace

end Path

/-- The template boundary is semantically valid exactly when the corresponding
Work-125 satisfaction predicate holds. -/
theorem schema_sound (algebra : TotalAlgebra magmaSignature) (law : LawId)
    (satisfies : Holds algebra law)
    (valuation : SchemaVariable → algebra.Carrier 0) :
    (schemaLeft law).evaluate algebra valuation =
      (schemaRight law).evaluate algebra valuation := by
  cases law with
  | e3 => exact satisfies (valuation 0)
  | e4 => exact satisfies (valuation 0) (valuation 1)
  | e5 => exact satisfies (valuation 0) (valuation 1)
  | e40 => exact satisfies (valuation 0) (valuation 1)
  | e43 => exact satisfies (valuation 0) (valuation 1)
  | e46 =>
      exact satisfies (valuation 0) (valuation 1) (valuation 2) (valuation 3)
  | e3722 => exact satisfies (valuation 0) (valuation 1)
  | e4512 => exact satisfies (valuation 0) (valuation 1) (valuation 2)

/-- Replay soundness for one stored contextual step. -/
theorem RuleStep.sound {Variable : Type u} {law : LawId}
    {source target : FreeMagmaTerm Variable}
    (step : RuleStep law source target)
    (algebra : TotalAlgebra magmaSignature) (satisfies : Holds algebra law)
    (valuation : Variable → algebra.Carrier 0) :
    source.evaluate algebra valuation = target.evaluate algebra valuation := by
  have rootSound :
      ((inputSide step.direction law).substitute step.replacement).evaluate
          algebra valuation =
        ((outputSide step.direction law).substitute step.replacement).evaluate
          algebra valuation := by
    simp only [FreeMagmaTerm.evaluate_substitute]
    cases step.direction with
    | forward =>
        exact schema_sound algebra law satisfies
          (fun name => (step.replacement name).evaluate algebra valuation)
    | backward =>
        exact (schema_sound algebra law satisfies
          (fun name =>
            (step.replacement name).evaluate algebra valuation)).symm
  have contextualSound :=
    OneHoleContext.evaluate_fill_eq algebra valuation step.context rootSound
  exact (congrArg (FreeMagmaTerm.evaluate algebra valuation)
      step.source_eq).trans
    (contextualSound.trans
      (congrArg (FreeMagmaTerm.evaluate algebra valuation) step.target_eq).symm)

/-- Replay soundness for endpoint composition of any stored path. -/
theorem Path.sound {Variable : Type u} {law : LawId}
    {source target : FreeMagmaTerm Variable}
    (path : Path law source target)
    (algebra : TotalAlgebra magmaSignature) (satisfies : Holds algebra law)
    (valuation : Variable → algebra.Carrier 0) :
    source.evaluate algebra valuation = target.evaluate algebra valuation := by
  induction path with
  | nil _ => rfl
  | cons step tail ih => exact (step.sound algebra satisfies valuation).trans ih

/-! ## Kernel-checked witnesses for the eleven nonreflexive edges -/

private def fourTuple {Value : Type v} (first second third fourth : Value) :
    SchemaVariable → Value
  | 0 => first
  | 1 => second
  | 2 => third
  | _ => fourth

private def replace4 (xTerm yTerm zTerm wTerm : FreeMagmaTerm Variable) :
    SchemaVariable → FreeMagmaTerm Variable :=
  fourTuple xTerm yTerm zTerm wTerm

private def irrelevant (term : FreeMagmaTerm Variable) :=
  replace4 term term term term

/-- E3 gives product idempotence at the instance `x*y`. -/
def e3ToE3722Path (xTerm yTerm : FreeMagmaTerm Variable) :
    Path .e3 (.mul xTerm yTerm)
      (.mul (.mul xTerm yTerm) (.mul xTerm yTerm)) :=
  Path.single (forwardStep .e3 (irrelevant (.mul xTerm yTerm)))

/-- E4 gives E3 by setting its second variable equal to its first. -/
def e4ToE3Path (xTerm : FreeMagmaTerm Variable) :
    Path .e4 xTerm (.mul xTerm xTerm) :=
  Path.single (forwardStep .e4 (irrelevant xTerm))

/-- E4 gives product idempotence at the instance `x*y`. -/
def e4ToE3722Path (xTerm yTerm : FreeMagmaTerm Variable) :
    Path .e4 (.mul xTerm yTerm)
      (.mul (.mul xTerm yTerm) (.mul xTerm yTerm)) :=
  Path.single (forwardStep .e4 (irrelevant (.mul xTerm yTerm)))

/-- The short E4 associativity derivation: contract `y*z` inside the right
input, then expand the root by `z`. -/
def e4AssociativityShort (xTerm yTerm zTerm : FreeMagmaTerm Variable) :
    Path .e4 (.mul xTerm (.mul yTerm zTerm))
      (.mul (.mul xTerm yTerm) zTerm) :=
  (Path.single (backwardStep .e4
    (replace4 yTerm zTerm yTerm yTerm) (.mulRight xTerm .hole))).append
  (Path.single (forwardStep .e4
    (replace4 (.mul xTerm yTerm) zTerm xTerm xTerm)))

/-- The longer E4 associativity derivation contracts the root first and then
performs two root expansions.  It is retained as data distinct from the short
path, with no comparison cell. -/
def e4AssociativityLong (xTerm yTerm zTerm : FreeMagmaTerm Variable) :
    Path .e4 (.mul xTerm (.mul yTerm zTerm))
      (.mul (.mul xTerm yTerm) zTerm) :=
  (Path.single (backwardStep .e4
    (replace4 xTerm (.mul yTerm zTerm) xTerm xTerm))).append
  ((Path.single (forwardStep .e4
    (replace4 xTerm yTerm xTerm xTerm))).append
  (Path.single (forwardStep .e4
    (replace4 (.mul xTerm yTerm) zTerm xTerm xTerm))))

/-- The short derivation contains exactly its two advertised rule instances. -/
theorem e4AssociativityShort_length
    (xTerm yTerm zTerm : FreeMagmaTerm Variable) :
    (e4AssociativityShort xTerm yTerm zTerm).length = 2 := rfl

/-- The long derivation contains exactly its three advertised rule instances. -/
theorem e4AssociativityLong_length
    (xTerm yTerm zTerm : FreeMagmaTerm Variable) :
    (e4AssociativityLong xTerm yTerm zTerm).length = 3 := rfl

/-- The two E4 associativity witnesses are distinct proof data, witnessed
already by their different numbers of generator occurrences. -/
theorem e4AssociativityShort_ne_long
    (xTerm yTerm zTerm : FreeMagmaTerm Variable) :
    e4AssociativityShort xTerm yTerm zTerm ≠
      e4AssociativityLong xTerm yTerm zTerm := by
  intro equalPaths
  have equalLengths := congrArg Path.length equalPaths
  have : (2 : Nat) = 3 := by
    simpa only [e4AssociativityShort_length, e4AssociativityLong_length] using
      equalLengths
  exact (by decide : (2 : Nat) ≠ 3) this

/-- E5 gives E3 by setting its first displayed multiplier equal to `x`. -/
def e5ToE3Path (xTerm : FreeMagmaTerm Variable) :
    Path .e5 xTerm (.mul xTerm xTerm) :=
  Path.single (forwardStep .e5 (irrelevant xTerm))

/-- E5 gives product idempotence at the instance `x*y`. -/
def e5ToE3722Path (xTerm yTerm : FreeMagmaTerm Variable) :
    Path .e5 (.mul xTerm yTerm)
      (.mul (.mul xTerm yTerm) (.mul xTerm yTerm)) :=
  Path.single (forwardStep .e5 (irrelevant (.mul xTerm yTerm)))

/-- The E5 associativity path contracts twice and expands once. -/
def e5AssociativityPath (xTerm yTerm zTerm : FreeMagmaTerm Variable) :
    Path .e5 (.mul xTerm (.mul yTerm zTerm))
      (.mul (.mul xTerm yTerm) zTerm) :=
  (Path.single (backwardStep .e5
    (replace4 (.mul yTerm zTerm) xTerm xTerm xTerm))).append
  ((Path.single (backwardStep .e5
    (replace4 zTerm yTerm xTerm xTerm))).append
  (Path.single (forwardStep .e5
    (replace4 zTerm (.mul xTerm yTerm) xTerm xTerm))))

/-- E46 makes all squares equal. -/
def e46ToE40Path (xTerm yTerm : FreeMagmaTerm Variable) :
    Path .e46 (.mul xTerm xTerm) (.mul yTerm yTerm) :=
  Path.single (forwardStep .e46 (replace4 xTerm xTerm yTerm yTerm))

/-- E46 gives commutativity by exchanging the two inputs. -/
def e46ToE43Path (xTerm yTerm : FreeMagmaTerm Variable) :
    Path .e46 (.mul xTerm yTerm) (.mul yTerm xTerm) :=
  Path.single (forwardStep .e46 (replace4 xTerm yTerm yTerm xTerm))

/-- E46 gives product idempotence by choosing the same product twice. -/
def e46ToE3722Path (xTerm yTerm : FreeMagmaTerm Variable) :
    Path .e46 (.mul xTerm yTerm)
      (.mul (.mul xTerm yTerm) (.mul xTerm yTerm)) :=
  Path.single (forwardStep .e46
    (replace4 xTerm yTerm (.mul xTerm yTerm) (.mul xTerm yTerm)))

private abbrev e46PeifferMiddle (xTerm yTerm zTerm : FreeMagmaTerm Variable) :
    FreeMagmaTerm Variable :=
  .mul (.mul xTerm yTerm) (.mul yTerm zTerm)

private abbrev e46PeifferTarget (xTerm yTerm zTerm : FreeMagmaTerm Variable) :
    FreeMagmaTerm Variable :=
  .mul (.mul yTerm xTerm) (.mul zTerm yTerm)

/-- First E46 Peiffer sibling: swap the left child, then the right child. -/
def e46AssociativityLeftThenRight
    (xTerm yTerm zTerm : FreeMagmaTerm Variable) :
    Path .e46 (.mul xTerm (.mul yTerm zTerm))
      (.mul (.mul xTerm yTerm) zTerm) :=
  (Path.single (forwardStep .e46
    (replace4 xTerm (.mul yTerm zTerm)
      (.mul xTerm yTerm) (.mul yTerm zTerm)))).append
  ((Path.single (forwardStep .e46
    (replace4 xTerm yTerm yTerm xTerm)
      (.mulLeft .hole (.mul yTerm zTerm)))).append
  ((Path.single (forwardStep .e46
    (replace4 yTerm zTerm zTerm yTerm)
      (.mulRight (.mul yTerm xTerm) .hole))).append
  (Path.single (forwardStep .e46
    (replace4 (.mul yTerm xTerm) (.mul zTerm yTerm)
      (.mul xTerm yTerm) zTerm)))))

/-- Second E46 Peiffer sibling: swap the right child, then the left child. -/
def e46AssociativityRightThenLeft
    (xTerm yTerm zTerm : FreeMagmaTerm Variable) :
    Path .e46 (.mul xTerm (.mul yTerm zTerm))
      (.mul (.mul xTerm yTerm) zTerm) :=
  (Path.single (forwardStep .e46
    (replace4 xTerm (.mul yTerm zTerm)
      (.mul xTerm yTerm) (.mul yTerm zTerm)))).append
  ((Path.single (forwardStep .e46
    (replace4 yTerm zTerm zTerm yTerm)
      (.mulRight (.mul xTerm yTerm) .hole))).append
  ((Path.single (forwardStep .e46
    (replace4 xTerm yTerm yTerm xTerm)
      (.mulLeft .hole (.mul zTerm yTerm)))).append
  (Path.single (forwardStep .e46
    (replace4 (.mul yTerm xTerm) (.mul zTerm yTerm)
      (.mul xTerm yTerm) zTerm)))))

/-- The left-first Peiffer sibling stores the root, left, right, root context
trace in that order. -/
theorem e46AssociativityLeftThenRight_trace
    (xTerm yTerm zTerm : FreeMagmaTerm Variable) :
    (e46AssociativityLeftThenRight xTerm yTerm zTerm).addressTrace =
      [[], [.left], [.right], []] := rfl

/-- The right-first sibling stores the two disjoint child addresses in the
opposite order. -/
theorem e46AssociativityRightThenLeft_trace
    (xTerm yTerm zTerm : FreeMagmaTerm Variable) :
    (e46AssociativityRightThenLeft xTerm yTerm zTerm).addressTrace =
      [[], [.right], [.left], []] := rfl

/-- The two E46 siblings are unequal proof data; no Peiffer/interchange filler
is inferred merely because their endpoints agree. -/
theorem e46Associativity_siblings_ne
    (xTerm yTerm zTerm : FreeMagmaTerm Variable) :
    e46AssociativityLeftThenRight xTerm yTerm zTerm ≠
      e46AssociativityRightThenLeft xTerm yTerm zTerm := by
  intro equalPaths
  have equalTraces := congrArg Path.addressTrace equalPaths
  have impossible :
      ([[], [.left], [.right], []] : List Address) =
        [[], [.right], [.left], []] := by
    simpa only [e46AssociativityLeftThenRight_trace,
      e46AssociativityRightThenLeft_trace] using equalTraces
  have distinct :
      ([[], [.left], [.right], []] : List Address) ≠
        [[], [.right], [.left], []] := by decide
  exact distinct impossible

/-! ## One named macro and exactly one declared comparison cell -/

/-- Named definitional shorthand for the short E4 associativity derivation.
It introduces no additional primitive equation. -/
def e4AssociativityMacro (xTerm yTerm zTerm : FreeMagmaTerm Variable) :
    Path .e4 (.mul xTerm (.mul yTerm zTerm))
      (.mul (.mul xTerm yTerm) zTerm) :=
  e4AssociativityShort xTerm yTerm zTerm

/-- A 2-cell is available only through this declared inventory.  The sole
constructor records macro definition expansion; parallel endpoints alone do
not manufacture a cell. -/
inductive DeclaredComparisonCell :
    {law : LawId} → {source target : FreeMagmaTerm Variable} →
      Path law source target → Path law source target → Type u where
  | e4MacroDefinition (xTerm yTerm zTerm : FreeMagmaTerm Variable) :
      DeclaredComparisonCell (e4AssociativityMacro xTerm yTerm zTerm)
        (e4AssociativityShort xTerm yTerm zTerm)

/-! ## Selected-panel derivability classification -/

/-- A source law derives a target law when there is a literal source-only path
between the target's canonical four-variable template endpoints. -/
def Derives (source target : LawId) : Prop :=
  Nonempty (Path source (schemaLeft target) (schemaRight target))

/-- Every law derives its own canonical template by one forward instance. -/
theorem derives_refl (law : LawId) : Derives law law := by
  cases law <;>
    exact ⟨Path.single (forwardStep _ (fun name => .var name))⟩

/-- The eleven explicit path families populate every selected nonreflexive
edge in Work 125. -/
theorem generalEdge_path_complete {source target : LawId}
    (edge : generalEdge source target = true) : Derives source target := by
  cases source <;> cases target <;> simp [generalEdge] at edge
  all_goals first
    | exact derives_refl _
    | exact ⟨e3ToE3722Path x y⟩
    | exact ⟨e4ToE3Path x⟩
    | exact ⟨e4ToE3722Path x y⟩
    | exact ⟨e4AssociativityShort x y z⟩
    | exact ⟨e5ToE3Path x⟩
    | exact ⟨e5ToE3722Path x y⟩
    | exact ⟨e5AssociativityPath x y z⟩
    | exact ⟨e46ToE40Path x y⟩
    | exact ⟨e46ToE43Path x y⟩
    | exact ⟨e46ToE3722Path x y⟩
    | exact ⟨e46AssociativityLeftThenRight x y z⟩

/-- Literal source-only derivations replay to unrestricted semantic
implications.  This is soundness, not a global equational completeness claim. -/
theorem derives_sound {source target : LawId} :
    Derives source target → UnrestrictedImplies source target := by
  rintro ⟨path⟩ algebra sourceHolds
  cases target with
  | e3 =>
      intro value
      simpa [schemaLeft, schemaRight, FreeMagmaTerm.evaluate] using
        path.sound algebra sourceHolds (fun _ => value)
  | e4 =>
      intro left right
      simpa [schemaLeft, schemaRight, FreeMagmaTerm.evaluate, fourTuple] using
        path.sound algebra sourceHolds (fourTuple left right left left)
  | e5 =>
      intro left right
      simpa [schemaLeft, schemaRight, FreeMagmaTerm.evaluate, fourTuple] using
        path.sound algebra sourceHolds (fourTuple left right left left)
  | e40 =>
      intro left right
      simpa [schemaLeft, schemaRight, FreeMagmaTerm.evaluate, fourTuple] using
        path.sound algebra sourceHolds (fourTuple left right left left)
  | e43 =>
      intro left right
      simpa [schemaLeft, schemaRight, FreeMagmaTerm.evaluate, fourTuple] using
        path.sound algebra sourceHolds (fourTuple left right left left)
  | e46 =>
      intro first second third fourth
      simpa [schemaLeft, schemaRight, FreeMagmaTerm.evaluate, fourTuple] using
        path.sound algebra sourceHolds (fourTuple first second third fourth)
  | e3722 =>
      intro left right
      simpa [schemaLeft, schemaRight, FreeMagmaTerm.evaluate, fourTuple] using
        path.sound algebra sourceHolds (fourTuple left right left left)
  | e4512 =>
      intro first second third
      simpa [schemaLeft, schemaRight, FreeMagmaTerm.evaluate, fourTuple] using
        path.sound algebra sourceHolds (fourTuple first second third third)

/-- Exact selected-panel classification: the source-only path surface has the
same 19 edges (including reflexivity) as Work 125's semantic matrix.  Negative
entries use semantic replay plus Work 125's finite separating profiles; this
does not assert Birkhoff completeness outside the named panel. -/
theorem derives_iff_generalEdge (source target : LawId) :
    Derives source target ↔ generalEdge source target = true := by
  constructor
  · intro derivation
    exact (unrestrictedImplies_iff_generalEdge source target).1
      (derives_sound derivation)
  · exact generalEdge_path_complete

/-! ## Ordinary countermodel obstructions to bounded-panel promotion -/

/-- The XOR-like ordinary magma simultaneously refutes promotion of
`E43→E3722` and `E4512→E3722`. -/
theorem xorLike_boundedEdge_obstruction :
    Holds (counterAlgebra .xorLike) .e43 ∧
      Holds (counterAlgebra .xorLike) .e4512 ∧
      ¬ Holds (counterAlgebra .xorLike) .e3722 := by
  constructor
  · exact (counterAlgebra_profile .xorLike .e43).2 rfl
  constructor
  · exact (counterAlgebra_profile .xorLike .e4512).2 rfl
  · intro holds
    have profile := (counterAlgebra_profile .xorLike .e3722).1 holds
    contradiction

/-- The idempotent-commutative ordinary magma refutes promotion of
`E43→E4512`. -/
theorem idempotentCommutative_boundedEdge_obstruction :
    Holds (counterAlgebra .idempotentCommutative) .e43 ∧
      ¬ Holds (counterAlgebra .idempotentCommutative) .e4512 := by
  constructor
  · exact (counterAlgebra_profile .idempotentCommutative .e43).2 rfl
  · intro holds
    have profile :=
      (counterAlgebra_profile .idempotentCommutative .e4512).1 holds
    contradiction

theorem noDerivation_e43_e3722 : ¬ Derives .e43 .e3722 := by
  rw [derives_iff_generalEdge]
  decide

theorem noDerivation_e43_e4512 : ¬ Derives .e43 .e4512 := by
  rw [derives_iff_generalEdge]
  decide

theorem noDerivation_e4512_e3722 : ¬ Derives .e4512 .e3722 := by
  rw [derives_iff_generalEdge]
  decide

/-! The Work-126 gate prints the declarations below. -/

#print axioms OneHoleContext.subterm_fill
#print axioms RuleStep.sound
#print axioms Path.sound
#print axioms e4AssociativityShort
#print axioms e4AssociativityLong
#print axioms e4AssociativityShort_ne_long
#print axioms e46AssociativityLeftThenRight
#print axioms e46AssociativityRightThenLeft
#print axioms e46AssociativityLeftThenRight_trace
#print axioms e46AssociativityRightThenLeft_trace
#print axioms e46Associativity_siblings_ne
#print axioms DeclaredComparisonCell.e4MacroDefinition
#print axioms derives_iff_generalEdge
#print axioms xorLike_boundedEdge_obstruction
#print axioms idempotentCommutative_boundedEdge_obstruction

end EnvLean.DimensionalEquational.ProofRelevantDerivations
