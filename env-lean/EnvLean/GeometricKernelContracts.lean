import Mathlib

set_option linter.style.header false

/-!
# Work 79: geometric-kernel contracts

This file fixes the type boundaries needed by Audit 4 before any geometric
search begins.  In particular:

* semantic evaluation factors through a semantic macro-object, while the
  fine-mesh value is only a separately named diagnostic;
* backend recognition and locally replayed certification are different
  structures, with no coercion between them;
* exact, quotient-sound, and debt-carrying edges are different structures;
* a finite family of bounded local schemata is not confused with its possibly
  unbounded family of ground occurrences; and
* geometric-kernel completeness is an explicit hypothesis, not a consequence
  of semantic soundness.

The source-adapter structure at the end makes imported hypotheses visible.
It does not assert any PL-topology or rewriting theorem.  Work 79 is therefore
a contract layer only: it proves small structural facts and no carrier
recognition, finite-generation, or geometric completeness result.
-/

namespace EnvLean.GeometricKernelContracts

universe u v w x y z

/-! ## Frozen orientation and two-level evaluation -/

/-- Orientation is data; reversing it twice restores the original value. -/
inductive Orientation where
  | positive
  | negative
deriving DecidableEq, Repr

def Orientation.reverse : Orientation → Orientation
  | .positive => .negative
  | .negative => .positive

theorem Orientation.reverse_reverse (orientation : Orientation) :
    orientation.reverse.reverse = orientation := by
  cases orientation <;> rfl

/--
The semantic value of a mesh-level object is evaluated only after projecting
to its semantic macro-object.  `fineMeshDiagnostic` is deliberately a second
map with a potentially different codomain; no equation between the two maps
is included in the contract.
-/
structure TwoLevelEvaluation
    (MeshSyntax : Type u) (MacroSyntax : Type v)
    (SemanticValue : Type w) (MeshValue : Type x) where
  macroProjection : MeshSyntax → MacroSyntax
  semanticEvaluation : MacroSyntax → SemanticValue
  fineMeshDiagnostic : MeshSyntax → MeshValue

namespace TwoLevelEvaluation

variable {MeshSyntax : Type u} {MacroSyntax : Type v}
  {SemanticValue : Type w} {MeshValue : Type x}

/-- The frozen `Phi` used by exact geometric moves. -/
def semanticPhi
    (evaluation : TwoLevelEvaluation MeshSyntax MacroSyntax SemanticValue MeshValue) :
    MeshSyntax → SemanticValue :=
  evaluation.semanticEvaluation ∘ evaluation.macroProjection

/-- The separately named fine-triangulation diagnostic. -/
def meshPhi
    (evaluation : TwoLevelEvaluation MeshSyntax MacroSyntax SemanticValue MeshValue) :
    MeshSyntax → MeshValue :=
  evaluation.fineMeshDiagnostic

theorem semanticPhi_apply
    (evaluation : TwoLevelEvaluation MeshSyntax MacroSyntax SemanticValue MeshValue)
    (mesh : MeshSyntax) :
    evaluation.semanticPhi mesh =
      evaluation.semanticEvaluation (evaluation.macroProjection mesh) := by
  rfl

theorem semanticPhi_eq_of_macroProjection_eq
    (evaluation : TwoLevelEvaluation MeshSyntax MacroSyntax SemanticValue MeshValue)
    {left right : MeshSyntax}
    (projectionEquality :
      evaluation.macroProjection left = evaluation.macroProjection right) :
    evaluation.semanticPhi left = evaluation.semanticPhi right := by
  simp only [semanticPhi_apply, projectionEquality]

end TwoLevelEvaluation

/-! ## Frozen coefficient, atomic-label, and signed-occurrence syntax -/

/-- Audit 4 uses the commutative integer coefficient ring literally. -/
abbrev CoefficientRing := ℤ

/-- The frozen scalar atoms allowed on semantic vertices. -/
inductive AtomicLabel (Variable : Type u) where
  | zero
  | one
  | negOne
  | variable (name : Variable)
deriving DecidableEq, Repr

namespace AtomicLabel

variable {Variable : Type u}

/-- The exact interpretation of one semantic vertex label in `ℤ[X]`. -/
noncomputable def polynomial :
    AtomicLabel Variable → MvPolynomial Variable CoefficientRing
  | .zero => 0
  | .one => 1
  | .negOne => -1
  | .variable name => MvPolynomial.X name

/-- The original semantic contribution of one face: the product of all of its
vertex labels.  Mesh-only labels do not occur in this list. -/
noncomputable def vertexProduct (labels : List (AtomicLabel Variable)) :
    MvPolynomial Variable CoefficientRing :=
  labels.foldr (fun label product => label.polynomial * product) 1

@[simp] theorem vertexProduct_nil :
    vertexProduct ([] : List (AtomicLabel Variable)) = 1 := by
  rfl

@[simp] theorem vertexProduct_cons (label : AtomicLabel Variable)
    (labels : List (AtomicLabel Variable)) :
    vertexProduct (label :: labels) = label.polynomial * vertexProduct labels := by
  rfl

@[simp] theorem vertexProduct_zero_cons (labels : List (AtomicLabel Variable)) :
    vertexProduct (.zero :: labels) = 0 := by
  simp [polynomial]

end AtomicLabel

/-- A raw occurrence retains its sign and monomial separately; cancellation
happens only when a list of occurrences is evaluated in `ℤ[X]`. -/
structure SignedOccurrence (Variable : Type u) where
  orientation : Orientation
  atoms : Multiset Variable
deriving DecidableEq

def Orientation.coefficient : Orientation → CoefficientRing
  | .positive => 1
  | .negative => -1

namespace SignedOccurrence

variable {Variable : Type u}

noncomputable def monomial (occurrence : SignedOccurrence Variable) :
    MvPolynomial Variable CoefficientRing :=
  (occurrence.atoms.map MvPolynomial.X).prod

noncomputable def polynomial (occurrence : SignedOccurrence Variable) :
    MvPolynomial Variable CoefficientRing :=
  MvPolynomial.C occurrence.orientation.coefficient * occurrence.monomial

/-- Collection/cancellation from raw signed occurrences to coefficients. -/
noncomputable def evaluate (occurrences : List (SignedOccurrence Variable)) :
    MvPolynomial Variable CoefficientRing :=
  (occurrences.map polynomial).sum

/-- The canonical connected geometric representative is introduced later;
at the coefficient level its required value is this literal zero. -/
noncomputable def zeroPolynomial : MvPolynomial Variable CoefficientRing := 0

@[simp] theorem evaluate_nil :
    evaluate ([] : List (SignedOccurrence Variable)) = zeroPolynomial := by
  rfl

end SignedOccurrence

/-! ### Canonical theorem-facing specialization -/

/-- The variable with code `n` is the positive-index atom `x_(n+1)`. -/
abbrev SemanticVariable := ℕ

/-- Human-facing indices are positive even though Lean's canonical variable
codes begin at zero. -/
def semanticDisplayIndex (atomCode : SemanticVariable) : ℕ := atomCode + 1

theorem semanticDisplayIndex_positive (atomCode : SemanticVariable) :
    0 < semanticDisplayIndex atomCode := by
  simp [semanticDisplayIndex]

/-- The literal coefficient target of Audit 4: `ℤ[x_1,x_2,...]`. -/
abbrev SemanticPolynomial := MvPolynomial SemanticVariable CoefficientRing

abbrev SemanticAtomicLabel := AtomicLabel SemanticVariable
abbrev SemanticSignedOccurrence := SignedOccurrence SemanticVariable

/-- The positive-index atom `x_(n+1)` at the semantic label level. -/
def semanticAtom (atomCode : SemanticVariable) : SemanticAtomicLabel :=
  .variable atomCode

noncomputable def semanticLabelPolynomial
    (label : SemanticAtomicLabel) : SemanticPolynomial :=
  label.polynomial

noncomputable def semanticVertexProduct
    (labels : List SemanticAtomicLabel) : SemanticPolynomial :=
  AtomicLabel.vertexProduct labels

noncomputable def semanticOccurrencePolynomial
    (occurrence : SemanticSignedOccurrence) : SemanticPolynomial :=
  occurrence.polynomial

noncomputable def collectSemanticOccurrences
    (occurrences : List SemanticSignedOccurrence) : SemanticPolynomial :=
  SignedOccurrence.evaluate occurrences

/-- Canonical coefficient-level zero.  Work 80 supplies its connected
macroball representative; the empty carrier is not introduced here. -/
noncomputable def canonicalZeroPolynomial : SemanticPolynomial := 0

@[simp] theorem semanticAtom_polynomial (atomCode : SemanticVariable) :
    semanticLabelPolynomial (semanticAtom atomCode) = MvPolynomial.X atomCode := by
  rfl

@[simp] theorem collectSemanticOccurrences_nil :
    collectSemanticOccurrences [] = canonicalZeroPolynomial := by
  rfl

/-- The two-level evaluator used by geometric-kernel statements is explicitly
specialized to the canonical integer polynomial target. -/
abbrev SemanticEvaluationContract
    (MeshSyntax : Type u) (MacroSyntax : Type v) (MeshValue : Type w) :=
  TwoLevelEvaluation MeshSyntax MacroSyntax SemanticPolynomial MeshValue

/-! ## Backend recognition versus replayed certification -/

/-- An explicitly named, pinned recognition backend and its Boolean checker. -/
structure RecognitionBackend (Carrier : Type u) (Token : Type v) where
  backendName : String
  backendVersion : String
  accepts : Carrier → Token → Bool

/-- A carrier accepted by a pinned backend.  This remains an opaque recognition
result even though the Boolean equality itself is checked by Lean. -/
structure RecognizedBall {Carrier : Type u} {Token : Type v}
    (backend : RecognitionBackend Carrier Token) where
  carrier : Carrier
  token : Token
  accepted : backend.accepts carrier token = true

/-- A local replay procedure for positive carrier certificates.  Its soundness
field connects successful computation to the actual carrier predicate. -/
structure CertificateVerifier (Carrier : Type u) (Certificate : Type v)
    (IsBall : Carrier → Prop) where
  verifierName : String
  replay : Carrier → Certificate → Bool
  replaySound : ∀ (carrier : Carrier) (certificate : Certificate),
    replay carrier certificate = true → IsBall carrier

/-- A carrier with a locally replayable positive certificate.  There is no
`Coe` instance from this structure to `RecognizedBall` (or conversely). -/
structure CertifiedBall {Carrier : Type u} {Certificate : Type v}
    {IsBall : Carrier → Prop}
    (verifier : CertificateVerifier Carrier Certificate IsBall) where
  carrier : Carrier
  certificate : Certificate
  replayed : verifier.replay carrier certificate = true

namespace CertifiedBall

variable {Carrier : Type u} {Certificate : Type v} {IsBall : Carrier → Prop}
  {verifier : CertificateVerifier Carrier Certificate IsBall}

/-- Certification exposes a proof of the carrier predicate, not merely a
successful Boolean run. -/
theorem isBall (certified : CertifiedBall verifier) : IsBall certified.carrier := by
  exact verifier.replaySound certified.carrier certified.certificate certified.replayed

end CertifiedBall

/-- Converting a local certificate into backend recognition requires an
explicit bridge that constructs the backend token and proves acceptance. -/
structure CertificateRecognitionBridge
    {Carrier : Type u} {Token : Type v} {Certificate : Type w}
    {IsBall : Carrier → Prop}
    (backend : RecognitionBackend Carrier Token)
    (verifier : CertificateVerifier Carrier Certificate IsBall) where
  tokenOf : Certificate → Token
  acceptedOfReplayed : ∀ (carrier : Carrier) (certificate : Certificate),
    verifier.replay carrier certificate = true →
      backend.accepts carrier (tokenOf certificate) = true

namespace CertificateRecognitionBridge

variable {Carrier : Type u} {Token : Type v} {Certificate : Type w}
  {IsBall : Carrier → Prop}
  {backend : RecognitionBackend Carrier Token}
  {verifier : CertificateVerifier Carrier Certificate IsBall}

/-- The only supplied certificate-to-recognition map: it needs a named bridge
and is intentionally not registered as a coercion. -/
def recognizeCertified
    (bridge : CertificateRecognitionBridge backend verifier)
    (certified : CertifiedBall verifier) : RecognizedBall backend where
  carrier := certified.carrier
  token := bridge.tokenOf certified.certificate
  accepted := bridge.acceptedOfReplayed certified.carrier
    certified.certificate certified.replayed

theorem recognizeCertified_carrier
    (bridge : CertificateRecognitionBridge backend verifier)
    (certified : CertifiedBall verifier) :
    (bridge.recognizeCertified certified).carrier = certified.carrier := by
  rfl

end CertificateRecognitionBridge

/-! ## Finite local schemata and ground occurrences -/

/--
An effective finite substitution table for variable atoms.  Its recursive
interpreter receives no syntax, semantic evaluator, or requested target.
-/
structure AtomSubstitution (Variable : Type u) where
  entries : List (Variable × Variable)

namespace AtomSubstitution

variable {Variable : Type u} [DecidableEq Variable]

def applyEntries : List (Variable × Variable) → Variable → Variable
  | [], atom => atom
  | (source, target) :: rest, atom =>
      if atom = source then target else applyEntries rest atom

def apply (substitution : AtomSubstitution Variable) (atom : Variable) : Variable :=
  applyEntries substitution.entries atom

def applyLabel (substitution : AtomSubstitution Variable) :
    AtomicLabel Variable → AtomicLabel Variable
  | .zero => .zero
  | .one => .one
  | .negOne => .negOne
  | .variable name => .variable (substitution.apply name)

end AtomSubstitution

/-- One explicitly listed changed cell and its finite semantic-label list. -/
structure LocalCell (Variable : Type u) (CellKind : Type v) where
  kind : CellKind
  labels : List (AtomicLabel Variable)
deriving DecidableEq, Repr

namespace LocalCell

variable {Variable : Type u} {CellKind : Type v} [DecidableEq Variable]

def substitute (substitution : AtomSubstitution Variable)
    (cell : LocalCell Variable CellKind) : LocalCell Variable CellKind where
  kind := cell.kind
  labels := cell.labels.map substitution.applyLabel

@[simp] theorem substitute_kind (substitution : AtomSubstitution Variable)
    (cell : LocalCell Variable CellKind) :
    (cell.substitute substitution).kind = cell.kind := by
  rfl

@[simp] theorem substitute_labels_length (substitution : AtomSubstitution Variable)
    (cell : LocalCell Variable CellKind) :
    (cell.substitute substitution).labels.length = cell.labels.length := by
  simp [substitute]

end LocalCell

/-- One raw changed-incidence record.  Index validity and nondegeneracy are
checked by `LocalPatch.WellFormed`; this record alone is not a subcomplex. -/
structure LocalIncidence (IncidenceKind : Type u) where
  lowerCell : ℕ
  upperCell : ℕ
  kind : IncidenceKind
  orientation : Orientation
deriving DecidableEq, Repr

/-- One raw outer-interface record.  Attachment to a listed changed cell is
checked by `LocalPatch.WellFormed`. -/
structure LocalInterfacePort (PortKind : Type u) where
  cell : ℕ
  kind : PortKind
  orientation : Orientation
deriving DecidableEq, Repr

/-- A local patch is finite by construction: every changed cell, changed
incidence, and outer-interface port is one entry in a literal finite list.
There is no caller-supplied size or incidence count. -/
structure LocalPatch
    (Variable : Type u) (CellKind : Type v)
    (IncidenceKind : Type w) (PortKind : Type x) where
  changedCells : List (LocalCell Variable CellKind)
  changedIncidences : List (LocalIncidence IncidenceKind)
  outerInterface : List (LocalInterfacePort PortKind)
deriving DecidableEq, Repr

namespace LocalPatch

variable {Variable : Type u} {CellKind : Type v}
  {Incidence : Type w} {InterfacePort : Type x} [DecidableEq Variable]

/-- Combinatorial well-formedness for a finite local patch.  Every incidence
and interface port references a listed changed cell, incidences are
nondegenerate and do not repeat an ordered endpoint pair, and an interface
cell is listed at most once.  Dimension compatibility remains part of the
chosen incidence kind rather than being invented by this generic contract. -/
def WellFormed
    (patch : LocalPatch Variable CellKind Incidence InterfacePort) : Prop :=
  (∀ incidence ∈ patch.changedIncidences,
      incidence.lowerCell < patch.changedCells.length ∧
      incidence.upperCell < patch.changedCells.length ∧
      incidence.lowerCell ≠ incidence.upperCell) ∧
  (patch.changedIncidences.map fun incidence =>
      (incidence.lowerCell, incidence.upperCell)).Nodup ∧
  (∀ port ∈ patch.outerInterface,
      port.cell < patch.changedCells.length) ∧
  (patch.outerInterface.map fun port => port.cell).Nodup

/-- The number of changed cells is derived from the representation. -/
def changedCellCount
    (patch : LocalPatch Variable CellKind Incidence InterfacePort) : ℕ :=
  patch.changedCells.length

/-- The number of changed incidence records is derived from the representation. -/
def changedIncidenceCount
    (patch : LocalPatch Variable CellKind Incidence InterfacePort) : ℕ :=
  patch.changedIncidences.length

/-- Uniform locality counts every changed cell and every changed incidence. -/
def localitySize
    (patch : LocalPatch Variable CellKind Incidence InterfacePort) : ℕ :=
  patch.changedCellCount + patch.changedIncidenceCount

/-- Interface size is the length of the explicit port list. -/
def interfaceSize
    (patch : LocalPatch Variable CellKind Incidence InterfacePort) : ℕ :=
  patch.outerInterface.length

def substitute (substitution : AtomSubstitution Variable)
    (patch : LocalPatch Variable CellKind Incidence InterfacePort) :
    LocalPatch Variable CellKind Incidence InterfacePort where
  changedCells := patch.changedCells.map (LocalCell.substitute substitution)
  changedIncidences := patch.changedIncidences
  outerInterface := patch.outerInterface

/-- Atom substitution changes labels only, so it preserves the certified
finite-incidence and interface attachment conditions. -/
theorem substitute_wellFormed
    (substitution : AtomSubstitution Variable)
    (patch : LocalPatch Variable CellKind Incidence InterfacePort)
    (wellFormed : patch.WellFormed) :
    (patch.substitute substitution).WellFormed := by
  simpa [WellFormed, substitute] using wellFormed

@[simp] theorem substitute_changedCells_length
    (substitution : AtomSubstitution Variable)
    (patch : LocalPatch Variable CellKind Incidence InterfacePort) :
    (patch.substitute substitution).changedCells.length =
      patch.changedCells.length := by
  simp [substitute]

@[simp] theorem substitute_changedIncidences_length
    (substitution : AtomSubstitution Variable)
    (patch : LocalPatch Variable CellKind Incidence InterfacePort) :
    (patch.substitute substitution).changedIncidences.length =
      patch.changedIncidences.length := by
  rfl

@[simp] theorem substitute_outerInterface
    (substitution : AtomSubstitution Variable)
    (patch : LocalPatch Variable CellKind Incidence InterfacePort) :
    (patch.substitute substitution).outerInterface = patch.outerInterface := by
  rfl

@[simp] theorem substitute_localitySize
    (substitution : AtomSubstitution Variable)
    (patch : LocalPatch Variable CellKind Incidence InterfacePort) :
    (patch.substitute substitution).localitySize = patch.localitySize := by
  simp [localitySize, changedCellCount, changedIncidenceCount]

@[simp] theorem substitute_interfaceSize
    (substitution : AtomSubstitution Variable)
    (patch : LocalPatch Variable CellKind Incidence InterfacePort) :
    (patch.substitute substitution).interfaceSize = patch.interfaceSize := by
  rfl

end LocalPatch

/-- Capability-safe one-hole syntax.  The unchanged frame word and changed
patch are stored as separate fields, so a context operation cannot inspect,
erase, or replace the patch. -/
structure FramedSyntax
    (Frame : Type u) (Variable : Type v) (CellKind : Type w)
    (Incidence : Type x) (InterfacePort : Type y) where
  contextFrames : List Frame
  focus : LocalPatch Variable CellKind Incidence InterfacePort
deriving DecidableEq, Repr

/-- One bounded local schema before atom substitution and context insertion. -/
structure LocalSchema
    (Variable : Type u) (CellKind : Type v)
    (Incidence : Type w) (InterfacePort : Type x) where
  name : String
  leftPatch : LocalPatch Variable CellKind Incidence InterfacePort
  rightPatch : LocalPatch Variable CellKind Incidence InterfacePort
  localityBound : ℕ
  interfaceBound : ℕ
  leftWellFormed : leftPatch.WellFormed
  rightWellFormed : rightPatch.WellFormed
  leftBounded : leftPatch.localitySize ≤ localityBound
  rightBounded : rightPatch.localitySize ≤ localityBound
  leftInterfaceBounded : leftPatch.interfaceSize ≤ interfaceBound
  rightInterfaceBounded : rightPatch.interfaceSize ≤ interfaceBound
  interfacePreserved : leftPatch.outerInterface = rightPatch.outerInterface

/-- A frozen presentation supplies the predicate that admits primary forward
declarations.  Reverse traversal never proves this predicate for a swapped
schema; Work 84 must instantiate it with its reviewed registry. -/
structure ForwardAdmissionPolicy
    (Variable : Type u) (CellKind : Type v)
    (Incidence : Type w) (InterfacePort : Type x) where
  Approved : LocalSchema Variable CellKind Incidence InterfacePort → Prop

/-- One primary forward declaration together with registry admission. -/
structure ForwardSchemaDeclaration
    {Variable : Type u} {CellKind : Type v}
    {Incidence : Type w} {InterfacePort : Type x}
    (policy : ForwardAdmissionPolicy Variable CellKind Incidence InterfacePort) where
  declarationId : String
  schema : LocalSchema Variable CellKind Incidence InterfacePort
  approved : policy.Approved schema

/-- A finite registry of admitted primary forward schemata.  Finiteness is
represented by the literal `Fin schemaCount` index, not by finiteness of
ground occurrences. -/
structure FiniteSchemaFamily
    (Variable : Type u) (CellKind : Type v)
    (Incidence : Type w) (InterfacePort : Type x)
    (policy : ForwardAdmissionPolicy Variable CellKind Incidence InterfacePort) where
  schemaCount : ℕ
  declaration : Fin schemaCount → ForwardSchemaDeclaration policy

namespace FiniteSchemaFamily

variable {Variable : Type u} {CellKind : Type v}
  {Incidence : Type w} {InterfacePort : Type x}
  {policy : ForwardAdmissionPolicy Variable CellKind Incidence InterfacePort}

def schema (family : FiniteSchemaFamily Variable CellKind Incidence InterfacePort policy)
    (index : Fin family.schemaCount) :
    LocalSchema Variable CellKind Incidence InterfacePort :=
  (family.declaration index).schema

theorem schema_approved
    (family : FiniteSchemaFamily Variable CellKind Incidence InterfacePort policy)
    (index : Fin family.schemaCount) : policy.Approved (family.schema index) := by
  exact (family.declaration index).approved

end FiniteSchemaFamily

/-- One ground occurrence chooses a schema, a checked substitution, and an
insertion context.  The occurrence family may be infinite even though its
schema index is finite. -/
structure GroundOccurrence
    {Variable : Type u} {CellKind : Type v} {Incidence : Type w}
    {InterfacePort : Type x}
    {policy : ForwardAdmissionPolicy Variable CellKind Incidence InterfacePort}
    (Frame : Type y)
    (family : FiniteSchemaFamily Variable CellKind Incidence InterfacePort policy) where
  schemaIndex : Fin family.schemaCount
  atomSubstitution : AtomSubstitution Variable
  contextFrames : List Frame

namespace GroundOccurrence

variable {Variable : Type u} {CellKind : Type v} {Incidence : Type w}
  {InterfacePort : Type x}
  {policy : ForwardAdmissionPolicy Variable CellKind Incidence InterfacePort}
  {Frame : Type y} [DecidableEq Variable]
  {family : FiniteSchemaFamily Variable CellKind Incidence InterfacePort policy}

def declaration (occurrence : GroundOccurrence Frame family) :
    ForwardSchemaDeclaration policy :=
  family.declaration occurrence.schemaIndex

omit [DecidableEq Variable] in
theorem declaration_approved (occurrence : GroundOccurrence Frame family) :
    policy.Approved (family.schema occurrence.schemaIndex) := by
  exact family.schema_approved occurrence.schemaIndex

def leftPatch (occurrence : GroundOccurrence Frame family) :
    LocalPatch Variable CellKind Incidence InterfacePort :=
  (family.schema occurrence.schemaIndex).leftPatch.substitute
    occurrence.atomSubstitution

def rightPatch (occurrence : GroundOccurrence Frame family) :
    LocalPatch Variable CellKind Incidence InterfacePort :=
  (family.schema occurrence.schemaIndex).rightPatch.substitute
    occurrence.atomSubstitution

theorem left_wellFormed (occurrence : GroundOccurrence Frame family) :
    occurrence.leftPatch.WellFormed := by
  exact LocalPatch.substitute_wellFormed occurrence.atomSubstitution
    (family.schema occurrence.schemaIndex).leftPatch
    (family.schema occurrence.schemaIndex).leftWellFormed

theorem right_wellFormed (occurrence : GroundOccurrence Frame family) :
    occurrence.rightPatch.WellFormed := by
  exact LocalPatch.substitute_wellFormed occurrence.atomSubstitution
    (family.schema occurrence.schemaIndex).rightPatch
    (family.schema occurrence.schemaIndex).rightWellFormed

def source (occurrence : GroundOccurrence Frame family) :
    FramedSyntax Frame Variable CellKind Incidence InterfacePort where
  contextFrames := occurrence.contextFrames
  focus := occurrence.leftPatch

def target (occurrence : GroundOccurrence Frame family) :
    FramedSyntax Frame Variable CellKind Incidence InterfacePort where
  contextFrames := occurrence.contextFrames
  focus := occurrence.rightPatch

theorem left_bounded (occurrence : GroundOccurrence Frame family) :
    occurrence.leftPatch.localitySize ≤
      (family.schema occurrence.schemaIndex).localityBound := by
  simpa only [leftPatch, LocalPatch.substitute_localitySize] using
    (family.schema occurrence.schemaIndex).leftBounded

theorem right_bounded (occurrence : GroundOccurrence Frame family) :
    occurrence.rightPatch.localitySize ≤
      (family.schema occurrence.schemaIndex).localityBound := by
  simpa only [rightPatch, LocalPatch.substitute_localitySize] using
    (family.schema occurrence.schemaIndex).rightBounded

theorem left_interface_bounded (occurrence : GroundOccurrence Frame family) :
    occurrence.leftPatch.interfaceSize ≤
      (family.schema occurrence.schemaIndex).interfaceBound := by
  simpa only [leftPatch, LocalPatch.substitute_interfaceSize] using
    (family.schema occurrence.schemaIndex).leftInterfaceBounded

theorem right_interface_bounded (occurrence : GroundOccurrence Frame family) :
    occurrence.rightPatch.interfaceSize ≤
      (family.schema occurrence.schemaIndex).interfaceBound := by
  simpa only [rightPatch, LocalPatch.substitute_interfaceSize] using
    (family.schema occurrence.schemaIndex).rightInterfaceBounded

theorem left_changedCells_bounded (occurrence : GroundOccurrence Frame family) :
    occurrence.leftPatch.changedCellCount ≤
      (family.schema occurrence.schemaIndex).localityBound := by
  have bounded := left_bounded occurrence
  unfold LocalPatch.localitySize at bounded
  omega

theorem left_changedIncidences_bounded
    (occurrence : GroundOccurrence Frame family) :
    occurrence.leftPatch.changedIncidenceCount ≤
      (family.schema occurrence.schemaIndex).localityBound := by
  have bounded := left_bounded occurrence
  unfold LocalPatch.localitySize at bounded
  omega

theorem right_changedCells_bounded (occurrence : GroundOccurrence Frame family) :
    occurrence.rightPatch.changedCellCount ≤
      (family.schema occurrence.schemaIndex).localityBound := by
  have bounded := right_bounded occurrence
  unfold LocalPatch.localitySize at bounded
  omega

theorem right_changedIncidences_bounded
    (occurrence : GroundOccurrence Frame family) :
    occurrence.rightPatch.changedIncidenceCount ≤
      (family.schema occurrence.schemaIndex).localityBound := by
  have bounded := right_bounded occurrence
  unfold LocalPatch.localitySize at bounded
  omega

theorem interface_preserved (occurrence : GroundOccurrence Frame family) :
    occurrence.leftPatch.outerInterface = occurrence.rightPatch.outerInterface := by
  simpa only [leftPatch, rightPatch, LocalPatch.substitute_outerInterface] using
    (family.schema occurrence.schemaIndex).interfacePreserved

/-- Source and target literally retain the identical one-hole frame word. -/
theorem source_contextFrames_eq_target_contextFrames
    (occurrence : GroundOccurrence Frame family) :
    occurrence.source.contextFrames = occurrence.target.contextFrames := by
  rfl

/-- The effective ground matcher compares only the proposed source with the
structurally constructed source.  It has no target or semantic-evaluator
capability. -/
def matchesSource [DecidableEq Frame] [DecidableEq CellKind]
    [DecidableEq Incidence] [DecidableEq InterfacePort]
    (occurrence : GroundOccurrence Frame family)
    (candidate :
      FramedSyntax Frame Variable CellKind Incidence InterfacePort) : Bool :=
  decide (candidate = occurrence.source)

theorem matchesSource_eq_true_iff
    [DecidableEq Frame] [DecidableEq CellKind]
    [DecidableEq Incidence] [DecidableEq InterfacePort]
    (occurrence : GroundOccurrence Frame family)
    (candidate :
      FramedSyntax Frame Variable CellKind Incidence InterfacePort) :
    occurrence.matchesSource candidate = true ↔ candidate = occurrence.source := by
  simp [matchesSource]

end GroundOccurrence

/-- Path direction is traversal data over one admitted primary declaration.
The reverse constructor carries the same occurrence; it cannot contain or
admit a second schema with swapped endpoints. -/
inductive SchemaTraversal
    {Variable : Type u} {CellKind : Type v} {Incidence : Type w}
    {InterfacePort : Type x}
    {policy : ForwardAdmissionPolicy Variable CellKind Incidence InterfacePort}
    (Frame : Type y)
    (family : FiniteSchemaFamily Variable CellKind Incidence InterfacePort policy) where
  | forward (occurrence : GroundOccurrence Frame family)
  | reverse (occurrence : GroundOccurrence Frame family)

namespace SchemaTraversal

variable {Variable : Type u} {CellKind : Type v} {Incidence : Type w}
  {InterfacePort : Type x}
  {policy : ForwardAdmissionPolicy Variable CellKind Incidence InterfacePort}
  {Frame : Type y}
  {family : FiniteSchemaFamily Variable CellKind Incidence InterfacePort policy}

def occurrence (traversal : SchemaTraversal Frame family) :
    GroundOccurrence Frame family :=
  match traversal with
  | .forward ground => ground
  | .reverse ground => ground

theorem declaration_approved (traversal : SchemaTraversal Frame family) :
    policy.Approved
      (family.schema traversal.occurrence.schemaIndex) := by
  exact traversal.occurrence.declaration_approved

theorem reverse_uses_same_declaration (ground : GroundOccurrence Frame family) :
    (SchemaTraversal.reverse ground).occurrence.declaration.declarationId =
      ground.declaration.declarationId := by
  rfl

end SchemaTraversal

/-- Canonical geometric locality types use exactly the countable semantic atom
set; generic variable parameters above are implementation helpers only. -/
abbrev SemanticLocalPatch
    (CellKind : Type u) (IncidenceKind : Type v) (PortKind : Type w) :=
  LocalPatch SemanticVariable CellKind IncidenceKind PortKind

abbrev SemanticLocalSchema
    (CellKind : Type u) (IncidenceKind : Type v) (PortKind : Type w) :=
  LocalSchema SemanticVariable CellKind IncidenceKind PortKind

abbrev SemanticForwardAdmissionPolicy
    (CellKind : Type u) (IncidenceKind : Type v) (PortKind : Type w) :=
  ForwardAdmissionPolicy SemanticVariable CellKind IncidenceKind PortKind

abbrev SemanticFiniteSchemaFamily
    (CellKind : Type u) (IncidenceKind : Type v) (PortKind : Type w)
    (policy : SemanticForwardAdmissionPolicy CellKind IncidenceKind PortKind) :=
  FiniteSchemaFamily SemanticVariable CellKind IncidenceKind PortKind policy

abbrev SemanticGroundOccurrence
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    {policy : SemanticForwardAdmissionPolicy CellKind IncidenceKind PortKind}
    (Frame : Type x)
    (family : SemanticFiniteSchemaFamily CellKind IncidenceKind PortKind policy) :=
  GroundOccurrence Frame family

abbrev SemanticSchemaTraversal
    {CellKind : Type u} {IncidenceKind : Type v} {PortKind : Type w}
    {policy : SemanticForwardAdmissionPolicy CellKind IncidenceKind PortKind}
    (Frame : Type x)
    (family : SemanticFiniteSchemaFamily CellKind IncidenceKind PortKind policy) :=
  SchemaTraversal Frame family

/-! ## Disjoint exact, quotient-sound, and debt-carrying edge types -/

/-- An edge that preserves the original semantic evaluation literally. -/
structure ExactEdge {Syntax : Type u} {SemanticValue : Type v}
    (semantic : Syntax → SemanticValue) where
  source : Syntax
  target : Syntax
  preserves : semantic source = semantic target

/-- An edge sound only after applying the declared semantic setoid. -/
structure QuotientEdge {Syntax : Type u} {SemanticValue : Type v}
    (semantic : Syntax → SemanticValue) (invariant : Setoid SemanticValue) where
  source : Syntax
  target : Syntax
  preservesModulo : invariant.r (semantic source) (semantic target)

/-- An edge with explicit semantic debt.  A path may later prove that debts
balance, but such an edge is not an `ExactEdge`. -/
structure DebtEdge {Syntax : Type u} {SemanticValue : Type v}
    [AddGroup SemanticValue] (semantic : Syntax → SemanticValue) where
  source : Syntax
  target : Syntax
  debt : SemanticValue
  accounts : semantic target = semantic source + debt

/-- Audit-4 names for the three deliberately different move universes. -/
abbrev MExact {Syntax : Type u} {SemanticValue : Type v}
    (semantic : Syntax → SemanticValue) := ExactEdge semantic

abbrev MQuotient {Syntax : Type u} {SemanticValue : Type v}
    (semantic : Syntax → SemanticValue) (invariant : Setoid SemanticValue) :=
  QuotientEdge semantic invariant

abbrev MDebt {Syntax : Type u} {SemanticValue : Type v}
    [AddGroup SemanticValue] (semantic : Syntax → SemanticValue) :=
  DebtEdge semantic

/-- Canonical theorem-facing exact, quotient, and debt move types. -/
abbrev SemanticMExact {Syntax : Type u}
    (semantic : Syntax → SemanticPolynomial) := MExact semantic

abbrev SemanticMQuotient {Syntax : Type u}
    (semantic : Syntax → SemanticPolynomial)
    (invariant : Setoid SemanticPolynomial) := MQuotient semantic invariant

abbrev SemanticMDebt {Syntax : Type u}
    (semantic : Syntax → SemanticPolynomial) := MDebt semantic

namespace DebtEdge

variable {Syntax : Type u} {SemanticValue : Type v} [AddGroup SemanticValue]
  {semantic : Syntax → SemanticValue}

/-- Zero debt proves endpoint semantic equality, but it does not silently
change the type of the supplied edge to `ExactEdge`. -/
theorem semantic_eq_of_debt_eq_zero (edge : DebtEdge semantic)
    (debtZero : edge.debt = 0) : semantic edge.source = semantic edge.target := by
  rw [edge.accounts, debtZero, add_zero]

end DebtEdge

/-! ## Exact presentations and the visible completeness hypothesis -/

/-- A presentation by a typed family of exact semantic edges. -/
structure ExactMovePresentation (Syntax : Type u) (SemanticValue : Type v) where
  semantic : Syntax → SemanticValue
  Edge : Type w
  source : Edge → Syntax
  target : Edge → Syntax
  preserves : ∀ edge, semantic (source edge) = semantic (target edge)

namespace ExactMovePresentation

variable {Syntax : Type u} {SemanticValue : Type v}
  (presentation : ExactMovePresentation Syntax SemanticValue)

/-- One geometric adjacency step may traverse a declared exact edge in either
direction.  An occurrence inverse is therefore traversal data, not a new
forward generator. -/
def Adjacent (left right : Syntax) : Prop :=
  ∃ edge : presentation.Edge,
    (presentation.source edge = left ∧ presentation.target edge = right) ∨
    (presentation.source edge = right ∧ presentation.target edge = left)

/-- Finite path connectivity in the exact move graph. -/
def Connected (left right : Syntax) : Prop :=
  Relation.ReflTransGen presentation.Adjacent left right

/-- The global geometric-kernel claim, exposed as a named hypothesis. -/
def Complete : Prop :=
  ∀ {left right : Syntax},
    presentation.semantic left = presentation.semantic right →
      presentation.Connected left right

theorem adjacent_symm {left right : Syntax}
    (step : presentation.Adjacent left right) :
    presentation.Adjacent right left := by
  rcases step with ⟨edge, forward | backward⟩
  · exact ⟨edge, Or.inr forward⟩
  · exact ⟨edge, Or.inl backward⟩

theorem adjacent_semantic {left right : Syntax}
    (step : presentation.Adjacent left right) :
    presentation.semantic left = presentation.semantic right := by
  rcases step with ⟨edge, forward | backward⟩
  · rw [← forward.1, ← forward.2]
    exact presentation.preserves edge
  · rw [← backward.1, ← backward.2]
    exact (presentation.preserves edge).symm

/-- Soundness extends from exact edges to every finite undirected path. -/
theorem connected_semantic {left right : Syntax}
    (path : presentation.Connected left right) :
    presentation.semantic left = presentation.semantic right := by
  induction path with
  | refl => rfl
  | tail path step inductionHypothesis =>
      exact inductionHypothesis.trans (presentation.adjacent_semantic step)

/-- Equality of semantics characterizes path components only after the global
completeness hypothesis has been supplied explicitly. -/
theorem connected_iff_semantic_eq_of_complete
    (complete : presentation.Complete) {left right : Syntax} :
    presentation.Connected left right ↔
      presentation.semantic left = presentation.semantic right := by
  constructor
  · exact presentation.connected_semantic
  · exact complete

end ExactMovePresentation

/-- Audit 4's geometric presentation cannot silently change coefficient ring
or atom indexing: its semantic codomain is the canonical `SemanticPolynomial`. -/
abbrev GeometricExactMovePresentation (Syntax : Type u) :=
  ExactMovePresentation Syntax SemanticPolynomial

/-- The visible global `(GK)` hypothesis at the canonical semantic type. -/
def GeometricKernelComplete {Syntax : Type u}
    (presentation : GeometricExactMovePresentation Syntax) : Prop :=
  presentation.Complete

/-! ## Source-local theorem adapters -/

/-- A source pin identifies the exact statement being adapted; titles alone
are not proof adapters. -/
structure SourcePin where
  stableId : String
  locator : String
  theoremName : String
  scopeNote : String
deriving DecidableEq, Repr

/-- The closed list of external theorem families admitted by the Work-79
manifest.  Each index determines its source pin and obligation record. -/
inductive ExternalSource where
  | casaliFixedBoundary
  | pachnerShellings
  | squierOttoKobayashiFDT
  | guiraudMalbosHigherFDT
  | dupontMalbosModulo
  | mijatovicS3Bounds
deriving DecidableEq, Repr

def ExternalSource.pin : ExternalSource → SourcePin
  | .casaliFixedBoundary =>
      ⟨"casali-fixed-boundary-1995", "https://doi.org/10.1007/BF01263566",
        "main fixed-boundary result",
        "same compact PL manifold; triangulations literally agree on boundary"⟩
  | .pachnerShellings =>
      ⟨"pachner-shellings-1991",
        "https://doi.org/10.1016/S0195-6698(13)80080-7",
        "main PL-equivalence theorem",
        "finite PL-homeomorphic manifolds under the selected boundary convention"⟩
  | .squierOttoKobayashiFDT =>
      ⟨"squier-otto-kobayashi-1994",
        "https://doi.org/10.1016/0304-3975(94)90175-9",
        "finite derivation type results for monoid/string rewriting",
        "finite string presentation with raw termination and confluence"⟩
  | .guiraudMalbosHigherFDT =>
      ⟨"guiraud-malbos-fdt-v2", "https://arxiv.org/abs/0810.1442v2",
        "critical-branching and finite-derivation-type results",
        "finite computad, convergence, complete critical families, finite Tietze data"⟩
  | .dupontMalbosModulo =>
      ⟨"dupont-malbos-modulo-v3", "https://arxiv.org/abs/1810.08184v3",
        "coherent completion modulo and double-groupoid hypotheses",
        "explicit R/E paths, convergence modulo, and all required raw squares"⟩
  | .mijatovicS3Bounds =>
      ⟨"mijatovic-s3-bounds-v1", "https://arxiv.org/abs/math/0008107v1",
        "explicit Pachner-move simplification bound",
        "S3 only; ball use requires a proved cap and conversion to relative moves"⟩

/-- Exact source and local bridge obligations for a Casali import. -/
structure CasaliAdapterObligations
    (Triangulation : Type u)
    (FiniteTriangulation : Triangulation → Prop)
    (SameCompactPLManifold : Triangulation → Triangulation → Prop)
    (BoundaryAgrees : Triangulation → Triangulation → Prop)
    (BoundaryIsLiteralTau : Triangulation → Prop)
    (MovesReplayLocally : Triangulation → Triangulation → Prop)
    (DecorationTransportIsInert : Triangulation → Triangulation → Prop) where
  left : Triangulation
  right : Triangulation
  leftFinite : FiniteTriangulation left
  rightFinite : FiniteTriangulation right
  sameManifold : SameCompactPLManifold left right
  sourceBoundaryAgreement : BoundaryAgrees left right
  leftBoundaryAdapter : BoundaryIsLiteralTau left
  rightBoundaryAdapter : BoundaryIsLiteralTau right
  replayAdapter : MovesReplayLocally left right
  decorationAdapter : DecorationTransportIsInert left right

/-- Exact source and convention obligations for an ambient Pachner import. -/
structure PachnerAdapterObligations
    (Triangulation : Type u)
    (FiniteTriangulation : Triangulation → Prop)
    (PLHomeomorphic : Triangulation → Triangulation → Prop)
    (BoundaryConventionSelected : Triangulation → Triangulation → Prop)
    (SourceMovesTranslated : Triangulation → Triangulation → Prop) where
  left : Triangulation
  right : Triangulation
  leftFinite : FiniteTriangulation left
  rightFinite : FiniteTriangulation right
  plHomeomorphic : PLHomeomorphic left right
  boundaryConvention : BoundaryConventionSelected left right
  moveTranslation : SourceMovesTranslated left right

/-- The Squier--Otto--Kobayashi theorem is gated by a finite *string/monoid*
presentation and raw path-level convergence, not endpoint joins. -/
structure SquierAdapterObligations
    (Presentation : Type u)
    (FiniteStringPresentation : Presentation → Prop)
    (TerminatesRaw : Presentation → Prop)
    (ConfluentRaw : Presentation → Prop)
    (SourceDerivationGraphMatched : Presentation → Prop) where
  presentation : Presentation
  finiteStringPresentation : FiniteStringPresentation presentation
  termination : TerminatesRaw presentation
  confluence : ConfluentRaw presentation
  derivationGraphAdapter : SourceDerivationGraphMatched presentation

/-- Higher-polygraphic FDT obligations, including the finiteness conditions
that a metavariable schema list does not supply by itself. -/
structure GuiraudMalbosAdapterObligations
    (Polygraph : Type u)
    (FiniteComputad : Polygraph → Prop)
    (Convergent : Polygraph → Prop)
    (CriticalFamiliesComplete : Polygraph → Prop)
    (FiniteTietzeData : Polygraph → Prop)
    (SchemaEncodingChecked : Polygraph → Prop) where
  polygraph : Polygraph
  finiteComputad : FiniteComputad polygraph
  convergence : Convergent polygraph
  criticalFamilies : CriticalFamiliesComplete polygraph
  finiteTietze : FiniteTietzeData polygraph
  schemaEncoding : SchemaEncodingChecked polygraph

/-- Coherent-completion-modulo obligations at raw double-groupoid level. -/
structure DupontMalbosAdapterObligations
    (Presentation : Type u)
    (HorizontalVerticalPathsExplicit : Presentation → Prop)
    (TerminatesModulo : Presentation → Prop)
    (ConfluentModulo : Presentation → Prop)
    (CriticalSquaresExplicit : Presentation → Prop)
    (EquationActionSquaresExplicit : Presentation → Prop)
    (CoherenceSquaresExplicit : Presentation → Prop) where
  presentation : Presentation
  explicitDirections : HorizontalVerticalPathsExplicit presentation
  terminationModulo : TerminatesModulo presentation
  confluenceModulo : ConfluentModulo presentation
  criticalSquares : CriticalSquaresExplicit presentation
  equationActionSquares : EquationActionSquaresExplicit presentation
  coherenceSquares : CoherenceSquaresExplicit presentation

/-- Mijatovic's `S3` scope cannot be applied to a ball until all cap and
relative-move conversions below have been discharged. -/
structure MijatovicAdapterObligations
    (Triangulation : Type u)
    (IsS3 : Triangulation → Prop)
    (SourceSizeConvention : Triangulation → Prop)
    (CapConstructionValid : Triangulation → Prop)
    (CapCostAccounted : Triangulation → Prop)
    (RelativeMoveConversionValid : Triangulation → Prop) where
  triangulation : Triangulation
  sourceIsS3 : IsS3 triangulation
  sizeConvention : SourceSizeConvention triangulation
  capConstruction : CapConstructionValid triangulation
  capCost : CapCostAccounted triangulation
  relativeMoveConversion : RelativeMoveConversionValid triangulation

/-- The source index is a phantom capability: an adapter for one source cannot
be consumed where an adapter for another source is required. -/
structure PinnedSourceAdapter
    (source : ExternalSource) (Obligations : Type u) where
  obligations : Obligations

def pinCasaliAdapter
    {Triangulation : Type u}
    {FiniteTriangulation : Triangulation → Prop}
    {SameCompactPLManifold BoundaryAgrees : Triangulation → Triangulation → Prop}
    {BoundaryIsLiteralTau : Triangulation → Prop}
    {MovesReplayLocally DecorationTransportIsInert :
      Triangulation → Triangulation → Prop}
    (obligations : CasaliAdapterObligations Triangulation FiniteTriangulation
      SameCompactPLManifold BoundaryAgrees BoundaryIsLiteralTau MovesReplayLocally
      DecorationTransportIsInert) :
    PinnedSourceAdapter .casaliFixedBoundary
      (CasaliAdapterObligations Triangulation FiniteTriangulation
        SameCompactPLManifold BoundaryAgrees BoundaryIsLiteralTau MovesReplayLocally
        DecorationTransportIsInert) :=
  ⟨obligations⟩

def pinPachnerAdapter
    {Triangulation : Type u}
    {FiniteTriangulation : Triangulation → Prop}
    {PLHomeomorphic BoundaryConventionSelected SourceMovesTranslated :
      Triangulation → Triangulation → Prop}
    (obligations : PachnerAdapterObligations Triangulation FiniteTriangulation
      PLHomeomorphic BoundaryConventionSelected SourceMovesTranslated) :
    PinnedSourceAdapter .pachnerShellings
      (PachnerAdapterObligations Triangulation FiniteTriangulation
        PLHomeomorphic BoundaryConventionSelected SourceMovesTranslated) :=
  ⟨obligations⟩

def pinSquierAdapter
    {Presentation : Type u}
    {FiniteStringPresentation TerminatesRaw ConfluentRaw
      SourceDerivationGraphMatched : Presentation → Prop}
    (obligations : SquierAdapterObligations Presentation FiniteStringPresentation
      TerminatesRaw ConfluentRaw SourceDerivationGraphMatched) :
    PinnedSourceAdapter .squierOttoKobayashiFDT
      (SquierAdapterObligations Presentation FiniteStringPresentation
        TerminatesRaw ConfluentRaw SourceDerivationGraphMatched) :=
  ⟨obligations⟩

def pinGuiraudMalbosAdapter
    {Polygraph : Type u}
    {FiniteComputad Convergent CriticalFamiliesComplete FiniteTietzeData
      SchemaEncodingChecked : Polygraph → Prop}
    (obligations : GuiraudMalbosAdapterObligations Polygraph FiniteComputad
      Convergent CriticalFamiliesComplete FiniteTietzeData SchemaEncodingChecked) :
    PinnedSourceAdapter .guiraudMalbosHigherFDT
      (GuiraudMalbosAdapterObligations Polygraph FiniteComputad Convergent
        CriticalFamiliesComplete FiniteTietzeData SchemaEncodingChecked) :=
  ⟨obligations⟩

def pinDupontMalbosAdapter
    {Presentation : Type u}
    {HorizontalVerticalPathsExplicit TerminatesModulo ConfluentModulo
      CriticalSquaresExplicit EquationActionSquaresExplicit CoherenceSquaresExplicit :
      Presentation → Prop}
    (obligations : DupontMalbosAdapterObligations Presentation
      HorizontalVerticalPathsExplicit TerminatesModulo ConfluentModulo
      CriticalSquaresExplicit EquationActionSquaresExplicit CoherenceSquaresExplicit) :
    PinnedSourceAdapter .dupontMalbosModulo
      (DupontMalbosAdapterObligations Presentation HorizontalVerticalPathsExplicit
        TerminatesModulo ConfluentModulo CriticalSquaresExplicit
        EquationActionSquaresExplicit CoherenceSquaresExplicit) :=
  ⟨obligations⟩

def pinMijatovicAdapter
    {Triangulation : Type u}
    {IsS3 SourceSizeConvention CapConstructionValid CapCostAccounted
      RelativeMoveConversionValid : Triangulation → Prop}
    (obligations : MijatovicAdapterObligations Triangulation IsS3
      SourceSizeConvention CapConstructionValid CapCostAccounted
      RelativeMoveConversionValid) :
    PinnedSourceAdapter .mijatovicS3Bounds
      (MijatovicAdapterObligations Triangulation IsS3 SourceSizeConvention
        CapConstructionValid CapCostAccounted RelativeMoveConversionValid) :=
  ⟨obligations⟩

/-- The sole trust-boundary tag.  It is data carried by an imported result,
not an axiom declared by this module. -/
inductive ExternalTrustBoundary where
  | importedTheorem
deriving DecidableEq, Repr

/-- A conclusion crossing an external theorem boundary is supplied as a
separate value indexed by the closed source list.  No adapter above contains
an `invoke` field, so its obligations alone cannot manufacture a conclusion. -/
structure TrustedExternalResult
    (source : ExternalSource) (Obligations : Type u) (Conclusion : Prop) where
  adapter : PinnedSourceAdapter source Obligations
  boundary : ExternalTrustBoundary
  result : Conclusion

theorem ExternalSource.casali_pin_stableId :
    ExternalSource.casaliFixedBoundary.pin.stableId =
      "casali-fixed-boundary-1995" := by
  rfl

end EnvLean.GeometricKernelContracts

#print axioms
  EnvLean.GeometricKernelContracts.Orientation.reverse_reverse
#print axioms
  EnvLean.GeometricKernelContracts.TwoLevelEvaluation.semanticPhi_eq_of_macroProjection_eq
#print axioms
  EnvLean.GeometricKernelContracts.AtomicLabel.vertexProduct_zero_cons
#print axioms
  EnvLean.GeometricKernelContracts.SignedOccurrence.evaluate_nil
#print axioms
  EnvLean.GeometricKernelContracts.semanticDisplayIndex_positive
#print axioms
  EnvLean.GeometricKernelContracts.semanticAtom_polynomial
#print axioms
  EnvLean.GeometricKernelContracts.CertifiedBall.isBall
#print axioms
  EnvLean.GeometricKernelContracts.CertificateRecognitionBridge.recognizeCertified_carrier
#print axioms
  EnvLean.GeometricKernelContracts.GroundOccurrence.interface_preserved
#print axioms
  EnvLean.GeometricKernelContracts.LocalPatch.substitute_localitySize
#print axioms
  EnvLean.GeometricKernelContracts.LocalPatch.substitute_interfaceSize
#print axioms
  EnvLean.GeometricKernelContracts.LocalPatch.substitute_wellFormed
#print axioms
  EnvLean.GeometricKernelContracts.GroundOccurrence.left_wellFormed
#print axioms
  EnvLean.GeometricKernelContracts.GroundOccurrence.left_changedCells_bounded
#print axioms
  EnvLean.GeometricKernelContracts.GroundOccurrence.left_changedIncidences_bounded
#print axioms
  EnvLean.GeometricKernelContracts.GroundOccurrence.left_interface_bounded
#print axioms
  EnvLean.GeometricKernelContracts.GroundOccurrence.source_contextFrames_eq_target_contextFrames
#print axioms
  EnvLean.GeometricKernelContracts.GroundOccurrence.matchesSource_eq_true_iff
#print axioms
  EnvLean.GeometricKernelContracts.SchemaTraversal.reverse_uses_same_declaration
#print axioms
  EnvLean.GeometricKernelContracts.DebtEdge.semantic_eq_of_debt_eq_zero
#print axioms
  EnvLean.GeometricKernelContracts.ExactMovePresentation.connected_semantic
#print axioms
  EnvLean.GeometricKernelContracts.ExactMovePresentation.connected_iff_semantic_eq_of_complete
#print axioms
  EnvLean.GeometricKernelContracts.ExternalSource.casali_pin_stableId
