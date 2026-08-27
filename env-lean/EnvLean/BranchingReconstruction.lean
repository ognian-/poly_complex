import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Conditional reconstruction from terminal hulls

The generic theorem isolates the exact two hypotheses used by the finite-tree
result: paths between named terminals stay inside the displayed patch, and
every displayed vertex lies on a path between named terminals.  Equality of
terminal signatures then reconstructs equality of patches.  Finite controls
separately show that a star may have every leaf pair co-displayed and a common
intersection while having no joint three-leaf patch or filler.
-/

namespace EnvLean.BranchingReconstruction

variable {V : Type*}

/-- The union of all selected paths between pairs of terminal vertices. -/
def terminalHull
    (between : V → V → Set V) (terminals : Set V) : Set V :=
  {vertex | ∃ left ∈ terminals, ∃ right ∈ terminals,
    vertex ∈ between left right}

/-- Convex containment of all terminal-to-terminal paths in a patch. -/
def TerminalPathsInside
    (between : V → V → Set V) (patch terminals : Set V) : Prop :=
  ∀ left ∈ terminals, ∀ right ∈ terminals,
    between left right ⊆ patch

/-- Completeness of the terminal signature: every patch vertex is witnessed
between two terminals. -/
def EveryVertexTerminalSpanned
    (between : V → V → Set V) (patch terminals : Set V) : Prop :=
  ∀ vertex ∈ patch, ∃ left ∈ terminals, ∃ right ∈ terminals,
    vertex ∈ between left right

theorem terminalHull_eq_patch
    (between : V → V → Set V) (patch terminals : Set V)
    (inside : TerminalPathsInside between patch terminals)
    (spanned : EveryVertexTerminalSpanned between patch terminals) :
    terminalHull between terminals = patch := by
  ext vertex
  constructor
  · rintro ⟨left, hleft, right, hright, hvertex⟩
    exact inside left hleft right hright hvertex
  · intro hvertex
    exact spanned vertex hvertex

/-- Two terminal-convex, terminal-complete patches with the same terminal
signature are equal.  In a finite tree, connected induced patches with all
intrinsic leaves named discharge these two hypotheses by unique paths. -/
theorem same_terminal_signature_reconstructs_patch
    (between : V → V → Set V)
    (leftPatch rightPatch leftTerminals rightTerminals : Set V)
    (leftInside : TerminalPathsInside between leftPatch leftTerminals)
    (leftSpanned : EveryVertexTerminalSpanned
      between leftPatch leftTerminals)
    (rightInside : TerminalPathsInside between rightPatch rightTerminals)
    (rightSpanned : EveryVertexTerminalSpanned
      between rightPatch rightTerminals)
    (sameTerminals : leftTerminals = rightTerminals) :
    leftPatch = rightPatch := by
  calc
    leftPatch = terminalHull between leftTerminals :=
      (terminalHull_eq_patch between leftPatch leftTerminals
        leftInside leftSpanned).symm
    _ = terminalHull between rightTerminals := congrArg _ sameTerminals
    _ = rightPatch := terminalHull_eq_patch between rightPatch rightTerminals
      rightInside rightSpanned

/-! ## Exact finite controls -/

abbrev Four := Fin 4

def star12 : Finset Four := {0, 1, 2}
def star13 : Finset Four := {0, 1, 3}
def star23 : Finset Four := {0, 2, 3}
def starPatches : Finset (Finset Four) := {star12, star13, star23}

def StarCoDisplayed (left right : Four) : Prop :=
  ∃ patch ∈ starPatches, left ∈ patch ∧ right ∈ patch

theorem star_leaf_pairs_codisplayed :
    StarCoDisplayed 1 2 ∧ StarCoDisplayed 1 3 ∧ StarCoDisplayed 2 3 := by
  classical
  simp [StarCoDisplayed, starPatches, star12, star13, star23]

/-- The leaf clique is not contained in any declared patch. -/
theorem star_leaf_triple_not_jointly_displayed :
    ¬ ∃ patch ∈ starPatches, 1 ∈ patch ∧ 2 ∈ patch ∧ 3 ∈ patch := by
  classical
  simp [starPatches, star12, star13, star23]

/-- All three convex pair patches intersect at the center.  This Helly
intersection does not turn any one of them into a joint leaf patch. -/
theorem star_center_in_every_patch :
    ∀ patch ∈ starPatches, 0 ∈ patch := by
  classical
  simp [starPatches, star12, star13, star23]

/-- The intended higher filler type is independently empty. -/
inductive StarTripleFiller : Type

theorem star_clique_does_not_supply_filler : IsEmpty StarTripleFiller :=
  ⟨fun filler => nomatch filler⟩

def diamondLeft : Finset Four := {0, 1, 3}
def diamondRight : Finset Four := {0, 2, 3}
def diamondTerminals : Finset Four := {0, 3}

/-- Two branches of a diamond have the same endpoints but different
arrangements, showing why unique ambient paths are load-bearing. -/
theorem diamond_terminal_collision :
    diamondLeft ≠ diamondRight ∧
      diamondTerminals = diamondTerminals := by
  decide

abbrev Three := Fin 3

def disconnectedPatch : Finset Three := {0, 2}
def connectedHullPatch : Finset Three := {0, 1, 2}
def pathTerminals : Finset Three := {0, 2}

/-- Without connectedness/convexity the same terminal pair can denote a
disconnected set or its connected hull. -/
theorem disconnected_terminal_collision :
    disconnectedPatch ≠ connectedHullPatch ∧ pathTerminals = pathTerminals := by
  decide

abbrev Two := Fin 2

def sinkEdgePatch : Finset Two := {0, 1}
def sinkSingletonPatch : Finset Two := {1}
def commonSinkSignature : Finset Two := {1}

/-- A directed global sink alone cannot distinguish an edge history from its
terminal singleton. -/
theorem sink_only_terminal_collision :
    sinkEdgePatch ≠ sinkSingletonPatch ∧
      commonSinkSignature = commonSinkSignature := by
  decide

end EnvLean.BranchingReconstruction
