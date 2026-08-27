import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Type-safe HDAG transfer

This file isolates two statements transferred from the HDAG papers.  The
exactness hierarchy is stated for multisets and their supports.  A separate
three-slot fixture proves that pairwise realization does not imply joint
realization.  The dependent-fiber, Cech, and indexed-family theorems used by
the executable adapter remain generic in their maps; no identification with
a partition--forest chain complex is made here.
-/

namespace EnvLean.HdagTypedTransfer

open Function

variable {α : Type*}

def ImageValid [DecidableEq α] (input expressed : Multiset α) : Prop :=
  ∀ value ∈ input, value ∈ expressed

def PathSetExact [DecidableEq α] (input expressed : Multiset α) : Prop :=
  input.toFinset = expressed.toFinset

def PathMultisetExact (input expressed : Multiset α) : Prop :=
  input = expressed

theorem pathMultisetExact_implies_pathSetExact [DecidableEq α]
    {input expressed : Multiset α}
    (exact : PathMultisetExact input expressed) :
    PathSetExact input expressed := by
  subst expressed
  rfl

theorem pathSetExact_implies_imageValid [DecidableEq α]
    {input expressed : Multiset α}
    (exact : PathSetExact input expressed) :
    ImageValid input expressed := by
  intro value member
  have inSupport : value ∈ input.toFinset := by
    simpa using member
  rw [exact] at inSupport
  simpa using inSupport

inductive Slot where
  | x
  | y
  | z
  deriving DecidableEq, Repr

def pairRealized : Slot → Slot → Prop
  | Slot.x, Slot.y | Slot.y, Slot.x => True
  | Slot.y, Slot.z | Slot.z, Slot.y => True
  | Slot.x, Slot.z | Slot.z, Slot.x => True
  | _, _ => False

def jointRealized : Prop := False

theorem coherenceObstruction :
    pairRealized Slot.x Slot.y ∧
    pairRealized Slot.y Slot.z ∧
    pairRealized Slot.x Slot.z ∧
    ¬jointRealized := by
  simp [pairRealized, jointRealized]

theorem lossyNotFaithful {R S : Type*} (q : R → S) {left right : R}
    (distinct : left ≠ right) (collision : q left = q right) :
    ¬Bijective q := by
  intro faithful
  exact distinct (faithful.1 collision)

end EnvLean.HdagTypedTransfer

#print axioms EnvLean.HdagTypedTransfer.pathMultisetExact_implies_pathSetExact
#print axioms EnvLean.HdagTypedTransfer.pathSetExact_implies_imageValid
#print axioms EnvLean.HdagTypedTransfer.coherenceObstruction
#print axioms EnvLean.HdagTypedTransfer.lossyNotFaithful
