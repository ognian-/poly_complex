import EnvLean.RegisteredReverseLocalization

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 122, phase 1: a literal bounded atlas and face-augmented localization

The first part of this file is only a finite combinatorial adapter for the
fixed Work-115 associahedral atlas.  Its vertices, directed arrows, and nine
closed face words are literal finite tables.  In particular, the Lean terms
below are not claimed to be semantic Z22 occurrences on arbitrary carriers.

The second part is independent of that bounded table.  Given any literal
presentation and any actually supplied typed family of parallel face cells
over its same-object symmetric completion, it adjoins those cells to the two
inverse-bigon constructors of Work 121.  Endpoint parallelism is used only to
show that the Work-119 functors respect supplied cells; it never constructs a
cell.
-/

namespace EnvLean.Z22InteractionAtlas

open CategoryTheory
open EnvLean.ArithmeticMacroball
open EnvLean.MorseLocalizedClassification
open EnvLean.ComponentModuliComparison
open EnvLean.ContextualCoherence
open EnvLean.ProofRelevantLocalizationFunctor
open EnvLean.ProofRelevantChoiceCoherence
open EnvLean.ChoiceFreeLocalization
open EnvLean.TypedTwoQuotient
open EnvLean.RegisteredReverseLocalization

universe u v w x

/-! ## The literal Work-115 finite atlas -/

/-- The fourteen table vertices.  No semantic carrier interpretation is
attached here. -/
abbrev Work115AtlasVertex := Fin 14

/-- The twenty-one undirected edge slots. -/
abbrev Work115AtlasUndirectedEdge := Fin 21

/-- Literal endpoint table, in the frozen Work-115 order. -/
def work115AtlasUndirectedEndpoints :
    Work115AtlasUndirectedEdge →
      Work115AtlasVertex × Work115AtlasVertex :=
  ![(0, 1), (0, 2), (0, 5), (1, 4), (1, 6), (2, 3), (2, 8),
    (3, 4), (3, 12), (4, 13), (5, 6), (5, 7), (6, 10), (7, 8),
    (7, 9), (8, 11), (9, 10), (9, 11), (10, 13), (11, 12),
    (12, 13)]

def work115AtlasUndirectedSource
    (edge : Work115AtlasUndirectedEdge) : Work115AtlasVertex :=
  (work115AtlasUndirectedEndpoints edge).1

def work115AtlasUndirectedTarget
    (edge : Work115AtlasUndirectedEdge) : Work115AtlasVertex :=
  (work115AtlasUndirectedEndpoints edge).2

/-- A Boolean orientation keeps the two directed tokens literally distinct.
`false` is the displayed orientation and `true` its reversal. -/
abbrev Work115AtlasDirectedArrow := Work115AtlasUndirectedEdge × Bool

def work115AtlasArrowSource :
    Work115AtlasDirectedArrow → Work115AtlasVertex
  | (edge, false) => work115AtlasUndirectedSource edge
  | (edge, true) => work115AtlasUndirectedTarget edge

def work115AtlasArrowTarget :
    Work115AtlasDirectedArrow → Work115AtlasVertex
  | (edge, false) => work115AtlasUndirectedTarget edge
  | (edge, true) => work115AtlasUndirectedSource edge

def work115AtlasArrowReverse
    (arrow : Work115AtlasDirectedArrow) : Work115AtlasDirectedArrow :=
  (arrow.1, !arrow.2)

@[simp] theorem work115AtlasArrowReverse_source
    (arrow : Work115AtlasDirectedArrow) :
    work115AtlasArrowSource (work115AtlasArrowReverse arrow) =
      work115AtlasArrowTarget arrow := by
  rcases arrow with ⟨edge, direction⟩
  cases direction <;> rfl

@[simp] theorem work115AtlasArrowReverse_target
    (arrow : Work115AtlasDirectedArrow) :
    work115AtlasArrowTarget (work115AtlasArrowReverse arrow) =
      work115AtlasArrowSource arrow := by
  rcases arrow with ⟨edge, direction⟩
  cases direction <;> rfl

@[simp] theorem work115AtlasArrowReverse_reverse
    (arrow : Work115AtlasDirectedArrow) :
    work115AtlasArrowReverse (work115AtlasArrowReverse arrow) = arrow := by
  rcases arrow with ⟨edge, direction⟩
  cases direction <;> rfl

/-- The endpoint-indexed edge fibre used by `FiniteReversibleGraph`. -/
abbrev Work115AtlasEdge
    (source target : Work115AtlasVertex) :=
  { arrow : Work115AtlasDirectedArrow //
    work115AtlasArrowSource arrow = source ∧
      work115AtlasArrowTarget arrow = target }

instance work115AtlasEdgeFintype
    (source target : Work115AtlasVertex) :
    Fintype (Work115AtlasEdge source target) :=
  inferInstance

def work115AtlasEdgeReverse
    {source target : Work115AtlasVertex}
    (edge : Work115AtlasEdge source target) :
    Work115AtlasEdge target source :=
  ⟨work115AtlasArrowReverse edge.1, by
    simpa using And.intro edge.2.2 edge.2.1⟩

@[simp] theorem work115AtlasEdgeReverse_reverse
    {source target : Work115AtlasVertex}
    (edge : Work115AtlasEdge source target) :
    work115AtlasEdgeReverse (work115AtlasEdgeReverse edge) = edge := by
  apply Subtype.ext
  exact work115AtlasArrowReverse_reverse edge.1

/-- The actual finite reversible graph carried by the literal table. -/
def work115AtlasGraph : FiniteReversibleGraph where
  Vertex := Work115AtlasVertex
  vertexFintype := inferInstance
  Edge := Work115AtlasEdge
  edgeFintype := fun _ _ => inferInstance
  reverse := work115AtlasEdgeReverse
  reverse_reverse := work115AtlasEdgeReverse_reverse

instance work115AtlasGraphEdgeFintype
    (source target : work115AtlasGraph.Vertex) :
    Fintype (work115AtlasGraph.Edge source target) :=
  work115AtlasGraph.edgeFintype source target

def work115AtlasForwardEdge (edge : Work115AtlasUndirectedEdge) :
    work115AtlasGraph.Edge
      (work115AtlasUndirectedSource edge)
      (work115AtlasUndirectedTarget edge) :=
  ⟨(edge, false), rfl, rfl⟩

def work115AtlasReverseEdge (edge : Work115AtlasUndirectedEdge) :
    work115AtlasGraph.Edge
      (work115AtlasUndirectedTarget edge)
      (work115AtlasUndirectedSource edge) :=
  ⟨(edge, true), rfl, rfl⟩

@[simp] theorem work115AtlasForwardEdge_reverse
    (edge : Work115AtlasUndirectedEdge) :
    work115AtlasGraph.reverse (work115AtlasForwardEdge edge) =
      work115AtlasReverseEdge edge := rfl

@[simp] theorem work115AtlasReverseEdge_reverse
    (edge : Work115AtlasUndirectedEdge) :
    work115AtlasGraph.reverse (work115AtlasReverseEdge edge) =
      work115AtlasForwardEdge edge := rfl

theorem work115Atlas_vertex_count :
    Fintype.card Work115AtlasVertex = 14 := by
  decide

theorem work115Atlas_undirected_edge_count :
    Fintype.card Work115AtlasUndirectedEdge = 21 := by
  decide

theorem work115Atlas_directed_arrow_count :
    Fintype.card Work115AtlasDirectedArrow = 42 := by
  decide

theorem work115Atlas_undirected_endpoints_injective :
    Function.Injective work115AtlasUndirectedEndpoints := by
  decide

theorem work115Atlas_has_no_loop_edge :
    ∀ edge, work115AtlasUndirectedSource edge ≠
      work115AtlasUndirectedTarget edge := by
  decide

/-- Endpoint indexing is an exact repackaging of the forty-two global arrow
tokens. -/
def work115AtlasDirectedArrowEquiv :
    Work115AtlasDirectedArrow ≃
      (Σ source : Work115AtlasVertex,
        Σ target : Work115AtlasVertex,
          Work115AtlasEdge source target) where
  toFun arrow :=
    ⟨work115AtlasArrowSource arrow,
      work115AtlasArrowTarget arrow, ⟨arrow, rfl, rfl⟩⟩
  invFun arrow := arrow.2.2.1
  left_inv _ := rfl
  right_inv arrow := by
    rcases arrow with ⟨source, target, ⟨arrow, sourceEquality,
      targetEquality⟩⟩
    subst source
    subst target
    rfl

/-- Counting the endpoint-indexed fibres recovers all forty-two directed
tokens; endpoint indexing neither loses nor invents arrows. -/
theorem work115Atlas_typed_directed_arrow_count :
    (∑ source : Work115AtlasVertex,
      ∑ target : Work115AtlasVertex,
        Fintype.card (Work115AtlasEdge source target)) = 42 := by
  have count := work115Atlas_directed_arrow_count
  rw [Fintype.card_congr work115AtlasDirectedArrowEquiv] at count
  simpa only [Fintype.card_sigma] using count

/-! ### Nine literal closed face words -/

/-- The nine vertex cycles, with the initial vertex repeated at the end to
make literal closure visible.  Their order is the frozen Work-115 order. -/
def work115AtlasFaceCycle : Fin 9 → List Work115AtlasVertex :=
  ![[0, 1, 4, 3, 2, 0],
    [0, 1, 6, 5, 0],
    [0, 2, 8, 7, 5, 0],
    [5, 6, 10, 9, 7, 5],
    [7, 8, 11, 9, 7],
    [9, 10, 13, 12, 11, 9],
    [2, 3, 12, 11, 8, 2],
    [3, 4, 13, 12, 3],
    [1, 4, 13, 10, 6, 1]]

def work115AtlasAdjacent (source target : Work115AtlasVertex) : Bool :=
  (List.ofFn work115AtlasUndirectedEndpoints).any fun endpoints =>
    (endpoints.1 == source && endpoints.2 == target) ||
      (endpoints.1 == target && endpoints.2 == source)

def work115AtlasWalkUsesEdges : List Work115AtlasVertex → Bool
  | [] => true
  | [_] => true
  | source :: target :: rest =>
      work115AtlasAdjacent source target &&
        work115AtlasWalkUsesEdges (target :: rest)

def work115AtlasFaceBoundaryLength (face : Fin 9) : Nat :=
  (work115AtlasFaceCycle face).length - 1

theorem work115Atlas_face_cycles_closed :
    ∀ face,
      (work115AtlasFaceCycle face).head? =
          (work115AtlasFaceCycle face).getLast? ∧
        work115AtlasWalkUsesEdges (work115AtlasFaceCycle face) = true := by
  decide

theorem work115Atlas_square_count :
    ((Finset.univ : Finset (Fin 9)).filter fun face =>
      work115AtlasFaceBoundaryLength face = 4).card = 3 := by
  decide

theorem work115Atlas_pentagon_count :
    ((Finset.univ : Finset (Fin 9)).filter fun face =>
      work115AtlasFaceBoundaryLength face = 5).card = 6 := by
  decide

theorem work115Atlas_all_faces_square_or_pentagon :
    ∀ face, work115AtlasFaceBoundaryLength face = 4 ∨
      work115AtlasFaceBoundaryLength face = 5 := by
  decide

private def work115AtlasFourEdgeLoop
    {a b c d : Work115AtlasVertex}
    (ab : work115AtlasGraph.Edge a b)
    (bc : work115AtlasGraph.Edge b c)
    (cd : work115AtlasGraph.Edge c d)
    (da : work115AtlasGraph.Edge d a) :
    FilledPath work115AtlasGraph a a :=
  .append (.single ab)
    (.append (.single bc)
      (.append (.single cd) (.single da)))

private def work115AtlasFiveEdgeLoop
    {a b c d e : Work115AtlasVertex}
    (ab : work115AtlasGraph.Edge a b)
    (bc : work115AtlasGraph.Edge b c)
    (cd : work115AtlasGraph.Edge c d)
    (de : work115AtlasGraph.Edge d e)
    (ea : work115AtlasGraph.Edge e a) :
    FilledPath work115AtlasGraph a a :=
  .append (.single ab)
    (.append (.single bc)
      (.append (.single cd)
        (.append (.single de) (.single ea))))

def work115AtlasFaceBase : Fin 9 → Work115AtlasVertex :=
  ![0, 0, 0, 5, 7, 9, 2, 3, 1]

/-- One separately supplied token for each of the nine table faces. -/
abbrev Work115AtlasFace
    (source target : Work115AtlasVertex) :=
  { face : Fin 9 //
    work115AtlasFaceBase face = source ∧
      work115AtlasFaceBase face = target }

instance work115AtlasFaceFintype
    (source target : Work115AtlasVertex) :
    Fintype (Work115AtlasFace source target) :=
  inferInstance

def work115AtlasFaceLoop : (face : Fin 9) →
    FilledPath work115AtlasGraph
      (work115AtlasFaceBase face) (work115AtlasFaceBase face)
  | ⟨0, _⟩ => work115AtlasFiveEdgeLoop
      (work115AtlasForwardEdge 0)
      (work115AtlasForwardEdge 3)
      (work115AtlasReverseEdge 7)
      (work115AtlasReverseEdge 5)
      (work115AtlasReverseEdge 1)
  | ⟨1, _⟩ => work115AtlasFourEdgeLoop
      (work115AtlasForwardEdge 0)
      (work115AtlasForwardEdge 4)
      (work115AtlasReverseEdge 10)
      (work115AtlasReverseEdge 2)
  | ⟨2, _⟩ => work115AtlasFiveEdgeLoop
      (work115AtlasForwardEdge 1)
      (work115AtlasForwardEdge 6)
      (work115AtlasReverseEdge 13)
      (work115AtlasReverseEdge 11)
      (work115AtlasReverseEdge 2)
  | ⟨3, _⟩ => work115AtlasFiveEdgeLoop
      (work115AtlasForwardEdge 10)
      (work115AtlasForwardEdge 12)
      (work115AtlasReverseEdge 16)
      (work115AtlasReverseEdge 14)
      (work115AtlasReverseEdge 11)
  | ⟨4, _⟩ => work115AtlasFourEdgeLoop
      (work115AtlasForwardEdge 13)
      (work115AtlasForwardEdge 15)
      (work115AtlasReverseEdge 17)
      (work115AtlasReverseEdge 14)
  | ⟨5, _⟩ => work115AtlasFiveEdgeLoop
      (work115AtlasForwardEdge 16)
      (work115AtlasForwardEdge 18)
      (work115AtlasReverseEdge 20)
      (work115AtlasReverseEdge 19)
      (work115AtlasReverseEdge 17)
  | ⟨6, _⟩ => work115AtlasFiveEdgeLoop
      (work115AtlasForwardEdge 5)
      (work115AtlasForwardEdge 8)
      (work115AtlasReverseEdge 19)
      (work115AtlasReverseEdge 15)
      (work115AtlasReverseEdge 6)
  | ⟨7, _⟩ => work115AtlasFourEdgeLoop
      (work115AtlasForwardEdge 7)
      (work115AtlasForwardEdge 9)
      (work115AtlasReverseEdge 20)
      (work115AtlasReverseEdge 8)
  | ⟨8, _⟩ => work115AtlasFiveEdgeLoop
      (work115AtlasForwardEdge 3)
      (work115AtlasForwardEdge 9)
      (work115AtlasReverseEdge 18)
      (work115AtlasReverseEdge 12)
      (work115AtlasReverseEdge 4)

def work115AtlasFaceLeftBoundary
    {source target : Work115AtlasVertex}
    (face : Work115AtlasFace source target) :
    FilledPath work115AtlasGraph source target := by
  rcases face with ⟨face, sourceEquality, targetEquality⟩
  rw [← sourceEquality, ← targetEquality]
  exact work115AtlasFaceLoop face

def work115AtlasFaceRightBoundary
    {source target : Work115AtlasVertex}
    (face : Work115AtlasFace source target) :
    FilledPath work115AtlasGraph source target := by
  rcases face with ⟨face, sourceEquality, targetEquality⟩
  rw [← sourceEquality, ← targetEquality]
  exact FilledPath.nil (graph := work115AtlasGraph)
    (work115AtlasFaceBase face)

/-- The actual Work-115 `FiniteFacePresentation` supplied by the literal
table.  A face token is data; equality of its loop endpoints is not used to
manufacture one. -/
def work115AtlasFacePresentation :
    FiniteFacePresentation work115AtlasGraph where
  Face := Work115AtlasFace
  faceFintype := work115AtlasFaceFintype
  leftBoundary := work115AtlasFaceLeftBoundary
  rightBoundary := work115AtlasFaceRightBoundary

instance work115AtlasPresentationFaceFintype
    (source target : work115AtlasGraph.Vertex) :
    Fintype (work115AtlasFacePresentation.Face source target) :=
  work115AtlasFacePresentation.faceFintype source target

/-- The nine global face indices are exactly the total space of the typed
face fibres. -/
def work115AtlasFaceIndexEquiv :
    Fin 9 ≃
      (Σ source : Work115AtlasVertex,
        Σ target : Work115AtlasVertex,
          Work115AtlasFace source target) where
  toFun face :=
    ⟨work115AtlasFaceBase face, work115AtlasFaceBase face,
      ⟨face, rfl, rfl⟩⟩
  invFun face := face.2.2.1
  left_inv _ := rfl
  right_inv face := by
    rcases face with ⟨source, target, ⟨face, sourceEquality,
      targetEquality⟩⟩
    subst source
    subst target
    rfl

/-- Filtering by any decidable property of the face index commutes with the
typed endpoint packaging. -/
def work115AtlasFilteredFaceEquiv
    (property : Fin 9 → Prop) [DecidablePred property] :
    { face : Fin 9 // property face } ≃
      (Σ source : Work115AtlasVertex,
        Σ target : Work115AtlasVertex,
          { face : Work115AtlasFace source target // property face.1 }) where
  toFun face :=
    ⟨work115AtlasFaceBase face.1, work115AtlasFaceBase face.1,
      ⟨⟨face.1, rfl, rfl⟩, face.2⟩⟩
  invFun face := ⟨face.2.2.1.1, face.2.2.2⟩
  left_inv _ := rfl
  right_inv face := by
    rcases face with ⟨source, target,
      ⟨⟨face, sourceEquality, targetEquality⟩, propertyProof⟩⟩
    subst source
    subst target
    rfl

theorem work115Atlas_face_count :
    (∑ source : Work115AtlasVertex,
      ∑ target : Work115AtlasVertex,
        Fintype.card (Work115AtlasFace source target)) = 9 := by
  have count : Fintype.card (Fin 9) = 9 := by decide
  rw [Fintype.card_congr work115AtlasFaceIndexEquiv] at count
  simpa only [Fintype.card_sigma] using count

theorem work115Atlas_presentation_square_count :
    (∑ source : Work115AtlasVertex,
      ∑ target : Work115AtlasVertex,
        Fintype.card { face : Work115AtlasFace source target //
          work115AtlasFaceBoundaryLength face.1 = 4 }) = 3 := by
  have count : Fintype.card { face : Fin 9 //
      work115AtlasFaceBoundaryLength face = 4 } = 3 := by
    decide
  rw [Fintype.card_congr (work115AtlasFilteredFaceEquiv fun face =>
    work115AtlasFaceBoundaryLength face = 4)] at count
  simpa only [Fintype.card_sigma] using count

theorem work115Atlas_presentation_pentagon_count :
    (∑ source : Work115AtlasVertex,
      ∑ target : Work115AtlasVertex,
        Fintype.card { face : Work115AtlasFace source target //
          work115AtlasFaceBoundaryLength face.1 = 5 }) = 6 := by
  have count : Fintype.card { face : Fin 9 //
      work115AtlasFaceBoundaryLength face = 5 } = 6 := by
    decide
  rw [Fintype.card_congr (work115AtlasFilteredFaceEquiv fun face =>
    work115AtlasFaceBoundaryLength face = 5)] at count
  simpa only [Fintype.card_sigma] using count

/-- Work 120 therefore forms an honest quotient of the bounded literal atlas.
No semantic Z22 interpretation is asserted. -/
abbrev Work115AtlasPathQuotient :=
  Work115PathQuotient work115AtlasFacePresentation

/-! ## Adjoining explicitly supplied faces to the symmetric localization -/

/-- A face presentation is already proof-relevant data: for each exact pair
of source and target objects it supplies a type of cells and two parallel
boundaries.  This abbreviation adds no cells from endpoint information. -/
abbrev ExplicitSymmetricFacePresentation
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal) :=
  TypedTwoPresentation
    (LiteralPathGroupoid (symmetricArrowPresentation presentation))

/-- Adjoin exactly the two Work-121 inverse-bigon constructors and the cells
actually present in `faces`. -/
def faceAugmentedSymmetricPresentation
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation) :
    TypedTwoPresentation
      (LiteralPathGroupoid (symmetricArrowPresentation presentation)) where
  Cell source target :=
    (symmetricInverseBigonPresentation presentation).Cell source target ⊕
      faces.Cell source target
  leftBoundary
    | .inl cell =>
        (symmetricInverseBigonPresentation presentation).leftBoundary cell
    | .inr cell => faces.leftBoundary cell
  rightBoundary
    | .inl cell =>
        (symmetricInverseBigonPresentation presentation).rightBoundary cell
    | .inr cell => faces.rightBoundary cell

/-- The actual category quotient by the inverse bigons and the supplied face
cells. -/
abbrev FaceAugmentedSymmetricQuotient
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation) :=
  TwoQuotient (faceAugmentedSymmetricPresentation presentation faces)

/-- Canonical functor into the face-augmented quotient. -/
def faceAugmentedSymmetricQuotientFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation) :
    LiteralPathGroupoid (symmetricArrowPresentation presentation) ⥤
      FaceAugmentedSymmetricQuotient presentation faces :=
  twoQuotientFunctor (faceAugmentedSymmetricPresentation presentation faces)

/-- Every supplied face cell, rather than merely its endpoints, is sound in
the augmented quotient. -/
theorem faceAugmentedSuppliedFace_sound
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    {source target :
      LiteralPathGroupoid (symmetricArrowPresentation presentation)}
    (face : faces.Cell source target) :
    (faceAugmentedSymmetricQuotientFunctor presentation faces).map
        (faces.leftBoundary face) =
      (faceAugmentedSymmetricQuotientFunctor presentation faces).map
        (faces.rightBoundary face) :=
  declaredCell_sound
    (presentation := faceAugmentedSymmetricPresentation presentation faces)
    (Sum.inr face)

/-- The generator-first inverse bigon remains a declared primitive cell after
adjoining faces. -/
theorem faceAugmentedSymmetricInverseBigon_sound
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    {source target : Literal}
    (generator : SymmetricLiteralGenerator presentation source target) :
    (faceAugmentedSymmetricQuotientFunctor presentation faces).map
        (positiveLiteralGenerator generator ≫
          positiveLiteralGenerator (registeredReverse generator)) =
      𝟙 _ := by
  have sound := declaredCell_sound
    (presentation := faceAugmentedSymmetricPresentation presentation faces)
    (Sum.inl (LiteralInverseBigonCell.inverseBigon generator))
  change
    (faceAugmentedSymmetricQuotientFunctor presentation faces).map
        (positiveLiteralGenerator generator ≫
          positiveLiteralGenerator (registeredReverse generator)) =
      (faceAugmentedSymmetricQuotientFunctor presentation faces).map
        (𝟙 _) at sound
  exact sound.trans
    ((faceAugmentedSymmetricQuotientFunctor presentation faces).map_id _)

/-- The reverse-first inverse bigon is separately retained. -/
theorem faceAugmentedSymmetricInverseBigonReverse_sound
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    {source target : Literal}
    (generator : SymmetricLiteralGenerator presentation source target) :
    (faceAugmentedSymmetricQuotientFunctor presentation faces).map
        (positiveLiteralGenerator (registeredReverse generator) ≫
          positiveLiteralGenerator generator) =
      𝟙 _ := by
  have sound := declaredCell_sound
    (presentation := faceAugmentedSymmetricPresentation presentation faces)
    (Sum.inl (LiteralInverseBigonCell.inverseBigonReverse generator))
  change
    (faceAugmentedSymmetricQuotientFunctor presentation faces).map
        (positiveLiteralGenerator (registeredReverse generator) ≫
          positiveLiteralGenerator generator) =
      (faceAugmentedSymmetricQuotientFunctor presentation faces).map
        (𝟙 _) at sound
  exact sound.trans
    ((faceAugmentedSymmetricQuotientFunctor presentation faces).map_id _)

/-- Registered reversal is consequently the formal inverse in the augmented
quotient as well. -/
theorem faceAugmented_mapped_registeredReverse_eq_formalInverse
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    {source target : Literal}
    (generator : SymmetricLiteralGenerator presentation source target) :
    (faceAugmentedSymmetricQuotientFunctor presentation faces).map
        (positiveLiteralGenerator (registeredReverse generator)) =
      Groupoid.inv
        ((faceAugmentedSymmetricQuotientFunctor presentation faces).map
          (positiveLiteralGenerator generator)) := by
  rw [Groupoid.inv_eq_inv]
  apply IsIso.eq_inv_of_hom_inv_id
  simpa only [← Functor.map_comp, Functor.map_id] using
    faceAugmentedSymmetricInverseBigon_sound
      presentation faces generator

/-! ### Descent of the Work-119 functor surface -/

theorem faceAugmentedLiteralCoefficientRespects
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    RespectsCells (faceAugmentedSymmetricPresentation presentation faces)
      (literalCoefficientFunctor
        (symmetricArrowPresentation presentation) Choice choiceExists) :=
  RespectsCells.of_map_parallel
    (faceAugmentedSymmetricPresentation presentation faces)
    (literalCoefficientFunctor
      (symmetricArrowPresentation presentation) Choice choiceExists)
    (literalCoefficientFunctor_map_parallel
      (symmetricArrowPresentation presentation) Choice choiceExists)

theorem faceAugmentedNormalCoordinateRespects
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    RespectsCells (faceAugmentedSymmetricPresentation presentation faces)
      (normalCoordinateFunctor
        (symmetricArrowPresentation presentation) Choice choiceExists) :=
  RespectsCells.of_map_parallel
    (faceAugmentedSymmetricPresentation presentation faces)
    (normalCoordinateFunctor
      (symmetricArrowPresentation presentation) Choice choiceExists)
    (normalCoordinateFunctor_map_parallel
      (symmetricArrowPresentation presentation) Choice choiceExists)

theorem faceAugmentedSelectedLocalizationRespects
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    RespectsCells (faceAugmentedSymmetricPresentation presentation faces)
      (literalToMorseFunctor
        (symmetricArrowPresentation presentation)
        Choice choiceExists selectedChoice) :=
  RespectsCells.of_map_parallel
    (faceAugmentedSymmetricPresentation presentation faces)
    (literalToMorseFunctor
      (symmetricArrowPresentation presentation)
      Choice choiceExists selectedChoice)
    (literalToMorseFunctor_map_parallel
      (symmetricArrowPresentation presentation)
      Choice choiceExists selectedChoice)

noncomputable def faceAugmentedLiteralCoefficientFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    FaceAugmentedSymmetricQuotient presentation faces ⥤
      Discrete (ImageCoefficient
        (SelectedSemanticMorseFamily Choice choiceExists)) :=
  descend (faceAugmentedSymmetricPresentation presentation faces)
    (literalCoefficientFunctor
      (symmetricArrowPresentation presentation) Choice choiceExists)
    (faceAugmentedLiteralCoefficientRespects
      presentation faces Choice choiceExists)

noncomputable def faceAugmentedNormalCoordinateFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    FaceAugmentedSymmetricQuotient presentation faces ⥤
      MorsePathGroupoid
        (SelectedSemanticMorseFamily Choice choiceExists) :=
  descend (faceAugmentedSymmetricPresentation presentation faces)
    (normalCoordinateFunctor
      (symmetricArrowPresentation presentation) Choice choiceExists)
    (faceAugmentedNormalCoordinateRespects
      presentation faces Choice choiceExists)

noncomputable def faceAugmentedSelectedLocalizationFunctor
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    FaceAugmentedSymmetricQuotient presentation faces ⥤
      MorsePathGroupoid
        (SelectedSemanticMorseFamily Choice choiceExists) :=
  descend (faceAugmentedSymmetricPresentation presentation faces)
    (literalToMorseFunctor
      (symmetricArrowPresentation presentation)
      Choice choiceExists selectedChoice)
    (faceAugmentedSelectedLocalizationRespects
      presentation faces Choice choiceExists selectedChoice)

theorem faceAugmentedLiteralCoefficientFunctor_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    faceAugmentedSymmetricQuotientFunctor presentation faces ⋙
        faceAugmentedLiteralCoefficientFunctor
          presentation faces Choice choiceExists =
      literalCoefficientFunctor
        (symmetricArrowPresentation presentation) Choice choiceExists :=
  descend_spec (faceAugmentedSymmetricPresentation presentation faces)
    (literalCoefficientFunctor
      (symmetricArrowPresentation presentation) Choice choiceExists)
    (faceAugmentedLiteralCoefficientRespects
      presentation faces Choice choiceExists)

theorem faceAugmentedNormalCoordinateFunctor_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    faceAugmentedSymmetricQuotientFunctor presentation faces ⋙
        faceAugmentedNormalCoordinateFunctor
          presentation faces Choice choiceExists =
      normalCoordinateFunctor
        (symmetricArrowPresentation presentation) Choice choiceExists :=
  descend_spec (faceAugmentedSymmetricPresentation presentation faces)
    (normalCoordinateFunctor
      (symmetricArrowPresentation presentation) Choice choiceExists)
    (faceAugmentedNormalCoordinateRespects
      presentation faces Choice choiceExists)

theorem faceAugmentedSelectedLocalizationFunctor_restrict
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    faceAugmentedSymmetricQuotientFunctor presentation faces ⋙
        faceAugmentedSelectedLocalizationFunctor
          presentation faces Choice choiceExists selectedChoice =
      literalToMorseFunctor
        (symmetricArrowPresentation presentation)
        Choice choiceExists selectedChoice :=
  descend_spec (faceAugmentedSymmetricPresentation presentation faces)
    (literalToMorseFunctor
      (symmetricArrowPresentation presentation)
      Choice choiceExists selectedChoice)
    (faceAugmentedSelectedLocalizationRespects
      presentation faces Choice choiceExists selectedChoice)

theorem faceAugmentedLiteralCoefficientFunctor_unique
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (candidate : FaceAugmentedSymmetricQuotient presentation faces ⥤
      Discrete (ImageCoefficient
        (SelectedSemanticMorseFamily Choice choiceExists)))
    (recovery :
      faceAugmentedSymmetricQuotientFunctor presentation faces ⋙ candidate =
        literalCoefficientFunctor
          (symmetricArrowPresentation presentation) Choice choiceExists) :
    candidate = faceAugmentedLiteralCoefficientFunctor
      presentation faces Choice choiceExists :=
  descend_unique (faceAugmentedSymmetricPresentation presentation faces)
    (literalCoefficientFunctor
      (symmetricArrowPresentation presentation) Choice choiceExists)
    (faceAugmentedLiteralCoefficientRespects
      presentation faces Choice choiceExists) candidate recovery

theorem faceAugmentedNormalCoordinateFunctor_unique
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (candidate : FaceAugmentedSymmetricQuotient presentation faces ⥤
      MorsePathGroupoid
        (SelectedSemanticMorseFamily Choice choiceExists))
    (recovery :
      faceAugmentedSymmetricQuotientFunctor presentation faces ⋙ candidate =
        normalCoordinateFunctor
          (symmetricArrowPresentation presentation) Choice choiceExists) :
    candidate = faceAugmentedNormalCoordinateFunctor
      presentation faces Choice choiceExists :=
  descend_unique (faceAugmentedSymmetricPresentation presentation faces)
    (normalCoordinateFunctor
      (symmetricArrowPresentation presentation) Choice choiceExists)
    (faceAugmentedNormalCoordinateRespects
      presentation faces Choice choiceExists) candidate recovery

theorem faceAugmentedSelectedLocalizationFunctor_unique
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (candidate : FaceAugmentedSymmetricQuotient presentation faces ⥤
      MorsePathGroupoid
        (SelectedSemanticMorseFamily Choice choiceExists))
    (recovery :
      faceAugmentedSymmetricQuotientFunctor presentation faces ⋙ candidate =
        literalToMorseFunctor
          (symmetricArrowPresentation presentation)
          Choice choiceExists selectedChoice) :
    candidate = faceAugmentedSelectedLocalizationFunctor
      presentation faces Choice choiceExists selectedChoice :=
  descend_unique (faceAugmentedSymmetricPresentation presentation faces)
    (literalToMorseFunctor
      (symmetricArrowPresentation presentation)
      Choice choiceExists selectedChoice)
    (faceAugmentedSelectedLocalizationRespects
      presentation faces Choice choiceExists selectedChoice) candidate recovery

/-- Work 119's coefficient factorization remains exact after adjoining the
supplied face cells. -/
theorem faceAugmentedNormalCoordinateFunctor_eq_factorization
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    faceAugmentedNormalCoordinateFunctor
        presentation faces Choice choiceExists =
      faceAugmentedLiteralCoefficientFunctor
          presentation faces Choice choiceExists ⋙
        normalObjectEmbedding Choice choiceExists := by
  symm
  apply faceAugmentedNormalCoordinateFunctor_unique
    presentation faces Choice choiceExists
  calc
    faceAugmentedSymmetricQuotientFunctor presentation faces ⋙
          (faceAugmentedLiteralCoefficientFunctor
              presentation faces Choice choiceExists ⋙
            normalObjectEmbedding Choice choiceExists) =
        (faceAugmentedSymmetricQuotientFunctor presentation faces ⋙
            faceAugmentedLiteralCoefficientFunctor
              presentation faces Choice choiceExists) ⋙
          normalObjectEmbedding Choice choiceExists := rfl
    _ = literalCoefficientFunctor
          (symmetricArrowPresentation presentation) Choice choiceExists ⋙
        normalObjectEmbedding Choice choiceExists :=
      congrArg (fun functor => functor ⋙
        normalObjectEmbedding Choice choiceExists)
        (faceAugmentedLiteralCoefficientFunctor_restrict
          presentation faces Choice choiceExists)
    _ = normalCoordinateFunctor
          (symmetricArrowPresentation presentation) Choice choiceExists :=
      (normalCoordinateFunctor_eq_factorization
        (symmetricArrowPresentation presentation)
        Choice choiceExists).symm

/-! ### Descended change-of-choice and normal isomorphisms -/

noncomputable def faceAugmentedChoiceChangeNatIso
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere) :
    faceAugmentedSelectedLocalizationFunctor
        presentation faces Choice choiceExists left ≅
      faceAugmentedSelectedLocalizationFunctor
        presentation faces Choice choiceExists right :=
  descendNatIso (faceAugmentedSymmetricPresentation presentation faces)
    (faceAugmentedSelectedLocalizationRespects
      presentation faces Choice choiceExists left)
    (faceAugmentedSelectedLocalizationRespects
      presentation faces Choice choiceExists right)
    (choiceChangeNatIso
      (symmetricArrowPresentation presentation)
      Choice choiceExists left right)

noncomputable def faceAugmentedNormalCoordinateNatIso
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    faceAugmentedSelectedLocalizationFunctor
        presentation faces Choice choiceExists selectedChoice ≅
      faceAugmentedNormalCoordinateFunctor
        presentation faces Choice choiceExists :=
  descendNatIso (faceAugmentedSymmetricPresentation presentation faces)
    (faceAugmentedSelectedLocalizationRespects
      presentation faces Choice choiceExists selectedChoice)
    (faceAugmentedNormalCoordinateRespects
      presentation faces Choice choiceExists)
    (normalCoordinateNatIso
      (symmetricArrowPresentation presentation)
      Choice choiceExists selectedChoice)

@[simp] theorem faceAugmentedChoiceChangeNatIso_hom_app
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid
      (symmetricArrowPresentation presentation)) :
    (faceAugmentedChoiceChangeNatIso
        presentation faces Choice choiceExists left right).hom.app
          ((faceAugmentedSymmetricQuotientFunctor
            presentation faces).obj object) =
      (choiceChangeNatIso
        (symmetricArrowPresentation presentation)
        Choice choiceExists left right).hom.app object := by
  simp [faceAugmentedChoiceChangeNatIso, descendNatIso,
    faceAugmentedSymmetricQuotientFunctor]
  aesop

set_option backward.isDefEq.respectTransparency.types false in
@[simp] theorem faceAugmentedChoiceChangeNatIso_inv_app
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid
      (symmetricArrowPresentation presentation)) :
    (faceAugmentedChoiceChangeNatIso
        presentation faces Choice choiceExists left right).inv.app
          ((faceAugmentedSymmetricQuotientFunctor
            presentation faces).obj object) =
      (choiceChangeNatIso
        (symmetricArrowPresentation presentation)
        Choice choiceExists left right).inv.app object := by
  rw [← cancel_mono
    ((faceAugmentedChoiceChangeNatIso
      presentation faces Choice choiceExists left right).hom.app
        ((faceAugmentedSymmetricQuotientFunctor
          presentation faces).obj object))]
  rw [Iso.inv_hom_id_app]
  rw [faceAugmentedChoiceChangeNatIso_hom_app]
  exact Iso.inv_hom_id_app
    (choiceChangeNatIso
      (symmetricArrowPresentation presentation)
      Choice choiceExists left right) object |>.symm

@[simp] theorem faceAugmentedNormalCoordinateNatIso_hom_app
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid
      (symmetricArrowPresentation presentation)) :
    (faceAugmentedNormalCoordinateNatIso
        presentation faces Choice choiceExists selectedChoice).hom.app
          ((faceAugmentedSymmetricQuotientFunctor
            presentation faces).obj object) =
      (normalCoordinateNatIso
        (symmetricArrowPresentation presentation)
        Choice choiceExists selectedChoice).hom.app object := by
  simp [faceAugmentedNormalCoordinateNatIso, descendNatIso,
    faceAugmentedSymmetricQuotientFunctor]
  aesop

set_option backward.isDefEq.respectTransparency.types false in
@[simp] theorem faceAugmentedNormalCoordinateNatIso_inv_app
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid
      (symmetricArrowPresentation presentation)) :
    (faceAugmentedNormalCoordinateNatIso
        presentation faces Choice choiceExists selectedChoice).inv.app
          ((faceAugmentedSymmetricQuotientFunctor
            presentation faces).obj object) =
      (normalCoordinateNatIso
        (symmetricArrowPresentation presentation)
        Choice choiceExists selectedChoice).inv.app object := by
  rw [← cancel_mono
    ((faceAugmentedNormalCoordinateNatIso
      presentation faces Choice choiceExists selectedChoice).hom.app
        ((faceAugmentedSymmetricQuotientFunctor
          presentation faces).obj object))]
  rw [Iso.inv_hom_id_app]
  rw [faceAugmentedNormalCoordinateNatIso_hom_app]
  exact Iso.inv_hom_id_app
    (normalCoordinateNatIso
      (symmetricArrowPresentation presentation)
      Choice choiceExists selectedChoice) object |>.symm

theorem faceAugmentedChoiceChangeNatIso_eq_normalCoordinate
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere) :
    faceAugmentedChoiceChangeNatIso
        presentation faces Choice choiceExists left right =
      faceAugmentedNormalCoordinateNatIso
          presentation faces Choice choiceExists left ≪≫
        (faceAugmentedNormalCoordinateNatIso
          presentation faces Choice choiceExists right).symm := by
  apply Iso.ext
  apply quotientNatTrans_ext
    (faceAugmentedSymmetricPresentation presentation faces)
  apply NatTrans.ext
  funext object
  change
    (faceAugmentedChoiceChangeNatIso
        presentation faces Choice choiceExists left right).hom.app
          ((faceAugmentedSymmetricQuotientFunctor
            presentation faces).obj object) =
      (faceAugmentedNormalCoordinateNatIso
          presentation faces Choice choiceExists left).hom.app
            ((faceAugmentedSymmetricQuotientFunctor
              presentation faces).obj object) ≫
        (faceAugmentedNormalCoordinateNatIso
          presentation faces Choice choiceExists right).inv.app
            ((faceAugmentedSymmetricQuotientFunctor
              presentation faces).obj object)
  rw [faceAugmentedChoiceChangeNatIso_hom_app,
    faceAugmentedNormalCoordinateNatIso_hom_app,
    faceAugmentedNormalCoordinateNatIso_inv_app]
  have equality := congrArg Iso.hom
    (choiceChangeNatIso_eq_normalCoordinate
      (symmetricArrowPresentation presentation)
      Choice choiceExists left right)
  exact congrArg (fun transformation => transformation.app object) equality

/-! ### Recovery along the original directed presentation -/

theorem faceAugmentedLiteralCoefficientFunctor_restrict_raw
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    symmetricForwardFunctor presentation ⋙
        (faceAugmentedSymmetricQuotientFunctor presentation faces ⋙
          faceAugmentedLiteralCoefficientFunctor
            presentation faces Choice choiceExists) =
      literalCoefficientFunctor presentation Choice choiceExists := by
  calc
    symmetricForwardFunctor presentation ⋙
        (faceAugmentedSymmetricQuotientFunctor presentation faces ⋙
          faceAugmentedLiteralCoefficientFunctor
            presentation faces Choice choiceExists) =
      symmetricForwardFunctor presentation ⋙
        literalCoefficientFunctor
          (symmetricArrowPresentation presentation) Choice choiceExists :=
      congrArg (fun functor => symmetricForwardFunctor presentation ⋙ functor)
        (faceAugmentedLiteralCoefficientFunctor_restrict
          presentation faces Choice choiceExists)
    _ = literalCoefficientFunctor presentation Choice choiceExists :=
      symmetricLiteralCoefficientFunctor_restrict
        presentation Choice choiceExists

theorem faceAugmentedNormalCoordinateFunctor_restrict_raw
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    symmetricForwardFunctor presentation ⋙
        (faceAugmentedSymmetricQuotientFunctor presentation faces ⋙
          faceAugmentedNormalCoordinateFunctor
            presentation faces Choice choiceExists) =
      normalCoordinateFunctor presentation Choice choiceExists := by
  calc
    symmetricForwardFunctor presentation ⋙
        (faceAugmentedSymmetricQuotientFunctor presentation faces ⋙
          faceAugmentedNormalCoordinateFunctor
            presentation faces Choice choiceExists) =
      symmetricForwardFunctor presentation ⋙
        normalCoordinateFunctor
          (symmetricArrowPresentation presentation) Choice choiceExists :=
      congrArg (fun functor => symmetricForwardFunctor presentation ⋙ functor)
        (faceAugmentedNormalCoordinateFunctor_restrict
          presentation faces Choice choiceExists)
    _ = normalCoordinateFunctor presentation Choice choiceExists :=
      symmetricNormalCoordinateFunctor_restrict
        presentation Choice choiceExists

theorem faceAugmentedSelectedLocalizationFunctor_restrict_raw
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    symmetricForwardFunctor presentation ⋙
        (faceAugmentedSymmetricQuotientFunctor presentation faces ⋙
          faceAugmentedSelectedLocalizationFunctor
            presentation faces Choice choiceExists selectedChoice) =
      literalToMorseFunctor
        presentation Choice choiceExists selectedChoice := by
  calc
    symmetricForwardFunctor presentation ⋙
        (faceAugmentedSymmetricQuotientFunctor presentation faces ⋙
          faceAugmentedSelectedLocalizationFunctor
            presentation faces Choice choiceExists selectedChoice) =
      symmetricForwardFunctor presentation ⋙
        literalToMorseFunctor
          (symmetricArrowPresentation presentation)
          Choice choiceExists selectedChoice :=
      congrArg (fun functor => symmetricForwardFunctor presentation ⋙ functor)
        (faceAugmentedSelectedLocalizationFunctor_restrict
          presentation faces Choice choiceExists selectedChoice)
    _ = literalToMorseFunctor
          presentation Choice choiceExists selectedChoice :=
      symmetricSelectedLocalizationFunctor_restrict
        presentation Choice choiceExists selectedChoice

set_option backward.isDefEq.respectTransparency.types false in
@[simp] theorem faceAugmentedChoiceChangeNatIso_hom_app_restrict_raw
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (faceAugmentedChoiceChangeNatIso
        presentation faces Choice choiceExists left right).hom.app
          ((faceAugmentedSymmetricQuotientFunctor presentation faces).obj
            ((symmetricForwardFunctor presentation).obj object)) =
      (choiceChangeNatIso
        presentation Choice choiceExists left right).hom.app object := by
  have descended := faceAugmentedChoiceChangeNatIso_hom_app
    presentation faces Choice choiceExists left right
    ((symmetricForwardFunctor presentation).obj object)
  exact descended.trans rfl

set_option backward.isDefEq.respectTransparency.types false in
@[simp] theorem faceAugmentedNormalCoordinateNatIso_hom_app_restrict_raw
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (object : LiteralPathGroupoid presentation) :
    (faceAugmentedNormalCoordinateNatIso
        presentation faces Choice choiceExists selectedChoice).hom.app
          ((faceAugmentedSymmetricQuotientFunctor presentation faces).obj
            ((symmetricForwardFunctor presentation).obj object)) =
      (normalCoordinateNatIso
        presentation Choice choiceExists selectedChoice).hom.app object := by
  have descended := faceAugmentedNormalCoordinateNatIso_hom_app
    presentation faces Choice choiceExists selectedChoice
    ((symmetricForwardFunctor presentation).obj object)
  exact descended.trans rfl

/-! ### The descended choice diagram and its trivialization -/

noncomputable def faceAugmentedChoiceLocalizationDiagram
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Codiscrete ((sphere : SemanticSphere) → Choice sphere) ⥤
      (FaceAugmentedSymmetricQuotient presentation faces ⥤
        MorsePathGroupoid
          (SelectedSemanticMorseFamily Choice choiceExists)) where
  obj selected := faceAugmentedSelectedLocalizationFunctor
    presentation faces Choice choiceExists selected.as
  map {source target} _ := (faceAugmentedChoiceChangeNatIso
    presentation faces Choice choiceExists source.as target.as).hom
  map_id selected := by
    apply quotientNatTrans_ext
      (faceAugmentedSymmetricPresentation presentation faces)
    apply NatTrans.ext
    funext object
    change
      (faceAugmentedChoiceChangeNatIso
          presentation faces Choice choiceExists
          selected.as selected.as).hom.app
            ((faceAugmentedSymmetricQuotientFunctor
              presentation faces).obj object) =
        𝟙 _
    rw [faceAugmentedChoiceChangeNatIso_hom_app]
    have equality := congrArg Iso.hom
      (choiceChangeNatIso_identity
        (symmetricArrowPresentation presentation)
        Choice choiceExists selected.as)
    exact congrArg (fun transformation => transformation.app object) equality
  map_comp {source middle target} _ _ := by
    apply quotientNatTrans_ext
      (faceAugmentedSymmetricPresentation presentation faces)
    apply NatTrans.ext
    funext object
    change
      (faceAugmentedChoiceChangeNatIso
          presentation faces Choice choiceExists
          source.as target.as).hom.app
            ((faceAugmentedSymmetricQuotientFunctor
              presentation faces).obj object) =
        (faceAugmentedChoiceChangeNatIso
            presentation faces Choice choiceExists
            source.as middle.as).hom.app
              ((faceAugmentedSymmetricQuotientFunctor
                presentation faces).obj object) ≫
          (faceAugmentedChoiceChangeNatIso
            presentation faces Choice choiceExists
            middle.as target.as).hom.app
              ((faceAugmentedSymmetricQuotientFunctor
                presentation faces).obj object)
    rw [faceAugmentedChoiceChangeNatIso_hom_app,
      faceAugmentedChoiceChangeNatIso_hom_app,
      faceAugmentedChoiceChangeNatIso_hom_app]
    have equality := congrArg Iso.hom
      (choiceChangeNatIso_cocycle
        (symmetricArrowPresentation presentation)
        Choice choiceExists source.as middle.as target.as)
    exact (congrArg
      (fun transformation => transformation.app object) equality).symm

noncomputable def faceAugmentedNormalCoordinateConstantDiagram
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Codiscrete ((sphere : SemanticSphere) → Choice sphere) ⥤
      (FaceAugmentedSymmetricQuotient presentation faces ⥤
        MorsePathGroupoid
          (SelectedSemanticMorseFamily Choice choiceExists)) :=
  (Functor.const (Codiscrete
    ((sphere : SemanticSphere) → Choice sphere))).obj
      (faceAugmentedNormalCoordinateFunctor
        presentation faces Choice choiceExists)

/-- The selected quotient functors form a diagram canonically trivialized at
the single descended normal-coordinate functor. -/
noncomputable def faceAugmentedChoiceLocalizationTrivialization
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    faceAugmentedChoiceLocalizationDiagram
        presentation faces Choice choiceExists ≅
      faceAugmentedNormalCoordinateConstantDiagram
        presentation faces Choice choiceExists :=
  NatIso.ofComponents
    (fun selected => faceAugmentedNormalCoordinateNatIso
      presentation faces Choice choiceExists selected.as)
    (by
      intro source target arrow
      apply quotientNatTrans_ext
        (faceAugmentedSymmetricPresentation presentation faces)
      apply NatTrans.ext
      funext object
      change
        (faceAugmentedChoiceChangeNatIso
            presentation faces Choice choiceExists
            source.as target.as).hom.app
              ((faceAugmentedSymmetricQuotientFunctor
                presentation faces).obj object) ≫
          (faceAugmentedNormalCoordinateNatIso
            presentation faces Choice choiceExists target.as).hom.app
              ((faceAugmentedSymmetricQuotientFunctor
                presentation faces).obj object) =
        (faceAugmentedNormalCoordinateNatIso
          presentation faces Choice choiceExists source.as).hom.app
            ((faceAugmentedSymmetricQuotientFunctor
              presentation faces).obj object)
      rw [faceAugmentedChoiceChangeNatIso_hom_app,
        faceAugmentedNormalCoordinateNatIso_hom_app,
        faceAugmentedNormalCoordinateNatIso_hom_app]
      have naturality :=
        (choiceLocalizationTrivialization
          (symmetricArrowPresentation presentation)
          Choice choiceExists).hom.naturality arrow
      exact congrArg
        (fun transformation => transformation.app object) naturality)

@[simp] theorem faceAugmentedChoiceLocalizationTrivialization_hom_app
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selected : Codiscrete
      ((sphere : SemanticSphere) → Choice sphere)) :
    (faceAugmentedChoiceLocalizationTrivialization
      presentation faces Choice choiceExists).hom.app selected =
      (faceAugmentedNormalCoordinateNatIso
        presentation faces Choice choiceExists selected.as).hom := rfl

@[simp] theorem faceAugmentedChoiceLocalizationDiagram_obj_restrict_raw
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selected : Codiscrete
      ((sphere : SemanticSphere) → Choice sphere)) :
    symmetricForwardFunctor presentation ⋙
        (faceAugmentedSymmetricQuotientFunctor presentation faces ⋙
          (faceAugmentedChoiceLocalizationDiagram
            presentation faces Choice choiceExists).obj selected) =
      (choiceLocalizationDiagram
        presentation Choice choiceExists).obj selected :=
  faceAugmentedSelectedLocalizationFunctor_restrict_raw
    presentation faces Choice choiceExists selected.as

@[simp] theorem faceAugmentedChoiceLocalizationDiagram_map_app_restrict_raw
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    {source target : Codiscrete
      ((sphere : SemanticSphere) → Choice sphere)}
    (arrow : source ⟶ target)
    (object : LiteralPathGroupoid presentation) :
    ((faceAugmentedChoiceLocalizationDiagram
        presentation faces Choice choiceExists).map arrow).app
          ((faceAugmentedSymmetricQuotientFunctor presentation faces).obj
            ((symmetricForwardFunctor presentation).obj object)) =
      ((choiceLocalizationDiagram
        presentation Choice choiceExists).map arrow).app object :=
  faceAugmentedChoiceChangeNatIso_hom_app_restrict_raw
    presentation faces Choice choiceExists source.as target.as object

@[simp] theorem faceAugmentedNormalCoordinateConstantDiagram_obj_restrict_raw
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selected : Codiscrete
      ((sphere : SemanticSphere) → Choice sphere)) :
    symmetricForwardFunctor presentation ⋙
        (faceAugmentedSymmetricQuotientFunctor presentation faces ⋙
          (faceAugmentedNormalCoordinateConstantDiagram
            presentation faces Choice choiceExists).obj selected) =
      (normalCoordinateConstantDiagram
        presentation Choice choiceExists).obj selected :=
  faceAugmentedNormalCoordinateFunctor_restrict_raw
    presentation faces Choice choiceExists

@[simp] theorem
    faceAugmentedChoiceLocalizationTrivialization_hom_app_restrict_raw
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selected : Codiscrete
      ((sphere : SemanticSphere) → Choice sphere))
    (object : LiteralPathGroupoid presentation) :
    ((faceAugmentedChoiceLocalizationTrivialization
        presentation faces Choice choiceExists).hom.app selected).app
          ((faceAugmentedSymmetricQuotientFunctor presentation faces).obj
            ((symmetricForwardFunctor presentation).obj object)) =
      ((choiceLocalizationTrivialization
        presentation Choice choiceExists).hom.app selected).app object :=
  faceAugmentedNormalCoordinateNatIso_hom_app_restrict_raw
    presentation faces Choice choiceExists selected.as object

/-! ### Connected components and the transported comparison -/

/-- Adjoining any explicitly supplied parallel face cells changes morphism
equality but not connected components.  The target is deliberately the
component quotient of the original directed presentation, rather than that
of its same-object symmetric completion. -/
noncomputable def faceAugmentedSymmetricCategoricalComponentEquiv
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation) :
    ConnectedComponents
        (FaceAugmentedSymmetricQuotient presentation faces) ≃
      LiteralPresentationComponent presentation.semantic :=
  (twoQuotientConnectedComponentsEquiv
      (faceAugmentedSymmetricPresentation presentation faces)).symm.trans
    ((literalCategoricalComponentEquiv
        (symmetricArrowPresentation presentation)).trans
      (symmetricLiteralComponentEquiv presentation).symm)

@[simp] theorem faceAugmentedSymmetricCategoricalComponentEquiv_class
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (object : Literal) :
    faceAugmentedSymmetricCategoricalComponentEquiv presentation faces
        (CategoryTheory.ConnectedComponents.mk
          ((faceAugmentedSymmetricQuotientFunctor presentation faces).obj
            (literalGroupoidObject
              (presentation := symmetricArrowPresentation presentation)
              object))) =
      literalPresentationComponentClass presentation.semantic object := rfl

/-- The map on components actually induced by the descended normal-coordinate
functor, transported back to the original directed presentation. -/
noncomputable def faceAugmentedNormalCoordinateFunctorPi0
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    LiteralPresentationComponent presentation.semantic →
      MorseComponent
        (SelectedSemanticMorseFamily Choice choiceExists) :=
  fun component =>
    morseCategoricalComponentEquiv
      (SelectedSemanticMorseFamily Choice choiceExists)
      ((faceAugmentedNormalCoordinateFunctor
          presentation faces Choice choiceExists).mapConnectedComponents
        ((faceAugmentedSymmetricCategoricalComponentEquiv
          presentation faces).symm component))

@[simp] theorem faceAugmentedNormalCoordinateFunctorPi0_class
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (object : Literal) :
    faceAugmentedNormalCoordinateFunctorPi0
        presentation faces Choice choiceExists
        (literalPresentationComponentClass
          presentation.semantic object) =
      componentClass
        (SelectedSemanticMorseFamily Choice choiceExists)
        (.normal (realizedCoefficient
          (SelectedSemanticMorseFamily Choice choiceExists)
          (presentation.semantic.sphere object))) := rfl

/-- Supplying additional face cells does not alter Work 119's transported
normal-coordinate map on components. -/
theorem faceAugmentedNormalCoordinateFunctorPi0_eq_work119
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    faceAugmentedNormalCoordinateFunctorPi0
        presentation faces Choice choiceExists =
      normalCoordinateFunctorPi0
        presentation Choice choiceExists := by
  funext component
  refine Quotient.inductionOn component ?_
  intro object
  rfl

/-- The actual component map of the face-augmented normal functor is exactly
the frozen comparison `c`. -/
theorem faceAugmentedNormalCoordinateFunctorPi0_eq_c
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    faceAugmentedNormalCoordinateFunctorPi0
        presentation faces Choice choiceExists =
      literalToMorseComponent
        presentation.semantic Choice choiceExists := by
  rw [faceAugmentedNormalCoordinateFunctorPi0_eq_work119]
  exact normalCoordinateFunctorPi0_eq_c
    presentation Choice choiceExists

theorem faceAugmentedNormalCoordinateFunctorPi0_surjective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Function.Surjective
      (faceAugmentedNormalCoordinateFunctorPi0
        presentation faces Choice choiceExists) := by
  rw [faceAugmentedNormalCoordinateFunctorPi0_eq_work119]
  exact normalCoordinateFunctorPi0_surjective
    presentation Choice choiceExists

theorem faceAugmentedNormalCoordinateFunctorPi0_not_injective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    {Separator : Type x}
    (stabilization : UniformResidualStabilization
      presentation.semantic Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (polynomial : SemanticPhiImage) :
    ¬ Function.Injective
      (faceAugmentedNormalCoordinateFunctorPi0
        presentation faces Choice choiceExists) := by
  rw [faceAugmentedNormalCoordinateFunctorPi0_eq_work119]
  exact normalCoordinateFunctorPi0_not_injective
    presentation stabilization Choice choiceExists polynomial

theorem faceAugmentedNormalCoordinateFunctorPi0_not_bijective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    {Separator : Type x}
    (stabilization : UniformResidualStabilization
      presentation.semantic Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (polynomial : SemanticPhiImage) :
    ¬ Function.Bijective
      (faceAugmentedNormalCoordinateFunctorPi0
        presentation faces Choice choiceExists) := by
  intro bijective
  exact faceAugmentedNormalCoordinateFunctorPi0_not_injective
    presentation faces stabilization Choice choiceExists polynomial
      bijective.1

/-- The map on components actually induced by any selected descended
localization functor. -/
noncomputable def faceAugmentedSelectedLocalizationFunctorPi0
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    LiteralPresentationComponent presentation.semantic →
      MorseComponent
        (SelectedSemanticMorseFamily Choice choiceExists) :=
  fun component =>
    morseCategoricalComponentEquiv
      (SelectedSemanticMorseFamily Choice choiceExists)
      ((faceAugmentedSelectedLocalizationFunctor
          presentation faces Choice choiceExists
            selectedChoice).mapConnectedComponents
        ((faceAugmentedSymmetricCategoricalComponentEquiv
          presentation faces).symm component))

@[simp] theorem faceAugmentedSelectedLocalizationFunctorPi0_class
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (object : Literal) :
    faceAugmentedSelectedLocalizationFunctorPi0
        presentation faces Choice choiceExists selectedChoice
        (literalPresentationComponentClass
          presentation.semantic object) =
      componentClass
        (SelectedSemanticMorseFamily Choice choiceExists)
        (.original (presentation.semantic.sphere object)) := rfl

/-- On components the selected descended functor is the raw Work-117 map. -/
theorem faceAugmentedSelectedLocalizationFunctorPi0_eq_work117
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    faceAugmentedSelectedLocalizationFunctorPi0
        presentation faces Choice choiceExists selectedChoice =
      literalFunctorPi0
        presentation Choice choiceExists selectedChoice := by
  funext component
  refine Quotient.inductionOn component ?_
  intro object
  rfl

/-- Every selected face-augmented component map is exactly `c`. -/
theorem faceAugmentedSelectedLocalizationFunctorPi0_eq_c
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    faceAugmentedSelectedLocalizationFunctorPi0
        presentation faces Choice choiceExists selectedChoice =
      literalToMorseComponent
        presentation.semantic Choice choiceExists := by
  rw [faceAugmentedSelectedLocalizationFunctorPi0_eq_work117]
  exact literalFunctorPi0_eq_c
    presentation Choice choiceExists selectedChoice

theorem faceAugmentedSelectedLocalizationFunctorPi0_surjective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    Function.Surjective
      (faceAugmentedSelectedLocalizationFunctorPi0
        presentation faces Choice choiceExists selectedChoice) := by
  rw [faceAugmentedSelectedLocalizationFunctorPi0_eq_work117]
  exact literalFunctorPi0_surjective
    presentation Choice choiceExists selectedChoice

theorem faceAugmentedSelectedLocalizationFunctorPi0_not_injective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    {Separator : Type x}
    (stabilization : UniformResidualStabilization
      presentation.semantic Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (polynomial : SemanticPhiImage) :
    ¬ Function.Injective
      (faceAugmentedSelectedLocalizationFunctorPi0
        presentation faces Choice choiceExists selectedChoice) := by
  rw [faceAugmentedSelectedLocalizationFunctorPi0_eq_work117]
  exact literalFunctorPi0_not_injective
    presentation stabilization Choice choiceExists selectedChoice polynomial

theorem faceAugmentedSelectedLocalizationFunctorPi0_not_bijective
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    {Separator : Type x}
    (stabilization : UniformResidualStabilization
      presentation.semantic Separator)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere)
    (polynomial : SemanticPhiImage) :
    ¬ Function.Bijective
      (faceAugmentedSelectedLocalizationFunctorPi0
        presentation faces Choice choiceExists selectedChoice) := by
  intro bijective
  exact faceAugmentedSelectedLocalizationFunctorPi0_not_injective
    presentation faces stabilization Choice choiceExists selectedChoice
      polynomial bijective.1

/-- Selected sections cannot change the transported map on components. -/
theorem faceAugmentedSelectedLocalizationFunctorPi0_choice_independent
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : ∀ sphere, Choice sphere) :
    faceAugmentedSelectedLocalizationFunctorPi0
        presentation faces Choice choiceExists left =
      faceAugmentedSelectedLocalizationFunctorPi0
        presentation faces Choice choiceExists right := by
  rw [faceAugmentedSelectedLocalizationFunctorPi0_eq_c,
    faceAugmentedSelectedLocalizationFunctorPi0_eq_c]

/-- The selected and normal-coordinate descents induce the same component
map, even though their object representatives use different coordinates. -/
theorem faceAugmentedSelectedLocalizationFunctorPi0_eq_normal
    {Literal : Type u}
    (presentation : LiteralArrowPresentation.{u, v} Literal)
    (faces : ExplicitSymmetricFacePresentation.{u, v, w} presentation)
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (selectedChoice : ∀ sphere, Choice sphere) :
    faceAugmentedSelectedLocalizationFunctorPi0
        presentation faces Choice choiceExists selectedChoice =
      faceAugmentedNormalCoordinateFunctorPi0
        presentation faces Choice choiceExists := by
  rw [faceAugmentedSelectedLocalizationFunctorPi0_eq_c,
    faceAugmentedNormalCoordinateFunctorPi0_eq_c]

end EnvLean.Z22InteractionAtlas

#print axioms
  EnvLean.Z22InteractionAtlas.work115Atlas_typed_directed_arrow_count
#print axioms
  EnvLean.Z22InteractionAtlas.work115Atlas_face_cycles_closed
#print axioms
  EnvLean.Z22InteractionAtlas.work115Atlas_presentation_square_count
#print axioms
  EnvLean.Z22InteractionAtlas.work115Atlas_presentation_pentagon_count
#print axioms
  EnvLean.Z22InteractionAtlas.faceAugmentedSuppliedFace_sound
#print axioms
  EnvLean.Z22InteractionAtlas.faceAugmented_mapped_registeredReverse_eq_formalInverse
#print axioms
  EnvLean.Z22InteractionAtlas.faceAugmentedNormalCoordinateFunctor_eq_factorization
#print axioms
  EnvLean.Z22InteractionAtlas.faceAugmentedChoiceLocalizationTrivialization
#print axioms
  EnvLean.Z22InteractionAtlas.faceAugmentedSymmetricCategoricalComponentEquiv
#print axioms
  EnvLean.Z22InteractionAtlas.faceAugmentedNormalCoordinateFunctorPi0_eq_c
#print axioms
  EnvLean.Z22InteractionAtlas.faceAugmentedSelectedLocalizationFunctorPi0_choice_independent
