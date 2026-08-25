import EnvLean.ProofRelevantLocalizationFunctor
import Mathlib.CategoryTheory.NatIso

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 118: proof-relevant change of tree--cotree choice

For two selected choice sections `q` and `r`, the Work-117 comparison
functors have the same object assignment but different generator roofs.  At
each literal object the explicit word

`contract(q); expand(r)`

is an isomorphism between their images.  This file proves that these words
form a natural isomorphism.  The selected isomorphisms satisfy identity,
reversal, and cocycle laws as equalities of natural isomorphisms, before
passing to connected components.  Their component shadow is the
choice-independent Work-117 comparison `c`.

No uniqueness among all possible natural isomorphisms, contractibility of a
functor groupoid, automorphism-natural choice section, higher modification,
or global globular coherence theorem is asserted.
-/

namespace EnvLean.ProofRelevantChoiceCoherence

open CategoryTheory
open EnvLean.ArithmeticMacroball
open EnvLean.MorseLocalizedClassification
open EnvLean.ComponentModuliComparison
open EnvLean.ProofRelevantLocalizationFunctor

universe u v

/-! These elementary cancellation lemmas keep the proof-relevant words
visible while avoiding any appeal to a quotient beyond the target free
groupoid's declared inverse laws. -/

private theorem changeWord_hom_inv
    {C : Type u} [Groupoid.{v} C] {original normal : C}
    (left right : original ⟶ normal) :
    (left ≫ Groupoid.inv right) ≫
      (right ≫ Groupoid.inv left) = 𝟙 original := by
  rw [Category.assoc]
  rw [← Category.assoc (Groupoid.inv right) right]
  rw [Groupoid.inv_comp, Category.id_comp]
  exact Groupoid.comp_inv left

private theorem changeWord_trans
    {C : Type u} [Groupoid.{v} C] {original normal : C}
    (first second third : original ⟶ normal) :
    (first ≫ Groupoid.inv second) ≫
      (second ≫ Groupoid.inv third) =
    first ≫ Groupoid.inv third := by
  rw [Category.assoc]
  rw [← Category.assoc (Groupoid.inv second) second]
  rw [Groupoid.inv_comp, Category.id_comp]

private theorem changeWord_conjugate
    {C : Type u} [Groupoid.{v} C]
    {original₁ original₂ normal₁ normal₂ : C}
    (left₁ right₁ : original₁ ⟶ normal₁)
    (left₂ right₂ : original₂ ⟶ normal₂)
    (transport : normal₁ ⟶ normal₂) :
    (right₁ ≫ Groupoid.inv left₁) ≫
        (left₁ ≫ transport ≫ Groupoid.inv left₂) ≫
      (left₂ ≫ Groupoid.inv right₂) =
    right₁ ≫ transport ≫ Groupoid.inv right₂ := by
  simp [Category.assoc]

/-! ## Explicit objectwise change-of-choice words -/

/-- The forward change-of-choice word at one literal object. -/
noncomputable def choiceChangeHom
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (literalToMorseFunctor
      presentation Choice choiceExists left).obj object ⟶
    (literalToMorseFunctor
      presentation Choice choiceExists right).obj object :=
  morseContraction
      (SelectedSemanticMorseFamily Choice choiceExists)
      (presentation.semantic.sphere object.as.object)
      (left (presentation.semantic.sphere object.as.object)) ≫
    Groupoid.inv (morseContraction
      (SelectedSemanticMorseFamily Choice choiceExists)
      (presentation.semantic.sphere object.as.object)
      (right (presentation.semantic.sphere object.as.object)))

/-- The explicit inverse word, with the two selections exchanged. -/
noncomputable def choiceChangeInv
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (literalToMorseFunctor
      presentation Choice choiceExists right).obj object ⟶
    (literalToMorseFunctor
      presentation Choice choiceExists left).obj object :=
  morseContraction
      (SelectedSemanticMorseFamily Choice choiceExists)
      (presentation.semantic.sphere object.as.object)
      (right (presentation.semantic.sphere object.as.object)) ≫
    Groupoid.inv (morseContraction
      (SelectedSemanticMorseFamily Choice choiceExists)
      (presentation.semantic.sphere object.as.object)
      (left (presentation.semantic.sphere object.as.object)))

/-- The change word and its reversed word form an actual target-groupoid
isomorphism. -/
noncomputable def choiceChangeObjectIso
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (literalToMorseFunctor
      presentation Choice choiceExists left).obj object ≅
    (literalToMorseFunctor
      presentation Choice choiceExists right).obj object where
  hom := choiceChangeHom
    presentation Choice choiceExists left right object
  inv := choiceChangeInv
    presentation Choice choiceExists left right object
  hom_inv_id := by
    apply changeWord_hom_inv
  inv_hom_id := by
    apply changeWord_hom_inv

@[simp] theorem choiceChangeObjectIso_hom
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (choiceChangeObjectIso
      presentation Choice choiceExists left right object).hom =
      choiceChangeHom
        presentation Choice choiceExists left right object := by
  rfl

@[simp] theorem choiceChangeObjectIso_inv
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (choiceChangeObjectIso
      presentation Choice choiceExists left right object).inv =
      choiceChangeInv
        presentation Choice choiceExists left right object := by
  rfl

/-! ## Naturality from the free-groupoid universal property -/

/-- Conjugate the left-choice functor by the explicit objectwise words, with
the right-choice object assignment fixed definitionally. -/
noncomputable def choiceConjugateFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere) :
    LiteralPathGroupoid presentation ⥤
      MorsePathGroupoid (SelectedSemanticMorseFamily Choice choiceExists) :=
  (literalToMorseFunctor
      presentation Choice choiceExists left).copyObj
    (literalToMorseFunctor
      presentation Choice choiceExists right).obj
    (choiceChangeObjectIso
      presentation Choice choiceExists left right)

/-- Conjugation changes the selected roof from `left` to `right` on every
typed literal generator. -/
theorem choiceConjugateFunctor_on_generator
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere)
    {source target : Literal}
    (generator : presentation.Generator source target) :
    (choiceConjugateFunctor
      presentation Choice choiceExists left right).map
        ((Quiver.FreeGroupoid.of (LiteralVertex presentation)).map generator) =
      literalGeneratorMorseRoof
        presentation Choice choiceExists right generator := by
  change
    (choiceChangeObjectIso
        presentation Choice choiceExists left right
        ((Quiver.FreeGroupoid.of
          (LiteralVertex presentation)).obj ⟨source⟩)).inv ≫
      (literalToMorseFunctor
        presentation Choice choiceExists left).map
        ((Quiver.FreeGroupoid.of
          (LiteralVertex presentation)).map generator) ≫
      (choiceChangeObjectIso
        presentation Choice choiceExists left right
        ((Quiver.FreeGroupoid.of
          (LiteralVertex presentation)).obj ⟨target⟩)).hom =
      literalGeneratorMorseRoof
        presentation Choice choiceExists right generator
  rw [literalToMorseFunctor_on_generator]
  exact changeWord_conjugate
    (morseContraction
      (SelectedSemanticMorseFamily Choice choiceExists)
      (presentation.semantic.sphere source)
      (left (presentation.semantic.sphere source)))
    (morseContraction
      (SelectedSemanticMorseFamily Choice choiceExists)
      (presentation.semantic.sphere source)
      (right (presentation.semantic.sphere source)))
    (morseContraction
      (SelectedSemanticMorseFamily Choice choiceExists)
      (presentation.semantic.sphere target)
      (left (presentation.semantic.sphere target)))
    (morseContraction
      (SelectedSemanticMorseFamily Choice choiceExists)
      (presentation.semantic.sphere target)
      (right (presentation.semantic.sphere target)))
    (eqToHom (generator_normalObject_eq
      presentation Choice choiceExists generator))

/-- By uniqueness of the universal lift, conjugating the left-choice functor
is exactly the right-choice functor. -/
theorem choiceConjugateFunctor_eq
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere) :
    choiceConjugateFunctor presentation Choice choiceExists left right =
      literalToMorseFunctor presentation Choice choiceExists right := by
  apply Quiver.FreeGroupoid.lift_unique
    (literalToMorsePrefunctor
      presentation Choice choiceExists right)
  refine Prefunctor.ext
    (F := Quiver.FreeGroupoid.of (LiteralVertex presentation) ⋙q
      (choiceConjugateFunctor
        presentation Choice choiceExists left right).toPrefunctor)
    (G := literalToMorsePrefunctor
      presentation Choice choiceExists right)
    (fun _ => rfl) ?_
  intro source target generator
  change
    (choiceConjugateFunctor
      presentation Choice choiceExists left right).map
        ((Quiver.FreeGroupoid.of
          (LiteralVertex presentation)).map generator) =
      literalGeneratorMorseRoof
        presentation Choice choiceExists right generator
  exact choiceConjugateFunctor_on_generator
    presentation Choice choiceExists left right generator

/-- The equality of conjugated and right-choice functors has the expected
map equation without residual object transports, since their object maps are
definitionally the same. -/
theorem choiceConjugateFunctor_map
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere)
    {source target : LiteralPathGroupoid presentation}
    (path : source ⟶ target) :
    (choiceConjugateFunctor
        presentation Choice choiceExists left right).map path =
      (literalToMorseFunctor
        presentation Choice choiceExists right).map path := by
  exact eq_of_heq (Functor.hcongr_hom
    (choiceConjugateFunctor_eq
      presentation Choice choiceExists left right) path)

/-- Naturality holds for every free-groupoid path, not only for the finite
executable representative panel. -/
theorem choiceChange_naturality
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere)
    {source target : LiteralPathGroupoid presentation}
    (path : source ⟶ target) :
    (literalToMorseFunctor
        presentation Choice choiceExists left).map path ≫
      (choiceChangeObjectIso
        presentation Choice choiceExists left right target).hom =
    (choiceChangeObjectIso
        presentation Choice choiceExists left right source).hom ≫
      (literalToMorseFunctor
        presentation Choice choiceExists right).map path := by
  have mapEquality := choiceConjugateFunctor_map
    presentation Choice choiceExists left right path
  change
    (choiceChangeObjectIso
        presentation Choice choiceExists left right source).inv ≫
      (literalToMorseFunctor
        presentation Choice choiceExists left).map path ≫
      (choiceChangeObjectIso
        presentation Choice choiceExists left right target).hom =
    (literalToMorseFunctor
      presentation Choice choiceExists right).map path at mapEquality
  calc
    (literalToMorseFunctor
        presentation Choice choiceExists left).map path ≫
        (choiceChangeObjectIso
          presentation Choice choiceExists left right target).hom =
      ((choiceChangeObjectIso
          presentation Choice choiceExists left right source).hom ≫
        (choiceChangeObjectIso
          presentation Choice choiceExists left right source).inv) ≫
          (literalToMorseFunctor
          presentation Choice choiceExists left).map path ≫
        (choiceChangeObjectIso
          presentation Choice choiceExists left right target).hom := by
            rw [(choiceChangeObjectIso
              presentation Choice choiceExists left right source).hom_inv_id]
            simp
    _ = (choiceChangeObjectIso
          presentation Choice choiceExists left right source).hom ≫
        ((choiceChangeObjectIso
            presentation Choice choiceExists left right source).inv ≫
          (literalToMorseFunctor
            presentation Choice choiceExists left).map path ≫
          (choiceChangeObjectIso
            presentation Choice choiceExists left right target).hom) := by
          simp only [Category.assoc]
    _ = (choiceChangeObjectIso
          presentation Choice choiceExists left right source).hom ≫
        (literalToMorseFunctor
          presentation Choice choiceExists right).map path := by
          rw [mapEquality]

/-! ## The coherent natural isomorphism -/

/-- The chosen proof-relevant comparison between two fixed-choice Work-117
functors. -/
noncomputable def choiceChangeNatIso
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere) :
    literalToMorseFunctor presentation Choice choiceExists left ≅
      literalToMorseFunctor presentation Choice choiceExists right :=
  NatIso.ofComponents
    (choiceChangeObjectIso
      presentation Choice choiceExists left right)
    (choiceChange_naturality
      presentation Choice choiceExists left right)

/-- The natural isomorphism component is definitionally the explicit
`contract(left); expand(right)` word. -/
@[simp] theorem choiceChangeNatIso_hom_app
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (choiceChangeNatIso
      presentation Choice choiceExists left right).hom.app object =
      choiceChangeHom
        presentation Choice choiceExists left right object := by
  rfl

/-- Choosing the same section gives the identity natural isomorphism. -/
theorem choiceChangeNatIso_identity
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selected : ∀ sphere, Choice sphere) :
    choiceChangeNatIso
        presentation Choice choiceExists selected selected =
      Iso.refl (literalToMorseFunctor
        presentation Choice choiceExists selected) := by
  apply Iso.ext
  apply NatTrans.ext
  funext object
  apply Groupoid.comp_inv

/-- Reversing the comparison exchanges the two choice sections. -/
theorem choiceChangeNatIso_reversal
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere) :
    (choiceChangeNatIso
        presentation Choice choiceExists left right).symm =
      choiceChangeNatIso
        presentation Choice choiceExists right left := by
  apply Iso.ext
  apply NatTrans.ext
  funext object
  rfl

/-- The selected comparisons satisfy the strict cocycle law as bundled
natural isomorphisms. -/
theorem choiceChangeNatIso_cocycle
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (first second third : ∀ sphere, Choice sphere) :
    choiceChangeNatIso
        presentation Choice choiceExists first second ≪≫
      choiceChangeNatIso
        presentation Choice choiceExists second third =
      choiceChangeNatIso
        presentation Choice choiceExists first third := by
  apply Iso.ext
  apply NatTrans.ext
  funext object
  apply changeWord_trans

/-! ## Compatibility with the frozen component comparison -/

/-- All selected Work-117 functors have the same actual categorical
connected-components map after transport to the frozen quotients. -/
theorem literalFunctorPi0_choice_independent
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere) :
    literalFunctorPi0 presentation Choice choiceExists left =
      literalFunctorPi0 presentation Choice choiceExists right := by
  rw [literalFunctorPi0_eq_c, literalFunctorPi0_eq_c]

end EnvLean.ProofRelevantChoiceCoherence

#print axioms
  EnvLean.ProofRelevantChoiceCoherence.choiceConjugateFunctor_eq
#print axioms
  EnvLean.ProofRelevantChoiceCoherence.choiceChange_naturality
#print axioms
  EnvLean.ProofRelevantChoiceCoherence.choiceChangeNatIso_identity
#print axioms
  EnvLean.ProofRelevantChoiceCoherence.choiceChangeNatIso_reversal
#print axioms
  EnvLean.ProofRelevantChoiceCoherence.choiceChangeNatIso_cocycle
#print axioms
  EnvLean.ProofRelevantChoiceCoherence.literalFunctorPi0_choice_independent
