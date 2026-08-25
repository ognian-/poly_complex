import EnvLean.ProofRelevantChoiceCoherence
import Mathlib.CategoryTheory.CodiscreteCategory

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 119: choice-free normal-coordinate localization

For one fixed choice family, every selected Work-117 localization functor is
naturally isomorphic to a single normal-coordinate functor.  The latter
factors through the discrete category of realized coefficients, so it sends
all parallel literal paths to the same target arrow.  The Work-118 strict
choice comparisons assemble into a functor from the codiscrete category of
sections, and the selected-contraction isomorphisms give a natural
trivialization of that diagram.

The construction does not compare different choice types or different
nonemptiness witnesses.  Nor does parallel-image equality identify paths in
the literal free groupoid, assert faithfulness, or attach any two- or
three-dimensional cells.
-/

namespace EnvLean.ChoiceFreeLocalization

open CategoryTheory
open EnvLean.ArithmeticMacroball
open EnvLean.MorseLocalizedClassification
open EnvLean.ComponentModuliComparison
open EnvLean.ProofRelevantLocalizationFunctor
open EnvLean.ProofRelevantChoiceCoherence

universe u v w

/-! ## The coefficient and normal-coordinate functors -/

/-- The graph-level realized-coefficient assignment.  Its target is discrete:
the only arrow assigned to a literal generator is its proved equality of
realized coefficients. -/
noncomputable def literalCoefficientPrefunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    LiteralVertex presentation ⥤q
      Discrete (ImageCoefficient
        (SelectedSemanticMorseFamily Choice choiceExists)) where
  obj object := Discrete.mk (realizedCoefficient
    (SelectedSemanticMorseFamily Choice choiceExists)
    (presentation.semantic.sphere object.object))
  map generator := Discrete.eqToHom
    (generator_realizedCoefficient_eq
      presentation Choice choiceExists generator)

/-- Universal extension of the realized-coefficient assignment to every
literal free-groupoid path. -/
noncomputable def literalCoefficientFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    LiteralPathGroupoid presentation ⥤
      Discrete (ImageCoefficient
        (SelectedSemanticMorseFamily Choice choiceExists)) :=
  Quiver.FreeGroupoid.lift
    (literalCoefficientPrefunctor presentation Choice choiceExists)

theorem literalCoefficientFunctor_on_generator
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    {source target : Literal}
    (generator : presentation.Generator source target) :
    (literalCoefficientFunctor presentation Choice choiceExists).map
        ((Quiver.FreeGroupoid.of
          (LiteralVertex presentation)).map generator) =
      Discrete.eqToHom (generator_realizedCoefficient_eq
        presentation Choice choiceExists generator) := by
  exact Prefunctor.congr_hom
    (Quiver.FreeGroupoid.lift_spec
      (literalCoefficientPrefunctor
        presentation Choice choiceExists)) generator

/-- Embed a realized coefficient as its critical normal object in the Morse
free groupoid. -/
noncomputable def normalObjectEmbedding
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Discrete (ImageCoefficient
        (SelectedSemanticMorseFamily Choice choiceExists)) ⥤
      MorsePathGroupoid
        (SelectedSemanticMorseFamily Choice choiceExists) where
  obj coefficient := morseGroupoidObject (.normal coefficient.as)
  map arrow := eqToHom (congrArg
    (fun coefficient => morseGroupoidObject
      (family := SelectedSemanticMorseFamily Choice choiceExists)
      (.normal coefficient))
    (Discrete.eq_of_hom arrow))
  map_id _ := by simp
  map_comp _ _ := by simp

/-- The generator assignment whose universal lift is the normal-coordinate
functor. -/
noncomputable def normalCoordinatePrefunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    LiteralVertex presentation ⥤q
      MorsePathGroupoid
        (SelectedSemanticMorseFamily Choice choiceExists) where
  obj object := morseGroupoidObject (.normal (realizedCoefficient
    (SelectedSemanticMorseFamily Choice choiceExists)
    (presentation.semantic.sphere object.object)))
  map generator := eqToHom (generator_normalObject_eq
    presentation Choice choiceExists generator)

/-- The canonical choice-free normal-coordinate functor, constructed directly
as the universal free-groupoid lift of the named normal-coordinate generator
assignment. -/
noncomputable def normalCoordinateFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    LiteralPathGroupoid presentation ⥤
      MorsePathGroupoid
        (SelectedSemanticMorseFamily Choice choiceExists) :=
  Quiver.FreeGroupoid.lift
    (normalCoordinatePrefunctor presentation Choice choiceExists)

/-- Restricting the direct universal lift recovers its named generator
assignment. -/
theorem normalCoordinateFunctor_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Quiver.FreeGroupoid.of (LiteralVertex presentation) ⋙q
        (normalCoordinateFunctor
          presentation Choice choiceExists).toPrefunctor =
      normalCoordinatePrefunctor
        presentation Choice choiceExists := by
  exact Quiver.FreeGroupoid.lift_spec
    (normalCoordinatePrefunctor presentation Choice choiceExists)

/-- The discrete coefficient factorization has exactly the named normal
transport on each literal generator. -/
theorem normalCoordinateFactorization_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Quiver.FreeGroupoid.of (LiteralVertex presentation) ⋙q
        (literalCoefficientFunctor presentation Choice choiceExists ⋙
          normalObjectEmbedding Choice choiceExists).toPrefunctor =
      normalCoordinatePrefunctor
        presentation Choice choiceExists := by
  fapply Prefunctor.ext
  · intro object
    rfl
  · intro source target generator
    change (normalObjectEmbedding Choice choiceExists).map
        ((literalCoefficientFunctor
          presentation Choice choiceExists).map
          ((Quiver.FreeGroupoid.of
            (LiteralVertex presentation)).map generator)) =
      eqToHom (generator_normalObject_eq
        presentation Choice choiceExists generator)
    rw [literalCoefficientFunctor_on_generator]
    change eqToHom
        (congrArg
          (fun coefficient => morseGroupoidObject
            (family := SelectedSemanticMorseFamily Choice choiceExists)
            (.normal coefficient))
          (Discrete.eq_of_hom (Discrete.eqToHom
            (generator_realizedCoefficient_eq
              presentation Choice choiceExists generator)))) =
      eqToHom (generator_normalObject_eq
        presentation Choice choiceExists generator)
    congr 1

/-- The direct normal-coordinate lift is exactly the composite through the
discrete category of realized coefficients. -/
theorem normalCoordinateFunctor_eq_factorization
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    normalCoordinateFunctor presentation Choice choiceExists =
      literalCoefficientFunctor presentation Choice choiceExists ⋙
        normalObjectEmbedding Choice choiceExists := by
  exact (Quiver.FreeGroupoid.lift_unique
    (normalCoordinatePrefunctor presentation Choice choiceExists)
    (literalCoefficientFunctor presentation Choice choiceExists ⋙
      normalObjectEmbedding Choice choiceExists)
    (normalCoordinateFactorization_restrict
      presentation Choice choiceExists)).symm

theorem normalCoordinateFunctor_on_generator
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    {source target : Literal}
    (generator : presentation.Generator source target) :
    (normalCoordinateFunctor presentation Choice choiceExists).map
        ((Quiver.FreeGroupoid.of
          (LiteralVertex presentation)).map generator) =
      eqToHom (generator_normalObject_eq
        presentation Choice choiceExists generator) := by
  exact Prefunctor.congr_hom
    (normalCoordinateFunctor_restrict
      presentation Choice choiceExists) generator

/-- The normal-coordinate functor sends all parallel literal paths to the
same target arrow.  This is an image statement, not an equality of source
paths. -/
theorem normalCoordinateFunctor_map_parallel
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    {source target : LiteralPathGroupoid presentation}
    (left right : source ⟶ target) :
    (normalCoordinateFunctor
        presentation Choice choiceExists).map left =
      (normalCoordinateFunctor
        presentation Choice choiceExists).map right := by
  rw [normalCoordinateFunctor_eq_factorization]
  have coefficientMapEquality :
      (literalCoefficientFunctor
          presentation Choice choiceExists).map left =
        (literalCoefficientFunctor
          presentation Choice choiceExists).map right :=
    Subsingleton.elim _ _
  exact congrArg
    (fun arrow => (normalObjectEmbedding
      Choice choiceExists).map arrow) coefficientMapEquality

/-! ## Every selected functor is canonically normal-coordinate -/

/-- At one object, the selected contraction is an isomorphism from the
selected original-object image to the canonical normal-coordinate image. -/
noncomputable def selectedContractionObjectIso
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (literalToMorseFunctor
        presentation Choice choiceExists selectedChoice).obj object ≅
      (normalCoordinateFunctor
        presentation Choice choiceExists).obj object where
  hom := morseContraction
    (SelectedSemanticMorseFamily Choice choiceExists)
    (presentation.semantic.sphere object.as.object)
    (selectedChoice (presentation.semantic.sphere object.as.object))
  inv := Groupoid.inv (morseContraction
    (SelectedSemanticMorseFamily Choice choiceExists)
    (presentation.semantic.sphere object.as.object)
    (selectedChoice (presentation.semantic.sphere object.as.object)))
  hom_inv_id := by
    apply Groupoid.comp_inv
  inv_hom_id := by
    apply Groupoid.inv_comp

@[simp] theorem selectedContractionObjectIso_hom
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (selectedContractionObjectIso
      presentation Choice choiceExists selectedChoice object).hom =
      morseContraction
        (SelectedSemanticMorseFamily Choice choiceExists)
        (presentation.semantic.sphere object.as.object)
        (selectedChoice
          (presentation.semantic.sphere object.as.object)) := by
  rfl

@[simp] theorem selectedContractionObjectIso_inv
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (selectedContractionObjectIso
      presentation Choice choiceExists selectedChoice object).inv =
      Groupoid.inv (morseContraction
        (SelectedSemanticMorseFamily Choice choiceExists)
        (presentation.semantic.sphere object.as.object)
        (selectedChoice
          (presentation.semantic.sphere object.as.object))) := by
  rfl

/-- Conjugate a selected functor by its selected contractions. -/
noncomputable def selectedNormalConjugateFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    LiteralPathGroupoid presentation ⥤
      MorsePathGroupoid
        (SelectedSemanticMorseFamily Choice choiceExists) :=
  (literalToMorseFunctor
      presentation Choice choiceExists selectedChoice).copyObj
    (normalCoordinateFunctor presentation Choice choiceExists).obj
    (selectedContractionObjectIso
      presentation Choice choiceExists selectedChoice)

private theorem contractionWord_conjugate
    {C : Type u} [Groupoid.{v} C]
    {originalSource originalTarget normalSource normalTarget : C}
    (sourceContraction : originalSource ⟶ normalSource)
    (targetContraction : originalTarget ⟶ normalTarget)
    (transport : normalSource ⟶ normalTarget) :
    Groupoid.inv sourceContraction ≫
        (sourceContraction ≫ transport ≫
          Groupoid.inv targetContraction) ≫
      targetContraction = transport := by
  simp [Category.assoc]

theorem selectedNormalConjugateFunctor_on_generator
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    {source target : Literal}
    (generator : presentation.Generator source target) :
    (selectedNormalConjugateFunctor
      presentation Choice choiceExists selectedChoice).map
        ((Quiver.FreeGroupoid.of
          (LiteralVertex presentation)).map generator) =
      eqToHom (generator_normalObject_eq
        presentation Choice choiceExists generator) := by
  change
    (selectedContractionObjectIso
        presentation Choice choiceExists selectedChoice
        ((Quiver.FreeGroupoid.of
          (LiteralVertex presentation)).obj ⟨source⟩)).inv ≫
      (literalToMorseFunctor
        presentation Choice choiceExists selectedChoice).map
        ((Quiver.FreeGroupoid.of
          (LiteralVertex presentation)).map generator) ≫
      (selectedContractionObjectIso
        presentation Choice choiceExists selectedChoice
        ((Quiver.FreeGroupoid.of
          (LiteralVertex presentation)).obj ⟨target⟩)).hom =
      eqToHom (generator_normalObject_eq
        presentation Choice choiceExists generator)
  rw [literalToMorseFunctor_on_generator]
  exact contractionWord_conjugate
    (morseContraction
      (SelectedSemanticMorseFamily Choice choiceExists)
      (presentation.semantic.sphere source)
      (selectedChoice (presentation.semantic.sphere source)))
    (morseContraction
      (SelectedSemanticMorseFamily Choice choiceExists)
      (presentation.semantic.sphere target)
      (selectedChoice (presentation.semantic.sphere target)))
    (eqToHom (generator_normalObject_eq
      presentation Choice choiceExists generator))

/-- Conjugating a selected localization by its contraction components gives
the canonical normal-coordinate functor exactly. -/
theorem selectedNormalConjugateFunctor_eq
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    selectedNormalConjugateFunctor
        presentation Choice choiceExists selectedChoice =
      normalCoordinateFunctor presentation Choice choiceExists := by
  have conjugateRestriction :
      Quiver.FreeGroupoid.of (LiteralVertex presentation) ⋙q
          (selectedNormalConjugateFunctor
            presentation Choice choiceExists selectedChoice).toPrefunctor =
        normalCoordinatePrefunctor
          presentation Choice choiceExists := by
    fapply Prefunctor.ext
    · intro object
      rfl
    · intro source target generator
      exact selectedNormalConjugateFunctor_on_generator
        presentation Choice choiceExists selectedChoice generator
  exact (Quiver.FreeGroupoid.lift_unique
      (normalCoordinatePrefunctor presentation Choice choiceExists)
      (selectedNormalConjugateFunctor
        presentation Choice choiceExists selectedChoice)
      conjugateRestriction).trans
    (Quiver.FreeGroupoid.lift_unique
      (normalCoordinatePrefunctor presentation Choice choiceExists)
      (normalCoordinateFunctor presentation Choice choiceExists)
      (normalCoordinateFunctor_restrict
        presentation Choice choiceExists)).symm

theorem selectedNormalConjugateFunctor_map
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    {source target : LiteralPathGroupoid presentation}
    (path : source ⟶ target) :
    (selectedNormalConjugateFunctor
        presentation Choice choiceExists selectedChoice).map path =
      (normalCoordinateFunctor
        presentation Choice choiceExists).map path := by
  exact eq_of_heq (Functor.hcongr_hom
    (selectedNormalConjugateFunctor_eq
      presentation Choice choiceExists selectedChoice) path)

/-- Naturality of selected contraction holds on every literal free-groupoid
path. -/
theorem selectedContraction_naturality
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    {source target : LiteralPathGroupoid presentation}
    (path : source ⟶ target) :
    (literalToMorseFunctor
        presentation Choice choiceExists selectedChoice).map path ≫
      (selectedContractionObjectIso
        presentation Choice choiceExists selectedChoice target).hom =
    (selectedContractionObjectIso
        presentation Choice choiceExists selectedChoice source).hom ≫
      (normalCoordinateFunctor
        presentation Choice choiceExists).map path := by
  have mapEquality := selectedNormalConjugateFunctor_map
    presentation Choice choiceExists selectedChoice path
  change
    (selectedContractionObjectIso
        presentation Choice choiceExists selectedChoice source).inv ≫
      (literalToMorseFunctor
        presentation Choice choiceExists selectedChoice).map path ≫
      (selectedContractionObjectIso
        presentation Choice choiceExists selectedChoice target).hom =
    (normalCoordinateFunctor
      presentation Choice choiceExists).map path at mapEquality
  calc
    (literalToMorseFunctor
        presentation Choice choiceExists selectedChoice).map path ≫
        (selectedContractionObjectIso
          presentation Choice choiceExists selectedChoice target).hom =
      ((selectedContractionObjectIso
          presentation Choice choiceExists selectedChoice source).hom ≫
        (selectedContractionObjectIso
          presentation Choice choiceExists selectedChoice source).inv) ≫
        (literalToMorseFunctor
          presentation Choice choiceExists selectedChoice).map path ≫
        (selectedContractionObjectIso
          presentation Choice choiceExists selectedChoice target).hom := by
            rw [(selectedContractionObjectIso
              presentation Choice choiceExists selectedChoice source).hom_inv_id]
            simp
    _ = (selectedContractionObjectIso
          presentation Choice choiceExists selectedChoice source).hom ≫
        ((selectedContractionObjectIso
            presentation Choice choiceExists selectedChoice source).inv ≫
          (literalToMorseFunctor
            presentation Choice choiceExists selectedChoice).map path ≫
          (selectedContractionObjectIso
            presentation Choice choiceExists selectedChoice target).hom) := by
          simp only [Category.assoc]
    _ = (selectedContractionObjectIso
          presentation Choice choiceExists selectedChoice source).hom ≫
        (normalCoordinateFunctor
          presentation Choice choiceExists).map path := by
          rw [mapEquality]

/-- The canonical selected-contraction natural isomorphism `theta_q`. -/
noncomputable def normalCoordinateNatIso
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    literalToMorseFunctor
        presentation Choice choiceExists selectedChoice ≅
      normalCoordinateFunctor presentation Choice choiceExists :=
  NatIso.ofComponents
    (selectedContractionObjectIso
      presentation Choice choiceExists selectedChoice)
    (selectedContraction_naturality
      presentation Choice choiceExists selectedChoice)

@[simp] theorem normalCoordinateNatIso_hom_app
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (normalCoordinateNatIso
      presentation Choice choiceExists selectedChoice).hom.app object =
      morseContraction
        (SelectedSemanticMorseFamily Choice choiceExists)
        (presentation.semantic.sphere object.as.object)
        (selectedChoice
          (presentation.semantic.sphere object.as.object)) := by
  rfl

@[simp] theorem normalCoordinateNatIso_inv_app
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (normalCoordinateNatIso
      presentation Choice choiceExists selectedChoice).inv.app object =
      Groupoid.inv (morseContraction
        (SelectedSemanticMorseFamily Choice choiceExists)
        (presentation.semantic.sphere object.as.object)
        (selectedChoice
          (presentation.semantic.sphere object.as.object))) := by
  rfl

/-- Consequently every selected Work-117 functor also sends parallel paths to
the same target arrow. -/
theorem literalToMorseFunctor_map_parallel
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    {source target : LiteralPathGroupoid presentation}
    (left right : source ⟶ target) :
    (literalToMorseFunctor
        presentation Choice choiceExists selectedChoice).map left =
      (literalToMorseFunctor
        presentation Choice choiceExists selectedChoice).map right := by
  rw [← cancel_mono ((normalCoordinateNatIso
    presentation Choice choiceExists selectedChoice).hom.app target)]
  rw [(normalCoordinateNatIso
      presentation Choice choiceExists selectedChoice).hom.naturality left,
    (normalCoordinateNatIso
      presentation Choice choiceExists selectedChoice).hom.naturality right,
    normalCoordinateFunctor_map_parallel
      presentation Choice choiceExists left right]

/-- Work-118 change of choice is exactly passage through the common normal
coordinate functor. -/
theorem choiceChangeNatIso_eq_normalCoordinate
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere) :
    choiceChangeNatIso presentation Choice choiceExists left right =
      normalCoordinateNatIso
          presentation Choice choiceExists left ≪≫
        (normalCoordinateNatIso
          presentation Choice choiceExists right).symm := by
  apply Iso.ext
  apply NatTrans.ext
  funext object
  rfl

/-! ## The strict global diagram of all sections -/

/-- The Work-117 functors and Work-118 comparisons form a genuine functor
from the codiscrete category of all sections into the functor category. -/
noncomputable def choiceLocalizationDiagram
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Codiscrete ((sphere : SemanticSphere) → Choice sphere) ⥤
      (LiteralPathGroupoid presentation ⥤
        MorsePathGroupoid
          (SelectedSemanticMorseFamily Choice choiceExists)) where
  obj selected := literalToMorseFunctor
    presentation Choice choiceExists selected.as
  map {source target} _ := (choiceChangeNatIso
    presentation Choice choiceExists source.as target.as).hom
  map_id selected := by
    simpa using congrArg Iso.hom (choiceChangeNatIso_identity
      presentation Choice choiceExists selected.as)
  map_comp {source middle target} _ _ := by
    simpa only [Iso.trans_hom] using
      (congrArg Iso.hom (choiceChangeNatIso_cocycle
        presentation Choice choiceExists
        source.as middle.as target.as)).symm

/-- The constant diagram at the canonical normal-coordinate functor. -/
noncomputable def normalCoordinateConstantDiagram
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Codiscrete ((sphere : SemanticSphere) → Choice sphere) ⥤
      (LiteralPathGroupoid presentation ⥤
        MorsePathGroupoid
          (SelectedSemanticMorseFamily Choice choiceExists)) :=
  (Functor.const (Codiscrete
    ((sphere : SemanticSphere) → Choice sphere))).obj
      (normalCoordinateFunctor presentation Choice choiceExists)

private theorem contractionComparison_comp
    {C : Type u} [Groupoid.{v} C]
    {leftSource rightSource normal : C}
    (left : leftSource ⟶ normal)
    (right : rightSource ⟶ normal) :
    (left ≫ Groupoid.inv right) ≫ right = left := by
  simp [Category.assoc]

/-- The selected contraction isomorphisms trivialize the entire codiscrete
choice diagram at once. -/
noncomputable def choiceLocalizationTrivialization
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    choiceLocalizationDiagram presentation Choice choiceExists ≅
      normalCoordinateConstantDiagram
        presentation Choice choiceExists :=
  NatIso.ofComponents
    (fun selected => normalCoordinateNatIso
      presentation Choice choiceExists selected.as)
    (by
      intro source target arrow
      apply NatTrans.ext
      funext object
      simp [choiceLocalizationDiagram,
        normalCoordinateConstantDiagram,
        choiceChangeNatIso_hom_app,
        choiceChangeHom,
        normalCoordinateNatIso_hom_app]
      exact contractionComparison_comp _ _)

@[simp] theorem choiceLocalizationTrivialization_hom_app
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selected : Codiscrete
      ((sphere : SemanticSphere) → Choice sphere)) :
    (choiceLocalizationTrivialization
      presentation Choice choiceExists).hom.app selected =
      (normalCoordinateNatIso
        presentation Choice choiceExists selected.as).hom := by
  rfl

/-! ## Connected-component shadow -/

/-- Transport the categorical connected-components map of the normal
coordinate functor to the frozen Work-114 component quotients. -/
noncomputable def normalCoordinateFunctorPi0
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    LiteralPresentationComponent presentation.semantic →
      MorseComponent
        (SelectedSemanticMorseFamily Choice choiceExists) :=
  fun component =>
    morseCategoricalComponentEquiv
      (SelectedSemanticMorseFamily Choice choiceExists)
      ((normalCoordinateFunctor
          presentation Choice choiceExists).mapConnectedComponents
        ((literalCategoricalComponentEquiv presentation).symm component))

@[simp] theorem normalCoordinateFunctorPi0_class
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (object : Literal) :
    normalCoordinateFunctorPi0 presentation Choice choiceExists
        (literalPresentationComponentClass
          presentation.semantic object) =
      componentClass
        (SelectedSemanticMorseFamily Choice choiceExists)
        (.normal (realizedCoefficient
          (SelectedSemanticMorseFamily Choice choiceExists)
          (presentation.semantic.sphere object))) := by
  rfl

/-- On components, the choice-free normal functor is the same direct object
assignment as every selected functor. -/
theorem normalCoordinateFunctorPi0_eq_objectAssignment
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    normalCoordinateFunctorPi0 presentation Choice choiceExists =
      literalObjectAssignmentPi0
        presentation Choice choiceExists := by
  funext component
  refine Quotient.inductionOn component ?_
  intro object
  change
    componentClass
        (SelectedSemanticMorseFamily Choice choiceExists)
        (.normal (realizedCoefficient
          (SelectedSemanticMorseFamily Choice choiceExists)
          (presentation.semantic.sphere object))) =
      componentClass
        (SelectedSemanticMorseFamily Choice choiceExists)
        (.original (presentation.semantic.sphere object))
  apply Quotient.sound
  exact (normalizationConnected
    (SelectedSemanticMorseFamily Choice choiceExists)
    (.original (presentation.semantic.sphere object))).symm

/-- The actual categorical `pi0` map of the choice-free normal functor is
exactly Work 114's frozen comparison `c`. -/
theorem normalCoordinateFunctorPi0_eq_c
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    normalCoordinateFunctorPi0 presentation Choice choiceExists =
      literalToMorseComponent
        presentation.semantic Choice choiceExists := by
  rw [normalCoordinateFunctorPi0_eq_objectAssignment]
  exact literalObjectAssignmentPi0_eq_c
    presentation Choice choiceExists

theorem normalCoordinateFunctorPi0_surjective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Function.Surjective
      (normalCoordinateFunctorPi0
        presentation Choice choiceExists) := by
  rw [normalCoordinateFunctorPi0_eq_c]
  exact literalToMorseComponent_surjective
    presentation.semantic Choice choiceExists

theorem normalCoordinateFunctorPi0_not_injective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {Separator : Type w}
    (stabilization : UniformResidualStabilization
      presentation.semantic Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (polynomial : SemanticPhiImage) :
    ¬ Function.Injective
      (normalCoordinateFunctorPi0
        presentation Choice choiceExists) := by
  rw [normalCoordinateFunctorPi0_eq_c]
  exact literalToMorseComponent_not_injective_of_uniform_stabilization
    presentation.semantic stabilization Choice choiceExists polynomial

/-- The canonical normal-coordinate functor therefore cannot induce a
bijection on connected components under the same exact stabilization
hypothesis. -/
theorem normalCoordinateFunctorPi0_not_bijective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {Separator : Type w}
    (stabilization : UniformResidualStabilization
      presentation.semantic Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (polynomial : SemanticPhiImage) :
    ¬ Function.Bijective
      (normalCoordinateFunctorPi0
        presentation Choice choiceExists) := by
  intro bijective
  exact normalCoordinateFunctorPi0_not_injective
    presentation stabilization Choice choiceExists polynomial bijective.1

end EnvLean.ChoiceFreeLocalization

#print axioms
  EnvLean.ChoiceFreeLocalization.normalCoordinateFunctor_map_parallel
#print axioms
  EnvLean.ChoiceFreeLocalization.normalCoordinateNatIso
#print axioms
  EnvLean.ChoiceFreeLocalization.literalToMorseFunctor_map_parallel
#print axioms
  EnvLean.ChoiceFreeLocalization.choiceLocalizationDiagram
#print axioms
  EnvLean.ChoiceFreeLocalization.choiceLocalizationTrivialization
#print axioms
  EnvLean.ChoiceFreeLocalization.normalCoordinateFunctorPi0_eq_c
#print axioms
  EnvLean.ChoiceFreeLocalization.normalCoordinateFunctorPi0_not_injective
#print axioms
  EnvLean.ChoiceFreeLocalization.normalCoordinateFunctorPi0_not_bijective
