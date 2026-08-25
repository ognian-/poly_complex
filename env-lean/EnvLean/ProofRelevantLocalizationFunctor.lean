import EnvLean.ComponentModuliComparison
import Mathlib.CategoryTheory.Groupoid.FreeGroupoid
import Mathlib.CategoryTheory.ConnectedComponents

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 117: the proof-relevant literal-to-Morse localization functor

This module promotes the Work-114 map of component *sets* to an honest
arrow-level construction.  Both source and target are free groupoids.  Thus
the registered directed generators remain typed terms, formal inverses are
available, and the only path equations imposed here are the category and
groupoid cancellation laws.  In particular, a separately registered reverse
move is not identified with the formal inverse of a generator.

A selected tree--cotree choice sends a literal generator from `source` to
`target` to the explicit Morse roof

`contract(source); transport(common critical normal); expand(target)`.

The universal property of the free groupoid extends that assignment to a
functor.  Its induced map on the pre-existing `Relation.EqvGen` component
quotients is proved to be exactly Work 114's comparison `c`; this equality is
not taken as a definition.  Uniform residual stabilization then proves the
exact information loss: this induced component map is surjective but not
injective, hence not a component equivalence.  No claim about faithfulness,
fullness, conservativity, or reflection is made.
-/

namespace EnvLean.ProofRelevantLocalizationFunctor

open CategoryTheory
open EnvLean.ArithmeticMacroball
open EnvLean.LiteralFibredDisposition
open EnvLean.MorseLocalizedClassification
open EnvLean.ComponentModuliComparison

universe u v w

/-! ## Versioned typed quivers and their free groupoids -/

/-- The literal arrow data refining the Work-114 propositional step relation.
Every typed generator supplies a registered step, and every registered step
has at least one typed generator.  The latter is existence only: it does not
choose or identify payloads. -/
structure LiteralArrowPresentation (Literal : Type u) where
  semantic : LiteralSemanticPresentation Literal
  Generator : Literal → Literal → Type v
  generator_step : ∀ {source target},
    Generator source target → semantic.step source target
  step_has_generator : ∀ {source target},
    semantic.step source target → Nonempty (Generator source target)

/-- The exact one-step relation underlying the literal generator quiver. -/
def LiteralGeneratorStep
    {Literal : Type u} (presentation : LiteralArrowPresentation.{u, v} Literal) :
    Literal → Literal → Prop :=
  fun source target => Nonempty (presentation.Generator source target)

/-- The typed generator relation and the frozen Work-114 step relation have
exactly the same zigzag connectivity. -/
theorem literalGenerator_eqvGen_iff
    {Literal : Type u} (presentation : LiteralArrowPresentation.{u, v} Literal)
    (source target : Literal) :
    Relation.EqvGen (LiteralGeneratorStep presentation) source target ↔
      Relation.EqvGen presentation.semantic.step source target := by
  constructor
  · intro connected
    induction connected with
    | rel source target generator =>
        rcases generator with ⟨generator⟩
        exact Relation.EqvGen.rel _ _
          (presentation.generator_step generator)
    | refl object => exact Relation.EqvGen.refl object
    | symm source target path inductionHypothesis =>
        exact Relation.EqvGen.symm _ _ inductionHypothesis
    | trans source middle target left right leftHypothesis rightHypothesis =>
        exact Relation.EqvGen.trans _ _ _ leftHypothesis rightHypothesis
  · intro connected
    induction connected with
    | rel source target step =>
        exact Relation.EqvGen.rel _ _
          (presentation.step_has_generator step)
    | refl object => exact Relation.EqvGen.refl object
    | symm source target path inductionHypothesis =>
        exact Relation.EqvGen.symm _ _ inductionHypothesis
    | trans source middle target left right leftHypothesis rightHypothesis =>
        exact Relation.EqvGen.trans _ _ _ leftHypothesis rightHypothesis

/-- A wrapper keeps the selected literal quiver instance local to its exact
versioned presentation. -/
structure LiteralVertex
    {Literal : Type u} (presentation : LiteralArrowPresentation.{u, v} Literal) where
  object : Literal

instance literalVertexQuiver
    {Literal : Type u} (presentation : LiteralArrowPresentation.{u, v} Literal) :
    Quiver.{v} (LiteralVertex presentation) where
  Hom source target :=
    presentation.Generator source.object target.object

/-- The free groupoid on the exact typed literal generators. -/
abbrev LiteralPathGroupoid
    {Literal : Type u} (presentation : LiteralArrowPresentation.{u, v} Literal) :=
  Quiver.FreeGroupoid (LiteralVertex presentation)

/-- A wrapper keeps the generated Morse quiver distinct from its object type. -/
structure MorseVertex
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient) where
  object : PolyMorseObject family

instance morseVertexQuiver
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient) :
    Quiver (MorseVertex family) where
  Hom source target :=
    PolyMorseGenerator family source.object target.object

/-- The generated certified-SDR target: the free groupoid on the explicit
choice-carrying Morse contractions. -/
abbrev MorsePathGroupoid
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient) :=
  Quiver.FreeGroupoid (MorseVertex family)

def literalGroupoidObject
    {Literal : Type u} {presentation : LiteralArrowPresentation.{u, v} Literal}
    (object : Literal) : LiteralPathGroupoid presentation :=
  (Quiver.FreeGroupoid.of (LiteralVertex presentation)).obj ⟨object⟩

def morseGroupoidObject
    {Base : Type u} {Coefficient : Type v}
    {family : AdmittedFamily Base Coefficient}
    (object : PolyMorseObject family) : MorsePathGroupoid family :=
  (Quiver.FreeGroupoid.of (MorseVertex family)).obj ⟨object⟩

/-! ## The selected generator roof and its universal extension -/

/-- One explicit contraction generator included in the target free groupoid. -/
def morseContraction
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient)
    (object : Base) (choice : family.Choice object) :
    morseGroupoidObject (.original object) ⟶
      morseGroupoidObject (.normal (realizedCoefficient family object)) :=
  (Quiver.FreeGroupoid.of (MorseVertex family)).map
    (PolyMorseGenerator.contraction object choice)

/-- The semantic Work-86 family used by every selected functor below.  The
nonemptiness proof is fixed separately from the selected element, allowing
Work 118 to compare several selections in one common target groupoid. -/
noncomputable abbrev SelectedSemanticMorseFamily
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :=
  semanticSphereWork86Family Choice choiceExists

/-- A literal generator preserves the *subtype-valued* realized coefficient,
not merely its replayed polynomial. -/
theorem generator_realizedCoefficient_eq
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    {source target : Literal}
    (generator : presentation.Generator source target) :
    realizedCoefficient (SelectedSemanticMorseFamily Choice choiceExists)
        (presentation.semantic.sphere source) =
      realizedCoefficient (SelectedSemanticMorseFamily Choice choiceExists)
        (presentation.semantic.sphere target) := by
  apply Subtype.ext
  exact (coefficientTable_eq_iff_semanticPhi_eq
    (presentation.semantic.sphere source).boundary
    (presentation.semantic.sphere target).boundary).2
      (presentation.semantic.step_preserves_phi
        (presentation.generator_step generator))

/-- Equality of the two normal objects through which a selected generator
roof passes. -/
theorem generator_normalObject_eq
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    {source target : Literal}
    (generator : presentation.Generator source target) :
    morseGroupoidObject
        (family := SelectedSemanticMorseFamily Choice choiceExists)
        (.normal (realizedCoefficient
          (SelectedSemanticMorseFamily Choice choiceExists)
          (presentation.semantic.sphere source))) =
      morseGroupoidObject
        (family := SelectedSemanticMorseFamily Choice choiceExists)
        (.normal (realizedCoefficient
          (SelectedSemanticMorseFamily Choice choiceExists)
          (presentation.semantic.sphere target))) := by
  congr 2
  exact generator_realizedCoefficient_eq
    presentation Choice choiceExists generator

/-- The explicit selected Morse roof assigned to one exact literal generator.
The last leg is the formal groupoid inverse of the target contraction. -/
noncomputable def literalGeneratorMorseRoof
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    {source target : Literal}
    (generator : presentation.Generator source target) :
    morseGroupoidObject
        (family := SelectedSemanticMorseFamily Choice choiceExists)
        (.original (presentation.semantic.sphere source)) ⟶
      morseGroupoidObject
        (family := SelectedSemanticMorseFamily Choice choiceExists)
        (.original (presentation.semantic.sphere target)) :=
  morseContraction
      (SelectedSemanticMorseFamily Choice choiceExists)
      (presentation.semantic.sphere source)
      (selectedChoice (presentation.semantic.sphere source)) ≫
    eqToHom (generator_normalObject_eq
      presentation Choice choiceExists generator) ≫
    Groupoid.inv (morseContraction
      (SelectedSemanticMorseFamily Choice choiceExists)
      (presentation.semantic.sphere target)
      (selectedChoice (presentation.semantic.sphere target)))

/-- The graph-level object/generator assignment. -/
noncomputable def literalToMorsePrefunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    LiteralVertex presentation ⥤q
      MorsePathGroupoid (SelectedSemanticMorseFamily Choice choiceExists) where
  obj object := morseGroupoidObject
    (.original (presentation.semantic.sphere object.object))
  map generator := literalGeneratorMorseRoof
    presentation Choice choiceExists selectedChoice generator

/-- The Work-117 functor, obtained by the universal property of the literal
free groupoid.  Functoriality and preservation of formal inverses are thus
theorems of the construction, rather than replay assumptions. -/
noncomputable def literalToMorseFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    LiteralPathGroupoid presentation ⥤
      MorsePathGroupoid (SelectedSemanticMorseFamily Choice choiceExists) :=
  Quiver.FreeGroupoid.lift
    (literalToMorsePrefunctor
      presentation Choice choiceExists selectedChoice)

theorem literalToMorseFunctor_on_generator
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    {source target : Literal}
    (generator : presentation.Generator source target) :
    (literalToMorseFunctor
      presentation Choice choiceExists selectedChoice).map
        ((Quiver.FreeGroupoid.of (LiteralVertex presentation)).map generator) =
      literalGeneratorMorseRoof
        presentation Choice choiceExists selectedChoice generator := by
  have specification := Quiver.FreeGroupoid.lift_spec
    (literalToMorsePrefunctor
      presentation Choice choiceExists selectedChoice)
  exact Prefunctor.congr_hom specification generator

theorem literalToMorseFunctor_map_identity
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (literalToMorseFunctor
      presentation Choice choiceExists selectedChoice).map (𝟙 object) =
      𝟙 ((literalToMorseFunctor
        presentation Choice choiceExists selectedChoice).obj object) := by
  exact CategoryTheory.Functor.map_id _ object

theorem literalToMorseFunctor_map_composition
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    {source middle target : LiteralPathGroupoid presentation}
    (left : source ⟶ middle) (right : middle ⟶ target) :
    (literalToMorseFunctor
      presentation Choice choiceExists selectedChoice).map (left ≫ right) =
      (literalToMorseFunctor
        presentation Choice choiceExists selectedChoice).map left ≫
      (literalToMorseFunctor
        presentation Choice choiceExists selectedChoice).map right := by
  exact CategoryTheory.Functor.map_comp _ left right

theorem literalToMorseFunctor_map_inverse
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    {source target : LiteralPathGroupoid presentation}
    (path : source ⟶ target) :
    (literalToMorseFunctor
      presentation Choice choiceExists selectedChoice).map
        (Groupoid.inv path) =
      Groupoid.inv ((literalToMorseFunctor
        presentation Choice choiceExists selectedChoice).map path) := by
  simpa only [Groupoid.inv_eq_inv] using
    (CategoryTheory.Functor.map_inv
      (literalToMorseFunctor
        presentation Choice choiceExists selectedChoice) path)

/-! ## Categorical connected components versus generator components -/

/-- The one-step relation carried by an arbitrary typed quiver. -/
def QuiverGeneratorStep (V : Type u) [Quiver.{v} V] : V → V → Prop :=
  fun source target => Nonempty (source ⟶ target)

/-- The equivalence closure of the typed generators of a quiver. -/
abbrev QuiverGeneratorComponent (V : Type u) [Quiver.{v} V] :=
  Quotient (Relation.EqvGen.setoid (QuiverGeneratorStep V))

def quiverGeneratorComponentClass
    (V : Type u) [Quiver.{v} V] (object : V) :
    QuiverGeneratorComponent V :=
  Quotient.mk _ object

/-- The generator-component quotient, regarded as a discrete target for the
universal free-groupoid lift. -/
def quiverGeneratorDiscretePrefunctor
    (V : Type u) [Quiver.{v} V] :
    V ⥤q Discrete (QuiverGeneratorComponent V) where
  obj object := Discrete.mk (quiverGeneratorComponentClass V object)
  map {source target} generator :=
    Discrete.eqToHom (Quotient.sound
      (Relation.EqvGen.rel source target ⟨generator⟩))

/-- Every arrow of the free groupoid is sent to equality of the generator
component classes. -/
def freeGroupoidGeneratorComponentFunctor
    (V : Type u) [Quiver.{v} V] :
    Quiver.FreeGroupoid V ⥤ Discrete (QuiverGeneratorComponent V) :=
  Quiver.FreeGroupoid.lift (quiverGeneratorDiscretePrefunctor V)

/-- Forget categorical zigzags in the free groupoid to generator
connectivity. -/
def freeGroupoidConnectedComponentsToGeneratorComponent
    (V : Type u) [Quiver.{v} V] :
    ConnectedComponents (Quiver.FreeGroupoid V) →
      QuiverGeneratorComponent V :=
  Quotient.lift
    (fun object => quiverGeneratorComponentClass V object.as)
    (by
      intro source target connected
      have equality := eq_of_zigzag (QuiverGeneratorComponent V)
        (zigzag_obj_of_zigzag
          (freeGroupoidGeneratorComponentFunctor V) connected)
      change quiverGeneratorComponentClass V source.as =
        quiverGeneratorComponentClass V target.as at equality
      exact equality)

/-- Include a generator component as the categorical connected component of
the corresponding free-groupoid object. -/
def generatorComponentToFreeGroupoidConnectedComponents
    (V : Type u) [Quiver.{v} V] :
    QuiverGeneratorComponent V →
      ConnectedComponents (Quiver.FreeGroupoid V) :=
  Quotient.lift
    (fun object => Quotient.mk (Zigzag.setoid _)
      ((Quiver.FreeGroupoid.of V).obj object))
    (by
      intro source target connected
      apply Quotient.sound
      induction connected with
      | rel source target generator =>
          rcases generator with ⟨generator⟩
          exact Zigzag.of_hom ((Quiver.FreeGroupoid.of V).map generator)
      | refl object => exact Zigzag.refl _
      | symm source target path inductionHypothesis =>
          exact inductionHypothesis.symm
      | trans source middle target left right
          leftHypothesis rightHypothesis =>
          exact leftHypothesis.trans rightHypothesis)

/-- The categorical `ConnectedComponents` of a free groupoid are exactly the
equivalence closure of the generators of its input quiver. -/
def freeGroupoidConnectedComponentsEquiv
    (V : Type u) [Quiver.{v} V] :
    ConnectedComponents (Quiver.FreeGroupoid V) ≃
      QuiverGeneratorComponent V where
  toFun := freeGroupoidConnectedComponentsToGeneratorComponent V
  invFun := generatorComponentToFreeGroupoidConnectedComponents V
  left_inv component := by
    refine Quotient.inductionOn component ?_
    intro object
    rcases object with ⟨object⟩
    rfl
  right_inv component := by
    refine Quotient.inductionOn component ?_
    intro object
    rfl

/-- Unwrap literal vertices and use the registered bridge from typed
generators to the frozen Work-114 relation. -/
def literalGeneratorComponentEquiv
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) :
    QuiverGeneratorComponent (LiteralVertex presentation) ≃
      LiteralPresentationComponent presentation.semantic where
  toFun := Quotient.lift
    (fun vertex => literalPresentationComponentClass
      presentation.semantic vertex.object)
    (by
      intro source target connected
      apply Quotient.sound
      induction connected with
      | rel source target generator =>
          rcases generator with ⟨generator⟩
          exact Relation.EqvGen.rel _ _
            (presentation.generator_step generator)
      | refl object => exact Relation.EqvGen.refl _
      | symm source target path inductionHypothesis =>
          exact Relation.EqvGen.symm _ _ inductionHypothesis
      | trans source middle target left right
          leftHypothesis rightHypothesis =>
          exact Relation.EqvGen.trans _ _ _
            leftHypothesis rightHypothesis)
  invFun := Quotient.lift
    (fun object => quiverGeneratorComponentClass
      (LiteralVertex presentation) ⟨object⟩)
    (by
      intro source target connected
      apply Quotient.sound
      induction connected with
      | rel source target step =>
          exact Relation.EqvGen.rel _ _
            (presentation.step_has_generator step)
      | refl object => exact Relation.EqvGen.refl _
      | symm source target path inductionHypothesis =>
          exact Relation.EqvGen.symm _ _ inductionHypothesis
      | trans source middle target left right
          leftHypothesis rightHypothesis =>
          exact Relation.EqvGen.trans _ _ _
            leftHypothesis rightHypothesis)
  left_inv component := by
    refine Quotient.inductionOn component ?_
    intro vertex
    rcases vertex with ⟨object⟩
    rfl
  right_inv component := by
    refine Quotient.inductionOn component ?_
    intro object
    rfl

/-- Unwrap Morse vertices.  Here the quiver-generator relation is precisely
the previously frozen `MorseStep`. -/
def morseGeneratorComponentEquiv
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient) :
    QuiverGeneratorComponent (MorseVertex family) ≃
      MorseComponent family where
  toFun := Quotient.lift
    (fun vertex => componentClass family vertex.object)
    (by
      intro source target connected
      apply Quotient.sound
      induction connected with
      | rel source target generator =>
          exact Relation.EqvGen.rel _ _ generator
      | refl object => exact Relation.EqvGen.refl _
      | symm source target path inductionHypothesis =>
          exact Relation.EqvGen.symm _ _ inductionHypothesis
      | trans source middle target left right
          leftHypothesis rightHypothesis =>
          exact Relation.EqvGen.trans _ _ _
            leftHypothesis rightHypothesis)
  invFun := Quotient.lift
    (fun object => quiverGeneratorComponentClass
      (MorseVertex family) ⟨object⟩)
    (by
      intro source target connected
      apply Quotient.sound
      induction connected with
      | rel source target generator =>
          exact Relation.EqvGen.rel _ _ generator
      | refl object => exact Relation.EqvGen.refl _
      | symm source target path inductionHypothesis =>
          exact Relation.EqvGen.symm _ _ inductionHypothesis
      | trans source middle target left right
          leftHypothesis rightHypothesis =>
          exact Relation.EqvGen.trans _ _ _
            leftHypothesis rightHypothesis)
  left_inv component := by
    refine Quotient.inductionOn component ?_
    intro vertex
    rcases vertex with ⟨object⟩
    rfl
  right_inv component := by
    refine Quotient.inductionOn component ?_
    intro object
    rfl

/-- Identify categorical components of the literal free groupoid with the
frozen Work-114 literal components. -/
def literalCategoricalComponentEquiv
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) :
    ConnectedComponents (LiteralPathGroupoid presentation) ≃
      LiteralPresentationComponent presentation.semantic :=
  (freeGroupoidConnectedComponentsEquiv
    (LiteralVertex presentation)).trans
      (literalGeneratorComponentEquiv presentation)

/-- Identify categorical components of the Morse free groupoid with the
frozen Work-86/114 Morse components. -/
def morseCategoricalComponentEquiv
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient) :
    ConnectedComponents (MorsePathGroupoid family) ≃
      MorseComponent family :=
  (freeGroupoidConnectedComponentsEquiv
    (MorseVertex family)).trans
      (morseGeneratorComponentEquiv family)

/-! ## The actual functor-induced `pi0` map is exactly Work 114's `c` -/

/-- The object formula descended directly to the frozen `Relation.EqvGen`
quotients.  This intermediate map is compared below with the categorical map
actually induced by `literalToMorseFunctor`. -/
noncomputable def literalObjectAssignmentPi0
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    LiteralPresentationComponent presentation.semantic →
      MorseComponent (SelectedSemanticMorseFamily Choice choiceExists) :=
  Quotient.lift
    (fun object => componentClass
      (SelectedSemanticMorseFamily Choice choiceExists)
      (.original (presentation.semantic.sphere object)))
    (by
      intro source target connected
      exact (semanticSphere_original_components_classified_by_semanticPhi
        Choice choiceExists
        (presentation.semantic.sphere source)
        (presentation.semantic.sphere target)).2
          (presentation_connected_preserves_phi
            presentation.semantic connected))

@[simp] theorem literalObjectAssignmentPi0_class
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (object : Literal) :
    literalObjectAssignmentPi0 presentation Choice choiceExists
        (literalPresentationComponentClass presentation.semantic object) =
      componentClass (SelectedSemanticMorseFamily Choice choiceExists)
        (.original (presentation.semantic.sphere object)) := by
  rfl

/-- The directly descended object formula is Work 114's comparison `c`. -/
theorem literalObjectAssignmentPi0_eq_c
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    literalObjectAssignmentPi0 presentation Choice choiceExists =
      literalToMorseComponent presentation.semantic Choice choiceExists := by
  funext component
  refine Quotient.inductionOn component ?_
  intro object
  exact (literalToMorseComponent_class
    presentation.semantic Choice choiceExists object).symm

/-- Transport the actual categorical connected-components map induced by the
constructed functor across the two proved component equivalences. -/
noncomputable def literalFunctorPi0
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    LiteralPresentationComponent presentation.semantic →
      MorseComponent (SelectedSemanticMorseFamily Choice choiceExists) :=
  fun component =>
    morseCategoricalComponentEquiv
      (SelectedSemanticMorseFamily Choice choiceExists)
      ((literalToMorseFunctor
          presentation Choice choiceExists selectedChoice).mapConnectedComponents
        ((literalCategoricalComponentEquiv presentation).symm component))

/-- On an object representative, the transported categorical map has exactly
the object formula used by the frozen comparison. -/
@[simp] theorem literalFunctorPi0_class
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (object : Literal) :
    literalFunctorPi0 presentation Choice choiceExists selectedChoice
        (literalPresentationComponentClass presentation.semantic object) =
      componentClass (SelectedSemanticMorseFamily Choice choiceExists)
        (.original (presentation.semantic.sphere object)) := by
  rfl

/-- The transported map induced by `Functor.mapConnectedComponents` is the
directly descended object assignment. -/
theorem literalFunctorPi0_eq_objectAssignment
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    literalFunctorPi0 presentation Choice choiceExists selectedChoice =
      literalObjectAssignmentPi0 presentation Choice choiceExists := by
  funext component
  refine Quotient.inductionOn component ?_
  intro object
  rfl

/-- The central promotion theorem: the categorical connected-components map
actually induced by the Work-117 functor is exactly the already frozen
Work-114 comparison `c`. -/
theorem literalFunctorPi0_eq_c
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    literalFunctorPi0 presentation Choice choiceExists selectedChoice =
      literalToMorseComponent presentation.semantic Choice choiceExists := by
  rw [literalFunctorPi0_eq_objectAssignment]
  exact literalObjectAssignmentPi0_eq_c
    presentation Choice choiceExists

theorem literalFunctorPi0_surjective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    Function.Surjective
      (literalFunctorPi0
        presentation Choice choiceExists selectedChoice) := by
  rw [literalFunctorPi0_eq_c]
  exact literalToMorseComponent_surjective
    presentation.semantic Choice choiceExists

/-! ## Exact information loss -/

theorem literalFunctorPi0_not_injective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {Separator : Type w}
    (stabilization : UniformResidualStabilization
      presentation.semantic Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (polynomial : SemanticPhiImage) :
    ¬ Function.Injective
      (literalFunctorPi0
        presentation Choice choiceExists selectedChoice) := by
  rw [literalFunctorPi0_eq_c]
  exact literalToMorseComponent_not_injective_of_uniform_stabilization
    presentation.semantic stabilization Choice choiceExists polynomial

theorem literalFunctorPi0_not_bijective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {Separator : Type w}
    (stabilization : UniformResidualStabilization
      presentation.semantic Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (polynomial : SemanticPhiImage) :
    ¬ Function.Bijective
      (literalFunctorPi0
        presentation Choice choiceExists selectedChoice) := by
  intro bijective
  exact literalFunctorPi0_not_injective
    presentation stabilization Choice choiceExists selectedChoice
      polynomial bijective.1

/-- The precise sense in which the promoted comparison fails to be an
equivalence: its induced object-component map is not a bijection.  This does
not assert a hom-set property. -/
def InducesComponentEquivalence
    {Source : Type u} {Target : Type v} (map : Source → Target) : Prop :=
  Function.Bijective map

/-- `Essentially injective` is used here in its exact object-component sense:
distinct source components must not be identified.  It intentionally says
nothing about injectivity on individual hom-sets. -/
def ComponentEssentiallyInjective
    {Source : Type u} {Target : Type v} (map : Source → Target) : Prop :=
  Function.Injective map

theorem literalFunctor_not_component_essentially_injective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {Separator : Type w}
    (stabilization : UniformResidualStabilization
      presentation.semantic Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (polynomial : SemanticPhiImage) :
    ¬ ComponentEssentiallyInjective
      (literalFunctorPi0
        presentation Choice choiceExists selectedChoice) :=
  literalFunctorPi0_not_injective
    presentation stabilization Choice choiceExists selectedChoice polynomial

theorem literalFunctor_not_component_equivalence
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    {Separator : Type w}
    (stabilization : UniformResidualStabilization
      presentation.semantic Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (polynomial : SemanticPhiImage) :
    ¬ InducesComponentEquivalence
      (literalFunctorPi0
        presentation Choice choiceExists selectedChoice) :=
  literalFunctorPi0_not_bijective
    presentation stabilization Choice choiceExists selectedChoice polynomial

end EnvLean.ProofRelevantLocalizationFunctor

#print axioms
  EnvLean.ProofRelevantLocalizationFunctor.literalGenerator_eqvGen_iff
#print axioms
  EnvLean.ProofRelevantLocalizationFunctor.literalToMorseFunctor_on_generator
#print axioms
  EnvLean.ProofRelevantLocalizationFunctor.literalToMorseFunctor_map_inverse
#print axioms
  EnvLean.ProofRelevantLocalizationFunctor.freeGroupoidConnectedComponentsEquiv
#print axioms
  EnvLean.ProofRelevantLocalizationFunctor.literalFunctorPi0_eq_objectAssignment
#print axioms
  EnvLean.ProofRelevantLocalizationFunctor.literalFunctorPi0_eq_c
#print axioms
  EnvLean.ProofRelevantLocalizationFunctor.literalFunctorPi0_not_injective
#print axioms
  EnvLean.ProofRelevantLocalizationFunctor.literalFunctor_not_component_essentially_injective
#print axioms
  EnvLean.ProofRelevantLocalizationFunctor.literalFunctor_not_component_equivalence
