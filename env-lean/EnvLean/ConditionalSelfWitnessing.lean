import Mathlib.Data.List.Basic

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 137: conditional self-witnessing on exact path sets

An exact support inventory of canonical path words determines its pairwise
source witnesses from terminal reachability, provided that the terminal path
list reads exactly that reachability relation.  Work 137 instantiates the
source list with the contiguous-interval closure of its histories.  The path
hypothesis is explicit:
the branching control records two siblings which occur in one tree but are
not comparable.  A second finite control records that equality of pair
shadows does not certify equality of the full path inventory.
-/

namespace EnvLean.OperationFoldGeometry.ConditionalSelfWitnessing

universe u v

variable {α : Type u} {ε : Type v}

/-- Strict left-to-right occurrence order inside one path. -/
inductive Before (u v : α) : List α → Prop where
  | head {tail : List α} : v ∈ tail → Before u v (u :: tail)
  | tail {a : α} {tail : List α} :
      Before u v tail → Before u v (a :: tail)

theorem before_mem {p : List α} {u v : α} (h : Before u v p) :
    u ∈ p ∧ v ∈ p := by
  induction h with
  | head hv => exact ⟨List.Mem.head _, List.Mem.tail _ hv⟩
  | tail _ ih =>
      exact ⟨List.Mem.tail _ ih.1, List.Mem.tail _ ih.2⟩

/-- Two distinct members of a linearly ordered path occur in one strict order. -/
theorem mem_pair_ordered {p : List α} {u v : α} (hne : u ≠ v)
    (hu : u ∈ p) (hv : v ∈ p) :
    Before u v p ∨ Before v u p := by
  induction p with
  | nil => cases hu
  | cons a tail ih =>
      cases hu with
      | head =>
          cases hv with
          | head => exact (hne rfl).elim
          | tail _ hvTail => exact Or.inl (Before.head hvTail)
      | tail _ huTail =>
          cases hv with
          | head => exact Or.inr (Before.head huTail)
          | tail _ hvTail =>
              rcases ih huTail hvTail with huv | hvu
              · exact Or.inl (Before.tail huv)
              · exact Or.inr (Before.tail hvu)

/-- A source pair is witnessed by membership in one canonical path word. -/
def PairWitness (classes : ε → List α) (encodings : List ε)
    (u v : α) : Prop :=
  ∃ e ∈ encodings, u ∈ classes e ∧ v ∈ classes e

/-- Directed reachability as read from the order on the listed paths. -/
def ReachesOnPath (classes : ε → List α) (encodings : List ε)
    (u v : α) : Prop :=
  ∃ e ∈ encodings, Before u v (classes e)

def ComparableOnPaths (classes : ε → List α) (encodings : List ε)
    (u v : α) : Prop :=
  ReachesOnPath classes encodings u v ∨
    ReachesOnPath classes encodings v u

/-- Exactness of canonical encoding support; no multiplicity claim is made. -/
def PathSetExact (source terminal : List ε) : Prop :=
  ∀ e, e ∈ terminal ↔ e ∈ source

/-- The named terminal path scope reads exactly the supplied graph relation. -/
def ReadsReachability (classes : ε → List α) (terminal : List ε)
    (reach : α → α → Prop) : Prop :=
  ∀ u v, ReachesOnPath classes terminal u v ↔ reach u v

/-- Exact path support transports ordered source occurrence to reachability. -/
theorem conditional_ordered_self_witnessing
    (classes : ε → List α)
    {source terminal : List ε}
    (exact : PathSetExact source terminal)
    (reach : α → α → Prop)
    (reads : ReadsReachability classes terminal reach)
    (u v : α) :
    ReachesOnPath classes source u v ↔ reach u v := by
  constructor
  · rintro ⟨e, he, hbefore⟩
    exact (reads u v).mp ⟨e, (exact e).2 he, hbefore⟩
  · intro huv
    rcases (reads u v).mpr huv with ⟨e, he, hbefore⟩
    exact ⟨e, (exact e).1 he, hbefore⟩

theorem coDisplay_iff_pathComparable
    (classes : ε → List α) {encodings : List ε}
    {u v : α} (hne : u ≠ v) :
    PairWitness classes encodings u v ↔
      ComparableOnPaths classes encodings u v := by
  constructor
  · rintro ⟨e, he, hu, hv⟩
    rcases mem_pair_ordered hne hu hv with huv | hvu
    · exact Or.inl ⟨e, he, huv⟩
    · exact Or.inr ⟨e, he, hvu⟩
  · rintro (⟨e, he, huv⟩ | ⟨e, he, hvu⟩)
    · exact ⟨e, he, (before_mem huv).1, (before_mem huv).2⟩
    · exact ⟨e, he, (before_mem hvu).2, (before_mem hvu).1⟩

/--
Conditional self-witnessing.  On an exact path-set scope whose terminal paths
read `reach`, a distinct pair occurs in one source history exactly when its
two classes are comparable by terminal reachability.
-/
theorem conditional_self_witnessing
    (classes : ε → List α)
    {source terminal : List ε}
    (exact : PathSetExact source terminal)
    (reach : α → α → Prop)
    (reads : ReadsReachability classes terminal reach)
    {u v : α} (hne : u ≠ v) :
    PairWitness classes source u v ↔ reach u v ∨ reach v u := by
  constructor
  · rintro ⟨e, he, hu, hv⟩
    have displayed : PairWitness classes terminal u v :=
      ⟨e, (exact e).2 he, hu, hv⟩
    rcases (coDisplay_iff_pathComparable classes hne).mp displayed with
      huv | hvu
    · exact Or.inl ((reads u v).mp huv)
    · exact Or.inr ((reads v u).mp hvu)
  · rintro (huv | hvu)
    · rcases (reads u v).mpr huv with ⟨e, he, hbefore⟩
      exact ⟨e, (exact e).1 he, (before_mem hbefore).1,
        (before_mem hbefore).2⟩
    · rcases (reads v u).mpr hvu with ⟨e, he, hbefore⟩
      exact ⟨e, (exact e).1 he, (before_mem hbefore).2,
        (before_mem hbefore).1⟩

/-!
The executable Work-137 certificate uses canonical class-sequence tuples as
the encodings themselves.  This specialization makes that alignment literal:
path-set exactness compares path words after normalization, rather than abstract
source and terminal identifiers which merely happen to decode alike.
-/

def CanonicalPathSetExact (source terminal : List (List α)) : Prop :=
  ∀ path, path ∈ terminal ↔ path ∈ source

theorem conditional_self_witnessing_on_canonical_paths
    {source terminal : List (List α)}
    (exact : CanonicalPathSetExact source terminal)
    (reach : α → α → Prop)
    (reads : ReadsReachability (fun path => path) terminal reach)
    {u v : α} (hne : u ≠ v) :
    PairWitness (fun path => path) source u v ↔
      reach u v ∨ reach v u := by
  exact conditional_self_witnessing (fun path => path) exact reach reads hne

theorem conditional_ordered_self_witnessing_on_canonical_paths
    {source terminal : List (List α)}
    (exact : CanonicalPathSetExact source terminal)
    (reach : α → α → Prop)
    (reads : ReadsReachability (fun path => path) terminal reach)
    (u v : α) :
    ReachesOnPath (fun path => path) source u v ↔ reach u v := by
  exact conditional_ordered_self_witnessing
    (fun path => path) exact reach reads u v

/-! ## Branching-tree control -/

inductive BranchNode where
  | root
  | left
  | right
deriving DecidableEq, Repr

structure TreeHistory (α : Type u) where
  nodes : List α

def fork : TreeHistory BranchNode where
  nodes := [.root, .left, .right]

def TreeCoOccurs (tree : TreeHistory α) (u v : α) : Prop :=
  u ∈ tree.nodes ∧ v ∈ tree.nodes

inductive ForkReach : BranchNode → BranchNode → Prop where
  | root_left : ForkReach .root .left
  | root_right : ForkReach .root .right

def ComparableBy (reach : α → α → Prop) (u v : α) : Prop :=
  reach u v ∨ reach v u

/-- Siblings co-occur in a branching history without being comparable. -/
theorem fork_siblings_control :
    TreeCoOccurs fork .left .right ∧
      ¬ ComparableBy ForkReach .left .right := by
  constructor
  · exact ⟨List.Mem.tail _ (List.Mem.head _),
      List.Mem.tail _ (List.Mem.tail _ (List.Mem.head _))⟩
  · rintro (h | h) <;> cases h

/-! ## Pair-shadow converse control -/

inductive PairNode where
  | a
  | b
deriving DecidableEq, Repr

inductive PairEncoding where
  | long
  | singleton
deriving DecidableEq, Repr

def controlClasses : PairEncoding → List PairNode
  | .long => [.a, .b]
  | .singleton => [.a]

def controlSource : List PairEncoding := [.long]

def controlTerminal : List PairEncoding := [.long, .singleton]

theorem pairNode_mem_long (u : PairNode) :
    u ∈ controlClasses .long := by
  cases u with
  | a => exact List.Mem.head _
  | b => exact List.Mem.tail _ (List.Mem.head _)

/-- Adding the singleton path changes no entry of the pair shadow. -/
theorem control_pair_shadow_equal (u v : PairNode) :
    PairWitness controlClasses controlSource u v ↔
      PairWitness controlClasses controlTerminal u v := by
  constructor
  · intro _
    exact ⟨.long, List.Mem.head _, pairNode_mem_long u,
      pairNode_mem_long v⟩
  · intro _
    exact ⟨.long, List.Mem.head _, pairNode_mem_long u,
      pairNode_mem_long v⟩

/-- Equal pair shadows do not imply equality of the full path set. -/
theorem pair_shadow_does_not_force_pathSetExact :
    (∀ u v, PairWitness controlClasses controlSource u v ↔
      PairWitness controlClasses controlTerminal u v) ∧
      ¬ PathSetExact controlSource controlTerminal := by
  constructor
  · exact control_pair_shadow_equal
  · intro exact
    have terminalMember : PairEncoding.singleton ∈ controlTerminal :=
      List.Mem.tail _ (List.Mem.head _)
    have sourceMember : PairEncoding.singleton ∈ controlSource :=
      (exact .singleton).1 terminalMember
    cases sourceMember with
    | tail _ emptyMember => cases emptyMember

#print axioms conditional_self_witnessing
#print axioms conditional_self_witnessing_on_canonical_paths
#print axioms conditional_ordered_self_witnessing_on_canonical_paths
#print axioms fork_siblings_control
#print axioms pair_shadow_does_not_force_pathSetExact

end EnvLean.OperationFoldGeometry.ConditionalSelfWitnessing
