import EnvLean.ComponentModuliComparison

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 115: component-choice coherence and bounded path-class thinness

The first part of this file compares Work-113 Morse component quotients for
different supplied tree--cotree choice families.  Every comparison factors
through the common `im(Phi)` classifier.  The resulting identity, inverse,
and composition equations are equalities of equivalences of sets; they are
not functors, natural transformations, or higher cells.

The second part gives a small proof-relevant presentation of paths and
two-dimensional rewrites in a finite reversible graph.  Its only primitive
two-cells are category laws, declared inverse bigons, and declared face
fillers.  A supplied bounded tree-path/Tietze certificate eliminates every
edge to a canonical path.  Lean derives a quantitative normalization theorem
and thinness of the resulting path-class set.

Parallel two-cell derivations may still form a primitive two-shell boundary.
No three-cell type, shell filler, global coherence theorem, or finite
derivation type is constructed here.
-/

namespace EnvLean.ContextualCoherence

open EnvLean.ArithmeticMacroball
open EnvLean.ComponentModuliComparison
open EnvLean.MorseLocalizedClassification

universe u v w

/-! ## Choice-family coherence at `pi0` -/

/-- Change the replayed tree--cotree choice family at object-component level
by passing through the common semantic `Phi` image. -/
noncomputable def choiceFamilyComponentEquiv
    (LeftChoice : SemanticSphere → Type)
    (leftChoiceExists : ∀ sphere, Nonempty (LeftChoice sphere))
    (RightChoice : SemanticSphere → Type)
    (rightChoiceExists : ∀ sphere, Nonempty (RightChoice sphere)) :
    MorseComponent
        (semanticSphereWork86Family LeftChoice leftChoiceExists) ≃
      MorseComponent
        (semanticSphereWork86Family RightChoice rightChoiceExists) :=
  (semanticSphereComponentEquivPhiImage
      LeftChoice leftChoiceExists).trans
    (semanticSphereComponentEquivPhiImage
      RightChoice rightChoiceExists).symm

/-- Choice-family change preserves the common `im(Phi)` coordinate. -/
@[simp] theorem choiceFamilyComponentEquiv_toPhi
    (LeftChoice : SemanticSphere → Type)
    (leftChoiceExists : ∀ sphere, Nonempty (LeftChoice sphere))
    (RightChoice : SemanticSphere → Type)
    (rightChoiceExists : ∀ sphere, Nonempty (RightChoice sphere))
    (component : MorseComponent
      (semanticSphereWork86Family LeftChoice leftChoiceExists)) :
    semanticSphereComponentEquivPhiImage RightChoice rightChoiceExists
        (choiceFamilyComponentEquiv
          LeftChoice leftChoiceExists RightChoice rightChoiceExists component) =
      semanticSphereComponentEquivPhiImage
        LeftChoice leftChoiceExists component := by
  simp [choiceFamilyComponentEquiv]

/-- The `im(Phi)` condition uniquely characterizes choice-family change. -/
theorem choiceFamilyComponentEquiv_unique
    (LeftChoice : SemanticSphere → Type)
    (leftChoiceExists : ∀ sphere, Nonempty (LeftChoice sphere))
    (RightChoice : SemanticSphere → Type)
    (rightChoiceExists : ∀ sphere, Nonempty (RightChoice sphere))
    (candidate :
      MorseComponent
          (semanticSphereWork86Family LeftChoice leftChoiceExists) ≃
        MorseComponent
          (semanticSphereWork86Family RightChoice rightChoiceExists))
    (candidateToPhi : ∀ component,
      semanticSphereComponentEquivPhiImage RightChoice rightChoiceExists
          (candidate component) =
        semanticSphereComponentEquivPhiImage
          LeftChoice leftChoiceExists component) :
    candidate = choiceFamilyComponentEquiv
      LeftChoice leftChoiceExists RightChoice rightChoiceExists := by
  apply Equiv.ext
  intro component
  apply (semanticSphereComponentEquivPhiImage
    RightChoice rightChoiceExists).injective
  rw [candidateToPhi component, choiceFamilyComponentEquiv_toPhi]

/-- Identity coherence for changing to the same choice family. -/
@[simp] theorem choiceFamilyComponentEquiv_self_apply
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (component : MorseComponent
      (semanticSphereWork86Family Choice choiceExists)) :
    choiceFamilyComponentEquiv
        Choice choiceExists Choice choiceExists component = component := by
  apply (semanticSphereComponentEquivPhiImage Choice choiceExists).injective
  simp

theorem choiceFamilyComponentEquiv_self
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    choiceFamilyComponentEquiv Choice choiceExists Choice choiceExists =
      Equiv.refl
        (MorseComponent
          (semanticSphereWork86Family Choice choiceExists)) := by
  apply Equiv.ext
  intro component
  exact choiceFamilyComponentEquiv_self_apply
    Choice choiceExists component

/-- Inverse coherence at component-set level. -/
theorem choiceFamilyComponentEquiv_symm
    (LeftChoice : SemanticSphere → Type)
    (leftChoiceExists : ∀ sphere, Nonempty (LeftChoice sphere))
    (RightChoice : SemanticSphere → Type)
    (rightChoiceExists : ∀ sphere, Nonempty (RightChoice sphere)) :
    (choiceFamilyComponentEquiv
      LeftChoice leftChoiceExists RightChoice rightChoiceExists).symm =
        choiceFamilyComponentEquiv
          RightChoice rightChoiceExists LeftChoice leftChoiceExists := by
  apply Equiv.ext
  intro component
  apply (semanticSphereComponentEquivPhiImage
    LeftChoice leftChoiceExists).injective
  simp [choiceFamilyComponentEquiv]

/-- Composition coherence for three supplied choice families. -/
theorem choiceFamilyComponentEquiv_trans
    (FirstChoice : SemanticSphere → Type)
    (firstChoiceExists : ∀ sphere, Nonempty (FirstChoice sphere))
    (SecondChoice : SemanticSphere → Type)
    (secondChoiceExists : ∀ sphere, Nonempty (SecondChoice sphere))
    (ThirdChoice : SemanticSphere → Type)
    (thirdChoiceExists : ∀ sphere, Nonempty (ThirdChoice sphere)) :
    (choiceFamilyComponentEquiv
      FirstChoice firstChoiceExists SecondChoice secondChoiceExists).trans
        (choiceFamilyComponentEquiv
          SecondChoice secondChoiceExists ThirdChoice thirdChoiceExists) =
      choiceFamilyComponentEquiv
        FirstChoice firstChoiceExists ThirdChoice thirdChoiceExists := by
  apply Equiv.ext
  intro component
  apply (semanticSphereComponentEquivPhiImage
    ThirdChoice thirdChoiceExists).injective
  simp [choiceFamilyComponentEquiv]

/-- Choice-family change carries the component of every semantic original to
the component of that same semantic original. -/
@[simp] theorem choiceFamilyComponentEquiv_original
    (LeftChoice : SemanticSphere → Type)
    (leftChoiceExists : ∀ sphere, Nonempty (LeftChoice sphere))
    (RightChoice : SemanticSphere → Type)
    (rightChoiceExists : ∀ sphere, Nonempty (RightChoice sphere))
    (sphere : SemanticSphere) :
    choiceFamilyComponentEquiv
        LeftChoice leftChoiceExists RightChoice rightChoiceExists
        (componentClass
          (semanticSphereWork86Family LeftChoice leftChoiceExists)
          (.original sphere)) =
      componentClass
        (semanticSphereWork86Family RightChoice rightChoiceExists)
        (.original sphere) := by
  apply (semanticSphereComponentEquivPhiImage
    RightChoice rightChoiceExists).injective
  rw [choiceFamilyComponentEquiv_toPhi]
  apply Subtype.ext
  rfl

/-- Work-114 literal comparison is independent of the supplied Morse choice
family after transporting component sets along choice-family change. -/
@[simp] theorem literalToMorseComponent_changeChoice
    {Literal : Type u}
    (presentation : LiteralSemanticPresentation Literal)
    (LeftChoice : SemanticSphere → Type)
    (leftChoiceExists : ∀ sphere, Nonempty (LeftChoice sphere))
    (RightChoice : SemanticSphere → Type)
    (rightChoiceExists : ∀ sphere, Nonempty (RightChoice sphere))
    (component : LiteralPresentationComponent presentation) :
    choiceFamilyComponentEquiv
        LeftChoice leftChoiceExists RightChoice rightChoiceExists
        (literalToMorseComponent
          presentation LeftChoice leftChoiceExists component) =
      literalToMorseComponent
        presentation RightChoice rightChoiceExists component := by
  apply (semanticSphereComponentEquivPhiImage
    RightChoice rightChoiceExists).injective
  simp

theorem literalToMorseComponent_changeChoice_commutes
    {Literal : Type u}
    (presentation : LiteralSemanticPresentation Literal)
    (LeftChoice : SemanticSphere → Type)
    (leftChoiceExists : ∀ sphere, Nonempty (LeftChoice sphere))
    (RightChoice : SemanticSphere → Type)
    (rightChoiceExists : ∀ sphere, Nonempty (RightChoice sphere)) :
    choiceFamilyComponentEquiv
        LeftChoice leftChoiceExists RightChoice rightChoiceExists ∘
      literalToMorseComponent
        presentation LeftChoice leftChoiceExists =
      literalToMorseComponent
        presentation RightChoice rightChoiceExists := by
  funext component
  exact literalToMorseComponent_changeChoice
    presentation LeftChoice leftChoiceExists
      RightChoice rightChoiceExists component

/-! ## Finite reversible graphs with declared face fillers -/

/-- Finiteness is carried as data.  Reverse edges are literal involutions;
their two path bigons become primitive two-cells below. -/
structure FiniteReversibleGraph where
  Vertex : Type u
  vertexFintype : Fintype Vertex
  Edge : Vertex → Vertex → Type v
  edgeFintype : ∀ source target, Fintype (Edge source target)
  reverse : ∀ {source target}, Edge source target → Edge target source
  reverse_reverse : ∀ {source target} (edge : Edge source target),
    reverse (reverse edge) = edge

/-- Free typed path syntax.  Association and units are retained syntactically
and related only by declared two-cells below. -/
inductive FilledPath (graph : FiniteReversibleGraph.{u, v}) :
    graph.Vertex → graph.Vertex → Type (max u v) where
  | nil (vertex : graph.Vertex) : FilledPath graph vertex vertex
  | single {source target : graph.Vertex} (edge : graph.Edge source target) :
      FilledPath graph source target
  | append {source middle target : graph.Vertex}
      (left : FilledPath graph source middle)
      (right : FilledPath graph middle target) :
      FilledPath graph source target

def FilledPath.nodeCount
    {graph : FiniteReversibleGraph.{u, v}}
    {source target : graph.Vertex} :
    FilledPath graph source target → Nat
  | .nil _ => 1
  | .single _ => 1
  | .append left right => left.nodeCount + right.nodeCount + 1

/-- A finite inventory of primitive face fillers with parallel typed
boundaries. -/
structure FiniteFacePresentation
    (graph : FiniteReversibleGraph.{u, v}) where
  Face : graph.Vertex → graph.Vertex → Type w
  faceFintype : ∀ source target, Fintype (Face source target)
  leftBoundary : ∀ {source target},
    Face source target → FilledPath graph source target
  rightBoundary : ∀ {source target},
    Face source target → FilledPath graph source target

/-- Proof-relevant two-cell derivations generated only by equivalence laws,
path congruence, category laws, inverse bigons, and declared face fillers. -/
inductive PathDerivation
    {graph : FiniteReversibleGraph.{u, v}}
    (presentation : FiniteFacePresentation.{u, v, w} graph) :
    {source target : graph.Vertex} →
      FilledPath graph source target → FilledPath graph source target →
        Type (max u v w) where
  | refl {source target} (path : FilledPath graph source target) :
      PathDerivation presentation path path
  | reverse {source target}
      {left right : FilledPath graph source target}
      (derivation : PathDerivation presentation left right) :
      PathDerivation presentation right left
  | vertical {source target}
      {first second third : FilledPath graph source target}
      (upper : PathDerivation presentation first second)
      (lower : PathDerivation presentation second third) :
      PathDerivation presentation first third
  | horizontal {source middle target}
      {leftSource leftTarget : FilledPath graph source middle}
      {rightSource rightTarget : FilledPath graph middle target}
      (left : PathDerivation presentation leftSource leftTarget)
      (right : PathDerivation presentation rightSource rightTarget) :
      PathDerivation presentation
        (.append leftSource rightSource) (.append leftTarget rightTarget)
  | nilLeft {source target} (path : FilledPath graph source target) :
      PathDerivation presentation (.append (.nil source) path) path
  | nilRight {source target} (path : FilledPath graph source target) :
      PathDerivation presentation (.append path (.nil target)) path
  | associator {first second third fourth}
      (left : FilledPath graph first second)
      (middle : FilledPath graph second third)
      (right : FilledPath graph third fourth) :
      PathDerivation presentation
        (.append (.append left middle) right)
        (.append left (.append middle right))
  | inverseBigon {source target} (edge : graph.Edge source target) :
      PathDerivation presentation
        (.append (.single edge) (.single (graph.reverse edge)))
        (.nil source)
  | inverseBigonReverse {source target} (edge : graph.Edge source target) :
      PathDerivation presentation
        (.append (.single (graph.reverse edge)) (.single edge))
        (.nil target)
  | face {source target} (face : presentation.Face source target) :
      PathDerivation presentation
        (presentation.leftBoundary face) (presentation.rightBoundary face)

/-- Number of primitive/congruence/vertical nodes in a supplied derivation. -/
def PathDerivation.cost
    {graph : FiniteReversibleGraph.{u, v}}
    {presentation : FiniteFacePresentation.{u, v, w} graph}
    {source target : graph.Vertex}
    {left right : FilledPath graph source target} :
    PathDerivation presentation left right → Nat
  | .refl _ => 0
  | .reverse derivation => derivation.cost
  | .vertical upper lower => upper.cost + lower.cost + 1
  | .horizontal leftDerivation rightDerivation =>
      leftDerivation.cost + rightDerivation.cost + 1
  | .nilLeft _ => 1
  | .nilRight _ => 1
  | .associator _ _ _ => 1
  | .inverseBigon _ => 1
  | .inverseBigonReverse _ => 1
  | .face _ => 1

/-! ## Supplied bounded tree-path/Tietze elimination -/

/-- The replay boundary for an externally constructed tree--cotree/Tietze
elimination.  `treePath` is the canonical path output by that construction.
Every local witness is an actual `PathDerivation`, so it can use only the
declared inverse bigons and face fillers above.  Finiteness alone does not
manufacture this certificate. -/
structure BoundedTietzeEliminationCertificate
    {graph : FiniteReversibleGraph.{u, v}}
    (presentation : FiniteFacePresentation.{u, v, w} graph) where
  treePath : ∀ source target, FilledPath graph source target
  eliminateNil : ∀ vertex,
    PathDerivation presentation (.nil vertex) (treePath vertex vertex)
  eliminateEdge : ∀ {source target} (edge : graph.Edge source target),
    PathDerivation presentation (.single edge) (treePath source target)
  composeTree : ∀ source middle target,
    PathDerivation presentation
      (.append (treePath source middle) (treePath middle target))
      (treePath source target)
  localBound : Nat
  eliminateNil_cost : ∀ vertex,
    (eliminateNil vertex).cost ≤ localBound
  eliminateEdge_cost : ∀ {source target} (edge : graph.Edge source target),
    (eliminateEdge edge).cost ≤ localBound
  composeTree_cost : ∀ source middle target,
    (composeTree source middle target).cost ≤ localBound

/-- Normalize an arbitrary path by local Tietze elimination and composition
of its canonical tree pieces. -/
def BoundedTietzeEliminationCertificate.normalize
    {graph : FiniteReversibleGraph.{u, v}}
    {presentation : FiniteFacePresentation.{u, v, w} graph}
    (certificate : BoundedTietzeEliminationCertificate presentation)
    {source target : graph.Vertex}
    (path : FilledPath graph source target) :
    PathDerivation presentation path (certificate.treePath source target) :=
  match path with
  | .nil vertex => certificate.eliminateNil vertex
  | .single edge => certificate.eliminateEdge edge
  | .append left right =>
      .vertical
        (.horizontal (certificate.normalize left) (certificate.normalize right))
        (certificate.composeTree _ _ _)

/-- The supplied local bound yields a uniform linear bound for normalization
of every path syntax tree. -/
theorem BoundedTietzeEliminationCertificate.normalize_cost_le
    {graph : FiniteReversibleGraph.{u, v}}
    {presentation : FiniteFacePresentation.{u, v, w} graph}
    (certificate : BoundedTietzeEliminationCertificate presentation)
    {source target : graph.Vertex}
    (path : FilledPath graph source target) :
    (certificate.normalize path).cost ≤
      (certificate.localBound + 2) * path.nodeCount := by
  induction path with
  | nil vertex =>
      have boundWitness := certificate.eliminateNil_cost vertex
      simp [BoundedTietzeEliminationCertificate.normalize,
        FilledPath.nodeCount] at *
      omega
  | single edge =>
      have boundWitness := certificate.eliminateEdge_cost edge
      simp [BoundedTietzeEliminationCertificate.normalize,
        FilledPath.nodeCount] at *
      omega
  | @append pathSource pathMiddle pathTarget left right
      leftHypothesis rightHypothesis =>
      have boundWitness := certificate.composeTree_cost
        pathSource pathMiddle pathTarget
      simp only [BoundedTietzeEliminationCertificate.normalize,
        PathDerivation.cost, FilledPath.nodeCount]
      simp only [Nat.mul_add, Nat.mul_one]
      omega

/-- A bounded comparison derivation between any two parallel paths. -/
def BoundedTietzeEliminationCertificate.compare
    {graph : FiniteReversibleGraph.{u, v}}
    {presentation : FiniteFacePresentation.{u, v, w} graph}
    (certificate : BoundedTietzeEliminationCertificate presentation)
    {source target : graph.Vertex}
    (left right : FilledPath graph source target) :
    PathDerivation presentation left right :=
  .vertical (certificate.normalize left) (.reverse (certificate.normalize right))

theorem BoundedTietzeEliminationCertificate.compare_cost_le
    {graph : FiniteReversibleGraph.{u, v}}
    {presentation : FiniteFacePresentation.{u, v, w} graph}
    (certificate : BoundedTietzeEliminationCertificate presentation)
    {source target : graph.Vertex}
    (left right : FilledPath graph source target) :
    (certificate.compare left right).cost ≤
      (certificate.localBound + 2) *
        (left.nodeCount + right.nodeCount) + 1 := by
  have leftBound := certificate.normalize_cost_le left
  have rightBound := certificate.normalize_cost_le right
  simp only [BoundedTietzeEliminationCertificate.compare,
    PathDerivation.cost, Nat.mul_add]
  omega

/-! ## Path classes and derived thinness -/

def PathEquivalent
    {graph : FiniteReversibleGraph.{u, v}}
    (presentation : FiniteFacePresentation.{u, v, w} graph)
    {source target : graph.Vertex}
    (left right : FilledPath graph source target) : Prop :=
  Nonempty (PathDerivation presentation left right)

def filledPathSetoid
    {graph : FiniteReversibleGraph.{u, v}}
    (presentation : FiniteFacePresentation.{u, v, w} graph)
    (source target : graph.Vertex) :
    Setoid (FilledPath graph source target) where
  r := PathEquivalent presentation
  iseqv := by
    constructor
    · intro path
      exact ⟨.refl path⟩
    · intro left right equivalent
      rcases equivalent with ⟨derivation⟩
      exact ⟨.reverse derivation⟩
    · intro first second third firstSecond secondThird
      rcases firstSecond with ⟨upper⟩
      rcases secondThird with ⟨lower⟩
      exact ⟨.vertical upper lower⟩

abbrev FilledPathClass
    {graph : FiniteReversibleGraph.{u, v}}
    (presentation : FiniteFacePresentation.{u, v, w} graph)
    (source target : graph.Vertex) :=
  Quotient (filledPathSetoid presentation source target)

/-- Bounded Tietze elimination makes every parallel-path quotient a
subsingleton.  This is path-class thinness, not uniqueness of derivation
terms. -/
theorem filledPathClass_subsingleton
    {graph : FiniteReversibleGraph.{u, v}}
    {presentation : FiniteFacePresentation.{u, v, w} graph}
    (certificate : BoundedTietzeEliminationCertificate presentation)
    (source target : graph.Vertex) :
    Subsingleton (FilledPathClass presentation source target) := by
  constructor
  intro left right
  refine Quotient.inductionOn₂ left right ?_
  intro leftPath rightPath
  apply Quotient.sound
  exact ⟨certificate.compare leftPath rightPath⟩

theorem filledPathClass_thin
    {graph : FiniteReversibleGraph.{u, v}}
    {presentation : FiniteFacePresentation.{u, v, w} graph}
    (certificate : BoundedTietzeEliminationCertificate presentation)
    {source target : graph.Vertex}
    (left right : FilledPathClass presentation source target) :
    left = right :=
  (filledPathClass_subsingleton certificate source target).elim left right

/-! ## Primitive unfilled two-shell boundaries -/

inductive PrimitiveTwoShellKind where
  | square
  | pentagon
  | peiffer
  | wallet
  | carrier
deriving DecidableEq, Repr

/-- Two parallel proof-relevant two-cell derivations form the boundary of a
possible three-dimensional filler.  This record stores only that boundary.
There is deliberately no three-cell or filler field. -/
structure PrimitiveTwoShellBoundary
    {graph : FiniteReversibleGraph.{u, v}}
    {presentation : FiniteFacePresentation.{u, v, w} graph}
    {source target : graph.Vertex}
    (left right : FilledPath graph source target) where
  kind : PrimitiveTwoShellKind
  upper : PathDerivation presentation left right
  lower : PathDerivation presentation left right

def PrimitiveTwoShellBoundary.flip
    {graph : FiniteReversibleGraph.{u, v}}
    {presentation : FiniteFacePresentation.{u, v, w} graph}
    {source target : graph.Vertex}
    {left right : FilledPath graph source target}
    (shell : PrimitiveTwoShellBoundary
      (presentation := presentation) left right) :
    PrimitiveTwoShellBoundary (presentation := presentation) left right :=
  { kind := shell.kind
    upper := shell.lower
    lower := shell.upper }

end EnvLean.ContextualCoherence

#print axioms
  EnvLean.ContextualCoherence.choiceFamilyComponentEquiv_trans
#print axioms
  EnvLean.ContextualCoherence.literalToMorseComponent_changeChoice_commutes
#print axioms
  EnvLean.ContextualCoherence.BoundedTietzeEliminationCertificate.normalize_cost_le
#print axioms
  EnvLean.ContextualCoherence.filledPathClass_subsingleton
