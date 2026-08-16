import EnvLean.CarrierProofCertificates

set_option linter.style.header false

/-!
# Work 82: boundary fibration and relative Pachner reduction

The fibre in this file has *literal* oriented boundary `tau(S)`.  Its points
contain Work-81 local certificates; an opaque Work-61 recognition token is
not accepted.  The vertical schema registry consists of the four oriented
three-dimensional bistellar directions.  Ground occurrences replay their
forward and inverse stars, their interior/link guards, exact boundary, and
inert decorations.

The final connectivity theorem is deliberately relative.  It consumes the
Work-79 Casali and Pachner pins, a named PL-ball uniqueness bridge, exact
translation to the four local schemata, and a trusted external conclusion.
Finite-path existence, bounded search, enumeration completeness, and a
practical bound remain different propositions.
-/

namespace EnvLean.BoundaryFibration

open EnvLean.GeometricKernelContracts
open EnvLean.ArithmeticMacroball
open EnvLean.CarrierProofCertificates

/-! ## General simplicial snapshots and the literal certified fibre -/

/-- A genuine oriented tetrahedron.  Unlike Work 81's canonical-cone record,
all four vertices are explicit, so vertical intermediates may contain several
interior vertices and interior faces. -/
structure OrientedTetrahedron where
  first : MeshVertex
  second : MeshVertex
  third : MeshVertex
  fourth : MeshVertex
  orientation : GeometricOrientation
deriving DecidableEq, Repr

def OrientedTetrahedron.vertices (tetrahedron : OrientedTetrahedron) :
    List MeshVertex :=
  [tetrahedron.first, tetrahedron.second, tetrahedron.third,
    tetrahedron.fourth]

/-- Work-82's state space.  Boundary triangles are still the literal tagged
Work-80 chain; tetrahedra are no longer forced to be cones over those faces. -/
structure SimplicialSnapshot where
  boundaryTriangles : List OrientedTriangle
  tetrahedra : List OrientedTetrahedron
deriving DecidableEq, Repr

/-- Regression witness for the semantic-model audit: the Work-82 state type
can hold one tetrahedron with four distinct interior vertices, a pattern that
the Work-81 cone record cannot even express. -/
def fourInteriorTetrahedron : OrientedTetrahedron :=
  { first := .interior 0
    second := .interior 1
    third := .interior 2
    fourth := .interior 3
    orientation := .forward }

def fourInteriorSnapshot : SimplicialSnapshot :=
  { boundaryTriangles := []
    tetrahedra := [fourInteriorTetrahedron] }

theorem generalSnapshot_represents_multiple_interiors :
    ∃ carrier : SimplicialSnapshot,
      carrier.tetrahedra = [fourInteriorTetrahedron] ∧
        fourInteriorTetrahedron.vertices =
          [.interior 0, .interior 1, .interior 2, .interior 3] := by
  exact ⟨fourInteriorSnapshot, rfl, rfl⟩

def liftConeTetrahedron (tetrahedron : ConeTetrahedron) :
    OrientedTetrahedron :=
  { first := .boundary tetrahedron.boundaryTriangle.first
    second := .boundary tetrahedron.boundaryTriangle.second
    third := .boundary tetrahedron.boundaryTriangle.third
    fourth := .interior tetrahedron.apex
    orientation := tetrahedron.boundaryTriangle.orientation }

theorem fourInteriorTetrahedron_ne_liftCone
    (tetrahedron : ConeTetrahedron) :
    fourInteriorTetrahedron ≠ liftConeTetrahedron tetrahedron := by
  intro equality
  have firstVertex := congrArg OrientedTetrahedron.first equality
  simp [fourInteriorTetrahedron, liftConeTetrahedron] at firstVertex

/-- Explicit one-way Work-81 seam.  It embeds canonical-cone snapshots; there
is intentionally no inverse and no claim that every Work-82 state is a cone. -/
def liftWork81Snapshot (carrier : CarrierSnapshot) : SimplicialSnapshot :=
  { boundaryTriangles := carrier.boundaryTriangles
    tetrahedra := carrier.tetrahedra.map liftConeTetrahedron }

@[simp] theorem liftWork81Snapshot_boundary (carrier : CarrierSnapshot) :
    (liftWork81Snapshot carrier).boundaryTriangles =
      carrier.boundaryTriangles := by
  rfl

/-- Replay environment for general simplicial carriers.  The Work-81 field and
`work81LiftReplays` make the canonical-cone trust seam explicit.  Arbitrary
vertical intermediates use `Certificate`/`replay`; they are not coerced back
to `CarrierSnapshot`. -/
structure SimplicialCertificateReplayEnvironment where
  work81 : CertificateReplayEnvironment
  Certificate : Type
  replay : SimplicialSnapshot → Certificate → Bool
  work81Certificate :
    EnvLean.CarrierProofCertificates.CertifiedBall work81 → Certificate
  work81LiftReplays : ∀ certified,
    replay (liftWork81Snapshot certified.carrier)
      (work81Certificate certified) = true

structure CertifiedSimplicialBall
    (environment : SimplicialCertificateReplayEnvironment) where
  carrier : SimplicialSnapshot
  certificate : environment.Certificate
  replayed : environment.replay carrier certificate = true

/-- A point over `sphere` is a locally certified finite simplicial carrier
whose full oriented boundary list is literally `tau(sphere)`. -/
structure Carrier (sphere : SemanticSphere)
    (environment : SimplicialCertificateReplayEnvironment) where
  certified : CertifiedSimplicialBall environment
  boundary_exact : certified.carrier.boundaryTriangles = tau sphere.boundary

namespace Carrier

variable {sphere : SemanticSphere}
  {environment : SimplicialCertificateReplayEnvironment}

def snapshot (carrier : Carrier sphere environment) : SimplicialSnapshot :=
  carrier.certified.carrier

@[simp] theorem snapshot_boundary (carrier : Carrier sphere environment) :
    carrier.snapshot.boundaryTriangles = tau sphere.boundary :=
  carrier.boundary_exact

/-- The semantic value is a function of the base sphere, never of fine mesh
vertices or of the carrier certificate. -/
noncomputable def semanticPhi (_carrier : Carrier sphere environment) :
    SemanticPolynomial :=
  spherePhi sphere

theorem semanticPhi_eq (left right : Carrier sphere environment) :
    left.semanticPhi = right.semanticPhi := by
  rfl

end Carrier

/-- The canonical point `C(S) = cone(tau(S))`, certified by the generic
Work-81 canonical-cone replay. -/
def canonicalWork81Certificate
    (environment : SimplicialCertificateReplayEnvironment)
    (sphere : SemanticSphere) :
    EnvLean.CarrierProofCertificates.CertifiedBall environment.work81 where
  carrier := freezeMesh (canonicalConeMesh sphere.boundary)
  certificate := .canonicalCone { sphere := sphere }
  replayed := by
    simp [replayPositiveCertificate]

def C (environment : SimplicialCertificateReplayEnvironment)
    (sphere : SemanticSphere) : Carrier sphere environment where
  certified :=
    { carrier := liftWork81Snapshot
        (freezeMesh (canonicalConeMesh sphere.boundary))
      certificate := environment.work81Certificate
        (canonicalWork81Certificate environment sphere)
      replayed := environment.work81LiftReplays
        (canonicalWork81Certificate environment sphere) }
  boundary_exact := by
    rfl

@[simp] theorem C_snapshot
    (environment : SimplicialCertificateReplayEnvironment)
    (sphere : SemanticSphere) :
    (C environment sphere).snapshot =
      liftWork81Snapshot
        (freezeMesh (canonicalConeMesh sphere.boundary)) := by
  rfl

@[simp] theorem C_boundary
    (environment : SimplicialCertificateReplayEnvironment)
    (sphere : SemanticSphere) :
    (C environment sphere).snapshot.boundaryTriangles = tau sphere.boundary := by
  rfl

/-! ## The frozen finite vertical family -/

/-- The four directions are traversal schemata in dimension three. -/
inductive VerticalSchema where
  | oneFour
  | fourOne
  | twoThree
  | threeTwo
deriving DecidableEq, Repr

def VerticalSchema.inverse : VerticalSchema → VerticalSchema
  | .oneFour => .fourOne
  | .fourOne => .oneFour
  | .twoThree => .threeTwo
  | .threeTwo => .twoThree

@[simp] theorem VerticalSchema.inverse_inverse (schema : VerticalSchema) :
    schema.inverse.inverse = schema := by
  cases schema <;> rfl

def VerticalSchema.moveKind : VerticalSchema → CarrierMoveKind
  | .oneFour => .bistellarOneFour
  | .fourOne => .bistellarFourOne
  | .twoThree => .bistellarTwoThree
  | .threeTwo => .bistellarThreeTwo

@[simp] theorem VerticalSchema.inverse_moveKind
    (schema : VerticalSchema) :
    schema.inverse.moveKind =
      match schema.moveKind with
      | .bistellarOneFour => .bistellarFourOne
      | .bistellarFourOne => .bistellarOneFour
      | .bistellarTwoThree => .bistellarThreeTwo
      | .bistellarThreeTwo => .bistellarTwoThree
      | .shelling => .inverseShelling
      | .inverseShelling => .shelling := by
  cases schema <;> rfl

/-- Literal registry `M_v`; its order is part of the digest convention. -/
def Mv : List VerticalSchema :=
  [.oneFour, .fourOne, .twoThree, .threeTwo]

@[simp] theorem Mv_length : Mv.length = 4 := by
  rfl

theorem Mv_complete (schema : VerticalSchema) : schema ∈ Mv := by
  cases schema <;> simp [Mv]

theorem Mv_inverse_closed (schema : VerticalSchema) (member : schema ∈ Mv) :
    schema.inverse ∈ Mv := by
  cases schema <;> simp [Mv, VerticalSchema.inverse]

def verticalSchemaDigest : VerticalSchema → String
  | .oneFour => "Mv/v1/dim3/1->4/interior/literal-tau/inert"
  | .fourOne => "Mv/v1/dim3/4->1/interior/literal-tau/inert"
  | .twoThree => "Mv/v1/dim3/2->3/interior/literal-tau/inert"
  | .threeTwo => "Mv/v1/dim3/3->2/interior/literal-tau/inert"

theorem verticalSchemaDigest_injective :
    Function.Injective verticalSchemaDigest := by
  intro left right equality
  cases left <;> cases right <;> simp [verticalSchemaDigest] at equality ⊢

/-! ## Effective ground guards and inert decorations -/

/-- Decorations live outside semantic labels.  Only `.inert` is accepted on
a newly created interior mesh vertex. -/
inductive MeshDecoration where
  | inert
  | active (label : SemanticAtomicLabel)
deriving DecidableEq, Repr

structure DecoratedMeshVertex where
  vertex : MeshVertex
  decoration : MeshDecoration
deriving DecidableEq, Repr

def DecoratedMeshVertex.acceptedNewInterior
    (decorated : DecoratedMeshVertex) : Bool :=
  match decorated.vertex, decorated.decoration with
  | .interior _, .inert => true
  | _, _ => false

@[simp] theorem activeInteriorDecoration_rejected
    (name : Nat) (label : SemanticAtomicLabel) :
    (DecoratedMeshVertex.acceptedNewInterior
      { vertex := .interior name, decoration := .active label }) = false := by
  rfl

@[simp] theorem boundaryDecoration_rejected
    (vertex : BoundaryVertex) (decoration : MeshDecoration) :
    (DecoratedMeshVertex.acceptedNewInterior
      { vertex := .boundary vertex, decoration := decoration }) = false := by
  cases decoration <;> rfl

def allNewInteriorVerticesInert (vertices : List DecoratedMeshVertex) : Bool :=
  vertices.all DecoratedMeshVertex.acceptedNewInterior

def interiorNamesOfVertex : MeshVertex → List Nat
  | .boundary _ => []
  | .interior name => [name]

def interiorNamesOfTetrahedron (tetrahedron : OrientedTetrahedron) : List Nat :=
  tetrahedron.vertices.flatMap interiorNamesOfVertex

def interiorVertexNames (carrier : SimplicialSnapshot) : List Nat :=
  carrier.tetrahedra.flatMap interiorNamesOfTetrahedron

/-- Deterministic fresh name used by the explicit enumerator. -/
def canonicalFreshInteriorName (carrier : SimplicialSnapshot) : Nat :=
  (interiorVertexNames carrier).foldr max 0 + 1

theorem member_le_foldr_max (name : Nat) (names : List Nat)
    (member : name ∈ names) : name ≤ names.foldr max 0 := by
  induction names with
  | nil => simp at member
  | cons first rest inductionHypothesis =>
      simp only [List.mem_cons] at member
      simp only [List.foldr_cons]
      rcases member with equality | member
      · subst name
        exact Nat.le_max_left _ _
      · exact (inductionHypothesis member).trans (Nat.le_max_right _ _)

theorem canonicalFreshInteriorName_gt_each (carrier : SimplicialSnapshot)
    (name : Nat) (member : name ∈ interiorVertexNames carrier) :
    name < canonicalFreshInteriorName carrier := by
  apply Nat.lt_succ_of_le
  exact member_le_foldr_max name (interiorVertexNames carrier) member

/-- Work-82-only effective guards layered over the Work-81 move kernel.  They
receive no semantic evaluator. -/
structure VerticalReplayKernel
    (environment : SimplicialCertificateReplayEnvironment) where
  applyMove : SimplicialSnapshot → CarrierMove → Option SimplicialSnapshot
  moveSupportLegal : SimplicialSnapshot → CarrierMove → Bool
  allLocalLinksLegal : SimplicialSnapshot → Bool
  orientedBoundaryLegal : SimplicialSnapshot → Bool
  interiorOccurrence : SimplicialSnapshot → CarrierMove → List Nat → Bool
  changedStarLegal : SimplicialSnapshot → CarrierMove → List Nat → Bool
  freshNameMatchesMove :
    SimplicialSnapshot → CarrierMove → Option Nat → Bool
  createdDecorations :
    SimplicialSnapshot → CarrierMove → List DecoratedMeshVertex

/-- Literal inverse replay and public canonical enumeration have different
naming obligations. -/
inductive FreshNamePolicy where
  | literalInverse
  | canonicalEnumerator
deriving DecidableEq, Repr

/-- Raw occurrence data are not evidence until all forward and inverse checks
below replay. -/
structure RawVerticalOccurrence where
  schema : VerticalSchema
  move : CarrierMove
  inverseMove : CarrierMove
  changedStar : List Nat
  inverseChangedStar : List Nat
  freshInteriorName : Option Nat
  inverseFreshInteriorName : Option Nat
  namingPolicy : FreshNamePolicy
  schemaDigest : String
deriving DecidableEq, Repr

def expectedFreshInteriorName (source : SimplicialSnapshot) :
    VerticalSchema → Option Nat
  | .oneFour => some (canonicalFreshInteriorName source)
  | .fourOne => none
  | .twoThree => none
  | .threeTwo => none

def canonicalFreshPolicyAccepted (source : SimplicialSnapshot)
    (raw : RawVerticalOccurrence) : Bool :=
  match raw.namingPolicy with
  | .literalInverse => true
  | .canonicalEnumerator =>
      decide (raw.freshInteriorName =
        expectedFreshInteriorName source raw.schema)

/-- Fully executable forward-and-inverse replay.  Boundary equality is on the
whole oriented list. -/
def replayVerticalOccurrence
    {environment : SimplicialCertificateReplayEnvironment}
    (kernel : VerticalReplayKernel environment)
    (source target : SimplicialSnapshot)
    (raw : RawVerticalOccurrence) : Bool :=
  decide (raw.schemaDigest = verticalSchemaDigest raw.schema) &&
    decide (raw.move.kind = raw.schema.moveKind) &&
    decide (raw.inverseMove.kind = raw.schema.inverse.moveKind) &&
    canonicalFreshPolicyAccepted source raw &&
    kernel.freshNameMatchesMove source raw.move raw.freshInteriorName &&
    kernel.interiorOccurrence source raw.move raw.changedStar &&
    kernel.changedStarLegal source raw.move raw.changedStar &&
    kernel.moveSupportLegal source raw.move &&
    decide (kernel.applyMove source raw.move = some target) &&
    kernel.allLocalLinksLegal target &&
    kernel.orientedBoundaryLegal target &&
    decide (target.boundaryTriangles = source.boundaryTriangles) &&
    allNewInteriorVerticesInert
      (kernel.createdDecorations source raw.move) &&
    kernel.interiorOccurrence target raw.inverseMove raw.inverseChangedStar &&
    kernel.changedStarLegal target raw.inverseMove raw.inverseChangedStar &&
    kernel.freshNameMatchesMove target raw.inverseMove
      raw.inverseFreshInteriorName &&
    kernel.moveSupportLegal target raw.inverseMove &&
    decide (kernel.applyMove target raw.inverseMove = some source) &&
    kernel.allLocalLinksLegal source &&
    kernel.orientedBoundaryLegal source &&
    allNewInteriorVerticesInert
      (kernel.createdDecorations target raw.inverseMove)

/-- Reverse traversal retains the same two checked local stars and swaps the
two actual move/name witnesses.  It uses literal-inverse naming rather than
falsely claiming that a deleted name is canonical-fresh at the reverse source;
the inverse schema is traversal data, not a fifth forward generator. -/
def RawVerticalOccurrence.reversed
    (_source _target : SimplicialSnapshot)
    (raw : RawVerticalOccurrence) : RawVerticalOccurrence :=
  { schema := raw.schema.inverse
    move := raw.inverseMove
    inverseMove := raw.move
    changedStar := raw.inverseChangedStar
    inverseChangedStar := raw.changedStar
    freshInteriorName := raw.inverseFreshInteriorName
    inverseFreshInteriorName := raw.freshInteriorName
    namingPolicy := .literalInverse
    schemaDigest := verticalSchemaDigest raw.schema.inverse }

theorem replayVerticalOccurrence_reversed
    {environment : SimplicialCertificateReplayEnvironment}
    (kernel : VerticalReplayKernel environment)
    (source target : SimplicialSnapshot) (raw : RawVerticalOccurrence)
    (replayed : replayVerticalOccurrence kernel source target raw = true) :
    replayVerticalOccurrence kernel target source
      (raw.reversed source target) = true := by
  simp only [replayVerticalOccurrence, RawVerticalOccurrence.reversed,
    Bool.and_eq_true, decide_eq_true_eq, VerticalSchema.inverse_inverse]
    at replayed ⊢
  aesop

/-- A certified ground vertical edge in one literal fibre. -/
structure VerticalOccurrence
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    (kernel : VerticalReplayKernel environment)
    (source target : Carrier sphere environment) where
  raw : RawVerticalOccurrence
  replayed :
    replayVerticalOccurrence kernel source.snapshot target.snapshot raw = true

/-- PL-ball semantics for the generalized Work-82 snapshot. -/
structure SimplicialCarrierFacts where
  IsPLBall : SimplicialSnapshot → Prop

/-- Soundness of a general simplicial certificate replay. -/
structure SimplicialCertificateSoundnessAdapter
    (environment : SimplicialCertificateReplayEnvironment)
    (facts : SimplicialCarrierFacts) where
  replay_sound : ∀ carrier certificate,
    environment.replay carrier certificate = true → facts.IsPLBall carrier

/-- Exact PL preservation for one locally replayed interior bistellar move. -/
structure SimplicialBistellarPreservationAdapter
    {environment : SimplicialCertificateReplayEnvironment}
    (kernel : VerticalReplayKernel environment)
    (facts : SimplicialCarrierFacts) where
  checkedMove_preserves : ∀ carrier move next,
    kernel.moveSupportLegal carrier move = true →
      kernel.applyMove carrier move = some next →
        kernel.allLocalLinksLegal next = true →
          kernel.orientedBoundaryLegal next = true →
            facts.IsPLBall carrier → facts.IsPLBall next

/-- Explicit soundness bridge for the Work-81 cone embedding.  It carries the
named Work-81 topology adapters and does not assert an inverse conversion. -/
structure Work81SimplicialLiftAdapter
    (environment : SimplicialCertificateReplayEnvironment)
    (work81Facts : CarrierFactPredicates)
    (facts : SimplicialCarrierFacts) where
  work81Topology : ImportedTopologyAdapters environment.work81 work81Facts
  lift_preserves : ∀ carrier,
    work81Facts.IsPLBall carrier →
      facts.IsPLBall (liftWork81Snapshot carrier)

theorem certifiedSimplicialBall_isPLBall
    {environment : SimplicialCertificateReplayEnvironment}
    {facts : SimplicialCarrierFacts}
    (adapter : SimplicialCertificateSoundnessAdapter environment facts)
    (certified : CertifiedSimplicialBall environment) :
    facts.IsPLBall certified.carrier :=
  adapter.replay_sound certified.carrier certified.certificate certified.replayed

/-- The canonical element crosses the Work-81 seam visibly. -/
theorem C_isPLBall_via_work81Lift
    {work81Facts : CarrierFactPredicates}
    {facts : SimplicialCarrierFacts}
    (environment : SimplicialCertificateReplayEnvironment)
    (adapter : Work81SimplicialLiftAdapter environment work81Facts facts)
    (sphere : SemanticSphere) :
    facts.IsPLBall (C environment sphere).snapshot := by
  apply adapter.lift_preserves
  exact (canonicalWork81Certificate environment sphere).isPLBall
    adapter.work81Topology

namespace VerticalOccurrence

variable {sphere : SemanticSphere}
  {environment : SimplicialCertificateReplayEnvironment}
  {kernel : VerticalReplayKernel environment}
  {source target : Carrier sphere environment}

theorem replay_parts (occurrence : VerticalOccurrence kernel source target) :
    occurrence.raw.schemaDigest =
        verticalSchemaDigest occurrence.raw.schema ∧
      occurrence.raw.move.kind = occurrence.raw.schema.moveKind ∧
      occurrence.raw.inverseMove.kind = occurrence.raw.schema.inverse.moveKind ∧
      canonicalFreshPolicyAccepted source.snapshot occurrence.raw = true ∧
      kernel.freshNameMatchesMove source.snapshot occurrence.raw.move
          occurrence.raw.freshInteriorName = true ∧
      kernel.interiorOccurrence source.snapshot occurrence.raw.move
          occurrence.raw.changedStar = true ∧
      kernel.changedStarLegal source.snapshot occurrence.raw.move
          occurrence.raw.changedStar = true ∧
      kernel.moveSupportLegal source.snapshot occurrence.raw.move = true ∧
      kernel.applyMove source.snapshot occurrence.raw.move =
          some target.snapshot ∧
      kernel.allLocalLinksLegal target.snapshot = true ∧
      kernel.orientedBoundaryLegal target.snapshot = true ∧
      allNewInteriorVerticesInert
          (kernel.createdDecorations source.snapshot occurrence.raw.move) = true ∧
      kernel.interiorOccurrence target.snapshot occurrence.raw.inverseMove
          occurrence.raw.inverseChangedStar = true ∧
      kernel.changedStarLegal target.snapshot occurrence.raw.inverseMove
          occurrence.raw.inverseChangedStar = true ∧
      kernel.freshNameMatchesMove target.snapshot occurrence.raw.inverseMove
          occurrence.raw.inverseFreshInteriorName = true ∧
      kernel.moveSupportLegal target.snapshot
          occurrence.raw.inverseMove = true ∧
      kernel.applyMove target.snapshot occurrence.raw.inverseMove =
          some source.snapshot ∧
      kernel.allLocalLinksLegal source.snapshot = true ∧
      kernel.orientedBoundaryLegal source.snapshot = true ∧
      allNewInteriorVerticesInert
          (kernel.createdDecorations target.snapshot
            occurrence.raw.inverseMove) = true := by
  simpa [replayVerticalOccurrence, Bool.and_eq_true, and_assoc] using
    occurrence.replayed

theorem boundary_preserved (_occurrence : VerticalOccurrence kernel source target) :
    target.snapshot.boundaryTriangles = source.snapshot.boundaryTriangles := by
  exact target.boundary_exact.trans source.boundary_exact.symm

theorem semanticPhi_preserved
    (_occurrence : VerticalOccurrence kernel source target) :
    source.semanticPhi = target.semanticPhi := by
  rfl

def reverse (occurrence : VerticalOccurrence kernel source target) :
    VerticalOccurrence kernel target source where
  raw := occurrence.raw.reversed source.snapshot target.snapshot
  replayed := replayVerticalOccurrence_reversed kernel source.snapshot
    target.snapshot occurrence.raw occurrence.replayed

@[simp] theorem reverse_schema
    (occurrence : VerticalOccurrence kernel source target) :
    occurrence.reverse.raw.schema = occurrence.raw.schema.inverse := by
  rfl

noncomputable def exactEdge
    (occurrence : VerticalOccurrence kernel source target) :
    ExactEdge (Carrier.semanticPhi (sphere := sphere)
      (environment := environment)) where
  source := source
  target := target
  preserves := occurrence.semanticPhi_preserved

/-- The locally replayed forward step preserves the generalized simplicial
PL-ball fact via the named bistellar preservation adapter. -/
theorem preserves_isPLBall
    {facts : SimplicialCarrierFacts}
    (occurrence : VerticalOccurrence kernel source target)
    (adapter : SimplicialBistellarPreservationAdapter kernel facts)
    (sourceIsBall : facts.IsPLBall source.snapshot) :
    facts.IsPLBall target.snapshot := by
  rcases occurrence.replay_parts with
    ⟨_digest, _kind, _inverseKind, _policy, _freshMatch, _interior, _star,
      support, applied, links, boundaryLegal, _created,
      _inverseInterior, _inverseStar, _inverseFreshMatch, _inverseSupport,
      _inverseApplied,
      _sourceLinks, _sourceBoundary, _inverseCreated⟩
  exact adapter.checkedMove_preserves source.snapshot occurrence.raw.move
    target.snapshot support applied links boundaryLegal sourceIsBall

end VerticalOccurrence

/-! ## Explicit finite paths and boundary-fixed terminal isomorphisms -/

inductive VerticalPath
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    (kernel : VerticalReplayKernel environment) :
    Carrier sphere environment → Carrier sphere environment → Type
  | refl (carrier : Carrier sphere environment) : VerticalPath kernel carrier carrier
  | tail {left middle right : Carrier sphere environment}
      (initial : VerticalPath kernel left middle)
      (step : VerticalOccurrence kernel middle right) :
      VerticalPath kernel left right

namespace VerticalPath

variable {sphere : SemanticSphere}
  {environment : SimplicialCertificateReplayEnvironment}
  {kernel : VerticalReplayKernel environment}
  {left right : Carrier sphere environment}

def length : {left right : Carrier sphere environment} →
    VerticalPath kernel left right → Nat
  | _, _, .refl _ => 0
  | _, _, .tail initial _ => initial.length + 1

theorem semanticPhi_preserved (path : VerticalPath kernel left right) :
    left.semanticPhi = right.semanticPhi := by
  induction path with
  | refl => rfl
  | tail initial step inductionHypothesis =>
      exact inductionHypothesis.trans step.semanticPhi_preserved

/-- Every endpoint of an explicit path is still a locally certified simplicial
fibre point by its index; no certificate is reconstructed from homology. -/
def targetCertificate (_path : VerticalPath kernel left right) :
    CertifiedSimplicialBall environment :=
  right.certified

/-- Public enumeration uses deterministic fresh names; theorem-imported or
explicitly reversed paths may instead use literal-inverse naming. -/
def UsesCanonicalNames : {left right : Carrier sphere environment} →
    VerticalPath kernel left right → Prop
  | _, _, .refl _ => True
  | _, _, .tail initial step =>
      UsesCanonicalNames initial ∧
        step.raw.namingPolicy = .canonicalEnumerator

theorem preserves_isPLBall
    {facts : SimplicialCarrierFacts}
    (path : VerticalPath kernel left right)
    (adapter : SimplicialBistellarPreservationAdapter kernel facts)
    (leftIsBall : facts.IsPLBall left.snapshot) :
    facts.IsPLBall right.snapshot := by
  induction path with
  | refl => exact leftIsBall
  | tail initial step inductionHypothesis =>
      exact step.preserves_isPLBall adapter inductionHypothesis

end VerticalPath

def reindexMeshVertex (equivalence : Nat ≃ Nat) : MeshVertex → MeshVertex
  | .boundary vertex => .boundary vertex
  | .interior name => .interior (equivalence name)

def reindexOrientedTetrahedron (equivalence : Nat ≃ Nat)
    (tetrahedron : OrientedTetrahedron) : OrientedTetrahedron :=
  { first := reindexMeshVertex equivalence tetrahedron.first
    second := reindexMeshVertex equivalence tetrahedron.second
    third := reindexMeshVertex equivalence tetrahedron.third
    fourth := reindexMeshVertex equivalence tetrahedron.fourth
    orientation := tetrahedron.orientation }

/-- Reindex every typed interior vertex.  Literal boundary vertices, boundary
triangles, orientations, and list positions are fixed definitionally. -/
def reindexInteriorNames (equivalence : Nat ≃ Nat)
    (carrier : SimplicialSnapshot) : SimplicialSnapshot :=
  { boundaryTriangles := carrier.boundaryTriangles
    tetrahedra := carrier.tetrahedra.map
      (reindexOrientedTetrahedron equivalence) }

@[simp] theorem reindexInteriorNames_boundary (equivalence : Nat ≃ Nat)
    (carrier : SimplicialSnapshot) :
    (reindexInteriorNames equivalence carrier).boundaryTriangles =
      carrier.boundaryTriangles := by
  rfl

/-- Explicit boundary-fixed terminal simplicial reindexing.  Both directions
are stored so a one-way hash collision or stale inverse cannot be evidence. -/
structure BoundaryFixedTerminalIso
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    (left right : Carrier sphere environment) where
  interiorEquiv : Nat ≃ Nat
  forward_exact :
    reindexInteriorNames interiorEquiv left.snapshot = right.snapshot
  backward_exact :
    reindexInteriorNames interiorEquiv.symm right.snapshot = left.snapshot

def replayBoundaryFixedTerminalIso
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    (left right : Carrier sphere environment) (equivalence : Nat ≃ Nat) : Bool :=
  decide (reindexInteriorNames equivalence left.snapshot = right.snapshot) &&
    decide (reindexInteriorNames equivalence.symm right.snapshot = left.snapshot)

theorem BoundaryFixedTerminalIso.replays
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {left right : Carrier sphere environment}
    (isomorphism : BoundaryFixedTerminalIso left right) :
    replayBoundaryFixedTerminalIso left right isomorphism.interiorEquiv = true := by
  simp [replayBoundaryFixedTerminalIso, isomorphism.forward_exact,
    isomorphism.backward_exact]

theorem BoundaryFixedTerminalIso.boundary_fixed
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {left right : Carrier sphere environment}
    (isomorphism : BoundaryFixedTerminalIso left right) :
    left.snapshot.boundaryTriangles = right.snapshot.boundaryTriangles := by
  rw [← isomorphism.forward_exact]
  rfl

/-- A path may end at a carrier whose interior names differ from the target;
the terminal evidence is the explicit boundary-fixed isomorphism above. -/
structure VerticalReduction
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    (kernel : VerticalReplayKernel environment)
    (source target : Carrier sphere environment) where
  terminal : Carrier sphere environment
  path : VerticalPath kernel source terminal
  terminalIso : BoundaryFixedTerminalIso terminal target

/-! ## Explicit semantic-boundary reindexing -/

def boundaryVertexReindex (faceEquiv : Nat ≃ Nat)
    (vertexEquiv : SemanticVertex ≃ SemanticVertex) :
    BoundaryVertex ≃ BoundaryVertex where
  toFun := renameBoundaryVertex faceEquiv vertexEquiv
  invFun := renameBoundaryVertex faceEquiv.symm vertexEquiv.symm
  left_inv := by
    intro vertex
    cases vertex <;> simp [renameBoundaryVertex]
  right_inv := by
    intro vertex
    cases vertex <;> simp [renameBoundaryVertex]

/-- An isomorphic boundary does not enter a literal fibre until this exact
sort-preserving, label-preserving, oriented-chain reindexing is supplied. -/
structure BoundaryReindexCertificate
    (left right : SemanticSphere) where
  semanticIso : OrientedSemanticIso left.boundary right.boundary
  literalBoundary :
    renameBoundary semanticIso.faceEquiv semanticIso.vertexEquiv left.boundary =
      right.boundary
  signedBoundaryExact :
    (tau left.boundary).map
        (renameTriangle semanticIso.faceEquiv semanticIso.vertexEquiv) =
      tau right.boundary

def BoundaryReindexCertificate.ofLiteral
    {left right : SemanticSphere}
    (semanticIso : OrientedSemanticIso left.boundary right.boundary)
    (literalBoundary :
      renameBoundary semanticIso.faceEquiv semanticIso.vertexEquiv left.boundary =
        right.boundary) :
    BoundaryReindexCertificate left right where
  semanticIso := semanticIso
  literalBoundary := literalBoundary
  signedBoundaryExact := by
    calc
      (tau left.boundary).map
          (renameTriangle semanticIso.faceEquiv semanticIso.vertexEquiv) =
          tau (renameBoundary semanticIso.faceEquiv semanticIso.vertexEquiv
            left.boundary) :=
        (tau_rename semanticIso.faceEquiv semanticIso.vertexEquiv
          left.boundary).symm
      _ = tau right.boundary := congrArg tau literalBoundary

abbrev BoundaryAutomorphism (sphere : SemanticSphere) :=
  BoundaryReindexCertificate sphere sphere

/-- Transport between different literal bases remains an explicit record; it
is not a coercion between fibres. -/
structure ReindexedCarrierCertificate
    {leftSphere rightSphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    (source : Carrier leftSphere environment)
    (target : Carrier rightSphere environment) where
  boundaryReindex : BoundaryReindexCertificate leftSphere rightSphere
  transportedBoundary :
    source.snapshot.boundaryTriangles.map
        (renameTriangle boundaryReindex.semanticIso.faceEquiv
          boundaryReindex.semanticIso.vertexEquiv) =
      target.snapshot.boundaryTriangles

/-! ## Relative-ball identification and exact source adapters -/

/-- Stable Work-79 predicate identifiers retained literally. -/
def samePLBallPredicateId : String := "boundary_fibration.same_pl_ball"
def boundaryLiteralTauPredicateId : String :=
  "boundary_fibration.boundary_literal_tau"
def replayRelativeBistellarPredicateId : String :=
  "boundary_fibration.replay_relative_bistellar"
def inertDecorationTransportPredicateId : String :=
  "boundary_fibration.inert_decoration_transport"
def finitePLTriangulationPredicateId : String :=
  "boundary_fibration.finite_pl_triangulation"
def explicitPLHomeomorphismPredicateId : String :=
  "boundary_fibration.explicit_pl_homeomorphism"
def pachnerMoveTranslationPredicateId : String :=
  "boundary_fibration.pachner_move_translation"
def casaliSourceTrustId : String := "source_trust.casali_pin"
def pachnerSourceTrustId : String := "source_trust.pachner_pin"

theorem predicateIds_exact :
    [samePLBallPredicateId, boundaryLiteralTauPredicateId,
      replayRelativeBistellarPredicateId, inertDecorationTransportPredicateId,
      finitePLTriangulationPredicateId, explicitPLHomeomorphismPredicateId,
      pachnerMoveTranslationPredicateId, casaliSourceTrustId,
      pachnerSourceTrustId] =
    ["boundary_fibration.same_pl_ball",
      "boundary_fibration.boundary_literal_tau",
      "boundary_fibration.replay_relative_bistellar",
      "boundary_fibration.inert_decoration_transport",
      "boundary_fibration.finite_pl_triangulation",
      "boundary_fibration.explicit_pl_homeomorphism",
      "boundary_fibration.pachner_move_translation",
      "source_trust.casali_pin", "source_trust.pachner_pin"] := by
  rfl

/-- Finiteness is witnessed by the two literal list lengths. -/
def FinitePLTriangulation (carrier : SimplicialSnapshot) : Prop :=
  ∃ boundaryCount tetrahedronCount,
    carrier.boundaryTriangles.length = boundaryCount ∧
      carrier.tetrahedra.length = tetrahedronCount

theorem finitePLTriangulation (carrier : SimplicialSnapshot) :
    FinitePLTriangulation carrier := by
  exact ⟨carrier.boundaryTriangles.length, carrier.tetrahedra.length,
    rfl, rfl⟩

def BoundaryAgrees (left right : SimplicialSnapshot) : Prop :=
  left.boundaryTriangles = right.boundaryTriangles

def BoundaryLiteralTau (sphere : SemanticSphere)
    (carrier : SimplicialSnapshot) : Prop :=
  carrier.boundaryTriangles = tau sphere.boundary

def BoundaryConventionSelected (sphere : SemanticSphere)
    (left right : SimplicialSnapshot) : Prop :=
  BoundaryLiteralTau sphere left ∧ BoundaryLiteralTau sphere right ∧
    BoundaryAgrees left right

/-- Source-specific predicates not derivable from list finiteness or boundary
equality. -/
structure RelativeTopologyPredicates where
  SameCompactPLManifold : SimplicialSnapshot → SimplicialSnapshot → Prop
  PLHomeomorphic : SimplicialSnapshot → SimplicialSnapshot → Prop
  MovesReplayLocally : SimplicialSnapshot → SimplicialSnapshot → Prop
  DecorationTransportIsInert : SimplicialSnapshot → SimplicialSnapshot → Prop
  SourceMovesTranslated : SimplicialSnapshot → SimplicialSnapshot → Prop

/-- Named relative `B^3` uniqueness implication.  This is an imported
topological bridge, not a computed classifier. -/
structure PLBallUniquenessAdapter
    (facts : SimplicialCarrierFacts)
    (topology : RelativeTopologyPredicates) where
  same_pl_ball : ∀ left right,
    facts.IsPLBall left → facts.IsPLBall right →
      topology.SameCompactPLManifold left right
  explicit_pl_homeomorphism : ∀ left right,
    facts.IsPLBall left → facts.IsPLBall right →
      topology.PLHomeomorphic left right

structure RelativeBallIdentification
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    (facts : SimplicialCarrierFacts)
    (topology : RelativeTopologyPredicates)
    (left right : Carrier sphere environment) where
  leftPLBall : facts.IsPLBall left.snapshot
  rightPLBall : facts.IsPLBall right.snapshot
  samePLBall : topology.SameCompactPLManifold left.snapshot right.snapshot
  explicitPLHomeomorphism : topology.PLHomeomorphic left.snapshot right.snapshot

theorem identifyCertifiedBalls
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {facts : SimplicialCarrierFacts}
    {topology : RelativeTopologyPredicates}
    (soundness : SimplicialCertificateSoundnessAdapter environment facts)
    (uniqueness : PLBallUniquenessAdapter facts topology)
    (left right : Carrier sphere environment) :
    RelativeBallIdentification facts topology left right := by
  have leftBall := certifiedSimplicialBall_isPLBall soundness left.certified
  have rightBall := certifiedSimplicialBall_isPLBall soundness right.certified
  exact
    { leftPLBall := leftBall
      rightPLBall := rightBall
      samePLBall := uniqueness.same_pl_ball left.snapshot right.snapshot
        leftBall rightBall
      explicitPLHomeomorphism :=
        uniqueness.explicit_pl_homeomorphism left.snapshot right.snapshot
          leftBall rightBall }

/-- All local clauses required to instantiate both Work-79 source records. -/
structure RelativeSourceBridge
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {facts : SimplicialCarrierFacts}
    (topology : RelativeTopologyPredicates)
    (left right : Carrier sphere environment) where
  identification : RelativeBallIdentification facts topology left right
  replayRelativeBistellar :
    topology.MovesReplayLocally left.snapshot right.snapshot
  inertDecorationTransport :
    topology.DecorationTransportIsInert left.snapshot right.snapshot
  pachnerMoveTranslation :
    topology.SourceMovesTranslated left.snapshot right.snapshot

namespace RelativeSourceBridge

variable {sphere : SemanticSphere}
  {environment : SimplicialCertificateReplayEnvironment}
  {facts : SimplicialCarrierFacts}
  {topology : RelativeTopologyPredicates}
  {left right : Carrier sphere environment}

def casaliObligations
    (bridge : RelativeSourceBridge (facts := facts) topology left right) :
    CasaliAdapterObligations SimplicialSnapshot FinitePLTriangulation
      topology.SameCompactPLManifold BoundaryAgrees (BoundaryLiteralTau sphere)
      topology.MovesReplayLocally topology.DecorationTransportIsInert where
  left := left.snapshot
  right := right.snapshot
  leftFinite := finitePLTriangulation left.snapshot
  rightFinite := finitePLTriangulation right.snapshot
  sameManifold := bridge.identification.samePLBall
  sourceBoundaryAgreement := by
    exact left.boundary_exact.trans right.boundary_exact.symm
  leftBoundaryAdapter := left.boundary_exact
  rightBoundaryAdapter := right.boundary_exact
  replayAdapter := bridge.replayRelativeBistellar
  decorationAdapter := bridge.inertDecorationTransport

def pachnerObligations
    (bridge : RelativeSourceBridge (facts := facts) topology left right) :
    PachnerAdapterObligations SimplicialSnapshot FinitePLTriangulation
      topology.PLHomeomorphic (BoundaryConventionSelected sphere)
      topology.SourceMovesTranslated where
  left := left.snapshot
  right := right.snapshot
  leftFinite := finitePLTriangulation left.snapshot
  rightFinite := finitePLTriangulation right.snapshot
  plHomeomorphic := bridge.identification.explicitPLHomeomorphism
  boundaryConvention :=
    ⟨left.boundary_exact, right.boundary_exact,
      left.boundary_exact.trans right.boundary_exact.symm⟩
  moveTranslation := bridge.pachnerMoveTranslation

def casaliPin
    (bridge : RelativeSourceBridge (facts := facts) topology left right) :=
  pinCasaliAdapter bridge.casaliObligations

def pachnerPin
    (bridge : RelativeSourceBridge (facts := facts) topology left right) :=
  pinPachnerAdapter bridge.pachnerObligations

end RelativeSourceBridge

/-! ## Conditional imported connectivity -/

/-- An adapter failure is data, not a negative connectivity theorem. -/
inductive AdapterDebtKind where
  | uncertifiedPLBall
  | nonliteralBoundary
  | missingPLBallUniqueness
  | missingRelativeReplay
  | missingInertTransport
  | missingMoveTranslation
  | missingSourceImport
deriving DecidableEq, Repr

structure AdapterDebt where
  kind : AdapterDebtKind
  detail : String
deriving DecidableEq, Repr

inductive RelativeBridgeAttempt
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {facts : SimplicialCarrierFacts}
    (topology : RelativeTopologyPredicates)
    (left right : Carrier sphere environment) where
  | ready (bridge : RelativeSourceBridge (facts := facts) topology left right)
  | debt (failure : AdapterDebt)

/-- Both exact Work-79 pins are visible.  The path-existence proposition is
inside the trusted Casali result; the Pachner pin supplies the separately
checked ambient convention/translation record. -/
structure ImportedRelativeBistellarConnectivity
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {facts : SimplicialCarrierFacts}
    {topology : RelativeTopologyPredicates}
    {left right : Carrier sphere environment}
    (kernel : VerticalReplayKernel environment)
    (bridge : RelativeSourceBridge (facts := facts) topology left right) where
  casali : TrustedExternalResult .casaliFixedBoundary
    (CasaliAdapterObligations SimplicialSnapshot FinitePLTriangulation
      topology.SameCompactPLManifold BoundaryAgrees (BoundaryLiteralTau sphere)
      topology.MovesReplayLocally topology.DecorationTransportIsInert)
    (Nonempty (VerticalReduction kernel left right))
  casaliPinExact : casali.adapter =
    RelativeSourceBridge.casaliPin (facts := facts) bridge
  pachner : PinnedSourceAdapter .pachnerShellings
    (PachnerAdapterObligations SimplicialSnapshot FinitePLTriangulation
      topology.PLHomeomorphic (BoundaryConventionSelected sphere)
      topology.SourceMovesTranslated)
  pachnerPinExact : pachner =
    RelativeSourceBridge.pachnerPin (facts := facts) bridge

theorem verticalConnectivity_relative
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {facts : SimplicialCarrierFacts}
    {topology : RelativeTopologyPredicates}
    {left right : Carrier sphere environment}
    {kernel : VerticalReplayKernel environment}
    {bridge : RelativeSourceBridge (facts := facts) topology left right}
    (imported : ImportedRelativeBistellarConnectivity kernel bridge) :
    Nonempty (VerticalReduction kernel left right) :=
  imported.casali.result

/-- Specialization to the canonical cone is still relative to the exact
adapter package for this pair. -/
theorem reducesToCanonical_relative
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {facts : SimplicialCarrierFacts}
    {topology : RelativeTopologyPredicates}
    (source : Carrier sphere environment)
    (kernel : VerticalReplayKernel environment)
    (bridge : RelativeSourceBridge (facts := facts) topology source
      (C environment sphere))
    (imported : ImportedRelativeBistellarConnectivity kernel bridge) :
    Nonempty (VerticalReduction kernel source (C environment sphere)) :=
  imported.casali.result

/-! ## Bounded search is `FOUND` or `UNKNOWN`, never disconnected -/

structure SearchLimits where
  depthLimit : Nat
  stateLimit : Nat
  queueLimit : Nat
deriving DecidableEq, Repr

inductive UnknownReason where
  | depthExhausted
  | stateLimitExhausted
  | queueLimitExhausted
deriving DecidableEq, Repr

inductive BoundedSearchOutcome
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    (kernel : VerticalReplayKernel environment)
    (source target : Carrier sphere environment) where
  | found (reduction : VerticalReduction kernel source target)
  | unknown (reason : UnknownReason)

structure BoundedVerticalSearch
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    (kernel : VerticalReplayKernel environment) where
  run : ∀ source target : Carrier sphere environment,
    SearchLimits → BoundedSearchOutcome kernel source target
  foundUsesCanonicalNames : ∀ source target limits reduction,
    run source target limits = .found reduction →
      VerticalPath.UsesCanonicalNames reduction.path

theorem boundedSearch_found_uses_canonical_names
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {kernel : VerticalReplayKernel environment}
    (search : BoundedVerticalSearch (sphere := sphere) kernel)
    {source target : Carrier sphere environment}
    {limits : SearchLimits}
    {reduction : VerticalReduction kernel source target}
    (found : search.run source target limits = .found reduction) :
    VerticalPath.UsesCanonicalNames reduction.path :=
  search.foundUsesCanonicalNames source target limits reduction found

theorem boundedSearch_found_or_unknown
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {kernel : VerticalReplayKernel environment}
    (search : BoundedVerticalSearch (sphere := sphere) kernel)
    (source target : Carrier sphere environment)
    (limits : SearchLimits) :
    (∃ reduction, search.run source target limits =
        .found reduction) ∨
      (∃ reason, search.run source target limits = .unknown reason) := by
  cases resultEquality : search.run source target limits with
  | found reduction => exact Or.inl ⟨reduction, rfl⟩
  | unknown reason => exact Or.inr ⟨reason, rfl⟩

/-- Every bounded invocation is total, a much weaker statement than eventual
discovery. -/
def BoundedSearchTotal
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {kernel : VerticalReplayKernel environment}
    (search : BoundedVerticalSearch (sphere := sphere) kernel) : Prop :=
  ∀ source target limits, ∃ outcome,
    search.run source target limits = outcome

theorem boundedSearchTotal
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {kernel : VerticalReplayKernel environment}
    (search : BoundedVerticalSearch (sphere := sphere) kernel) :
    BoundedSearchTotal (sphere := sphere) search := by
  intro source target limits
  exact ⟨search.run source target limits, rfl⟩

/-- Separate completeness obligation for the explicit finite-branching
enumerator.  No inhabitant is supplied in this file. -/
def ExplicitPathEnumerationComplete
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {kernel : VerticalReplayKernel environment}
    (search : BoundedVerticalSearch (sphere := sphere) kernel) : Prop :=
  ∀ source target,
    Nonempty (VerticalReduction kernel source target) →
      ∃ limits reduction,
        search.run source target limits = .found reduction

/-- Eventual discovery follows only after both a source-relative existence
result and the independent enumeration-completeness obligation are supplied. -/
theorem eventualDiscovery_relative
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {facts : SimplicialCarrierFacts}
    {topology : RelativeTopologyPredicates}
    {kernel : VerticalReplayKernel environment}
    {left right : Carrier sphere environment}
    {bridge : RelativeSourceBridge (facts := facts) topology left right}
    (search : BoundedVerticalSearch (sphere := sphere) kernel)
    (enumerates : ExplicitPathEnumerationComplete (sphere := sphere) search)
    (imported : ImportedRelativeBistellarConnectivity kernel bridge) :
    ∃ limits reduction,
      search.run left right limits = .found reduction := by
  exact enumerates left right imported.casali.result

/-- Deliberately uninhabited global coverage target. -/
def UnconditionalVerticalCoverage
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    (kernel : VerticalReplayKernel environment) : Prop :=
  ∀ left right : Carrier sphere environment,
    Nonempty (VerticalReduction kernel left right)

/-- Deliberately uninhabited uniform numerical bound target. -/
def HasUniformPracticalBound
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {kernel : VerticalReplayKernel environment}
    (search : BoundedVerticalSearch (sphere := sphere) kernel) : Prop :=
  ∃ bound, ∀ source target,
    ∃ reduction,
      search.run source target
        { depthLimit := bound, stateLimit := bound, queueLimit := bound } =
          .found reduction

/-! ## Adversarial finite guards -/

theorem interior_guard_false_rejects
    {environment : SimplicialCertificateReplayEnvironment}
    (kernel : VerticalReplayKernel environment)
    (source target : SimplicialSnapshot) (raw : RawVerticalOccurrence)
    (notInterior :
      kernel.interiorOccurrence source raw.move raw.changedStar = false) :
    replayVerticalOccurrence kernel source target raw = false := by
  simp [replayVerticalOccurrence, notInterior]

theorem changed_boundary_rejects
    {environment : SimplicialCertificateReplayEnvironment}
    (kernel : VerticalReplayKernel environment)
    (source target : SimplicialSnapshot) (raw : RawVerticalOccurrence)
    (changed : target.boundaryTriangles ≠ source.boundaryTriangles) :
    replayVerticalOccurrence kernel source target raw = false := by
  simp [replayVerticalOccurrence, changed]

theorem stale_inverse_rejects
    {environment : SimplicialCertificateReplayEnvironment}
    (kernel : VerticalReplayKernel environment)
    (source target : SimplicialSnapshot) (raw : RawVerticalOccurrence)
    (stale : kernel.applyMove target raw.inverseMove ≠ some source) :
    replayVerticalOccurrence kernel source target raw = false := by
  simp [replayVerticalOccurrence, stale]

theorem wrong_digest_rejects
    {environment : SimplicialCertificateReplayEnvironment}
    (kernel : VerticalReplayKernel environment)
    (source target : SimplicialSnapshot) (raw : RawVerticalOccurrence)
    (wrong : raw.schemaDigest ≠ verticalSchemaDigest raw.schema) :
    replayVerticalOccurrence kernel source target raw = false := by
  simp [replayVerticalOccurrence, wrong]

theorem fresh_name_move_mismatch_rejects
    {environment : SimplicialCertificateReplayEnvironment}
    (kernel : VerticalReplayKernel environment)
    (source target : SimplicialSnapshot) (raw : RawVerticalOccurrence)
    (mismatch :
      kernel.freshNameMatchesMove source raw.move raw.freshInteriorName = false) :
    replayVerticalOccurrence kernel source target raw = false := by
  simp [replayVerticalOccurrence, mismatch]

@[simp] theorem reversed_uses_literal_inverse_naming
    (source target : SimplicialSnapshot) (raw : RawVerticalOccurrence) :
    (raw.reversed source target).namingPolicy = .literalInverse := by
  rfl

theorem literal_boundary_mismatch_not_in_fibre
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    (certified : CertifiedSimplicialBall environment)
    (mismatch : certified.carrier.boundaryTriangles ≠ tau sphere.boundary) :
    ¬ ∃ fibre : Carrier sphere environment, fibre.certified = certified := by
  rintro ⟨fibre, equality⟩
  apply mismatch
  rw [← equality]
  exact fibre.boundary_exact

theorem unknown_is_not_disconnection
    {sphere : SemanticSphere}
    {environment : SimplicialCertificateReplayEnvironment}
    {kernel : VerticalReplayKernel environment}
    {source target : Carrier sphere environment}
    (reason : UnknownReason)
    (reduction : VerticalReduction kernel source target) :
    BoundedSearchOutcome.unknown (kernel := kernel) reason ≠
      BoundedSearchOutcome.found reduction := by
  intro equality
  cases equality

end EnvLean.BoundaryFibration

#print axioms EnvLean.BoundaryFibration.C_boundary
#print axioms EnvLean.BoundaryFibration.generalSnapshot_represents_multiple_interiors
#print axioms EnvLean.BoundaryFibration.fourInteriorTetrahedron_ne_liftCone
#print axioms EnvLean.BoundaryFibration.C_isPLBall_via_work81Lift
#print axioms EnvLean.BoundaryFibration.VerticalSchema.inverse_inverse
#print axioms EnvLean.BoundaryFibration.Mv_complete
#print axioms EnvLean.BoundaryFibration.canonicalFreshInteriorName_gt_each
#print axioms EnvLean.BoundaryFibration.VerticalOccurrence.replay_parts
#print axioms EnvLean.BoundaryFibration.replayVerticalOccurrence_reversed
#print axioms EnvLean.BoundaryFibration.VerticalOccurrence.preserves_isPLBall
#print axioms EnvLean.BoundaryFibration.VerticalPath.preserves_isPLBall
#print axioms EnvLean.BoundaryFibration.BoundaryFixedTerminalIso.replays
#print axioms EnvLean.BoundaryFibration.BoundaryReindexCertificate.ofLiteral
#print axioms EnvLean.BoundaryFibration.verticalConnectivity_relative
#print axioms EnvLean.BoundaryFibration.reducesToCanonical_relative
#print axioms EnvLean.BoundaryFibration.eventualDiscovery_relative
#print axioms EnvLean.BoundaryFibration.predicateIds_exact
#print axioms EnvLean.BoundaryFibration.interior_guard_false_rejects
#print axioms EnvLean.BoundaryFibration.fresh_name_move_mismatch_rejects
#print axioms EnvLean.BoundaryFibration.boundedSearch_found_uses_canonical_names
#print axioms EnvLean.BoundaryFibration.unknown_is_not_disconnection
