import EnvLean.ContextualCoherence

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 116: Audit-6 typed integration capstone

This file only packages conclusions already proved in Works 113--115.  Its
three layers remain deliberately separate:

* the generated Morse *component set* is equivalent to `im(Phi)`;
* a supplied literal/semantic bridge maps literal components surjectively to
  those Morse components, with exact `Phi` kernel and residual fibres;
* a supplied bounded Tietze certificate makes the path-class quotients of its
  own finite face presentation thin.

The countable residual-fibre statements additionally require the explicit
`UniformResidualStabilization` seam.  The choice-family laws are equations at
`pi0`, not equations between proof-relevant reduction paths.  No concrete
Python certificate is silently converted into a Lean inhabitant here.

In particular, this module constructs no global literal normalization,
literal-to-Morse functor, conservative reflection, three-cell, shell filler,
or global/globular coherence theorem.
-/

namespace EnvLean.Audit6Capstone

open EnvLean.ArithmeticMacroball
open EnvLean.LiteralFibredDisposition
open EnvLean.MorseLocalizedClassification
open EnvLean.ComponentModuliComparison
open EnvLean.ContextualCoherence

universe u v w

/-! ## Global component comparison, with the stabilization seam visible -/

/-- The exact global quotient-set conclusions.  The stabilization certificate
is an explicit index of this record: without it, the two `Nat` embeddings and
the resulting failure of literal `Phi`-completeness are unavailable. -/
structure GlobalComponentResult
    {Literal : Type u}
    (presentation : LiteralSemanticPresentation Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    {Separator : Type v}
    (stabilization : UniformResidualStabilization presentation Separator) where
  /-- Work 113's global classification of the generated Morse component set. -/
  morseComponentsEquivPhiImage :
    MorseComponent (semanticSphereWork86Family Choice choiceExists) ≃
      SemanticPhiImage
  /-- Work 114's comparison is onto at object-component level. -/
  comparisonSurjective :
    Function.Surjective
      (literalToMorseComponent presentation Choice choiceExists)
  /-- Its kernel pair is exactly equality of the induced `Phi` coordinate. -/
  comparisonKernel : ∀
      left right : LiteralPresentationComponent presentation,
    literalToMorseComponent presentation Choice choiceExists left =
        literalToMorseComponent presentation Choice choiceExists right ↔
      literalComponentPhi presentation left =
        literalComponentPhi presentation right
  /-- Literal components decompose into their exact residual `Phi` fibres. -/
  literalComponentsSigmaResidual :
    LiteralPresentationComponent presentation ≃
      Σ polynomial : SemanticPhiImage,
        PhiResidualModuli presentation polynomial
  /-- Every realized `Phi` fibre has an injected copy of `Nat`. -/
  everyResidualFibreHasNat : ∀ polynomial : SemanticPhiImage,
    Nat ↪ PhiResidualModuli presentation polynomial
  /-- Equivalently, every fibre of the literal-to-Morse comparison does. -/
  everyComparisonFibreHasNat : ∀
      target : MorseComponent
        (semanticSphereWork86Family Choice choiceExists),
    Nat ↪ MorseComparisonFibre
      presentation Choice choiceExists target
  /-- Given any realized polynomial, uniform stabilization obstructs
  injectivity of the component comparison. -/
  comparisonNotInjective : ∀ _polynomial : SemanticPhiImage,
    ¬ Function.Injective
      (literalToMorseComponent presentation Choice choiceExists)
  /-- Consequently equal semantic `Phi` cannot classify literal components.
  This is a conditional conclusion from the supplied stabilization seam, not
  a claim that Lean has manufactured the executable geometric family. -/
  literalPhiCompletenessFails : ∀ _polynomial : SemanticPhiImage,
    ¬ (∀ {left right : Literal},
      spherePhi (presentation.sphere left) =
          spherePhi (presentation.sphere right) →
        Relation.EqvGen presentation.step left right)

/-- Assemble the global component result solely from the Work-113/114
theorems and the supplied uniform residual stabilization. -/
noncomputable def globalComponentResult
    {Literal : Type u}
    (presentation : LiteralSemanticPresentation Literal)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    {Separator : Type v}
    (stabilization : UniformResidualStabilization presentation Separator) :
    GlobalComponentResult
      presentation Choice choiceExists stabilization where
  morseComponentsEquivPhiImage :=
    semanticSphereComponentEquivPhiImage Choice choiceExists
  comparisonSurjective :=
    literalToMorseComponent_surjective presentation Choice choiceExists
  comparisonKernel :=
    literalToMorseComponent_eq_iff_phi_eq
      presentation Choice choiceExists
  literalComponentsSigmaResidual :=
    literalComponentsEquivSigmaPhiResidualModuli presentation
  everyResidualFibreHasNat :=
    everyPhiResidualFibreEmbedding presentation stabilization
  everyComparisonFibreHasNat :=
    everyMorseComparisonFibreEmbedding
      presentation stabilization Choice choiceExists
  comparisonNotInjective := fun polynomial ↦
    literalToMorseComponent_not_injective_of_uniform_stabilization
      presentation stabilization Choice choiceExists polynomial
  literalPhiCompletenessFails := by
    intro polynomial complete
    have comparisonInjective : Function.Injective
        (literalToMorseComponent presentation Choice choiceExists) :=
      (literalToMorseComponent_injective_iff
        presentation Choice choiceExists).2 complete
    exact
      (literalToMorseComponent_not_injective_of_uniform_stabilization
        presentation stabilization Choice choiceExists polynomial)
        comparisonInjective

/-! ## Choice-family laws only after component truncation -/

/-- The complete choice-family comparison laws used by the capstone.  Every
field is an equality of component-set equivalences (or a commuting equality
of component-set maps); no field mentions `PolyMorseZigzag` derivations. -/
structure Pi0ChoiceResult
    {Literal : Type u}
    (presentation : LiteralSemanticPresentation Literal)
    (FirstChoice : SemanticSphere → Type)
    (firstChoiceExists : ∀ sphere, Nonempty (FirstChoice sphere))
    (SecondChoice : SemanticSphere → Type)
    (secondChoiceExists : ∀ sphere, Nonempty (SecondChoice sphere))
    (ThirdChoice : SemanticSphere → Type)
    (thirdChoiceExists : ∀ sphere, Nonempty (ThirdChoice sphere)) where
  identity :
    choiceFamilyComponentEquiv
        FirstChoice firstChoiceExists FirstChoice firstChoiceExists =
      Equiv.refl
        (MorseComponent
          (semanticSphereWork86Family FirstChoice firstChoiceExists))
  inverse :
    (choiceFamilyComponentEquiv
      FirstChoice firstChoiceExists SecondChoice secondChoiceExists).symm =
        choiceFamilyComponentEquiv
          SecondChoice secondChoiceExists FirstChoice firstChoiceExists
  composition :
    (choiceFamilyComponentEquiv
      FirstChoice firstChoiceExists SecondChoice secondChoiceExists).trans
        (choiceFamilyComponentEquiv
          SecondChoice secondChoiceExists ThirdChoice thirdChoiceExists) =
      choiceFamilyComponentEquiv
        FirstChoice firstChoiceExists ThirdChoice thirdChoiceExists
  preservesPhi : ∀ component,
    semanticSphereComponentEquivPhiImage
        SecondChoice secondChoiceExists
        (choiceFamilyComponentEquiv
          FirstChoice firstChoiceExists SecondChoice secondChoiceExists
          component) =
      semanticSphereComponentEquivPhiImage
        FirstChoice firstChoiceExists component
  uniqueThroughPhi : ∀
      candidate :
        MorseComponent
            (semanticSphereWork86Family FirstChoice firstChoiceExists) ≃
          MorseComponent
            (semanticSphereWork86Family SecondChoice secondChoiceExists),
    (∀ component,
      semanticSphereComponentEquivPhiImage
          SecondChoice secondChoiceExists (candidate component) =
        semanticSphereComponentEquivPhiImage
          FirstChoice firstChoiceExists component) →
      candidate = choiceFamilyComponentEquiv
        FirstChoice firstChoiceExists SecondChoice secondChoiceExists
  preservesOriginal : ∀ sphere : SemanticSphere,
    choiceFamilyComponentEquiv
        FirstChoice firstChoiceExists SecondChoice secondChoiceExists
        (componentClass
          (semanticSphereWork86Family FirstChoice firstChoiceExists)
          (.original sphere)) =
      componentClass
        (semanticSphereWork86Family SecondChoice secondChoiceExists)
        (.original sphere)
  literalComparisonCommutes :
    choiceFamilyComponentEquiv
        FirstChoice firstChoiceExists SecondChoice secondChoiceExists ∘
      literalToMorseComponent
        presentation FirstChoice firstChoiceExists =
      literalToMorseComponent
        presentation SecondChoice secondChoiceExists

/-- Assemble the `pi0` choice laws from Work 115. -/
theorem pi0ChoiceResult
    {Literal : Type u}
    (presentation : LiteralSemanticPresentation Literal)
    (FirstChoice : SemanticSphere → Type)
    (firstChoiceExists : ∀ sphere, Nonempty (FirstChoice sphere))
    (SecondChoice : SemanticSphere → Type)
    (secondChoiceExists : ∀ sphere, Nonempty (SecondChoice sphere))
    (ThirdChoice : SemanticSphere → Type)
    (thirdChoiceExists : ∀ sphere, Nonempty (ThirdChoice sphere)) :
    Pi0ChoiceResult presentation
      FirstChoice firstChoiceExists
      SecondChoice secondChoiceExists
      ThirdChoice thirdChoiceExists where
  identity := choiceFamilyComponentEquiv_self
    FirstChoice firstChoiceExists
  inverse := choiceFamilyComponentEquiv_symm
    FirstChoice firstChoiceExists SecondChoice secondChoiceExists
  composition := choiceFamilyComponentEquiv_trans
    FirstChoice firstChoiceExists
    SecondChoice secondChoiceExists
    ThirdChoice thirdChoiceExists
  preservesPhi := choiceFamilyComponentEquiv_toPhi
    FirstChoice firstChoiceExists SecondChoice secondChoiceExists
  uniqueThroughPhi := choiceFamilyComponentEquiv_unique
    FirstChoice firstChoiceExists SecondChoice secondChoiceExists
  preservesOriginal := choiceFamilyComponentEquiv_original
    FirstChoice firstChoiceExists SecondChoice secondChoiceExists
  literalComparisonCommutes :=
    literalToMorseComponent_changeChoice_commutes presentation
      FirstChoice firstChoiceExists SecondChoice secondChoiceExists

/-! ## Certificate-relative bounded path-class conclusion -/

/-- What Work 115 derives from a *supplied* bounded Tietze certificate.  The
record is indexed by that exact finite presentation and certificate, so it
cannot be read as a certificate for all literal contexts. -/
structure BoundedContextualResult
    {graph : FiniteReversibleGraph.{u, v}}
    (presentation : FiniteFacePresentation.{u, v, w} graph)
    (certificate : BoundedTietzeEliminationCertificate presentation) where
  normalizationCost : ∀ {source target : graph.Vertex}
      (path : FilledPath graph source target),
    (certificate.normalize path).cost ≤
      (certificate.localBound + 2) * path.nodeCount
  comparisonCost : ∀ {source target : graph.Vertex}
      (left right : FilledPath graph source target),
    (certificate.compare left right).cost ≤
      (certificate.localBound + 2) *
        (left.nodeCount + right.nodeCount) + 1
  pathClassesSubsingleton : ∀ source target : graph.Vertex,
    Subsingleton (FilledPathClass presentation source target)
  pathClassesThin : ∀ {source target : graph.Vertex}
      (left right : FilledPathClass presentation source target),
    left = right

/-- Assemble exactly the quantitative normalization and thinness consequences
of the supplied certificate. -/
theorem boundedContextualResult
    {graph : FiniteReversibleGraph.{u, v}}
    (presentation : FiniteFacePresentation.{u, v, w} graph)
    (certificate : BoundedTietzeEliminationCertificate presentation) :
    BoundedContextualResult presentation certificate where
  normalizationCost := certificate.normalize_cost_le
  comparisonCost := certificate.compare_cost_le
  pathClassesSubsingleton :=
    filledPathClass_subsingleton certificate
  pathClassesThin := filledPathClass_thin certificate

/-! ## Machine-readable scope boundary -/

/-- This declaration is documentation, not a surrogate mathematical
hypothesis.  It prevents the capstone's three typed layers from being reported
as a global literal or globular coherence theorem. -/
def scopeNonclaim : String :=
  "component-set Morse classification and residual literal moduli; " ++
  "certificate-relative bounded path-class thinness only; no global literal " ++
  "normalization, literal-to-Morse functor or reflection, three-cell filler, " ++
  "or global/globular coherence theorem"

theorem scopeNonclaim_exact :
    scopeNonclaim =
      "component-set Morse classification and residual literal moduli; " ++
      "certificate-relative bounded path-class thinness only; no global literal " ++
      "normalization, literal-to-Morse functor or reflection, three-cell filler, " ++
      "or global/globular coherence theorem" := by
  rfl

end EnvLean.Audit6Capstone

#print axioms EnvLean.Audit6Capstone.globalComponentResult
#print axioms EnvLean.Audit6Capstone.pi0ChoiceResult
#print axioms EnvLean.Audit6Capstone.boundedContextualResult
#print axioms EnvLean.Audit6Capstone.scopeNonclaim_exact
