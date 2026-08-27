import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Exact-first promotion kernel

The only required datum is a typed total release.  Sections, product
coordinates, squares, comparison cells, metrics, indexed families, and group
actions are added independently.  No theorem below infers an optional layer
from another optional layer.
-/

namespace EnvLean.ExactFirstPromotion

open Function

universe u v w x

structure Release (R : Type u) (S : Type v) where
  map : R → S

namespace Release

variable {R : Type u} {S : Type v}

def Fiber (q : Release R S) (s : S) := {r : R // q.map r = s}

def dependentFiberEquiv (q : Release R S) :
    R ≃ (s : S) × q.Fiber s where
  toFun r := ⟨q.map r, ⟨r, rfl⟩⟩
  invFun point := point.2.1
  left_inv _ := rfl
  right_inv point := by
    rcases point with ⟨s, ⟨r, equality⟩⟩
    subst s
    rfl

structure Section (q : Release R S) where
  choose : S → R
  right_inverse : RightInverse choose q.map

def Section.Core {q : Release R S} (sec : q.Section) : Set R :=
  Set.range sec.choose

def coreEquiv {q : Release R S} (sec : q.Section) :
    S ≃ sec.Core where
  toFun s := ⟨sec.choose s, ⟨s, rfl⟩⟩
  invFun r := q.map r.1
  left_inv s := sec.right_inverse s
  right_inv r := by
    rcases r with ⟨r, ⟨s, equality⟩⟩
    subst r
    apply Subtype.ext
    simp [sec.right_inverse s]

structure ProductCoordinates (q : Release R S) (D : Type w) where
  encode : R ≃ S × D
  release_fst : ∀ r, q.map r = (encode r).1

def splitSection {q : Release R S} {D : Type w}
    (coordinates : q.ProductCoordinates D) (defect : D) : q.Section where
  choose s := coordinates.encode.symm (s, defect)
  right_inverse s := by
    rw [coordinates.release_fst]
    simp

def splitFiberEquiv {q : Release R S} {D : Type w}
    (coordinates : q.ProductCoordinates D) (s : S) : q.Fiber s ≃ D where
  toFun r := (coordinates.encode r.1).2
  invFun defect := ⟨coordinates.encode.symm (s, defect), by
    rw [coordinates.release_fst]
    simp⟩
  left_inv r := by
    apply Subtype.ext
    apply coordinates.encode.injective
    rw [Equiv.apply_symm_apply]
    apply Prod.ext
    · exact ((coordinates.release_fst r.1).symm.trans r.2).symm
    · rfl
  right_inv defect := by
    simp

end Release

structure Square {R : Type u} {S : Type v} {R' : Type w} {S' : Type x}
    (q : Release R S) (q' : Release R' S') where
  sourceMap : R → R'
  baseMap : S → S'
  commutes : ∀ r, q'.map (sourceMap r) = baseMap (q.map r)

namespace Square

variable {R : Type u} {S : Type v} {R' : Type w} {S' : Type x}
variable {R'' : Type*} {S'' : Type*}
variable {q : Release R S} {q' : Release R' S'} {q'' : Release R'' S''}

def fiberMap (square : Square q q') (s : S) :
    q.Fiber s → q'.Fiber (square.baseMap s) :=
  fun r => ⟨square.sourceMap r.1, by
    rw [square.commutes, r.2]⟩

def comp (second : Square q' q'') (first : Square q q') : Square q q'' where
  sourceMap := second.sourceMap ∘ first.sourceMap
  baseMap := second.baseMap ∘ first.baseMap
  commutes r := by
    simp only [Function.comp_apply]
    rw [second.commutes, first.commutes]

theorem fiberMap_comp (second : Square q' q'') (first : Square q q')
    (s : S) (r : q.Fiber s) :
    (second.comp first).fiberMap s r =
      second.fiberMap (first.baseMap s) (first.fiberMap s r) := by
  rfl

end Square

namespace Release

variable {R : Type u} {S : Type v}

structure KernelPair (q : Release R S) where
  left : R
  right : R
  sameFiber : q.map left = q.map right

structure Cech2 (q : Release R S) where
  a0 : R
  a1 : R
  a2 : R
  edge01 : q.map a0 = q.map a1
  edge12 : q.map a1 = q.map a2

def Cech2.directEdge {q : Release R S} (cell : q.Cech2) : q.KernelPair where
  left := cell.a0
  right := cell.a2
  sameFiber := cell.edge01.trans cell.edge12

theorem Cech2.direct_is_kernel_pair {q : Release R S} (cell : q.Cech2) :
    q.map cell.directEdge.left = q.map cell.directEdge.right :=
  cell.directEdge.sameFiber

end Release

def Nonexpanding {A B : Type*} (dA : A → A → Nat) (dB : B → B → Nat)
    (f : A → B) : Prop :=
  ∀ left right, dB (f left) (f right) ≤ dA left right

theorem section_distance_lower_bound {R S : Type*}
    (q : Release R S) (sigma : S → R) (dR : R → R → Nat)
    (dS : S → S → Nat) (rightInverse : RightInverse sigma q.map)
    (releaseNonexpanding : Nonexpanding dR dS q.map) (left right : S) :
    dS left right ≤ dR (sigma left) (sigma right) := by
  simpa [rightInverse left, rightInverse right] using
    releaseNonexpanding (sigma left) (sigma right)

def mapFamily {I R S : Type*} (q : R → S) (family : I → R) : I → S :=
  fun index => q (family index)

def reindex {I J R : Type*} (equivalence : J ≃ I) (family : I → R) : J → R :=
  fun index => family (equivalence index)

theorem mapFamily_reindex {I J R S : Type*} (q : R → S)
    (equivalence : J ≃ I) (family : I → R) :
    mapFamily q (reindex equivalence family) =
      reindex equivalence (mapFamily q family) := by
  rfl

def IsFixed {G X : Type*} (action : G → X → X) (choice : X) : Prop :=
  ∀ g, action g choice = choice

theorem noInvariantChoice_of_noFixed {G X : Type*} (action : G → X → X)
    (noFixed : ∀ choice, ¬IsFixed action choice) :
    ¬∃ choice, IsFixed action choice := by
  rintro ⟨choice, fixed⟩
  exact noFixed choice fixed

inductive WitnessSlot where
  | x
  | y
  | z
  deriving DecidableEq, Repr

def pairWitnessed : WitnessSlot → WitnessSlot → Prop
  | WitnessSlot.x, WitnessSlot.y | WitnessSlot.y, WitnessSlot.x => True
  | WitnessSlot.y, WitnessSlot.z | WitnessSlot.z, WitnessSlot.y => True
  | WitnessSlot.x, WitnessSlot.z | WitnessSlot.z, WitnessSlot.x => True
  | _, _ => False

def jointWitnessed : Prop := False

theorem pairwiseWithoutJoint :
    pairWitnessed WitnessSlot.x WitnessSlot.y ∧
    pairWitnessed WitnessSlot.y WitnessSlot.z ∧
    pairWitnessed WitnessSlot.x WitnessSlot.z ∧
    ¬jointWitnessed := by
  simp [pairWitnessed, jointWitnessed]

end EnvLean.ExactFirstPromotion

#print axioms EnvLean.ExactFirstPromotion.Release.dependentFiberEquiv
#print axioms EnvLean.ExactFirstPromotion.Release.coreEquiv
#print axioms EnvLean.ExactFirstPromotion.Release.splitFiberEquiv
#print axioms EnvLean.ExactFirstPromotion.Square.fiberMap_comp
#print axioms EnvLean.ExactFirstPromotion.Release.Cech2.direct_is_kernel_pair
#print axioms EnvLean.ExactFirstPromotion.section_distance_lower_bound
#print axioms EnvLean.ExactFirstPromotion.mapFamily_reindex
#print axioms EnvLean.ExactFirstPromotion.noInvariantChoice_of_noFixed
#print axioms EnvLean.ExactFirstPromotion.pairwiseWithoutJoint
