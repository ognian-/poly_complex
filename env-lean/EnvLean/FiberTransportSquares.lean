import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Fiber transport through squares

Every commuting square induces maps between corresponding fibers.  Those
maps are equivalences only when a unique-lift condition is supplied.  This
separates equation-level transport from a Cartesian square.
-/

namespace EnvLean.FiberTransportSquares

open Function

variable {A B S T : Type*}

def Fiber (q : A → S) (s : S) := {a : A // q a = s}

def fiberMap (q : A → S) (r : B → T) (f : A → B) (g : S → T)
    (commutes : ∀ a, r (f a) = g (q a)) (s : S) :
    Fiber q s → Fiber r (g s) := fun a =>
  ⟨f a.1, (commutes a.1).trans (congrArg g a.2)⟩

theorem fiberMap_injective
    (q : A → S) (r : B → T) (f : A → B) (g : S → T)
    (commutes : ∀ a, r (f a) = g (q a)) (injective : Injective f) (s : S) :
    Injective (fiberMap q r f g commutes s) := by
  intro left right equality
  apply Subtype.ext
  apply injective
  exact congrArg Subtype.val equality

theorem fiberMap_surjective_of_lift
    (q : A → S) (r : B → T) (f : A → B) (g : S → T)
    (commutes : ∀ a, r (f a) = g (q a)) (s : S)
    (lift : ∀ b, r b = g s → ∃ a, q a = s ∧ f a = b) :
    Surjective (fiberMap q r f g commutes s) := by
  intro b
  rcases lift b.1 b.2 with ⟨a, base, image⟩
  refine ⟨⟨a, base⟩, ?_⟩
  apply Subtype.ext
  exact image

def UniqueLiftAt (q : A → S) (r : B → T) (f : A → B) (g : S → T)
    (s : S) : Prop :=
  ∀ b, r b = g s → ∃! a, q a = s ∧ f a = b

/-- A unique-lift square gives an equivalence on the selected fiber. -/
noncomputable def fiberwiseEquiv_of_uniqueLift
    (q : A → S) (r : B → T) (f : A → B) (g : S → T)
    (commutes : ∀ a, r (f a) = g (q a)) (s : S)
    (unique : UniqueLiftAt q r f g s) : Fiber q s ≃ Fiber r (g s) := by
  apply Equiv.ofBijective (fiberMap q r f g commutes s)
  constructor
  · intro left right equality
    apply Subtype.ext
    have images : f left.1 = f right.1 := congrArg Subtype.val equality
    rcases unique (f left.1) ((commutes left.1).trans (congrArg g left.2)) with
      ⟨representative, _property, uniqueness⟩
    have leftEq : left.1 = representative :=
      uniqueness left.1 ⟨left.2, rfl⟩
    have rightEq : right.1 = representative :=
      uniqueness right.1 ⟨right.2, images.symm⟩
    exact leftEq.trans rightEq.symm
  · exact fiberMap_surjective_of_lift q r f g commutes s fun b base => by
      rcases unique b base with ⟨a, property, _uniqueness⟩
      exact ⟨a, property⟩

/-- Fiber transport respects composition of commuting squares. -/
theorem fiberMap_comp
    {C U : Type*} (q : A → S) (r : B → T) (u : C → U)
    (f : A → B) (h : B → C) (g : S → T) (k : T → U)
    (first : ∀ a, r (f a) = g (q a))
    (second : ∀ b, u (h b) = k (r b)) (s : S) (a : Fiber q s) :
    fiberMap r u h k second (g s) (fiberMap q r f g first s a) =
      fiberMap q u (h ∘ f) (k ∘ g)
        (fun x => (second (f x)).trans (congrArg k (first x))) s a := by
  apply Subtype.ext
  rfl

end EnvLean.FiberTransportSquares
