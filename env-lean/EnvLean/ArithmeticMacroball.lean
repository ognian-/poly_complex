import EnvLean.GeometricKernelContracts

set_option linter.style.header false

/-!
# Work 80: arithmetic macroballs

This file implements the algebraic and combinatorial part of the arithmetic
macroball model.  The predicate `RegularOrientedSphere` below records concrete
cycle, edge-pairing, incidence, and Euler conditions.  We do **not** prove that
those finite conditions recognize a PL sphere.  The constructors in the final
section therefore receive their regularity as an explicit, named hypothesis.

Geometric orientation and the sign of a polynomial occurrence are deliberately
different types.  Face-centre and interior vertices are likewise disjoint from
semantic vertices, and only semantic vertices enter `semanticPhi`.
-/

namespace EnvLean.ArithmeticMacroball

open EnvLean.GeometricKernelContracts

/-! ## Semantic polygonal boundaries -/

/-- Orientation of an attaching cycle.  This is geometric data, not the
coefficient sign stored by `GeometricKernelContracts.Orientation`. -/
inductive GeometricOrientation where
  | forward
  | backward
deriving DecidableEq, Repr

def GeometricOrientation.reverse : GeometricOrientation → GeometricOrientation
  | .forward => .backward
  | .backward => .forward

@[simp] theorem GeometricOrientation.reverse_reverse
    (orientation : GeometricOrientation) :
    orientation.reverse.reverse = orientation := by
  cases orientation <;> rfl

/-- A semantic vertex has a combinatorial name and one frozen arithmetic
label.  Mesh-only vertices use different types below. -/
structure SemanticVertex where
  name : Nat
  label : SemanticAtomicLabel
deriving DecidableEq, Repr

/-- A polygon is stored by its oriented cyclic attaching word.  Regularity
conditions on that word belong to `RegularOrientedSphere`, not to this raw
syntax. -/
structure OrientedPolygon where
  faceName : Nat
  vertices : List SemanticVertex
  orientation : GeometricOrientation
deriving DecidableEq, Repr

/-- Raw semantic boundary syntax.  Its face order is presentation data and is
not used as an arithmetic sign. -/
structure RawSemanticBoundary where
  faces : List OrientedPolygon
deriving DecidableEq, Repr

def cyclicEdges {α : Type} (vertices : List α) : List (α × α) :=
  List.zipWith (fun left right => (left, right)) vertices (vertices.rotate 1)

def polygonEdges (polygon : OrientedPolygon) : List (SemanticVertex × SemanticVertex) :=
  match polygon.orientation with
  | .forward => cyclicEdges polygon.vertices
  | .backward => (cyclicEdges polygon.vertices).map fun edge => (edge.2, edge.1)

def boundaryEdges (boundary : RawSemanticBoundary) :
    List (SemanticVertex × SemanticVertex) :=
  boundary.faces.flatMap polygonEdges

def boundaryVertices (boundary : RawSemanticBoundary) : List SemanticVertex :=
  boundary.faces.flatMap OrientedPolygon.vertices

def faceCode (polygon : OrientedPolygon) : GeometricOrientation × List Nat :=
  (polygon.orientation, polygon.vertices.map SemanticVertex.name)

/-- Positive rotation is the admitted equivalence on attaching cycles.
Reversal is deliberately absent. -/
def PositiveRotationEquivalent (left right : OrientedPolygon) : Prop :=
  left.faceName = right.faceName ∧
    left.orientation = right.orientation ∧
      ∃ offset : Nat, right.vertices = left.vertices.rotate offset

def unorientedEdgeCode (edge : SemanticVertex × SemanticVertex) : Nat × Nat :=
  (min edge.1.name edge.2.name, max edge.1.name edge.2.name)

def vertexNames (boundary : RawSemanticBoundary) : Finset Nat :=
  (boundaryVertices boundary |>.map SemanticVertex.name).toFinset

def edgeNames (boundary : RawSemanticBoundary) : Finset (Nat × Nat) :=
  (boundaryEdges boundary |>.map unorientedEdgeCode).toFinset

/-- There is no larger ambient vertex table: the vertex universe is exactly
the set of names occurring in boundary cycles.  This equivalence makes the
no-unused-vertex convention explicit. -/
def NoUnusedNamedVertices (boundary : RawSemanticBoundary) : Prop :=
  ∀ name, name ∈ vertexNames boundary ↔
    ∃ face ∈ boundary.faces, ∃ vertex ∈ face.vertices, vertex.name = name

/-- Vertices carrying the same combinatorial name must carry the same semantic
label everywhere on the boundary. -/
def LabelsConsistent (boundary : RawSemanticBoundary) : Prop :=
  ∀ v ∈ boundaryVertices boundary, ∀ w ∈ boundaryVertices boundary,
    v.name = w.name → v.label = w.label

/-- Each directed edge occurs once and its reverse occurs once.  This is the
finite oriented pseudomanifold check used here; no PL-recognition theorem is
derived from it. -/
def OppositelyPairedEdges (boundary : RawSemanticBoundary) : Prop :=
  ∀ edge ∈ boundaryEdges boundary,
    (boundaryEdges boundary).count edge = 1 ∧
      (boundaryEdges boundary).count (edge.2, edge.1) = 1

/-- Two face positions are adjacent when their polygons share an unoriented
edge. -/
def FaceAdjacent (boundary : RawSemanticBoundary)
    (left right : Fin boundary.faces.length) : Prop :=
  ∃ leftEdge ∈ polygonEdges (boundary.faces.get left),
    ∃ rightEdge ∈ polygonEdges (boundary.faces.get right),
      unorientedEdgeCode leftEdge = unorientedEdgeCode rightEdge

/-- Connectedness of the face-incidence graph. -/
def FaceIncidenceConnected (boundary : RawSemanticBoundary) : Prop :=
  ∀ left right : Fin boundary.faces.length,
    Relation.ReflTransGen (FaceAdjacent boundary) left right

def VertexAdjacent (boundary : RawSemanticBoundary) (left right : Nat) : Prop :=
  ∃ edge ∈ boundaryEdges boundary,
    (edge.1.name = left ∧ edge.2.name = right) ∨
      (edge.1.name = right ∧ edge.2.name = left)

def OneSkeletonConnected (boundary : RawSemanticBoundary) : Prop :=
  ∀ left ∈ vertexNames boundary, ∀ right ∈ vertexNames boundary,
    Relation.ReflTransGen (VertexAdjacent boundary) left right

/-- Rotation or reversal does not create a new underlying face. -/
def SameUnderlyingCycle (left right : List Nat) : Prop :=
  ∃ offset : Nat,
    right = left.rotate offset ∨ right = left.reverse.rotate offset

def NoDuplicateUnderlyingFaces (boundary : RawSemanticBoundary) : Prop :=
  ∀ left right : Fin boundary.faces.length,
    SameUnderlyingCycle
        ((boundary.faces.get left).vertices.map SemanticVertex.name)
        ((boundary.faces.get right).vertices.map SemanticVertex.name) →
      left = right

def faceNameSet (polygon : OrientedPolygon) : Finset Nat :=
  (polygon.vertices.map SemanticVertex.name).toFinset

def edgeNameSet (edge : SemanticVertex × SemanticVertex) : Finset Nat :=
  {edge.1.name, edge.2.name}

/-- Distinct faces may meet in nothing, one vertex, or exactly the two
endpoints of a whole edge appearing in each attaching cycle. -/
def RegularFaceIntersection (left right : OrientedPolygon) : Prop :=
  let common := faceNameSet left ∩ faceNameSet right
  common.card ≤ 2 ∧
    (common.card = 2 →
      ∃ leftEdge ∈ polygonEdges left, ∃ rightEdge ∈ polygonEdges right,
        edgeNameSet leftEdge = common ∧ edgeNameSet rightEdge = common)

def PairwiseRegularFaceIntersections (boundary : RawSemanticBoundary) : Prop :=
  ∀ left right : Fin boundary.faces.length, left ≠ right →
    RegularFaceIntersection (boundary.faces.get left) (boundary.faces.get right)

/-- An edge in the link of `centre` records two neighbours consecutive around
that vertex in one polygonal attaching cycle. -/
def VertexLinkArc (boundary : RawSemanticBoundary) (centre left right : Nat) : Prop :=
  ∃ face ∈ boundary.faces, ∃ rotated : List SemanticVertex,
    rotated ∈ (List.range face.vertices.length).map face.vertices.rotate ∧
      ∃ leftVertex centreVertex rightVertex tail,
        rotated = leftVertex :: centreVertex :: rightVertex :: tail ∧
          leftVertex.name = left ∧ centreVertex.name = centre ∧
            rightVertex.name = right

def VertexLinkAdjacent (boundary : RawSemanticBoundary) (centre left right : Nat) : Prop :=
  VertexLinkArc boundary centre left right ∨
    VertexLinkArc boundary centre right left

def IsLinkVertex (boundary : RawSemanticBoundary) (centre neighbour : Nat) : Prop :=
  ∃ other, VertexLinkAdjacent boundary centre neighbour other ∨
    VertexLinkAdjacent boundary centre other neighbour

/-- The link graph is nonempty, every one of its vertices has exactly two
distinct neighbours, and it is connected: an explicit "one cycle" contract. -/
def VertexLinkIsOneCycle (boundary : RawSemanticBoundary) (centre : Nat) : Prop :=
  (∃ neighbour, IsLinkVertex boundary centre neighbour) ∧
    (∀ neighbour, IsLinkVertex boundary centre neighbour →
      ∃ first second,
        first ≠ second ∧
          VertexLinkAdjacent boundary centre neighbour first ∧
          VertexLinkAdjacent boundary centre neighbour second ∧
          ∀ candidate, VertexLinkAdjacent boundary centre neighbour candidate →
            candidate = first ∨ candidate = second) ∧
    ∀ left right,
      IsLinkVertex boundary centre left → IsLinkVertex boundary centre right →
        Relation.ReflTransGen (VertexLinkAdjacent boundary centre) left right

def EveryVertexLinkIsOneCycle (boundary : RawSemanticBoundary) : Prop :=
  ∀ name ∈ vertexNames boundary, VertexLinkIsOneCycle boundary name

/-- Explicit finite evidence used by Work 80.  It is intentionally named as a
predicate rather than packaged as a theorem that the carrier is a PL sphere. -/
def RegularOrientedSphere (boundary : RawSemanticBoundary) : Prop :=
  boundary.faces ≠ [] ∧
    (∀ face ∈ boundary.faces,
      3 ≤ face.vertices.length ∧
        (face.vertices.map SemanticVertex.name).Nodup) ∧
    (boundary.faces.map OrientedPolygon.faceName).Nodup ∧
    NoUnusedNamedVertices boundary ∧
    NoDuplicateUnderlyingFaces boundary ∧
    PairwiseRegularFaceIntersections boundary ∧
    LabelsConsistent boundary ∧
    OppositelyPairedEdges boundary ∧
    OneSkeletonConnected boundary ∧
    FaceIncidenceConnected boundary ∧
    EveryVertexLinkIsOneCycle boundary ∧
    (vertexNames boundary).card + boundary.faces.length =
      (edgeNames boundary).card + 2

/-- A semantic sphere is raw cyclic data together with explicit regularity
evidence. -/
structure SemanticSphere where
  boundary : RawSemanticBoundary
  regular : RegularOrientedSphere boundary

/-! ## Tagged face-centre star triangulation -/

/-- The boundary triangulation may add face centres, but they cannot be
mistaken for semantic vertices. -/
inductive BoundaryVertex where
  | semantic (vertex : SemanticVertex)
  | faceCentre (faceName : Nat)
deriving DecidableEq, Repr

/-- An interior mesh vertex is a third, disjoint sort. -/
inductive MeshVertex where
  | boundary (vertex : BoundaryVertex)
  | interior (index : Nat)
deriving DecidableEq, Repr

structure OrientedTriangle where
  first : BoundaryVertex
  second : BoundaryVertex
  third : BoundaryVertex
  orientation : GeometricOrientation
deriving DecidableEq, Repr

def starFace (polygon : OrientedPolygon) : List OrientedTriangle :=
  (cyclicEdges polygon.vertices).map fun edge =>
    { first := .semantic edge.1
      second := .semantic edge.2
      third := .faceCentre polygon.faceName
      orientation := polygon.orientation }

/-- `tau` is the local face-centre star, applied independently to every
semantic macroface. -/
def tau (boundary : RawSemanticBoundary) : List OrientedTriangle :=
  boundary.faces.flatMap starFace

def mapPolygon (f : SemanticVertex → SemanticVertex)
    (polygon : OrientedPolygon) : OrientedPolygon :=
  { vertices := polygon.vertices.map f
    faceName := polygon.faceName
    orientation := polygon.orientation }

def renamePolygon (faceMap : Nat → Nat)
    (vertexMap : SemanticVertex → SemanticVertex)
    (polygon : OrientedPolygon) : OrientedPolygon :=
  { faceName := faceMap polygon.faceName
    vertices := polygon.vertices.map vertexMap
    orientation := polygon.orientation }

def mapBoundary (f : SemanticVertex → SemanticVertex)
    (boundary : RawSemanticBoundary) : RawSemanticBoundary :=
  { faces := boundary.faces.map (mapPolygon f) }

def mapBoundaryVertex (f : SemanticVertex → SemanticVertex) :
    BoundaryVertex → BoundaryVertex
  | .semantic vertex => .semantic (f vertex)
  | .faceCentre faceName => .faceCentre faceName

def mapTriangle (f : SemanticVertex → SemanticVertex)
    (triangle : OrientedTriangle) : OrientedTriangle :=
  { first := mapBoundaryVertex f triangle.first
    second := mapBoundaryVertex f triangle.second
    third := mapBoundaryVertex f triangle.third
    orientation := triangle.orientation }

def renameBoundary (faceMap : Nat → Nat)
    (vertexMap : SemanticVertex → SemanticVertex)
    (boundary : RawSemanticBoundary) : RawSemanticBoundary :=
  { faces := boundary.faces.map (renamePolygon faceMap vertexMap) }

def renameBoundaryVertex (faceMap : Nat → Nat)
    (vertexMap : SemanticVertex → SemanticVertex) :
    BoundaryVertex → BoundaryVertex
  | .semantic vertex => .semantic (vertexMap vertex)
  | .faceCentre faceName => .faceCentre (faceMap faceName)

def renameTriangle (faceMap : Nat → Nat)
    (vertexMap : SemanticVertex → SemanticVertex)
    (triangle : OrientedTriangle) : OrientedTriangle :=
  { first := renameBoundaryVertex faceMap vertexMap triangle.first
    second := renameBoundaryVertex faceMap vertexMap triangle.second
    third := renameBoundaryVertex faceMap vertexMap triangle.third
    orientation := triangle.orientation }

theorem zipWith_pair_map {α β : Type} (f : α → β)
    (left right : List α) :
    List.zipWith (fun x y => (x, y)) (left.map f) (right.map f) =
      (List.zipWith (fun x y => (x, y)) left right).map fun edge =>
        (f edge.1, f edge.2) := by
  induction left generalizing right with
  | nil => simp
  | cons first rest inductionHypothesis =>
      cases right with
      | nil => simp
      | cons second right =>
          simp [inductionHypothesis]

theorem cyclicEdges_map {α β : Type} (f : α → β) (vertices : List α) :
    cyclicEdges (vertices.map f) =
      (cyclicEdges vertices).map fun edge => (f edge.1, f edge.2) := by
  unfold cyclicEdges
  rw [← List.map_rotate]
  exact zipWith_pair_map f vertices (vertices.rotate 1)

theorem cyclicEdges_rotate {α : Type} (vertices : List α) (offset : Nat) :
    cyclicEdges (vertices.rotate offset) =
      (cyclicEdges vertices).rotate offset := by
  simp [cyclicEdges, List.zipWith_rotate_distrib, List.rotate_rotate,
    Nat.add_comm]

theorem starFace_natural (f : SemanticVertex → SemanticVertex)
    (polygon : OrientedPolygon) :
    starFace (mapPolygon f polygon) =
      (starFace polygon).map (mapTriangle f) := by
  simp only [starFace, mapPolygon, cyclicEdges_map, List.map_map]
  rfl

theorem starFace_rename (faceMap : Nat → Nat)
    (vertexMap : SemanticVertex → SemanticVertex)
    (polygon : OrientedPolygon) :
    starFace (renamePolygon faceMap vertexMap polygon) =
      (starFace polygon).map (renameTriangle faceMap vertexMap) := by
  simp only [starFace, renamePolygon, cyclicEdges_map, List.map_map]
  rfl

/-- Naturality of the tagged star under any vertex map that leaves face
positions fixed.  Label preservation is a separate arithmetic condition. -/
theorem tau_natural (f : SemanticVertex → SemanticVertex)
    (boundary : RawSemanticBoundary) :
    tau (mapBoundary f boundary) = (tau boundary).map (mapTriangle f) := by
  change (boundary.faces.map (mapPolygon f)).flatMap starFace =
    (boundary.faces.flatMap starFace).map (mapTriangle f)
  induction boundary.faces with
  | nil => rfl
  | cons polygon polygons inductionHypothesis =>
      simp only [List.map_cons, List.flatMap_cons, List.map_append,
        starFace_natural, inductionHypothesis]

theorem tau_rename (faceMap : Nat → Nat)
    (vertexMap : SemanticVertex → SemanticVertex)
    (boundary : RawSemanticBoundary) :
    tau (renameBoundary faceMap vertexMap boundary) =
      (tau boundary).map (renameTriangle faceMap vertexMap) := by
  change (boundary.faces.map (renamePolygon faceMap vertexMap)).flatMap starFace =
    (boundary.faces.flatMap starFace).map (renameTriangle faceMap vertexMap)
  induction boundary.faces with
  | nil => rfl
  | cons polygon polygons inductionHypothesis =>
      simp only [List.map_cons, List.flatMap_cons, List.map_append,
        starFace_rename, inductionHypothesis]

/-- Prefixing a context preserves the old tagged stars literally as the
second list segment; no face centre is retagged. -/
theorem tau_prefix (before after : List OrientedPolygon) :
    tau { faces := before ++ after } =
      tau { faces := before } ++ tau { faces := after } := by
  simp [tau, List.flatMap_append]

/-- Inserting one face has an exact unchanged-context decomposition. -/
theorem tau_insert (before after : List OrientedPolygon)
    (polygon : OrientedPolygon) :
    tau { faces := before ++ polygon :: after } =
      tau { faces := before } ++ starFace polygon ++ tau { faces := after } := by
  simp [tau, List.flatMap_append, List.append_assoc]

/-- Reordering the face list only permutes complete tagged stars.  Since a
centre carries a stable face name, the triangles themselves are unchanged. -/
theorem tau_facePermutation {left right : RawSemanticBoundary}
    (permutation : left.faces.Perm right.faces) :
    (tau left).Perm (tau right) := by
  exact permutation.flatMap fun _ _ => .refl _

theorem starFace_positiveRotation {left right : OrientedPolygon}
    (rotation : PositiveRotationEquivalent left right) :
    (starFace left).Perm (starFace right) := by
  rcases left with ⟨leftFaceName, leftVertices, leftOrientation⟩
  rcases right with ⟨rightFaceName, rightVertices, rightOrientation⟩
  rcases rotation with
    ⟨faceNameEquality, orientationEquality, offset, verticesEquality⟩
  change leftFaceName = rightFaceName at faceNameEquality
  change leftOrientation = rightOrientation at orientationEquality
  change rightVertices = leftVertices.rotate offset at verticesEquality
  subst rightFaceName
  subst rightOrientation
  subst rightVertices
  simp only [starFace, cyclicEdges_rotate, List.map_rotate]
  exact (List.rotate_perm _ offset).symm

theorem flatMap_starFace_forall₂
    {left right : List OrientedPolygon}
    (rotations : List.Forall₂ PositiveRotationEquivalent left right) :
    (left.flatMap starFace).Perm (right.flatMap starFace) := by
  induction rotations with
  | nil => exact .refl []
  | cons rotation rotations inductionHypothesis =>
      exact (starFace_positiveRotation rotation).append inductionHypothesis

/-- An admitted oriented semantic isomorphism has independent vertex and face
bijections, preserves labels, and matches oriented cycles up to positive
rotation after a possible face-list permutation. -/
structure OrientedSemanticIso
    (left right : RawSemanticBoundary) where
  vertexEquiv : SemanticVertex ≃ SemanticVertex
  faceEquiv : Nat ≃ Nat
  vertex_labels_preserved :
    ∀ vertex, (vertexEquiv vertex).label = vertex.label
  reorderedRightFaces : List OrientedPolygon
  rightFacesPermutation : reorderedRightFaces.Perm right.faces
  faceRotations :
    List.Forall₂ PositiveRotationEquivalent
      (left.faces.map (renamePolygon faceEquiv vertexEquiv))
      reorderedRightFaces

theorem OrientedSemanticIso.tau_renamed_equivariant
    {left right : RawSemanticBoundary}
    (isomorphism : OrientedSemanticIso left right) :
    (tau (renameBoundary isomorphism.faceEquiv
      isomorphism.vertexEquiv left)).Perm (tau right) := by
  apply (flatMap_starFace_forall₂ isomorphism.faceRotations).trans
  exact isomorphism.rightFacesPermutation.flatMap fun _ _ => .refl _

theorem OrientedSemanticIso.tau_equivariant
    {left right : RawSemanticBoundary}
    (isomorphism : OrientedSemanticIso left right) :
    ((tau left).map (renameTriangle isomorphism.faceEquiv
      isomorphism.vertexEquiv)).Perm (tau right) := by
  rw [← tau_rename]
  exact isomorphism.tau_renamed_equivariant

/-- A concrete sparse, nonmonotone renaming used to ensure no proof relies on
numeric order. -/
def sparseNonmonotoneName (name : Nat) : Nat :=
  if name = 0 then 100 else if name = 100 then 0 else name

def sparseNonmonotoneVertex (vertex : SemanticVertex) : SemanticVertex :=
  { name := sparseNonmonotoneName vertex.name
    label := vertex.label }

theorem sparseNonmonotoneName_values :
    sparseNonmonotoneName 0 = 100 ∧ sparseNonmonotoneName 1 = 1 := by
  decide

theorem tau_sparse_nonmonotone_rename (boundary : RawSemanticBoundary) :
    tau (renameBoundary sparseNonmonotoneName sparseNonmonotoneVertex boundary) =
      (tau boundary).map
        (renameTriangle sparseNonmonotoneName sparseNonmonotoneVertex) := by
  exact tau_rename sparseNonmonotoneName sparseNonmonotoneVertex boundary

/-! ## The canonical cone mesh and its boundary contract -/

structure ConeTetrahedron where
  boundaryTriangle : OrientedTriangle
  apex : Nat
deriving DecidableEq, Repr

structure TetrahedralMesh where
  boundaryTriangles : List OrientedTriangle
  tetrahedra : List ConeTetrahedron
deriving DecidableEq, Repr

/-- Cone every boundary triangle to one typed interior apex. -/
def canonicalConeMesh (boundary : RawSemanticBoundary) : TetrahedralMesh :=
  { boundaryTriangles := tau boundary
    tetrahedra := (tau boundary).map fun triangle =>
      { boundaryTriangle := triangle, apex := 0 } }

@[simp] theorem canonicalConeMesh_boundary (boundary : RawSemanticBoundary) :
    (canonicalConeMesh boundary).boundaryTriangles = tau boundary := by
  rfl

theorem starFace_ne_nil_of_three (polygon : OrientedPolygon)
    (lengthAtLeastThree : 3 ≤ polygon.vertices.length) :
    starFace polygon ≠ [] := by
  cases verticesEquality : polygon.vertices with
  | nil => simp [verticesEquality] at lengthAtLeastThree
  | cons first rest =>
      cases rest <;> simp [starFace, cyclicEdges, verticesEquality]

theorem tau_ne_nil_of_regular (sphere : SemanticSphere) :
    tau sphere.boundary ≠ [] := by
  have facesNonempty : sphere.boundary.faces ≠ [] := sphere.regular.1
  cases facesEquality : sphere.boundary.faces with
  | nil => exact (facesNonempty facesEquality).elim
  | cons polygon polygons =>
      have polygonLength : 3 ≤ polygon.vertices.length :=
        (sphere.regular.2.1 polygon (by simp [facesEquality])).1
      have starNonempty := starFace_ne_nil_of_three polygon polygonLength
      simp only [tau, facesEquality, List.flatMap_cons]
      cases starEquality : starFace polygon with
      | nil => exact (starNonempty starEquality).elim
      | cons triangle triangles => simp

/-- The adversarial empty mesh used to show that carrier evidence alone cannot
forge a constructed macroball. -/
def emptyTetrahedralMesh : TetrahedralMesh :=
  { boundaryTriangles := []
    tetrahedra := [] }

theorem emptyMesh_ne_canonicalCone (sphere : SemanticSphere) :
    emptyTetrahedralMesh ≠ canonicalConeMesh sphere.boundary := by
  intro meshEquality
  have tetrahedraEquality :=
    congrArg TetrahedralMesh.tetrahedra meshEquality
  cases tauEquality : tau sphere.boundary with
  | nil => exact tau_ne_nil_of_regular sphere tauEquality
  | cons triangle triangles =>
      simp [emptyTetrahedralMesh, canonicalConeMesh, tauEquality] at tetrahedraEquality

/-- A constructed macroball carries a semantic sphere and its literal
canonical cone mesh.  Arbitrary carrier evidence cannot replace this exact
construction equality. -/
structure ConstructedMacroball (Evidence : TetrahedralMesh → Prop) where
  semanticSphere : SemanticSphere
  mesh : TetrahedralMesh
  constructionContract : mesh = canonicalConeMesh semanticSphere.boundary
  evidence : Evidence mesh

theorem ConstructedMacroball.boundaryContract
    {Evidence : TetrahedralMesh → Prop}
    (macroball : ConstructedMacroball Evidence) :
    macroball.mesh.boundaryTriangles = tau macroball.semanticSphere.boundary := by
  rw [macroball.constructionContract]
  rfl

theorem ConstructedMacroball.mesh_ne_empty
    {Evidence : TetrahedralMesh → Prop}
    (macroball : ConstructedMacroball Evidence) :
    macroball.mesh ≠ emptyTetrahedralMesh := by
  intro meshEmpty
  apply emptyMesh_ne_canonicalCone macroball.semanticSphere
  exact meshEmpty.symm.trans macroball.constructionContract

/-- Even the vacuous predicate `True` cannot forge the empty carrier. -/
theorem no_empty_forged_macroball :
    ¬ ∃ macroball : ConstructedMacroball (fun _ => True),
      macroball.mesh = emptyTetrahedralMesh := by
  rintro ⟨macroball, meshEmpty⟩
  exact macroball.mesh_ne_empty meshEmpty

def canonicalConeMacroball (sphere : SemanticSphere)
    (Evidence : TetrahedralMesh → Prop)
    (coneEvidence : Evidence (canonicalConeMesh sphere.boundary)) :
    ConstructedMacroball Evidence :=
  { semanticSphere := sphere
    mesh := canonicalConeMesh sphere.boundary
    constructionContract := rfl
    evidence := coneEvidence }

/-! ## Frozen semantic evaluator and separate mesh diagnostic -/

def polygonLabels (polygon : OrientedPolygon) : List SemanticAtomicLabel :=
  polygon.vertices.map SemanticVertex.label

/-- The original arithmetic contribution of a semantic macroface is literally
the product of its semantic vertex labels. -/
noncomputable def facePolynomial (polygon : OrientedPolygon) :
    SemanticPolynomial :=
  semanticVertexProduct (polygonLabels polygon)

/-- The frozen semantic evaluator sums original polygonal face products. -/
noncomputable def semanticPhi (boundary : RawSemanticBoundary) :
    SemanticPolynomial :=
  (boundary.faces.map facePolynomial).sum

noncomputable def spherePhi (sphere : SemanticSphere) : SemanticPolynomial :=
  semanticPhi sphere.boundary

/-- Face centres and interior vertices are arithmetically inert.  The policy is
typed, so it cannot alter the labels stored at semantic vertices. -/
def meshVertexLabel : MeshVertex → SemanticAtomicLabel
  | .boundary (.semantic vertex) => vertex.label
  | .boundary (.faceCentre _) => .one
  | .interior _ => .one

def boundaryVertexLabel : BoundaryVertex → SemanticAtomicLabel
  | .semantic vertex => vertex.label
  | .faceCentre _ => .one

noncomputable def triangleDiagnostic (triangle : OrientedTriangle) :
    SemanticPolynomial :=
  semanticVertexProduct
    [boundaryVertexLabel triangle.first,
      boundaryVertexLabel triangle.second,
      boundaryVertexLabel triangle.third]

/-- A wrapper gives the fine diagnostic a codomain distinct from the theorem
invariant.  It therefore cannot be substituted into semantic statements by
definitional equality or an accidental shared type. -/
structure MeshPhiDiagnostic where
  value : SemanticPolynomial

/-- This diagnostic evaluates the fine boundary triangles.  It is deliberately
not called the semantic invariant and no equality with `semanticPhi` is
asserted. -/
noncomputable def meshPhi (mesh : TetrahedralMesh) : MeshPhiDiagnostic :=
  { value := (mesh.boundaryTriangles.map triangleDiagnostic).sum }

noncomputable def macroballPhi {Evidence : TetrahedralMesh → Prop}
    (macroball : ConstructedMacroball Evidence) : SemanticPolynomial :=
  spherePhi macroball.semanticSphere

noncomputable def arithmeticEvaluation (Evidence : TetrahedralMesh → Prop) :
    SemanticEvaluationContract (ConstructedMacroball Evidence)
      RawSemanticBoundary MeshPhiDiagnostic :=
  { macroProjection := fun macroball => macroball.semanticSphere.boundary
    semanticEvaluation := semanticPhi
    fineMeshDiagnostic := fun macroball => meshPhi macroball.mesh }

theorem arithmeticEvaluation_semanticPhi
    {Evidence : TetrahedralMesh → Prop}
    (macroball : ConstructedMacroball Evidence) :
    (arithmeticEvaluation Evidence).semanticPhi macroball =
      macroballPhi macroball := by
  rfl

theorem arithmeticEvaluation_meshPhi
    {Evidence : TetrahedralMesh → Prop}
    (macroball : ConstructedMacroball Evidence) :
    (arithmeticEvaluation Evidence).meshPhi macroball = meshPhi macroball.mesh := by
  rfl

/-! ## Raw occurrences and the exact collection identity -/

/-- A list-level occurrence keeps atom order long enough to state a canonical
constructor.  `toOccurrence` forgets only that order by converting it to a
multiset. -/
structure RawSignedOccurrence where
  sign : Orientation
  atoms : List SemanticVariable
deriving DecidableEq, Repr

def RawSignedOccurrence.toOccurrence (occurrence : RawSignedOccurrence) :
    SemanticSignedOccurrence :=
  { orientation := occurrence.sign
    atoms := occurrence.atoms }

def RawSignedOccurrence.negate (occurrence : RawSignedOccurrence) :
    RawSignedOccurrence :=
  { sign := occurrence.sign.reverse
    atoms := occurrence.atoms }

def RawSignedOccurrence.prepend (atom : SemanticVariable)
    (occurrence : RawSignedOccurrence) : RawSignedOccurrence :=
  { sign := occurrence.sign
    atoms := atom :: occurrence.atoms }

noncomputable def rawOccurrencePolynomial (occurrence : RawSignedOccurrence) :
    SemanticPolynomial :=
  semanticOccurrencePolynomial occurrence.toOccurrence

@[simp] theorem rawOccurrencePolynomial_positive_nil :
    rawOccurrencePolynomial { sign := .positive, atoms := [] } = 1 := by
  simp [rawOccurrencePolynomial, RawSignedOccurrence.toOccurrence,
    semanticOccurrencePolynomial, SignedOccurrence.polynomial,
    SignedOccurrence.monomial, Orientation.coefficient]

@[simp] theorem rawOccurrencePolynomial_negate
    (occurrence : RawSignedOccurrence) :
    rawOccurrencePolynomial occurrence.negate =
      -rawOccurrencePolynomial occurrence := by
  cases occurrence with
  | mk sign atoms =>
      cases sign <;>
        simp [rawOccurrencePolynomial, RawSignedOccurrence.negate,
          RawSignedOccurrence.toOccurrence, semanticOccurrencePolynomial,
          SignedOccurrence.polynomial, SignedOccurrence.monomial,
          Orientation.reverse, Orientation.coefficient]

@[simp] theorem rawOccurrencePolynomial_prepend
    (atom : SemanticVariable) (occurrence : RawSignedOccurrence) :
    rawOccurrencePolynomial (occurrence.prepend atom) =
      MvPolynomial.X atom * rawOccurrencePolynomial occurrence := by
  cases occurrence with
  | mk sign atoms =>
      cases sign <;>
        simp [rawOccurrencePolynomial, RawSignedOccurrence.prepend,
          RawSignedOccurrence.toOccurrence, semanticOccurrencePolynomial,
          SignedOccurrence.polynomial, SignedOccurrence.monomial,
          Orientation.coefficient, mul_left_comm]

/-- Normalize one product face.  A semantic zero discards the face; one is
inert; minus one flips the occurrence sign; a variable is retained. -/
def occurrenceFromLabels :
    List SemanticAtomicLabel → Option RawSignedOccurrence
  | [] => some { sign := .positive, atoms := [] }
  | .zero :: _ => none
  | .one :: labels => occurrenceFromLabels labels
  | .negOne :: labels =>
      (occurrenceFromLabels labels).map RawSignedOccurrence.negate
  | .variable atom :: labels =>
      (occurrenceFromLabels labels).map
        (RawSignedOccurrence.prepend atom)

noncomputable def optionalOccurrencePolynomial :
    Option RawSignedOccurrence → SemanticPolynomial
  | none => 0
  | some occurrence => rawOccurrencePolynomial occurrence

@[simp] theorem optionalOccurrencePolynomial_map_negate
    (occurrence : Option RawSignedOccurrence) :
    optionalOccurrencePolynomial
        (occurrence.map RawSignedOccurrence.negate) =
      -optionalOccurrencePolynomial occurrence := by
  cases occurrence <;> simp [optionalOccurrencePolynomial]

@[simp] theorem optionalOccurrencePolynomial_map_prepend
    (atom : SemanticVariable) (occurrence : Option RawSignedOccurrence) :
    optionalOccurrencePolynomial
        (occurrence.map (RawSignedOccurrence.prepend atom)) =
      MvPolynomial.X atom * optionalOccurrencePolynomial occurrence := by
  cases occurrence <;> simp [optionalOccurrencePolynomial]

/-- Exact face-level normalization theorem. -/
theorem occurrenceFromLabels_polynomial
    (labels : List SemanticAtomicLabel) :
    optionalOccurrencePolynomial (occurrenceFromLabels labels) =
      semanticVertexProduct labels := by
  induction labels with
  | nil => simp [occurrenceFromLabels, optionalOccurrencePolynomial,
      semanticVertexProduct]
  | cons label labels inductionHypothesis =>
      cases label
      · simp [occurrenceFromLabels, optionalOccurrencePolynomial,
          semanticVertexProduct, AtomicLabel.polynomial]
      · simpa [occurrenceFromLabels, semanticVertexProduct,
          AtomicLabel.polynomial] using inductionHypothesis
      · rw [occurrenceFromLabels, optionalOccurrencePolynomial_map_negate,
          inductionHypothesis]
        simp [semanticVertexProduct, AtomicLabel.polynomial]
      · rw [occurrenceFromLabels, optionalOccurrencePolynomial_map_prepend,
          inductionHypothesis]
        rfl

def faceOccurrence (polygon : OrientedPolygon) : Option RawSignedOccurrence :=
  occurrenceFromLabels (polygonLabels polygon)

/-- Raw occurrence list.  Cancellation is not performed here. -/
def occurrenceList (boundary : RawSemanticBoundary) :
    List RawSignedOccurrence :=
  boundary.faces.filterMap faceOccurrence

/-- The companion bag forgets face ordering but still does not cancel equal
opposite occurrences. -/
def occurrenceBag (boundary : RawSemanticBoundary) :
    Multiset RawSignedOccurrence :=
  occurrenceList boundary

noncomputable def collectRawOccurrences
    (occurrences : List RawSignedOccurrence) : SemanticPolynomial :=
  (occurrences.map rawOccurrencePolynomial).sum

theorem collectRawOccurrences_toOccurrence
    (occurrences : List RawSignedOccurrence) :
    collectSemanticOccurrences (occurrences.map RawSignedOccurrence.toOccurrence) =
      collectRawOccurrences occurrences := by
  induction occurrences with
  | nil => rfl
  | cons occurrence occurrences inductionHypothesis =>
      change rawOccurrencePolynomial occurrence +
          collectSemanticOccurrences
            (occurrences.map RawSignedOccurrence.toOccurrence) =
        rawOccurrencePolynomial occurrence + collectRawOccurrences occurrences
      rw [inductionHypothesis]

/-- The central exact identity: normalize to raw occurrences and collect them,
and one obtains the original vertex-product evaluator face by face. -/
theorem collect_occurrenceList_eq_semanticPhi
    (boundary : RawSemanticBoundary) :
    collectRawOccurrences (occurrenceList boundary) = semanticPhi boundary := by
  suffices ∀ faces : List OrientedPolygon,
      collectRawOccurrences (faces.filterMap faceOccurrence) =
        (faces.map facePolynomial).sum by
    simpa only [occurrenceList, semanticPhi] using this boundary.faces
  intro faces
  induction faces with
  | nil => simp [collectRawOccurrences]
  | cons face faces inductionHypothesis =>
      cases occurrenceEquality : faceOccurrence face with
      | none =>
          have occurrenceEquality' :
              occurrenceFromLabels (polygonLabels face) = none := by
            simpa only [faceOccurrence] using occurrenceEquality
          have faceZero : facePolynomial face = 0 := by
            have normalized := occurrenceFromLabels_polynomial (polygonLabels face)
            rw [occurrenceEquality'] at normalized
            simpa only [optionalOccurrencePolynomial, facePolynomial] using
              normalized.symm
          simp [occurrenceEquality, collectRawOccurrences, faceZero,
            show (List.map rawOccurrencePolynomial
              (faces.filterMap faceOccurrence)).sum =
                (List.map facePolynomial faces).sum from by
                  simpa only [collectRawOccurrences] using inductionHypothesis]
      | some occurrence =>
          have occurrenceEquality' :
              occurrenceFromLabels (polygonLabels face) = some occurrence := by
            simpa only [faceOccurrence] using occurrenceEquality
          have faceValue : facePolynomial face =
              rawOccurrencePolynomial occurrence := by
            have normalized := occurrenceFromLabels_polynomial (polygonLabels face)
            rw [occurrenceEquality'] at normalized
            simpa only [optionalOccurrencePolynomial, facePolynomial] using
              normalized.symm
          simp [occurrenceEquality, collectRawOccurrences, faceValue,
            show (List.map rawOccurrencePolynomial
              (faces.filterMap faceOccurrence)).sum =
                (List.map facePolynomial faces).sum from by
                  simpa only [collectRawOccurrences] using inductionHypothesis]

theorem collect_U_eq_semanticPhi (boundary : RawSemanticBoundary) :
    collectSemanticOccurrences
        ((occurrenceList boundary).map RawSignedOccurrence.toOccurrence) =
      semanticPhi boundary := by
  rw [collectRawOccurrences_toOccurrence,
    collect_occurrenceList_eq_semanticPhi]

/-! ## Monomial pyramids and typed zero ports -/

def verticesFrom : Nat → List SemanticAtomicLabel → List SemanticVertex
  | _, [] => []
  | nextName, label :: labels =>
      { name := nextName, label := label } ::
        verticesFrom (nextName + 1) labels

@[simp] theorem verticesFrom_labels (nextName : Nat)
    (labels : List SemanticAtomicLabel) :
    (verticesFrom nextName labels).map SemanticVertex.label = labels := by
  induction labels generalizing nextName with
  | nil => rfl
  | cons label labels inductionHypothesis =>
      simp [verticesFrom, inductionHypothesis]

@[simp] theorem verticesFrom_length (nextName : Nat)
    (labels : List SemanticAtomicLabel) :
    (verticesFrom nextName labels).length = labels.length := by
  induction labels generalizing nextName with
  | nil => rfl
  | cons label labels inductionHypothesis =>
      simp [verticesFrom, inductionHypothesis]

def signLabel : Orientation → SemanticAtomicLabel
  | .positive => .one
  | .negative => .negOne

def apexVertex : SemanticVertex := { name := 0, label := .zero }

def signVertex (occurrence : RawSignedOccurrence) : SemanticVertex :=
  { name := 1, label := signLabel occurrence.sign }

def atomVertices (occurrence : RawSignedOccurrence) : List SemanticVertex :=
  verticesFrom 2 (occurrence.atoms.map AtomicLabel.variable)

def paddingVertex (occurrence : RawSignedOccurrence) (offset : Nat) :
    SemanticVertex :=
  { name := occurrence.atoms.length + 2 + offset, label := .one }

def monomialBaseVertices (occurrence : RawSignedOccurrence) :
    List SemanticVertex :=
  signVertex occurrence :: atomVertices occurrence ++
    [paddingVertex occurrence 0, paddingVertex occurrence 1,
      paddingVertex occurrence 2]

def monomialBaseFace (occurrence : RawSignedOccurrence) : OrientedPolygon :=
  { faceName := 0
    vertices := monomialBaseVertices occurrence
    orientation := .forward }

def lateralFace (faceName : Nat)
    (edge : SemanticVertex × SemanticVertex) : OrientedPolygon :=
  { faceName := faceName
    vertices := [apexVertex, edge.1, edge.2]
    orientation := .backward }

def firstPortEdge (occurrence : RawSignedOccurrence) :
    SemanticVertex × SemanticVertex :=
  (paddingVertex occurrence 0, paddingVertex occurrence 1)

def secondPortEdge (occurrence : RawSignedOccurrence) :
    SemanticVertex × SemanticVertex :=
  (paddingVertex occurrence 1, paddingVertex occurrence 2)

def firstPortFace (occurrence : RawSignedOccurrence) : OrientedPolygon :=
  lateralFace 1 (firstPortEdge occurrence)

def secondPortFace (occurrence : RawSignedOccurrence) : OrientedPolygon :=
  lateralFace 2 (secondPortEdge occurrence)

def otherMonomialEdges (occurrence : RawSignedOccurrence) :
    List (SemanticVertex × SemanticVertex) :=
  (cyclicEdges (monomialBaseVertices occurrence)).filter fun edge =>
    edge ≠ firstPortEdge occurrence ∧ edge ≠ secondPortEdge occurrence

def namedLateralFacesFrom : Nat →
    List (SemanticVertex × SemanticVertex) → List OrientedPolygon
  | _, [] => []
  | nextFaceName, edge :: edges =>
      lateralFace nextFaceName edge ::
        namedLateralFacesFrom (nextFaceName + 1) edges

/-- Boundary of the pyramid over the signed monomial polygon.  Two literal
`(0,1,1)` lateral triangles are placed first as reusable zero ports. -/
def monomialBoundary (occurrence : RawSignedOccurrence) : RawSemanticBoundary :=
  { faces := monomialBaseFace occurrence :: firstPortFace occurrence ::
      secondPortFace occurrence ::
        namedLateralFacesFrom 3 (otherMonomialEdges occurrence) }

@[simp] theorem monomialBaseVertices_labels
    (occurrence : RawSignedOccurrence) :
    (monomialBaseVertices occurrence).map SemanticVertex.label =
      signLabel occurrence.sign ::
        occurrence.atoms.map AtomicLabel.variable ++
          [.one, .one, .one] := by
  simp [monomialBaseVertices, signVertex, atomVertices, paddingVertex]

theorem occurrenceFrom_variable_padding (atoms : List SemanticVariable) :
    occurrenceFromLabels
        (atoms.map AtomicLabel.variable ++ [.one, .one, .one]) =
      some { sign := .positive, atoms := atoms } := by
  induction atoms with
  | nil => rfl
  | cons atom atoms inductionHypothesis =>
      simp only [List.map_cons, List.cons_append, occurrenceFromLabels]
      rw [inductionHypothesis]
      rfl

@[simp] theorem faceOccurrence_monomialBaseFace
    (occurrence : RawSignedOccurrence) :
    faceOccurrence (monomialBaseFace occurrence) = some occurrence := by
  cases occurrence with
  | mk sign atoms =>
      cases sign <;>
        simp [faceOccurrence, polygonLabels, monomialBaseFace,
          occurrenceFromLabels, signLabel, occurrenceFrom_variable_padding,
          RawSignedOccurrence.negate, Orientation.reverse]

@[simp] theorem faceOccurrence_lateralFace
    (faceName : Nat) (edge : SemanticVertex × SemanticVertex) :
    faceOccurrence (lateralFace faceName edge) = none := by
  rfl

@[simp] theorem faceOccurrence_firstPortFace
    (occurrence : RawSignedOccurrence) :
    faceOccurrence (firstPortFace occurrence) = none := by
  exact faceOccurrence_lateralFace _ _

@[simp] theorem faceOccurrence_secondPortFace
    (occurrence : RawSignedOccurrence) :
    faceOccurrence (secondPortFace occurrence) = none := by
  exact faceOccurrence_lateralFace _ _

@[simp] theorem filterMap_faceOccurrence_namedLateralFacesFrom
    (nextFaceName : Nat) (edges : List (SemanticVertex × SemanticVertex)) :
    (namedLateralFacesFrom nextFaceName edges).filterMap faceOccurrence = [] := by
  induction edges generalizing nextFaceName with
  | nil => rfl
  | cons edge edges inductionHypothesis =>
      simp [namedLateralFacesFrom, inductionHypothesis]

@[simp] theorem occurrenceList_monomialBoundary
    (occurrence : RawSignedOccurrence) :
    occurrenceList (monomialBoundary occurrence) = [occurrence] := by
  simp [occurrenceList, monomialBoundary]

/-- The base degree is exactly `n + 4`: one sign vertex, `n` variable
vertices, and three unit padding vertices. -/
theorem monomial_base_degree (occurrence : RawSignedOccurrence) :
    (monomialBaseFace occurrence).vertices.length =
      occurrence.atoms.length + 4 := by
  simp [monomialBaseFace, monomialBaseVertices, atomVertices]

theorem monomial_base_degree_quantified (n : Nat)
    (occurrence : RawSignedOccurrence) (degree : occurrence.atoms.length = n) :
    (monomialBaseFace occurrence).vertices.length = n + 4 := by
  simpa [degree] using monomial_base_degree occurrence

theorem monomial_degree_zero (occurrence : RawSignedOccurrence)
    (degree : occurrence.atoms.length = 0) :
    (monomialBaseFace occurrence).vertices.length = 4 := by
  simpa using monomial_base_degree_quantified 0 occurrence degree

theorem monomial_degree_one (occurrence : RawSignedOccurrence)
    (degree : occurrence.atoms.length = 1) :
    (monomialBaseFace occurrence).vertices.length = 5 := by
  simpa using monomial_base_degree_quantified 1 occurrence degree

theorem monomial_degree_three (occurrence : RawSignedOccurrence)
    (degree : occurrence.atoms.length = 3) :
    (monomialBaseFace occurrence).vertices.length = 7 := by
  simpa using monomial_base_degree_quantified 3 occurrence degree

theorem monomial_degree_four (occurrence : RawSignedOccurrence)
    (degree : occurrence.atoms.length = 4) :
    (monomialBaseFace occurrence).vertices.length = 8 := by
  simpa using monomial_base_degree_quantified 4 occurrence degree

/-- A zero port is a specific boundary face, not merely a face whose product
happens to vanish. -/
structure ZeroPort (boundary : RawSemanticBoundary) where
  face : OrientedPolygon
  member : face ∈ boundary.faces
  exactLabels : polygonLabels face = [.zero, .one, .one]

def monomialFirstPort (occurrence : RawSignedOccurrence) :
    ZeroPort (monomialBoundary occurrence) :=
  { face := firstPortFace occurrence
    member := by simp [monomialBoundary]
    exactLabels := by rfl }

def monomialSecondPort (occurrence : RawSignedOccurrence) :
    ZeroPort (monomialBoundary occurrence) :=
  { face := secondPortFace occurrence
    member := by simp [monomialBoundary]
    exactLabels := by rfl }

theorem monomial_ports_distinct (occurrence : RawSignedOccurrence) :
    (monomialFirstPort occurrence).face ≠
      (monomialSecondPort occurrence).face := by
  simp [monomialFirstPort, monomialSecondPort, firstPortFace, secondPortFace,
    lateralFace, firstPortEdge, secondPortEdge, paddingVertex]

/-! ## Canonical connected zero and evidence-scoped connected sums -/

def zeroVertex0 : SemanticVertex := { name := 0, label := .zero }
def zeroVertex1 : SemanticVertex := { name := 1, label := .zero }
def zeroUnit2 : SemanticVertex := { name := 2, label := .one }
def zeroUnit3 : SemanticVertex := { name := 3, label := .one }

/-- A connected tetrahedral boundary in which every face has a zero label. -/
def canonicalZeroBoundary : RawSemanticBoundary :=
  { faces :=
      [ { faceName := 0
          vertices := [zeroVertex0, zeroUnit2, zeroVertex1]
          orientation := .forward },
        { faceName := 1
          vertices := [zeroVertex0, zeroVertex1, zeroUnit3]
          orientation := .forward },
        { faceName := 2
          vertices := [zeroVertex1, zeroUnit2, zeroUnit3]
          orientation := .forward },
        { faceName := 3
          vertices := [zeroVertex0, zeroUnit3, zeroUnit2]
          orientation := .forward } ] }

@[simp] theorem occurrenceList_canonicalZeroBoundary :
    occurrenceList canonicalZeroBoundary = [] := by
  rfl

@[simp] theorem semanticPhi_canonicalZeroBoundary :
    semanticPhi canonicalZeroBoundary = 0 := by
  rw [← collect_occurrenceList_eq_semanticPhi]
  rfl

def canonicalZeroGluePort : ZeroPort canonicalZeroBoundary :=
  { face :=
      { faceName := 2
        vertices := [zeroVertex1, zeroUnit2, zeroUnit3]
        orientation := .forward }
    member := by simp [canonicalZeroBoundary]
    exactLabels := by rfl }

def canonicalZeroRetainedPort : ZeroPort canonicalZeroBoundary :=
  { face :=
      { faceName := 3
        vertices := [zeroVertex0, zeroUnit3, zeroUnit2]
        orientation := .forward }
    member := by simp [canonicalZeroBoundary]
    exactLabels := by rfl }

theorem canonicalZero_ports_distinct :
    canonicalZeroGluePort.face ≠ canonicalZeroRetainedPort.face := by
  simp [canonicalZeroGluePort, canonicalZeroRetainedPort, zeroVertex0,
    zeroVertex1]

/-- These are precisely the finite carrier facts not proved by this algebraic
module.  Supplying the record does not add an axiom to the environment. -/
structure ConstructorRegularityEvidence where
  canonicalZeroRegular : RegularOrientedSphere canonicalZeroBoundary
  monomialRegular : ∀ occurrence, RegularOrientedSphere (monomialBoundary occurrence)

structure TwoPortSphere where
  sphere : SemanticSphere
  gluePort : ZeroPort sphere.boundary
  retainedPort : ZeroPort sphere.boundary
  ports_distinct : gluePort.face ≠ retainedPort.face

def canonicalZeroSphere (evidence : ConstructorRegularityEvidence) : TwoPortSphere :=
  { sphere :=
      { boundary := canonicalZeroBoundary
        regular := evidence.canonicalZeroRegular }
    gluePort := canonicalZeroGluePort
    retainedPort := canonicalZeroRetainedPort
    ports_distinct := canonicalZero_ports_distinct }

def monomialSphere (evidence : ConstructorRegularityEvidence)
    (occurrence : RawSignedOccurrence) : TwoPortSphere :=
  { sphere :=
      { boundary := monomialBoundary occurrence
        regular := evidence.monomialRegular occurrence }
    gluePort := monomialFirstPort occurrence
    retainedPort := monomialSecondPort occurrence
    ports_distinct := monomial_ports_distinct occurrence }

/-- Concrete data certifying that `result` is obtained by an oriented gluing
of the two designated zero ports.  Cross-component identifications are
confined to the port cycles, and the result faces are exactly the two lists of
unconsumed faces. -/
structure OrientedZeroPortGluingWitness
    (left right result : TwoPortSphere) where
  mapLeftFaceName : Nat → Nat
  mapRightFaceName : Nat → Nat
  mapLeft : SemanticVertex → SemanticVertex
  mapRight : SemanticVertex → SemanticVertex
  mapLeftFaceName_injective : Function.Injective mapLeftFaceName
  mapRightFaceName_injective : Function.Injective mapRightFaceName
  mappedFaceNames_disjoint :
    ∀ leftName rightName,
      mapLeftFaceName leftName ≠ mapRightFaceName rightName
  mapLeft_injective : Function.Injective mapLeft
  mapRight_injective : Function.Injective mapRight
  mapLeft_preserves_label : ∀ vertex, (mapLeft vertex).label = vertex.label
  mapRight_preserves_label : ∀ vertex, (mapRight vertex).label = vertex.label
  ports_identified_orientation_reversing :
    ∃ offset : Nat,
      right.gluePort.face.vertices.map mapRight =
        (left.gluePort.face.vertices.map mapLeft).reverse.rotate offset
  cross_identifications_only_at_ports :
    ∀ leftVertex rightVertex,
      mapLeft leftVertex = mapRight rightVertex →
        leftVertex ∈ left.gluePort.face.vertices ∧
          rightVertex ∈ right.gluePort.face.vertices
  result_faces :
    result.sphere.boundary.faces =
      (left.sphere.boundary.faces.erase left.gluePort.face).map
          (renamePolygon mapLeftFaceName mapLeft) ++
        (right.sphere.boundary.faces.erase right.gluePort.face).map
          (renamePolygon mapRightFaceName mapRight)

/-- One certified zero-port sum step.  The result retains a typed port, and
the occurrence equation states exactly the algebraic effect of deleting and
identifying the two zero faces. -/
structure ZeroPortSumStep (left right : TwoPortSphere) where
  result : TwoPortSphere
  gluing : OrientedZeroPortGluingWitness left right result
  occurrenceContract :
    occurrenceList result.sphere.boundary =
      occurrenceList left.sphere.boundary ++
        occurrenceList right.sphere.boundary

/-- The missing regular connected-sum theorem is a prominently named external
topological hypothesis.  It consumes one of two ports on each input and must
return a new regular sphere with two distinct ports.  The occurrence equation
in `ZeroPortSumStep` is a separate soundness obligation, not a consequence
silently inferred from the topology fields. -/
structure ExternalOrientedZeroPortSumHypothesis where
  connect : (left right : TwoPortSphere) → ZeroPortSumStep left right

/-- Concrete data needed by the formal section.  Lean does not construct this
record in Work 80. -/
structure FormalZeroPortSectionImplementation where
  regularity : ConstructorRegularityEvidence
  connectedSum : ExternalOrientedZeroPortSumHypothesis

/-- Exact coverage proposition for the currently external topological step. -/
def FormalZeroPortSectionCoverage : Prop :=
  Nonempty FormalZeroPortSectionImplementation

/-- Named debt: no inhabitant of the complete formal section implementation
has been constructed in Lean by Work 80. -/
def FormalZeroPortSectionCoverageDebt : Prop :=
  ¬ FormalZeroPortSectionCoverage

/-- Relative to an explicit implementation witness, `G` handles every finite
occurrence list.  This is not an unconditional topological totality claim. -/
def G (implementation : FormalZeroPortSectionImplementation) :
    List RawSignedOccurrence → TwoPortSphere
  | [] => canonicalZeroSphere implementation.regularity
  | occurrence :: occurrences =>
      (implementation.connectedSum.connect
        (monomialSphere implementation.regularity occurrence)
        (G implementation occurrences)).result

theorem occurrenceList_G_of_coverageWitness
    (implementation : FormalZeroPortSectionImplementation)
    (occurrences : List RawSignedOccurrence) :
    occurrenceList (G implementation occurrences).sphere.boundary =
      occurrences := by
  induction occurrences with
  | nil => rfl
  | cons occurrence occurrences inductionHypothesis =>
      rw [G]
      rw [(implementation.connectedSum.connect
        (monomialSphere implementation.regularity occurrence)
        (G implementation occurrences)).occurrenceContract]
      simp [monomialSphere, inductionHypothesis]

theorem occurrenceBag_G_of_coverageWitness
    (implementation : FormalZeroPortSectionImplementation)
    (occurrences : List RawSignedOccurrence) :
    occurrenceBag (G implementation occurrences).sphere.boundary =
      occurrences := by
  simp [occurrenceBag, occurrenceList_G_of_coverageWitness]

theorem semanticPhi_G_of_coverageWitness
    (implementation : FormalZeroPortSectionImplementation)
    (occurrences : List RawSignedOccurrence) :
    semanticPhi (G implementation occurrences).sphere.boundary =
      collectRawOccurrences occurrences := by
  rw [← collect_occurrenceList_eq_semanticPhi,
    occurrenceList_G_of_coverageWitness]

def GMacroball (implementation : FormalZeroPortSectionImplementation)
    (Evidence : TetrahedralMesh → Prop)
    (coneEvidence : ∀ boundary,
      Evidence (canonicalConeMesh boundary))
    (occurrences : List RawSignedOccurrence) : ConstructedMacroball Evidence :=
  canonicalConeMacroball
    (G implementation occurrences).sphere Evidence
    (coneEvidence (G implementation occurrences).sphere.boundary)

theorem GMacroball_boundary_of_coverageWitness
    (implementation : FormalZeroPortSectionImplementation)
    (Evidence : TetrahedralMesh → Prop)
    (coneEvidence : ∀ boundary, Evidence (canonicalConeMesh boundary))
    (occurrences : List RawSignedOccurrence) :
    (GMacroball implementation Evidence coneEvidence occurrences).mesh.boundaryTriangles =
      tau (G implementation occurrences).sphere.boundary := by
  rfl

theorem GMacroball_semanticPhi_of_coverageWitness
    (implementation : FormalZeroPortSectionImplementation)
    (Evidence : TetrahedralMesh → Prop)
    (coneEvidence : ∀ boundary, Evidence (canonicalConeMesh boundary))
    (occurrences : List RawSignedOccurrence) :
    macroballPhi
        (GMacroball implementation Evidence coneEvidence occurrences) =
      collectRawOccurrences occurrences := by
  exact semanticPhi_G_of_coverageWitness implementation occurrences

/-! ## Witness-scoped comparison with Section-1 carriers -/

/-- The inherited Section-1 side knows only a triangulated carrier and its
carrier evidence.  It does not automatically contain a semantic polygon
partition. -/
structure SectionOneBall (Evidence : TetrahedralMesh → Prop) where
  mesh : TetrahedralMesh
  evidence : Evidence mesh

/-- Exact extra data required to pack a Section-1 ball: a regular semantic
sphere whose complete mesh is literally its canonical cone.  Boundary
compatibility follows and is not accepted as a weaker substitute. -/
structure AdmissiblePackingWitness {Evidence : TetrahedralMesh → Prop}
    (ball : SectionOneBall Evidence) where
  semanticSphere : SemanticSphere
  exactCanonicalCone :
    ball.mesh = canonicalConeMesh semanticSphere.boundary

def pack {Evidence : TetrahedralMesh → Prop}
    (ball : SectionOneBall Evidence)
    (witness : AdmissiblePackingWitness ball) : ConstructedMacroball Evidence :=
  { semanticSphere := witness.semanticSphere
    mesh := ball.mesh
    constructionContract := witness.exactCanonicalCone
    evidence := ball.evidence }

def erase {Evidence : TetrahedralMesh → Prop}
    (macroball : ConstructedMacroball Evidence) : SectionOneBall Evidence :=
  { mesh := macroball.mesh
    evidence := macroball.evidence }

def eraseWitness {Evidence : TetrahedralMesh → Prop}
    (macroball : ConstructedMacroball Evidence) :
    AdmissiblePackingWitness (erase macroball) :=
  { semanticSphere := macroball.semanticSphere
    exactCanonicalCone := macroball.constructionContract }

noncomputable def sectionOnePhi {Evidence : TetrahedralMesh → Prop}
    {ball : SectionOneBall Evidence} (witness : AdmissiblePackingWitness ball) :
    SemanticPolynomial :=
  spherePhi witness.semanticSphere

@[simp] theorem erase_pack {Evidence : TetrahedralMesh → Prop}
    (ball : SectionOneBall Evidence)
    (witness : AdmissiblePackingWitness ball) :
    erase (pack ball witness) = ball := by
  cases ball
  rfl

@[simp] theorem pack_erase {Evidence : TetrahedralMesh → Prop}
    (macroball : ConstructedMacroball Evidence) :
    pack (erase macroball) (eraseWitness macroball) = macroball := by
  cases macroball
  rfl

theorem pack_commutes_with_Phi {Evidence : TetrahedralMesh → Prop}
    (ball : SectionOneBall Evidence)
    (witness : AdmissiblePackingWitness ball) :
    macroballPhi (pack ball witness) = sectionOnePhi witness := by
  rfl

theorem erase_commutes_with_Phi {Evidence : TetrahedralMesh → Prop}
    (macroball : ConstructedMacroball Evidence) :
    sectionOnePhi (eraseWitness macroball) = macroballPhi macroball := by
  rfl

/-- Coextensive coverage would require a compatible relative triangulation
witness for every inherited Section-1 carrier.  Work 80 does not assume this. -/
def PackEraseCoextensiveCoverage (Evidence : TetrahedralMesh → Prop) : Prop :=
  ∀ ball : SectionOneBall Evidence,
    Nonempty (AdmissiblePackingWitness ball)

/-- The exact noncoverage proposition: at least one inherited carrier has no
regular semantic partition with the literal canonical cone mesh.  This is a
named possible obstruction, not a theorem asserted by Work 80. -/
def PackEraseCoverageFailure (Evidence : TetrahedralMesh → Prop) : Prop :=
  ∃ ball : SectionOneBall Evidence,
    ¬ Nonempty (AdmissiblePackingWitness ball)

theorem coverageFailure_iff_not_coextensive
    (Evidence : TetrahedralMesh → Prop) :
    PackEraseCoverageFailure Evidence ↔
      ¬ PackEraseCoextensiveCoverage Evidence := by
  classical
  simp [PackEraseCoverageFailure, PackEraseCoextensiveCoverage]

/-- Any future relative-triangulation theorem must enter through this named
hypothesis; the current comparison maps themselves do not create it. -/
structure RelativeTriangulationCoverageHypothesis
    (Evidence : TetrahedralMesh → Prop) where
  covers : PackEraseCoextensiveCoverage Evidence

end EnvLean.ArithmeticMacroball

#print axioms
  EnvLean.ArithmeticMacroball.GeometricOrientation.reverse_reverse
#print axioms EnvLean.ArithmeticMacroball.tau_natural
#print axioms EnvLean.ArithmeticMacroball.tau_rename
#print axioms EnvLean.ArithmeticMacroball.tau_prefix
#print axioms EnvLean.ArithmeticMacroball.tau_insert
#print axioms EnvLean.ArithmeticMacroball.tau_facePermutation
#print axioms
  EnvLean.ArithmeticMacroball.OrientedSemanticIso.tau_equivariant
#print axioms EnvLean.ArithmeticMacroball.tau_sparse_nonmonotone_rename
#print axioms EnvLean.ArithmeticMacroball.canonicalConeMesh_boundary
#print axioms EnvLean.ArithmeticMacroball.ConstructedMacroball.boundaryContract
#print axioms EnvLean.ArithmeticMacroball.no_empty_forged_macroball
#print axioms EnvLean.ArithmeticMacroball.occurrenceFromLabels_polynomial
#print axioms EnvLean.ArithmeticMacroball.collect_U_eq_semanticPhi
#print axioms EnvLean.ArithmeticMacroball.monomial_base_degree_quantified
#print axioms
  EnvLean.ArithmeticMacroball.occurrenceList_G_of_coverageWitness
#print axioms
  EnvLean.ArithmeticMacroball.semanticPhi_G_of_coverageWitness
#print axioms
  EnvLean.ArithmeticMacroball.GMacroball_boundary_of_coverageWitness
#print axioms EnvLean.ArithmeticMacroball.pack_erase
#print axioms EnvLean.ArithmeticMacroball.pack_commutes_with_Phi
#print axioms
  EnvLean.ArithmeticMacroball.coverageFailure_iff_not_coextensive
