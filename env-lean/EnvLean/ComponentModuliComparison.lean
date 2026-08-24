import EnvLean.LiteralFibredDisposition
import EnvLean.MorseLocalizedClassification

set_option linter.style.header false

/-!
# Work 114: literal-to-Morse component comparison and residual moduli

This module compares quotient *sets*.  It constructs no functor, path map,
category, localization adjunction, or reflection.

The executable `v3.1` endpoint type and Work 113's `SemanticSphere` are not
definitionally the same Lean type.  `LiteralSemanticPresentation` records the
exact bridge needed between them: semantic projection, a representative map covering
every semantic sphere, and one-step preservation of semantic `Phi`.  The
Python certificate supplies this bridge for the selected presentation.

For any such bridge the literal component quotient maps surjectively to the
Morse component quotient.  The triangle through `im(Phi)` commutes, its kernel
is exactly equality of semantic `Phi`, and the literal quotient decomposes as
a sigma type of residual fibres over `im(Phi)`.
-/

namespace EnvLean.ComponentModuliComparison

open EnvLean.ArithmeticMacroball
open EnvLean.LiteralFibredDisposition
open EnvLean.MorseLocalizedClassification

universe u v

/-! ## The exact cross-stage bridge -/

/-- Data required to compare an actual literal presentation with the
Work-80 semantic-sphere domain.  `representative` expresses executable coverage of
all semantic spheres; it is not inferred from the coarse Work-112
`V31SemanticStep` shadow. -/
structure LiteralSemanticPresentation (Literal : Type u) where
  step : Literal → Literal → Prop
  sphere : Literal → SemanticSphere
  representative : SemanticSphere → Literal
  sphere_representative : Function.RightInverse representative sphere
  step_preserves_phi :
    SpectrumPreserving step (spherePhi ∘ sphere)

abbrev LiteralPresentationComponent
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal) :=
  LiteralComponent presentation.step

def literalPresentationComponentClass
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (object : Literal) : LiteralPresentationComponent presentation :=
  literalComponentClass presentation.step object

theorem presentation_connected_preserves_phi
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    {source target : Literal}
    (connected : Relation.EqvGen presentation.step source target) :
    spherePhi (presentation.sphere source) =
      spherePhi (presentation.sphere target) := by
  exact spectrum_eq_of_eqvGen
    presentation.step (spherePhi ∘ presentation.sphere)
      presentation.step_preserves_phi connected

/-! ## The quotient-set comparison triangle -/

/-- The literal component invariant with codomain restricted to the actual
image of semantic `Phi`. -/
noncomputable def literalComponentPhi
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal) :
    LiteralPresentationComponent presentation → SemanticPhiImage :=
  Quotient.lift
    (fun object =>
      ⟨spherePhi (presentation.sphere object),
        ⟨presentation.sphere object, rfl⟩⟩)
    (by
      intro source target connected
      apply Subtype.ext
      exact presentation_connected_preserves_phi presentation connected)

@[simp] theorem literalComponentPhi_class
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (object : Literal) :
    literalComponentPhi presentation
        (literalPresentationComponentClass presentation object) =
      ⟨spherePhi (presentation.sphere object),
        ⟨presentation.sphere object, rfl⟩⟩ := by
  rfl

/-- Every realized semantic polynomial has a literal representative because
the bridge carries an explicit section of semantic projection. -/
theorem literalComponentPhi_surjective
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal) :
    Function.Surjective (literalComponentPhi presentation) := by
  intro polynomial
  rcases polynomial.2 with ⟨sphere, equality⟩
  refine ⟨literalPresentationComponentClass presentation
    (presentation.representative sphere), ?_⟩
  apply Subtype.ext
  change spherePhi (presentation.sphere (presentation.representative sphere)) =
    polynomial.1
  rw [presentation.sphere_representative sphere]
  exact equality

/-- The component-set comparison is the inverse Work-113 classification
after the literal `Phi` map.  This definition deliberately contains no arrow
mapping. -/
noncomputable def literalToMorseComponent
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    LiteralPresentationComponent presentation →
      MorseComponent (semanticSphereWork86Family Choice choiceExists) :=
  (semanticSphereComponentEquivPhiImage Choice choiceExists).symm ∘
    literalComponentPhi presentation

/-- The defining triangle through `im(Phi)` commutes literally. -/
@[simp] theorem literalToMorseComponent_triangle
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (component : LiteralPresentationComponent presentation) :
    semanticSphereComponentEquivPhiImage Choice choiceExists
        (literalToMorseComponent presentation Choice choiceExists component) =
      literalComponentPhi presentation component := by
  simp [literalToMorseComponent]

/-- On a literal representative, the abstract comparison is exactly the
Work-113 component class of its projected semantic original. -/
@[simp] theorem literalToMorseComponent_class
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (object : Literal) :
    literalToMorseComponent presentation Choice choiceExists
        (literalPresentationComponentClass presentation object) =
      componentClass (semanticSphereWork86Family Choice choiceExists)
        (.original (presentation.sphere object)) := by
  apply (semanticSphereComponentEquivPhiImage Choice choiceExists).injective
  rw [literalToMorseComponent_triangle]
  apply Subtype.ext
  change spherePhi (presentation.sphere object) =
    EnvLean.GeometricKernelReduction.replayCollectedPolynomial
      (EnvLean.GeometricKernelReduction.collectCoefficients
        (occurrenceList (presentation.sphere object).boundary))
  rw [EnvLean.GeometricKernelReduction.replay_occurrenceList_eq_semanticPhi]
  rfl

theorem literalToMorseComponent_surjective
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Function.Surjective
      (literalToMorseComponent presentation Choice choiceExists) := by
  intro target
  obtain ⟨source, equality⟩ := literalComponentPhi_surjective presentation
    (semanticSphereComponentEquivPhiImage Choice choiceExists target)
  refine ⟨source, ?_⟩
  apply (semanticSphereComponentEquivPhiImage Choice choiceExists).injective
  simpa using equality

/-- The comparison forgets exactly equality in the `Phi` image. -/
theorem literalToMorseComponent_eq_iff_phi_eq
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : LiteralPresentationComponent presentation) :
    literalToMorseComponent presentation Choice choiceExists left =
        literalToMorseComponent presentation Choice choiceExists right ↔
      literalComponentPhi presentation left =
        literalComponentPhi presentation right := by
  constructor
  · intro equality
    simpa only [literalToMorseComponent_triangle] using congrArg
      (semanticSphereComponentEquivPhiImage Choice choiceExists) equality
  · intro equality
    apply (semanticSphereComponentEquivPhiImage Choice choiceExists).injective
    simpa using equality

/-- A noncomputable set-theoretic section exists because the comparison is
surjective.  No canonicity or naturality is asserted. -/
noncomputable def literalToMorseComponentSection
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    MorseComponent (semanticSphereWork86Family Choice choiceExists) →
      LiteralPresentationComponent presentation :=
  (literalToMorseComponent_surjective
    presentation Choice choiceExists).hasRightInverse.choose

theorem literalToMorseComponentSection_rightInverse
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Function.RightInverse
      (literalToMorseComponentSection presentation Choice choiceExists)
      (literalToMorseComponent presentation Choice choiceExists) :=
  (literalToMorseComponent_surjective
    presentation Choice choiceExists).hasRightInverse.choose_spec

/-! ## Exact residual fibres and decomposition -/

abbrev PhiResidualModuli
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (polynomial : SemanticPhiImage) :=
  { component : LiteralPresentationComponent presentation //
    literalComponentPhi presentation component = polynomial }

abbrev MorseComparisonFibre
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (target : MorseComponent
      (semanticSphereWork86Family Choice choiceExists)) :=
  { component : LiteralPresentationComponent presentation //
    literalToMorseComponent presentation Choice choiceExists component = target }

/-- Every type is canonically the sigma of the fibres of any function. -/
def equivSigmaFibre {Source : Type u} {Target : Type v}
    (map : Source → Target) :
    Source ≃ Σ target : Target, { source : Source // map source = target } where
  toFun := fun source => ⟨map source, ⟨source, rfl⟩⟩
  invFun := fun pair => pair.2.1
  left_inv := by intro source; rfl
  right_inv := by
    intro pair
    rcases pair with ⟨target, source, equality⟩
    subst target
    rfl

/-- The literal component set is exactly a family of residual moduli fibres
indexed by realized semantic polynomials. -/
noncomputable def literalComponentsEquivSigmaPhiResidualModuli
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal) :
    LiteralPresentationComponent presentation ≃
      Σ polynomial : SemanticPhiImage,
        PhiResidualModuli presentation polynomial :=
  equivSigmaFibre (literalComponentPhi presentation)

/-- A fibre over a Morse component is canonically the residual `Phi` fibre
over its Work-113 image. -/
noncomputable def morseFibreEquivPhiResidualModuli
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (target : MorseComponent
      (semanticSphereWork86Family Choice choiceExists)) :
    MorseComparisonFibre presentation Choice choiceExists target ≃
      PhiResidualModuli presentation
        (semanticSphereComponentEquivPhiImage Choice choiceExists target) where
  toFun := fun source =>
    ⟨source.1, by
      rw [← literalToMorseComponent_triangle
        presentation Choice choiceExists source.1, source.2]⟩
  invFun := fun source =>
    ⟨source.1, by
      apply (semanticSphereComponentEquivPhiImage Choice choiceExists).injective
      simpa using source.2⟩
  left_inv := by intro source; apply Subtype.ext; rfl
  right_inv := by intro source; apply Subtype.ext; rfl

/-! ## Injectivity and fibre criteria -/

theorem literalToMorseComponent_injective_iff
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Function.Injective
        (literalToMorseComponent presentation Choice choiceExists) ↔
      ∀ {left right : Literal},
        spherePhi (presentation.sphere left) =
          spherePhi (presentation.sphere right) →
        Relation.EqvGen presentation.step left right := by
  constructor
  · intro injective left right phiEquality
    change (Relation.EqvGen.setoid presentation.step).r left right
    exact Quotient.exact (injective (by
      apply (semanticSphereComponentEquivPhiImage Choice choiceExists).injective
      apply Subtype.ext
      rw [literalToMorseComponent_triangle,
        literalToMorseComponent_triangle]
      change spherePhi (presentation.sphere left) =
        spherePhi (presentation.sphere right)
      exact phiEquality))
  · intro complete
    intro left right comparisonEquality
    revert comparisonEquality
    refine Quotient.inductionOn₂ left right ?_
    intro leftObject rightObject comparisonEquality
    apply Quotient.sound
    apply complete
    have phiComponentEquality :=
      (literalToMorseComponent_eq_iff_phi_eq
        presentation Choice choiceExists
        (literalPresentationComponentClass presentation leftObject)
        (literalPresentationComponentClass presentation rightObject)).1
          comparisonEquality
    simpa only [literalComponentPhi_class] using
      congrArg Subtype.val phiComponentEquality

theorem injective_iff_all_fibres_subsingleton
    {Source : Type u} {Target : Type v} (map : Source → Target) :
    Function.Injective map ↔
      ∀ target, Subsingleton { source : Source // map source = target } := by
  constructor
  · intro injective target
    constructor
    intro left right
    apply Subtype.ext
    apply injective
    exact left.2.trans right.2.symm
  · intro fibres left right equality
    let leftFibre : { source : Source // map source = map left } :=
      ⟨left, rfl⟩
    let rightFibre : { source : Source // map source = map left } :=
      ⟨right, equality.symm⟩
    exact congrArg Subtype.val
      (Subsingleton.elim leftFibre rightFibre)

theorem literalToMorseComponent_injective_iff_residual_subsingleton
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Function.Injective
        (literalToMorseComponent presentation Choice choiceExists) ↔
      ∀ polynomial, Subsingleton (PhiResidualModuli presentation polynomial) := by
  constructor
  · intro comparisonInjective
    apply (injective_iff_all_fibres_subsingleton
      (literalComponentPhi presentation)).1
    intro left right phiEquality
    apply comparisonInjective
    exact (literalToMorseComponent_eq_iff_phi_eq
      presentation Choice choiceExists left right).2 phiEquality
  · intro fibres
    have phiInjective : Function.Injective
        (literalComponentPhi presentation) :=
      (injective_iff_all_fibres_subsingleton
        (literalComponentPhi presentation)).2 fibres
    intro left right comparisonEquality
    apply phiInjective
    exact (literalToMorseComponent_eq_iff_phi_eq
      presentation Choice choiceExists left right).1 comparisonEquality

/-! ## Parametric lower bounds inside residual fibres -/

/-- An invariant-separated family lying over one realized polynomial injects
into that residual fibre.  This is the reusable formal core for Work 112's
cancellation family and Work 114's every-fibre stabilization. -/
noncomputable def residualFibreEmbedding
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    {Index : Type v} {Spectrum : Type*}
    (spectrum : Literal → Spectrum)
    (preservesSpectrum :
      SpectrumPreserving presentation.step spectrum)
    (source : Index → Literal)
    (sourceSpectrumInjective : Function.Injective (spectrum ∘ source))
    (polynomial : SemanticPhiImage)
    (sourcePhi : ∀ index,
      spherePhi (presentation.sphere (source index)) = polynomial.1) :
    Index ↪ PhiResidualModuli presentation polynomial where
  toFun := fun index =>
    ⟨literalPresentationComponentClass presentation (source index), by
      apply Subtype.ext
      exact sourcePhi index⟩
  inj' := by
    intro left right equality
    apply sourceSpectrumInjective
    apply component_eq_implies_spectrum_eq
      presentation.step spectrum preservesSpectrum
    exact congrArg Subtype.val equality

/-- Work 112's all-degree cancellation spectra give an injected `Nat` in one
common residual fibre whenever the supplied semantic family has common
`Phi`. -/
noncomputable def cancellationFamilyResidualEmbedding
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (spectrum : Literal → Multiset Nat)
    (preservesSpectrum :
      SpectrumPreserving presentation.step spectrum)
    (source : Nat → Literal)
    (sourceSpectrum : ∀ degree,
      spectrum (source degree) = cancellationValenceSpectrum degree)
    (polynomial : SemanticPhiImage)
    (sourcePhi : ∀ degree,
      spherePhi (presentation.sphere (source degree)) = polynomial.1) :
    Nat ↪ PhiResidualModuli presentation polynomial :=
  residualFibreEmbedding presentation spectrum preservesSpectrum source
    (by
      intro left right equality
      apply cancellationValenceSpectrum_injective
      simpa only [Function.comp_apply, sourceSpectrum] using equality)
    polynomial sourcePhi

/-- Stabilizing a fixed separator multiset by one opposite degree pair is
injective in the degree.  Multiset cancellation makes this valid even when
the base already contains occurrences of either compared degree. -/
def stabilizedValenceSpectrum
    (base : Multiset Nat) (degree : Nat) : Multiset Nat :=
  base + cancellationValenceSpectrum degree

theorem stabilizedValenceSpectrum_injective (base : Multiset Nat) :
    Function.Injective (stabilizedValenceSpectrum base) := by
  intro left right equality
  apply cancellationValenceSpectrum_injective
  exact add_left_cancel equality

/-! ### A uniform supplied stabilization

The formal layer does not manufacture geometric `G` objects: that remains the
explicit `FormalZeroPortSectionImplementation` seam.  Instead, the following
record states exactly the data that the executable canonical occurrence
section supplies.  Its separator must survive every literal step, and its
`Nat`-indexed sources must stay over the requested realized polynomial.
-/

structure UniformResidualStabilization
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (Separator : Type v) where
  separator : Literal → Separator
  step_preserves_separator :
    SpectrumPreserving presentation.step separator
  source : SemanticPhiImage → Nat → Literal
  source_separator_injective : ∀ polynomial,
    Function.Injective (separator ∘ source polynomial)
  source_phi : ∀ polynomial degree,
    spherePhi (presentation.sphere (source polynomial degree)) = polynomial.1

/-- Package the concrete Work-114 proof shape: each realized polynomial has
a fixed base spectrum and adjoining the degree-indexed opposite pair adds
exactly `cancellationValenceSpectrum degree`. -/
def uniformResidualStabilizationOfCancellationFormula
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (separator : Literal → Multiset Nat)
    (stepPreservesSeparator :
      SpectrumPreserving presentation.step separator)
    (base : SemanticPhiImage → Multiset Nat)
    (source : SemanticPhiImage → Nat → Literal)
    (sourceSeparator : ∀ polynomial degree,
      separator (source polynomial degree) =
        stabilizedValenceSpectrum (base polynomial) degree)
    (sourcePhi : ∀ polynomial degree,
      spherePhi (presentation.sphere (source polynomial degree)) =
        polynomial.1) :
    UniformResidualStabilization presentation (Multiset Nat) where
  separator := separator
  step_preserves_separator := stepPreservesSeparator
  source := source
  source_separator_injective := by
    intro polynomial left right equality
    apply stabilizedValenceSpectrum_injective (base polynomial)
    simpa only [Function.comp_apply, sourceSeparator] using equality
  source_phi := sourcePhi

/-- Once a uniform stabilization is supplied, every realized `Phi` residual
fibre contains an injected copy of `Nat`.  This quantifier is formal; a finite
executable panel is used only to audit the concrete supplied construction. -/
noncomputable def everyPhiResidualFibreEmbedding
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    {Separator : Type v}
    (stabilization : UniformResidualStabilization presentation Separator)
    (polynomial : SemanticPhiImage) :
    Nat ↪ PhiResidualModuli presentation polynomial :=
  residualFibreEmbedding presentation
    stabilization.separator
    stabilization.step_preserves_separator
    (stabilization.source polynomial)
    (stabilization.source_separator_injective polynomial)
    polynomial
    (stabilization.source_phi polynomial)

/-- The same countable lower bound transported through the exact comparison-
fibre/residual-fibre equivalence. -/
noncomputable def everyMorseComparisonFibreEmbedding
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    {Separator : Type v}
    (stabilization : UniformResidualStabilization presentation Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (target : MorseComponent
      (semanticSphereWork86Family Choice choiceExists)) :
    Nat ↪ MorseComparisonFibre presentation Choice choiceExists target := by
  let equivalence := morseFibreEquivPhiResidualModuli
    presentation Choice choiceExists target
  let residual := everyPhiResidualFibreEmbedding presentation stabilization
    (semanticSphereComponentEquivPhiImage Choice choiceExists target)
  exact
    { toFun := fun degree => equivalence.symm (residual degree)
      inj' := by
        intro left right equality
        apply residual.injective
        exact congrArg equivalence equality }

theorem everyPhiResidualFibre_not_subsingleton
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    {Separator : Type v}
    (stabilization : UniformResidualStabilization presentation Separator)
    (polynomial : SemanticPhiImage) :
    ¬ Subsingleton (PhiResidualModuli presentation polynomial) := by
  intro subsingleton
  let embedding := everyPhiResidualFibreEmbedding
    presentation stabilization polynomial
  have imageEquality : embedding 0 = embedding 1 :=
    @Subsingleton.elim _ subsingleton _ _
  exact Nat.zero_ne_one (embedding.injective imageEquality)

/-- Uniform stabilization obstructs injectivity of the component comparison
without asserting that equal-`Phi` representatives are literally connected. -/
theorem literalToMorseComponent_not_injective_of_uniform_stabilization
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    {Separator : Type v}
    (stabilization : UniformResidualStabilization presentation Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (polynomial : SemanticPhiImage) :
    ¬ Function.Injective
      (literalToMorseComponent presentation Choice choiceExists) := by
  intro injective
  have residualSubsingleton :=
    (literalToMorseComponent_injective_iff_residual_subsingleton
      presentation Choice choiceExists).1 injective polynomial
  exact everyPhiResidualFibre_not_subsingleton
    presentation stabilization polynomial residualSubsingleton

theorem comparison_not_injective_of_two_family_members
    {Literal : Type u} (presentation : LiteralSemanticPresentation Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (source : Nat → Literal)
    (sourcePhi : ∀ degree,
      spherePhi (presentation.sphere (source degree)) = 0)
    (sourceSeparated :
      literalPresentationComponentClass presentation (source 0) ≠
        literalPresentationComponentClass presentation (source 1)) :
    ¬ Function.Injective
      (literalToMorseComponent presentation Choice choiceExists) := by
  intro injective
  apply sourceSeparated
  apply injective
  apply (semanticSphereComponentEquivPhiImage Choice choiceExists).injective
  apply Subtype.ext
  simpa only [literalToMorseComponent_triangle, literalComponentPhi_class,
    sourcePhi]

end EnvLean.ComponentModuliComparison

#print axioms
  EnvLean.ComponentModuliComparison.literalToMorseComponent_triangle
#print axioms
  EnvLean.ComponentModuliComparison.literalToMorseComponent_surjective
#print axioms
  EnvLean.ComponentModuliComparison.literalToMorseComponent_class
#print axioms
  EnvLean.ComponentModuliComparison.literalToMorseComponent_eq_iff_phi_eq
#print axioms
  EnvLean.ComponentModuliComparison.literalComponentsEquivSigmaPhiResidualModuli
#print axioms
  EnvLean.ComponentModuliComparison.literalToMorseComponent_injective_iff
#print axioms
  EnvLean.ComponentModuliComparison.cancellationFamilyResidualEmbedding
#print axioms
  EnvLean.ComponentModuliComparison.stabilizedValenceSpectrum_injective
#print axioms
  EnvLean.ComponentModuliComparison.uniformResidualStabilizationOfCancellationFormula
#print axioms
  EnvLean.ComponentModuliComparison.everyPhiResidualFibreEmbedding
#print axioms
  EnvLean.ComponentModuliComparison.everyMorseComparisonFibreEmbedding
#print axioms
  EnvLean.ComponentModuliComparison.literalToMorseComponent_not_injective_of_uniform_stabilization
