import EnvLean.Z22InteractionAtlas

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 123: one bounded globular three-cell

This file uses only the current Work-115 atlas orientation materialized in
`Z22InteractionAtlas`.  No legacy gap relation is imported or used, and no
claim is made about arbitrary contexts or global coherence.

The two explicit two-cell composites below have the same fixed equator and
identity boundary.  The upper composite uses faces `0, 7, 6, 4, 2`; the lower
composite uses faces `8, 5, 3, 1`.  Every transition is derived from the
corresponding actual Work-115 face cell by local category laws, inverse
bigons, horizontal whiskering, and vertical composition.  Exactly one
three-cell constructor is declared at this particular parallel pair.
-/

namespace EnvLean.BoundedGlobularThreeCell

open EnvLean.ContextualCoherence
open EnvLean.Z22InteractionAtlas

/-! ## Private typed edge-chain plumbing -/

/- A nonempty, right-associated typed edge word.  This is private plumbing
for keeping the nine fixed path calculations readable. -/
set_option genSizeOf false in
private inductive AtlasEdgeChain :
    Work115AtlasVertex → Work115AtlasVertex → Type where
  | single {source target}
      (edge : work115AtlasGraph.Edge source target) :
      AtlasEdgeChain source target
  | cons {source middle target}
      (edge : work115AtlasGraph.Edge source middle)
      (rest : AtlasEdgeChain middle target) :
      AtlasEdgeChain source target

private def AtlasEdgeChain.path
    {source target : Work115AtlasVertex} :
    AtlasEdgeChain source target →
      FilledPath work115AtlasGraph source target
  | .single edge => .single edge
  | .cons edge rest => .append (.single edge) rest.path

private def AtlasEdgeChain.concat
    {source middle target : Work115AtlasVertex} :
    AtlasEdgeChain source middle → AtlasEdgeChain middle target →
      AtlasEdgeChain source target
  | .single edge, right => .cons edge right
  | .cons edge rest, right => .cons edge (rest.concat right)

private def AtlasEdgeChain.reverse
    {source target : Work115AtlasVertex} :
    AtlasEdgeChain source target → AtlasEdgeChain target source
  | .single edge => .single (work115AtlasGraph.reverse edge)
  | .cons edge rest =>
      rest.reverse.concat (.single (work115AtlasGraph.reverse edge))

private def AtlasEdgeChain.vertices
    {source target : Work115AtlasVertex}
    (chain : AtlasEdgeChain source target) : List Work115AtlasVertex :=
  match chain with
  | .single _ => [source, target]
  | .cons _ rest => source :: rest.vertices

private def chain2
    {v0 v1 v2 : Work115AtlasVertex}
    (e01 : work115AtlasGraph.Edge v0 v1)
    (e12 : work115AtlasGraph.Edge v1 v2) : AtlasEdgeChain v0 v2 :=
  .cons e01 (.single e12)

private def chain3
    {v0 v1 v2 v3 : Work115AtlasVertex}
    (e01 : work115AtlasGraph.Edge v0 v1)
    (e12 : work115AtlasGraph.Edge v1 v2)
    (e23 : work115AtlasGraph.Edge v2 v3) : AtlasEdgeChain v0 v3 :=
  .cons e01 (.cons e12 (.single e23))

private def chain4
    {v0 v1 v2 v3 v4 : Work115AtlasVertex}
    (e01 : work115AtlasGraph.Edge v0 v1)
    (e12 : work115AtlasGraph.Edge v1 v2)
    (e23 : work115AtlasGraph.Edge v2 v3)
    (e34 : work115AtlasGraph.Edge v3 v4) : AtlasEdgeChain v0 v4 :=
  .cons e01 (.cons e12 (.cons e23 (.single e34)))

private def chain5
    {v0 v1 v2 v3 v4 v5 : Work115AtlasVertex}
    (e01 : work115AtlasGraph.Edge v0 v1)
    (e12 : work115AtlasGraph.Edge v1 v2)
    (e23 : work115AtlasGraph.Edge v2 v3)
    (e34 : work115AtlasGraph.Edge v3 v4)
    (e45 : work115AtlasGraph.Edge v4 v5) : AtlasEdgeChain v0 v5 :=
  .cons e01 (.cons e12 (.cons e23 (.cons e34 (.single e45))))

private def chain6
    {v0 v1 v2 v3 v4 v5 v6 : Work115AtlasVertex}
    (e01 : work115AtlasGraph.Edge v0 v1)
    (e12 : work115AtlasGraph.Edge v1 v2)
    (e23 : work115AtlasGraph.Edge v2 v3)
    (e34 : work115AtlasGraph.Edge v3 v4)
    (e45 : work115AtlasGraph.Edge v4 v5)
    (e56 : work115AtlasGraph.Edge v5 v6) : AtlasEdgeChain v0 v6 :=
  .cons e01 (.cons e12 (.cons e23 (.cons e34
    (.cons e45 (.single e56)))))

private def chain7
    {v0 v1 v2 v3 v4 v5 v6 v7 : Work115AtlasVertex}
    (e01 : work115AtlasGraph.Edge v0 v1)
    (e12 : work115AtlasGraph.Edge v1 v2)
    (e23 : work115AtlasGraph.Edge v2 v3)
    (e34 : work115AtlasGraph.Edge v3 v4)
    (e45 : work115AtlasGraph.Edge v4 v5)
    (e56 : work115AtlasGraph.Edge v5 v6)
    (e67 : work115AtlasGraph.Edge v6 v7) : AtlasEdgeChain v0 v7 :=
  .cons e01 (.cons e12 (.cons e23 (.cons e34
    (.cons e45 (.cons e56 (.single e67))))))

private def chain8
    {v0 v1 v2 v3 v4 v5 v6 v7 v8 : Work115AtlasVertex}
    (e01 : work115AtlasGraph.Edge v0 v1)
    (e12 : work115AtlasGraph.Edge v1 v2)
    (e23 : work115AtlasGraph.Edge v2 v3)
    (e34 : work115AtlasGraph.Edge v3 v4)
    (e45 : work115AtlasGraph.Edge v4 v5)
    (e56 : work115AtlasGraph.Edge v5 v6)
    (e67 : work115AtlasGraph.Edge v6 v7)
    (e78 : work115AtlasGraph.Edge v7 v8) : AtlasEdgeChain v0 v8 :=
  .cons e01 (.cons e12 (.cons e23 (.cons e34
    (.cons e45 (.cons e56 (.cons e67 (.single e78)))))))

private def chain9
    {v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 : Work115AtlasVertex}
    (e01 : work115AtlasGraph.Edge v0 v1)
    (e12 : work115AtlasGraph.Edge v1 v2)
    (e23 : work115AtlasGraph.Edge v2 v3)
    (e34 : work115AtlasGraph.Edge v3 v4)
    (e45 : work115AtlasGraph.Edge v4 v5)
    (e56 : work115AtlasGraph.Edge v5 v6)
    (e67 : work115AtlasGraph.Edge v6 v7)
    (e78 : work115AtlasGraph.Edge v7 v8)
    (e89 : work115AtlasGraph.Edge v8 v9) : AtlasEdgeChain v0 v9 :=
  .cons e01 (.cons e12 (.cons e23 (.cons e34
    (.cons e45 (.cons e56 (.cons e67 (.cons e78 (.single e89))))))))

private def chain10
    {v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 : Work115AtlasVertex}
    (e01 : work115AtlasGraph.Edge v0 v1)
    (e12 : work115AtlasGraph.Edge v1 v2)
    (e23 : work115AtlasGraph.Edge v2 v3)
    (e34 : work115AtlasGraph.Edge v3 v4)
    (e45 : work115AtlasGraph.Edge v4 v5)
    (e56 : work115AtlasGraph.Edge v5 v6)
    (e67 : work115AtlasGraph.Edge v6 v7)
    (e78 : work115AtlasGraph.Edge v7 v8)
    (e89 : work115AtlasGraph.Edge v8 v9)
    (e9a : work115AtlasGraph.Edge v9 v10) : AtlasEdgeChain v0 v10 :=
  .cons e01 (.cons e12 (.cons e23 (.cons e34 (.cons e45
    (.cons e56 (.cons e67 (.cons e78 (.cons e89 (.single e9a)))))))))

private abbrev AtlasDerivation
    {source target : Work115AtlasVertex}
    (left right : FilledPath work115AtlasGraph source target) :=
  PathDerivation work115AtlasFacePresentation left right

/-- Reassociate a concatenation of canonical edge chains back to its
canonical right-associated chain. -/
private def concatDerivation
    {source middle target : Work115AtlasVertex}
    (left : AtlasEdgeChain source middle)
    (right : AtlasEdgeChain middle target) :
    AtlasDerivation (.append left.path right.path) (left.concat right).path :=
  match left with
  | .single _edge => .refl _
  | .cons edge rest =>
      .vertical
        (.associator (.single edge) rest.path right.path)
        (.horizontal (.refl (.single edge))
          (concatDerivation rest right))

/-- Cancel a canonical reversed chain followed by the chain. -/
private def reverseThenForward
    {source target : Work115AtlasVertex}
    (chain : AtlasEdgeChain source target) :
    AtlasDerivation (.append chain.reverse.path chain.path)
      (.nil (graph := work115AtlasGraph) target) :=
  match chain with
  | .single edge => .inverseBigonReverse edge
  | .cons edge rest =>
      .vertical
        (.horizontal
          (.reverse (concatDerivation rest.reverse
            (.single (work115AtlasGraph.reverse edge))))
          (.refl (.append (.single edge) rest.path)))
        (.vertical
          (.associator rest.reverse.path
            (.single (work115AtlasGraph.reverse edge))
            (.append (.single edge) rest.path))
          (.vertical
            (.horizontal (.refl rest.reverse.path)
              (.vertical
                (.reverse (.associator
                  (.single (work115AtlasGraph.reverse edge))
                  (.single edge) rest.path))
                (.vertical
                  (.horizontal (.inverseBigonReverse edge) (.refl rest.path))
                  (.nilLeft rest.path))))
            (reverseThenForward rest)))

/-- Extract the equality of two complementary arcs from an actual declared
face loop. -/
private def complementaryArcs
    {source target : Work115AtlasVertex}
    (left right : AtlasEdgeChain source target)
    (loop : AtlasDerivation
      (left.concat right.reverse).path
        (.nil (graph := work115AtlasGraph) source)) :
    AtlasDerivation left.path right.path :=
  .vertical
    (.reverse (.nilRight left.path))
    (.vertical
      (.horizontal (.refl left.path)
        (.reverse (reverseThenForward right)))
      (.vertical
        (.reverse (.associator left.path right.reverse.path right.path))
        (.vertical
          (.horizontal
            (.vertical (concatDerivation left right.reverse) loop)
            (.refl right.path))
          (.nilLeft right.path))))

/-- If a declared face loop starts with `edge`, its remaining arc is derived
to the registered reverse of that edge. -/
private def tailOfLoop
    {source target : Work115AtlasVertex}
    (edge : work115AtlasGraph.Edge source target)
    (tail : AtlasEdgeChain target source)
    (loop : AtlasDerivation
      (AtlasEdgeChain.cons edge tail).path
        (.nil (graph := work115AtlasGraph) source)) :
    AtlasDerivation tail.path
      (FilledPath.single (work115AtlasGraph.reverse edge)) :=
  .vertical
    (.reverse (.nilLeft tail.path))
    (.vertical
      (.horizontal (.reverse (.inverseBigonReverse edge)) (.refl tail.path))
      (.vertical
        (.associator
          (.single (work115AtlasGraph.reverse edge)) (.single edge) tail.path)
        (.vertical
          (.horizontal (.refl (.single (work115AtlasGraph.reverse edge))) loop)
          (.nilRight (.single (work115AtlasGraph.reverse edge))))))

private def rightWhisker
    {source middle target : Work115AtlasVertex}
    {left right : AtlasEdgeChain source middle}
    (derivation : AtlasDerivation left.path right.path)
    (suffix : AtlasEdgeChain middle target) :
    AtlasDerivation (left.concat suffix).path (right.concat suffix).path :=
  .vertical
    (.reverse (concatDerivation left suffix))
    (.vertical
      (.horizontal derivation (.refl suffix.path))
      (concatDerivation right suffix))

private def leftWhisker
    {source middle target : Work115AtlasVertex}
    (initial : AtlasEdgeChain source middle)
    {left right : AtlasEdgeChain middle target}
    (derivation : AtlasDerivation left.path right.path) :
    AtlasDerivation (initial.concat left).path (initial.concat right).path :=
  .vertical
    (.reverse (concatDerivation initial left))
    (.vertical
      (.horizontal (.refl initial.path) derivation)
      (concatDerivation initial right))

/-! ## Exact current atlas paths -/

private def equatorChain : AtlasEdgeChain 0 0 :=
  chain9
    (work115AtlasForwardEdge 0) (work115AtlasForwardEdge 3)
    (work115AtlasForwardEdge 9) (work115AtlasReverseEdge 20)
    (work115AtlasReverseEdge 19) (work115AtlasReverseEdge 17)
    (work115AtlasReverseEdge 14) (work115AtlasReverseEdge 11)
    (work115AtlasReverseEdge 2)

private def upperOneChain : AtlasEdgeChain 0 0 :=
  chain10
    (work115AtlasForwardEdge 1) (work115AtlasForwardEdge 5)
    (work115AtlasForwardEdge 7) (work115AtlasForwardEdge 9)
    (work115AtlasReverseEdge 20) (work115AtlasReverseEdge 19)
    (work115AtlasReverseEdge 17) (work115AtlasReverseEdge 14)
    (work115AtlasReverseEdge 11) (work115AtlasReverseEdge 2)

private def upperTwoChain : AtlasEdgeChain 0 0 :=
  chain8
    (work115AtlasForwardEdge 1) (work115AtlasForwardEdge 5)
    (work115AtlasForwardEdge 8) (work115AtlasReverseEdge 19)
    (work115AtlasReverseEdge 17) (work115AtlasReverseEdge 14)
    (work115AtlasReverseEdge 11) (work115AtlasReverseEdge 2)

private def upperThreeChain : AtlasEdgeChain 0 0 :=
  chain7
    (work115AtlasForwardEdge 1) (work115AtlasForwardEdge 6)
    (work115AtlasForwardEdge 15) (work115AtlasReverseEdge 17)
    (work115AtlasReverseEdge 14) (work115AtlasReverseEdge 11)
    (work115AtlasReverseEdge 2)

private def upperFourChain : AtlasEdgeChain 0 0 :=
  chain5
    (work115AtlasForwardEdge 1) (work115AtlasForwardEdge 6)
    (work115AtlasReverseEdge 13) (work115AtlasReverseEdge 11)
    (work115AtlasReverseEdge 2)

private def lowerOneChain : AtlasEdgeChain 0 0 :=
  chain10
    (work115AtlasForwardEdge 0) (work115AtlasForwardEdge 4)
    (work115AtlasForwardEdge 12) (work115AtlasForwardEdge 18)
    (work115AtlasReverseEdge 20) (work115AtlasReverseEdge 19)
    (work115AtlasReverseEdge 17) (work115AtlasReverseEdge 14)
    (work115AtlasReverseEdge 11) (work115AtlasReverseEdge 2)

private def lowerTwoChain : AtlasEdgeChain 0 0 :=
  chain7
    (work115AtlasForwardEdge 0) (work115AtlasForwardEdge 4)
    (work115AtlasForwardEdge 12) (work115AtlasReverseEdge 16)
    (work115AtlasReverseEdge 14) (work115AtlasReverseEdge 11)
    (work115AtlasReverseEdge 2)

private def lowerThreeChain : AtlasEdgeChain 0 0 :=
  chain4
    (work115AtlasForwardEdge 0) (work115AtlasForwardEdge 4)
    (work115AtlasReverseEdge 10) (work115AtlasReverseEdge 2)

/-- The common equator path in the exact current Work-115 orientation. -/
def work123CommonEquator : FilledPath work115AtlasGraph
    (0 : Work115AtlasVertex) (0 : Work115AtlasVertex) :=
  equatorChain.path

def work123UpperIntermediateOne : FilledPath work115AtlasGraph
    (0 : Work115AtlasVertex) (0 : Work115AtlasVertex) :=
  upperOneChain.path

def work123UpperIntermediateTwo : FilledPath work115AtlasGraph
    (0 : Work115AtlasVertex) (0 : Work115AtlasVertex) :=
  upperTwoChain.path

def work123UpperIntermediateThree : FilledPath work115AtlasGraph
    (0 : Work115AtlasVertex) (0 : Work115AtlasVertex) :=
  upperThreeChain.path

def work123UpperIntermediateFour : FilledPath work115AtlasGraph
    (0 : Work115AtlasVertex) (0 : Work115AtlasVertex) :=
  upperFourChain.path

def work123LowerIntermediateOne : FilledPath work115AtlasGraph
    (0 : Work115AtlasVertex) (0 : Work115AtlasVertex) :=
  lowerOneChain.path

def work123LowerIntermediateTwo : FilledPath work115AtlasGraph
    (0 : Work115AtlasVertex) (0 : Work115AtlasVertex) :=
  lowerTwoChain.path

def work123LowerIntermediateThree : FilledPath work115AtlasGraph
    (0 : Work115AtlasVertex) (0 : Work115AtlasVertex) :=
  lowerThreeChain.path

def work123IdentityPath : FilledPath work115AtlasGraph
    (0 : Work115AtlasVertex) (0 : Work115AtlasVertex) :=
  .nil (graph := work115AtlasGraph) (0 : Work115AtlasVertex)

/-- Literal vertex shadows for the common equator and the targets of the five
upper face steps. -/
def work123CommonEquatorVertices : List Work115AtlasVertex :=
  [0, 1, 4, 13, 12, 11, 9, 7, 5, 0]

def work123UpperIntermediateVertices : Fin 5 → List Work115AtlasVertex :=
  ![[0, 2, 3, 4, 13, 12, 11, 9, 7, 5, 0],
    [0, 2, 3, 12, 11, 9, 7, 5, 0],
    [0, 2, 8, 11, 9, 7, 5, 0],
    [0, 2, 8, 7, 5, 0],
    [0]]

def work123LowerIntermediateVertices : Fin 4 → List Work115AtlasVertex :=
  ![[0, 1, 6, 10, 13, 12, 11, 9, 7, 5, 0],
    [0, 1, 6, 10, 9, 7, 5, 0],
    [0, 1, 6, 5, 0],
    [0]]

theorem work123_common_equator_vertices_exact :
    equatorChain.vertices = work123CommonEquatorVertices := by
  decide

theorem work123_upper_intermediate_vertices_exact :
    upperOneChain.vertices = work123UpperIntermediateVertices 0 ∧
      upperTwoChain.vertices = work123UpperIntermediateVertices 1 ∧
      upperThreeChain.vertices = work123UpperIntermediateVertices 2 ∧
      upperFourChain.vertices = work123UpperIntermediateVertices 3 := by
  decide

theorem work123_lower_intermediate_vertices_exact :
    lowerOneChain.vertices = work123LowerIntermediateVertices 0 ∧
      lowerTwoChain.vertices = work123LowerIntermediateVertices 1 ∧
      lowerThreeChain.vertices = work123LowerIntermediateVertices 2 := by
  decide

theorem work123_identity_vertex_shadows_exact :
    work123UpperIntermediateVertices 4 = [0] ∧
      work123LowerIntermediateVertices 3 = [0] := by
  decide

/-! ## The nine actual local face derivations -/

private def faceCell (face : Fin 9) :
    Work115AtlasFace (work115AtlasFaceBase face)
      (work115AtlasFaceBase face) :=
  ⟨face, rfl, rfl⟩

private theorem faceCell_leftBoundary (face : Fin 9) :
    work115AtlasFacePresentation.leftBoundary (faceCell face) =
      work115AtlasFaceLoop face := by
  unfold work115AtlasFacePresentation work115AtlasFaceLeftBoundary faceCell
  simp only
  generalize_proofs castProof cellProof
  rw [show cellProof = ⟨rfl, rfl⟩ from Subsingleton.elim _ _]
  dsimp only
  rw [show castProof rfl = rfl from Subsingleton.elim _ _]
  rfl

private theorem faceCell_rightBoundary (face : Fin 9) :
    work115AtlasFacePresentation.rightBoundary (faceCell face) =
      FilledPath.nil (graph := work115AtlasGraph)
        (work115AtlasFaceBase face) := by
  unfold work115AtlasFacePresentation work115AtlasFaceRightBoundary faceCell
  simp only
  generalize_proofs castProof cellProof
  rw [show cellProof = ⟨rfl, rfl⟩ from Subsingleton.elim _ _]
  dsimp only
  rw [show castProof rfl = rfl from Subsingleton.elim _ _]
  rfl

private def face0Old : AtlasEdgeChain 0 4 :=
  chain2 (work115AtlasForwardEdge 0) (work115AtlasForwardEdge 3)

private def face0New : AtlasEdgeChain 0 4 :=
  chain3 (work115AtlasForwardEdge 1) (work115AtlasForwardEdge 5)
    (work115AtlasForwardEdge 7)

private def face0Loop : AtlasDerivation
    (face0Old.concat face0New.reverse).path
      (.nil (graph := work115AtlasGraph) (0 : Work115AtlasVertex)) := by
  have primitive := PathDerivation.face
    (presentation := work115AtlasFacePresentation) (faceCell 0)
  rw [faceCell_leftBoundary, faceCell_rightBoundary] at primitive
  exact primitive

def work123Face0Local : AtlasDerivation face0Old.path face0New.path :=
  complementaryArcs face0Old face0New face0Loop

private def face7Old : AtlasEdgeChain 3 12 :=
  chain3 (work115AtlasForwardEdge 7) (work115AtlasForwardEdge 9)
    (work115AtlasReverseEdge 20)

private def face7New : AtlasEdgeChain 3 12 :=
  .single (work115AtlasForwardEdge 8)

private def face7Loop : AtlasDerivation
    (face7Old.concat face7New.reverse).path
      (.nil (graph := work115AtlasGraph) (3 : Work115AtlasVertex)) := by
  have primitive := PathDerivation.face
    (presentation := work115AtlasFacePresentation) (faceCell 7)
  rw [faceCell_leftBoundary, faceCell_rightBoundary] at primitive
  exact primitive

def work123Face7Local : AtlasDerivation face7Old.path face7New.path :=
  complementaryArcs face7Old face7New face7Loop

private def face6Old : AtlasEdgeChain 2 11 :=
  chain3 (work115AtlasForwardEdge 5) (work115AtlasForwardEdge 8)
    (work115AtlasReverseEdge 19)

private def face6New : AtlasEdgeChain 2 11 :=
  chain2 (work115AtlasForwardEdge 6) (work115AtlasForwardEdge 15)

private def face6Loop : AtlasDerivation
    (face6Old.concat face6New.reverse).path
      (.nil (graph := work115AtlasGraph) (2 : Work115AtlasVertex)) := by
  have primitive := PathDerivation.face
    (presentation := work115AtlasFacePresentation) (faceCell 6)
  rw [faceCell_leftBoundary, faceCell_rightBoundary] at primitive
  exact primitive

def work123Face6Local : AtlasDerivation face6Old.path face6New.path :=
  complementaryArcs face6Old face6New face6Loop

private def face4Old : AtlasEdgeChain 8 7 :=
  chain3 (work115AtlasForwardEdge 15) (work115AtlasReverseEdge 17)
    (work115AtlasReverseEdge 14)

private def face4Loop : AtlasDerivation
    (AtlasEdgeChain.cons (work115AtlasForwardEdge 13) face4Old).path
      (.nil (graph := work115AtlasGraph) (7 : Work115AtlasVertex)) := by
  have primitive := PathDerivation.face
    (presentation := work115AtlasFacePresentation) (faceCell 4)
  rw [faceCell_leftBoundary, faceCell_rightBoundary] at primitive
  exact primitive

def work123Face4Local : AtlasDerivation face4Old.path
    (FilledPath.single (work115AtlasReverseEdge 13)) :=
  tailOfLoop (work115AtlasForwardEdge 13) face4Old face4Loop

private def face8Old : AtlasEdgeChain 1 13 :=
  chain2 (work115AtlasForwardEdge 3) (work115AtlasForwardEdge 9)

private def face8New : AtlasEdgeChain 1 13 :=
  chain3 (work115AtlasForwardEdge 4) (work115AtlasForwardEdge 12)
    (work115AtlasForwardEdge 18)

private def face8Loop : AtlasDerivation
    (face8Old.concat face8New.reverse).path
      (.nil (graph := work115AtlasGraph) (1 : Work115AtlasVertex)) := by
  have primitive := PathDerivation.face
    (presentation := work115AtlasFacePresentation) (faceCell 8)
  rw [faceCell_leftBoundary, faceCell_rightBoundary] at primitive
  exact primitive

def work123Face8Local : AtlasDerivation face8Old.path face8New.path :=
  complementaryArcs face8Old face8New face8Loop

private def face5Old : AtlasEdgeChain 10 9 :=
  chain4 (work115AtlasForwardEdge 18) (work115AtlasReverseEdge 20)
    (work115AtlasReverseEdge 19) (work115AtlasReverseEdge 17)

private def face5Loop : AtlasDerivation
    (AtlasEdgeChain.cons (work115AtlasForwardEdge 16) face5Old).path
      (.nil (graph := work115AtlasGraph) (9 : Work115AtlasVertex)) := by
  have primitive := PathDerivation.face
    (presentation := work115AtlasFacePresentation) (faceCell 5)
  rw [faceCell_leftBoundary, faceCell_rightBoundary] at primitive
  exact primitive

def work123Face5Local : AtlasDerivation face5Old.path
    (FilledPath.single (work115AtlasReverseEdge 16)) :=
  tailOfLoop (work115AtlasForwardEdge 16) face5Old face5Loop

private def face3Old : AtlasEdgeChain 6 5 :=
  chain4 (work115AtlasForwardEdge 12) (work115AtlasReverseEdge 16)
    (work115AtlasReverseEdge 14) (work115AtlasReverseEdge 11)

private def face3Loop : AtlasDerivation
    (AtlasEdgeChain.cons (work115AtlasForwardEdge 10) face3Old).path
      (.nil (graph := work115AtlasGraph) (5 : Work115AtlasVertex)) := by
  have primitive := PathDerivation.face
    (presentation := work115AtlasFacePresentation) (faceCell 3)
  rw [faceCell_leftBoundary, faceCell_rightBoundary] at primitive
  exact primitive

def work123Face3Local : AtlasDerivation face3Old.path
    (FilledPath.single (work115AtlasReverseEdge 10)) :=
  tailOfLoop (work115AtlasForwardEdge 10) face3Old face3Loop

/-! ## The two fixed globular composites -/

private def face0Suffix : AtlasEdgeChain 4 0 :=
  chain7
    (work115AtlasForwardEdge 9) (work115AtlasReverseEdge 20)
    (work115AtlasReverseEdge 19) (work115AtlasReverseEdge 17)
    (work115AtlasReverseEdge 14) (work115AtlasReverseEdge 11)
    (work115AtlasReverseEdge 2)

/-- First upper move: face `0`, with its fixed right context. -/
def work123UpperStepFace0 :
    PathDerivation work115AtlasFacePresentation
      work123CommonEquator work123UpperIntermediateOne := by
  exact rightWhisker work123Face0Local face0Suffix

private def face7Prefix : AtlasEdgeChain 0 3 :=
  chain2 (work115AtlasForwardEdge 1) (work115AtlasForwardEdge 5)

private def face7Suffix : AtlasEdgeChain 12 0 :=
  chain5
    (work115AtlasReverseEdge 19) (work115AtlasReverseEdge 17)
    (work115AtlasReverseEdge 14) (work115AtlasReverseEdge 11)
    (work115AtlasReverseEdge 2)

/-- Second upper move: face `7`, whiskered on both fixed sides. -/
def work123UpperStepFace7 :
    PathDerivation work115AtlasFacePresentation
      work123UpperIntermediateOne work123UpperIntermediateTwo := by
  exact leftWhisker face7Prefix
    (rightWhisker work123Face7Local face7Suffix)

private def face6Prefix : AtlasEdgeChain 0 2 :=
  .single (work115AtlasForwardEdge 1)

private def face6Suffix : AtlasEdgeChain 11 0 :=
  chain4
    (work115AtlasReverseEdge 17) (work115AtlasReverseEdge 14)
    (work115AtlasReverseEdge 11) (work115AtlasReverseEdge 2)

/-- Third upper move: face `6`, whiskered on both fixed sides. -/
def work123UpperStepFace6 :
    PathDerivation work115AtlasFacePresentation
      work123UpperIntermediateTwo work123UpperIntermediateThree := by
  exact leftWhisker face6Prefix
    (rightWhisker work123Face6Local face6Suffix)

private def face4Prefix : AtlasEdgeChain 0 8 :=
  chain2 (work115AtlasForwardEdge 1) (work115AtlasForwardEdge 6)

private def face4New : AtlasEdgeChain 8 7 :=
  .single (work115AtlasReverseEdge 13)

private def face4Suffix : AtlasEdgeChain 7 0 :=
  chain2 (work115AtlasReverseEdge 11) (work115AtlasReverseEdge 2)

/-- Fourth upper move: face `4`, using the derived tail-to-reverse law. -/
def work123UpperStepFace4 :
    PathDerivation work115AtlasFacePresentation
      work123UpperIntermediateThree work123UpperIntermediateFour := by
  have localDerivation : AtlasDerivation face4Old.path face4New.path :=
    work123Face4Local
  exact leftWhisker face4Prefix
    (rightWhisker localDerivation face4Suffix)

private def face2Loop : AtlasDerivation upperFourChain.path
    (FilledPath.nil (graph := work115AtlasGraph)
      (0 : Work115AtlasVertex)) := by
  have primitive := PathDerivation.face
    (presentation := work115AtlasFacePresentation) (faceCell 2)
  rw [faceCell_leftBoundary, faceCell_rightBoundary] at primitive
  exact primitive

/-- Final upper move: the full face `2` loop collapses to `id₀`. -/
def work123UpperStepFace2 :
    PathDerivation work115AtlasFacePresentation
      work123UpperIntermediateFour work123IdentityPath :=
  face2Loop

/-- The upper composite in the exact face order `[0, 7, 6, 4, 2]`. -/
def work123UpperComposite :
    PathDerivation work115AtlasFacePresentation
      work123CommonEquator work123IdentityPath :=
  .vertical work123UpperStepFace0
    (.vertical work123UpperStepFace7
      (.vertical work123UpperStepFace6
        (.vertical work123UpperStepFace4 work123UpperStepFace2)))

private def face8Prefix : AtlasEdgeChain 0 1 :=
  .single (work115AtlasForwardEdge 0)

private def face8Suffix : AtlasEdgeChain 13 0 :=
  chain6
    (work115AtlasReverseEdge 20) (work115AtlasReverseEdge 19)
    (work115AtlasReverseEdge 17) (work115AtlasReverseEdge 14)
    (work115AtlasReverseEdge 11) (work115AtlasReverseEdge 2)

/-- First lower move: face `8`, whiskered on both fixed sides. -/
def work123LowerStepFace8 :
    PathDerivation work115AtlasFacePresentation
      work123CommonEquator work123LowerIntermediateOne := by
  exact leftWhisker face8Prefix
    (rightWhisker work123Face8Local face8Suffix)

private def face5Prefix : AtlasEdgeChain 0 10 :=
  chain3 (work115AtlasForwardEdge 0) (work115AtlasForwardEdge 4)
    (work115AtlasForwardEdge 12)

private def face5New : AtlasEdgeChain 10 9 :=
  .single (work115AtlasReverseEdge 16)

private def face5Suffix : AtlasEdgeChain 9 0 :=
  chain3 (work115AtlasReverseEdge 14) (work115AtlasReverseEdge 11)
    (work115AtlasReverseEdge 2)

/-- Second lower move: face `5`, using the derived tail-to-reverse law. -/
def work123LowerStepFace5 :
    PathDerivation work115AtlasFacePresentation
      work123LowerIntermediateOne work123LowerIntermediateTwo := by
  have localDerivation : AtlasDerivation face5Old.path face5New.path :=
    work123Face5Local
  exact leftWhisker face5Prefix
    (rightWhisker localDerivation face5Suffix)

private def face3Prefix : AtlasEdgeChain 0 6 :=
  chain2 (work115AtlasForwardEdge 0) (work115AtlasForwardEdge 4)

private def face3New : AtlasEdgeChain 6 5 :=
  .single (work115AtlasReverseEdge 10)

private def face3Suffix : AtlasEdgeChain 5 0 :=
  .single (work115AtlasReverseEdge 2)

/-- Third lower move: face `3`, using the derived tail-to-reverse law. -/
def work123LowerStepFace3 :
    PathDerivation work115AtlasFacePresentation
      work123LowerIntermediateTwo work123LowerIntermediateThree := by
  have localDerivation : AtlasDerivation face3Old.path face3New.path :=
    work123Face3Local
  exact leftWhisker face3Prefix
    (rightWhisker localDerivation face3Suffix)

private def face1Loop : AtlasDerivation lowerThreeChain.path
    (FilledPath.nil (graph := work115AtlasGraph)
      (0 : Work115AtlasVertex)) := by
  have primitive := PathDerivation.face
    (presentation := work115AtlasFacePresentation) (faceCell 1)
  rw [faceCell_leftBoundary, faceCell_rightBoundary] at primitive
  exact primitive

/-- Final lower move: the full face `1` loop collapses to `id₀`. -/
def work123LowerStepFace1 :
    PathDerivation work115AtlasFacePresentation
      work123LowerIntermediateThree work123IdentityPath :=
  face1Loop

/-- The lower composite in the exact face order `[8, 5, 3, 1]`. -/
def work123LowerComposite :
    PathDerivation work115AtlasFacePresentation
      work123CommonEquator work123IdentityPath :=
  .vertical work123LowerStepFace8
    (.vertical work123LowerStepFace5
      (.vertical work123LowerStepFace3 work123LowerStepFace1))

/-! ### One fixed local interchange test -/

/-- A fixed horizontal pair of the actual face-`0` and face-`1` loops. -/
def work123LocalInterchangeSource : FilledPath work115AtlasGraph
    (0 : Work115AtlasVertex) (0 : Work115AtlasVertex) :=
  .append (face0Old.concat face0New.reverse).path lowerThreeChain.path

def work123LocalInterchangeTarget : FilledPath work115AtlasGraph
    (0 : Work115AtlasVertex) (0 : Work115AtlasVertex) :=
  .append work123IdentityPath work123IdentityPath

/-- Collapse face `0` first and face `1` second. -/
def work123LocalInterchangeFace0ThenFace1 :
    PathDerivation work115AtlasFacePresentation
      work123LocalInterchangeSource work123LocalInterchangeTarget :=
  .vertical
    (.horizontal face0Loop (.refl lowerThreeChain.path))
    (.horizontal (.refl work123IdentityPath) face1Loop)

/-- Collapse face `1` first and face `0` second. -/
def work123LocalInterchangeFace1ThenFace0 :
    PathDerivation work115AtlasFacePresentation
      work123LocalInterchangeSource work123LocalInterchangeTarget :=
  .vertical
    (.horizontal (.refl (face0Old.concat face0New.reverse).path) face1Loop)
    (.horizontal face0Loop (.refl work123IdentityPath))

/-- Both fixed interchange orders are separately sound in the path quotient.
`PathDerivation` supplies horizontal and vertical composition but no equality
type for derivation terms, so this deliberately does not assert global
interchange coherence or equality of the two proof-relevant derivations. -/
theorem work123_fixed_local_interchange_quotient_sound :
    (EnvLean.TypedTwoQuotient.compileFilledPathToQuotient
          work115AtlasFacePresentation work123LocalInterchangeSource =
        EnvLean.TypedTwoQuotient.compileFilledPathToQuotient
          work115AtlasFacePresentation work123LocalInterchangeTarget) ∧
      (EnvLean.TypedTwoQuotient.compileFilledPathToQuotient
          work115AtlasFacePresentation work123LocalInterchangeSource =
        EnvLean.TypedTwoQuotient.compileFilledPathToQuotient
          work115AtlasFacePresentation work123LocalInterchangeTarget) :=
  ⟨EnvLean.TypedTwoQuotient.compilePathDerivation_sound
      work123LocalInterchangeFace0ThenFace1,
    EnvLean.TypedTwoQuotient.compilePathDerivation_sound
      work123LocalInterchangeFace1ThenFace0⟩

/-- The upper composite is sound in the actual Work-115 path quotient. -/
theorem work123UpperComposite_quotient_sound :
    EnvLean.TypedTwoQuotient.compileFilledPathToQuotient
        work115AtlasFacePresentation work123CommonEquator =
      EnvLean.TypedTwoQuotient.compileFilledPathToQuotient
        work115AtlasFacePresentation work123IdentityPath :=
  EnvLean.TypedTwoQuotient.compilePathDerivation_sound
    work123UpperComposite

/-- The lower composite is sound in the actual Work-115 path quotient. -/
theorem work123LowerComposite_quotient_sound :
    EnvLean.TypedTwoQuotient.compileFilledPathToQuotient
        work115AtlasFacePresentation work123CommonEquator =
      EnvLean.TypedTwoQuotient.compileFilledPathToQuotient
        work115AtlasFacePresentation work123IdentityPath :=
  EnvLean.TypedTwoQuotient.compilePathDerivation_sound
    work123LowerComposite

/-! ## Exactly one declared bounded three-cell -/

/-- A primitive three-cell type indexed by the two exact parallel composites.
There is deliberately no constructor for arbitrary parallel derivations. -/
inductive DeclaredGlobularThreeCell :
    PathDerivation work115AtlasFacePresentation
        work123CommonEquator work123IdentityPath →
      PathDerivation work115AtlasFacePresentation
        work123CommonEquator work123IdentityPath → Type where
  | boundedAssociahedron : DeclaredGlobularThreeCell
      work123UpperComposite work123LowerComposite

abbrev Work123BoundedThreeCell :=
  DeclaredGlobularThreeCell work123UpperComposite work123LowerComposite

/-- The sole three-cell attached in this bounded construction. -/
def work123BoundedThreeCell : Work123BoundedThreeCell :=
  .boundedAssociahedron

theorem work123BoundedThreeCell_unique
    (cell : Work123BoundedThreeCell) :
    cell = work123BoundedThreeCell := by
  cases cell
  rfl

instance work123BoundedThreeCellUnique : Unique Work123BoundedThreeCell where
  default := work123BoundedThreeCell
  uniq := work123BoundedThreeCell_unique

noncomputable instance work123BoundedThreeCellFintype :
    Fintype Work123BoundedThreeCell :=
  Fintype.ofFinite Work123BoundedThreeCell

theorem work123_declared_three_cell_count :
    Fintype.card Work123BoundedThreeCell = 1 :=
  Fintype.card_unique

/-! ## Face-use shadow of the fixed declaration -/

def work123UpperFaceOrder : List (Fin 9) := [0, 7, 6, 4, 2]

def work123LowerFaceOrder : List (Fin 9) := [8, 5, 3, 1]

def work123FaceMultiplicity (face : Fin 9) : Nat :=
  work123UpperFaceOrder.count face + work123LowerFaceOrder.count face

theorem work123_each_face_used_once :
    ∀ face, work123FaceMultiplicity face = 1 := by
  decide

theorem work123_face_use_total :
    (work123UpperFaceOrder ++ work123LowerFaceOrder).length = 9 := by
  decide

theorem work123_face_orders_nodup_and_disjoint :
    work123UpperFaceOrder.Nodup ∧ work123LowerFaceOrder.Nodup ∧
      List.Disjoint work123UpperFaceOrder work123LowerFaceOrder := by
  simp [work123UpperFaceOrder, work123LowerFaceOrder, List.disjoint_left]

/-! ## The fixed integral cellular shadow -/

abbrev Work123OneChains := Fin 21 → ℤ

abbrev Work123TwoChains := Fin 9 → ℤ

abbrev Work123ThreeChains := ℤ

/-- The current sparse `21 × 9` face-boundary matrix.  Rows are the exact
Work-115 undirected-edge order and columns are faces `0, ..., 8`. -/
def work123D2Matrix : Fin 21 → Fin 9 → ℤ :=
  ![![1, 1, 0, 0, 0, 0, 0, 0, 0],
    ![-1, 0, 1, 0, 0, 0, 0, 0, 0],
    ![0, -1, -1, 0, 0, 0, 0, 0, 0],
    ![1, 0, 0, 0, 0, 0, 0, 0, 1],
    ![0, 1, 0, 0, 0, 0, 0, 0, -1],
    ![-1, 0, 0, 0, 0, 0, 1, 0, 0],
    ![0, 0, 1, 0, 0, 0, -1, 0, 0],
    ![-1, 0, 0, 0, 0, 0, 0, 1, 0],
    ![0, 0, 0, 0, 0, 0, 1, -1, 0],
    ![0, 0, 0, 0, 0, 0, 0, 1, 1],
    ![0, -1, 0, 1, 0, 0, 0, 0, 0],
    ![0, 0, -1, -1, 0, 0, 0, 0, 0],
    ![0, 0, 0, 1, 0, 0, 0, 0, -1],
    ![0, 0, -1, 0, 1, 0, 0, 0, 0],
    ![0, 0, 0, -1, -1, 0, 0, 0, 0],
    ![0, 0, 0, 0, 1, 0, -1, 0, 0],
    ![0, 0, 0, -1, 0, 1, 0, 0, 0],
    ![0, 0, 0, 0, -1, -1, 0, 0, 0],
    ![0, 0, 0, 0, 0, 1, 0, 0, -1],
    ![0, 0, 0, 0, 0, -1, -1, 0, 0],
    ![0, 0, 0, 0, 0, -1, 0, -1, 0]]

def work123D2 (chain : Work123TwoChains) : Work123OneChains :=
  fun edge => ∑ face, work123D2Matrix edge face * chain face

/-- The signed boundary of the one declared three-cell.  Positive entries are
the five upper faces and negative entries the four lower faces. -/
def work123D3Generator : Work123TwoChains :=
  ![1, -1, 1, -1, 1, -1, 1, 1, -1]

def work123D3 (coefficient : Work123ThreeChains) : Work123TwoChains :=
  fun face => coefficient * work123D3Generator face

def work123CompositeFaceSign (face : Fin 9) : ℤ :=
  if face ∈ work123UpperFaceOrder then 1 else -1

theorem work123_d3_sign_matches_composites :
    ∀ face, work123D3Generator face = work123CompositeFaceSign face := by
  decide

theorem work123_d3_absolute_multiplicity :
    ∀ face,
      Int.natAbs (work123D3Generator face) = work123FaceMultiplicity face := by
  decide

def work123D2ColumnSupportSize (face : Fin 9) : Nat :=
  ((Finset.univ : Finset (Fin 21)).filter fun edge =>
    work123D2Matrix edge face ≠ 0).card

/-- The matrix columns retain exactly the four- or five-edge size of the
corresponding literal Work-115 face. -/
theorem work123_d2_column_support_exact :
    ∀ face,
      work123D2ColumnSupportSize face =
        work115AtlasFaceBoundaryLength face := by
  decide

theorem work123_d2_entries_sparse :
    ∀ edge face,
      work123D2Matrix edge face = -1 ∨
        work123D2Matrix edge face = 0 ∨
        work123D2Matrix edge face = 1 := by
  decide

/-- The fixed cellular shadow is a chain complex in degrees three and two. -/
private theorem work123_d2_d3_generator_zero :
    work123D2 work123D3Generator = 0 := by
  decide

theorem work123_d2_d3_zero (coefficient : Work123ThreeChains) :
    work123D2 (work123D3 coefficient) = 0 := by
  funext edge
  have generatorZero := congrFun work123_d2_d3_generator_zero edge
  change (∑ face, work123D2Matrix edge face *
    (coefficient * work123D3Generator face)) = 0
  calc
    _ = coefficient * (∑ face,
        work123D2Matrix edge face * work123D3Generator face) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro face _
      ring
    _ = 0 := by
      change coefficient * work123D2 work123D3Generator edge = 0
      rw [generatorZero]
      simp

@[simp] theorem work123_d3_zero : work123D3 0 = 0 := by
  funext face
  simp [work123D3]

theorem work123_d3_add (left right : ℤ) :
    work123D3 (left + right) = work123D3 left + work123D3 right := by
  funext face
  simp [work123D3, add_mul]

theorem work123_d3_neg (coefficient : ℤ) :
    work123D3 (-coefficient) = -work123D3 coefficient := by
  funext face
  simp [work123D3]

theorem work123_d3_sub (left right : ℤ) :
    work123D3 (left - right) = work123D3 left - work123D3 right := by
  funext face
  simp [work123D3, sub_mul]

/-- A short row proof: the eight displayed rows `0, 1, 3, 5, 7, 10, 13,
16` determine every two-cycle from its face-`0` coefficient. -/
theorem work123_d2_eq_zero_iff_d3_multiple
    (chain : Work123TwoChains) :
    work123D2 chain = 0 ↔ ∃ coefficient, chain = work123D3 coefficient := by
  constructor
  · intro boundaryZero
    have row0 := congrFun boundaryZero (0 : Fin 21)
    have row1 := congrFun boundaryZero (1 : Fin 21)
    have row3 := congrFun boundaryZero (3 : Fin 21)
    have row5 := congrFun boundaryZero (5 : Fin 21)
    have row7 := congrFun boundaryZero (7 : Fin 21)
    have row10 := congrFun boundaryZero (10 : Fin 21)
    have row13 := congrFun boundaryZero (13 : Fin 21)
    have row16 := congrFun boundaryZero (16 : Fin 21)
    simp [work123D2, work123D2Matrix, Fin.sum_univ_succ] at row0
    simp [work123D2, work123D2Matrix, Fin.sum_univ_succ] at row1
    simp [work123D2, work123D2Matrix, Fin.sum_univ_succ] at row3
    simp [work123D2, work123D2Matrix, Fin.sum_univ_succ] at row5
    simp [work123D2, work123D2Matrix, Fin.sum_univ_succ] at row7
    simp [work123D2, work123D2Matrix, Fin.sum_univ_succ] at row10
    simp [work123D2, work123D2Matrix, Fin.sum_univ_succ] at row13
    simp [work123D2, work123D2Matrix, Fin.sum_univ_succ] at row16
    refine ⟨chain 0, ?_⟩
    funext face
    fin_cases face <;>
      simp [work123D3, work123D3Generator] <;> omega
  · rintro ⟨coefficient, rfl⟩
    exact work123_d2_d3_zero coefficient

/-- Coordinate `0` splits `d₃`; in particular the image generator is
primitive and `d₃` is a split injection. -/
def work123D3Retraction (chain : Work123TwoChains) : ℤ := chain 0

@[simp] theorem work123_d3_retraction (coefficient : ℤ) :
    work123D3Retraction (work123D3 coefficient) = coefficient := by
  simp [work123D3Retraction, work123D3, work123D3Generator]

theorem work123_d3_split_injective : Function.Injective work123D3 := by
  intro left right equality
  have retracted := congrArg work123D3Retraction equality
  simpa using retracted

@[simp] theorem work123_d3_generator_primitive_coordinate :
    work123D3Generator 0 = 1 := rfl

abbrev Work123D3Image := Set.range work123D3

/-- The split image is integrally rank one, not merely rationally rank one. -/
def work123D3ImageEquivInt : Work123D3Image ≃ ℤ where
  toFun chain := work123D3Retraction chain.1
  invFun coefficient := ⟨work123D3 coefficient, ⟨coefficient, rfl⟩⟩
  left_inv chain := by
    rcases chain with ⟨chain, ⟨coefficient, rfl⟩⟩
    apply Subtype.ext
    simp
  right_inv coefficient := work123_d3_retraction coefficient

/-- Exactness at degree two: every two-cycle is the boundary of a unique
integer multiple of the single declared three-cell. -/
theorem work123_two_cycles_exactly_d3_image :
    {chain : Work123TwoChains | work123D2 chain = 0} =
      Set.range work123D3 := by
  ext chain
  constructor
  · intro cycle
    rcases (work123_d2_eq_zero_iff_d3_multiple chain).mp cycle with
      ⟨coefficient, equality⟩
    exact ⟨coefficient, equality.symm⟩
  · rintro ⟨coefficient, equality⟩
    exact (work123_d2_eq_zero_iff_d3_multiple chain).mpr
      ⟨coefficient, equality.symm⟩

/-! ### The bounded `H₂` and `H₃` consequences -/

abbrev Work123TwoCycle := {chain : Work123TwoChains // work123D2 chain = 0}

def work123TwoCycleHomologous
    (left right : Work123TwoCycle) : Prop :=
  ∃ coefficient : ℤ, left.1 - right.1 = work123D3 coefficient

private theorem work123TwoCycleHomologous_refl
    (cycle : Work123TwoCycle) : work123TwoCycleHomologous cycle cycle := by
  refine ⟨0, ?_⟩
  rw [work123_d3_zero]
  exact sub_self cycle.1

private theorem work123TwoCycleHomologous_symm
    {left right : Work123TwoCycle}
    (homologous : work123TwoCycleHomologous left right) :
    work123TwoCycleHomologous right left := by
  rcases homologous with ⟨coefficient, equality⟩
  refine ⟨-coefficient, ?_⟩
  rw [work123_d3_neg]
  funext face
  have pointEquality := congrFun equality face
  change left.1 face - right.1 face =
    work123D3 coefficient face at pointEquality
  change right.1 face - left.1 face =
    -(work123D3 coefficient face)
  omega

private theorem work123TwoCycleHomologous_trans
    {first second third : Work123TwoCycle}
    (firstSecond : work123TwoCycleHomologous first second)
    (secondThird : work123TwoCycleHomologous second third) :
    work123TwoCycleHomologous first third := by
  rcases firstSecond with ⟨leftCoefficient, leftEquality⟩
  rcases secondThird with ⟨rightCoefficient, rightEquality⟩
  refine ⟨leftCoefficient + rightCoefficient, ?_⟩
  rw [work123_d3_add]
  funext face
  have leftPoint := congrFun leftEquality face
  have rightPoint := congrFun rightEquality face
  change first.1 face - second.1 face =
    work123D3 leftCoefficient face at leftPoint
  change second.1 face - third.1 face =
    work123D3 rightCoefficient face at rightPoint
  change first.1 face - third.1 face =
    work123D3 leftCoefficient face + work123D3 rightCoefficient face
  omega

def work123TwoCycleSetoid : Setoid Work123TwoCycle where
  r := work123TwoCycleHomologous
  iseqv := ⟨work123TwoCycleHomologous_refl,
    work123TwoCycleHomologous_symm, work123TwoCycleHomologous_trans⟩

abbrev Work123BoundedH2 := Quotient work123TwoCycleSetoid

def work123ZeroTwoCycle : Work123TwoCycle :=
  ⟨0, by
    have boundaryZero := work123_d2_d3_zero 0
    simpa only [work123_d3_zero] using boundaryZero⟩

instance work123BoundedH2Subsingleton : Subsingleton Work123BoundedH2 where
  allEq left right := by
    refine Quotient.inductionOn₂ left right ?_
    intro leftCycle rightCycle
    apply Quotient.sound
    rcases (work123_d2_eq_zero_iff_d3_multiple leftCycle.1).mp
      leftCycle.2 with ⟨leftCoefficient, leftEquality⟩
    rcases (work123_d2_eq_zero_iff_d3_multiple rightCycle.1).mp
      rightCycle.2 with ⟨rightCoefficient, rightEquality⟩
    refine ⟨leftCoefficient - rightCoefficient, ?_⟩
    rw [work123_d3_sub, ← leftEquality, ← rightEquality]

/-- The bounded second homology quotient is killed by the one declared
three-cell. -/
theorem work123_boundedH2_killed (homologyClass : Work123BoundedH2) :
    homologyClass = Quotient.mk work123TwoCycleSetoid work123ZeroTwoCycle :=
  Subsingleton.elim _ _

/-- Since the primitive `d₃` is injective, the bounded third homology is
zero as well. -/
theorem work123_boundedH3_zero (chain : Work123ThreeChains)
    (boundaryZero : work123D3 chain = 0) : chain = 0 := by
  apply work123_d3_split_injective
  simpa using boundaryZero

end EnvLean.BoundedGlobularThreeCell

#print axioms
  EnvLean.BoundedGlobularThreeCell.work123UpperComposite
#print axioms
  EnvLean.BoundedGlobularThreeCell.work123LowerComposite
#print axioms
  EnvLean.BoundedGlobularThreeCell.work123_fixed_local_interchange_quotient_sound
#print axioms
  EnvLean.BoundedGlobularThreeCell.work123BoundedThreeCell
#print axioms
  EnvLean.BoundedGlobularThreeCell.work123_each_face_used_once
#print axioms
  EnvLean.BoundedGlobularThreeCell.work123_d2_d3_zero
#print axioms
  EnvLean.BoundedGlobularThreeCell.work123_d2_eq_zero_iff_d3_multiple
#print axioms
  EnvLean.BoundedGlobularThreeCell.work123D3ImageEquivInt
#print axioms
  EnvLean.BoundedGlobularThreeCell.work123_boundedH2_killed
#print axioms
  EnvLean.BoundedGlobularThreeCell.work123_boundedH3_zero
