import EnvLean.SquierModulo
import EnvLean.GeometricInterchange

set_option linter.style.header false

/-! # Work 94: scoped geometric FDT interfaces

The exact Work-85 `G_total` has finite computad indexing, but no theorem below
converts that data into a homotopy basis or coherence certificate.  The only
orientation theorem concerns the deliberately provisional role that treats
every admitted inverse-closed `M_v` occurrence in its displayed direction as
descending.  Any genuine occurrence together with its typed reverse gives a
two-cycle, so that particular role is not well-founded.  This does not say
that every possible orientation fails, and it implies neither noncoherence
nor non-FDT.
-/

namespace EnvLean.GeometricFDT

open ArithmeticMacroball
open BoundaryFibration
open GeometricKernelContracts
open GeometricPresentation
open GeometricKernelGadgets
open GeometricInterchange
open SquierModulo

universe u v w x

/-! ## The rejected all-M_v orientation role -/

/-- The provisional relation that orients every certified `M_v` occurrence
in its displayed direction.  Relation arguments use Lean's descending
`target, source` convention. -/
def AllMvDescending
    {environment : SimplicialCertificateReplayEnvironment}
    {sphere : SemanticSphere}
    (kernel : VerticalReplayKernel environment)
    (target source : Carrier sphere environment) : Prop :=
  Nonempty (VerticalOccurrence kernel source target)

/-- A retained occurrence and its genuine typed reverse are both admitted
edges of the provisional all-`M_v` role. -/
theorem allMv_twoCycle_of_occurrence
    {environment : SimplicialCertificateReplayEnvironment}
    {sphere : SemanticSphere}
    {kernel : VerticalReplayKernel environment}
    {source target : Carrier sphere environment}
    (occurrence : VerticalOccurrence kernel source target) :
    AllMvDescending kernel target source ∧
      AllMvDescending kernel source target := by
  exact ⟨⟨occurrence⟩, ⟨occurrence.reverse⟩⟩

/-- Both directions in that cycle come from the literal inverse-closed
four-schema Work-82 registry. -/
theorem allMv_twoCycle_uses_registry
    {environment : SimplicialCertificateReplayEnvironment}
    {sphere : SemanticSphere}
    {kernel : VerticalReplayKernel environment}
    {source target : Carrier sphere environment}
    (occurrence : VerticalOccurrence kernel source target) :
    occurrence.raw.schema ∈ Mv ∧
      occurrence.reverse.raw.schema ∈ Mv := by
  constructor
  · exact Mv_complete occurrence.raw.schema
  · rw [VerticalOccurrence.reverse_schema]
    exact Mv_inverse_closed occurrence.raw.schema
      (Mv_complete occurrence.raw.schema)

/-- The exact premise package for this one provisional orientation role. -/
structure AllMvAsOrientedPremisePackage
    {environment : SimplicialCertificateReplayEnvironment}
    {sphere : SemanticSphere}
    (kernel : VerticalReplayKernel environment) : Prop where
  displayedDirectionsWellFounded :
    WellFounded (@AllMvDescending environment sphere kernel)

/-- Any retained genuine occurrence refutes the selected all-directions
well-foundedness premise.  No other orientation is quantified over. -/
theorem allMv_not_wellFounded_of_occurrence
    {environment : SimplicialCertificateReplayEnvironment}
    {sphere : SemanticSphere}
    {kernel : VerticalReplayKernel environment}
    {source target : Carrier sphere environment}
    (occurrence : VerticalOccurrence kernel source target) :
    ¬ WellFounded (@AllMvDescending environment sphere kernel) := by
  intro wellFounded
  rcases allMv_twoCycle_of_occurrence occurrence with ⟨forward, reverse⟩
  exact (wellFounded.asymmetric _ _ forward) reverse

theorem noAllMvAsOrientedPremisePackage_of_occurrence
    {environment : SimplicialCertificateReplayEnvironment}
    {sphere : SemanticSphere}
    {kernel : VerticalReplayKernel environment}
    {source target : Carrier sphere environment}
    (occurrence : VerticalOccurrence kernel source target) :
    ¬ @AllMvAsOrientedPremisePackage environment sphere kernel := by
  intro package
  exact allMv_not_wellFounded_of_occurrence occurrence
    package.displayedDirectionsWellFounded

/-! ## Exact finite computad data, kept separate from completion -/

/-- This is only the already checked Work-85 finite-indexing witness.  Its
codomain is `FiniteRawGeometricComputad`, not a coherence or basis type. -/
def exactFiniteComputadData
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
    FiniteRawGeometricComputad parameters.payload :=
  parameters.finiteComputad

/-- Geometric completion is extra data: raw double fillers, a finite
generator-word basis whose evaluations cover every boundary, and a typed
double-to-globular bridge.  No value of this structure is defined here. -/
structure GeometricCompletionCertificates
    (Boundary : Type u) (GlobularBoundary : Type v)
    (Filler : Boundary → Type w) : Type (max u v w + 1) where
  doubleCoherence : DoubleCoherenceCertificate Boundary Filler
  finiteHomotopyBasis : FiniteHomotopyBasisCertificate Boundary Filler
  globularization :
    DoubleToGlobularCertificate Boundary GlobularBoundary Filler

/-- Universal non-FDT evidence is likewise a separate certificate type, not
a consequence of the finite computad flag or of missing current fillers. -/
abbrev GeometricUniversalNonFDTCertificate
    (Boundary : Type u) (Filler : Boundary → Type v) :=
  UniversalNonFDTCertificate Boundary Filler

/-! ## Exact empty-horizontal regressions -/

theorem frozenMhMh_vacuous :
    IsEmpty (ULift Empty × ULift Empty) :=
  horizontalHorizontal_vacuous

theorem frozenMvMh_vacuous :
    IsEmpty (VerticalSchema × ULift Empty) :=
  verticalHorizontal_vacuous

/-! ## Data-only geometric dispositions -/

def geometricDoubleCoherenceDisposition : Disposition where
  presentation := .geometricTotal
  property := .doubleCoherence
  verdict := .open_
  blockers :=
    ["R/S-role-selection", "selected-convergence", "VV-completeness",
      "structural-action-squares", "Peiffer-fillers",
      "equation-coherence-fillers"]
  blockersNonempty := by simp

def geometricGlobularCoherenceDisposition : Disposition where
  presentation := .geometricTotal
  property := .globularCoherence
  verdict := .open_
  blockers :=
    ["source-double-coherence", "quotient-compatibility",
      "comparison-homotopies"]
  blockersNonempty := by simp

def geometricFiniteDerivationTypeDisposition : Disposition where
  presentation := .geometricTotal
  property := .finiteDerivationType
  verdict := .open_
  blockers :=
    ["selected-convergence", "finite-homotopy-basis",
      "finite-Tietze-comparison", "complete-source-adapter"]
  blockersNonempty := by simp

@[simp] theorem geometric_double_status_open :
    geometricDoubleCoherenceDisposition.verdict = .open_ := rfl

@[simp] theorem geometric_globular_status_open :
    geometricGlobularCoherenceDisposition.verdict = .open_ := rfl

@[simp] theorem geometric_fdt_status_open :
    geometricFiniteDerivationTypeDisposition.verdict = .open_ := rfl

#print axioms allMv_twoCycle_of_occurrence
#print axioms allMv_twoCycle_uses_registry
#print axioms allMv_not_wellFounded_of_occurrence
#print axioms noAllMvAsOrientedPremisePackage_of_occurrence
#print axioms exactFiniteComputadData
#print axioms frozenMhMh_vacuous
#print axioms frozenMvMh_vacuous
#print axioms geometric_double_status_open
#print axioms geometric_globular_status_open
#print axioms geometric_fdt_status_open

end EnvLean.GeometricFDT
