import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 124: dimension-indexed equational kernel

This file gives an intrinsically well-sorted finite signature and term
language, total and partial algebras, law satisfaction, literal rank tags,
and a small globular-tower interface.  Its transport theorems keep four
directions separate:

* an arbitrary homomorphism transports an identity only to valuations in its
  image;
* a componentwise-surjective homomorphism transports it to the whole target;
* a componentwise-injective homomorphism reflects target identities to the
  source; and
* a componentwise isomorphism gives equivalence.

Signature interpretations are term-valued and carry an explicit evaluator
square.  No equation of evaluator outputs is inferred from tests, and none of
the ranks below is identified with geometric cells or cellular chains.
-/

namespace EnvLean.DimensionalEquational

/-! ## Finite many-sorted signatures and intrinsically typed terms -/

/-- A literally finite many-sorted signature.  Operations and sorts are
indexed by finite types, and every input position has a declared sort. -/
structure FiniteSignature where
  sortCount : ℕ
  operationCount : ℕ
  arity : Fin operationCount → ℕ
  inputSort : (operation : Fin operationCount) → Fin (arity operation) →
    Fin sortCount
  outputSort : Fin operationCount → Fin sortCount

namespace FiniteSignature

abbrev SortIndex (signature : FiniteSignature) := Fin signature.sortCount
abbrev Operation (signature : FiniteSignature) := Fin signature.operationCount

end FiniteSignature

/-- A finite typed variable context. -/
structure Context (signature : FiniteSignature) where
  size : ℕ
  sort : Fin size → signature.SortIndex

namespace Context

/-- Transport a context's sort labels along a sort map. -/
abbrev map {source target : FiniteSignature}
    (sortMap : source.SortIndex → target.SortIndex) (context : Context source) :
    Context target where
  size := context.size
  sort := fun index => sortMap (context.sort index)

/-- The formal input context of one operation. -/
abbrev operationInputs (signature : FiniteSignature)
    (operation : signature.Operation) : Context signature where
  size := signature.arity operation
  sort := signature.inputSort operation

end Context

/-- Well-sorted terms.  The result sort occurs in the type, so malformed
applications cannot be constructed. -/
inductive Term (signature : FiniteSignature) (context : Context signature) :
    signature.SortIndex → Type where
  | var (index : Fin context.size) : Term signature context (context.sort index)
  | op (operation : signature.Operation)
      (arguments : (index : Fin (signature.arity operation)) →
        Term signature context (signature.inputSort operation index)) :
      Term signature context (signature.outputSort operation)

namespace Term

/-- Simultaneous, sort-preserving substitution of a finite context. -/
def substitute {signature : FiniteSignature}
    {sourceContext targetContext : Context signature}
    (replacement : (index : Fin sourceContext.size) →
      Term signature targetContext (sourceContext.sort index)) :
    {sort : signature.SortIndex} → Term signature sourceContext sort →
      Term signature targetContext sort
  | _, .var index => replacement index
  | _, .op operation arguments =>
      .op operation (fun index => substitute replacement (arguments index))

end Term

/-! ## Total algebras, valuations, laws, and satisfaction -/

/-- A total algebra over a finite many-sorted signature. -/
structure TotalAlgebra (signature : FiniteSignature) where
  Carrier : signature.SortIndex → Type
  operation : (symbol : signature.Operation) →
    ((index : Fin (signature.arity symbol)) →
      Carrier (signature.inputSort symbol index)) →
    Carrier (signature.outputSort symbol)

/-- A valuation assigns a carrier value of the declared sort to each
variable position. -/
abbrev Valuation {signature : FiniteSignature}
    (algebra : TotalAlgebra signature) (context : Context signature) :=
  (index : Fin context.size) → algebra.Carrier (context.sort index)

/-- Total evaluation of an intrinsically well-sorted term. -/
def Term.evaluate {signature : FiniteSignature} {context : Context signature}
    (algebra : TotalAlgebra signature) (valuation : Valuation algebra context) :
    {sort : signature.SortIndex} → Term signature context sort → algebra.Carrier sort
  | _, .var index => valuation index
  | _, .op operation arguments =>
      algebra.operation operation
        (fun index => evaluate algebra valuation (arguments index))

/-- Evaluation after substitution is evaluation under the induced
valuation. -/
theorem Term.evaluate_substitute {signature : FiniteSignature}
    {sourceContext targetContext : Context signature}
    (algebra : TotalAlgebra signature)
    (valuation : Valuation algebra targetContext)
    (replacement : (index : Fin sourceContext.size) →
      Term signature targetContext (sourceContext.sort index))
    {sort : signature.SortIndex} (term : Term signature sourceContext sort) :
    (term.substitute replacement).evaluate algebra valuation =
      term.evaluate algebra
        (fun index => (replacement index).evaluate algebra valuation) := by
  induction term with
  | var index => rfl
  | op symbol arguments ih =>
      simp only [Term.substitute, Term.evaluate]
      congr 1
      funext index
      exact ih index

/-- A typed identity in a finite variable context. -/
structure Law (signature : FiniteSignature) where
  context : Context signature
  sort : signature.SortIndex
  left : Term signature context sort
  right : Term signature context sort

/-- Satisfaction of one identity by a total algebra. -/
def TotalAlgebra.Satisfies {signature : FiniteSignature}
    (algebra : TotalAlgebra signature) (law : Law signature) : Prop :=
  ∀ valuation : Valuation algebra law.context,
    law.left.evaluate algebra valuation = law.right.evaluate algebra valuation

/-- A theory is a predicate on typed laws; it need not be finitely generated. -/
abbrev Theory (signature : FiniteSignature) := Set (Law signature)

/-- Satisfaction of every law selected by a theory predicate. -/
def TotalAlgebra.SatisfiesTheory {signature : FiniteSignature}
    (algebra : TotalAlgebra signature) (theory : Theory signature) : Prop :=
  ∀ ⦃law⦄, law ∈ theory → algebra.Satisfies law

/-! ## Partial algebras and domain-aware satisfaction -/

/-- A partial algebra stores definedness before its operation value. -/
structure PartialAlgebra (signature : FiniteSignature) where
  Carrier : signature.SortIndex → Type
  Defined : (symbol : signature.Operation) →
    ((index : Fin (signature.arity symbol)) →
      Carrier (signature.inputSort symbol index)) → Prop
  operation : (symbol : signature.Operation) →
    (arguments : (index : Fin (signature.arity symbol)) →
      Carrier (signature.inputSort symbol index)) →
    Defined symbol arguments → Carrier (signature.outputSort symbol)

abbrev PartialValuation {signature : FiniteSignature}
    (algebra : PartialAlgebra signature) (context : Context signature) :=
  (index : Fin context.size) → algebra.Carrier (context.sort index)

/-- Proof-relevant evaluation for partial operations.  An operation node has
a value only after all children evaluate and its declared domain holds. -/
inductive PartialEvaluation {signature : FiniteSignature}
    {context : Context signature} (algebra : PartialAlgebra signature)
    (valuation : PartialValuation algebra context) :
    {sort : signature.SortIndex} → Term signature context sort →
      algebra.Carrier sort → Prop where
  | var (index : Fin context.size) :
      PartialEvaluation algebra valuation (.var index) (valuation index)
  | op (symbol : signature.Operation)
      (arguments : (index : Fin (signature.arity symbol)) →
        Term signature context (signature.inputSort symbol index))
      (values : (index : Fin (signature.arity symbol)) →
        algebra.Carrier (signature.inputSort symbol index))
      (evaluates : ∀ index,
        PartialEvaluation algebra valuation (arguments index) (values index))
      (defined : algebra.Defined symbol values) :
      PartialEvaluation algebra valuation (.op symbol arguments)
        (algebra.operation symbol values defined)

/-- A partial-law valuation is jointly admissible only when both sides have
values.  Thus `undefined = undefined` is not silently treated as evidence. -/
def PartialAlgebra.JointlyAdmissible {signature : FiniteSignature}
    (algebra : PartialAlgebra signature) (law : Law signature)
    (valuation : PartialValuation algebra law.context) : Prop :=
  (∃ leftValue, PartialEvaluation algebra valuation law.left leftValue) ∧
    (∃ rightValue, PartialEvaluation algebra valuation law.right rightValue)

/-- Domain-aware weak satisfaction: whenever both sides are defined, their
evaluated values agree. -/
def PartialAlgebra.SatisfiesOnDomain {signature : FiniteSignature}
    (algebra : PartialAlgebra signature) (law : Law signature) : Prop :=
  ∀ (valuation : PartialValuation algebra law.context),
    algebra.JointlyAdmissible law valuation →
      ∃ value,
        PartialEvaluation algebra valuation law.left value ∧
        PartialEvaluation algebra valuation law.right value

/-- Strong guarded satisfaction requires both sides to evaluate to one common
value at every admitted valuation.  In particular, a valuation where both
sides are undefined does not satisfy the law. -/
def PartialAlgebra.StronglySatisfiesOnGuard {signature : FiniteSignature}
    (algebra : PartialAlgebra signature) (law : Law signature)
    (guard : PartialValuation algebra law.context → Prop) : Prop :=
  (∃ valuation : PartialValuation algebra law.context, guard valuation) ∧
    ∀ valuation : PartialValuation algebra law.context,
      guard valuation →
        ∃ value,
          PartialEvaluation algebra valuation law.left value ∧
          PartialEvaluation algebra valuation law.right value

/-- Strong unguarded satisfaction is the guarded definition on every
valuation.  It therefore requires both sides to be defined and equal
everywhere, matching the executable Work-124 convention. -/
def PartialAlgebra.StronglySatisfies {signature : FiniteSignature}
    (algebra : PartialAlgebra signature) (law : Law signature) : Prop :=
  algebra.StronglySatisfiesOnGuard law (fun _ => True)

/-- The unguarded and all-valuations guarded formulations are definitionally
the same contract. -/
theorem PartialAlgebra.stronglySatisfies_iff_allGuard
    {signature : FiniteSignature} (algebra : PartialAlgebra signature)
    (law : Law signature) :
    algebra.StronglySatisfies law ↔
      algebra.StronglySatisfiesOnGuard law (fun _ => True) := by
  rfl

/-! ## Homomorphisms and exact identity transport -/

/-- A sortwise map preserving every operation on the nose. -/
structure TotalHom {signature : FiniteSignature}
    (source target : TotalAlgebra signature) where
  toFun : (sort : signature.SortIndex) → source.Carrier sort → target.Carrier sort
  map_operation : ∀ (symbol : signature.Operation)
      (arguments : (index : Fin (signature.arity symbol)) →
        source.Carrier (signature.inputSort symbol index)),
    toFun (signature.outputSort symbol) (source.operation symbol arguments) =
      target.operation symbol
        (fun index => toFun (signature.inputSort symbol index) (arguments index))

namespace TotalHom

/-- Homomorphisms commute with evaluation of every well-sorted term. -/
theorem evaluate_map {signature : FiniteSignature}
    {source target : TotalAlgebra signature} (hom : TotalHom source target)
    {context : Context signature} (valuation : Valuation source context)
    {sort : signature.SortIndex} (term : Term signature context sort) :
    hom.toFun sort (term.evaluate source valuation) =
      term.evaluate target
        (fun index => hom.toFun (context.sort index) (valuation index)) := by
  induction term with
  | var index => rfl
  | op symbol arguments ih =>
      simp only [Term.evaluate]
      rw [hom.map_operation]
      congr 1
      funext index
      exact ih index

/-- A target valuation is in the homomorphism image when it comes with one
explicit source lift. -/
def ValuationInImage {signature : FiniteSignature}
    {source target : TotalAlgebra signature} (hom : TotalHom source target)
    {context : Context signature} (valuation : Valuation target context) : Prop :=
  ∃ lift : Valuation source context,
    ∀ index,
      hom.toFun (context.sort index) (lift index) = valuation index

/-- Satisfaction restricted to target valuations lying in a hom image. -/
def TargetSatisfiesOnImage {signature : FiniteSignature}
    {source target : TotalAlgebra signature} (hom : TotalHom source target)
    (law : Law signature) : Prop :=
  ∀ valuation : Valuation target law.context,
    hom.ValuationInImage valuation →
      law.left.evaluate target valuation = law.right.evaluate target valuation

/-- T1/image: every identity true in the source descends to the literal
homomorphic image.  No surjectivity is used or claimed. -/
theorem satisfies_on_image {signature : FiniteSignature}
    {source target : TotalAlgebra signature} (hom : TotalHom source target)
    (law : Law signature) (sourceSatisfies : source.Satisfies law) :
    hom.TargetSatisfiesOnImage law := by
  rintro valuation ⟨lift, lift_spec⟩
  calc
    law.left.evaluate target valuation =
        law.left.evaluate target
          (fun index => hom.toFun (law.context.sort index) (lift index)) := by
      congr 1
      funext index
      exact (lift_spec index).symm
    _ = hom.toFun law.sort (law.left.evaluate source lift) :=
      (hom.evaluate_map lift law.left).symm
    _ = hom.toFun law.sort (law.right.evaluate source lift) :=
      congrArg (hom.toFun law.sort) (sourceSatisfies lift)
    _ = law.right.evaluate target
          (fun index => hom.toFun (law.context.sort index) (lift index)) :=
      hom.evaluate_map lift law.right
    _ = law.right.evaluate target valuation := by
      congr 1
      funext index
      exact lift_spec index

/-- Componentwise surjectivity is literal at every declared sort. -/
def ComponentwiseSurjective {signature : FiniteSignature}
    {source target : TotalAlgebra signature} (hom : TotalHom source target) : Prop :=
  ∀ sort, Function.Surjective (hom.toFun sort)

/-- Componentwise injectivity is literal at every declared sort. -/
def ComponentwiseInjective {signature : FiniteSignature}
    {source target : TotalAlgebra signature} (hom : TotalHom source target) : Prop :=
  ∀ sort, Function.Injective (hom.toFun sort)

/-- T1/surjection: source satisfaction descends to the entire target under
the exact componentwise-surjectivity hypothesis. -/
theorem satisfaction_descends_of_surjective {signature : FiniteSignature}
    {source target : TotalAlgebra signature} (hom : TotalHom source target)
    (surjective : hom.ComponentwiseSurjective) (law : Law signature)
    (sourceSatisfies : source.Satisfies law) : target.Satisfies law := by
  classical
  intro valuation
  choose lift lift_spec using fun index =>
    surjective (law.context.sort index) (valuation index)
  exact hom.satisfies_on_image law sourceSatisfies valuation ⟨lift, lift_spec⟩

/-- T1/injection: target satisfaction reflects to the source in the reverse
direction along a componentwise embedding. -/
theorem satisfaction_reflects_of_injective {signature : FiniteSignature}
    {source target : TotalAlgebra signature} (hom : TotalHom source target)
    (injective : hom.ComponentwiseInjective) (law : Law signature)
    (targetSatisfies : target.Satisfies law) : source.Satisfies law := by
  intro valuation
  apply injective law.sort
  rw [hom.evaluate_map valuation law.left, hom.evaluate_map valuation law.right]
  exact targetSatisfies _

/-- A componentwise algebra isomorphism is a homomorphism whose carrier maps
are bijective at every declared sort. -/
structure Iso {signature : FiniteSignature}
    (source target : TotalAlgebra signature) where
  hom : TotalHom source target
  bijective : ∀ sort, Function.Bijective (hom.toFun sort)

/-- T1/isomorphism: satisfaction is equivalent in both directions. -/
theorem Iso.satisfaction_iff {signature : FiniteSignature}
    {source target : TotalAlgebra signature} (isomorphism : Iso source target)
    (law : Law signature) : source.Satisfies law ↔ target.Satisfies law := by
  constructor
  · exact isomorphism.hom.satisfaction_descends_of_surjective
      (fun sort => (isomorphism.bijective sort).2) law
  · exact isomorphism.hom.satisfaction_reflects_of_injective
      (fun sort => (isomorphism.bijective sort).1) law

/-- Image-restricted satisfaction of every selected law in a theory. -/
def TargetSatisfiesTheoryOnImage {signature : FiniteSignature}
    {source target : TotalAlgebra signature} (hom : TotalHom source target)
    (theory : Theory signature) : Prop :=
  ∀ ⦃law⦄, law ∈ theory → hom.TargetSatisfiesOnImage law

/-- T1/image at theory level. -/
theorem satisfiesTheory_on_image {signature : FiniteSignature}
    {source target : TotalAlgebra signature} (hom : TotalHom source target)
    (theory : Theory signature) (sourceSatisfies : source.SatisfiesTheory theory) :
    hom.TargetSatisfiesTheoryOnImage theory := by
  intro law law_in
  exact hom.satisfies_on_image law (sourceSatisfies law_in)

/-- T1/surjection at theory level. -/
theorem satisfactionTheory_descends_of_surjective
    {signature : FiniteSignature}
    {source target : TotalAlgebra signature} (hom : TotalHom source target)
    (surjective : hom.ComponentwiseSurjective) (theory : Theory signature)
    (sourceSatisfies : source.SatisfiesTheory theory) :
    target.SatisfiesTheory theory := by
  intro law law_in
  exact hom.satisfaction_descends_of_surjective surjective law
    (sourceSatisfies law_in)

/-- T1/injection at theory level, in the reflection direction. -/
theorem satisfactionTheory_reflects_of_injective
    {signature : FiniteSignature}
    {source target : TotalAlgebra signature} (hom : TotalHom source target)
    (injective : hom.ComponentwiseInjective) (theory : Theory signature)
    (targetSatisfies : target.SatisfiesTheory theory) :
    source.SatisfiesTheory theory := by
  intro law law_in
  exact hom.satisfaction_reflects_of_injective injective law
    (targetSatisfies law_in)

/-- T1/isomorphism at theory level. -/
theorem Iso.satisfactionTheory_iff {signature : FiniteSignature}
    {source target : TotalAlgebra signature} (isomorphism : Iso source target)
    (theory : Theory signature) :
    source.SatisfiesTheory theory ↔ target.SatisfiesTheory theory := by
  constructor
  · exact isomorphism.hom.satisfactionTheory_descends_of_surjective
      (fun sort => (isomorphism.bijective sort).2) theory
  · exact isomorphism.hom.satisfactionTheory_reflects_of_injective
      (fun sort => (isomorphism.bijective sort).1) theory

end TotalHom

/-! ## Term-valued signature interpretations -/

/-- A typed interpretation sends source sorts to target sorts and each source
operation to a target term in the context of its mapped formal inputs. -/
structure Interpretation (source target : FiniteSignature) where
  sortMap : source.SortIndex → target.SortIndex
  operation : (symbol : source.Operation) →
    Term target
      ((Context.operationInputs source symbol).map sortMap)
      (sortMap (source.outputSort symbol))

namespace Interpretation

/-- Translate every source term by recursively substituting translated
arguments into the declared operation interpretation. -/
def translateTerm {source target : FiniteSignature}
    (interpretation : Interpretation source target)
    {context : Context source} {sort : source.SortIndex} :
    Term source context sort →
      Term target (context.map interpretation.sortMap)
        (interpretation.sortMap sort)
  | .var index =>
      Term.var (signature := target)
        (context := context.map interpretation.sortMap) index
  | .op symbol arguments =>
      (interpretation.operation symbol).substitute
        (fun index => interpretation.translateTerm (arguments index))

/-- Translate both sides and the result sort of a typed law. -/
def translateLaw {source target : FiniteSignature}
    (interpretation : Interpretation source target) (law : Law source) :
    Law target where
  context := law.context.map interpretation.sortMap
  sort := interpretation.sortMap law.sort
  left := interpretation.translateTerm law.left
  right := interpretation.translateTerm law.right

/-- An evaluator square records a carrier map and exact commutation for every
interpreted operation.  It is a premise, not a consequence of sampled
evaluation. -/
structure EvaluatorSquare {source target : FiniteSignature}
    (interpretation : Interpretation source target)
    (sourceAlgebra : TotalAlgebra source) (targetAlgebra : TotalAlgebra target)
    where
  map : (sort : source.SortIndex) → sourceAlgebra.Carrier sort →
    targetAlgebra.Carrier (interpretation.sortMap sort)
  commutes : ∀ (symbol : source.Operation)
      (arguments : (index : Fin (source.arity symbol)) →
        sourceAlgebra.Carrier (source.inputSort symbol index)),
    map (source.outputSort symbol) (sourceAlgebra.operation symbol arguments) =
      (interpretation.operation symbol).evaluate targetAlgebra
        (fun index => map (source.inputSort symbol index) (arguments index))

/-- The operation-level evaluator squares extend to all translated terms. -/
theorem EvaluatorSquare.evaluate_translate
    {source target : FiniteSignature}
    {interpretation : Interpretation source target}
    {sourceAlgebra : TotalAlgebra source} {targetAlgebra : TotalAlgebra target}
    (square : EvaluatorSquare interpretation sourceAlgebra targetAlgebra)
    {context : Context source} (valuation : Valuation sourceAlgebra context)
    {sort : source.SortIndex} (term : Term source context sort) :
    square.map sort (term.evaluate sourceAlgebra valuation) =
      (interpretation.translateTerm term).evaluate targetAlgebra
        (fun index => square.map (context.sort index) (valuation index)) := by
  induction term with
  | var index => rfl
  | op symbol arguments ih =>
      simp only [Term.evaluate, translateTerm]
      rw [square.commutes]
      rw [Term.evaluate_substitute]
      congr 1
      funext index
      exact ih index

/-- Satisfaction of a source identity transports through an evaluator square
for every target valuation explicitly induced by a source valuation. -/
theorem EvaluatorSquare.satisfaction_on_mapped_valuation
    {source target : FiniteSignature}
    {interpretation : Interpretation source target}
    {sourceAlgebra : TotalAlgebra source} {targetAlgebra : TotalAlgebra target}
    (square : EvaluatorSquare interpretation sourceAlgebra targetAlgebra)
    (law : Law source) (sourceSatisfies : sourceAlgebra.Satisfies law)
    (valuation : Valuation sourceAlgebra law.context) :
    (interpretation.translateTerm law.left).evaluate targetAlgebra
        (fun index => square.map (law.context.sort index) (valuation index)) =
      (interpretation.translateTerm law.right).evaluate targetAlgebra
        (fun index => square.map (law.context.sort index) (valuation index)) := by
  rw [← square.evaluate_translate valuation law.left,
    ← square.evaluate_translate valuation law.right, sourceSatisfies valuation]

/-- T1/signature translation: an evaluator square plus componentwise
surjectivity preserves satisfaction of the translated law on the whole target
context. -/
theorem EvaluatorSquare.satisfaction_of_surjective
    {source target : FiniteSignature}
    {interpretation : Interpretation source target}
    {sourceAlgebra : TotalAlgebra source} {targetAlgebra : TotalAlgebra target}
    (square : EvaluatorSquare interpretation sourceAlgebra targetAlgebra)
    (surjective : ∀ sort, Function.Surjective (square.map sort))
    (law : Law source) (sourceSatisfies : sourceAlgebra.Satisfies law) :
    targetAlgebra.Satisfies (interpretation.translateLaw law) := by
  classical
  intro targetValuation
  choose sourceValuation valuation_spec using fun index =>
    surjective (law.context.sort index) (targetValuation index)
  simpa only [translateLaw, valuation_spec] using
    square.satisfaction_on_mapped_valuation law sourceSatisfies sourceValuation

/-- T1/signature reflection: an evaluator square plus componentwise
injectivity reflects satisfaction of the translated law to the source. -/
theorem EvaluatorSquare.satisfaction_reflects_of_injective
    {source target : FiniteSignature}
    {interpretation : Interpretation source target}
    {sourceAlgebra : TotalAlgebra source} {targetAlgebra : TotalAlgebra target}
    (square : EvaluatorSquare interpretation sourceAlgebra targetAlgebra)
    (injective : ∀ sort, Function.Injective (square.map sort))
    (law : Law source)
    (targetSatisfies : targetAlgebra.Satisfies
      (interpretation.translateLaw law)) :
    sourceAlgebra.Satisfies law := by
  intro valuation
  apply injective law.sort
  rw [square.evaluate_translate valuation law.left,
    square.evaluate_translate valuation law.right]
  exact targetSatisfies _

/-- T1/signature isomorphism: a componentwise-bijective evaluator square
gives satisfaction equivalence for the source law and its translation. -/
theorem EvaluatorSquare.satisfaction_iff_of_bijective
    {source target : FiniteSignature}
    {interpretation : Interpretation source target}
    {sourceAlgebra : TotalAlgebra source} {targetAlgebra : TotalAlgebra target}
    (square : EvaluatorSquare interpretation sourceAlgebra targetAlgebra)
    (bijective : ∀ sort, Function.Bijective (square.map sort))
    (law : Law source) :
    sourceAlgebra.Satisfies law ↔
      targetAlgebra.Satisfies (interpretation.translateLaw law) := by
  constructor
  · exact square.satisfaction_of_surjective
      (fun sort => (bijective sort).2) law
  · exact square.satisfaction_reflects_of_injective
      (fun sort => (bijective sort).1) law

end Interpretation

/-! ## Literal ranks and a same-signature globular tower -/

/-- The four rank kinds are constructors, not interchangeable numeric
annotations. -/
inductive RankKind where
  | geometric
  | rewrite
  | representation
  | chainLinearization
deriving DecidableEq, Repr

/-- A literal tagged rank. -/
structure LiteralRank where
  kind : RankKind
  degree : ℕ
deriving DecidableEq, Repr

/-- Coordinates used when several independent gradings coexist. -/
structure GradingCoordinates where
  geometric : ℕ
  rewrite : ℕ
  representation : ℕ
  chainLinearization : ℕ
deriving DecidableEq, Repr

/-- A small dimension-indexed tower over one signature.  Source and target
are honest algebra homomorphisms; the two globularity equations are stored
sortwise on carrier elements. -/
structure GlobularTower (signature : FiniteSignature) where
  algebra : ℕ → TotalAlgebra signature
  source : (dimension : ℕ) → TotalHom (algebra (dimension + 1)) (algebra dimension)
  target : (dimension : ℕ) → TotalHom (algebra (dimension + 1)) (algebra dimension)
  sourceGlobular : ∀ (dimension : ℕ) (sort : signature.SortIndex)
      (value : (algebra (dimension + 2)).Carrier sort),
    (source dimension).toFun sort
        ((source (dimension + 1)).toFun sort value) =
      (source dimension).toFun sort
        ((target (dimension + 1)).toFun sort value)
  targetGlobular : ∀ (dimension : ℕ) (sort : signature.SortIndex)
      (value : (algebra (dimension + 2)).Carrier sort),
    (target dimension).toFun sort
        ((source (dimension + 1)).toFun sort value) =
      (target dimension).toFun sort
        ((target (dimension + 1)).toFun sort value)

/-- Every theory true at rank `d+1` is true on the source-boundary image at
rank `d`. -/
theorem GlobularTower.sourceTheory_on_image
    {signature : FiniteSignature} (tower : GlobularTower signature)
    (dimension : ℕ) (theory : Theory signature)
    (satisfies : (tower.algebra (dimension + 1)).SatisfiesTheory theory) :
    (tower.source dimension).TargetSatisfiesTheoryOnImage theory :=
  (tower.source dimension).satisfiesTheory_on_image theory satisfies

/-- Every theory true at rank `d+1` is true on the target-boundary image at
rank `d`. -/
theorem GlobularTower.targetTheory_on_image
    {signature : FiniteSignature} (tower : GlobularTower signature)
    (dimension : ℕ) (theory : Theory signature)
    (satisfies : (tower.algebra (dimension + 1)).SatisfiesTheory theory) :
    (tower.target dimension).TargetSatisfiesTheoryOnImage theory :=
  (tower.target dimension).satisfiesTheory_on_image theory satisfies

/-- A componentwise-surjective source boundary descends the whole selected
theory from rank `d+1` to rank `d`. -/
theorem GlobularTower.sourceTheory_descends_of_surjective
    {signature : FiniteSignature} (tower : GlobularTower signature)
    (dimension : ℕ) (theory : Theory signature)
    (surjective : (tower.source dimension).ComponentwiseSurjective)
    (satisfies : (tower.algebra (dimension + 1)).SatisfiesTheory theory) :
    (tower.algebra dimension).SatisfiesTheory theory :=
  (tower.source dimension).satisfactionTheory_descends_of_surjective
    surjective theory satisfies

/-- A componentwise-surjective target boundary descends the whole selected
theory from rank `d+1` to rank `d`. -/
theorem GlobularTower.targetTheory_descends_of_surjective
    {signature : FiniteSignature} (tower : GlobularTower signature)
    (dimension : ℕ) (theory : Theory signature)
    (surjective : (tower.target dimension).ComponentwiseSurjective)
    (satisfies : (tower.algebra (dimension + 1)).SatisfiesTheory theory) :
    (tower.algebra dimension).SatisfiesTheory theory :=
  (tower.target dimension).satisfactionTheory_descends_of_surjective
    surjective theory satisfies

/-! ## Exact magma specialization and negative controls -/

/-- The one-sorted, one-binary-operation signature is literally the magma
specialization of the generic kernel. -/
abbrev magmaSignature : FiniteSignature where
  sortCount := 1
  operationCount := 1
  arity := fun _ => 2
  inputSort := fun _ _ => 0
  outputSort := fun _ => 0

@[simp] theorem magmaSignature_arity (symbol : magmaSignature.Operation) :
    magmaSignature.arity symbol = 2 := rfl

/-- Package an ordinary binary operation as an algebra over the exact magma
signature. -/
abbrev magmaAlgebra (carrier : Type) (multiply : carrier → carrier → carrier) :
    TotalAlgebra magmaSignature where
  Carrier := fun _ => carrier
  operation := fun _ arguments => multiply (arguments 0) (arguments 1)

/-- The natural-number additive magma used by the boundary negative control. -/
abbrev natAddMagma : TotalAlgebra magmaSignature := magmaAlgebra ℕ (· + ·)

/-- One variable of the magma sort for the partial-definedness control. -/
abbrev unaryMagmaContext : Context magmaSignature where
  size := 1
  sort := fun _ => 0

/-- A syntactically reflexive operation law whose two sides are nevertheless
undefined in the control algebra below. -/
abbrev undefinedSelfLaw : Law magmaSignature where
  context := unaryMagmaContext
  sort := 0
  left := .op 0 (fun _ => .var 0)
  right := .op 0 (fun _ => .var 0)

/-- A partial magma in which the sole binary operation is nowhere defined. -/
abbrev everywhereUndefinedNatMagma : PartialAlgebra magmaSignature where
  Carrier := fun _ => ℕ
  Defined := fun _ _ => False
  operation := fun _ _ impossible => impossible.elim

/-- Undefined on both sides is not evidence for strong satisfaction, even
when the two raw terms are identical. -/
theorem undefinedBoth_not_strongSatisfaction :
    ¬ everywhereUndefinedNatMagma.StronglySatisfies undefinedSelfLaw := by
  intro satisfies
  obtain ⟨_value, leftEvaluation, _rightEvaluation⟩ :=
    satisfies.2 (fun _ => 0) trivial
  cases leftEvaluation with
  | op _symbol _arguments _values _evaluates defined => exact defined.elim

/-- Successor does not preserve the additive magma operation, so it cannot be
installed as a boundary homomorphism. -/
theorem successor_not_addMagma_hom :
    ¬ ∃ hom : TotalHom natAddMagma natAddMagma,
      ∀ value : ℕ, hom.toFun 0 value = value + 1 := by
  rintro ⟨hom, map_spec⟩
  have preserves := hom.map_operation (0 : magmaSignature.Operation)
    (fun _ => 0)
  have zero_map : hom.toFun 0 0 = 1 := by simpa using map_spec 0
  have one_map : hom.toFun 0 1 = 2 := by simpa using map_spec 1
  simp only [natAddMagma, magmaAlgebra] at preserves
  rw [zero_map] at preserves
  norm_num at preserves

/-! ### Sharp transport-hypothesis controls -/

/-- One sort and no operations isolates the carrier-map hypotheses from all
operation-preservation issues. -/
abbrev emptyOneSortedSignature : FiniteSignature where
  sortCount := 1
  operationCount := 0
  arity := Fin.elim0
  inputSort := fun symbol => Fin.elim0 symbol
  outputSort := Fin.elim0

abbrev emptyOneSortedAlgebra (carrier : Type) :
    TotalAlgebra emptyOneSortedSignature where
  Carrier := fun _ => carrier
  operation := fun symbol => Fin.elim0 symbol

abbrev twoVariableContext : Context emptyOneSortedSignature where
  size := 2
  sort := fun _ => 0

/-- The identity `x = y`, used only for the sharp finite controls. -/
abbrev variableEqualityLaw : Law emptyOneSortedSignature where
  context := twoVariableContext
  sort := 0
  left := .var 0
  right := .var 1

abbrev unitEmptyAlgebra := emptyOneSortedAlgebra Unit
abbrev boolEmptyAlgebra := emptyOneSortedAlgebra Bool

/-- The non-surjective inclusion of the singleton value `false`. -/
def unitToBoolFalse : TotalHom unitEmptyAlgebra boolEmptyAlgebra where
  toFun := fun _ _ => false
  map_operation := fun symbol => Fin.elim0 symbol

/-- The collapse from two Boolean values to the singleton. -/
def boolToUnit : TotalHom boolEmptyAlgebra unitEmptyAlgebra where
  toFun := fun _ _ => ()
  map_operation := fun symbol => Fin.elim0 symbol

/-- The singleton source satisfies `x = y`. -/
theorem unit_satisfies_variableEquality :
    unitEmptyAlgebra.Satisfies variableEqualityLaw := by
  intro valuation
  cases valuation 0
  cases valuation 1
  rfl

/-- The Boolean target refutes `x = y` at the displayed valuation. -/
theorem bool_refutes_variableEquality :
    ¬ boolEmptyAlgebra.Satisfies variableEqualityLaw := by
  intro satisfies
  let separating : Valuation boolEmptyAlgebra twoVariableContext :=
    fun index => if index = 1 then true else false
  have contradiction := satisfies separating
  norm_num [variableEqualityLaw, separating, Term.evaluate] at contradiction
  cases contradiction

/-- The singleton inclusion is not surjective; `true` is outside its image. -/
theorem unitToBoolFalse_not_surjective :
    ¬ unitToBoolFalse.ComponentwiseSurjective := by
  intro surjective
  obtain ⟨value, equality⟩ := surjective 0 true
  cases value
  simp [unitToBoolFalse] at equality

/-- Sharp T1 control: an arbitrary hom transports the law on its image, but
without surjectivity it need not transport it to the whole target. -/
theorem nonSurjective_transport_counterexample :
    unitEmptyAlgebra.Satisfies variableEqualityLaw ∧
      unitToBoolFalse.TargetSatisfiesOnImage variableEqualityLaw ∧
      ¬ boolEmptyAlgebra.Satisfies variableEqualityLaw ∧
      ¬ unitToBoolFalse.ComponentwiseSurjective := by
  refine ⟨unit_satisfies_variableEquality,
    unitToBoolFalse.satisfies_on_image variableEqualityLaw
      unit_satisfies_variableEquality,
    bool_refutes_variableEquality, unitToBoolFalse_not_surjective⟩

/-- The Boolean collapse is not injective. -/
theorem boolToUnit_not_injective : ¬ boolToUnit.ComponentwiseInjective := by
  intro injective
  have equality : (false : Bool) = true :=
    injective 0 (by simp [boolToUnit])
  simp at equality

/-- Sharp T1 control: satisfaction in a collapsed target does not reflect to
the source when the carrier map is noninjective. -/
theorem nonInjective_reflection_counterexample :
    unitEmptyAlgebra.Satisfies variableEqualityLaw ∧
      ¬ boolEmptyAlgebra.Satisfies variableEqualityLaw ∧
      ¬ boolToUnit.ComponentwiseInjective :=
  ⟨unit_satisfies_variableEquality, bool_refutes_variableEquality,
    boolToUnit_not_injective⟩

/-! The named declarations below are printed by the Work-124 gate. -/

#print axioms TotalHom.evaluate_map
#print axioms TotalHom.satisfies_on_image
#print axioms TotalHom.satisfaction_descends_of_surjective
#print axioms TotalHom.satisfaction_reflects_of_injective
#print axioms TotalHom.Iso.satisfaction_iff
#print axioms TotalHom.satisfactionTheory_descends_of_surjective
#print axioms TotalHom.satisfactionTheory_reflects_of_injective
#print axioms TotalHom.Iso.satisfactionTheory_iff
#print axioms Interpretation.EvaluatorSquare.evaluate_translate
#print axioms Interpretation.EvaluatorSquare.satisfaction_of_surjective
#print axioms Interpretation.EvaluatorSquare.satisfaction_reflects_of_injective
#print axioms Interpretation.EvaluatorSquare.satisfaction_iff_of_bijective
#print axioms GlobularTower.sourceTheory_descends_of_surjective
#print axioms GlobularTower.targetTheory_descends_of_surjective
#print axioms PartialAlgebra.stronglySatisfies_iff_allGuard
#print axioms undefinedBoth_not_strongSatisfaction
#print axioms successor_not_addMagma_hom
#print axioms nonSurjective_transport_counterexample
#print axioms nonInjective_reflection_counterexample

end EnvLean.DimensionalEquational
