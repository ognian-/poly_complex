import EnvLean.ArithmeticMacroball
import EnvLean.BoundaryFibration

set_option linter.style.header false

/-!
# Work 84: finite schematic geometric presentations

This is a contract layer over the literal Work-79 local-schema machinery.
An admitted registry contains an actual `ForwardAdmissionPolicy`, an actual
`FiniteSchemaFamily`, and exact data indexed by every approved declaration.
Ground moves below contain actual Work-79 `GroundOccurrence` values.

The file deliberately keeps unresolved carrier lifts, structural equations,
raw move paths, declared higher-cell boundaries, computad finiteness, and the
separate signed-occurrence presentation at distinct types.  In particular it
does not assert carrier soundness, geometric-kernel completeness, coherence,
convergence, or finite derivation type.
-/

namespace EnvLean.GeometricPresentation

open EnvLean.GeometricKernelContracts
open EnvLean.ArithmeticMacroball

universe u v w x z

/-! ## Closed tags and the fixed grading -/

inductive SchemaKind where
  | zeroPortTransport
  | localFaceIsolation
  | neutralOneInsertionRemoval
  | adjacentFactorTransposition
  | signPairTransport
  | zeroScaffoldReduction
  | sharedVertexSectorSplit
  | oppositeSignedBirthDeath
  | correctionWalletTransport
deriving DecidableEq, Repr

/-- The Work-84 candidate registry contains both literal directions for each
of its nine semantic families.  This is registry data, not the later Work-85
classification of geometric lifts. -/
inductive SchemaDirection where
  | forward
  | reverse
deriving DecidableEq, Repr

def SchemaDirection.inverse : SchemaDirection → SchemaDirection
  | .forward => .reverse
  | .reverse => .forward

@[simp] theorem SchemaDirection.inverse_inverse (direction : SchemaDirection) :
    direction.inverse.inverse = direction := by
  cases direction <;> rfl

inductive SemanticEvidenceKind where
  | exact
  | quotient
  | debt
  | rejected
deriving DecidableEq, Repr

inductive FailureGate where
  | semanticSoundness
  | locality
  | regularity
  | carrierPreservation
  | invertibility
  | effectiveMatching
deriving DecidableEq, Repr

/-- The exact ten-row diagnostic census frozen beside the eighteen admitted
schemas: two quotient controls, two debt controls, and one rejected control
for each ordered failure gate. -/
inductive ExcludedControlKind where
  | idempotentQuotientForward
  | idempotentQuotientReverse
  | balancedDebtForward
  | balancedDebtReverse
  | sampledIdempotenceAsExact
  | wholeListContext
  | nonregularRepeatedVertex
  | uncertifiedCarrierSurgery
  | mismatchedNamedInverse
  | targetAwareNormalizer
deriving DecidableEq, Repr

def ExcludedControlKind.evidenceKind :
    ExcludedControlKind → SemanticEvidenceKind
  | .idempotentQuotientForward | .idempotentQuotientReverse => .quotient
  | .balancedDebtForward | .balancedDebtReverse => .debt
  | .sampledIdempotenceAsExact | .wholeListContext
  | .nonregularRepeatedVertex | .uncertifiedCarrierSurgery
  | .mismatchedNamedInverse | .targetAwareNormalizer => .rejected

def ExcludedControlKind.failureGate? :
    ExcludedControlKind → Option FailureGate
  | .idempotentQuotientForward | .idempotentQuotientReverse
  | .balancedDebtForward | .balancedDebtReverse => none
  | .sampledIdempotenceAsExact => some .semanticSoundness
  | .wholeListContext => some .locality
  | .nonregularRepeatedVertex => some .regularity
  | .uncertifiedCarrierSurgery => some .carrierPreservation
  | .mismatchedNamedInverse => some .invertibility
  | .targetAwareNormalizer => some .effectiveMatching

inductive GeometricDimension where
  | object
  | movePath
  | confluence
  | identityAmongConfluences
deriving DecidableEq, Repr

def GeometricDimension.degree : GeometricDimension → Nat
  | .object => 0
  | .movePath => 1
  | .confluence => 2
  | .identityAmongConfluences => 3

@[simp] theorem object_degree : GeometricDimension.object.degree = 0 := by rfl
@[simp] theorem movePath_degree : GeometricDimension.movePath.degree = 1 := by rfl
@[simp] theorem confluence_degree : GeometricDimension.confluence.degree = 2 := by rfl
@[simp] theorem identityAmongConfluences_degree :
    GeometricDimension.identityAmongConfluences.degree = 3 := by rfl

theorem grading_is_strict :
    GeometricDimension.object.degree < GeometricDimension.movePath.degree ∧
      GeometricDimension.movePath.degree < GeometricDimension.confluence.degree ∧
      GeometricDimension.confluence.degree <
        GeometricDimension.identityAmongConfluences.degree := by
  decide

/-! ## Exact symbolic evidence -/

structure SymbolicRuleSystem where
  Step : SemanticPolynomial → SemanticPolynomial → Prop
  sound : ∀ {left right}, Step left right → left = right

structure SymbolicDefectDerivation (rules : SymbolicRuleSystem)
    (left right : SemanticPolynomial) where
  path : Relation.ReflTransGen rules.Step left right

namespace SymbolicDefectDerivation

private theorem path_exact {rules : SymbolicRuleSystem}
    {left right : SemanticPolynomial}
    (path : Relation.ReflTransGen rules.Step left right) : left = right := by
  induction path with
  | refl => rfl
  | tail _ step inductionHypothesis =>
      exact inductionHypothesis.trans (rules.sound step)

theorem exact {rules : SymbolicRuleSystem} {left right : SemanticPolynomial}
    (derivation : SymbolicDefectDerivation rules left right) : left = right := by
  exact path_exact derivation.path

end SymbolicDefectDerivation

/-! ## Literal support, substitutions, and six-coordinate locality -/

structure SchemaVariables where
  atoms : Finset SemanticVariable
deriving DecidableEq

def labelVariableNames : AtomicLabel SemanticVariable → List SemanticVariable
  | .variable name => [name]
  | .zero | .one | .negOne => []

def patchVariableNames
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) :
    List SemanticVariable :=
  patch.changedCells.flatMap fun cell => cell.labels.flatMap labelVariableNames

def patchAtomicLabels
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) :
    List SemanticAtomicLabel :=
  patch.changedCells.flatMap fun cell => cell.labels

def patchVariableSupportCount
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) : Nat :=
  patchVariableNames patch |>.eraseDups.length

def patchVertexCount
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) : Nat :=
  patch.changedCells.foldl (fun total cell => total + cell.labels.length) 0

def patchLayerCount
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (semanticLayer : CellKind → Bool)
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) : Nat :=
  patch.changedCells.foldl
    (fun total cell => if semanticLayer cell.kind then total + 1 else total) 0

def patchFineLayerCount
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (semanticLayer : CellKind → Bool)
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) : Nat :=
  patch.changedCells.foldl
    (fun total cell => if semanticLayer cell.kind then total else total + 1) 0

def patchCellValence
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind)
    (cell : Nat) : Nat :=
  patch.changedIncidences.foldl (fun total incidence =>
    if incidence.lowerCell = cell ∨ incidence.upperCell = cell
    then total + 1 else total) 0

def patchMaxValence
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) : Nat :=
  (List.range patch.changedCells.length).foldl
    (fun current cell => max current (patchCellValence patch cell)) 0

structure AllowedSubstitutions (schemaVars : SchemaVariables) where
  count : Nat
  nonempty : 0 < count
  substitution : Fin count → AtomSubstitution SemanticVariable
  sourceAllowed : ∀ index entry,
    entry ∈ (substitution index).entries → entry.1 ∈ schemaVars.atoms
  targetAllowed : ∀ index entry,
    entry ∈ (substitution index).entries → entry.2 ∈ schemaVars.atoms
  sourceKeysNodup : ∀ index,
    ((substitution index).entries.map Prod.fst).Nodup
  totalOnVariables : ∀ index atom, atom ∈ schemaVars.atoms →
    ∃ target, (atom, target) ∈ (substitution index).entries

namespace AllowedSubstitutions

def totalMap {schemaVars : SchemaVariables}
    (allowed : AllowedSubstitutions schemaVars) (index : Fin allowed.count) :
    SemanticVariable → SemanticVariable :=
  (allowed.substitution index).apply

@[simp] theorem zero_fixed {schemaVars : SchemaVariables}
    (allowed : AllowedSubstitutions schemaVars) (index : Fin allowed.count) :
    (allowed.substitution index).applyLabel (.zero) = .zero := by
  rfl

@[simp] theorem one_fixed {schemaVars : SchemaVariables}
    (allowed : AllowedSubstitutions schemaVars) (index : Fin allowed.count) :
    (allowed.substitution index).applyLabel (.one) = .one := by
  rfl

@[simp] theorem negOne_fixed {schemaVars : SchemaVariables}
    (allowed : AllowedSubstitutions schemaVars) (index : Fin allowed.count) :
    (allowed.substitution index).applyLabel (.negOne) = .negOne := by
  rfl

end AllowedSubstitutions

structure ContextWindow where
  inspectedLeft : Nat
  inspectedRight : Nat
  alteredIncidences : Nat
deriving DecidableEq, Repr

def ContextWindow.le (left right : ContextWindow) : Prop :=
  left.inspectedLeft ≤ right.inspectedLeft ∧
    left.inspectedRight ≤ right.inspectedRight ∧
    left.alteredIncidences ≤ right.alteredIncidences

structure LocalityCoordinates where
  changedSemanticCells : Nat
  changedFineCells : Nat
  vertices : Nat
  incidences : Nat
  valence : Nat
  labelSupport : Nat
deriving DecidableEq, Repr

def LocalityCoordinates.le (left right : LocalityCoordinates) : Prop :=
  left.changedSemanticCells ≤ right.changedSemanticCells ∧
    left.changedFineCells ≤ right.changedFineCells ∧
    left.vertices ≤ right.vertices ∧
    left.incidences ≤ right.incidences ∧
    left.valence ≤ right.valence ∧
    left.labelSupport ≤ right.labelSupport

theorem LocalityCoordinates.le_refl (value : LocalityCoordinates) :
    value.le value := by
  simp [LocalityCoordinates.le]

theorem LocalityCoordinates.le_trans {first second third : LocalityCoordinates}
    (firstSecond : first.le second) (secondThird : second.le third) :
    first.le third := by
  rcases firstSecond with ⟨h₁, h₂, h₃, h₄, h₅, h₆⟩
  rcases secondThird with ⟨k₁, k₂, k₃, k₄, k₅, k₆⟩
  exact ⟨h₁.trans k₁, h₂.trans k₂, h₃.trans k₃,
    h₄.trans k₄, h₅.trans k₅, h₆.trans k₆⟩

/-- All six coordinates are tied to canonical functions of the same Work-79
patch.  The cell-layer classifier is part of this adapter. -/
structure LocalityMeasurement
    (CellKind : Type u) (IncidenceKind : Type v) (PortKind : Type w) where
  semanticLayer : CellKind → Bool
  measure : SemanticLocalPatch CellKind IncidenceKind PortKind →
    LocalityCoordinates
  semanticCellsAgree : ∀ patch,
    (measure patch).changedSemanticCells = patchLayerCount semanticLayer patch
  fineCellsAgree : ∀ patch,
    (measure patch).changedFineCells = patchFineLayerCount semanticLayer patch
  verticesAgree : ∀ patch,
    (measure patch).vertices = patchVertexCount patch
  incidencesAgree : ∀ patch,
    (measure patch).incidences = patch.changedIncidenceCount
  valenceAgree : ∀ patch,
    (measure patch).valence = patchMaxValence patch
  labelSupportAgree : ∀ patch,
    (measure patch).labelSupport = patchVariableSupportCount patch

def SchemaSupportExact
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (schemaVars : SchemaVariables)
    (schema : SemanticLocalSchema CellKind IncidenceKind PortKind) : Prop :=
  ∀ atom, atom ∈ schemaVars.atoms ↔
    atom ∈ patchVariableNames schema.leftPatch ∨
      atom ∈ patchVariableNames schema.rightPatch

def WithinLocality
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (measurement : LocalityMeasurement CellKind IncidenceKind PortKind)
    (bound : LocalityCoordinates) (uniformWindow window : ContextWindow)
    (schema : SemanticLocalSchema CellKind IncidenceKind PortKind) : Prop :=
  (measurement.measure schema.leftPatch).le bound ∧
  (measurement.measure schema.rightPatch).le bound ∧
    window.le uniformWindow ∧
    window.alteredIncidences ≤ bound.incidences ∧
    schema.leftPatch.changedIncidenceCount ≤ window.alteredIncidences ∧
    schema.rightPatch.changedIncidenceCount ≤ window.alteredIncidences ∧
    schema.localityBound ≤
      bound.changedSemanticCells + bound.changedFineCells + bound.incidences

/-! ## Matchers, semantic inverses, and unresolved lift data -/

structure EffectiveSourceMatcher
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (schema : SemanticLocalSchema CellKind IncidenceKind PortKind) where
  accepts : AtomSubstitution SemanticVariable →
    SemanticLocalPatch CellKind IncidenceKind PortKind → Bool
  correct : ∀ substitution candidate,
    accepts substitution candidate = true ↔
      candidate = schema.leftPatch.substitute substitution

structure SemanticInverseBoundary
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (schema : SemanticLocalSchema CellKind IncidenceKind PortKind) where
  inverseSchemaId : String
  inverseSchema : SemanticLocalSchema CellKind IncidenceKind PortKind
  sourceReplay : inverseSchema.leftPatch = schema.rightPatch
  targetReplay : inverseSchema.rightPatch = schema.leftPatch

inductive SemanticInverseDisposition
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (schema : SemanticLocalSchema CellKind IncidenceKind PortKind) where
  | available (inverse : SemanticInverseBoundary schema)
  | failed (detail : String)

/-- This record contains only schema-indexed, endpoint-derived data.  It has
no arbitrary proposition field that can be discharged with `True`. -/
structure CarrierLiftObligation
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (schema : SemanticLocalSchema CellKind IncidenceKind PortKind) where
  obligationId : String

namespace CarrierLiftObligation

def source
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    {schema : SemanticLocalSchema CellKind IncidenceKind PortKind}
    (_obligation : CarrierLiftObligation schema) := schema.leftPatch

def target
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    {schema : SemanticLocalSchema CellKind IncidenceKind PortKind}
    (_obligation : CarrierLiftObligation schema) := schema.rightPatch

def outerInterface
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    {schema : SemanticLocalSchema CellKind IncidenceKind PortKind}
    (_obligation : CarrierLiftObligation schema) := schema.leftPatch.outerInterface

theorem target_outerInterface
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    {schema : SemanticLocalSchema CellKind IncidenceKind PortKind}
    (obligation : CarrierLiftObligation schema) :
    obligation.target.outerInterface = obligation.outerInterface := by
  exact schema.interfacePreserved.symm

end CarrierLiftObligation

/-! ## Admitted exact data and excluded raw candidates -/

structure ExactSemanticSchema
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (measurement : LocalityMeasurement CellKind IncidenceKind PortKind)
    (rules : SymbolicRuleSystem)
    (evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial)
    (work79Schema : SemanticLocalSchema CellKind IncidenceKind PortKind) where
  schemaId : String
  kind : SchemaKind
  schemaVariables : SchemaVariables
  supportExact : SchemaSupportExact schemaVariables work79Schema
  substitutions : AllowedSubstitutions schemaVariables
  contextWindow : ContextWindow
  locality : LocalityCoordinates
  matcher : EffectiveSourceMatcher work79Schema
  inverse : SemanticInverseBoundary work79Schema
  derivation : ∀ index : Fin substitutions.count,
    SymbolicDefectDerivation rules
      (evaluatePatch (work79Schema.leftPatch.substitute
        (substitutions.substitution index)))
      (evaluatePatch (work79Schema.rightPatch.substitute
        (substitutions.substitution index)))
  liftObligation : CarrierLiftObligation work79Schema

namespace ExactSemanticSchema

theorem semantic_exact
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {work79Schema : SemanticLocalSchema CellKind IncidenceKind PortKind}
    (schema : ExactSemanticSchema measurement rules evaluatePatch work79Schema)
    (index : Fin schema.substitutions.count) :
    evaluatePatch (work79Schema.leftPatch.substitute
      (schema.substitutions.substitution index)) =
    evaluatePatch (work79Schema.rightPatch.substitute
      (schema.substitutions.substitution index)) := by
  exact (schema.derivation index).exact

end ExactSemanticSchema

inductive ExcludedEvidence (left right : SemanticPolynomial) where
  | quotient (quotientName : String) (relation : Setoid SemanticPolynomial)
      (proof : relation.r left right)
  | debt (value : SemanticPolynomial) (nonzero : value ≠ 0)
      (accounts : right = left + value)
  | rejected (firstFailure : FailureGate) (detail : String)

def ExcludedEvidence.kind {left right : SemanticPolynomial} :
    ExcludedEvidence left right → SemanticEvidenceKind
  | .quotient _ _ _ => .quotient
  | .debt _ _ _ => .debt
  | .rejected _ _ => .rejected

def ExcludedEvidence.failureGate?
    {left right : SemanticPolynomial} :
    ExcludedEvidence left right → Option FailureGate
  | .quotient _ _ _ | .debt _ _ _ => none
  | .rejected firstFailure _ => some firstFailure

/-- Raw excluded candidates intentionally do not contain locality or matcher
correctness proofs, since either may be their first failed gate. -/
structure ExcludedSemanticSchema
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial) where
  schemaId : String
  kind : SchemaKind
  work79Schema : SemanticLocalSchema CellKind IncidenceKind PortKind
  schemaVariables : SchemaVariables
  substitutions : AllowedSubstitutions schemaVariables
  contextWindow : ContextWindow
  proposedLocality : LocalityCoordinates
  proposedMatcher : AtomSubstitution SemanticVariable →
    SemanticLocalPatch CellKind IncidenceKind PortKind → Bool
  inverseDisposition : SemanticInverseDisposition work79Schema
  liftObligation : CarrierLiftObligation work79Schema
  evidence : ∀ index : Fin substitutions.count,
    ExcludedEvidence
      (evaluatePatch (work79Schema.leftPatch.substitute
        (substitutions.substitution index)))
      (evaluatePatch (work79Schema.rightPatch.substitute
        (substitutions.substitution index)))

/-! ## Canonical automorphisms of the full finite ground syntax -/

/-- Reorder a literal finite list by a permutation of its positions.  The
inverse in this formula means an old position `i` moves to position `p i`. -/
def permuteLiteralList {alpha : Type u} (values : List alpha)
    (permutation : Equiv.Perm (Fin values.length)) : List alpha :=
  List.ofFn fun index => values.get (permutation.symm index)

@[simp] theorem permuteLiteralList_identity {alpha : Type u}
    (values : List alpha) :
    permuteLiteralList values (Equiv.refl _) = values := by
  simp [permuteLiteralList]

/-- Extend a cell-position permutation to the natural-number endpoint names
stored by Work 79.  Ill-formed out-of-range names remain fixed; admitted
occurrences are well formed, so their live endpoints take the first branch. -/
def transportCellIndex {size : Nat}
    (permutation : Equiv.Perm (Fin size)) (index : Nat) : Nat :=
  if within : index < size then permutation ⟨index, within⟩ else index

@[simp] theorem transportCellIndex_identity {size index : Nat} :
    transportCellIndex (Equiv.refl (Fin size)) index = index := by
  simp [transportCellIndex]

/-- The canonical finite ambient permutation type of a literal patch. -/
structure PatchComponentPermutation
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) where
  cells : Equiv.Perm (Fin patch.changedCells.length)
  incidences : Equiv.Perm (Fin patch.changedIncidences.length)
  ports : Equiv.Perm (Fin patch.outerInterface.length)

namespace PatchComponentPermutation

def identity
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) :
    PatchComponentPermutation patch where
  cells := Equiv.refl _
  incidences := Equiv.refl _
  ports := Equiv.refl _

def compose
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    {patch : SemanticLocalPatch CellKind IncidenceKind PortKind}
    (first second : PatchComponentPermutation patch) :
    PatchComponentPermutation patch where
  cells := first.cells.trans second.cells
  incidences := first.incidences.trans second.incidences
  ports := first.ports.trans second.ports

def inverse
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    {patch : SemanticLocalPatch CellKind IncidenceKind PortKind}
    (permutation : PatchComponentPermutation patch) :
    PatchComponentPermutation patch where
  cells := permutation.cells.symm
  incidences := permutation.incidences.symm
  ports := permutation.ports.symm

end PatchComponentPermutation

def transportIncidence
    {IncidenceKind : Type u} {size : Nat}
    (cells : Equiv.Perm (Fin size))
    (incidence : LocalIncidence IncidenceKind) : LocalIncidence IncidenceKind where
  lowerCell := transportCellIndex cells incidence.lowerCell
  upperCell := transportCellIndex cells incidence.upperCell
  kind := incidence.kind
  orientation := incidence.orientation

def transportPort
    {PortKind : Type u} {size : Nat}
    (cells : Equiv.Perm (Fin size))
    (port : LocalInterfacePort PortKind) : LocalInterfacePort PortKind where
  cell := transportCellIndex cells port.cell
  kind := port.kind
  orientation := port.orientation

@[simp] theorem transportIncidence_identity
    {IncidenceKind : Type u} {size : Nat}
    (incidence : LocalIncidence IncidenceKind) :
    transportIncidence (Equiv.refl (Fin size)) incidence = incidence := by
  cases incidence
  simp [transportIncidence]

@[simp] theorem transportPort_identity
    {PortKind : Type u} {size : Nat}
    (port : LocalInterfacePort PortKind) :
    transportPort (Equiv.refl (Fin size)) port = port := by
  cases port
  simp [transportPort]

/-- The induced action on the entire patch.  Cells are moved as labeled,
typed records; incidence and port positions move independently while their
cell endpoints are transported by the cell permutation.  Kinds, labels, and
orientations are never caller-supplied replay fields. -/
def PatchComponentPermutation.reindexPatch
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    {patch : SemanticLocalPatch CellKind IncidenceKind PortKind}
    (permutation : PatchComponentPermutation patch) :
    SemanticLocalPatch CellKind IncidenceKind PortKind where
  changedCells := permuteLiteralList patch.changedCells permutation.cells
  changedIncidences :=
    (permuteLiteralList patch.changedIncidences permutation.incidences).map
      (transportIncidence permutation.cells)
  outerInterface :=
    (permuteLiteralList patch.outerInterface permutation.ports).map
      (transportPort permutation.cells)

@[simp] theorem PatchComponentPermutation.reindexPatch_identity
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) :
    (PatchComponentPermutation.identity patch).reindexPatch = patch := by
  rcases patch with ⟨cells, incidences, ports⟩
  change LocalPatch.mk
      (permuteLiteralList cells (Equiv.refl _))
      ((permuteLiteralList incidences (Equiv.refl _)).map
        (transportIncidence (Equiv.refl (Fin cells.length))))
      ((permuteLiteralList ports (Equiv.refl _)).map
        (transportPort (Equiv.refl (Fin cells.length)))) =
    LocalPatch.mk cells incidences ports
  rw [permuteLiteralList_identity, permuteLiteralList_identity,
    permuteLiteralList_identity]
  have incidencesReplay :
      incidences.map (transportIncidence (Equiv.refl (Fin cells.length))) =
        incidences := by
    induction incidences with
    | nil => rfl
    | cons incidence rest inductionHypothesis =>
        simp only [List.map_cons, transportIncidence_identity,
          inductionHypothesis]
  have portsReplay :
      ports.map (transportPort (Equiv.refl (Fin cells.length))) = ports := by
    induction ports with
    | nil => rfl
    | cons port rest inductionHypothesis =>
        simp only [List.map_cons, transportPort_identity, inductionHypothesis]
  rw [incidencesReplay, portsReplay]

/-- The ambient group is fixed canonically from all finite component-position
sets of both endpoints.  No external automorphism type can be selected. -/
structure FullGroundPermutation
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (source target :
      FramedSyntax Frame SemanticVariable CellKind IncidenceKind PortKind) where
  sourceContextFrames : Equiv.Perm (Fin source.contextFrames.length)
  targetContextFrames : Equiv.Perm (Fin target.contextFrames.length)
  sourcePatch : PatchComponentPermutation source.focus
  targetPatch : PatchComponentPermutation target.focus

namespace FullGroundPermutation

def identity
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (source target :
      FramedSyntax Frame SemanticVariable CellKind IncidenceKind PortKind) :
    FullGroundPermutation source target where
  sourceContextFrames := Equiv.refl _
  targetContextFrames := Equiv.refl _
  sourcePatch := PatchComponentPermutation.identity source.focus
  targetPatch := PatchComponentPermutation.identity target.focus

def compose
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {source target :
      FramedSyntax Frame SemanticVariable CellKind IncidenceKind PortKind}
    (first second : FullGroundPermutation source target) :
    FullGroundPermutation source target where
  sourceContextFrames := first.sourceContextFrames.trans second.sourceContextFrames
  targetContextFrames := first.targetContextFrames.trans second.targetContextFrames
  sourcePatch := first.sourcePatch.compose second.sourcePatch
  targetPatch := first.targetPatch.compose second.targetPatch

def inverse
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {source target :
      FramedSyntax Frame SemanticVariable CellKind IncidenceKind PortKind}
    (permutation : FullGroundPermutation source target) :
    FullGroundPermutation source target where
  sourceContextFrames := permutation.sourceContextFrames.symm
  targetContextFrames := permutation.targetContextFrames.symm
  sourcePatch := permutation.sourcePatch.inverse
  targetPatch := permutation.targetPatch.inverse

def reindexSource
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {source target :
      FramedSyntax Frame SemanticVariable CellKind IncidenceKind PortKind}
    (permutation : FullGroundPermutation source target) :
    FramedSyntax Frame SemanticVariable CellKind IncidenceKind PortKind where
  contextFrames := permuteLiteralList source.contextFrames
    permutation.sourceContextFrames
  focus := permutation.sourcePatch.reindexPatch

def reindexTarget
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {source target :
      FramedSyntax Frame SemanticVariable CellKind IncidenceKind PortKind}
    (permutation : FullGroundPermutation source target) :
    FramedSyntax Frame SemanticVariable CellKind IncidenceKind PortKind where
  contextFrames := permuteLiteralList target.contextFrames
    permutation.targetContextFrames
  focus := permutation.targetPatch.reindexPatch

end FullGroundPermutation

/-- This is definitionally the stabilizer (fixed-point subtype) of the full
component action on the ordered source/target pair.  In particular a cell
swap is admitted exactly when the induced incidence- and port-endpoint
transport fixes both complete framed endpoints. -/
structure GroundSyntaxAutomorphism
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (source target :
      FramedSyntax Frame SemanticVariable CellKind IncidenceKind PortKind) where
  permutation : FullGroundPermutation source target
  sourceReplay : permutation.reindexSource = source
  targetReplay : permutation.reindexTarget = target

namespace GroundSyntaxAutomorphism

def identity
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (source target :
      FramedSyntax Frame SemanticVariable CellKind IncidenceKind PortKind) :
    GroundSyntaxAutomorphism source target where
  permutation := FullGroundPermutation.identity source target
  sourceReplay := by
    cases source
    simp [FullGroundPermutation.reindexSource,
      FullGroundPermutation.identity]
  targetReplay := by
    cases target
    simp [FullGroundPermutation.reindexTarget,
      FullGroundPermutation.identity]

end GroundSyntaxAutomorphism

/-- A finite enumeration of exactly the fixed-point component permutations. -/
structure FullOccurrenceStabilizer
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (source target :
      FramedSyntax Frame SemanticVariable CellKind IncidenceKind PortKind) where
  count : Nat
  element : Fin count → GroundSyntaxAutomorphism source target
  nodup : Function.Injective element
  identityIndex : Fin count
  identityReplay : element identityIndex =
    GroundSyntaxAutomorphism.identity source target
  composeIndex : Fin count → Fin count → Fin count
  composeReplay : ∀ first second,
    (element (composeIndex first second)).permutation =
      (element first).permutation.compose (element second).permutation
  inverseIndex : Fin count → Fin count
  inverseReplay : ∀ index,
    (element (inverseIndex index)).permutation =
      (element index).permutation.inverse
  complete : ∀ automorphism : GroundSyntaxAutomorphism source target,
    ∃ index, element index = automorphism

structure AllowedSubstitutionWitness
    {schemaVars : SchemaVariables}
    (allowed : AllowedSubstitutions schemaVars)
    (actual : AtomSubstitution SemanticVariable) where
  index : Fin allowed.count
  replay : actual = allowed.substitution index

/-! ## Actual Work-79 policy, family, and occurrences -/

structure CandidatePresentation
    (Frame : Type u) (CellKind : Type v) (IncidenceKind : Type w)
    (PortKind : Type x)
    (measurement : LocalityMeasurement CellKind IncidenceKind PortKind)
    (rules : SymbolicRuleSystem)
    (evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial) where
  policy : SemanticForwardAdmissionPolicy CellKind IncidenceKind PortKind
  family : SemanticFiniteSchemaFamily CellKind IncidenceKind PortKind policy
  schemaData : ∀ index : Fin family.schemaCount,
    ExactSemanticSchema measurement rules evaluatePatch (family.schema index)
  schemaCountExact : family.schemaCount = 18
  admittedCensus : Fin family.schemaCount ≃ SchemaKind × SchemaDirection
  admittedKindReplay : ∀ index,
    (schemaData index).kind = (admittedCensus index).1
  directedInverseReplay : ∀ index,
    (schemaData index).inverse.inverseSchemaId =
      (schemaData (admittedCensus.symm
        ((admittedCensus index).1, (admittedCensus index).2.inverse))).schemaId
  directedInverseSchemaReplay : ∀ index,
    (schemaData index).inverse.inverseSchema =
      family.schema (admittedCensus.symm
        ((admittedCensus index).1, (admittedCensus index).2.inverse))
  declarationIdReplay : ∀ index,
    (family.declaration index).declarationId = (schemaData index).schemaId
  uniformLocality : LocalityCoordinates
  uniformContextWindow : ContextWindow
  schemaWithinUniform : ∀ index,
    WithinLocality measurement uniformLocality uniformContextWindow
      (schemaData index).contextWindow (family.schema index)
  schemaIdsDistinct : ∀ left right,
    (schemaData left).schemaId = (schemaData right).schemaId → left = right
  occurrenceStabilizer : ∀
    (occurrence : SemanticGroundOccurrence Frame family)
    (_allowed : AllowedSubstitutionWitness
      (schemaData occurrence.schemaIndex).substitutions
      occurrence.atomSubstitution),
    FullOccurrenceStabilizer occurrence.source occurrence.target
  excludedCount : Nat
  excluded : Fin excludedCount → ExcludedSemanticSchema evaluatePatch
  excludedCountExact : excludedCount = 10
  excludedCensus : Fin excludedCount ≃ ExcludedControlKind
  excludedEvidenceReplay : ∀ index substitution,
    ((excluded index).evidence substitution).kind =
      (excludedCensus index).evidenceKind
  excludedFailureReplay : ∀ index substitution,
    ((excluded index).evidence substitution).failureGate? =
      (excludedCensus index).failureGate?
  excludedIdsDistinct : ∀ left right,
    (excluded left).schemaId = (excluded right).schemaId → left = right
  admittedExcludedIdsDisjoint : ∀ admittedIndex excludedIndex,
    (schemaData admittedIndex).schemaId ≠ (excluded excludedIndex).schemaId
  manifestEntry : Fin (family.schemaCount + excludedCount) →
    Sum (Fin family.schemaCount) (Fin excludedCount)
  manifestNodup : Function.Injective manifestEntry
  manifestComplete : ∀ entry, ∃ index, manifestEntry index = entry

namespace CandidatePresentation

def registrySchemaId
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch) :
    Sum (Fin presentation.family.schemaCount)
      (Fin presentation.excludedCount) → String
  | .inl index => (presentation.schemaData index).schemaId
  | .inr index => (presentation.excluded index).schemaId

theorem registrySchemaId_injective
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch) :
    Function.Injective presentation.registrySchemaId := by
  intro left right equality
  cases left with
  | inl leftIndex =>
      cases right with
      | inl rightIndex =>
          congr 1
          exact presentation.schemaIdsDistinct leftIndex rightIndex equality
      | inr rightIndex =>
          exact False.elim
            (presentation.admittedExcludedIdsDisjoint leftIndex rightIndex equality)
  | inr leftIndex =>
      cases right with
      | inl rightIndex =>
          exact False.elim
            (presentation.admittedExcludedIdsDisjoint rightIndex leftIndex
              equality.symm)
      | inr rightIndex =>
          congr 1
          exact presentation.excludedIdsDistinct leftIndex rightIndex equality

noncomputable def manifestEquiv
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch) :
    Fin (presentation.family.schemaCount + presentation.excludedCount) ≃
      Sum (Fin presentation.family.schemaCount)
        (Fin presentation.excludedCount) :=
  Equiv.ofBijective presentation.manifestEntry
    ⟨presentation.manifestNodup, presentation.manifestComplete⟩

theorem admitted_count_exact
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch) :
    presentation.family.schemaCount = 18 := presentation.schemaCountExact

theorem excluded_count_exact
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch) :
    presentation.excludedCount = 10 := presentation.excludedCountExact

theorem full_manifest_count_exact
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch) :
    presentation.family.schemaCount + presentation.excludedCount = 28 := by
  rw [presentation.schemaCountExact, presentation.excludedCountExact]

theorem declaration_approved
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch)
    (index : Fin presentation.family.schemaCount) :
    presentation.policy.Approved (presentation.family.schema index) := by
  exact presentation.family.schema_approved index

end CandidatePresentation

structure PresentationGroundOccurrence
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch) where
  work79Occurrence : SemanticGroundOccurrence Frame presentation.family
  allowed : AllowedSubstitutionWitness
    (presentation.schemaData work79Occurrence.schemaIndex).substitutions
    work79Occurrence.atomSubstitution

abbrev GeometricSyntax
    (Frame : Type u) (CellKind : Type v) (IncidenceKind : Type w)
    (PortKind : Type x) :=
  FramedSyntax Frame SemanticVariable CellKind IncidenceKind PortKind

namespace PresentationGroundOccurrence

variable
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}

def source (occurrence : PresentationGroundOccurrence presentation) :
    GeometricSyntax Frame CellKind IncidenceKind PortKind :=
  occurrence.work79Occurrence.source

def target (occurrence : PresentationGroundOccurrence presentation) :
    GeometricSyntax Frame CellKind IncidenceKind PortKind :=
  occurrence.work79Occurrence.target

@[simp] theorem source_context_eq_target_context
    (occurrence : PresentationGroundOccurrence presentation) :
    occurrence.source.contextFrames = occurrence.target.contextFrames := by
  exact occurrence.work79Occurrence.source_contextFrames_eq_target_contextFrames

theorem interface_preserved
    (occurrence : PresentationGroundOccurrence presentation) :
    occurrence.source.focus.outerInterface =
      occurrence.target.focus.outerInterface := by
  exact occurrence.work79Occurrence.interface_preserved

theorem semantic_exact
    (occurrence : PresentationGroundOccurrence presentation) :
    evaluatePatch occurrence.source.focus =
      evaluatePatch occurrence.target.focus := by
  have exactAtIndex :=
    (presentation.schemaData occurrence.work79Occurrence.schemaIndex).semantic_exact
      occurrence.allowed.index
  simpa [source, target, GroundOccurrence.source, GroundOccurrence.target,
    GroundOccurrence.leftPatch, GroundOccurrence.rightPatch,
    occurrence.allowed.replay] using exactAtIndex

theorem source_matcher_replays
    (occurrence : PresentationGroundOccurrence presentation) :
    (presentation.schemaData occurrence.work79Occurrence.schemaIndex).matcher.accepts
      occurrence.work79Occurrence.atomSubstitution occurrence.source.focus = true := by
  apply ((presentation.schemaData
    occurrence.work79Occurrence.schemaIndex).matcher.correct _ _).2
  simp [source, GroundOccurrence.source, GroundOccurrence.leftPatch]

def stabilizer (occurrence : PresentationGroundOccurrence presentation) :
    FullOccurrenceStabilizer occurrence.source occurrence.target :=
  presentation.occurrenceStabilizer occurrence.work79Occurrence occurrence.allowed

end PresentationGroundOccurrence

/-! ## Typed Work-79 to Work-80 realization -/

/-- Literal occurrence extraction is fixed centrally from the Work-79 cell
word.  A realization may prove that Work-80 extracts this list, but cannot
choose a different occurrence list. -/
def literalPatchOccurrences
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) :
    List RawSignedOccurrence :=
  patch.changedCells.filterMap fun cell => occurrenceFromLabels cell.labels

def incidenceTraversesBoundaryEdge
    {IncidenceKind : Type u}
    (incidence : LocalIncidence IncidenceKind)
    (edge : SemanticVertex × SemanticVertex) : Prop :=
  match incidence.orientation with
  | .positive =>
      edge.1.name = incidence.lowerCell ∧
        edge.2.name = incidence.upperCell
  | .negative =>
      edge.1.name = incidence.upperCell ∧
        edge.2.name = incidence.lowerCell

def portTraversesBoundaryEdge
    {PortKind : Type u} (port : LocalInterfacePort PortKind)
    (edge : SemanticVertex × SemanticVertex) : Prop :=
  match port.orientation with
  | .positive => edge.1.name = port.cell
  | .negative => edge.2.name = port.cell

/-- Typed maps from every literal patch component into its Work-80 boundary,
together with label, endpoint, interface, and orientation replay. -/
structure PatchBoundaryReplay
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind)
    (boundary : RawSemanticBoundary) where
  cellFace : Fin patch.changedCells.length ≃ Fin boundary.faces.length
  faceNameReplay : ∀ index,
    (boundary.faces.get (cellFace index)).faceName = index.val
  faceLabelsReplay : ∀ index,
    polygonLabels (boundary.faces.get (cellFace index)) =
      (patch.changedCells.get index).labels
  incidenceEdge : Fin patch.changedIncidences.length →
    Fin (boundaryEdges boundary).length
  incidenceEdgeInjective : Function.Injective incidenceEdge
  incidenceReplay : ∀ index,
    incidenceTraversesBoundaryEdge (patch.changedIncidences.get index)
      ((boundaryEdges boundary).get (incidenceEdge index))
  interfaceVertex : Fin patch.outerInterface.length →
    Fin (boundaryVertices boundary).length
  interfaceVertexInjective : Function.Injective interfaceVertex
  interfaceCellReplay : ∀ index,
    ((boundaryVertices boundary).get (interfaceVertex index)).name =
      (patch.outerInterface.get index).cell
  interfaceEdge : Fin patch.outerInterface.length →
    Fin (boundaryEdges boundary).length
  interfaceEdgeInjective : Function.Injective interfaceEdge
  interfaceOrientationReplay : ∀ index,
    portTraversesBoundaryEdge (patch.outerInterface.get index)
      ((boundaryEdges boundary).get (interfaceEdge index))

/-- A realization is not a scalar evaluator equation: it supplies the typed
component maps above, replays the central literal occurrence list, and only
then relates that list's collection to the Work-79 evaluator. -/
structure TypedPatchRealization
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    (evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial) where
  boundaryOf : SemanticLocalPatch CellKind IncidenceKind PortKind →
    RawSemanticBoundary
  structuralReplay : ∀ patch, PatchBoundaryReplay patch (boundaryOf patch)
  occurrenceReplay : ∀ patch,
    occurrenceList (boundaryOf patch) = literalPatchOccurrences patch
  evaluationReplay : ∀ patch,
    evaluatePatch patch = collectRawOccurrences (literalPatchOccurrences patch)

namespace TypedPatchRealization

theorem semantic_replay
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (realization : TypedPatchRealization evaluatePatch)
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) :
    evaluatePatch patch = semanticPhi (realization.boundaryOf patch) := by
  rw [realization.evaluationReplay, ← realization.occurrenceReplay]
  exact collect_occurrenceList_eq_semanticPhi _

end TypedPatchRealization

/-! ## Componentwise structural theory, admitted moves, and raw paths -/

/-- Structural reindexing consists only of the five typed bijections which
can act on geometric syntax.  Cell indices and orientations are structural
coordinates and are therefore fixed by the derived action. -/
structure TypedStructuralReindexing
    (Frame : Type u) (CellKind : Type v) (IncidenceKind : Type w)
    (PortKind : Type x) where
  contextFrames : Frame ≃ Frame
  cellKinds : CellKind ≃ CellKind
  incidenceKinds : IncidenceKind ≃ IncidenceKind
  portKinds : PortKind ≃ PortKind
  labels : SemanticVariable ≃ SemanticVariable

namespace TypedStructuralReindexing

def reindexLabel
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind) :
    SemanticAtomicLabel → SemanticAtomicLabel
  | .zero => .zero
  | .one => .one
  | .negOne => .negOne
  | .variable atom => .variable (reindexing.labels atom)

def reindexCell
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (cell : LocalCell SemanticVariable CellKind) :
    LocalCell SemanticVariable CellKind where
  kind := reindexing.cellKinds cell.kind
  labels := cell.labels.map reindexing.reindexLabel

def reindexIncidence
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (incidence : LocalIncidence IncidenceKind) : LocalIncidence IncidenceKind where
  lowerCell := incidence.lowerCell
  upperCell := incidence.upperCell
  kind := reindexing.incidenceKinds incidence.kind
  orientation := incidence.orientation

def reindexPort
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (port : LocalInterfacePort PortKind) : LocalInterfacePort PortKind where
  cell := port.cell
  kind := reindexing.portKinds port.kind
  orientation := port.orientation

def reindexPatch
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) :
    SemanticLocalPatch CellKind IncidenceKind PortKind where
  changedCells := patch.changedCells.map reindexing.reindexCell
  changedIncidences := patch.changedIncidences.map reindexing.reindexIncidence
  outerInterface := patch.outerInterface.map reindexing.reindexPort

def reindexSyntax
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (object : GeometricSyntax Frame CellKind IncidenceKind PortKind) :
    GeometricSyntax Frame CellKind IncidenceKind PortKind where
  contextFrames := object.contextFrames.map reindexing.contextFrames
  focus := reindexing.reindexPatch object.focus

def inverse
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind) :
    TypedStructuralReindexing Frame CellKind IncidenceKind PortKind where
  contextFrames := reindexing.contextFrames.symm
  cellKinds := reindexing.cellKinds.symm
  incidenceKinds := reindexing.incidenceKinds.symm
  portKinds := reindexing.portKinds.symm
  labels := reindexing.labels.symm

@[simp] theorem reindexLabel_inverse
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (label : SemanticAtomicLabel) :
    reindexing.inverse.reindexLabel (reindexing.reindexLabel label) = label := by
  cases label <;> simp [reindexLabel, inverse]

@[simp] theorem reindexCell_inverse
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (cell : LocalCell SemanticVariable CellKind) :
    reindexing.inverse.reindexCell (reindexing.reindexCell cell) = cell := by
  rcases cell with ⟨kind, labels⟩
  change LocalCell.mk
      (reindexing.cellKinds.symm (reindexing.cellKinds kind))
      (List.map reindexing.inverse.reindexLabel
        (List.map reindexing.reindexLabel labels)) =
    LocalCell.mk kind labels
  rw [reindexing.cellKinds.symm_apply_apply, List.map_map]
  have labelsReplay :
      List.map (reindexing.inverse.reindexLabel ∘ reindexing.reindexLabel)
        labels = labels := by
    induction labels with
    | nil => rfl
    | cons label rest inductionHypothesis =>
        simp only [List.map_cons, Function.comp_apply,
          reindexLabel_inverse, inductionHypothesis]
  rw [labelsReplay]

@[simp] theorem reindexIncidence_inverse
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (incidence : LocalIncidence IncidenceKind) :
    reindexing.inverse.reindexIncidence (reindexing.reindexIncidence incidence) =
      incidence := by
  cases incidence
  simp [reindexIncidence, inverse]

@[simp] theorem reindexPort_inverse
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (port : LocalInterfacePort PortKind) :
    reindexing.inverse.reindexPort (reindexing.reindexPort port) = port := by
  cases port
  simp [reindexPort, inverse]

@[simp] theorem reindexPatch_inverse
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) :
    reindexing.inverse.reindexPatch (reindexing.reindexPatch patch) = patch := by
  rcases patch with ⟨cells, incidences, ports⟩
  change LocalPatch.mk (List.map reindexing.inverse.reindexCell
        (List.map reindexing.reindexCell cells))
      (List.map reindexing.inverse.reindexIncidence
        (List.map reindexing.reindexIncidence incidences))
      (List.map reindexing.inverse.reindexPort
        (List.map reindexing.reindexPort ports)) =
    LocalPatch.mk cells incidences ports
  have cellsReplay : List.map reindexing.inverse.reindexCell
        (List.map reindexing.reindexCell cells) = cells := by
    rw [List.map_map]
    induction cells with
    | nil => rfl
    | cons cell rest inductionHypothesis =>
        simp only [List.map_cons, Function.comp_apply, reindexCell_inverse,
          inductionHypothesis]
  have incidencesReplay : List.map reindexing.inverse.reindexIncidence
        (List.map reindexing.reindexIncidence incidences) = incidences := by
    rw [List.map_map]
    induction incidences with
    | nil => rfl
    | cons incidence rest inductionHypothesis =>
        simp only [List.map_cons, Function.comp_apply,
          reindexIncidence_inverse, inductionHypothesis]
  have portsReplay : List.map reindexing.inverse.reindexPort
        (List.map reindexing.reindexPort ports) = ports := by
    rw [List.map_map]
    induction ports with
    | nil => rfl
    | cons port rest inductionHypothesis =>
        simp only [List.map_cons, Function.comp_apply, reindexPort_inverse,
          inductionHypothesis]
  rw [cellsReplay, incidencesReplay, portsReplay]

@[simp] theorem reindexSyntax_inverse
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (object : GeometricSyntax Frame CellKind IncidenceKind PortKind) :
    reindexing.inverse.reindexSyntax (reindexing.reindexSyntax object) = object := by
  rcases object with ⟨frames, focus⟩
  change FramedSyntax.mk (List.map reindexing.contextFrames.symm
        (List.map reindexing.contextFrames frames))
      (reindexing.inverse.reindexPatch (reindexing.reindexPatch focus)) =
    FramedSyntax.mk frames focus
  have framesReplay : List.map reindexing.contextFrames.symm
        (List.map reindexing.contextFrames frames) = frames := by
    rw [List.map_map]
    induction frames with
    | nil => rfl
    | cons frame rest inductionHypothesis =>
        simp only [List.map_cons, Function.comp_apply,
          Equiv.symm_apply_apply, inductionHypothesis]
  rw [framesReplay, reindexPatch_inverse]

def syntaxEquiv
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind) :
    GeometricSyntax Frame CellKind IncidenceKind PortKind ≃
      GeometricSyntax Frame CellKind IncidenceKind PortKind where
  toFun := reindexing.reindexSyntax
  invFun := reindexing.inverse.reindexSyntax
  left_inv := reindexing.reindexSyntax_inverse
  right_inv := fun object => by
    simpa [inverse] using reindexing.inverse.reindexSyntax_inverse object

/-- The five component bijections exposed at their concrete typed levels.
The whole-syntax equivalence above is derived from these maps. -/
def labelEquiv
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind) :
    SemanticAtomicLabel ≃ SemanticAtomicLabel where
  toFun := reindexing.reindexLabel
  invFun := reindexing.inverse.reindexLabel
  left_inv := reindexing.reindexLabel_inverse
  right_inv := fun label => by
    simpa [inverse] using reindexing.inverse.reindexLabel_inverse label

def cellEquiv
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind) :
    LocalCell SemanticVariable CellKind ≃ LocalCell SemanticVariable CellKind where
  toFun := reindexing.reindexCell
  invFun := reindexing.inverse.reindexCell
  left_inv := reindexing.reindexCell_inverse
  right_inv := fun cell => by
    simpa [inverse] using reindexing.inverse.reindexCell_inverse cell

def incidenceEquiv
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind) :
    LocalIncidence IncidenceKind ≃ LocalIncidence IncidenceKind where
  toFun := reindexing.reindexIncidence
  invFun := reindexing.inverse.reindexIncidence
  left_inv := reindexing.reindexIncidence_inverse
  right_inv := fun incidence => by
    simpa [inverse] using reindexing.inverse.reindexIncidence_inverse incidence

def portEquiv
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind) :
    LocalInterfacePort PortKind ≃ LocalInterfacePort PortKind where
  toFun := reindexing.reindexPort
  invFun := reindexing.inverse.reindexPort
  left_inv := reindexing.reindexPort_inverse
  right_inv := fun port => by
    simpa [inverse] using reindexing.inverse.reindexPort_inverse port

@[simp] theorem reindexLabel_zero
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind) :
    reindexing.reindexLabel .zero = .zero := rfl

@[simp] theorem reindexLabel_one
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind) :
    reindexing.reindexLabel .one = .one := rfl

@[simp] theorem reindexLabel_negOne
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind) :
    reindexing.reindexLabel .negOne = .negOne := rfl

@[simp] theorem reindexLabel_variable
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (atom : SemanticVariable) :
    reindexing.reindexLabel (.variable atom) =
      .variable (reindexing.labels atom) := rfl

@[simp] theorem reindexCell_kind
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (cell : LocalCell SemanticVariable CellKind) :
    (reindexing.reindexCell cell).kind = reindexing.cellKinds cell.kind := rfl

@[simp] theorem reindexCell_labels
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (cell : LocalCell SemanticVariable CellKind) :
    (reindexing.reindexCell cell).labels =
      cell.labels.map reindexing.reindexLabel := rfl

@[simp] theorem reindexIncidence_lowerCell
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (incidence : LocalIncidence IncidenceKind) :
    (reindexing.reindexIncidence incidence).lowerCell = incidence.lowerCell := rfl

@[simp] theorem reindexIncidence_upperCell
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (incidence : LocalIncidence IncidenceKind) :
    (reindexing.reindexIncidence incidence).upperCell = incidence.upperCell := rfl

@[simp] theorem reindexIncidence_orientation
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (incidence : LocalIncidence IncidenceKind) :
    (reindexing.reindexIncidence incidence).orientation = incidence.orientation := rfl

@[simp] theorem reindexIncidence_kind
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (incidence : LocalIncidence IncidenceKind) :
    (reindexing.reindexIncidence incidence).kind =
      reindexing.incidenceKinds incidence.kind := rfl

@[simp] theorem reindexPort_cell
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (port : LocalInterfacePort PortKind) :
    (reindexing.reindexPort port).cell = port.cell := rfl

@[simp] theorem reindexPort_orientation
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (port : LocalInterfacePort PortKind) :
    (reindexing.reindexPort port).orientation = port.orientation := rfl

@[simp] theorem reindexPort_kind
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (port : LocalInterfacePort PortKind) :
    (reindexing.reindexPort port).kind = reindexing.portKinds port.kind := rfl

@[simp] theorem reindexPatch_changedIncidences
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) :
    (reindexing.reindexPatch patch).changedIncidences =
      patch.changedIncidences.map reindexing.reindexIncidence := rfl

@[simp] theorem reindexPatch_outerInterface
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind)
    (patch : SemanticLocalPatch CellKind IncidenceKind PortKind) :
    (reindexing.reindexPatch patch).outerInterface =
      patch.outerInterface.map reindexing.reindexPort := rfl

end TypedStructuralReindexing

structure StructuralIsomorphism
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (semantic : GeometricSyntax Frame CellKind IncidenceKind PortKind →
      SemanticPolynomial) where
  equationId : String
  reindexing : TypedStructuralReindexing Frame CellKind IncidenceKind PortKind
  source : GeometricSyntax Frame CellKind IncidenceKind PortKind
  target : GeometricSyntax Frame CellKind IncidenceKind PortKind
  sourceAction : reindexing.reindexSyntax source = target
  semanticNatural : ∀ object,
    semantic (reindexing.reindexSyntax object) = semantic object

namespace StructuralIsomorphism

theorem endpoint_exact
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {semantic : GeometricSyntax Frame CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (equation : StructuralIsomorphism semantic) :
    semantic equation.source = semantic equation.target := by
  rw [← equation.sourceAction]
  exact (equation.semanticNatural equation.source).symm

end StructuralIsomorphism

/-- An equation is in `E_geom` only through this typed index. -/
structure StructuralEquationTheory
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (semantic : GeometricSyntax Frame CellKind IncidenceKind PortKind →
      SemanticPolynomial) where
  Equation : Type (max u v w x)
  equation : Equation → StructuralIsomorphism semantic

structure DigestEngine where
  digest : String → String

/-- A move family separates its finite schema language from its generally
unbounded collection of grounded instances and histories. -/
structure VerticalMoveFamily {Syntax : Type u}
    (semantic : Syntax → SemanticPolynomial) where
  Schema : Type u
  schemaDigest : Schema → String
  schemaSource : Schema → Syntax
  schemaTarget : Schema → Syntax
  schemaExact : ∀ schema,
    semantic (schemaSource schema) = semantic (schemaTarget schema)
  schemaSubstitutions : Schema → List (AtomSubstitution SemanticVariable)
  schemaSubstitutionsNonempty : ∀ schema,
    schemaSubstitutions schema ≠ []
  schemaContextWindow : Schema → ContextWindow
  Edge : Type u
  schemaOf : Edge → Schema
  source : Edge → Syntax
  target : Edge → Syntax
  exact : ∀ edge, semantic (source edge) = semantic (target edge)

/-- Horizontal families have the same schema/ground-instance separation as
vertical families.  A binding below restricts their schemas to a neutral
selected subfamily of the frozen Work-84 registry. -/
structure HorizontalMoveFamily {Syntax : Type u}
    (semantic : Syntax → SemanticPolynomial) where
  Schema : Type u
  schemaDigest : Schema → String
  Edge : Type u
  schemaOf : Edge → Schema
  source : Edge → Syntax
  target : Edge → Syntax
  exact : ∀ edge, semantic (source edge) = semantic (target edge)

def serializeVerticalSchemaDigests
    {Syntax : Type u} {semantic : Syntax → SemanticPolynomial}
    (vertical : VerticalMoveFamily semantic) (schemas : List vertical.Schema) :
    String :=
  String.intercalate "\n" (schemas.map vertical.schemaDigest)

/-- Frozen finite schema manifest.  It deliberately contains no grounded
move examples, search histories, or regression fixtures. -/
structure VerticalSchemaManifest
    {Syntax : Type u} {semantic : Syntax → SemanticPolynomial}
    (vertical : VerticalMoveFamily semantic) (engine : DigestEngine) where
  orderedSchemas : List vertical.Schema
  nodup : orderedSchemas.Nodup
  complete : ∀ schema, schema ∈ orderedSchemas
  serialization : String
  serializationReplay : serialization =
    serializeVerticalSchemaDigests vertical orderedSchemas
  manifestDigest : String
  digestReplay : manifestDigest = engine.digest serialization

/-- Exact typed binding to Work 82's ordered four-schema registry and its
per-schema digest convention. -/
structure Work82VerticalManifestBinding
    {Syntax : Type u} {semantic : Syntax → SemanticPolynomial}
    {vertical : VerticalMoveFamily semantic} {engine : DigestEngine}
    (manifest : VerticalSchemaManifest vertical engine) where
  schemaEquiv : vertical.Schema ≃
    EnvLean.BoundaryFibration.VerticalSchema
  orderedReplay : manifest.orderedSchemas.map schemaEquiv =
    EnvLean.BoundaryFibration.Mv
  schemaDigestReplay : ∀ schema,
    vertical.schemaDigest schema =
      EnvLean.BoundaryFibration.verticalSchemaDigest (schemaEquiv schema)
  fourSchemas : manifest.orderedSchemas.length = 4

/-- Every ground edge admitted by a Work-82-bound family is backed by an
actual replayed Work-82 `VerticalOccurrence`.  The two endpoint equations
bind the abstract syntax edge to the occurrence's common base sphere. -/
structure Work82VerticalOccurrenceBinding
    {Syntax : Type u} {semantic : Syntax → SemanticPolynomial}
    {vertical : VerticalMoveFamily semantic} {engine : DigestEngine}
    {manifest : VerticalSchemaManifest vertical engine}
    (manifestBinding : Work82VerticalManifestBinding manifest) where
  sphere : vertical.Edge → EnvLean.ArithmeticMacroball.SemanticSphere
  environment : vertical.Edge →
    EnvLean.BoundaryFibration.SimplicialCertificateReplayEnvironment
  kernel : ∀ edge,
    EnvLean.BoundaryFibration.VerticalReplayKernel (environment edge)
  sourceCarrier : ∀ edge,
    EnvLean.BoundaryFibration.Carrier (sphere edge) (environment edge)
  targetCarrier : ∀ edge,
    EnvLean.BoundaryFibration.Carrier (sphere edge) (environment edge)
  occurrence : ∀ edge,
    EnvLean.BoundaryFibration.VerticalOccurrence (kernel edge)
      (sourceCarrier edge) (targetCarrier edge)
  schemaReplay : ∀ edge,
    manifestBinding.schemaEquiv (vertical.schemaOf edge) =
      (occurrence edge).raw.schema
  sourceSemanticReplay : ∀ edge,
    semantic (vertical.source edge) = (sourceCarrier edge).semanticPhi
  targetSemanticReplay : ∀ edge,
    semantic (vertical.target edge) = (targetCarrier edge).semanticPhi

/-- Schema/occurrence data before the carrier-to-macro-syntax endpoint bridge
has been supplied.  This package is not accepted by raw paths or `G`. -/
structure Work82VerticalFamilyWithoutRealization
    {Syntax : Type u} (semantic : Syntax → SemanticPolynomial) where
  family : VerticalMoveFamily semantic
  digestEngine : DigestEngine
  manifest : VerticalSchemaManifest family digestEngine
  manifestBinding : Work82VerticalManifestBinding manifest
  occurrenceBinding : Work82VerticalOccurrenceBinding manifestBinding

/-- Exact missing bridge at the present macro-syntax abstraction.  Only a
single carrier realization, natural across spheres and replay environments,
could justify exposing Work-82 ground edges as macro-syntax paths. -/
structure Work82CarrierSyntaxRealization
    (Syntax : Type u) (semantic : Syntax → SemanticPolynomial) where
  realize : ∀ {sphere : EnvLean.ArithmeticMacroball.SemanticSphere}
    {environment :
      EnvLean.BoundaryFibration.SimplicialCertificateReplayEnvironment},
    EnvLean.BoundaryFibration.Carrier sphere environment → Syntax
  semanticReplay : ∀ {sphere environment}
    (carrier : EnvLean.BoundaryFibration.Carrier sphere environment),
    semantic (realize carrier) = carrier.semanticPhi

structure Work82VerticalEndpointRealization
    {Syntax : Type u} {semantic : Syntax → SemanticPolynomial}
    {vertical : VerticalMoveFamily semantic}
    {engine : DigestEngine}
    {manifest : VerticalSchemaManifest vertical engine}
    {manifestBinding : Work82VerticalManifestBinding manifest}
    (occurrenceBinding : Work82VerticalOccurrenceBinding manifestBinding)
    (realization : Work82CarrierSyntaxRealization Syntax semantic) where
  sourceReplay : ∀ edge,
    vertical.source edge =
      realization.realize (occurrenceBinding.sourceCarrier edge)
  targetReplay : ∀ edge,
    vertical.target edge =
      realization.realize (occurrenceBinding.targetCarrier edge)

/-- The only vertical-family package accepted by raw paths and `G`.
Schema membership, every occurrence, and both literal macro-syntax endpoints
are pinned to Work 82. -/
structure BoundWork82VerticalFamily
    {Syntax : Type u} (semantic : Syntax → SemanticPolynomial)
    extends Work82VerticalFamilyWithoutRealization semantic where
  carrierRealization : Work82CarrierSyntaxRealization Syntax semantic
  endpointRealization : Work82VerticalEndpointRealization
    occurrenceBinding carrierRealization

structure MissingVerticalRealizationObligation where
  obligationId : String
  detail : String
deriving DecidableEq, Repr

inductive Work82VerticalRealizationGate
    {Syntax : Type u} (semantic : Syntax → SemanticPolynomial) where
  | ready (vertical : BoundWork82VerticalFamily semantic)
  | missing
      (vertical : Work82VerticalFamilyWithoutRealization semantic)
      (obligation : MissingVerticalRealizationObligation)

namespace BoundWork82VerticalFamily

theorem edge_replays_work82
    {Syntax : Type u} {semantic : Syntax → SemanticPolynomial}
    (vertical : BoundWork82VerticalFamily semantic)
    (edge : vertical.family.Edge) :
    EnvLean.BoundaryFibration.replayVerticalOccurrence
        (vertical.occurrenceBinding.kernel edge)
        (vertical.occurrenceBinding.sourceCarrier edge).snapshot
        (vertical.occurrenceBinding.targetCarrier edge).snapshot
        (vertical.occurrenceBinding.occurrence edge).raw = true :=
  (vertical.occurrenceBinding.occurrence edge).replayed

theorem edge_schema_is_work82
    {Syntax : Type u} {semantic : Syntax → SemanticPolynomial}
    (vertical : BoundWork82VerticalFamily semantic)
    (edge : vertical.family.Edge) :
    vertical.manifestBinding.schemaEquiv (vertical.family.schemaOf edge) =
      (vertical.occurrenceBinding.occurrence edge).raw.schema :=
  vertical.occurrenceBinding.schemaReplay edge

end BoundWork82VerticalFamily

/-- Optional grounded regression instances are a different record from the
schema manifest, so adding or removing tests cannot change `M_v`. -/
structure VerticalGroundRegressionSuite
    {Syntax : Type u} {semantic : Syntax → SemanticPolynomial}
    (vertical : VerticalMoveFamily semantic) where
  Regression : Type u
  edge : Regression → vertical.Edge
  expectedSchema : Regression → vertical.Schema
  schemaReplay : ∀ regression,
    vertical.schemaOf (edge regression) = expectedSchema regression

/-- The exact Work-82 schema language with no grounded examples attached.
This witness demonstrates that freezing the four-row manifest is independent
of populating an optional regression suite. -/
def work82SchemaOnlyVerticalFamily
    {Syntax : Type u} (semantic : Syntax → SemanticPolynomial)
    (template : Syntax) :
    VerticalMoveFamily semantic where
  Schema := ULift.{u} EnvLean.BoundaryFibration.VerticalSchema
  schemaDigest := fun schema =>
    EnvLean.BoundaryFibration.verticalSchemaDigest schema.down
  schemaSource := fun _ => template
  schemaTarget := fun _ => template
  schemaExact := fun _ => rfl
  schemaSubstitutions := fun _ => [{ entries := [] }]
  schemaSubstitutionsNonempty := fun _ => by simp
  schemaContextWindow := fun _ => {
    inspectedLeft := 0
    inspectedRight := 0
    alteredIncidences := 0 }
  Edge := ULift.{u} Empty
  schemaOf := fun edge => Empty.elim edge.down
  source := fun edge => Empty.elim edge.down
  target := fun edge => Empty.elim edge.down
  exact := fun edge => Empty.elim edge.down

def liftedWork82Schemas (level : Type u) :
    List (ULift.{u} EnvLean.BoundaryFibration.VerticalSchema) :=
  let _ := level
  EnvLean.BoundaryFibration.Mv.map fun schema => ⟨schema⟩

def work82VerticalSchemaManifest
    {Syntax : Type u} (semantic : Syntax → SemanticPolynomial)
    (template : Syntax) (engine : DigestEngine) :
    VerticalSchemaManifest
      (work82SchemaOnlyVerticalFamily semantic template) engine where
  orderedSchemas := liftedWork82Schemas Syntax
  nodup := by
    change (liftedWork82Schemas Syntax).Nodup
    simp [liftedWork82Schemas, EnvLean.BoundaryFibration.Mv]
  complete := by
    intro schema
    rcases schema with ⟨schema⟩
    change ULift.up schema ∈ liftedWork82Schemas Syntax
    simp only [liftedWork82Schemas, List.mem_map]
    exact ⟨schema, EnvLean.BoundaryFibration.Mv_complete schema, rfl⟩
  serialization := serializeVerticalSchemaDigests
    (work82SchemaOnlyVerticalFamily semantic template)
      (liftedWork82Schemas Syntax)
  serializationReplay := rfl
  manifestDigest := engine.digest (serializeVerticalSchemaDigests
    (work82SchemaOnlyVerticalFamily semantic template)
      (liftedWork82Schemas Syntax))
  digestReplay := rfl

def work82VerticalManifestBinding
    {Syntax : Type u} (semantic : Syntax → SemanticPolynomial)
    (template : Syntax) (engine : DigestEngine) :
    Work82VerticalManifestBinding
      (work82VerticalSchemaManifest semantic template engine) where
  schemaEquiv := {
    toFun := ULift.down
    invFun := ULift.up
    left_inv := fun schema => by cases schema; rfl
    right_inv := fun _ => rfl }
  orderedReplay := by
    change (liftedWork82Schemas Syntax).map ULift.down =
      EnvLean.BoundaryFibration.Mv
    simp [liftedWork82Schemas, EnvLean.BoundaryFibration.Mv]
  schemaDigestReplay := fun _ => rfl
  fourSchemas := by
    change (liftedWork82Schemas Syntax).length = 4
    simp [liftedWork82Schemas, EnvLean.BoundaryFibration.Mv]

/-- With no supplied Work-82 occurrences, the four-schema language has no
ground edges.  Hence it cannot manufacture a vertical path merely from the
schema manifest. -/
def work82SchemaOnlyOccurrenceBinding
    {Syntax : Type u} (semantic : Syntax → SemanticPolynomial)
    (template : Syntax) (engine : DigestEngine) :
    Work82VerticalOccurrenceBinding
      (work82VerticalManifestBinding semantic template engine) where
  sphere := fun edge => Empty.elim edge.down
  environment := fun edge => Empty.elim edge.down
  kernel := fun edge => Empty.elim edge.down
  sourceCarrier := fun edge => Empty.elim edge.down
  targetCarrier := fun edge => Empty.elim edge.down
  occurrence := fun edge => Empty.elim edge.down
  schemaReplay := fun edge => Empty.elim edge.down
  sourceSemanticReplay := fun edge => Empty.elim edge.down
  targetSemanticReplay := fun edge => Empty.elim edge.down

def unrealizedWork82SchemaOnlyVerticalFamily
    {Syntax : Type u} (semantic : Syntax → SemanticPolynomial)
    (template : Syntax) (engine : DigestEngine) :
    Work82VerticalFamilyWithoutRealization semantic where
  family := work82SchemaOnlyVerticalFamily semantic template
  digestEngine := engine
  manifest := work82VerticalSchemaManifest semantic template engine
  manifestBinding := work82VerticalManifestBinding semantic template engine
  occurrenceBinding := work82SchemaOnlyOccurrenceBinding semantic template engine

def framedSemantic
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    (evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial) :
    FramedSyntax Frame SemanticVariable CellKind IncidenceKind PortKind →
      SemanticPolynomial :=
  fun object => evaluatePatch object.focus

/-! ## Concrete full-registry freeze seam -/

/-- Unlike an arbitrary payload serializer, this serializer's domain is the
full `CandidatePresentation`, including the 18-row admitted census, ten-row
control census, complete partition, Work-79 policy/family registry, IDs, and
all indexed evidence. -/
structure FullCandidateRegistrySerializer
    (Frame : Type u) (CellKind : Type v) (IncidenceKind : Type w)
    (PortKind : Type x)
    (measurement : LocalityMeasurement CellKind IncidenceKind PortKind)
    (rules : SymbolicRuleSystem)
    (evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial) where
  encode : CandidatePresentation Frame CellKind IncidenceKind PortKind
    measurement rules evaluatePatch → String
  injective : Function.Injective encode

structure FrozenCandidateRegistry
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch)
    (engine : DigestEngine) where
  snapshot : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch
  fullRegistrySerialization : String
  semanticLocalityDigest : String
  serializationReplay : fullRegistrySerialization = serializer.encode snapshot
  digestReplay : semanticLocalityDigest = engine.digest fullRegistrySerialization

namespace FrozenCandidateRegistry

def MatchesFullSerialization
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    (frozen : FrozenCandidateRegistry serializer engine)
    (candidate : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch) : Prop :=
  serializer.encode candidate = frozen.fullRegistrySerialization

theorem candidate_eq_snapshot_of_full_serialization
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    (frozen : FrozenCandidateRegistry serializer engine)
    {candidate : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    (matching : frozen.MatchesFullSerialization candidate) :
    candidate = frozen.snapshot := by
  apply serializer.injective
  exact matching.trans frozen.serializationReplay

/-- Digest equality remains metadata and creates no identity theorem. -/
structure DigestCollisionObligation
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    (frozen : FrozenCandidateRegistry serializer engine) where
  candidate : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch
  changed : candidate ≠ frozen.snapshot
  sameDigest : engine.digest (serializer.encode candidate) =
    frozen.semanticLocalityDigest

end FrozenCandidateRegistry

/-! ## Neutral frozen subfamily selection and horizontal binding -/

/-- Canonical serialization of one selected row: the injective serialization
of the complete frozen Work-84 registry (including both censuses and the
partition) followed by the row's canonical finite index. -/
def FrozenCandidateRegistry.selectedSchemaSerialization
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    (frozen : FrozenCandidateRegistry serializer engine)
    (index : Fin frozen.snapshot.family.schemaCount) : String :=
  frozen.fullRegistrySerialization ++
    "\nwork84-admitted-index=" ++ toString index.val

def serializeCandidateSubfamily
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    (frozen : FrozenCandidateRegistry serializer engine)
    {selectedCount excludedCount : Nat}
    (selectedIndex : Fin selectedCount →
      Fin frozen.snapshot.family.schemaCount)
    (excludedIndex : Fin excludedCount →
      Fin frozen.snapshot.family.schemaCount) :
    String :=
  let selected := (List.ofFn selectedIndex).map fun index =>
    "selected:" ++ frozen.selectedSchemaSerialization index
  let excluded := (List.ofFn excludedIndex).map fun index =>
    "excluded:" ++ frozen.selectedSchemaSerialization index
  String.intercalate "\n" (selected ++ excluded)

/-- Pure finite-set partition data.  It has no semantic status vocabulary and
therefore can demonstrate cardinality shapes without inventing Work-85
evidence. -/
structure CompleteIndexPartition (candidateCount : Nat) where
  selectedCount : Nat
  selectedIndex : Fin selectedCount → Fin candidateCount
  selectedNodup : Function.Injective selectedIndex
  excludedCount : Nat
  countExact : selectedCount + excludedCount = candidateCount
  excludedIndex : Fin excludedCount → Fin candidateCount
  excludedNodup : Function.Injective excludedIndex
  selectedExcludedDisjoint : ∀ selected excluded,
    selectedIndex selected ≠ excludedIndex excluded
  partitionComplete : ∀ index,
    (∃ selected, selectedIndex selected = index) ∨
      (∃ excluded, excludedIndex excluded = index)

/-- Structural attack fixtures: both, neither, and a proper subfamily are all
representable, but none carries a geometric-classification proposition. -/
def structuralSelectBoth : CompleteIndexPartition 2 where
  selectedCount := 2
  selectedIndex := id
  selectedNodup := fun _ _ equality => equality
  excludedCount := 0
  countExact := rfl
  excludedIndex := Fin.elim0
  excludedNodup := fun index => Fin.elim0 index
  selectedExcludedDisjoint := fun _ excluded => Fin.elim0 excluded
  partitionComplete := fun index => Or.inl ⟨index, rfl⟩

def structuralSelectNeither : CompleteIndexPartition 2 where
  selectedCount := 0
  selectedIndex := Fin.elim0
  selectedNodup := fun index => Fin.elim0 index
  excludedCount := 2
  countExact := rfl
  excludedIndex := id
  excludedNodup := fun _ _ equality => equality
  selectedExcludedDisjoint := fun selected => Fin.elim0 selected
  partitionComplete := fun index => Or.inr ⟨index, rfl⟩

def structuralSelectFirst : CompleteIndexPartition 2 where
  selectedCount := 1
  selectedIndex := fun _ => ⟨0, by decide⟩
  selectedNodup := fun _ _ _ => Subsingleton.elim _ _
  excludedCount := 1
  countExact := rfl
  excludedIndex := fun _ => ⟨1, by decide⟩
  excludedNodup := fun _ _ _ => Subsingleton.elim _ _
  selectedExcludedDisjoint := by
    intro selected excluded equality
    have values := congrArg Fin.val equality
    simp at values
  partitionComplete := by
    intro index
    fin_cases index
    · exact Or.inl ⟨⟨0, by decide⟩, rfl⟩
    · exact Or.inr ⟨⟨0, by decide⟩, rfl⟩

/-- A Work-84 selection is only a complete partition of the immutable
candidate indices.  It carries no geometric classification; such conclusions
require a separate future wrapper. -/
structure FrozenCandidateSelection
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    (frozen : FrozenCandidateRegistry serializer engine)
    extends CompleteIndexPartition frozen.snapshot.family.schemaCount where
  selectionId : String
  candidateDigest : String
  candidateDigestReplay : candidateDigest = frozen.semanticLocalityDigest
  serialization : String
  serializationReplay : serialization =
    serializeCandidateSubfamily frozen selectedIndex excludedIndex
  selectionDigest : String
  digestReplay : selectionDigest = engine.digest serialization

namespace FrozenCandidateSelection

def selectedSchemaIndex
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
    (selection : FrozenCandidateSelection frozen)
    (selected : Fin selection.selectedCount) :
    Fin frozen.snapshot.family.schemaCount :=
  selection.selectedIndex selected

end FrozenCandidateSelection

example : structuralSelectBoth.selectedCount = 2 := rfl
example : structuralSelectNeither.selectedCount = 0 := rfl
example : structuralSelectFirst.selectedCount = 1 := rfl

/-- The selected horizontal schema type is exactly the selected-row enumeration.
Every grounded horizontal edge retains an actual Work-79 occurrence and
replays its immutable source and target from the frozen Work-84 snapshot. -/
structure FrozenHorizontalFamilyBinding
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
    (selection : FrozenCandidateSelection frozen)
    (horizontal : HorizontalMoveFamily
      (framedSemantic (Frame := Frame) evaluatePatch)) where
  schemaEquiv : horizontal.Schema ≃ Fin selection.selectedCount
  schemaDigestReplay : ∀ schema,
    horizontal.schemaDigest schema =
      engine.digest (frozen.selectedSchemaSerialization
        (selection.selectedIndex (schemaEquiv schema)))
  occurrence : horizontal.Edge →
    PresentationGroundOccurrence frozen.snapshot
  occurrenceSchemaReplay : ∀ edge,
    (occurrence edge).work79Occurrence.schemaIndex =
      selection.selectedIndex (schemaEquiv (horizontal.schemaOf edge))
  sourceReplay : ∀ edge,
    horizontal.source edge = (occurrence edge).source
  targetReplay : ∀ edge,
    horizontal.target edge = (occurrence edge).target

/-- The only horizontal-family package accepted by raw paths. -/
structure BoundFrozenHorizontalFamily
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
    (selection : FrozenCandidateSelection frozen) where
  family : HorizontalMoveFamily
    (framedSemantic (Frame := Frame) evaluatePatch)
  binding : FrozenHorizontalFamilyBinding selection family

namespace BoundFrozenHorizontalFamily

theorem edge_uses_frozen_selected_schema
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
    {selection : FrozenCandidateSelection frozen}
    (horizontal : BoundFrozenHorizontalFamily selection)
    (edge : horizontal.family.Edge) :
    (horizontal.binding.occurrence edge).work79Occurrence.schemaIndex =
      selection.selectedIndex
        (horizontal.binding.schemaEquiv (horizontal.family.schemaOf edge)) :=
  horizontal.binding.occurrenceSchemaReplay edge

end BoundFrozenHorizontalFamily

/-! ## Bound raw paths and declared higher generators -/

/-- Free paths can only be formed after both frozen bindings are supplied.
The vertical constructor uses the mandatory carrier-to-macro-syntax endpoint
realization stored in the bound Work-82 package. -/
inductive RawGeometricPath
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
    (selection : FrozenCandidateSelection frozen)
    (vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch))
    (horizontal : BoundFrozenHorizontalFamily selection)
    (eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)) :
    GeometricSyntax Frame CellKind IncidenceKind PortKind →
      GeometricSyntax Frame CellKind IncidenceKind PortKind →
        Type (max (u + 1) (v + 1) (w + 1) (x + 1)) where
  | identity (object) :
      RawGeometricPath selection vertical horizontal eGeom object object
  | structuralForward (edge : eGeom.Equation) :
      RawGeometricPath selection vertical horizontal eGeom
        (eGeom.equation edge).source (eGeom.equation edge).target
  | structuralBackward (edge : eGeom.Equation) :
      RawGeometricPath selection vertical horizontal eGeom
        (eGeom.equation edge).target (eGeom.equation edge).source
  | verticalMove (edge : vertical.family.Edge) :
      RawGeometricPath selection vertical horizontal eGeom
        (vertical.family.source edge) (vertical.family.target edge)
  | horizontalMove (edge : horizontal.family.Edge) :
      RawGeometricPath selection vertical horizontal eGeom
        (horizontal.family.source edge) (horizontal.family.target edge)
  | comp {first middle last}
      (left : RawGeometricPath selection vertical horizontal eGeom first middle)
      (right : RawGeometricPath selection vertical horizontal eGeom middle last) :
      RawGeometricPath selection vertical horizontal eGeom first last

namespace RawGeometricPath

theorem semantic_eq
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
    {selection : FrozenCandidateSelection frozen}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    {horizontal : BoundFrozenHorizontalFamily selection}
    {eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)}
    {left right : GeometricSyntax Frame CellKind IncidenceKind PortKind}
    (path : RawGeometricPath selection vertical horizontal eGeom left right) :
    framedSemantic evaluatePatch left = framedSemantic evaluatePatch right := by
  induction path with
  | identity => rfl
  | structuralForward edge => exact (eGeom.equation edge).endpoint_exact
  | structuralBackward edge => exact (eGeom.equation edge).endpoint_exact.symm
  | verticalMove edge =>
      rw [vertical.endpointRealization.sourceReplay edge,
        vertical.endpointRealization.targetReplay edge,
        vertical.carrierRealization.semanticReplay,
        vertical.carrierRealization.semanticReplay]
      exact EnvLean.BoundaryFibration.Carrier.semanticPhi_eq _ _
  | horizontalMove edge =>
      rw [horizontal.binding.sourceReplay edge,
        horizontal.binding.targetReplay edge]
      exact (horizontal.binding.occurrence edge).semantic_exact
  | comp _ _ leftEquality rightEquality => exact leftEquality.trans rightEquality

end RawGeometricPath

structure RawTwoCellBoundary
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
    {selection : FrozenCandidateSelection frozen}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    {horizontal : BoundFrozenHorizontalFamily selection}
    {eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)} where
  source : GeometricSyntax Frame CellKind IncidenceKind PortKind
  target : GeometricSyntax Frame CellKind IncidenceKind PortKind
  leftBoundary : RawGeometricPath selection vertical horizontal eGeom source target
  rightBoundary : RawGeometricPath selection vertical horizontal eGeom source target

structure RawThreeCellBoundary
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
    {selection : FrozenCandidateSelection frozen}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    {horizontal : BoundFrozenHorizontalFamily selection}
    {eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)}
    {TwoCell : Type (max u v w x)}
    (boundary : TwoCell → RawTwoCellBoundary
      (selection := selection) (vertical := vertical)
      (horizontal := horizontal) (eGeom := eGeom)) where
  lower : TwoCell
  upper : TwoCell
  sourceReplay : (boundary lower).source = (boundary upper).source
  targetReplay : (boundary lower).target = (boundary upper).target
  leftBoundaryReplay : HEq (boundary lower).leftBoundary
    (boundary upper).leftBoundary
  rightBoundaryReplay : HEq (boundary lower).rightBoundary
    (boundary upper).rightBoundary

/-- Parallel paths alone do not manufacture a higher cell. -/
structure DeclaredHigherGenerators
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
    (selection : FrozenCandidateSelection frozen)
    (vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch))
    (horizontal : BoundFrozenHorizontalFamily selection)
    (eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)) where
  TwoCell : Type (max u v w x)
  boundary2 : TwoCell → RawTwoCellBoundary
    (selection := selection) (vertical := vertical)
    (horizontal := horizontal) (eGeom := eGeom)
  ThreeCell : Type (max u v w x)
  boundary3 : ThreeCell → RawThreeCellBoundary
    (selection := selection) (vertical := vertical)
    (horizontal := horizontal) (eGeom := eGeom) boundary2

/-! ## Actual `G(M_v,M_h,E_geom)` payload and finite-indexing boundary -/

structure FiniteEnumeration (alpha : Type u) where
  count : Nat
  element : Fin count → alpha
  nodup : Function.Injective element
  complete : ∀ value, ∃ index, element index = value

namespace VerticalSchemaManifest

/-- The vertical enumeration is computed from the bound manifest; it is not
an independently supplied finite list. -/
def finiteEnumeration
    {Syntax : Type u} {semantic : Syntax → SemanticPolynomial}
    {vertical : VerticalMoveFamily semantic} {engine : DigestEngine}
    (manifest : VerticalSchemaManifest vertical engine) :
    FiniteEnumeration vertical.Schema where
  count := manifest.orderedSchemas.length
  element := manifest.orderedSchemas.get
  nodup := manifest.nodup.injective_get
  complete := fun schema => List.mem_iff_get.mp (manifest.complete schema)

end VerticalSchemaManifest

namespace BoundFrozenHorizontalFamily

def candidateIndex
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
    {selection : FrozenCandidateSelection frozen}
    (horizontal : BoundFrozenHorizontalFamily selection)
    (schema : horizontal.family.Schema) :
    Fin frozen.snapshot.family.schemaCount :=
  selection.selectedIndex (horizontal.binding.schemaEquiv schema)

def schemaSource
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
    {selection : FrozenCandidateSelection frozen}
    (horizontal : BoundFrozenHorizontalFamily selection)
    (schema : horizontal.family.Schema) :
    GeometricSyntax Frame CellKind IncidenceKind PortKind where
  contextFrames := []
  focus := (frozen.snapshot.family.schema
    (horizontal.candidateIndex schema)).leftPatch

def schemaTarget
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
    {selection : FrozenCandidateSelection frozen}
    (horizontal : BoundFrozenHorizontalFamily selection)
    (schema : horizontal.family.Schema) :
    GeometricSyntax Frame CellKind IncidenceKind PortKind where
  contextFrames := []
  focus := (frozen.snapshot.family.schema
    (horizontal.candidateIndex schema)).rightPatch

end BoundFrozenHorizontalFamily

inductive IndexingAspect where
  | objectGenerators
  | atomicLabelSyntax
  | contextSyntax
  | substitutionSyntax
  | verticalSchemas
  | horizontalSchemas
  | structuralEquations
  | whiskeringSyntax
  | twoCells
  | threeCells
deriving DecidableEq, Repr

structure FiniteIndexingObligation where
  firstMissing : IndexingAspect
  obligationId : String
  detail : String
deriving DecidableEq, Repr

structure RawWhiskerAction (Syntax : Type u)
    (semantic : Syntax → SemanticPolynomial) where
  Whisker : Type u
  act : Whisker → Syntax → Syntax
  semanticNatural : ∀ whisker object,
    semantic (act whisker object) = semantic object

/-- Fixed combined schema language.  Vertical requirements are present even
when the selected horizontal schema type is empty. -/
inductive BoundMoveSchema (VerticalSchema : Type u)
    (HorizontalSchema : Type v) where
  | vertical (schema : VerticalSchema)
  | horizontal (schema : HorizontalSchema)

inductive SchemaEndpoint where
  | source
  | target
deriving DecidableEq, Repr

abbrev BoundObjectRequirement (VerticalSchema : Type u)
    (HorizontalSchema : Type v) :=
  BoundMoveSchema VerticalSchema HorizontalSchema × SchemaEndpoint

structure IndexedListRequirement
    (Schema : Type u) {Value : Type v} (values : Schema → List Value) where
  schema : Schema
  index : Fin (values schema).length

def IndexedListRequirement.value
    {Schema : Type u} {Value : Type v} {values : Schema → List Value}
    (requirement : IndexedListRequirement Schema values) : Value :=
  (values requirement.schema).get requirement.index

inductive BoundedContextSlot where
  | inspectedLeft
  | inspectedRight
  | alteredIncidences
deriving DecidableEq, Repr

structure BoundedContextConstructor where
  slot : BoundedContextSlot
  bound : Nat
deriving DecidableEq, Repr

namespace BoundMoveSchema

def objectValue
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
    {selection : FrozenCandidateSelection frozen}
    (vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch))
    (horizontal : BoundFrozenHorizontalFamily selection)
    (requirement : BoundObjectRequirement vertical.family.Schema
      horizontal.family.Schema) :
    GeometricSyntax Frame CellKind IncidenceKind PortKind :=
  match requirement with
  | ⟨.vertical schema, .source⟩ => vertical.family.schemaSource schema
  | ⟨.vertical schema, .target⟩ => vertical.family.schemaTarget schema
  | ⟨.horizontal schema, .source⟩ => horizontal.schemaSource schema
  | ⟨.horizontal schema, .target⟩ => horizontal.schemaTarget schema

def literalLabels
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
    {selection : FrozenCandidateSelection frozen}
    (vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch))
    (horizontal : BoundFrozenHorizontalFamily selection) :
    BoundMoveSchema vertical.family.Schema horizontal.family.Schema →
      List SemanticAtomicLabel
  | .vertical schema =>
      patchAtomicLabels (vertical.family.schemaSource schema).focus ++
        patchAtomicLabels (vertical.family.schemaTarget schema).focus
  | .horizontal schema =>
      patchAtomicLabels (horizontal.schemaSource schema).focus ++
        patchAtomicLabels (horizontal.schemaTarget schema).focus

def substitutionRows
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
    {selection : FrozenCandidateSelection frozen}
    (vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch))
    (horizontal : BoundFrozenHorizontalFamily selection) :
    BoundMoveSchema vertical.family.Schema horizontal.family.Schema →
      List (AtomSubstitution SemanticVariable)
  | .vertical schema => vertical.family.schemaSubstitutions schema
  | .horizontal schema =>
      List.ofFn (frozen.snapshot.schemaData
        (horizontal.candidateIndex schema)).substitutions.substitution

def contextWindow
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
    {selection : FrozenCandidateSelection frozen}
    (vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch))
    (horizontal : BoundFrozenHorizontalFamily selection) :
    BoundMoveSchema vertical.family.Schema horizontal.family.Schema →
      ContextWindow
  | .vertical schema => vertical.family.schemaContextWindow schema
  | .horizontal schema => (frozen.snapshot.schemaData
      (horizontal.candidateIndex schema)).contextWindow

def contextConstructors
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
    {selection : FrozenCandidateSelection frozen}
    (vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch))
    (horizontal : BoundFrozenHorizontalFamily selection)
    (schema : BoundMoveSchema vertical.family.Schema horizontal.family.Schema) :
    List BoundedContextConstructor :=
  let window := contextWindow vertical horizontal schema
  [⟨.inspectedLeft, window.inspectedLeft⟩,
    ⟨.inspectedRight, window.inspectedRight⟩,
    ⟨.alteredIncidences, window.alteredIncidences⟩]

end BoundMoveSchema

def firstWork82BoundSchema
    {Syntax : Type u} {semantic : Syntax → SemanticPolynomial}
    (vertical : BoundWork82VerticalFamily semantic)
    (HorizontalSchema : Type v) :
    BoundMoveSchema vertical.family.Schema HorizontalSchema :=
  .vertical (vertical.manifestBinding.schemaEquiv.symm .oneFour)

def firstWork82SourceRequirement
    {Syntax : Type u} {semantic : Syntax → SemanticPolynomial}
    (vertical : BoundWork82VerticalFamily semantic)
    (HorizontalSchema : Type v) :
    BoundObjectRequirement vertical.family.Schema HorizontalSchema :=
  ⟨firstWork82BoundSchema vertical HorizontalSchema, .source⟩

/-- Explicit empty-`M_h` attack: Work 82's four-schema manifest alone makes
the fixed object-requirement language nonempty, so an all-`Empty` declared
syntax cannot pass the preimage boundary. -/
theorem fourMv_emptyMh_rejects_empty_object_language
    {Syntax : Type u} {semantic : Syntax → SemanticPolynomial}
    (vertical : BoundWork82VerticalFamily semantic) :
    ¬ Nonempty (Empty ≃ BoundObjectRequirement
      vertical.family.Schema Empty) := by
  rintro ⟨equivalence⟩
  exact Empty.elim
    (equivalence.symm (firstWork82SourceRequirement vertical Empty))

/-- These are generator languages, not all generated ground terms.  Their
support is not caller-defined: each generator type is equivalent to a fixed
requirement type computed from `M_v ⊔ M_h`, and each interpretation replays. -/
structure DeclaredComputadSyntax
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
    (selection : FrozenCandidateSelection frozen)
    (vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch))
    (horizontal : BoundFrozenHorizontalFamily selection)
    (whiskering : RawWhiskerAction
      (GeometricSyntax Frame CellKind IncidenceKind PortKind)
      (framedSemantic (Frame := Frame) evaluatePatch)) where
  ObjectGenerator : Type (max u v w x)
  objectValue : ObjectGenerator →
    GeometricSyntax Frame CellKind IncidenceKind PortKind
  objectRequirements : ObjectGenerator ≃
    BoundObjectRequirement vertical.family.Schema horizontal.family.Schema
  objectReplay : ∀ generator, objectValue generator =
    BoundMoveSchema.objectValue vertical horizontal
      (objectRequirements generator)
  AtomicLabelGenerator : Type (max u v w x)
  labelValue : AtomicLabelGenerator → SemanticAtomicLabel
  labelRequirements : AtomicLabelGenerator ≃
    IndexedListRequirement
      (BoundMoveSchema vertical.family.Schema horizontal.family.Schema)
      (BoundMoveSchema.literalLabels vertical horizontal)
  labelReplay : ∀ generator, labelValue generator =
    (labelRequirements generator).value
  SubstitutionGenerator : Type (max u v w x)
  substitutionValue : SubstitutionGenerator →
    AtomSubstitution SemanticVariable
  substitutionRequirements : SubstitutionGenerator ≃
    IndexedListRequirement
      (BoundMoveSchema vertical.family.Schema horizontal.family.Schema)
      (BoundMoveSchema.substitutionRows vertical horizontal)
  substitutionReplay : ∀ generator, substitutionValue generator =
    (substitutionRequirements generator).value
  ContextGenerator : Type (max u v w x)
  contextValue : ContextGenerator → BoundedContextConstructor
  contextRequirements : ContextGenerator ≃
    IndexedListRequirement
      (BoundMoveSchema vertical.family.Schema horizontal.family.Schema)
      (BoundMoveSchema.contextConstructors vertical horizontal)
  contextReplay : ∀ generator, contextValue generator =
    (contextRequirements generator).value
  WhiskerGenerator : Type (max u v w x)
  whiskerValue : WhiskerGenerator → whiskering.Whisker
  whiskerRequirements : WhiskerGenerator ≃
    (BoundMoveSchema vertical.family.Schema horizontal.family.Schema ×
      whiskering.Whisker)
  whiskerReplay : ∀ generator,
    whiskerValue generator = (whiskerRequirements generator).2

namespace DeclaredComputadSyntax

/-- In fact the Work-82 half alone forces a declared object generator for
every horizontal selection.  Thus the explicit empty-`M_h` attack above is
not an artefact of choosing a particular horizontal-family representation. -/
theorem work82_forces_object_generator_nonempty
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
    {selection : FrozenCandidateSelection frozen}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    {horizontal : BoundFrozenHorizontalFamily selection}
    {whiskering : RawWhiskerAction
      (GeometricSyntax Frame CellKind IncidenceKind PortKind)
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (declared : DeclaredComputadSyntax selection vertical horizontal whiskering) :
    Nonempty declared.ObjectGenerator :=
  ⟨declared.objectRequirements.symm
    (firstWork82SourceRequirement vertical horizontal.family.Schema)⟩

/-- The inverse of each fixed equivalence is the complete preimage extractor;
the interpretation equations above are its sound replay. -/
theorem fixed_preimages_replay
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
    {selection : FrozenCandidateSelection frozen}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    {horizontal : BoundFrozenHorizontalFamily selection}
    {whiskering : RawWhiskerAction
      (GeometricSyntax Frame CellKind IncidenceKind PortKind)
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (declared : DeclaredComputadSyntax selection vertical horizontal whiskering) :
    (∀ requirement, declared.objectRequirements
        (declared.objectRequirements.symm requirement) = requirement) ∧
      (∀ requirement, declared.labelRequirements
        (declared.labelRequirements.symm requirement) = requirement) ∧
      (∀ requirement, declared.substitutionRequirements
        (declared.substitutionRequirements.symm requirement) = requirement) ∧
      (∀ requirement, declared.contextRequirements
        (declared.contextRequirements.symm requirement) = requirement) ∧
      (∀ requirement, declared.whiskerRequirements
        (declared.whiskerRequirements.symm requirement) = requirement) := by
  exact ⟨declared.objectRequirements.apply_symm_apply,
    declared.labelRequirements.apply_symm_apply,
    declared.substitutionRequirements.apply_symm_apply,
    declared.contextRequirements.apply_symm_apply,
    declared.whiskerRequirements.apply_symm_apply⟩

end DeclaredComputadSyntax

/-- The payload is parameterized by the selected horizontal family.  Its
vertical schema manifest is frozen independently of optional ground tests,
and its syntax fields are declared generators rather than all ground terms. -/
structure RawGeometricComputadPayload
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
    (selection : FrozenCandidateSelection frozen)
    (vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch))
    (horizontal : BoundFrozenHorizontalFamily selection)
    (eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)) where
  whiskering : RawWhiskerAction
    (GeometricSyntax Frame CellKind IncidenceKind PortKind)
    (framedSemantic (Frame := Frame) evaluatePatch)
  generatorSyntax : DeclaredComputadSyntax selection vertical horizontal whiskering
  higher : DeclaredHigherGenerators selection vertical horizontal eGeom

def G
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
    {selection : FrozenCandidateSelection frozen}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    {horizontal : BoundFrozenHorizontalFamily selection}
    {eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (whiskering : RawWhiskerAction
      (GeometricSyntax Frame CellKind IncidenceKind PortKind)
      (framedSemantic (Frame := Frame) evaluatePatch))
    (generators : DeclaredComputadSyntax selection vertical horizontal whiskering)
    (higher : DeclaredHigherGenerators selection vertical horizontal eGeom) :
    RawGeometricComputadPayload selection vertical horizontal eGeom where
  whiskering := whiskering
  generatorSyntax := generators
  higher := higher

/-- Every enumeration targets a declared generator type in this payload.
Neither vertical/horizontal `Edge` nor arbitrary ground object/context
histories occur here. -/
structure FiniteComputadIndexing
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
    {selection : FrozenCandidateSelection frozen}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    {horizontal : BoundFrozenHorizontalFamily selection}
    {eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (payload : RawGeometricComputadPayload selection vertical horizontal eGeom) where
  verticalSchemas : FiniteEnumeration vertical.family.Schema
  verticalSchemasReplay : verticalSchemas =
    vertical.manifest.finiteEnumeration
  objectGenerators : FiniteEnumeration payload.generatorSyntax.ObjectGenerator
  labels : FiniteEnumeration payload.generatorSyntax.AtomicLabelGenerator
  contexts : FiniteEnumeration payload.generatorSyntax.ContextGenerator
  substitutions : FiniteEnumeration payload.generatorSyntax.SubstitutionGenerator
  horizontalSchemas : FiniteEnumeration horizontal.family.Schema
  structuralEquations : FiniteEnumeration eGeom.Equation
  whiskerConstructors : FiniteEnumeration payload.whiskering.Whisker
  whiskerGenerators : FiniteEnumeration payload.generatorSyntax.WhiskerGenerator
  twoCells : FiniteEnumeration payload.higher.TwoCell
  threeCells : FiniteEnumeration payload.higher.ThreeCell

inductive FiniteIndexingDecision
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
    {selection : FrozenCandidateSelection frozen}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    {horizontal : BoundFrozenHorizontalFamily selection}
    {eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (payload : RawGeometricComputadPayload selection vertical horizontal eGeom) where
  | success (indexing : FiniteComputadIndexing payload)
  | obligation (debt : FiniteIndexingObligation)

structure FiniteRawGeometricComputad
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
    {selection : FrozenCandidateSelection frozen}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    {horizontal : BoundFrozenHorizontalFamily selection}
    {eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (payload : RawGeometricComputadPayload selection vertical horizontal eGeom) where
  indexing : FiniteComputadIndexing payload
  grading : GeometricDimension → Nat
  gradingFrozen : grading = GeometricDimension.degree

inductive ComputadBuildResult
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
    {selection : FrozenCandidateSelection frozen}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    {horizontal : BoundFrozenHorizontalFamily selection}
    {eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (payload : RawGeometricComputadPayload selection vertical horizontal eGeom) where
  | finite (computad : FiniteRawGeometricComputad payload)
  | obligation (debt : FiniteIndexingObligation)

def buildRawGeometricComputad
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
    {selection : FrozenCandidateSelection frozen}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    {horizontal : BoundFrozenHorizontalFamily selection}
    {eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (payload : RawGeometricComputadPayload selection vertical horizontal eGeom)
    (decision : FiniteIndexingDecision payload) : ComputadBuildResult payload :=
  match decision with
  | .success indexing => .finite {
      indexing := indexing
      grading := GeometricDimension.degree
      gradingFrozen := rfl }
  | .obligation debt => .obligation debt

@[simp] theorem build_obligation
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
    {selection : FrozenCandidateSelection frozen}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    {horizontal : BoundFrozenHorizontalFamily selection}
    {eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (payload : RawGeometricComputadPayload selection vertical horizontal eGeom)
    (debt : FiniteIndexingObligation) :
    buildRawGeometricComputad payload
      (FiniteIndexingDecision.obligation debt) =
      ComputadBuildResult.obligation debt := by
  rfl

@[simp] theorem build_success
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
    {selection : FrozenCandidateSelection frozen}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    {horizontal : BoundFrozenHorizontalFamily selection}
    {eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (payload : RawGeometricComputadPayload selection vertical horizontal eGeom)
    (indexing : FiniteComputadIndexing payload) :
    ∃ computad : FiniteRawGeometricComputad payload,
      buildRawGeometricComputad payload
        (FiniteIndexingDecision.success indexing) =
        ComputadBuildResult.finite computad := by
  let computad : FiniteRawGeometricComputad payload := {
    indexing := indexing
    grading := GeometricDimension.degree
    gradingFrozen := rfl }
  exact ⟨computad, by rfl⟩

/-- The outer build result makes vertical realization a prior typed gate.
There is deliberately no payload, `G`, or finite-computad field in the
`missingVertical` constructor: until literal Work-82 carrier endpoints have
been realized, the build can only return that exact obligation. -/
inductive VerticallyGatedComputadBuildResult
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
    {selection : FrozenCandidateSelection frozen}
    (horizontal : BoundFrozenHorizontalFamily selection)
    (eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)) where
  | finite
      (vertical : BoundWork82VerticalFamily
        (framedSemantic (Frame := Frame) evaluatePatch))
      (payload : RawGeometricComputadPayload selection vertical horizontal eGeom)
      (computad : FiniteRawGeometricComputad payload)
  | indexingObligation
      (vertical : BoundWork82VerticalFamily
        (framedSemantic (Frame := Frame) evaluatePatch))
      (payload : RawGeometricComputadPayload selection vertical horizontal eGeom)
      (debt : FiniteIndexingObligation)
  | missingVertical
      (vertical : Work82VerticalFamilyWithoutRealization
        (framedSemantic (Frame := Frame) evaluatePatch))
      (debt : MissingVerticalRealizationObligation)

/-- The second-stage input is indexed by the realization gate.  A ready gate
requires exactly a payload and its finite-indexing decision, whereas a missing
gate requires only `Unit`; in particular, reporting the missing bridge does
not presuppose that the caller can construct any realized payload. -/
def VerticalRealizationBuildInput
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
    {selection : FrozenCandidateSelection frozen}
    (horizontal : BoundFrozenHorizontalFamily selection)
    (eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch))
    (gate : Work82VerticalRealizationGate
      (framedSemantic (Frame := Frame) evaluatePatch)) : Type _ :=
  match gate with
  | .ready vertical =>
      Σ payload : RawGeometricComputadPayload selection vertical horizontal eGeom,
        FiniteIndexingDecision payload
  | .missing _ _ => ULift Unit

/-- Build `G_total` only in the realized branch.  The dependent input cannot
contain a payload at all in the unrealized branch, so that branch must return
the typed vertical-realization debt directly. -/
def buildRawGeometricComputadFromVerticalGate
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
    {selection : FrozenCandidateSelection frozen}
    {horizontal : BoundFrozenHorizontalFamily selection}
    {eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (gate : Work82VerticalRealizationGate
      (framedSemantic (Frame := Frame) evaluatePatch))
    (input : VerticalRealizationBuildInput horizontal eGeom gate) :
    VerticallyGatedComputadBuildResult horizontal eGeom :=
  match gate with
  | .ready vertical =>
      let ⟨payload, decision⟩ := input
      match buildRawGeometricComputad payload decision with
      | .finite computad => .finite vertical payload computad
      | .obligation debt => .indexingObligation vertical payload debt
  | .missing vertical debt => .missingVertical vertical debt

@[simp] theorem build_missing_vertical_realization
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
    {selection : FrozenCandidateSelection frozen}
    {horizontal : BoundFrozenHorizontalFamily selection}
    {eGeom : StructuralEquationTheory
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (vertical : Work82VerticalFamilyWithoutRealization
      (framedSemantic (Frame := Frame) evaluatePatch))
    (debt : MissingVerticalRealizationObligation) :
    buildRawGeometricComputadFromVerticalGate
        (horizontal := horizontal) (eGeom := eGeom)
        (Work82VerticalRealizationGate.missing vertical debt) (ULift.up ()) =
      VerticallyGatedComputadBuildResult.missingVertical
        (horizontal := horizontal) (eGeom := eGeom) vertical debt := by
  rfl

/-! ## Separate signed-occurrence presentation and literal map -/

set_option linter.checkUnivs false in
structure SignedOccurrenceRewritePresentation where
  Object : Type u
  Edge : Type v
  source : Edge → Object
  target : Edge → Object
  objectOccurrences : Object → List RawSignedOccurrence
  edgeOrientation : Edge → Orientation
  edgeSourceOccurrences : Edge → List RawSignedOccurrence
  edgeTargetOccurrences : Edge → List RawSignedOccurrence

/-- Forward and reverse traversal are distinct typed constructors.  Their
orientation is therefore derived data and cannot be supplied independently. -/
inductive GroundMoveTraversal
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    (presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch) where
  | forward (occurrence : PresentationGroundOccurrence presentation)
  | reverse (occurrence : PresentationGroundOccurrence presentation)

namespace GroundMoveTraversal

variable
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}

def occurrence : GroundMoveTraversal presentation →
    PresentationGroundOccurrence presentation
  | .forward value | .reverse value => value

def source : GroundMoveTraversal presentation →
    GeometricSyntax Frame CellKind IncidenceKind PortKind
  | .forward value => value.source
  | .reverse value => value.target

def target : GroundMoveTraversal presentation →
    GeometricSyntax Frame CellKind IncidenceKind PortKind
  | .forward value => value.target
  | .reverse value => value.source

def orientation : GroundMoveTraversal presentation → Orientation
  | .forward _ => .positive
  | .reverse _ => .negative

def sourceOccurrences (traversal : GroundMoveTraversal presentation) :
    List RawSignedOccurrence :=
  literalPatchOccurrences traversal.source.focus

def targetOccurrences (traversal : GroundMoveTraversal presentation) :
    List RawSignedOccurrence :=
  literalPatchOccurrences traversal.target.focus

theorem source_boundary_replay
    (realization : TypedPatchRealization evaluatePatch)
    (traversal : GroundMoveTraversal presentation) :
    occurrenceList (realization.boundaryOf traversal.source.focus) =
      traversal.sourceOccurrences := by
  exact realization.occurrenceReplay traversal.source.focus

theorem target_boundary_replay
    (realization : TypedPatchRealization evaluatePatch)
    (traversal : GroundMoveTraversal presentation) :
    occurrenceList (realization.boundaryOf traversal.target.focus) =
      traversal.targetOccurrences := by
  exact realization.occurrenceReplay traversal.target.focus

theorem source_collects_to_evaluation
    (realization : TypedPatchRealization evaluatePatch)
    (traversal : GroundMoveTraversal presentation) :
    collectRawOccurrences traversal.sourceOccurrences =
      evaluatePatch traversal.source.focus := by
  exact (realization.evaluationReplay traversal.source.focus).symm

theorem target_collects_to_evaluation
    (realization : TypedPatchRealization evaluatePatch)
    (traversal : GroundMoveTraversal presentation) :
    collectRawOccurrences traversal.targetOccurrences =
      evaluatePatch traversal.target.focus := by
  exact (realization.evaluationReplay traversal.target.focus).symm

end GroundMoveTraversal

/-- Every mapped edge is indexed by a typed forward/reverse traversal and
replays both endpoint objects, both central literal occurrence lists, and the
orientation derived from that traversal constructor. -/
structure ExplicitSignedOccurrenceMap
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {presentation : CandidatePresentation Frame CellKind IncidenceKind PortKind
      measurement rules evaluatePatch}
    (signed : SignedOccurrenceRewritePresentation)
    (_realization : TypedPatchRealization evaluatePatch) where
  sourceObject : GroundMoveTraversal presentation → signed.Object
  targetObject : GroundMoveTraversal presentation → signed.Object
  mapEdge : GroundMoveTraversal presentation → signed.Edge
  sourceReplay : ∀ traversal,
    signed.source (mapEdge traversal) = sourceObject traversal
  targetReplay : ∀ traversal,
    signed.target (mapEdge traversal) = targetObject traversal
  sourceObjectReplay : ∀ traversal,
    signed.objectOccurrences (sourceObject traversal) =
      traversal.sourceOccurrences
  targetObjectReplay : ∀ traversal,
    signed.objectOccurrences (targetObject traversal) =
      traversal.targetOccurrences
  orientationReplay : ∀ traversal,
    signed.edgeOrientation (mapEdge traversal) = traversal.orientation
  edgeSourceReplay : ∀ traversal,
    signed.edgeSourceOccurrences (mapEdge traversal) =
      traversal.sourceOccurrences
  edgeTargetReplay : ∀ traversal,
    signed.edgeTargetOccurrences (mapEdge traversal) =
      traversal.targetOccurrences

/-! ## Explicit future predicates, not Work-84 conclusions -/

def GeometricKernelCompleteness
    {Syntax : Type u} (semantic : Syntax → SemanticPolynomial)
    (Connected : Syntax → Syntax → Prop) : Prop :=
  ∀ {left right}, semantic left = semantic right → Connected left right

def FiniteDerivationType (Presentation : Type u)
    (HasFiniteHomotopyBasis : Presentation → Prop)
    (presentation : Presentation) : Prop :=
  HasFiniteHomotopyBasis presentation

structure FutureGlobalWitnesses
    {Syntax : Type u} (semantic : Syntax → SemanticPolynomial)
    (Connected : Syntax → Syntax → Prop)
    (Presentation : Type v) (HasFiniteHomotopyBasis : Presentation → Prop)
    (presentation : Presentation) where
  complete : GeometricKernelCompleteness semantic Connected
  fdt : FiniteDerivationType Presentation HasFiniteHomotopyBasis presentation

end EnvLean.GeometricPresentation

#print axioms EnvLean.GeometricPresentation.SymbolicDefectDerivation.exact
#print axioms EnvLean.GeometricPresentation.LocalityCoordinates.le_trans
#print axioms EnvLean.GeometricPresentation.ExactSemanticSchema.semantic_exact
#print axioms EnvLean.GeometricPresentation.CarrierLiftObligation.target_outerInterface
#print axioms EnvLean.GeometricPresentation.CandidatePresentation.declaration_approved
#print axioms EnvLean.GeometricPresentation.PresentationGroundOccurrence.semantic_exact
#print axioms EnvLean.GeometricPresentation.PresentationGroundOccurrence.source_matcher_replays
#print axioms EnvLean.GeometricPresentation.StructuralIsomorphism.endpoint_exact
#print axioms EnvLean.GeometricPresentation.RawGeometricPath.semantic_eq
#print axioms
  EnvLean.GeometricPresentation.FrozenCandidateRegistry.candidate_eq_snapshot_of_full_serialization
#print axioms EnvLean.GeometricPresentation.build_obligation
#print axioms EnvLean.GeometricPresentation.build_success
#print axioms
  EnvLean.GeometricPresentation.fourMv_emptyMh_rejects_empty_object_language
#print axioms
  EnvLean.GeometricPresentation.DeclaredComputadSyntax.work82_forces_object_generator_nonempty
#print axioms EnvLean.GeometricPresentation.build_missing_vertical_realization
#print axioms EnvLean.GeometricPresentation.TypedPatchRealization.semantic_replay
#print axioms EnvLean.GeometricPresentation.GroundMoveTraversal.source_collects_to_evaluation
