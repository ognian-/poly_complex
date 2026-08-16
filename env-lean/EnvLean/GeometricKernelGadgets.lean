import EnvLean.GeometricPresentation

set_option linter.style.header false

/-!
# Work 85: geometric interface obstructions and the final move parameters

This file closes the geometric-lift gate for the eighteen frozen Work-84
candidate rows.  The conclusion is deliberately narrow: those literal
patches cannot be replaced inside a closed oriented semantic sphere while the
complement is fixed and their vertex-only interface is retained.  It is not a
claim that another presentation with explicit collars cannot work.

The final horizontal schema type is consequently empty and the total schema
type is equivalent to Work 82's four vertical schemas.  The correction-wallet
pair retains an open, conditional whole-sphere extension template.  A
template is not an equation of `E_geom`; membership requires a separate typed
whole-sphere witness and an explicit equation index.
-/

namespace EnvLean.GeometricKernelGadgets

open EnvLean.GeometricKernelContracts
open EnvLean.ArithmeticMacroball
open EnvLean.BoundaryFibration
open EnvLean.GeometricPresentation

universe u v w x z

/-! ## The exact eighteen-row Work-84 index -/

/-- Closed row type for the nine inverse pairs.  Its equivalence with the
Work-84 kind/direction census prevents an omitted, duplicated, or invented
Work-85 disposition. -/
inductive Work85CandidateRow where
  | zeroPortForward
  | zeroPortReverse
  | localFaceForward
  | localFaceReverse
  | neutralOneForward
  | neutralOneReverse
  | adjacentFactorForward
  | adjacentFactorReverse
  | signPairForward
  | signPairReverse
  | zeroScaffoldForward
  | zeroScaffoldReverse
  | sectorSplitForward
  | sectorSplitReverse
  | oppositeSignForward
  | oppositeSignReverse
  | correctionWalletForward
  | correctionWalletReverse
deriving DecidableEq, Repr

namespace Work85CandidateRow

def kind : Work85CandidateRow → SchemaKind
  | .zeroPortForward | .zeroPortReverse => .zeroPortTransport
  | .localFaceForward | .localFaceReverse => .localFaceIsolation
  | .neutralOneForward | .neutralOneReverse => .neutralOneInsertionRemoval
  | .adjacentFactorForward | .adjacentFactorReverse =>
      .adjacentFactorTransposition
  | .signPairForward | .signPairReverse => .signPairTransport
  | .zeroScaffoldForward | .zeroScaffoldReverse => .zeroScaffoldReduction
  | .sectorSplitForward | .sectorSplitReverse => .sharedVertexSectorSplit
  | .oppositeSignForward | .oppositeSignReverse => .oppositeSignedBirthDeath
  | .correctionWalletForward | .correctionWalletReverse =>
      .correctionWalletTransport

def direction : Work85CandidateRow → SchemaDirection
  | .zeroPortForward | .localFaceForward | .neutralOneForward
  | .adjacentFactorForward | .signPairForward | .zeroScaffoldForward
  | .sectorSplitForward | .oppositeSignForward
  | .correctionWalletForward => .forward
  | .zeroPortReverse | .localFaceReverse | .neutralOneReverse
  | .adjacentFactorReverse | .signPairReverse | .zeroScaffoldReverse
  | .sectorSplitReverse | .oppositeSignReverse
  | .correctionWalletReverse => .reverse

def ofKindDirection : SchemaKind × SchemaDirection → Work85CandidateRow
  | ⟨.zeroPortTransport, .forward⟩ => .zeroPortForward
  | ⟨.zeroPortTransport, .reverse⟩ => .zeroPortReverse
  | ⟨.localFaceIsolation, .forward⟩ => .localFaceForward
  | ⟨.localFaceIsolation, .reverse⟩ => .localFaceReverse
  | ⟨.neutralOneInsertionRemoval, .forward⟩ => .neutralOneForward
  | ⟨.neutralOneInsertionRemoval, .reverse⟩ => .neutralOneReverse
  | ⟨.adjacentFactorTransposition, .forward⟩ => .adjacentFactorForward
  | ⟨.adjacentFactorTransposition, .reverse⟩ => .adjacentFactorReverse
  | ⟨.signPairTransport, .forward⟩ => .signPairForward
  | ⟨.signPairTransport, .reverse⟩ => .signPairReverse
  | ⟨.zeroScaffoldReduction, .forward⟩ => .zeroScaffoldForward
  | ⟨.zeroScaffoldReduction, .reverse⟩ => .zeroScaffoldReverse
  | ⟨.sharedVertexSectorSplit, .forward⟩ => .sectorSplitForward
  | ⟨.sharedVertexSectorSplit, .reverse⟩ => .sectorSplitReverse
  | ⟨.oppositeSignedBirthDeath, .forward⟩ => .oppositeSignForward
  | ⟨.oppositeSignedBirthDeath, .reverse⟩ => .oppositeSignReverse
  | ⟨.correctionWalletTransport, .forward⟩ => .correctionWalletForward
  | ⟨.correctionWalletTransport, .reverse⟩ => .correctionWalletReverse

def kindDirectionEquiv :
    Work85CandidateRow ≃ SchemaKind × SchemaDirection where
  toFun := fun row => ⟨row.kind, row.direction⟩
  invFun := ofKindDirection
  left_inv := by intro row; cases row <;> rfl
  right_inv := by
    intro pair
    rcases pair with ⟨kind, direction⟩
    cases kind <;> cases direction <;> rfl

@[simp] theorem kindDirectionEquiv_apply (row : Work85CandidateRow) :
    kindDirectionEquiv row = ⟨row.kind, row.direction⟩ := rfl

@[simp] theorem ofKindDirection_kind_direction (row : Work85CandidateRow) :
    ofKindDirection ⟨row.kind, row.direction⟩ = row := by
  cases row <;> rfl

def allRows : List Work85CandidateRow :=
  [.zeroPortForward, .zeroPortReverse,
    .localFaceForward, .localFaceReverse,
    .neutralOneForward, .neutralOneReverse,
    .adjacentFactorForward, .adjacentFactorReverse,
    .signPairForward, .signPairReverse,
    .zeroScaffoldForward, .zeroScaffoldReverse,
    .sectorSplitForward, .sectorSplitReverse,
    .oppositeSignForward, .oppositeSignReverse,
    .correctionWalletForward, .correctionWalletReverse]

@[simp] theorem allRows_length : allRows.length = 18 := rfl

theorem allRows_nodup : allRows.Nodup := by
  decide

theorem allRows_complete (row : Work85CandidateRow) : row ∈ allRows := by
  cases row <;> simp [allRows]

end Work85CandidateRow

def candidateIndexEquiv
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch) :
    Fin presentation.family.schemaCount ≃ Work85CandidateRow :=
  presentation.admittedCensus.trans Work85CandidateRow.kindDirectionEquiv.symm

def candidateIndex
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (row : Work85CandidateRow) : Fin presentation.family.schemaCount :=
  (candidateIndexEquiv presentation).symm row

@[simp] theorem candidateIndex_row_replay
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (row : Work85CandidateRow) :
    candidateIndexEquiv presentation (candidateIndex presentation row) = row :=
  (candidateIndexEquiv presentation).apply_symm_apply row

/-! ## A uniform oriented closed-surface obstruction -/

/-- Literal directed incidences of a selected polygonal patch.  Interface
edges are cells explicitly declared by the schema; two named interface
vertices do not manufacture an interface edge. -/
structure OrientedPatchBoundary (Edge : Type u) where
  forwardIncidences : Edge → Nat
  reverseIncidences : Edge → Nat
  interfaceEdge : Edge → Prop

namespace OrientedPatchBoundary

def selectedIncidences {Edge : Type u}
    (boundary : OrientedPatchBoundary Edge) (edge : Edge) : Nat :=
  boundary.forwardIncidences edge + boundary.reverseIncidences edge

def Exposed {Edge : Type u}
    (boundary : OrientedPatchBoundary Edge) (edge : Edge) : Prop :=
  boundary.selectedIncidences edge = 1

def SameDirectionConflict {Edge : Type u}
    (boundary : OrientedPatchBoundary Edge) (edge : Edge) : Prop :=
  2 ≤ boundary.forwardIncidences edge ∨
    2 ≤ boundary.reverseIncidences edge

def NoSameDirectionConflict {Edge : Type u}
    (boundary : OrientedPatchBoundary Edge) : Prop :=
  ∀ edge, boundary.forwardIncidences edge ≤ 1 ∧
    boundary.reverseIncidences edge ≤ 1

end OrientedPatchBoundary

/-- A hypothetical unchanged complement in a closed oriented surface.  Every
edge has exactly one forward and one reverse face incidence, and every edge
seen by both selected patch and complement belongs to the literal interface. -/
structure ClosedOrientedUnchangedExtension
    {Edge : Type u} (boundary : OrientedPatchBoundary Edge) where
  complementForward : Edge → Nat
  complementReverse : Edge → Nat
  forwardClosed : ∀ edge,
    boundary.forwardIncidences edge + complementForward edge = 1
  reverseClosed : ∀ edge,
    boundary.reverseIncidences edge + complementReverse edge = 1
  intersectionIsInterface : ∀ edge,
    0 < boundary.selectedIncidences edge →
    0 < complementForward edge + complementReverse edge →
    boundary.interfaceEdge edge

namespace ClosedOrientedUnchangedExtension

theorem exposed_edge_is_interface
    {Edge : Type u} {boundary : OrientedPatchBoundary Edge}
    (extension : ClosedOrientedUnchangedExtension boundary)
    {edge : Edge} (exposed : boundary.Exposed edge) :
    boundary.interfaceEdge edge := by
  have selectedPositive : 0 < boundary.selectedIncidences edge := by
    unfold OrientedPatchBoundary.Exposed at exposed
    omega
  have complementPositive :
      0 < extension.complementForward edge + extension.complementReverse edge := by
    have forwardClosed := extension.forwardClosed edge
    have reverseClosed := extension.reverseClosed edge
    unfold OrientedPatchBoundary.Exposed
      OrientedPatchBoundary.selectedIncidences at exposed
    omega
  exact extension.intersectionIsInterface edge selectedPositive complementPositive

theorem same_direction_conflict_impossible
    {Edge : Type u} {boundary : OrientedPatchBoundary Edge}
    (extension : ClosedOrientedUnchangedExtension boundary)
    {edge : Edge} (conflict : boundary.SameDirectionConflict edge) : False := by
  rcases conflict with forwardConflict | reverseConflict
  · have closed := extension.forwardClosed edge
    omega
  · have closed := extension.reverseClosed edge
    omega

end ClosedOrientedUnchangedExtension

/-- One exposed edge outside the declared interface is a symbolic,
label-independent obstruction. -/
structure InterfaceClosureObstruction
    {Edge : Type u} (boundary : OrientedPatchBoundary Edge) where
  witnessEdge : Edge
  exposed : boundary.Exposed witnessEdge
  outsideInterface : ¬ boundary.interfaceEdge witnessEdge

namespace InterfaceClosureObstruction

theorem no_closed_oriented_unchanged_extension
    {Edge : Type u} {boundary : OrientedPatchBoundary Edge}
    (obstruction : InterfaceClosureObstruction boundary) :
    ¬ Nonempty (ClosedOrientedUnchangedExtension boundary) := by
  rintro ⟨extension⟩
  exact obstruction.outsideInterface
    (extension.exposed_edge_is_interface obstruction.exposed)

end InterfaceClosureObstruction

structure SameDirectionOrientationObstruction
    {Edge : Type u} (boundary : OrientedPatchBoundary Edge) where
  witnessEdge : Edge
  conflict : boundary.SameDirectionConflict witnessEdge

namespace SameDirectionOrientationObstruction

theorem no_closed_oriented_extension
    {Edge : Type u} {boundary : OrientedPatchBoundary Edge}
    (obstruction : SameDirectionOrientationObstruction boundary) :
    ¬ Nonempty (ClosedOrientedUnchangedExtension boundary) := by
  rintro ⟨extension⟩
  exact extension.same_direction_conflict_impossible obstruction.conflict

end SameDirectionOrientationObstruction

/-! ## Literal endpoint extraction and typed patch reindexing -/

/-- The directed name of one actual edge in a Work-80 polygonal face cycle. -/
def directedBoundaryEdgeName
    (edge : SemanticVertex × SemanticVertex) : Nat × Nat :=
  (edge.1.name, edge.2.name)

/-- The complete directed incidence word computed from the literal Work-80
face cycles.  No incidence count is supplied separately. -/
def work80OrientedEdgeNames (boundary : RawSemanticBoundary) : List (Nat × Nat) :=
  (boundaryEdges boundary).map directedBoundaryEdgeName

/-- Canonical undirected edge code used by the Python Work-85 audit. -/
def canonicalBoundaryEdge (edge : Nat × Nat) : Nat × Nat :=
  (min edge.1 edge.2, max edge.1 edge.2)

/-- Work 84 froze outer-interface *vertices*.  Consequently its literal
declared interface-edge list is empty: two interface vertices do not silently
declare the edge between them. -/
def declaredInterfaceEdges
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (_patch : SemanticLocalPatch CellKind IncidenceKind PortKind) :
    List (Nat × Nat) := []

/-- The oriented patch boundary is computed, edge by edge, from the actual
Work-80 face-cycle incidence word. -/
def orientedPatchBoundaryOfWork80 (boundary : RawSemanticBoundary) :
    OrientedPatchBoundary (Nat × Nat) where
  forwardIncidences := fun edge =>
    (work80OrientedEdgeNames boundary).count (canonicalBoundaryEdge edge)
  reverseIncidences := fun edge =>
    let canonical := canonicalBoundaryEdge edge
    (work80OrientedEdgeNames boundary).count (canonical.2, canonical.1)
  interfaceEdge := fun _ => False

/-- A verified Work-84/Work-80 adapter.  The only extra replay beyond the
existing componentwise `PatchBoundaryReplay` says that label substitution
does not alter the directed face-cycle name word.  In particular callers can
no longer provide an arbitrary `boundaryOf` function. -/
structure LiteralBoundaryExtraction
    (CellKind : Type u) (IncidenceKind : Type v) (PortKind : Type w) where
  work80BoundaryOf : SemanticLocalPatch CellKind IncidenceKind PortKind →
    RawSemanticBoundary
  structuralReplay : ∀ patch,
    PatchBoundaryReplay patch (work80BoundaryOf patch)
  edgeCoverage : ∀ patch
      (edge : Fin (boundaryEdges (work80BoundaryOf patch)).length),
    ∃ incidence : Fin patch.changedIncidences.length,
      (structuralReplay patch).incidenceEdge incidence = edge
  edgeNamesSubstitutionReplay : ∀ patch substitution,
    work80OrientedEdgeNames (work80BoundaryOf (patch.substitute substitution)) =
      work80OrientedEdgeNames (work80BoundaryOf patch)

namespace LiteralBoundaryExtraction

/-- Every literal Work-80 face-cycle edge is the replay of a Work-84 changed
incidence; the older one-way injection is strengthened to exact coverage. -/
theorem everyWork80EdgeReplayed
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind)
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind)
    (edge : Fin (boundaryEdges (extraction.work80BoundaryOf patch)).length) :
    ∃ incidence : Fin patch.changedIncidences.length,
      (extraction.structuralReplay patch).incidenceEdge incidence = edge :=
  extraction.edgeCoverage patch edge

def boundaryOf
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind)
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) :
    OrientedPatchBoundary (Nat × Nat) :=
  orientedPatchBoundaryOfWork80 (extraction.work80BoundaryOf patch)

@[simp] theorem forwardIncidences_replay
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind)
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind)
    (edge : Nat × Nat) :
    (extraction.boundaryOf patch).forwardIncidences edge =
      (work80OrientedEdgeNames (extraction.work80BoundaryOf patch)).count
        (canonicalBoundaryEdge edge) := rfl

@[simp] theorem reverseIncidences_replay
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind)
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind)
    (edge : Nat × Nat) :
    (extraction.boundaryOf patch).reverseIncidences edge =
      (work80OrientedEdgeNames (extraction.work80BoundaryOf patch)).count
        ((canonicalBoundaryEdge edge).2, (canonicalBoundaryEdge edge).1) := rfl

/-- Edgewise exactness: selected multiplicity is precisely the sum of the two
directions computed from the literal polygonal incidence word. -/
theorem selectedIncidences_replay
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind)
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind)
    (edge : Nat × Nat) :
    (extraction.boundaryOf patch).selectedIncidences edge =
      (work80OrientedEdgeNames (extraction.work80BoundaryOf patch)).count
          (canonicalBoundaryEdge edge) +
        (work80OrientedEdgeNames (extraction.work80BoundaryOf patch)).count
          ((canonicalBoundaryEdge edge).2, (canonicalBoundaryEdge edge).1) :=
  rfl

/-- Interface-edge membership is exactly membership in the explicit declared
edge list, which is empty for the vertex-only Work-84 interfaces. -/
@[simp] theorem interfaceEdge_iff_declared
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind)
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind)
    (edge : Nat × Nat) :
    (extraction.boundaryOf patch).interfaceEdge edge ↔
      edge ∈ declaredInterfaceEdges patch := by
  change False ↔ edge ∈ ([] : List (Nat × Nat))
  simp

@[simp] theorem interfaceEdge_false
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind)
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind)
    (edge : Nat × Nat) :
    ¬ (extraction.boundaryOf patch).interfaceEdge edge := by
  change ¬ False
  exact not_false

theorem substitutionReplay
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind)
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind)
    (substitution : AtomSubstitution SemanticVariable) :
    extraction.boundaryOf (patch.substitute substitution) =
      extraction.boundaryOf patch := by
  unfold boundaryOf orientedPatchBoundaryOfWork80
  congr 1
  · funext edge
    exact congrArg (fun incidences => incidences.count
      (canonicalBoundaryEdge edge))
      (extraction.edgeNamesSubstitutionReplay patch substitution)
  · funext edge
    exact congrArg (fun incidences => incidences.count
      ((canonicalBoundaryEdge edge).2, (canonicalBoundaryEdge edge).1))
      (extraction.edgeNamesSubstitutionReplay patch substitution)

end LiteralBoundaryExtraction

def candidateSourceSyntax
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (row : Work85CandidateRow) :
    GeometricSyntax Frame CellKind IncidenceKind PortKind where
  contextFrames := []
  focus := (presentation.family.schema
    (candidateIndex presentation row)).leftPatch

def candidateTargetSyntax
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (row : Work85CandidateRow) :
    GeometricSyntax Frame CellKind IncidenceKind PortKind where
  contextFrames := []
  focus := (presentation.family.schema
    (candidateIndex presentation row)).rightPatch

/-- A syntactic patch reindexing is actual typed structure, not a name or a
Boolean tag.  It fixes every literal interface port and acts naturally on the
semantic evaluator. -/
structure CandidatePatchReindexing
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (row : Work85CandidateRow) where
  reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind
  endpointAction :
    reindexing.reindexSyntax (candidateSourceSyntax presentation row) =
      candidateTargetSyntax presentation row
  interfaceFixed : ∀ port,
    port ∈ (candidateSourceSyntax presentation row).focus.outerInterface →
      reindexing.reindexPort port = port
  semanticNatural : ∀ object,
    framedSemantic evaluatePatch (reindexing.reindexSyntax object) =
      framedSemantic evaluatePatch object

def CandidatePatchReindexing.toStructuralIsomorphism
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {row : Work85CandidateRow}
    (patch : CandidatePatchReindexing presentation row) :
    StructuralIsomorphism (framedSemantic (Frame := Frame) evaluatePatch) where
  equationId := "Work85.conditional-whole-sphere-extension"
  reindexing := patch.reindexing
  source := candidateSourceSyntax presentation row
  target := candidateTargetSyntax presentation row
  sourceAction := patch.endpointAction
  semanticNatural := patch.semanticNatural

/-! ## Corrected rescue split -/

inductive LiftClassification where
  | globallyLifted
  | conditionallyLifted
  | boundedOnly
  | obstructed
deriving DecidableEq, Repr

inductive GeometricAdmission where
  | horizontalGenerator
  | structuralOnly
  | excluded
deriving DecidableEq, Repr

inductive StructuralReindexingStatus where
  | extensionAntecedentOpen
  | refutedByOrientationConflict
deriving DecidableEq, Repr

inductive StructuralExtensionRequirement where
  | wholeSphereOrientedCellularExtension
deriving DecidableEq, Repr

inductive RescueRequirement where
  | orientationRepairAndWholeSphereExtension
  | completeFaceStarCollar
  | synchronizedNeighborSubdivision
  | transposeNeighborCollar
  | synchronizedSignCollar
  | inverseSynchronizedCollar
  | completeStarSectorDecomposition
  | closedZeroPortEnclosure
  | walletWholeSphereExtension
deriving DecidableEq, Repr

def HasSyntacticPatchReindexing : Work85CandidateRow → Prop
  | .zeroPortForward | .zeroPortReverse
  | .correctionWalletForward | .correctionWalletReverse => True
  | _ => False

def syntacticReindexingStatus : Work85CandidateRow →
    Option StructuralReindexingStatus
  | .zeroPortForward | .zeroPortReverse =>
      some .refutedByOrientationConflict
  | .correctionWalletForward | .correctionWalletReverse =>
      some .extensionAntecedentOpen
  | _ => none

def rescueRequirement (row : Work85CandidateRow) : RescueRequirement :=
  match row.kind with
  | .zeroPortTransport => .orientationRepairAndWholeSphereExtension
  | .localFaceIsolation => .completeFaceStarCollar
  | .neutralOneInsertionRemoval => .synchronizedNeighborSubdivision
  | .adjacentFactorTransposition => .transposeNeighborCollar
  | .signPairTransport => .synchronizedSignCollar
  | .zeroScaffoldReduction => .inverseSynchronizedCollar
  | .sharedVertexSectorSplit => .completeStarSectorDecomposition
  | .oppositeSignedBirthDeath => .closedZeroPortEnclosure
  | .correctionWalletTransport => .walletWholeSphereExtension

def liftClassification : Work85CandidateRow → LiftClassification
  | .correctionWalletForward | .correctionWalletReverse => .conditionallyLifted
  | _ => .obstructed

def geometricAdmission : Work85CandidateRow → GeometricAdmission
  | .correctionWalletForward | .correctionWalletReverse => .structuralOnly
  | _ => .excluded

abbrev SyntacticReindexingRow :=
  { row : Work85CandidateRow // HasSyntacticPatchReindexing row }

abbrev OrientationRefutedReindexingRow :=
  { row : Work85CandidateRow //
    syntacticReindexingStatus row = some .refutedByOrientationConflict }

abbrev OpenConditionalTemplateRow :=
  { row : Work85CandidateRow //
    syntacticReindexingStatus row = some .extensionAntecedentOpen }

def syntacticReindexingRows : List Work85CandidateRow :=
  [.zeroPortForward, .zeroPortReverse,
    .correctionWalletForward, .correctionWalletReverse]

def orientationRefutedReindexingRows : List Work85CandidateRow :=
  [.zeroPortForward, .zeroPortReverse]

def openConditionalTemplateRows : List Work85CandidateRow :=
  [.correctionWalletForward, .correctionWalletReverse]

def obstructedRows : List Work85CandidateRow :=
  [.zeroPortForward, .zeroPortReverse,
    .localFaceForward, .localFaceReverse,
    .neutralOneForward, .neutralOneReverse,
    .adjacentFactorForward, .adjacentFactorReverse,
    .signPairForward, .signPairReverse,
    .zeroScaffoldForward, .zeroScaffoldReverse,
    .sectorSplitForward, .sectorSplitReverse,
    .oppositeSignForward, .oppositeSignReverse]

def conditionallyLiftedRows : List Work85CandidateRow :=
  [.correctionWalletForward, .correctionWalletReverse]

@[simp] theorem syntactic_reindexing_count_exact :
    syntacticReindexingRows.length = 4 := rfl

@[simp] theorem orientation_refuted_reindexing_count_exact :
    orientationRefutedReindexingRows.length = 2 := rfl

@[simp] theorem open_conditional_template_count_exact :
    openConditionalTemplateRows.length = 2 := rfl

@[simp] theorem obstructed_count_exact : obstructedRows.length = 16 := rfl

@[simp] theorem conditionally_lifted_count_exact :
    conditionallyLiftedRows.length = 2 := rfl

theorem disposition_partition_exact :
    obstructedRows ++ conditionallyLiftedRows = Work85CandidateRow.allRows := by
  rfl

theorem syntactic_reindexing_rows_complete (row : Work85CandidateRow) :
    row ∈ syntacticReindexingRows ↔ HasSyntacticPatchReindexing row := by
  cases row <;> simp [syntacticReindexingRows, HasSyntacticPatchReindexing]

theorem orientation_refuted_rows_complete (row : Work85CandidateRow) :
    row ∈ orientationRefutedReindexingRows ↔
      syntacticReindexingStatus row = some .refutedByOrientationConflict := by
  cases row <;> simp [orientationRefutedReindexingRows,
    syntacticReindexingStatus]

theorem open_template_rows_complete (row : Work85CandidateRow) :
    row ∈ openConditionalTemplateRows ↔
      syntacticReindexingStatus row = some .extensionAntecedentOpen := by
  cases row <;> simp [openConditionalTemplateRows, syntacticReindexingStatus]

theorem obstructed_rows_complete (row : Work85CandidateRow) :
    row ∈ obstructedRows ↔ liftClassification row = .obstructed := by
  cases row <;> simp [obstructedRows, liftClassification]

theorem conditionally_lifted_rows_complete (row : Work85CandidateRow) :
    row ∈ conditionallyLiftedRows ↔
      liftClassification row = .conditionallyLifted := by
  cases row <;> simp [conditionallyLiftedRows, liftClassification]

theorem no_row_is_a_horizontal_generator (row : Work85CandidateRow) :
    geometricAdmission row ≠ .horizontalGenerator := by
  cases row <;> decide

/-- Complete literal Work-85 audit input.  Both endpoints of every row carry
the uniform exposed-edge obstruction.  Exactly the zero-port pair additionally
carries a same-direction conflict; the wallet pair is conflict-free at that
particular gate, which leaves extension open rather than proving it. -/
structure FrozenEndpointAudits
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) where
  sourceObstruction : ∀ row, InterfaceClosureObstruction
    (extraction.boundaryOf (candidateSourceSyntax presentation row).focus)
  targetObstruction : ∀ row, InterfaceClosureObstruction
    (extraction.boundaryOf (candidateTargetSyntax presentation row).focus)
  syntacticReindexing : ∀ row, HasSyntacticPatchReindexing row →
    CandidatePatchReindexing presentation row
  zeroPortConflict : ∀ row, row.kind = .zeroPortTransport →
    Nonempty (SameDirectionOrientationObstruction
        (extraction.boundaryOf (candidateSourceSyntax presentation row).focus)) ∨
      Nonempty (SameDirectionOrientationObstruction
        (extraction.boundaryOf (candidateTargetSyntax presentation row).focus))
  correctionWalletConflictFree : ∀ row,
    row.kind = .correctionWalletTransport →
      OrientedPatchBoundary.NoSameDirectionConflict
          (extraction.boundaryOf (candidateSourceSyntax presentation row).focus) ∧
        OrientedPatchBoundary.NoSameDirectionConflict
          (extraction.boundaryOf (candidateTargetSyntax presentation row).focus)

structure SchemaLiftDisposition
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind)
    (row : Work85CandidateRow) where
  schemaIndex : Fin presentation.family.schemaCount
  schemaIndexReplay : schemaIndex = candidateIndex presentation row
  rowReplay : candidateIndexEquiv presentation schemaIndex = row
  classification : LiftClassification
  classificationReplay : classification = liftClassification row
  admission : GeometricAdmission
  admissionReplay : admission = geometricAdmission row
  sourceObstruction : InterfaceClosureObstruction
    (extraction.boundaryOf (candidateSourceSyntax presentation row).focus)
  targetObstruction : InterfaceClosureObstruction
    (extraction.boundaryOf (candidateTargetSyntax presentation row).focus)
  reindexingStatus : Option StructuralReindexingStatus
  reindexingStatusReplay : reindexingStatus = syntacticReindexingStatus row
  rescue : RescueRequirement
  rescueReplay : rescue = rescueRequirement row
  failedGate : FailureGate
  failedGateReplay : failedGate = .carrierPreservation

def dispositionAtRow
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits presentation extraction)
    (row : Work85CandidateRow) :
    SchemaLiftDisposition presentation extraction row where
  schemaIndex := candidateIndex presentation row
  schemaIndexReplay := rfl
  rowReplay := candidateIndex_row_replay presentation row
  classification := liftClassification row
  classificationReplay := rfl
  admission := geometricAdmission row
  admissionReplay := rfl
  sourceObstruction := audits.sourceObstruction row
  targetObstruction := audits.targetObstruction row
  reindexingStatus := syntacticReindexingStatus row
  reindexingStatusReplay := rfl
  rescue := rescueRequirement row
  rescueReplay := rfl
  failedGate := .carrierPreservation
  failedGateReplay := rfl

def dispositionAtIndex
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits presentation extraction)
    (index : Fin presentation.family.schemaCount) :=
  dispositionAtRow audits (candidateIndexEquiv presentation index)

theorem dispositionAtIndex_schema_replay
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits presentation extraction)
    (index : Fin presentation.family.schemaCount) :
    (dispositionAtIndex audits index).schemaIndex = index := by
  simp [dispositionAtIndex, dispositionAtRow, candidateIndex,
    Equiv.symm_apply_apply]

theorem disposition_table_count_exact
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch) :
    presentation.family.schemaCount = 18 :=
  presentation.schemaCountExact

theorem every_disposition_is_nonhorizontal
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits presentation extraction)
    (row : Work85CandidateRow) :
    (dispositionAtRow audits row).admission ≠ .horizontalGenerator := by
  exact no_row_is_a_horizontal_generator row

theorem correction_wallet_disposition_is_conditional_structural
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits presentation extraction)
    (row : Work85CandidateRow)
    (wallet : row.kind = .correctionWalletTransport) :
    (dispositionAtRow audits row).classification = .conditionallyLifted ∧
      (dispositionAtRow audits row).admission = .structuralOnly := by
  cases row <;> simp_all [Work85CandidateRow.kind, dispositionAtRow,
    liftClassification, geometricAdmission]

theorem nonwallet_disposition_is_obstructed_excluded
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits presentation extraction)
    (row : Work85CandidateRow)
    (notWallet : row.kind ≠ .correctionWalletTransport) :
    (dispositionAtRow audits row).classification = .obstructed ∧
      (dispositionAtRow audits row).admission = .excluded := by
  cases row <;> simp_all [Work85CandidateRow.kind, dispositionAtRow,
    liftClassification, geometricAdmission]

/-- The actual allowed substitution selected from the frozen Work-84 schema
row. -/
def candidateAllowedSubstitution
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (row : Work85CandidateRow)
    (index : Fin (presentation.schemaData
      (candidateIndex presentation row)).substitutions.count) :
    AtomSubstitution SemanticVariable :=
  (presentation.schemaData
    (candidateIndex presentation row)).substitutions.substitution index

/-- The actual Work-79/84 ground occurrence selected by a row, an allowed
substitution index, and an unchanged context word. -/
def candidateGroundOccurrence
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (row : Work85CandidateRow)
    (substitution : Fin (presentation.schemaData
      (candidateIndex presentation row)).substitutions.count)
    (context : List Frame) : PresentationGroundOccurrence presentation where
  work79Occurrence := {
    schemaIndex := candidateIndex presentation row
    atomSubstitution := candidateAllowedSubstitution presentation row substitution
    contextFrames := context }
  allowed := {
    index := substitution
    replay := rfl }

/-- The genuine framed source of that ground occurrence. -/
def candidateSourceOccurrenceSyntax
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (row : Work85CandidateRow)
    (substitution : Fin (presentation.schemaData
      (candidateIndex presentation row)).substitutions.count)
    (context : List Frame) :
    GeometricSyntax Frame CellKind IncidenceKind PortKind :=
  (candidateGroundOccurrence presentation row substitution context).source

/-- The genuine framed target of the same ground occurrence. -/
def candidateTargetOccurrenceSyntax
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (row : Work85CandidateRow)
    (substitution : Fin (presentation.schemaData
      (candidateIndex presentation row)).substitutions.count)
    (context : List Frame) :
    GeometricSyntax Frame CellKind IncidenceKind PortKind :=
  (candidateGroundOccurrence presentation row substitution context).target

@[simp] theorem candidateSourceOccurrenceSyntax_context
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (row : Work85CandidateRow)
    (substitution : Fin (presentation.schemaData
      (candidateIndex presentation row)).substitutions.count)
    (context : List Frame) :
    (candidateSourceOccurrenceSyntax presentation row substitution context).contextFrames =
      context := rfl

@[simp] theorem candidateTargetOccurrenceSyntax_context
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (row : Work85CandidateRow)
    (substitution : Fin (presentation.schemaData
      (candidateIndex presentation row)).substitutions.count)
    (context : List Frame) :
    (candidateTargetOccurrenceSyntax presentation row substitution context).contextFrames =
      context := rfl

theorem candidateSourceOccurrenceSyntax_boundary_replay
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind)
    (row : Work85CandidateRow)
    (substitution : Fin (presentation.schemaData
      (candidateIndex presentation row)).substitutions.count)
    (context : List Frame) :
    extraction.boundaryOf
        (candidateSourceOccurrenceSyntax presentation row substitution context).focus =
      extraction.boundaryOf (candidateSourceSyntax presentation row).focus := by
  exact extraction.substitutionReplay _ _

theorem candidateTargetOccurrenceSyntax_boundary_replay
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind)
    (row : Work85CandidateRow)
    (substitution : Fin (presentation.schemaData
      (candidateIndex presentation row)).substitutions.count)
    (context : List Frame) :
    extraction.boundaryOf
        (candidateTargetOccurrenceSyntax presentation row substitution context).focus =
      extraction.boundaryOf (candidateTargetSyntax presentation row).focus := by
  exact extraction.substitutionReplay _ _

theorem source_obstruction_is_uniform_over_substitutions_and_contexts
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits presentation extraction)
    (row : Work85CandidateRow)
    (substitution : Fin (presentation.schemaData
      (candidateIndex presentation row)).substitutions.count)
    (context : List Frame) :
    ¬ Nonempty (ClosedOrientedUnchangedExtension
      (extraction.boundaryOf
        (candidateSourceOccurrenceSyntax presentation row substitution context).focus)) := by
  rw [candidateSourceOccurrenceSyntax_boundary_replay]
  exact (audits.sourceObstruction row).no_closed_oriented_unchanged_extension

theorem target_obstruction_is_uniform_over_substitutions_and_contexts
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits presentation extraction)
    (row : Work85CandidateRow)
    (substitution : Fin (presentation.schemaData
      (candidateIndex presentation row)).substitutions.count)
    (context : List Frame) :
    ¬ Nonempty (ClosedOrientedUnchangedExtension
      (extraction.boundaryOf
        (candidateTargetOccurrenceSyntax presentation row substitution context).focus)) := by
  rw [candidateTargetOccurrenceSyntax_boundary_replay]
  exact (audits.targetObstruction row).no_closed_oriented_unchanged_extension

def syntacticReindexingForRow
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits presentation extraction)
    (row : SyntacticReindexingRow) :
    CandidatePatchReindexing presentation row.1 :=
  audits.syntacticReindexing row.1 row.2

theorem zero_port_reindexing_is_orientation_refuted
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits presentation extraction)
    (row : Work85CandidateRow) (zeroPort : row.kind = .zeroPortTransport) :
    (¬ Nonempty (ClosedOrientedUnchangedExtension
        (extraction.boundaryOf (candidateSourceSyntax presentation row).focus))) ∨
      (¬ Nonempty (ClosedOrientedUnchangedExtension
        (extraction.boundaryOf (candidateTargetSyntax presentation row).focus))) := by
  rcases audits.zeroPortConflict row zeroPort with source | target
  · rcases source with ⟨source⟩
    exact Or.inl source.no_closed_oriented_extension
  · rcases target with ⟨target⟩
    exact Or.inr target.no_closed_oriented_extension

theorem zero_port_has_syntactic_map_but_no_oriented_extension
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits presentation extraction)
    (row : Work85CandidateRow) (zeroPort : row.kind = .zeroPortTransport) :
    Nonempty (CandidatePatchReindexing presentation row) ∧
      ((¬ Nonempty (ClosedOrientedUnchangedExtension
          (extraction.boundaryOf
            (candidateSourceSyntax presentation row).focus))) ∨
        (¬ Nonempty (ClosedOrientedUnchangedExtension
          (extraction.boundaryOf
            (candidateTargetSyntax presentation row).focus)))) := by
  have hasReindexing : HasSyntacticPatchReindexing row := by
    cases row <;> simp_all [Work85CandidateRow.kind,
      HasSyntacticPatchReindexing]
  exact ⟨⟨audits.syntacticReindexing row hasReindexing⟩,
    zero_port_reindexing_is_orientation_refuted audits row zeroPort⟩

theorem correction_wallet_orientation_gate_is_open
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits presentation extraction)
    (row : Work85CandidateRow)
    (wallet : row.kind = .correctionWalletTransport) :
    OrientedPatchBoundary.NoSameDirectionConflict
        (extraction.boundaryOf (candidateSourceSyntax presentation row).focus) ∧
      OrientedPatchBoundary.NoSameDirectionConflict
        (extraction.boundaryOf (candidateTargetSyntax presentation row).focus) :=
  audits.correctionWalletConflictFree row wallet

/-! ## The two open correction-wallet templates and explicit `E_geom` gate -/

structure ConditionalWholeSphereExtensionTemplate
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (row : Work85CandidateRow) where
  correctionWallet : row.kind = .correctionWalletTransport
  patchReindexing : CandidatePatchReindexing presentation row
  requirement : StructuralExtensionRequirement
  requirementReplay : requirement = .wholeSphereOrientedCellularExtension
  admission : GeometricAdmission
  admissionReplay : admission = .structuralOnly

def correctionWalletTemplate
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits presentation extraction)
    (row : Work85CandidateRow)
    (wallet : row.kind = .correctionWalletTransport) :
    ConditionalWholeSphereExtensionTemplate presentation row where
  correctionWallet := wallet
  patchReindexing := audits.syntacticReindexing row (by
    cases row <;> simp_all [Work85CandidateRow.kind,
      HasSyntacticPatchReindexing])
  requirement := .wholeSphereOrientedCellularExtension
  requirementReplay := rfl
  admission := .structuralOnly
  admissionReplay := rfl

theorem correction_wallet_template_status_is_open
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {row : Work85CandidateRow}
    (template : ConditionalWholeSphereExtensionTemplate presentation row) :
    syntacticReindexingStatus row = some .extensionAntecedentOpen := by
  have wallet := template.correctionWallet
  cases row <;> simp_all [Work85CandidateRow.kind,
    syntacticReindexingStatus]

theorem zero_port_has_no_conditional_template
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    (row : Work85CandidateRow) (zeroPort : row.kind = .zeroPortTransport) :
    ¬ Nonempty (ConditionalWholeSphereExtensionTemplate presentation row) := by
  rintro ⟨template⟩
  have impossible :
      SchemaKind.zeroPortTransport = .correctionWalletTransport :=
    zeroPort.symm.trans template.correctionWallet
  cases impossible

/-- An oriented whole-sphere certificate induces a local syntax reindexing
only through an explicit restriction adapter. -/
structure WholeSpherePatchRestriction
    (Frame : Type u) (CellKind : Type v) (IncidenceKind : Type w)
    (PortKind : Type x) where
  restrict : SemanticSphere → GeometricSyntax Frame CellKind IncidenceKind PortKind
  inducedReindexing : ∀ {left right}, BoundaryReindexCertificate left right →
    TypedStructuralReindexing Frame CellKind IncidenceKind PortKind
  natural : ∀ {left right} (certificate : BoundaryReindexCertificate left right),
    (inducedReindexing certificate).reindexSyntax (restrict left) = restrict right

structure WholeSphereExtensionWitness
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {row : Work85CandidateRow}
    (template : ConditionalWholeSphereExtensionTemplate presentation row) where
  restriction : WholeSpherePatchRestriction Frame CellKind IncidenceKind PortKind
  sourceSphere : SemanticSphere
  targetSphere : SemanticSphere
  boundaryReindex : BoundaryReindexCertificate sourceSphere targetSphere
  sourceRestriction : restriction.restrict sourceSphere =
    candidateSourceSyntax presentation row
  targetRestriction : restriction.restrict targetSphere =
    candidateTargetSyntax presentation row
  inducedPatchReplay : restriction.inducedReindexing boundaryReindex =
    template.patchReindexing.reindexing

/-- A template enters `E_geom` only with both the whole-sphere witness and a
literal member of the equation index. -/
structure TemplateRegisteredIn
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {row : Work85CandidateRow}
    (eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch))
    (template : ConditionalWholeSphereExtensionTemplate presentation row) where
  witness : WholeSphereExtensionWitness template
  equationIndex : eGeom.Equation
  equationReplay : eGeom.equation equationIndex =
    template.patchReindexing.toStructuralIsomorphism

def emptyStructuralEquationTheory
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (semantic : GeometricSyntax Frame CellKind IncidenceKind PortKind →
      SemanticPolynomial) :
    StructuralEquationTheory semantic where
  Equation := ULift Empty
  equation := fun equation => Empty.elim equation.down

theorem template_is_not_automatically_in_Egeom
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    {row : Work85CandidateRow}
    (template : ConditionalWholeSphereExtensionTemplate presentation row) :
    ¬ Nonempty (TemplateRegisteredIn
      (emptyStructuralEquationTheory
        (framedSemantic (Frame := Frame) evaluatePatch)) template) := by
  rintro ⟨registration⟩
  exact Empty.elim registration.equationIndex.down

/-! ## The reviewed two-equation structural theory -/

/-- Exact equation keys used by the Python `E_geom` registry. -/
inductive ReviewedStructuralEquation where
  | orientationPreservingForward
  | orientationPreservingReverse
deriving DecidableEq, Repr

namespace ReviewedStructuralEquation

def equationId : ReviewedStructuralEquation → String
  | .orientationPreservingForward =>
      "struct.orientation-preserving-reindex.forward"
  | .orientationPreservingReverse =>
      "struct.orientation-preserving-reindex.reverse"

def finEquiv : ReviewedStructuralEquation ≃ Fin 2 where
  toFun
    | .orientationPreservingForward => ⟨0, by decide⟩
    | .orientationPreservingReverse => ⟨1, by decide⟩
  invFun := fun index => if index.val = 0 then
    .orientationPreservingForward else .orientationPreservingReverse
  left_inv := by intro equation; cases equation <;> rfl
  right_inv := by
    intro index
    fin_cases index <;> rfl

end ReviewedStructuralEquation

/-- Python chooses the first allowed grounding of the forward neutral-one
source before constructing its orientation-preserving reindexing. -/
def reviewedStructuralSource
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch) :
    GeometricSyntax Frame CellKind IncidenceKind PortKind :=
  candidateSourceOccurrenceSyntax presentation .neutralOneForward
    ⟨0, (presentation.schemaData
      (candidateIndex presentation .neutralOneForward)).substitutions.nonempty⟩ []

/-- The Work-80 boundary attached to the exact first neutral-one grounding. -/
def reviewedStructuralWork80Source
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    RawSemanticBoundary :=
  extraction.work80BoundaryOf (reviewedStructuralSource presentation).focus

/-- Names in the independent structural replay distinguish original Work-80
names from Python's literal `r(index)` target names. -/
inductive ReviewedVertexName where
  | original (name : Nat)
  | renamed (index : Nat)
deriving DecidableEq, Repr

def ReviewedVertexName.pythonRender : ReviewedVertexName → String
  | .original name => "v" ++ toString name
  | .renamed index => "r" ++ toString index

@[simp] theorem ReviewedVertexName.pythonRender_renamed (index : Nat) :
    (ReviewedVertexName.renamed index).pythonRender = "r" ++ toString index :=
  rfl

structure ReviewedSemanticVertex where
  name : ReviewedVertexName
  label : SemanticAtomicLabel
deriving DecidableEq, Repr

structure ReviewedOrientedPolygon where
  faceName : Nat
  vertices : List ReviewedSemanticVertex
  orientation : GeometricOrientation
deriving DecidableEq, Repr

structure ReviewedSemanticBoundary where
  faces : List ReviewedOrientedPolygon
deriving DecidableEq, Repr

/-- Python enumerates the source vertex table in sorted order. -/
def reviewedSourceVertexNames (boundary : RawSemanticBoundary) : List Nat :=
  (vertexNames boundary).sort (fun left right : Nat => left ≤ right)

abbrev ReviewedSourceVertexSupport (boundary : RawSemanticBoundary) :=
  {name : Nat // name ∈ reviewedSourceVertexNames boundary}

abbrev ReviewedTargetVertexSupport (boundary : RawSemanticBoundary) :=
  Fin (reviewedSourceVertexNames boundary).length

/-- The literal `vertex ↦ r(index)` bijection.  Its inverse is the true list
lookup inverse, not an independently supplied reverse action. -/
def reviewedVertexNameReindexing (boundary : RawSemanticBoundary) :
    ReviewedSourceVertexSupport boundary ≃
      ReviewedTargetVertexSupport boundary :=
  (List.Nodup.getEquiv (reviewedSourceVertexNames boundary)
    (Finset.sort_nodup (s := vertexNames boundary)
      (fun left right : Nat => left ≤ right))).symm

def reviewedSourceVertex (vertex : SemanticVertex) : ReviewedSemanticVertex where
  name := .original vertex.name
  label := vertex.label

def reviewedTargetVertex (boundary : RawSemanticBoundary)
    (vertex : SemanticVertex) : ReviewedSemanticVertex where
  name := .renamed ((reviewedSourceVertexNames boundary).idxOf vertex.name)
  label := vertex.label

def reviewedSourcePolygon (polygon : OrientedPolygon) :
    ReviewedOrientedPolygon where
  faceName := polygon.faceName
  vertices := polygon.vertices.map reviewedSourceVertex
  orientation := polygon.orientation

def reviewedTargetPolygon (boundary : RawSemanticBoundary)
    (polygon : OrientedPolygon) : ReviewedOrientedPolygon where
  faceName := polygon.faceName
  vertices := polygon.vertices.map (reviewedTargetVertex boundary)
  orientation := polygon.orientation

/-- Exact lifted source boundary. -/
def reviewedSourceBoundary (boundary : RawSemanticBoundary) :
    ReviewedSemanticBoundary where
  faces := boundary.faces.map reviewedSourcePolygon

/-- Exact expected renamed target boundary, defined independently of any
structural action field. -/
def reviewedExpectedTargetBoundary (boundary : RawSemanticBoundary) :
    ReviewedSemanticBoundary where
  faces := boundary.faces.map (reviewedTargetPolygon boundary)

theorem boundaryVertexName_mem_reviewedSourceVertexNames
    (boundary : RawSemanticBoundary) (vertex : SemanticVertex)
    (member : vertex ∈ boundaryVertices boundary) :
    vertex.name ∈ reviewedSourceVertexNames boundary := by
  rw [reviewedSourceVertexNames, Finset.mem_sort]
  simp only [vertexNames, List.mem_toFinset, List.mem_map]
  exact ⟨vertex, member, rfl⟩

/-- Each target name is exactly the image of its literal source name under
the canonical `vertex ↦ r(index)` equivalence. -/
theorem reviewedTargetVertex_name_replay
    (boundary : RawSemanticBoundary) (vertex : SemanticVertex)
    (member : vertex ∈ boundaryVertices boundary) :
    (reviewedTargetVertex boundary vertex).name = .renamed
      ((reviewedVertexNameReindexing boundary
        ⟨vertex.name,
          boundaryVertexName_mem_reviewedSourceVertexNames boundary vertex member⟩).val) := by
  rfl

theorem reviewed_original_name_ne_renamed (name index : Nat) :
    ReviewedVertexName.original name ≠ .renamed index := by
  intro equality
  cases equality

@[simp] theorem reviewedVertexNameReindexing_inverse_forward
    (boundary : RawSemanticBoundary)
    (name : ReviewedSourceVertexSupport boundary) :
    (reviewedVertexNameReindexing boundary).symm
        (reviewedVertexNameReindexing boundary name) = name :=
  (reviewedVertexNameReindexing boundary).symm_apply_apply name

@[simp] theorem reviewedVertexNameReindexing_forward_inverse
    (boundary : RawSemanticBoundary)
    (index : ReviewedTargetVertexSupport boundary) :
    reviewedVertexNameReindexing boundary
        ((reviewedVertexNameReindexing boundary).symm index) = index :=
  (reviewedVertexNameReindexing boundary).apply_symm_apply index

/-- The upstream Work-84 syntax action is forced to identity because that
syntax deliberately has no vertex-name coordinate.  The nontrivial action is
the literal name equivalence carried by the Work-85 wrapper below. -/
def reviewedIdentitySyntaxAction
    (Frame : Type u) (CellKind : Type v) (IncidenceKind : Type w)
    (PortKind : Type x) :
    TypedStructuralReindexing Frame CellKind IncidenceKind PortKind where
  contextFrames := Equiv.refl Frame
  cellKinds := Equiv.refl CellKind
  incidenceKinds := Equiv.refl IncidenceKind
  portKinds := Equiv.refl PortKind
  labels := Equiv.refl SemanticVariable

@[simp] theorem reviewedIdentitySyntaxAction_reindexLabel
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x} (label : SemanticAtomicLabel) :
    (reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind).reindexLabel
      label = label := by
  cases label <;> rfl

@[simp] theorem reviewedIdentitySyntaxAction_reindexCell
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x} (cell : LocalCell SemanticVariable CellKind) :
    (reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind).reindexCell
      cell = cell := by
  rcases cell with ⟨kind, labels⟩
  have labelsReplay : List.map
      (reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind).reindexLabel
      labels = labels := by
    induction labels with
    | nil => rfl
    | cons label rest inductionHypothesis =>
        simp only [List.map_cons, reviewedIdentitySyntaxAction_reindexLabel,
          inductionHypothesis]
  change LocalCell.mk kind
      (List.map
        (reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind).reindexLabel
        labels) = LocalCell.mk kind labels
  rw [labelsReplay]

@[simp] theorem reviewedIdentitySyntaxAction_reindexIncidence
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x} (incidence : LocalIncidence IncidenceKind) :
    (reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind).reindexIncidence
      incidence = incidence := by
  rcases incidence with ⟨lower, upper, kind, orientation⟩
  rfl

@[simp] theorem reviewedIdentitySyntaxAction_reindexPort
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x} (port : LocalInterfacePort PortKind) :
    (reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind).reindexPort
      port = port := by
  rcases port with ⟨cell, kind, orientation⟩
  rfl

@[simp] theorem reviewedIdentitySyntaxAction_reindexSyntax
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (object : GeometricSyntax Frame CellKind IncidenceKind PortKind) :
    (reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind).reindexSyntax
      object = object := by
  rcases object with ⟨frames, patch⟩
  rcases patch with ⟨cells, incidences, ports⟩
  have framesReplay : List.map
      (reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind).contextFrames
      frames = frames := by
    simp [reviewedIdentitySyntaxAction]
  have cellsReplay : List.map
      (reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind).reindexCell
      cells = cells := by
    induction cells with
    | nil => rfl
    | cons cell rest inductionHypothesis =>
        simp only [List.map_cons, reviewedIdentitySyntaxAction_reindexCell,
          inductionHypothesis]
  have incidencesReplay : List.map
      (reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind).reindexIncidence
      incidences = incidences := by
    induction incidences with
    | nil => rfl
    | cons incidence rest inductionHypothesis =>
        simp only [List.map_cons, reviewedIdentitySyntaxAction_reindexIncidence,
          inductionHypothesis]
  have portsReplay : List.map
      (reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind).reindexPort
      ports = ports := by
    induction ports with
    | nil => rfl
    | cons port rest inductionHypothesis =>
        simp only [List.map_cons, reviewedIdentitySyntaxAction_reindexPort,
          inductionHypothesis]
  change FramedSyntax.mk
      (List.map
        (reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind).contextFrames
        frames)
      (LocalPatch.mk
        (List.map
          (reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind).reindexCell
          cells)
        (List.map
          (reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind).reindexIncidence
          incidences)
        (List.map
          (reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind).reindexPort
          ports)) = FramedSyntax.mk frames (LocalPatch.mk cells incidences ports)
  rw [framesReplay, cellsReplay, incidencesReplay, portsReplay]

/-- Work-85's typed structural record carries both the Work-84 syntax action
and the literal Work-80 vertex-name action.  This is an output record: the
canonical constructor below computes every field and no caller-provided
action or expected target is accepted by `E_geom`. -/
structure ReviewedTypedStructuralReindexing
    (Frame : Type u) (CellKind : Type v) (IncidenceKind : Type w)
    (PortKind : Type x) (work80Source : RawSemanticBoundary) where
  syntaxAction : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind
  vertexNameAction : ReviewedSourceVertexSupport work80Source ≃
    ReviewedTargetVertexSupport work80Source
  literalSource : ReviewedSemanticBoundary
  literalTarget : ReviewedSemanticBoundary

def canonicalReviewedOrientationReindexing
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    ReviewedTypedStructuralReindexing Frame CellKind IncidenceKind PortKind
      (reviewedStructuralWork80Source presentation extraction) where
  syntaxAction := reviewedIdentitySyntaxAction Frame CellKind IncidenceKind PortKind
  vertexNameAction := reviewedVertexNameReindexing
    (reviewedStructuralWork80Source presentation extraction)
  literalSource := reviewedSourceBoundary
    (reviewedStructuralWork80Source presentation extraction)
  literalTarget := reviewedExpectedTargetBoundary
    (reviewedStructuralWork80Source presentation extraction)

def reviewedForwardLiteralVertexAction
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :=
  (canonicalReviewedOrientationReindexing presentation extraction).vertexNameAction

/-- The reverse literal action is definitionally the true inverse of the
forward action; it is not a second caller-provided map. -/
def reviewedReverseLiteralVertexAction
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :=
  (reviewedForwardLiteralVertexAction presentation extraction).symm

inductive ReviewedLiteralVertexAction (source : RawSemanticBoundary) where
  | forward (action : ReviewedSourceVertexSupport source ≃
      ReviewedTargetVertexSupport source)
  | reverse (action : ReviewedTargetVertexSupport source ≃
      ReviewedSourceVertexSupport source)

/-- The same two-constructor key that indexes `E_geom` also indexes the exact
literal vertex action. -/
def reviewedLiteralVertexActionAtEquation
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    ReviewedStructuralEquation → ReviewedLiteralVertexAction
      (reviewedStructuralWork80Source presentation extraction)
  | .orientationPreservingForward =>
      .forward (reviewedForwardLiteralVertexAction presentation extraction)
  | .orientationPreservingReverse =>
      .reverse (reviewedReverseLiteralVertexAction presentation extraction)

@[simp] theorem reviewed_reverse_literal_action_is_inverse
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    reviewedReverseLiteralVertexAction presentation extraction =
      (reviewedForwardLiteralVertexAction presentation extraction).symm := rfl

@[simp] theorem canonical_reviewed_target_is_expected
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    (canonicalReviewedOrientationReindexing presentation extraction).literalTarget =
      reviewedExpectedTargetBoundary
        (reviewedStructuralWork80Source presentation extraction) := rfl

@[simp] theorem canonical_reviewed_action_is_literal_vertex_reindexing
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    (canonicalReviewedOrientationReindexing presentation extraction).vertexNameAction =
      reviewedVertexNameReindexing
        (reviewedStructuralWork80Source presentation extraction) := rfl

/-- The Work-84 syntax erases vertex names, so its exact expected target is
literally the same syntax object.  The independently defined nontrivial
target is `reviewedExpectedTargetBoundary` in the typed wrapper. -/
def reviewedStructuralSyntaxTarget
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch) :
    GeometricSyntax Frame CellKind IncidenceKind PortKind :=
  reviewedStructuralSource presentation

def reviewedForwardEquation
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    StructuralIsomorphism
      (framedSemantic (Frame := Frame) evaluatePatch) where
  equationId := ReviewedStructuralEquation.equationId
    .orientationPreservingForward
  reindexing :=
    (canonicalReviewedOrientationReindexing presentation extraction).syntaxAction
  source := reviewedStructuralSource presentation
  target := reviewedStructuralSyntaxTarget presentation
  sourceAction := reviewedIdentitySyntaxAction_reindexSyntax _
  semanticNatural := fun object => congrArg
    (framedSemantic (Frame := Frame) evaluatePatch)
    (reviewedIdentitySyntaxAction_reindexSyntax object)

def reviewedReverseEquation
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    StructuralIsomorphism
      (framedSemantic (Frame := Frame) evaluatePatch) where
  equationId := ReviewedStructuralEquation.equationId
    .orientationPreservingReverse
  reindexing :=
    (canonicalReviewedOrientationReindexing presentation extraction).syntaxAction.inverse
  source := (reviewedForwardEquation presentation extraction).target
  target := (reviewedForwardEquation presentation extraction).source
  sourceAction := by
    rw [← (reviewedForwardEquation presentation extraction).sourceAction]
    exact TypedStructuralReindexing.reindexSyntax_inverse
      (canonicalReviewedOrientationReindexing presentation extraction).syntaxAction _
  semanticNatural := fun object => by
    let action :=
      (canonicalReviewedOrientationReindexing presentation extraction).syntaxAction
    have forwardNatural :=
      (reviewedForwardEquation presentation extraction).semanticNatural
        (action.inverse.reindexSyntax object)
    change framedSemantic evaluatePatch
        (action.reindexSyntax (action.inverse.reindexSyntax object)) =
      framedSemantic evaluatePatch
        (action.inverse.reindexSyntax object)
      at forwardNatural
    have cancel :
        action.reindexSyntax (action.inverse.reindexSyntax object) = object := by
      simpa [TypedStructuralReindexing.inverse] using
        action.inverse.reindexSyntax_inverse object
    rw [cancel] at forwardNatural
    exact forwardNatural.symm

/-- The exact reviewed `E_geom`; callers cannot replace it by an arbitrary
two-element structural equation theory. -/
def reviewedEGeom
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch) where
  Equation := ULift ReviewedStructuralEquation
  equation := fun equation => match equation.down with
    | .orientationPreservingForward =>
        reviewedForwardEquation presentation extraction
    | .orientationPreservingReverse =>
        reviewedReverseEquation presentation extraction

def reviewedForwardEquationIndex
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    (reviewedEGeom presentation extraction).Equation :=
  ⟨.orientationPreservingForward⟩

def reviewedReverseEquationIndex
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    (reviewedEGeom presentation extraction).Equation :=
  ⟨.orientationPreservingReverse⟩

@[simp] theorem reviewed_forward_equation_replay
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    (reviewedEGeom presentation extraction).equation
        (reviewedForwardEquationIndex presentation extraction) =
      reviewedForwardEquation presentation extraction := rfl

@[simp] theorem reviewed_reverse_equation_replay
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    (reviewedEGeom presentation extraction).equation
        (reviewedReverseEquationIndex presentation extraction) =
      reviewedReverseEquation presentation extraction := rfl

@[simp] theorem reviewed_forward_equation_id
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    ((reviewedEGeom presentation extraction).equation
      (reviewedForwardEquationIndex presentation extraction)).equationId =
        "struct.orientation-preserving-reindex.forward" := rfl

@[simp] theorem reviewed_reverse_equation_id
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    ((reviewedEGeom presentation extraction).equation
      (reviewedReverseEquationIndex presentation extraction)).equationId =
        "struct.orientation-preserving-reindex.reverse" := rfl

@[simp] theorem reviewed_reverse_action_is_inverse
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    ((reviewedEGeom presentation extraction).equation
      (reviewedReverseEquationIndex presentation extraction)).reindexing =
        ((reviewedEGeom presentation extraction).equation
          (reviewedForwardEquationIndex presentation extraction)).reindexing.inverse := rfl

def reviewedEGeomEquationEquiv
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    (reviewedEGeom presentation extraction).Equation ≃ Fin 2 :=
  Equiv.ulift.trans ReviewedStructuralEquation.finEquiv

def reviewedEGeomEnumeration
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    FiniteEnumeration (reviewedEGeom presentation extraction).Equation where
  count := 2
  element := (reviewedEGeomEquationEquiv presentation extraction).symm
  nodup := (reviewedEGeomEquationEquiv presentation extraction).symm.injective
  complete := fun equation =>
    ⟨reviewedEGeomEquationEquiv presentation extraction equation,
      (reviewedEGeomEquationEquiv presentation extraction).symm_apply_apply equation⟩

@[simp] theorem reviewedEGeomEnumeration_count
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind) :
    (reviewedEGeomEnumeration presentation extraction).count = 2 := rfl

@[simp] theorem reviewedEGeom_equationId
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind)
    (equation : (reviewedEGeom presentation extraction).Equation) :
    ((reviewedEGeom presentation extraction).equation equation).equationId =
      ReviewedStructuralEquation.equationId equation.down := by
  rcases equation with ⟨equation⟩
  cases equation <;> rfl

theorem correction_wallet_template_outside_reviewed_Egeom
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    (extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind)
    {row : Work85CandidateRow}
    (template : ConditionalWholeSphereExtensionTemplate presentation row) :
    ¬ Nonempty (TemplateRegisteredIn
      (reviewedEGeom presentation extraction) template) := by
  rintro ⟨registration⟩
  have identifierReplay := congrArg StructuralIsomorphism.equationId
    registration.equationReplay
  rw [reviewedEGeom_equationId presentation extraction] at identifierReplay
  have impossible : ∀ equation : ReviewedStructuralEquation,
      ReviewedStructuralEquation.equationId equation ≠
        "Work85.conditional-whole-sphere-extension" := by
    intro equation
    cases equation <;> decide
  exact impossible registration.equationIndex.down identifierReplay

/-! ## The derived empty `M_h` and four-schema `M_total` -/

def finalHorizontalSelection
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (_audits : FrozenEndpointAudits frozen.snapshot extraction) :
    FrozenCandidateSelection frozen where
  selectedCount := 0
  selectedIndex := Fin.elim0
  selectedNodup := fun index => Fin.elim0 index
  excludedCount := frozen.snapshot.family.schemaCount
  countExact := by simp
  excludedIndex := id
  excludedNodup := fun _ _ equality => equality
  selectedExcludedDisjoint := fun selected => Fin.elim0 selected
  partitionComplete := fun index => Or.inr ⟨index, rfl⟩
  selectionId := "M_h/Work85/empty-after-interface-obstruction"
  candidateDigest := frozen.semanticLocalityDigest
  candidateDigestReplay := rfl
  serialization := serializeCandidateSubfamily frozen Fin.elim0 id
  serializationReplay := rfl
  selectionDigest := engine.digest
    (serializeCandidateSubfamily frozen Fin.elim0 id)
  digestReplay := rfl

def emptyHorizontalMoveFamily
    {Syntax : Type u} (semantic : Syntax → SemanticPolynomial) :
    HorizontalMoveFamily semantic where
  Schema := ULift.{u} Empty
  schemaDigest := fun schema => Empty.elim schema.down
  Edge := ULift.{u} Empty
  schemaOf := fun edge => Empty.elim edge.down
  source := fun edge => Empty.elim edge.down
  target := fun edge => Empty.elim edge.down
  exact := fun edge => Empty.elim edge.down

def finalHorizontalFamily
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits frozen.snapshot extraction) :
    BoundFrozenHorizontalFamily (finalHorizontalSelection audits) where
  family := emptyHorizontalMoveFamily
    (framedSemantic (Frame := Frame) evaluatePatch)
  binding := {
    schemaEquiv := {
      toFun := fun schema => Empty.elim schema.down
      invFun := Fin.elim0
      left_inv := fun schema => Empty.elim schema.down
      right_inv := fun index => Fin.elim0 index }
    schemaDigestReplay := fun schema => Empty.elim schema.down
    occurrence := fun edge => Empty.elim edge.down
    occurrenceSchemaReplay := fun edge => Empty.elim edge.down
    sourceReplay := fun edge => Empty.elim edge.down
    targetReplay := fun edge => Empty.elim edge.down }

theorem final_horizontal_schema_is_empty
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits frozen.snapshot extraction) :
    IsEmpty (finalHorizontalFamily audits).family.Schema := by
  constructor
  intro schema
  exact Empty.elim schema.down

@[simp] theorem final_horizontal_selected_count_zero
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits frozen.snapshot extraction) :
    (finalHorizontalSelection audits).selectedCount = 0 := rfl

/-- The empty Work-85 selection is derived from the disposition table: an
index is selected exactly when its disposition is horizontal, and the right
side is false for every one of the eighteen rows. -/
theorem final_horizontal_selection_matches_dispositions
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits frozen.snapshot extraction)
    (index : Fin frozen.snapshot.family.schemaCount) :
    (∃ selected : Fin (finalHorizontalSelection audits).selectedCount,
        (finalHorizontalSelection audits).selectedIndex selected = index) ↔
      (dispositionAtIndex audits index).admission = .horizontalGenerator := by
  constructor
  · rintro ⟨selected, _⟩
    exact Fin.elim0 selected
  · intro horizontal
    have notHorizontal := every_disposition_is_nonhorizontal audits
      (candidateIndexEquiv frozen.snapshot index)
    exact False.elim (notHorizontal (by
      simpa [dispositionAtIndex] using horizontal))

theorem final_horizontal_excluded_count_exact
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits frozen.snapshot extraction) :
    (finalHorizontalSelection audits).excludedCount = 18 := by
  exact frozen.snapshot.schemaCountExact

abbrev FinalTotalSchema
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits frozen.snapshot extraction)
    (vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)) :=
  BoundMoveSchema vertical.family.Schema (finalHorizontalFamily audits).family.Schema

def finalTotalSchemaEquiv
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits frozen.snapshot extraction)
    (vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)) :
    FinalTotalSchema audits vertical ≃ VerticalSchema where
  toFun
    | .vertical schema => vertical.manifestBinding.schemaEquiv schema
    | .horizontal schema => by
        change ULift Empty at schema
        exact Empty.elim schema.down
  invFun := fun schema => .vertical
    (vertical.manifestBinding.schemaEquiv.symm schema)
  left_inv := by
    intro schema
    cases schema with
    | vertical value =>
        simp
    | horizontal value =>
        change ULift Empty at value
        exact Empty.elim value.down
  right_inv := vertical.manifestBinding.schemaEquiv.apply_symm_apply

def finalTotalSchemaEnumeration
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits frozen.snapshot extraction)
    (vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)) :
    FiniteEnumeration (FinalTotalSchema audits vertical) where
  count := vertical.manifest.orderedSchemas.length
  element := fun index => .vertical (vertical.manifest.orderedSchemas.get index)
  nodup := by
    intro left right equality
    injection equality with schemaEquality
    exact vertical.manifest.nodup.injective_get schemaEquality
  complete := by
    intro schema
    cases schema with
    | vertical value =>
        rcases List.mem_iff_get.mp (vertical.manifest.complete value) with
          ⟨index, replay⟩
        exact ⟨index, congrArg BoundMoveSchema.vertical replay⟩
    | horizontal value =>
        change ULift Empty at value
        exact Empty.elim value.down

theorem final_total_schema_count_exact
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits frozen.snapshot extraction)
    (vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)) :
    (finalTotalSchemaEnumeration audits vertical).count = 4 :=
  vertical.manifestBinding.fourSchemas

/-! ## Final schema-level parameter and index-kind semantics -/

inductive ParameterIndexKind where
  | finiteGenerators
  | boundedGroundTable
  | unboundedListMetavariable
deriving DecidableEq, Repr

inductive FinalParameterAspect where
  | verticalSchemas
  | horizontalSchemas
  | objectGenerators
  | atomicLabels
  | contexts
  | substitutions
  | structuralEquations
  | whiskerConstructors
  | whiskerGenerators
  | twoCells
  | threeCells
deriving DecidableEq, Repr

def finalParameterIndexKind : FinalParameterAspect → ParameterIndexKind
  | _ => .finiteGenerators

theorem every_final_parameter_index_is_finite (aspect : FinalParameterAspect) :
    finalParameterIndexKind aspect = .finiteGenerators := by
  cases aspect <;> rfl

inductive FinalWhisker where
  | identity
deriving DecidableEq, Repr

def finalWhiskerAction
    {Syntax : Type u} (semantic : Syntax → SemanticPolynomial) :
    RawWhiskerAction Syntax semantic where
  Whisker := ULift.{u} FinalWhisker
  act := fun _ object => object
  semanticNatural := fun _ _ => rfl

def finalWhiskerEnumeration
    {Syntax : Type u} {semantic : Syntax → SemanticPolynomial} :
    FiniteEnumeration (finalWhiskerAction semantic).Whisker where
  count := 1
  element := fun _ => ⟨.identity⟩
  nodup := fun _ _ _ => Subsingleton.elim _ _
  complete := by
    intro whisker
    rcases whisker with ⟨whisker⟩
    cases whisker
    exact ⟨⟨0, by decide⟩, rfl⟩

/-- Conditional construction data for the final Work-84 builder.  It uses the
derived empty horizontal family but still supplies the nonvacuous fixed
support languages forced by the four vertical schemas.  Finiteness here is an
explicit `FiniteComputadIndexing` witness, not a Boolean. -/
structure FinalComputadParameters
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    (audits : FrozenEndpointAudits frozen.snapshot extraction)
    (vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)) where
  generators : DeclaredComputadSyntax (finalHorizontalSelection audits)
    vertical (finalHorizontalFamily audits)
      (finalWhiskerAction (framedSemantic (Frame := Frame) evaluatePatch))
  higher : DeclaredHigherGenerators (finalHorizontalSelection audits)
    vertical (finalHorizontalFamily audits)
      (reviewedEGeom frozen.snapshot extraction)
  indexing : FiniteComputadIndexing
    (G (finalWhiskerAction (framedSemantic (Frame := Frame) evaluatePatch))
      generators higher)
  whiskerConstructorReplay : indexing.whiskerConstructors =
    finalWhiskerEnumeration
  structuralEquationReplay : indexing.structuralEquations =
    reviewedEGeomEnumeration frozen.snapshot extraction

namespace FinalComputadParameters

def payload
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    {audits : FrozenEndpointAudits frozen.snapshot extraction}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (parameters : FinalComputadParameters audits vertical) :=
  G (finalWhiskerAction (framedSemantic (Frame := Frame) evaluatePatch))
    parameters.generators parameters.higher

def finiteComputad
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    {audits : FrozenEndpointAudits frozen.snapshot extraction}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (parameters : FinalComputadParameters audits vertical) :
    FiniteRawGeometricComputad parameters.payload where
  indexing := parameters.indexing
  grading := GeometricDimension.degree
  gradingFrozen := rfl

theorem horizontal_schema_index_count_zero
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    {audits : FrozenEndpointAudits frozen.snapshot extraction}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (parameters : FinalComputadParameters audits vertical) :
    parameters.indexing.horizontalSchemas.count = 0 := by
  by_contra nonzero
  have positive : 0 < parameters.indexing.horizontalSchemas.count :=
    Nat.pos_of_ne_zero nonzero
  have impossible :=
    parameters.indexing.horizontalSchemas.element ⟨0, positive⟩
  change ULift Empty at impossible
  exact Empty.elim impossible.down

theorem vertical_schema_index_count_four
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    {audits : FrozenEndpointAudits frozen.snapshot extraction}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (parameters : FinalComputadParameters audits vertical) :
    parameters.indexing.verticalSchemas.count = 4 := by
  rw [parameters.indexing.verticalSchemasReplay]
  exact vertical.manifestBinding.fourSchemas

theorem whisker_constructor_index_count_one
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    {audits : FrozenEndpointAudits frozen.snapshot extraction}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (parameters : FinalComputadParameters audits vertical) :
    parameters.indexing.whiskerConstructors.count = 1 := by
  rw [parameters.whiskerConstructorReplay]
  rfl

theorem structural_equation_index_count_two
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    {audits : FrozenEndpointAudits frozen.snapshot extraction}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (parameters : FinalComputadParameters audits vertical) :
    parameters.indexing.structuralEquations.count = 2 := by
  rw [parameters.structuralEquationReplay]
  rfl

theorem wallet_templates_remain_outside_final_Egeom
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    {audits : FrozenEndpointAudits frozen.snapshot extraction}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (_parameters : FinalComputadParameters audits vertical)
    (row : Work85CandidateRow)
    (wallet : row.kind = .correctionWalletTransport) :
    ¬ Nonempty (TemplateRegisteredIn
      (reviewedEGeom frozen.snapshot extraction)
      (correctionWalletTemplate audits row wallet)) :=
  correction_wallet_template_outside_reviewed_Egeom extraction
    (correctionWalletTemplate audits row wallet)

theorem object_support_remains_nonempty
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    {audits : FrozenEndpointAudits frozen.snapshot extraction}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (parameters : FinalComputadParameters audits vertical) :
    Nonempty parameters.generators.ObjectGenerator :=
  DeclaredComputadSyntax.work82_forces_object_generator_nonempty
    parameters.generators

end FinalComputadParameters

/-!
No definition below identifies this finite presentation with the full
equal-`Phi` kernel, and no connectivity, generation, convergence, coherence,
or finite-derivation-type proposition is asserted.
-/

end EnvLean.GeometricKernelGadgets

#print axioms
  EnvLean.GeometricKernelGadgets.ClosedOrientedUnchangedExtension.exposed_edge_is_interface
#print axioms
  EnvLean.GeometricKernelGadgets.InterfaceClosureObstruction.no_closed_oriented_unchanged_extension
#print axioms
  EnvLean.GeometricKernelGadgets.LiteralBoundaryExtraction.selectedIncidences_replay
#print axioms
  EnvLean.GeometricKernelGadgets.candidateSourceOccurrenceSyntax_boundary_replay
#print axioms
  EnvLean.GeometricKernelGadgets.reviewedTargetVertex_name_replay
#print axioms
  EnvLean.GeometricKernelGadgets.canonical_reviewed_target_is_expected
#print axioms
  EnvLean.GeometricKernelGadgets.reviewed_reverse_literal_action_is_inverse
#print axioms
  EnvLean.GeometricKernelGadgets.reviewed_reverse_action_is_inverse
#print axioms
  EnvLean.GeometricKernelGadgets.zero_port_reindexing_is_orientation_refuted
#print axioms
  EnvLean.GeometricKernelGadgets.template_is_not_automatically_in_Egeom
#print axioms
  EnvLean.GeometricKernelGadgets.final_total_schema_count_exact
#print axioms
  EnvLean.GeometricKernelGadgets.final_horizontal_schema_is_empty
#print axioms
  EnvLean.GeometricKernelGadgets.correction_wallet_disposition_is_conditional_structural
#print axioms
  EnvLean.GeometricKernelGadgets.FinalComputadParameters.wallet_templates_remain_outside_final_Egeom
#print axioms
  EnvLean.GeometricKernelGadgets.FinalComputadParameters.object_support_remains_nonempty
