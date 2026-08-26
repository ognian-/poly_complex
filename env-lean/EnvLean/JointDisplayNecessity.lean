import Mathlib.Tactic.FinCases

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 136: pairwise witnesses do not determine joint display

The two four-face checkerboards of the octahedron `K_{2,2,2}` have the same
pair shadow, including the zero entries for incompatible same-slot choices,
but complementary triple support.  This is a finite theorem about source
witnesses.  It does not assert a sheaf condition, a simplicial realization,
or a semantic equality theorem.
-/

namespace EnvLean.DimensionalEquational.JointDisplayNecessity

inductive Slot where
  | A
  | B
  | C
deriving DecidableEq, Repr

structure Assignment where
  a : Bool
  b : Bool
  c : Bool
deriving DecidableEq, Repr

def coordinate : Assignment → Slot → Bool
  | row, .A => row.a
  | row, .B => row.b
  | row, .C => row.c

def evenCheckerboard : List Assignment :=
  [⟨false, false, false⟩, ⟨false, true, true⟩,
   ⟨true, false, true⟩, ⟨true, true, false⟩]

def oddCheckerboard : List Assignment :=
  [⟨false, false, true⟩, ⟨false, true, false⟩,
   ⟨true, false, false⟩, ⟨true, true, true⟩]

/-- A pair is witnessed when both coordinates occur in one source history. -/
def PairWitness (ensemble : List Assignment)
    (left right : Slot) (x y : Bool) : Bool :=
  ensemble.any fun row =>
    coordinate row left == x && coordinate row right == y

/-- A triple is witnessed only when all three values occur in one history. -/
def TripleWitness (ensemble : List Assignment)
    (x y z : Bool) : Bool :=
  ensemble.any fun row => row.a == x && row.b == y && row.c == z

theorem checkerboards_distinct : evenCheckerboard ≠ oddCheckerboard := by
  decide

/-- Every ordered slot/value pair has exactly the same existence shadow. -/
theorem pair_shadow_equal (left right : Slot) (x y : Bool) :
    PairWitness evenCheckerboard left right x y =
      PairWitness oddCheckerboard left right x y := by
  cases left <;> cases right <;> cases x <;> cases y <;> decide

/-- `000` is an even face and is absent from the odd checkerboard. -/
theorem zero_triple_separates :
    TripleWitness evenCheckerboard false false false = true ∧
      TripleWitness oddCheckerboard false false false = false := by
  decide

/-- The Work-136 obstruction: the pair-shadow map is not injective. -/
theorem pairShadow_not_injective :
    ∃ left right : List Assignment,
      left ≠ right ∧
      (∀ s t x y,
        PairWitness left s t x y = PairWitness right s t x y) ∧
      TripleWitness left false false false = true ∧
      TripleWitness right false false false = false := by
  refine ⟨evenCheckerboard, oddCheckerboard, checkerboards_distinct, ?_,
    zero_triple_separates.1, zero_triple_separates.2⟩
  intro s t x y
  exact pair_shadow_equal s t x y

#print axioms pairShadow_not_injective

end EnvLean.DimensionalEquational.JointDisplayNecessity
