import EnvLean.TypedTwoQuotient
import Mathlib.Combinatorics.Quiver.Symmetric

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 121: registered reverses and inverse-bigon localization

A registered reverse is extra proof-relevant data on the typed generators of
one literal-arrow presentation.  It reverses exact endpoints and is required
to be involutive on the supplied generator payloads.  It is deliberately not
defined as the formal inverse in the free groupoid.

The two directed inverse bigons below use the generator and its registered
reverse as two positive free-groupoid generators.  Their typed two-quotient
then proves, rather than assumes, that the registered reverse maps to the
formal groupoid inverse.  The choice-free Work-119 localization data descend
through this quotient because all of those functors already send parallel
literal paths to equal arrows.
-/

namespace EnvLean.RegisteredReverseLocalization

open CategoryTheory
open EnvLean.ArithmeticMacroball
open EnvLean.MorseLocalizedClassification
open EnvLean.ComponentModuliComparison
open EnvLean.ProofRelevantLocalizationFunctor
open EnvLean.ProofRelevantChoiceCoherence
open EnvLean.ChoiceFreeLocalization
open EnvLean.TypedTwoQuotient

universe u v w x

/-! ## Proof-relevant registered reverses -/

/-- Extra data registering a reverse payload for every typed generator.  The
dependent codomain records the exact endpoint swap, while `reverse_reverse`
requires equality of the original proof-relevant generator payload. -/
class HasRegisteredReverse
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) where
  reverse : ∀ {source target : Literal},
    presentation.Generator source target →
      presentation.Generator target source
  reverse_reverse : ∀ {source target : Literal}
    (generator : presentation.Generator source target),
      reverse (reverse generator) = generator

/-- The supplied registered reverse, still at the typed-generator level. -/
def registeredReverse
    {Literal : Type u}
    {presentation : LiteralArrowPresentation.{u, v} Literal}
    [HasRegisteredReverse presentation]
    {source target : Literal}
    (generator : presentation.Generator source target) :
    presentation.Generator target source :=
  HasRegisteredReverse.reverse generator

@[simp] theorem registeredReverse_reverse
    {Literal : Type u}
    {presentation : LiteralArrowPresentation.{u, v} Literal}
    [HasRegisteredReverse presentation]
    {source target : Literal}
    (generator : presentation.Generator source target) :
    registeredReverse (registeredReverse generator) = generator :=
  HasRegisteredReverse.reverse_reverse generator

/-- The reversed payload is again one of the presentation's registered
semantic steps, now with the exact endpoints swapped. -/
theorem registeredReverse_step
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    {source target : Literal}
    (generator : presentation.Generator source target) :
    presentation.semantic.step target source :=
  presentation.generator_step (registeredReverse generator)

/-- A bundled occurrence makes the source and target projections explicit. -/
structure LiteralGeneratorOccurrence
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) where
  source : Literal
  target : Literal
  generator : presentation.Generator source target

/-- Reverse a bundled occurrence, swapping its exact typed endpoints. -/
def LiteralGeneratorOccurrence.reverse
    {Literal : Type u}
    {presentation : LiteralArrowPresentation.{u, v} Literal}
    [HasRegisteredReverse presentation]
    (occurrence : LiteralGeneratorOccurrence presentation) :
    LiteralGeneratorOccurrence presentation where
  source := occurrence.target
  target := occurrence.source
  generator := registeredReverse occurrence.generator

@[simp] theorem LiteralGeneratorOccurrence.reverse_source
    {Literal : Type u}
    {presentation : LiteralArrowPresentation.{u, v} Literal}
    [HasRegisteredReverse presentation]
    (occurrence : LiteralGeneratorOccurrence presentation) :
    occurrence.reverse.source = occurrence.target := rfl

@[simp] theorem LiteralGeneratorOccurrence.reverse_target
    {Literal : Type u}
    {presentation : LiteralArrowPresentation.{u, v} Literal}
    [HasRegisteredReverse presentation]
    (occurrence : LiteralGeneratorOccurrence presentation) :
    occurrence.reverse.target = occurrence.source := rfl

@[simp] theorem LiteralGeneratorOccurrence.reverse_generator
    {Literal : Type u}
    {presentation : LiteralArrowPresentation.{u, v} Literal}
    [HasRegisteredReverse presentation]
    (occurrence : LiteralGeneratorOccurrence presentation) :
    occurrence.reverse.generator = registeredReverse occurrence.generator := rfl

@[simp] theorem LiteralGeneratorOccurrence.reverse_reverse
    {Literal : Type u}
    {presentation : LiteralArrowPresentation.{u, v} Literal}
    [HasRegisteredReverse presentation]
    (occurrence : LiteralGeneratorOccurrence presentation) :
    occurrence.reverse.reverse = occurrence := by
  cases occurrence
  simp [LiteralGeneratorOccurrence.reverse]

/-- The registered reverse structure gives the literal generator quiver its
standard mathlib involutive-reverse interface.  This instance is on the input
quiver, not on the free groupoid where reverse already means formal inverse. -/
instance literalVertexHasInvolutiveReverse
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation] :
    Quiver.HasInvolutiveReverse (LiteralVertex presentation) where
  reverse' := registeredReverse
  inv' := registeredReverse_reverse

/-- A typed generator embedded positively in the literal free groupoid. -/
def positiveLiteralGenerator
    {Literal : Type u}
    {presentation : LiteralArrowPresentation.{u, v} Literal}
    {source target : Literal}
    (generator : presentation.Generator source target) :
    literalGroupoidObject (presentation := presentation) source ⟶
      literalGroupoidObject (presentation := presentation) target :=
  (Quiver.FreeGroupoid.of (LiteralVertex presentation)).map generator

@[simp] theorem positiveLiteralGenerator_eq
    {Literal : Type u}
    {presentation : LiteralArrowPresentation.{u, v} Literal}
    {source target : Literal}
    (generator : presentation.Generator source target) :
    positiveLiteralGenerator generator =
      (Quiver.FreeGroupoid.of (LiteralVertex presentation)).map generator := rfl

/-! ## Unconditional symmetric completion of a directed presentation -/

/-- The semantic relation generated by allowing each original registered
step in either direction.  The objects and semantic-sphere projection are
unchanged. -/
abbrev symmetricSemanticPresentation
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) :
    LiteralSemanticPresentation Literal where
  step source target :=
    presentation.semantic.step source target ∨
      presentation.semantic.step target source
  sphere := presentation.semantic.sphere
  representative := presentation.semantic.representative
  sphere_representative := presentation.semantic.sphere_representative
  step_preserves_phi := by
    intro source target step
    rcases step with forward | reverse
    · exact presentation.semantic.step_preserves_phi forward
    · exact (presentation.semantic.step_preserves_phi reverse).symm

/-- Explicit invariant-transfer theorem for either orientation of a symmetric
semantic step. -/
theorem symmetricSemantic_step_preserves_phi
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {source target : Literal}
    (step : (symmetricSemanticPresentation presentation).step source target) :
    spherePhi (presentation.semantic.sphere source) =
      spherePhi (presentation.semantic.sphere target) :=
  (symmetricSemanticPresentation presentation).step_preserves_phi step

/-- Every original generator has a positive forward copy and a separately
positive reverse-oriented copy.  `reverse` stores an original generator with
opposite endpoints; it is not a formal free-groupoid inverse. -/
inductive SymmetricLiteralGenerator
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) :
    Literal → Literal → Type v where
  | forward {source target : Literal}
      (generator : presentation.Generator source target) :
      SymmetricLiteralGenerator presentation source target
  | reverse {source target : Literal}
      (generator : presentation.Generator target source) :
      SymmetricLiteralGenerator presentation source target

/-- The unconditional typed symmetric completion of any directed literal
presentation. -/
abbrev symmetricArrowPresentation
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) :
    LiteralArrowPresentation.{u, v} Literal where
  semantic := symmetricSemanticPresentation presentation
  Generator := SymmetricLiteralGenerator presentation
  generator_step := by
    intro source target generator
    cases generator with
    | forward generator =>
        exact Or.inl (presentation.generator_step generator)
    | reverse generator =>
        exact Or.inr (presentation.generator_step generator)
  step_has_generator := by
    intro source target step
    rcases step with forward | reverse
    · exact Nonempty.map SymmetricLiteralGenerator.forward
        (presentation.step_has_generator forward)
    · exact Nonempty.map SymmetricLiteralGenerator.reverse
        (presentation.step_has_generator reverse)

/-- Every oriented symmetric generator preserves the original semantic
invariant without changing or quotienting the raw object type. -/
theorem symmetricGenerator_preserves_phi
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {source target : Literal}
    (generator :
      (symmetricArrowPresentation presentation).Generator source target) :
    spherePhi (presentation.semantic.sphere source) =
      spherePhi (presentation.semantic.sphere target) :=
  symmetricSemantic_step_preserves_phi presentation
    ((symmetricArrowPresentation presentation).generator_step generator)

/-- Constructor toggling supplies a definitionally involutive registered
reverse on the symmetric completion. -/
instance symmetricArrowPresentationHasRegisteredReverse
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) :
    HasRegisteredReverse (symmetricArrowPresentation presentation) where
  reverse
    | .forward generator => .reverse generator
    | .reverse generator => .forward generator
  reverse_reverse generator := by cases generator <;> rfl

@[simp] theorem registeredReverse_symmetric_forward
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {source target : Literal}
    (generator : presentation.Generator source target) :
    registeredReverse
        (presentation := symmetricArrowPresentation presentation)
        (SymmetricLiteralGenerator.forward generator) =
      SymmetricLiteralGenerator.reverse generator := rfl

@[simp] theorem registeredReverse_symmetric_reverse
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {source target : Literal}
    (generator : presentation.Generator target source) :
    registeredReverse
        (presentation := symmetricArrowPresentation presentation)
        (SymmetricLiteralGenerator.reverse generator) =
      SymmetricLiteralGenerator.forward generator := rfl

/-- Original generators include as the forward half of the symmetric
generator quiver. -/
def symmetricForwardPrefunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) :
    LiteralVertex presentation ⥤q
      LiteralVertex (symmetricArrowPresentation presentation) where
  obj object := ⟨object.object⟩
  map generator := SymmetricLiteralGenerator.forward generator

/-- The induced functor between the two literal free groupoids. -/
def symmetricForwardFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) :
    LiteralPathGroupoid presentation ⥤
      LiteralPathGroupoid (symmetricArrowPresentation presentation) :=
  Quiver.freeGroupoidFunctor (symmetricForwardPrefunctor presentation)

@[simp] theorem symmetricForwardFunctor_obj
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (object : Literal) :
    (symmetricForwardFunctor presentation).obj
        (literalGroupoidObject (presentation := presentation) object) =
      literalGroupoidObject
        (presentation := symmetricArrowPresentation presentation) object := rfl

@[simp] theorem symmetricForwardFunctor_map_generator
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {source target : Literal}
    (generator : presentation.Generator source target) :
    (symmetricForwardFunctor presentation).map
        (positiveLiteralGenerator generator) =
      positiveLiteralGenerator
        (presentation := symmetricArrowPresentation presentation)
        (SymmetricLiteralGenerator.forward generator) := by
  exact Prefunctor.congr_hom
    (Quiver.FreeGroupoid.lift_spec
      (symmetricForwardPrefunctor presentation ⋙q
        Quiver.FreeGroupoid.of
          (LiteralVertex (symmetricArrowPresentation presentation)))) generator

/-- Symmetrizing the one-step relation does not change zigzag connectivity. -/
theorem original_eqvGen_iff_symmetric
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (source target : Literal) :
    Relation.EqvGen presentation.semantic.step source target ↔
      Relation.EqvGen
        (symmetricSemanticPresentation presentation).step source target := by
  constructor
  · intro connected
    induction connected with
    | rel source target step =>
        exact Relation.EqvGen.rel _ _ (Or.inl step)
    | refl object => exact Relation.EqvGen.refl object
    | symm source target path inductionHypothesis =>
        exact Relation.EqvGen.symm _ _ inductionHypothesis
    | trans source middle target left right leftHypothesis rightHypothesis =>
        exact Relation.EqvGen.trans _ _ _ leftHypothesis rightHypothesis
  · intro connected
    induction connected with
    | rel source target step =>
        rcases step with forward | reverse
        · exact Relation.EqvGen.rel _ _ forward
        · exact Relation.EqvGen.symm _ _
            (Relation.EqvGen.rel _ _ reverse)
    | refl object => exact Relation.EqvGen.refl object
    | symm source target path inductionHypothesis =>
        exact Relation.EqvGen.symm _ _ inductionHypothesis
    | trans source middle target left right leftHypothesis rightHypothesis =>
        exact Relation.EqvGen.trans _ _ _ leftHypothesis rightHypothesis

/-- The original and symmetric semantic presentations have canonically the
same component set. -/
def symmetricLiteralComponentEquiv
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) :
    LiteralPresentationComponent presentation.semantic ≃
      LiteralPresentationComponent
        (symmetricSemanticPresentation presentation) where
  toFun := Quotient.lift
    (literalPresentationComponentClass
      (symmetricSemanticPresentation presentation))
    (by
      intro source target connected
      exact Quotient.sound
        ((original_eqvGen_iff_symmetric presentation source target).1 connected))
  invFun := Quotient.lift
    (literalPresentationComponentClass presentation.semantic)
    (by
      intro source target connected
      exact Quotient.sound
        ((original_eqvGen_iff_symmetric presentation source target).2 connected))
  left_inv component := by
    refine Quotient.inductionOn component ?_
    intro object
    rfl
  right_inv component := by
    refine Quotient.inductionOn component ?_
    intro object
    rfl

@[simp] theorem symmetricLiteralComponentEquiv_class
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (object : Literal) :
    symmetricLiteralComponentEquiv presentation
        (literalPresentationComponentClass presentation.semantic object) =
      literalPresentationComponentClass
        (symmetricSemanticPresentation presentation) object := rfl

/-! ## The two directed inverse bigons and their quotient -/

/-- Exactly the two orientations of the registered inverse bigon.  Both
boundaries below compile registered reverse payloads as positive generators. -/
inductive LiteralInverseBigonCell
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation] :
    LiteralPathGroupoid presentation →
      LiteralPathGroupoid presentation → Type (max u v) where
  | inverseBigon {source target : Literal}
      (generator : presentation.Generator source target) :
      LiteralInverseBigonCell presentation
        (literalGroupoidObject source) (literalGroupoidObject source)
  | inverseBigonReverse {source target : Literal}
      (generator : presentation.Generator source target) :
      LiteralInverseBigonCell presentation
        (literalGroupoidObject target) (literalGroupoidObject target)

def literalInverseBigonLeftBoundary
    {Literal : Type u}
    {presentation : LiteralArrowPresentation.{u, v} Literal}
    [HasRegisteredReverse presentation]
    {source target : LiteralPathGroupoid presentation} :
    LiteralInverseBigonCell presentation source target → (source ⟶ target)
  | .inverseBigon generator =>
      positiveLiteralGenerator generator ≫
        positiveLiteralGenerator (registeredReverse generator)
  | .inverseBigonReverse generator =>
      positiveLiteralGenerator (registeredReverse generator) ≫
        positiveLiteralGenerator generator

def literalInverseBigonRightBoundary
    {Literal : Type u}
    {presentation : LiteralArrowPresentation.{u, v} Literal}
    [HasRegisteredReverse presentation]
    {source target : LiteralPathGroupoid presentation} :
    LiteralInverseBigonCell presentation source target → (source ⟶ target)
  | .inverseBigon _ => 𝟙 _
  | .inverseBigonReverse _ => 𝟙 _

/-- The honest Work-120 typed two-presentation generated by the two inverse
bigon orientations. -/
def literalInverseBigonPresentation
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation] :
    TypedTwoPresentation (LiteralPathGroupoid presentation) where
  Cell := LiteralInverseBigonCell presentation
  leftBoundary := literalInverseBigonLeftBoundary
  rightBoundary := literalInverseBigonRightBoundary

/-- The actual categorical quotient by the two declared inverse bigons. -/
abbrev LiteralInverseBigonQuotient
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation] :=
  TwoQuotient (literalInverseBigonPresentation presentation)

/-- The canonical functor to the inverse-bigon quotient. -/
def literalInverseBigonQuotientFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation] :
    LiteralPathGroupoid presentation ⥤
      LiteralInverseBigonQuotient presentation :=
  twoQuotientFunctor (literalInverseBigonPresentation presentation)

/-- Soundness of the generator-then-registered-reverse orientation. -/
theorem inverseBigon_sound
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    {source target : Literal}
    (generator : presentation.Generator source target) :
    (literalInverseBigonQuotientFunctor presentation).map
        (positiveLiteralGenerator generator ≫
          positiveLiteralGenerator (registeredReverse generator)) =
      𝟙 _ := by
  have sound := declaredCell_sound
    (presentation := literalInverseBigonPresentation presentation)
    (LiteralInverseBigonCell.inverseBigon generator)
  change
    (literalInverseBigonQuotientFunctor presentation).map
        (positiveLiteralGenerator generator ≫
          positiveLiteralGenerator (registeredReverse generator)) =
      (literalInverseBigonQuotientFunctor presentation).map (𝟙 _) at sound
  exact sound.trans
    ((literalInverseBigonQuotientFunctor presentation).map_id _)

/-- Soundness of the registered-reverse-then-generator orientation. -/
theorem inverseBigonReverse_sound
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    {source target : Literal}
    (generator : presentation.Generator source target) :
    (literalInverseBigonQuotientFunctor presentation).map
        (positiveLiteralGenerator (registeredReverse generator) ≫
          positiveLiteralGenerator generator) =
      𝟙 _ := by
  have sound := declaredCell_sound
    (presentation := literalInverseBigonPresentation presentation)
    (LiteralInverseBigonCell.inverseBigonReverse generator)
  change
    (literalInverseBigonQuotientFunctor presentation).map
        (positiveLiteralGenerator (registeredReverse generator) ≫
          positiveLiteralGenerator generator) =
      (literalInverseBigonQuotientFunctor presentation).map (𝟙 _) at sound
  exact sound.trans
    ((literalInverseBigonQuotientFunctor presentation).map_id _)

/-- In the quotient, the separately registered positive reverse is proved to
be the formal groupoid inverse of the positive generator. -/
theorem mapped_registeredReverse_eq_formalInverse
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    {source target : Literal}
    (generator : presentation.Generator source target) :
    (literalInverseBigonQuotientFunctor presentation).map
        (positiveLiteralGenerator (registeredReverse generator)) =
      Groupoid.inv
        ((literalInverseBigonQuotientFunctor presentation).map
          (positiveLiteralGenerator generator)) := by
  rw [Groupoid.inv_eq_inv]
  apply IsIso.eq_inv_of_hom_inv_id
  simpa only [← Functor.map_comp, Functor.map_id] using
    inverseBigon_sound presentation generator

/-! ## Descent of the complete choice-free localization surface -/

/-- The coefficient functor has a subsingleton target hom-set, so it sends
all parallel literal paths to the same arrow. -/
theorem literalCoefficientFunctor_map_parallel
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    {source target : LiteralPathGroupoid presentation}
    (left right : source ⟶ target) :
    (literalCoefficientFunctor
        presentation Choice choiceExists).map left =
      (literalCoefficientFunctor
        presentation Choice choiceExists).map right :=
  Subsingleton.elim _ _

theorem literalCoefficientRespectsInverseBigons
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    RespectsCells (literalInverseBigonPresentation presentation)
      (literalCoefficientFunctor presentation Choice choiceExists) :=
  RespectsCells.of_map_parallel
    (literalInverseBigonPresentation presentation)
    (literalCoefficientFunctor presentation Choice choiceExists)
    (literalCoefficientFunctor_map_parallel
      presentation Choice choiceExists)

theorem normalCoordinateRespectsInverseBigons
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    RespectsCells (literalInverseBigonPresentation presentation)
      (normalCoordinateFunctor presentation Choice choiceExists) :=
  RespectsCells.of_map_parallel
    (literalInverseBigonPresentation presentation)
    (normalCoordinateFunctor presentation Choice choiceExists)
    (normalCoordinateFunctor_map_parallel
      presentation Choice choiceExists)

theorem selectedLocalizationRespectsInverseBigons
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    RespectsCells (literalInverseBigonPresentation presentation)
      (literalToMorseFunctor
        presentation Choice choiceExists selectedChoice) :=
  RespectsCells.of_map_parallel
    (literalInverseBigonPresentation presentation)
    (literalToMorseFunctor
      presentation Choice choiceExists selectedChoice)
    (literalToMorseFunctor_map_parallel
      presentation Choice choiceExists selectedChoice)

/-- The realized-coefficient functor descended to the inverse-bigon quotient. -/
noncomputable def quotientLiteralCoefficientFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    LiteralInverseBigonQuotient presentation ⥤
      Discrete (ImageCoefficient
        (SelectedSemanticMorseFamily Choice choiceExists)) :=
  descend (literalInverseBigonPresentation presentation)
    (literalCoefficientFunctor presentation Choice choiceExists)
    (literalCoefficientRespectsInverseBigons
      presentation Choice choiceExists)

/-- The normal-coordinate functor descended to the quotient. -/
noncomputable def quotientNormalCoordinateFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    LiteralInverseBigonQuotient presentation ⥤
      MorsePathGroupoid
        (SelectedSemanticMorseFamily Choice choiceExists) :=
  descend (literalInverseBigonPresentation presentation)
    (normalCoordinateFunctor presentation Choice choiceExists)
    (normalCoordinateRespectsInverseBigons
      presentation Choice choiceExists)

/-- Every selected localization functor descended to the quotient. -/
noncomputable def quotientSelectedLocalizationFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    LiteralInverseBigonQuotient presentation ⥤
      MorsePathGroupoid
        (SelectedSemanticMorseFamily Choice choiceExists) :=
  descend (literalInverseBigonPresentation presentation)
    (literalToMorseFunctor
      presentation Choice choiceExists selectedChoice)
    (selectedLocalizationRespectsInverseBigons
      presentation Choice choiceExists selectedChoice)

theorem quotientLiteralCoefficientFunctor_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    literalInverseBigonQuotientFunctor presentation ⋙
        quotientLiteralCoefficientFunctor
          presentation Choice choiceExists =
      literalCoefficientFunctor presentation Choice choiceExists :=
  descend_spec (literalInverseBigonPresentation presentation)
    (literalCoefficientFunctor presentation Choice choiceExists)
    (literalCoefficientRespectsInverseBigons
      presentation Choice choiceExists)

theorem quotientNormalCoordinateFunctor_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    literalInverseBigonQuotientFunctor presentation ⋙
        quotientNormalCoordinateFunctor
          presentation Choice choiceExists =
      normalCoordinateFunctor presentation Choice choiceExists :=
  descend_spec (literalInverseBigonPresentation presentation)
    (normalCoordinateFunctor presentation Choice choiceExists)
    (normalCoordinateRespectsInverseBigons
      presentation Choice choiceExists)

theorem quotientSelectedLocalizationFunctor_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    literalInverseBigonQuotientFunctor presentation ⋙
        quotientSelectedLocalizationFunctor
          presentation Choice choiceExists selectedChoice =
      literalToMorseFunctor
        presentation Choice choiceExists selectedChoice :=
  descend_spec (literalInverseBigonPresentation presentation)
    (literalToMorseFunctor
      presentation Choice choiceExists selectedChoice)
    (selectedLocalizationRespectsInverseBigons
      presentation Choice choiceExists selectedChoice)

/-- Specific uniqueness/extensionality for the descended coefficient functor. -/
theorem quotientLiteralCoefficientFunctor_unique
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (candidate : LiteralInverseBigonQuotient presentation ⥤
      Discrete (ImageCoefficient
        (SelectedSemanticMorseFamily Choice choiceExists)))
    (recovery : literalInverseBigonQuotientFunctor presentation ⋙ candidate =
      literalCoefficientFunctor presentation Choice choiceExists) :
    candidate = quotientLiteralCoefficientFunctor
      presentation Choice choiceExists :=
  descend_unique (literalInverseBigonPresentation presentation)
    (literalCoefficientFunctor presentation Choice choiceExists)
    (literalCoefficientRespectsInverseBigons
      presentation Choice choiceExists) candidate recovery

/-- Specific uniqueness/extensionality for the descended normal functor. -/
theorem quotientNormalCoordinateFunctor_unique
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (candidate : LiteralInverseBigonQuotient presentation ⥤
      MorsePathGroupoid
        (SelectedSemanticMorseFamily Choice choiceExists))
    (recovery : literalInverseBigonQuotientFunctor presentation ⋙ candidate =
      normalCoordinateFunctor presentation Choice choiceExists) :
    candidate = quotientNormalCoordinateFunctor
      presentation Choice choiceExists :=
  descend_unique (literalInverseBigonPresentation presentation)
    (normalCoordinateFunctor presentation Choice choiceExists)
    (normalCoordinateRespectsInverseBigons
      presentation Choice choiceExists) candidate recovery

/-- Specific uniqueness/extensionality for every descended selected functor. -/
theorem quotientSelectedLocalizationFunctor_unique
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (candidate : LiteralInverseBigonQuotient presentation ⥤
      MorsePathGroupoid
        (SelectedSemanticMorseFamily Choice choiceExists))
    (recovery : literalInverseBigonQuotientFunctor presentation ⋙ candidate =
      literalToMorseFunctor
        presentation Choice choiceExists selectedChoice) :
    candidate = quotientSelectedLocalizationFunctor
      presentation Choice choiceExists selectedChoice :=
  descend_unique (literalInverseBigonPresentation presentation)
    (literalToMorseFunctor
      presentation Choice choiceExists selectedChoice)
    (selectedLocalizationRespectsInverseBigons
      presentation Choice choiceExists selectedChoice) candidate recovery

/-- Work-119's discrete factorization survives quotient descent exactly. -/
theorem quotientNormalCoordinateFunctor_eq_factorization
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    quotientNormalCoordinateFunctor presentation Choice choiceExists =
      quotientLiteralCoefficientFunctor presentation Choice choiceExists ⋙
        normalObjectEmbedding Choice choiceExists := by
  apply quotientFunctor_ext
    (literalInverseBigonPresentation presentation)
  have normalRecovery :
      twoQuotientFunctor (literalInverseBigonPresentation presentation) ⋙
          quotientNormalCoordinateFunctor
            presentation Choice choiceExists =
        normalCoordinateFunctor presentation Choice choiceExists := by
    simpa [literalInverseBigonQuotientFunctor] using
      quotientNormalCoordinateFunctor_restrict
        presentation Choice choiceExists
  have coefficientRecovery :
      twoQuotientFunctor (literalInverseBigonPresentation presentation) ⋙
          quotientLiteralCoefficientFunctor
            presentation Choice choiceExists =
        literalCoefficientFunctor presentation Choice choiceExists := by
    simpa [literalInverseBigonQuotientFunctor] using
      quotientLiteralCoefficientFunctor_restrict
        presentation Choice choiceExists
  calc
    twoQuotientFunctor (literalInverseBigonPresentation presentation) ⋙
          quotientNormalCoordinateFunctor
            presentation Choice choiceExists =
        normalCoordinateFunctor presentation Choice choiceExists :=
      normalRecovery
    _ = literalCoefficientFunctor presentation Choice choiceExists ⋙
          normalObjectEmbedding Choice choiceExists :=
      normalCoordinateFunctor_eq_factorization
        presentation Choice choiceExists
    _ = (twoQuotientFunctor
          (literalInverseBigonPresentation presentation) ⋙
            quotientLiteralCoefficientFunctor
              presentation Choice choiceExists) ⋙
          normalObjectEmbedding Choice choiceExists :=
      congrArg (fun functor => functor ⋙
        normalObjectEmbedding Choice choiceExists) coefficientRecovery.symm
    _ = twoQuotientFunctor
          (literalInverseBigonPresentation presentation) ⋙
        (quotientLiteralCoefficientFunctor
            presentation Choice choiceExists ⋙
          normalObjectEmbedding Choice choiceExists) := rfl

/-- Work-118's change-of-choice isomorphism descended between every pair of
selected quotient functors. -/
noncomputable def quotientChoiceChangeNatIso
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere) :
    quotientSelectedLocalizationFunctor
        presentation Choice choiceExists left ≅
      quotientSelectedLocalizationFunctor
        presentation Choice choiceExists right :=
  descendNatIso (literalInverseBigonPresentation presentation)
    (selectedLocalizationRespectsInverseBigons
      presentation Choice choiceExists left)
    (selectedLocalizationRespectsInverseBigons
      presentation Choice choiceExists right)
    (choiceChangeNatIso presentation Choice choiceExists left right)

/-- Work-119's selected-to-normal isomorphism descended to the quotient. -/
noncomputable def quotientNormalCoordinateNatIso
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    quotientSelectedLocalizationFunctor
        presentation Choice choiceExists selectedChoice ≅
      quotientNormalCoordinateFunctor
        presentation Choice choiceExists :=
  descendNatIso (literalInverseBigonPresentation presentation)
    (selectedLocalizationRespectsInverseBigons
      presentation Choice choiceExists selectedChoice)
    (normalCoordinateRespectsInverseBigons
      presentation Choice choiceExists)
    (normalCoordinateNatIso
      presentation Choice choiceExists selectedChoice)

@[simp] theorem quotientChoiceChangeNatIso_hom_app
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (quotientChoiceChangeNatIso
        presentation Choice choiceExists left right).hom.app
          ((literalInverseBigonQuotientFunctor presentation).obj object) =
      (choiceChangeNatIso
        presentation Choice choiceExists left right).hom.app object := by
  simp [quotientChoiceChangeNatIso, descendNatIso,
    literalInverseBigonQuotientFunctor]
  aesop

set_option backward.isDefEq.respectTransparency.types false in
@[simp] theorem quotientChoiceChangeNatIso_inv_app
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (quotientChoiceChangeNatIso
        presentation Choice choiceExists left right).inv.app
          ((literalInverseBigonQuotientFunctor presentation).obj object) =
      (choiceChangeNatIso
        presentation Choice choiceExists left right).inv.app object := by
  rw [← cancel_mono
    ((quotientChoiceChangeNatIso
      presentation Choice choiceExists left right).hom.app
        ((literalInverseBigonQuotientFunctor presentation).obj object))]
  rw [Iso.inv_hom_id_app]
  rw [quotientChoiceChangeNatIso_hom_app]
  exact Iso.inv_hom_id_app
    (choiceChangeNatIso
      presentation Choice choiceExists left right) object |>.symm

@[simp] theorem quotientNormalCoordinateNatIso_hom_app
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (quotientNormalCoordinateNatIso
        presentation Choice choiceExists selectedChoice).hom.app
          ((literalInverseBigonQuotientFunctor presentation).obj object) =
      (normalCoordinateNatIso
        presentation Choice choiceExists selectedChoice).hom.app object := by
  simp [quotientNormalCoordinateNatIso, descendNatIso,
    literalInverseBigonQuotientFunctor]
  aesop

set_option backward.isDefEq.respectTransparency.types false in
@[simp] theorem quotientNormalCoordinateNatIso_inv_app
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (quotientNormalCoordinateNatIso
        presentation Choice choiceExists selectedChoice).inv.app
          ((literalInverseBigonQuotientFunctor presentation).obj object) =
      (normalCoordinateNatIso
        presentation Choice choiceExists selectedChoice).inv.app object := by
  rw [← cancel_mono
    ((quotientNormalCoordinateNatIso
      presentation Choice choiceExists selectedChoice).hom.app
        ((literalInverseBigonQuotientFunctor presentation).obj object))]
  rw [Iso.inv_hom_id_app]
  rw [quotientNormalCoordinateNatIso_hom_app]
  exact Iso.inv_hom_id_app
    (normalCoordinateNatIso
      presentation Choice choiceExists selectedChoice) object |>.symm

/-- Change of choice in the quotient is still exactly passage through the
single descended normal-coordinate functor. -/
theorem quotientChoiceChangeNatIso_eq_normalCoordinate
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere) :
    quotientChoiceChangeNatIso
        presentation Choice choiceExists left right =
      quotientNormalCoordinateNatIso
          presentation Choice choiceExists left ≪≫
        (quotientNormalCoordinateNatIso
          presentation Choice choiceExists right).symm := by
  apply Iso.ext
  apply quotientNatTrans_ext
    (literalInverseBigonPresentation presentation)
  apply NatTrans.ext
  funext object
  change
    (quotientChoiceChangeNatIso
        presentation Choice choiceExists left right).hom.app
          ((literalInverseBigonQuotientFunctor presentation).obj object) =
      (quotientNormalCoordinateNatIso
          presentation Choice choiceExists left).hom.app
            ((literalInverseBigonQuotientFunctor presentation).obj object) ≫
        (quotientNormalCoordinateNatIso
          presentation Choice choiceExists right).inv.app
            ((literalInverseBigonQuotientFunctor presentation).obj object)
  rw [quotientChoiceChangeNatIso_hom_app,
    quotientNormalCoordinateNatIso_hom_app,
    quotientNormalCoordinateNatIso_inv_app]
  have equality := congrArg Iso.hom
    (choiceChangeNatIso_eq_normalCoordinate
      presentation Choice choiceExists left right)
  exact congrArg (fun transformation => transformation.app object) equality

/-! ## The descended codiscrete diagram and its trivialization -/

/-- All descended selected functors and descended change maps form the full
codiscrete choice diagram on the quotient. -/
noncomputable def quotientChoiceLocalizationDiagram
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Codiscrete ((sphere : SemanticSphere) → Choice sphere) ⥤
      (LiteralInverseBigonQuotient presentation ⥤
        MorsePathGroupoid
          (SelectedSemanticMorseFamily Choice choiceExists)) where
  obj selected := quotientSelectedLocalizationFunctor
    presentation Choice choiceExists selected.as
  map {source target} _ := (quotientChoiceChangeNatIso
    presentation Choice choiceExists source.as target.as).hom
  map_id selected := by
    apply quotientNatTrans_ext
      (literalInverseBigonPresentation presentation)
    apply NatTrans.ext
    funext object
    change
      (quotientChoiceChangeNatIso
          presentation Choice choiceExists selected.as selected.as).hom.app
            ((literalInverseBigonQuotientFunctor presentation).obj object) =
        𝟙 _
    rw [quotientChoiceChangeNatIso_hom_app]
    have equality := congrArg Iso.hom
      (choiceChangeNatIso_identity
        presentation Choice choiceExists selected.as)
    exact congrArg (fun transformation => transformation.app object) equality
  map_comp {source middle target} _ _ := by
    apply quotientNatTrans_ext
      (literalInverseBigonPresentation presentation)
    apply NatTrans.ext
    funext object
    change
      (quotientChoiceChangeNatIso
          presentation Choice choiceExists source.as target.as).hom.app
            ((literalInverseBigonQuotientFunctor presentation).obj object) =
        (quotientChoiceChangeNatIso
            presentation Choice choiceExists source.as middle.as).hom.app
              ((literalInverseBigonQuotientFunctor presentation).obj object) ≫
          (quotientChoiceChangeNatIso
            presentation Choice choiceExists middle.as target.as).hom.app
              ((literalInverseBigonQuotientFunctor presentation).obj object)
    rw [quotientChoiceChangeNatIso_hom_app,
      quotientChoiceChangeNatIso_hom_app,
      quotientChoiceChangeNatIso_hom_app]
    have equality := congrArg Iso.hom
      (choiceChangeNatIso_cocycle
        presentation Choice choiceExists
        source.as middle.as target.as)
    exact (congrArg
      (fun transformation => transformation.app object) equality).symm

/-- The constant quotient diagram at the descended normal-coordinate functor. -/
noncomputable def quotientNormalCoordinateConstantDiagram
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Codiscrete ((sphere : SemanticSphere) → Choice sphere) ⥤
      (LiteralInverseBigonQuotient presentation ⥤
        MorsePathGroupoid
          (SelectedSemanticMorseFamily Choice choiceExists)) :=
  (Functor.const (Codiscrete
    ((sphere : SemanticSphere) → Choice sphere))).obj
      (quotientNormalCoordinateFunctor
        presentation Choice choiceExists)

/-- The descended normal isomorphisms trivialize the whole quotient choice
diagram at once. -/
noncomputable def quotientChoiceLocalizationTrivialization
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    quotientChoiceLocalizationDiagram
        presentation Choice choiceExists ≅
      quotientNormalCoordinateConstantDiagram
        presentation Choice choiceExists :=
  NatIso.ofComponents
    (fun selected => quotientNormalCoordinateNatIso
      presentation Choice choiceExists selected.as)
    (by
      intro source target arrow
      apply quotientNatTrans_ext
        (literalInverseBigonPresentation presentation)
      apply NatTrans.ext
      funext object
      change
        (quotientChoiceChangeNatIso
            presentation Choice choiceExists source.as target.as).hom.app
              ((literalInverseBigonQuotientFunctor presentation).obj object) ≫
          (quotientNormalCoordinateNatIso
            presentation Choice choiceExists target.as).hom.app
              ((literalInverseBigonQuotientFunctor presentation).obj object) =
        (quotientNormalCoordinateNatIso
          presentation Choice choiceExists source.as).hom.app
            ((literalInverseBigonQuotientFunctor presentation).obj object)
      rw [quotientChoiceChangeNatIso_hom_app,
        quotientNormalCoordinateNatIso_hom_app,
        quotientNormalCoordinateNatIso_hom_app]
      have naturality :=
        (choiceLocalizationTrivialization
          presentation Choice choiceExists).hom.naturality arrow
      exact congrArg
        (fun transformation => transformation.app object) naturality)

@[simp] theorem quotientChoiceLocalizationTrivialization_hom_app
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selected : Codiscrete
      ((sphere : SemanticSphere) → Choice sphere)) :
    (quotientChoiceLocalizationTrivialization
      presentation Choice choiceExists).hom.app selected =
      (quotientNormalCoordinateNatIso
        presentation Choice choiceExists selected.as).hom := rfl

@[simp] theorem quotientChoiceLocalizationDiagram_obj_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selected : Codiscrete
      ((sphere : SemanticSphere) → Choice sphere)) :
    literalInverseBigonQuotientFunctor presentation ⋙
        (quotientChoiceLocalizationDiagram
          presentation Choice choiceExists).obj selected =
      (choiceLocalizationDiagram
        presentation Choice choiceExists).obj selected :=
  quotientSelectedLocalizationFunctor_restrict
    presentation Choice choiceExists selected.as

@[simp] theorem quotientChoiceLocalizationDiagram_map_app_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    {source target : Codiscrete
      ((sphere : SemanticSphere) → Choice sphere)}
    (arrow : source ⟶ target)
    (object : LiteralPathGroupoid presentation) :
    ((quotientChoiceLocalizationDiagram
        presentation Choice choiceExists).map arrow).app
          ((literalInverseBigonQuotientFunctor presentation).obj object) =
      ((choiceLocalizationDiagram
        presentation Choice choiceExists).map arrow).app object :=
  quotientChoiceChangeNatIso_hom_app
    presentation Choice choiceExists source.as target.as object

@[simp] theorem quotientNormalCoordinateConstantDiagram_obj_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selected : Codiscrete
      ((sphere : SemanticSphere) → Choice sphere)) :
    literalInverseBigonQuotientFunctor presentation ⋙
        (quotientNormalCoordinateConstantDiagram
          presentation Choice choiceExists).obj selected =
      (normalCoordinateConstantDiagram
        presentation Choice choiceExists).obj selected :=
  quotientNormalCoordinateFunctor_restrict
    presentation Choice choiceExists

/-! ## Connected components of the actual two-quotient -/

/-- A zigzag in a Work-120 quotient lifts along the object synonym.  Every
intermediate quotient object has an `as` representative, and fullness lifts
each individual zag. -/
theorem twoQuotient_reflects_zigzag
    {C : Type u} [Groupoid.{v} C]
    (presentation : TypedTwoPresentation.{u, v, w} C)
    {source target : TwoQuotient presentation}
    (connected : Zigzag source target) :
    Zigzag source.as target.as := by
  refine connected.lift (fun object => object.as) ?_
  intro left right zag
  rcases left with ⟨left⟩
  rcases right with ⟨right⟩
  exact zag_of_zag_obj
    (CategoryTheory.Quotient.functor presentation.homRel) zag

/-- The canonical functor to any Work-120 quotient induces an equivalence on
connected components.  Fullness reflects zigzags; the quotient object type is
only a synonym for the original object type. -/
noncomputable def twoQuotientConnectedComponentsEquiv
    {C : Type u} [Groupoid.{v} C]
    (presentation : TypedTwoPresentation.{u, v, w} C) :
    ConnectedComponents C ≃
      ConnectedComponents (TwoQuotient presentation) where
  toFun := (twoQuotientFunctor presentation).mapConnectedComponents
  invFun := Quotient.lift
    (fun object => CategoryTheory.ConnectedComponents.mk object.as)
    (by
      intro source target connected
      apply Quotient.sound
      exact twoQuotient_reflects_zigzag presentation connected)
  left_inv component := by
    refine Quotient.inductionOn component ?_
    intro object
    rfl
  right_inv component := by
    refine Quotient.inductionOn component ?_
    rintro ⟨object⟩
    rfl

/-- Connected components of the inverse-bigon quotient are canonically the
same as those of the literal free groupoid. -/
noncomputable def literalInverseBigonConnectedComponentsEquiv
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation] :
    ConnectedComponents (LiteralPathGroupoid presentation) ≃
      ConnectedComponents (LiteralInverseBigonQuotient presentation) :=
  twoQuotientConnectedComponentsEquiv
    (literalInverseBigonPresentation presentation)

/-- Identify quotient categorical components directly with the semantic
literal component quotient. -/
noncomputable def literalInverseBigonCategoricalComponentEquiv
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation] :
    ConnectedComponents (LiteralInverseBigonQuotient presentation) ≃
      LiteralPresentationComponent presentation.semantic :=
  (literalInverseBigonConnectedComponentsEquiv presentation).symm.trans
    (literalCategoricalComponentEquiv presentation)

@[simp] theorem literalInverseBigonCategoricalComponentEquiv_class
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (object : Literal) :
    literalInverseBigonCategoricalComponentEquiv presentation
        (CategoryTheory.ConnectedComponents.mk
          ((literalInverseBigonQuotientFunctor presentation).obj
            (literalGroupoidObject
              (presentation := presentation) object))) =
      literalPresentationComponentClass presentation.semantic object := rfl

/-! ## The descended normal-coordinate map on pi0 -/

/-- Transport the connected-components map of the genuinely descended normal
functor across the proved quotient component equivalence. -/
noncomputable def quotientNormalCoordinateFunctorPi0
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    LiteralPresentationComponent presentation.semantic →
      MorseComponent
        (SelectedSemanticMorseFamily Choice choiceExists) :=
  fun component =>
    morseCategoricalComponentEquiv
      (SelectedSemanticMorseFamily Choice choiceExists)
      ((quotientNormalCoordinateFunctor
          presentation Choice choiceExists).mapConnectedComponents
        ((literalInverseBigonCategoricalComponentEquiv
          presentation).symm component))

@[simp] theorem quotientNormalCoordinateFunctorPi0_class
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (object : Literal) :
    quotientNormalCoordinateFunctorPi0 presentation Choice choiceExists
        (literalPresentationComponentClass
          presentation.semantic object) =
      componentClass
        (SelectedSemanticMorseFamily Choice choiceExists)
        (.normal (realizedCoefficient
          (SelectedSemanticMorseFamily Choice choiceExists)
          (presentation.semantic.sphere object))) := rfl

/-- The quotient-induced pi0 map is exactly Work-119's normal-coordinate
map; quotienting the declared inverse bigons changes no objects or components. -/
theorem quotientNormalCoordinateFunctorPi0_eq_work119
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    quotientNormalCoordinateFunctorPi0
        presentation Choice choiceExists =
      normalCoordinateFunctorPi0
        presentation Choice choiceExists := by
  funext component
  refine Quotient.inductionOn component ?_
  intro object
  rfl

/-- Consequently the descended categorical pi0 map is Work-114's frozen
comparison `c`. -/
theorem quotientNormalCoordinateFunctorPi0_eq_c
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    quotientNormalCoordinateFunctorPi0
        presentation Choice choiceExists =
      literalToMorseComponent
        presentation.semantic Choice choiceExists := by
  rw [quotientNormalCoordinateFunctorPi0_eq_work119]
  exact normalCoordinateFunctorPi0_eq_c
    presentation Choice choiceExists

theorem quotientNormalCoordinateFunctorPi0_surjective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Function.Surjective
      (quotientNormalCoordinateFunctorPi0
        presentation Choice choiceExists) := by
  rw [quotientNormalCoordinateFunctorPi0_eq_work119]
  exact normalCoordinateFunctorPi0_surjective
    presentation Choice choiceExists

theorem quotientNormalCoordinateFunctorPi0_not_injective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    {Separator : Type w}
    (stabilization : UniformResidualStabilization
      presentation.semantic Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (polynomial : SemanticPhiImage) :
    ¬ Function.Injective
      (quotientNormalCoordinateFunctorPi0
        presentation Choice choiceExists) := by
  rw [quotientNormalCoordinateFunctorPi0_eq_work119]
  exact normalCoordinateFunctorPi0_not_injective
    presentation stabilization Choice choiceExists polynomial

theorem quotientNormalCoordinateFunctorPi0_not_bijective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    [HasRegisteredReverse presentation]
    {Separator : Type w}
    (stabilization : UniformResidualStabilization
      presentation.semantic Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (polynomial : SemanticPhiImage) :
    ¬ Function.Bijective
      (quotientNormalCoordinateFunctorPi0
        presentation Choice choiceExists) := by
  intro bijective
  exact quotientNormalCoordinateFunctorPi0_not_injective
    presentation stabilization Choice choiceExists polynomial bijective.1

/-! ## The unconditional symmetric Work-121 localization -/

/-- The public inverse-bigon presentation for the unconditional symmetric
completion of the original directed presentation. -/
def symmetricInverseBigonPresentation
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) :
    TypedTwoPresentation
      (LiteralPathGroupoid (symmetricArrowPresentation presentation)) :=
  literalInverseBigonPresentation
    (symmetricArrowPresentation presentation)

/-- The public Work-121 quotient.  It retains the same raw object type and
adds converse generator tokens; it does not identify or discard histories. -/
abbrev SymmetricInverseBigonQuotient
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) :=
  LiteralInverseBigonQuotient
    (symmetricArrowPresentation presentation)

/-- Canonical functor from the symmetric literal free groupoid to its
inverse-bigon quotient. -/
def symmetricInverseBigonQuotientFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) :
    LiteralPathGroupoid (symmetricArrowPresentation presentation) ⥤
      SymmetricInverseBigonQuotient presentation :=
  literalInverseBigonQuotientFunctor
    (symmetricArrowPresentation presentation)

/-- Soundness of the positive symmetric generator followed by its new
constructor-toggled registered reverse. -/
theorem symmetricInverseBigon_sound
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {source target : Literal}
    (generator : SymmetricLiteralGenerator presentation source target) :
    (symmetricInverseBigonQuotientFunctor presentation).map
        (positiveLiteralGenerator generator ≫
          positiveLiteralGenerator (registeredReverse generator)) =
      𝟙 _ :=
  inverseBigon_sound
    (symmetricArrowPresentation presentation) generator

/-- Soundness of the reverse-first orientation of the symmetric bigon. -/
theorem symmetricInverseBigonReverse_sound
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {source target : Literal}
    (generator : SymmetricLiteralGenerator presentation source target) :
    (symmetricInverseBigonQuotientFunctor presentation).map
        (positiveLiteralGenerator (registeredReverse generator) ≫
          positiveLiteralGenerator generator) =
      𝟙 _ :=
  inverseBigonReverse_sound
    (symmetricArrowPresentation presentation) generator

/-- Only the newly supplied symmetric generator's registered reverse is
identified with formal inverse, and only after the declared bigon quotient. -/
theorem symmetric_mapped_registeredReverse_eq_formalInverse
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {source target : Literal}
    (generator : SymmetricLiteralGenerator presentation source target) :
    (symmetricInverseBigonQuotientFunctor presentation).map
        (positiveLiteralGenerator (registeredReverse generator)) =
      Groupoid.inv
        ((symmetricInverseBigonQuotientFunctor presentation).map
          (positiveLiteralGenerator generator)) :=
  mapped_registeredReverse_eq_formalInverse
    (symmetricArrowPresentation presentation) generator

/-! ### Recovery along the raw forward inclusion -/

/-- Restricting the symmetric coefficient functor to raw forward generators
recovers the original Work-119 coefficient functor exactly. -/
theorem symmetricLiteralCoefficientFunctor_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    symmetricForwardFunctor presentation ⋙
        literalCoefficientFunctor
          (symmetricArrowPresentation presentation)
          Choice choiceExists =
      literalCoefficientFunctor presentation Choice choiceExists := by
  apply Quiver.FreeGroupoid.lift_unique
    (literalCoefficientPrefunctor presentation Choice choiceExists)
  fapply Prefunctor.ext
  · intro object
    rfl
  · intro source target generator
    exact Subsingleton.elim _ _

/-- Restricting the symmetric normal-coordinate functor recovers Work-119's
original normal-coordinate functor. -/
theorem symmetricNormalCoordinateFunctor_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    symmetricForwardFunctor presentation ⋙
        normalCoordinateFunctor
          (symmetricArrowPresentation presentation)
          Choice choiceExists =
      normalCoordinateFunctor presentation Choice choiceExists := by
  rw [normalCoordinateFunctor_eq_factorization,
    normalCoordinateFunctor_eq_factorization]
  calc
    symmetricForwardFunctor presentation ⋙
        (literalCoefficientFunctor
            (symmetricArrowPresentation presentation)
            Choice choiceExists ⋙
          normalObjectEmbedding Choice choiceExists) =
      (symmetricForwardFunctor presentation ⋙
          literalCoefficientFunctor
            (symmetricArrowPresentation presentation)
            Choice choiceExists) ⋙
        normalObjectEmbedding Choice choiceExists := rfl
    _ = literalCoefficientFunctor presentation Choice choiceExists ⋙
          normalObjectEmbedding Choice choiceExists :=
      congrArg (fun functor => functor ⋙
        normalObjectEmbedding Choice choiceExists)
        (symmetricLiteralCoefficientFunctor_restrict
          presentation Choice choiceExists)

set_option backward.isDefEq.respectTransparency.types false in
/-- On one raw forward generator, the symmetric selected localization has
exactly the original Work-117 roof. -/
theorem symmetricLiteralToMorseFunctor_on_forward
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    {source target : Literal}
    (generator : presentation.Generator source target) :
    (literalToMorseFunctor
        (symmetricArrowPresentation presentation)
        Choice choiceExists selectedChoice).map
      (positiveLiteralGenerator
        (presentation := symmetricArrowPresentation presentation)
        (SymmetricLiteralGenerator.forward generator)) =
      literalGeneratorMorseRoof
        presentation Choice choiceExists selectedChoice generator := by
  have image := literalToMorseFunctor_on_generator
    (symmetricArrowPresentation presentation)
    Choice choiceExists selectedChoice
    (SymmetricLiteralGenerator.forward generator)
  exact image.trans (by
    simp only [literalGeneratorMorseRoof,
      symmetricArrowPresentation, symmetricSemanticPresentation])

/-- Restricting every symmetric selected functor to raw forward generators
recovers its original Work-117 selected functor. -/
theorem symmetricSelectedLocalizationFunctor_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    symmetricForwardFunctor presentation ⋙
        literalToMorseFunctor
          (symmetricArrowPresentation presentation)
          Choice choiceExists selectedChoice =
      literalToMorseFunctor
        presentation Choice choiceExists selectedChoice := by
  apply Quiver.FreeGroupoid.lift_unique
    (literalToMorsePrefunctor
      presentation Choice choiceExists selectedChoice)
  fapply Prefunctor.ext
  · intro object
    rfl
  · intro source target generator
    exact symmetricLiteralToMorseFunctor_on_forward
      presentation Choice choiceExists selectedChoice generator

/-! ### Explicit symmetric quotient descents -/

noncomputable abbrev symmetricQuotientLiteralCoefficientFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    SymmetricInverseBigonQuotient presentation ⥤
      Discrete (ImageCoefficient
        (SelectedSemanticMorseFamily Choice choiceExists)) :=
  quotientLiteralCoefficientFunctor
    (symmetricArrowPresentation presentation) Choice choiceExists

noncomputable abbrev symmetricQuotientNormalCoordinateFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    SymmetricInverseBigonQuotient presentation ⥤
      MorsePathGroupoid
        (SelectedSemanticMorseFamily Choice choiceExists) :=
  quotientNormalCoordinateFunctor
    (symmetricArrowPresentation presentation) Choice choiceExists

noncomputable abbrev symmetricQuotientSelectedLocalizationFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    SymmetricInverseBigonQuotient presentation ⥤
      MorsePathGroupoid
        (SelectedSemanticMorseFamily Choice choiceExists) :=
  quotientSelectedLocalizationFunctor
    (symmetricArrowPresentation presentation)
    Choice choiceExists selectedChoice

noncomputable abbrev symmetricQuotientChoiceChangeNatIso
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere) :
    symmetricQuotientSelectedLocalizationFunctor
        presentation Choice choiceExists left ≅
      symmetricQuotientSelectedLocalizationFunctor
        presentation Choice choiceExists right :=
  quotientChoiceChangeNatIso
    (symmetricArrowPresentation presentation)
    Choice choiceExists left right

noncomputable abbrev symmetricQuotientNormalCoordinateNatIso
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    symmetricQuotientSelectedLocalizationFunctor
        presentation Choice choiceExists selectedChoice ≅
      symmetricQuotientNormalCoordinateFunctor
        presentation Choice choiceExists :=
  quotientNormalCoordinateNatIso
    (symmetricArrowPresentation presentation)
    Choice choiceExists selectedChoice

noncomputable abbrev symmetricQuotientChoiceLocalizationDiagram
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Codiscrete ((sphere : SemanticSphere) → Choice sphere) ⥤
      (SymmetricInverseBigonQuotient presentation ⥤
        MorsePathGroupoid
          (SelectedSemanticMorseFamily Choice choiceExists)) :=
  quotientChoiceLocalizationDiagram
    (symmetricArrowPresentation presentation) Choice choiceExists

noncomputable abbrev symmetricQuotientNormalCoordinateConstantDiagram
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Codiscrete ((sphere : SemanticSphere) → Choice sphere) ⥤
      (SymmetricInverseBigonQuotient presentation ⥤
        MorsePathGroupoid
          (SelectedSemanticMorseFamily Choice choiceExists)) :=
  quotientNormalCoordinateConstantDiagram
    (symmetricArrowPresentation presentation) Choice choiceExists

noncomputable abbrev symmetricQuotientChoiceLocalizationTrivialization
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    symmetricQuotientChoiceLocalizationDiagram
        presentation Choice choiceExists ≅
      symmetricQuotientNormalCoordinateConstantDiagram
        presentation Choice choiceExists :=
  quotientChoiceLocalizationTrivialization
    (symmetricArrowPresentation presentation) Choice choiceExists

set_option backward.isDefEq.respectTransparency.types false in
@[simp] theorem symmetricQuotientChoiceChangeNatIso_hom_app_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (symmetricQuotientChoiceChangeNatIso
        presentation Choice choiceExists left right).hom.app
          ((symmetricInverseBigonQuotientFunctor presentation).obj
            ((symmetricForwardFunctor presentation).obj object)) =
      (choiceChangeNatIso
        presentation Choice choiceExists left right).hom.app object := by
  have descended := quotientChoiceChangeNatIso_hom_app
    (symmetricArrowPresentation presentation)
    Choice choiceExists left right
    ((symmetricForwardFunctor presentation).obj object)
  exact descended.trans rfl

set_option backward.isDefEq.respectTransparency.types false in
@[simp] theorem symmetricQuotientNormalCoordinateNatIso_hom_app_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (symmetricQuotientNormalCoordinateNatIso
        presentation Choice choiceExists selectedChoice).hom.app
          ((symmetricInverseBigonQuotientFunctor presentation).obj
            ((symmetricForwardFunctor presentation).obj object)) =
      (normalCoordinateNatIso
        presentation Choice choiceExists selectedChoice).hom.app object := by
  have descended := quotientNormalCoordinateNatIso_hom_app
    (symmetricArrowPresentation presentation)
    Choice choiceExists selectedChoice
    ((symmetricForwardFunctor presentation).obj object)
  exact descended.trans rfl

theorem symmetricQuotientLiteralCoefficientFunctor_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    symmetricForwardFunctor presentation ⋙
        (symmetricInverseBigonQuotientFunctor presentation ⋙
          symmetricQuotientLiteralCoefficientFunctor
            presentation Choice choiceExists) =
      literalCoefficientFunctor presentation Choice choiceExists := by
  calc
    symmetricForwardFunctor presentation ⋙
        (symmetricInverseBigonQuotientFunctor presentation ⋙
          symmetricQuotientLiteralCoefficientFunctor
            presentation Choice choiceExists) =
      symmetricForwardFunctor presentation ⋙
        literalCoefficientFunctor
          (symmetricArrowPresentation presentation)
          Choice choiceExists :=
      congrArg (fun functor => symmetricForwardFunctor presentation ⋙ functor)
        (quotientLiteralCoefficientFunctor_restrict
          (symmetricArrowPresentation presentation) Choice choiceExists)
    _ = literalCoefficientFunctor presentation Choice choiceExists :=
      symmetricLiteralCoefficientFunctor_restrict
        presentation Choice choiceExists

theorem symmetricQuotientNormalCoordinateFunctor_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    symmetricForwardFunctor presentation ⋙
        (symmetricInverseBigonQuotientFunctor presentation ⋙
          symmetricQuotientNormalCoordinateFunctor
            presentation Choice choiceExists) =
      normalCoordinateFunctor presentation Choice choiceExists := by
  calc
    symmetricForwardFunctor presentation ⋙
        (symmetricInverseBigonQuotientFunctor presentation ⋙
          symmetricQuotientNormalCoordinateFunctor
            presentation Choice choiceExists) =
      symmetricForwardFunctor presentation ⋙
        normalCoordinateFunctor
          (symmetricArrowPresentation presentation)
          Choice choiceExists :=
      congrArg (fun functor => symmetricForwardFunctor presentation ⋙ functor)
        (quotientNormalCoordinateFunctor_restrict
          (symmetricArrowPresentation presentation) Choice choiceExists)
    _ = normalCoordinateFunctor presentation Choice choiceExists :=
      symmetricNormalCoordinateFunctor_restrict
        presentation Choice choiceExists

theorem symmetricQuotientSelectedLocalizationFunctor_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    symmetricForwardFunctor presentation ⋙
        (symmetricInverseBigonQuotientFunctor presentation ⋙
          symmetricQuotientSelectedLocalizationFunctor
            presentation Choice choiceExists selectedChoice) =
      literalToMorseFunctor
        presentation Choice choiceExists selectedChoice := by
  calc
    symmetricForwardFunctor presentation ⋙
        (symmetricInverseBigonQuotientFunctor presentation ⋙
          symmetricQuotientSelectedLocalizationFunctor
            presentation Choice choiceExists selectedChoice) =
      symmetricForwardFunctor presentation ⋙
        literalToMorseFunctor
          (symmetricArrowPresentation presentation)
          Choice choiceExists selectedChoice :=
      congrArg (fun functor => symmetricForwardFunctor presentation ⋙ functor)
        (quotientSelectedLocalizationFunctor_restrict
          (symmetricArrowPresentation presentation)
          Choice choiceExists selectedChoice)
    _ = literalToMorseFunctor
          presentation Choice choiceExists selectedChoice :=
      symmetricSelectedLocalizationFunctor_restrict
        presentation Choice choiceExists selectedChoice

@[simp] theorem symmetricQuotientChoiceLocalizationDiagram_obj_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selected : Codiscrete
      ((sphere : SemanticSphere) → Choice sphere)) :
    symmetricForwardFunctor presentation ⋙
        (symmetricInverseBigonQuotientFunctor presentation ⋙
          (symmetricQuotientChoiceLocalizationDiagram
            presentation Choice choiceExists).obj selected) =
      (choiceLocalizationDiagram
        presentation Choice choiceExists).obj selected :=
  symmetricQuotientSelectedLocalizationFunctor_restrict
    presentation Choice choiceExists selected.as

@[simp] theorem symmetricQuotientChoiceLocalizationDiagram_map_app_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    {source target : Codiscrete
      ((sphere : SemanticSphere) → Choice sphere)}
    (arrow : source ⟶ target)
    (object : LiteralPathGroupoid presentation) :
    ((symmetricQuotientChoiceLocalizationDiagram
        presentation Choice choiceExists).map arrow).app
          ((symmetricInverseBigonQuotientFunctor presentation).obj
            ((symmetricForwardFunctor presentation).obj object)) =
      ((choiceLocalizationDiagram
        presentation Choice choiceExists).map arrow).app object :=
  symmetricQuotientChoiceChangeNatIso_hom_app_restrict
    presentation Choice choiceExists source.as target.as object

@[simp] theorem symmetricQuotientNormalCoordinateDiagram_obj_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selected : Codiscrete
      ((sphere : SemanticSphere) → Choice sphere)) :
    symmetricForwardFunctor presentation ⋙
        (symmetricInverseBigonQuotientFunctor presentation ⋙
          (symmetricQuotientNormalCoordinateConstantDiagram
            presentation Choice choiceExists).obj selected) =
      (normalCoordinateConstantDiagram
        presentation Choice choiceExists).obj selected :=
  symmetricQuotientNormalCoordinateFunctor_restrict
    presentation Choice choiceExists

@[simp] theorem symmetricQuotientChoiceLocalizationTrivialization_hom_app_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selected : Codiscrete
      ((sphere : SemanticSphere) → Choice sphere))
    (object : LiteralPathGroupoid presentation) :
    ((symmetricQuotientChoiceLocalizationTrivialization
        presentation Choice choiceExists).hom.app selected).app
          ((symmetricInverseBigonQuotientFunctor presentation).obj
            ((symmetricForwardFunctor presentation).obj object)) =
      ((choiceLocalizationTrivialization
        presentation Choice choiceExists).hom.app selected).app object :=
  symmetricQuotientNormalCoordinateNatIso_hom_app_restrict
    presentation Choice choiceExists selected.as object

theorem symmetricQuotientNormalCoordinateFunctor_eq_factorization
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    symmetricQuotientNormalCoordinateFunctor
        presentation Choice choiceExists =
      symmetricQuotientLiteralCoefficientFunctor
          presentation Choice choiceExists ⋙
        normalObjectEmbedding Choice choiceExists :=
  quotientNormalCoordinateFunctor_eq_factorization
    (symmetricArrowPresentation presentation) Choice choiceExists

theorem symmetricQuotientChoiceChangeNatIso_eq_normalCoordinate
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere) :
    symmetricQuotientChoiceChangeNatIso
        presentation Choice choiceExists left right =
      symmetricQuotientNormalCoordinateNatIso
          presentation Choice choiceExists left ≪≫
        (symmetricQuotientNormalCoordinateNatIso
          presentation Choice choiceExists right).symm :=
  quotientChoiceChangeNatIso_eq_normalCoordinate
    (symmetricArrowPresentation presentation)
    Choice choiceExists left right

/-! ### The symmetric quotient's honest pi0 comparison -/

/-- Components of the public symmetric inverse-bigon quotient are the
original directed presentation's semantic components. -/
noncomputable def symmetricInverseBigonCategoricalComponentEquiv
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) :
    ConnectedComponents (SymmetricInverseBigonQuotient presentation) ≃
      LiteralPresentationComponent presentation.semantic :=
  (literalInverseBigonCategoricalComponentEquiv
    (symmetricArrowPresentation presentation)).trans
      (symmetricLiteralComponentEquiv presentation).symm

@[simp] theorem symmetricInverseBigonCategoricalComponentEquiv_class
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (object : Literal) :
    symmetricInverseBigonCategoricalComponentEquiv presentation
        (CategoryTheory.ConnectedComponents.mk
          ((symmetricInverseBigonQuotientFunctor presentation).obj
            (literalGroupoidObject
              (presentation := symmetricArrowPresentation presentation)
              object))) =
      literalPresentationComponentClass presentation.semantic object := rfl

/-- The descended normal-coordinate pi0 map, transported through the proved
raw-to-symmetric component equivalence so its domain is the original Work-119
component set. -/
noncomputable def symmetricQuotientNormalCoordinateFunctorPi0
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    LiteralPresentationComponent presentation.semantic →
      MorseComponent
        (SelectedSemanticMorseFamily Choice choiceExists) :=
  quotientNormalCoordinateFunctorPi0
      (symmetricArrowPresentation presentation) Choice choiceExists ∘
    symmetricLiteralComponentEquiv presentation

@[simp] theorem symmetricQuotientNormalCoordinateFunctorPi0_class
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (object : Literal) :
    symmetricQuotientNormalCoordinateFunctorPi0
        presentation Choice choiceExists
        (literalPresentationComponentClass
          presentation.semantic object) =
      componentClass
        (SelectedSemanticMorseFamily Choice choiceExists)
        (.normal (realizedCoefficient
          (SelectedSemanticMorseFamily Choice choiceExists)
          (presentation.semantic.sphere object))) := rfl

/-- After transport through `symmetricLiteralComponentEquiv`, the actual
quotient pi0 map is exactly Work-119's original normal-coordinate map. -/
theorem symmetricQuotientNormalCoordinateFunctorPi0_eq_work119
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    symmetricQuotientNormalCoordinateFunctorPi0
        presentation Choice choiceExists =
      normalCoordinateFunctorPi0
        presentation Choice choiceExists := by
  funext component
  refine Quotient.inductionOn component ?_
  intro object
  rfl

/-- The public symmetric quotient's descended pi0 map is exactly the frozen
Work-114 comparison `c` of the original directed presentation. -/
theorem symmetricQuotientNormalCoordinateFunctorPi0_eq_c
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    symmetricQuotientNormalCoordinateFunctorPi0
        presentation Choice choiceExists =
      literalToMorseComponent
        presentation.semantic Choice choiceExists := by
  rw [symmetricQuotientNormalCoordinateFunctorPi0_eq_work119]
  exact normalCoordinateFunctorPi0_eq_c
    presentation Choice choiceExists

theorem symmetricQuotientNormalCoordinateFunctorPi0_surjective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Function.Surjective
      (symmetricQuotientNormalCoordinateFunctorPi0
        presentation Choice choiceExists) := by
  rw [symmetricQuotientNormalCoordinateFunctorPi0_eq_work119]
  exact normalCoordinateFunctorPi0_surjective
    presentation Choice choiceExists

theorem symmetricQuotientNormalCoordinateFunctorPi0_not_injective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {Separator : Type w}
    (stabilization : UniformResidualStabilization
      presentation.semantic Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (polynomial : SemanticPhiImage) :
    ¬ Function.Injective
      (symmetricQuotientNormalCoordinateFunctorPi0
        presentation Choice choiceExists) := by
  rw [symmetricQuotientNormalCoordinateFunctorPi0_eq_work119]
  exact normalCoordinateFunctorPi0_not_injective
    presentation stabilization Choice choiceExists polynomial

theorem symmetricQuotientNormalCoordinateFunctorPi0_not_bijective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {Separator : Type w}
    (stabilization : UniformResidualStabilization
      presentation.semantic Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (polynomial : SemanticPhiImage) :
    ¬ Function.Bijective
      (symmetricQuotientNormalCoordinateFunctorPi0
        presentation Choice choiceExists) := by
  intro bijective
  exact symmetricQuotientNormalCoordinateFunctorPi0_not_injective
    presentation stabilization Choice choiceExists polynomial bijective.1

end EnvLean.RegisteredReverseLocalization

#print axioms
  EnvLean.RegisteredReverseLocalization.mapped_registeredReverse_eq_formalInverse
#print axioms
  EnvLean.RegisteredReverseLocalization.original_eqvGen_iff_symmetric
#print axioms
  EnvLean.RegisteredReverseLocalization.symmetricLiteralComponentEquiv
#print axioms
  EnvLean.RegisteredReverseLocalization.symmetric_mapped_registeredReverse_eq_formalInverse
#print axioms
  EnvLean.RegisteredReverseLocalization.symmetricQuotientChoiceLocalizationTrivialization
#print axioms
  EnvLean.RegisteredReverseLocalization.twoQuotientConnectedComponentsEquiv
#print axioms
  EnvLean.RegisteredReverseLocalization.symmetricQuotientNormalCoordinateFunctorPi0_eq_c
#print axioms
  EnvLean.RegisteredReverseLocalization.symmetricQuotientNormalCoordinateFunctorPi0_not_injective
#print axioms
  EnvLean.RegisteredReverseLocalization.symmetricQuotientNormalCoordinateFunctorPi0_not_bijective
