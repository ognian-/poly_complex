import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Faithful common-interface reconstruction

Two bijective representation maps to the same interface determine a unique
interface-commuting adapter.  The adapter is bijective, canonical adapters
compose, and every interface-defined relation is preserved and reflected.
These theorems are representation-independent; Work 155 supplies three
separately typed finite instances.
-/

namespace EnvLean.FaithfulInterfaceReconstruction

open Function

variable {A B C S : Type*}

/-- The canonical adapter transports a representation point through the
inverse of the target representation's interface equivalence. -/
noncomputable def canonicalAdapter
    (qA : A → S) (qB : B → S) (bijectiveB : Bijective qB) : A → B :=
  (Equiv.ofBijective qB bijectiveB).symm ∘ qA

theorem canonicalAdapter_commutes
    (qA : A → S) (qB : B → S) (bijectiveB : Bijective qB) (value : A) :
    qB (canonicalAdapter qA qB bijectiveB value) = qA value := by
  change (Equiv.ofBijective qB bijectiveB)
      ((Equiv.ofBijective qB bijectiveB).symm (qA value)) = qA value
  exact (Equiv.ofBijective qB bijectiveB).apply_symm_apply (qA value)

/-- Injectivity of the target interface map makes the commuting adapter
unique. -/
theorem canonicalAdapter_unique
    (qA : A → S) (qB : B → S) (bijectiveB : Bijective qB)
    (candidate : A → B)
    (commutes : ∀ value, qB (candidate value) = qA value) :
    candidate = canonicalAdapter qA qB bijectiveB := by
  funext value
  apply bijectiveB.1
  rw [commutes]
  exact (canonicalAdapter_commutes qA qB bijectiveB value).symm

/-- If both released representations are faithful and exhaustive, their
canonical adapter is a bijection. -/
theorem canonicalAdapter_bijective
    (qA : A → S) (qB : B → S)
    (bijectiveA : Bijective qA) (bijectiveB : Bijective qB) :
    Bijective (canonicalAdapter qA qB bijectiveB) := by
  exact (Equiv.ofBijective qB bijectiveB).symm.bijective.comp bijectiveA

/-- Canonical adapters through a third faithful representation compose
exactly. -/
theorem canonicalAdapter_comp
    (qA : A → S) (qB : B → S) (qC : C → S)
    (bijectiveB : Bijective qB) (bijectiveC : Bijective qC) :
    canonicalAdapter qB qC bijectiveC ∘
        canonicalAdapter qA qB bijectiveB =
      canonicalAdapter qA qC bijectiveC := by
  funext value
  apply bijectiveC.1
  change qC (canonicalAdapter qB qC bijectiveC
      (canonicalAdapter qA qB bijectiveB value)) =
    qC (canonicalAdapter qA qC bijectiveC value)
  rw [canonicalAdapter_commutes qB qC bijectiveC]
  rw [canonicalAdapter_commutes qA qB bijectiveB]
  rw [canonicalAdapter_commutes qA qC bijectiveC]

theorem canonicalAdapter_self
    (qA : A → S) (bijectiveA : Bijective qA) :
    canonicalAdapter qA qA bijectiveA = id := by
  symm
  exact canonicalAdapter_unique qA qA bijectiveA id (fun _value => rfl)

theorem canonicalAdapter_inverse
    (qA : A → S) (qB : B → S)
    (bijectiveA : Bijective qA) (bijectiveB : Bijective qB) :
    canonicalAdapter qB qA bijectiveA ∘
        canonicalAdapter qA qB bijectiveB = id := by
  rw [canonicalAdapter_comp qA qB qA bijectiveB bijectiveA]
  exact canonicalAdapter_self qA bijectiveA

/-- Every binary relation defined on the retained interface is preserved and
reflected. -/
theorem interfaceRelation_preserved_reflected
    (qA : A → S) (qB : B → S) (bijectiveB : Bijective qB)
    (relation : S → S → Prop) (left right : A) :
    relation (qA left) (qA right) ↔
      relation
        (qB (canonicalAdapter qA qB bijectiveB left))
        (qB (canonicalAdapter qA qB bijectiveB right)) := by
  rw [canonicalAdapter_commutes qA qB bijectiveB]
  rw [canonicalAdapter_commutes qA qB bijectiveB]

/-- The same statement holds for an arbitrary arity and arbitrary predicate
on an interface-indexed family. -/
theorem interfaceFamily_preserved_reflected
    {I : Type*} (qA : A → S) (qB : B → S) (bijectiveB : Bijective qB)
    (predicate : (I → S) → Prop) (values : I → A) :
    predicate (fun index => qA (values index)) ↔
      predicate (fun index =>
        qB (canonicalAdapter qA qB bijectiveB (values index))) := by
  have pointwise :
      (fun index => qA (values index)) =
        (fun index => qB (canonicalAdapter qA qB bijectiveB (values index))) := by
    funext index
    exact (canonicalAdapter_commutes qA qB bijectiveB (values index)).symm
  rw [pointwise]

/-! ## Sharp nonfaithful controls -/

def parityProjection (value : Fin 16) : Fin 2 :=
  ⟨value.val % 2, Nat.mod_lt _ (by decide)⟩

theorem parityProjection_not_injective :
    ¬ Injective parityProjection := by
  intro injective
  have collision : parityProjection (0 : Fin 16) = parityProjection 2 := by
    decide
  have impossible := injective collision
  exact (by decide : (0 : Fin 16) ≠ 2) impossible

def eraseChart (value : Fin 18) : Fin 14 :=
  ⟨value.val % 14, Nat.mod_lt _ (by decide)⟩

theorem eraseChart_not_injective :
    ¬ Injective eraseChart := by
  intro injective
  have collision : eraseChart (0 : Fin 18) = eraseChart 14 := by
    decide
  have impossible := injective collision
  exact (by decide : (0 : Fin 18) ≠ 14) impossible

/-- A proved representation equality still does not create a separately
declared semantic higher cell. -/
inductive SemanticHigherCell : Type

theorem noSemanticHigherCell : IsEmpty SemanticHigherCell :=
  ⟨fun cell => nomatch cell⟩

end EnvLean.FaithfulInterfaceReconstruction
