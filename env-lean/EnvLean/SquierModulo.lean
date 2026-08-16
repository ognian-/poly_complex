import EnvLean.ACModuloSquares

set_option linter.style.header false

/-! # Work 94: scoped Squier-modulo interfaces

This module formalizes two positive or exact-negative local statements.  The
selected literal forward orientation of `E` cannot satisfy its well-founded
premise, and every ordered word in the one-generator Work-72 fixture reduces
using its primitive attaching relator or the inverse relator.  The latter is
a word/path statement, not an inference from abelianized homology.

Coherence, globularization, finite-homotopy-basis, and universal non-FDT
evidence remain separately typed certificate interfaces.  No inhabitant of
those interfaces is fabricated here, and the three global PAC statuses below
are data-valued `open_` records rather than mathematical negations.
-/

namespace EnvLean.SquierModulo

open ACRewrite
open ACRewrite.Term
open ACProofPresentation
open ACModuloSquares

universe u v w

/-! ## Exact selected forward-E premise failure -/

/-- The exact well-foundedness field required by the selected literal
forward-`E` premise package.  It does not stand for every possible equation
orientation. -/
structure SelectedPACForwardEPremisePackage (σ : Type u) : Prop where
  orientedEWellFounded :
    WellFounded
      (fun (target source : Term σ) => (PAC σ).E source target)

/-- The retained ADD-commutativity two-cycle makes this selected package
impossible.  This theorem does not assert noncoherence or non-FDT. -/
theorem noSelectedPACForwardEPremisePackage
    {σ : Type u} (a b : Term σ) :
    ¬ SelectedPACForwardEPremisePackage σ := by
  intro package
  exact orientedE_normalization_prerequisite_unavailable a b
    package.orientedEWellFounded

/-! ## Universal Work-72 free-word decomposition -/

/-- Signed letters in the ordered free-word model on one generator `g`. -/
inductive SignedG where
  | positive
  | negative
deriving DecidableEq, Repr

/-- The primitive attaching relator is the one-letter word `g⁻¹`. -/
def work72AttachingWord : List SignedG := [.negative]

/-- One contextual use of `g⁻¹ = 1`, or of its inverse relation `g = 1`.
The prefix and suffix are retained, so this is an ordered word calculation. -/
inductive Work72RelatorStep : List SignedG → List SignedG → Prop where
  | eraseRelator (pre post : List SignedG) :
      Work72RelatorStep
        (pre ++ SignedG.negative :: post) (pre ++ post)
  | eraseInverseRelator (pre post : List SignedG) :
      Work72RelatorStep
        (pre ++ SignedG.positive :: post) (pre ++ post)

/-- A typed decomposition is an explicit finite relation path to the empty
word. -/
structure Work72FreeWordDecomposition (word : List SignedG) : Prop where
  reduction : Relation.ReflTransGen Work72RelatorStep word []

/-- Every finite ordered `g^{±1}` word has a contextual decomposition by the
primitive Work-72 relator. -/
theorem work72_every_freeWord_reduces (word : List SignedG) :
    Relation.ReflTransGen Work72RelatorStep word [] := by
  induction word with
  | nil => exact Relation.ReflTransGen.refl
  | cons letter tail inductionHypothesis =>
      cases letter with
      | positive =>
          exact (Relation.ReflTransGen.single
            (Work72RelatorStep.eraseInverseRelator [] tail)).trans
              inductionHypothesis
      | negative =>
          exact (Relation.ReflTransGen.single
            (Work72RelatorStep.eraseRelator [] tail)).trans
              inductionHypothesis

/-- Package the universal reduction as the requested nonabelian word/path
decomposition certificate. -/
theorem work72_freeWord_decomposition (word : List SignedG) :
    Work72FreeWordDecomposition word where
  reduction := work72_every_freeWord_reduces word

@[simp] theorem work72_attachingWord_is_primitive :
    work72AttachingWord = [.negative] := rfl

/-! ## Separate certificate interfaces -/

/-- Filling every raw double boundary is extra data. -/
structure DoubleCoherenceCertificate
    (Boundary : Type u) (Filler : Boundary → Type v) : Type (max u v) where
  fill : ∀ boundary, Nonempty (Filler boundary)

/-- Passing from a double presentation to a globular one requires a quotient
map, compatibility, and comparison homotopies in addition to source double
coherence. -/
structure DoubleToGlobularCertificate
    (RawBoundary : Type u) (GlobularBoundary : Type v)
    (RawFiller : RawBoundary → Type w) : Type (max u v w) where
  sourceDoubleCoherence : DoubleCoherenceCertificate RawBoundary RawFiller
  quotientBoundary : RawBoundary → GlobularBoundary
  quotientCompatibility : Prop
  comparisonHomotopies : Prop

/-- A finite homotopy basis has an actual finite generator type and a
generation operation for every boundary; finite registries alone do not
inhabit this structure. -/
structure FiniteHomotopyBasisCertificate
    (Boundary : Type u) (Filler : Boundary → Type v) :
    Type (max u v + 1) where
  Generator : Type u
  generatorFinite : Finite Generator
  generatorBoundary : Generator → Boundary
  evaluateBoundary : List Generator → Boundary
  generatorBoundaryReplay :
    ∀ generator, evaluateBoundary [generator] = generatorBoundary generator
  decompose : ∀ boundary, ∃ word : List Generator,
    evaluateBoundary word = boundary
  realize : ∀ word, Nonempty (Filler (evaluateBoundary word))

/-- Fail-closed universal evidence required before stating non-FDT.  Merely
finding loops outside one proposed atlas cannot inhabit this interface. -/
structure UniversalNonFDTCertificate
    (Boundary : Type u) (Filler : Boundary → Type v) : Type (max u v + 1) where
  rejectsEveryFiniteBasis :
    ∀ _candidate : FiniteHomotopyBasisCertificate Boundary Filler, False

/-! ## Data-only global dispositions -/

inductive Presentation where
  | pac
  | geometricTotal
deriving DecidableEq, Repr

inductive Property where
  | doubleCoherence
  | globularCoherence
  | finiteDerivationType
deriving DecidableEq, Repr

inductive Verdict where
  | proved
  | provedNot
  | open_
deriving DecidableEq, Repr

structure Disposition where
  presentation : Presentation
  property : Property
  verdict : Verdict
  blockers : List String
  blockersNonempty : blockers ≠ []
deriving Repr

def pacDoubleCoherenceDisposition : Disposition where
  presentation := .pac
  property := .doubleCoherence
  verdict := .open_
  blockers := ["selected-forward-E", "equation-action-fillers"]
  blockersNonempty := by simp

def pacGlobularCoherenceDisposition : Disposition where
  presentation := .pac
  property := .globularCoherence
  verdict := .open_
  blockers :=
    ["source-double-coherence", "quotient-compatibility",
      "comparison-homotopies"]
  blockersNonempty := by simp

def pacFiniteDerivationTypeDisposition : Disposition where
  presentation := .pac
  property := .finiteDerivationType
  verdict := .open_
  blockers :=
    ["source-scope-adapters", "convergence", "finite-homotopy-basis",
      "finite-Tietze-comparison"]
  blockersNonempty := by simp

@[simp] theorem pac_double_status_open :
    pacDoubleCoherenceDisposition.verdict = .open_ := rfl

@[simp] theorem pac_globular_status_open :
    pacGlobularCoherenceDisposition.verdict = .open_ := rfl

@[simp] theorem pac_fdt_status_open :
    pacFiniteDerivationTypeDisposition.verdict = .open_ := rfl

#print axioms noSelectedPACForwardEPremisePackage
#print axioms work72_every_freeWord_reduces
#print axioms work72_freeWord_decomposition
#print axioms pac_double_status_open
#print axioms pac_globular_status_open
#print axioms pac_fdt_status_open

end EnvLean.SquierModulo
