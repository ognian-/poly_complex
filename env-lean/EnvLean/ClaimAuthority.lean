import Mathlib

set_option linter.style.header false

/-!
# Typed claim authority

This module separates a theorem checked by the Lean kernel from exact external
reconstruction, finite exhaustive computation, numerical evidence, a scoped
source citation, and a proposal.  The latter five classes deliberately carry
metadata rather than a field of the proposition they annotate.

In particular, an external receipt for a proposition `P` is not an inhabitant
of `P`.  A finite computation enters the kernel-checked class only after its
checker and a soundness implication have themselves been formalized; this is
represented by `ReflectedClaim` below.
-/

namespace EnvLean.ClaimAuthority

/-- Authority is a sum of incomparable provenance kinds, not a linear scale. -/
inductive Kind where
  | kernelChecked
  | externalExact
  | finiteExhaustive
  | numericalProbe
  | sourceScoped
  | proposal
  deriving DecidableEq, Repr

/-- Stable identifying data shared by every claim record. -/
structure ClaimProvenance where
  label : String
  carrier : String
  convention : String
  artifact : String
  digest : String
  deriving DecidableEq, Repr

/-- Metadata indexed by both its proposition and its declared authority.

The proposition is intentionally phantom: this record describes a claim but
does not prove it. -/
structure ClaimAnnotation (P : Prop) (authority : Kind) where
  provenance : ClaimProvenance
  scope : String
  deriving Repr

/-- The only basic claim packet that contains a proof of its proposition. -/
structure KernelClaim (P : Prop) extends
    ClaimAnnotation P .kernelChecked where
  proof : P

/-- An exact calculation performed outside Lean.  Digests and independent
reconstruction remain valuable evidence, but they are not a proof term. -/
structure ExternalExactReceipt (P : Prop) extends
    ClaimAnnotation P .externalExact where
  checker : String
  independentReconstruction : Bool
  transcriptDigest : String
  deriving Repr

/-- Exhaustion of a declared finite carrier outside Lean. -/
structure FiniteExhaustiveReceipt (P : Prop) extends
    ClaimAnnotation P .finiteExhaustive where
  checker : String
  carrierCardinality : Nat
  reportedPass : Bool
  transcriptDigest : String
  deriving Repr

/-- Numerical evidence with an explicit precision/error description. -/
structure NumericalReceipt (P : Prop) extends
    ClaimAnnotation P .numericalProbe where
  method : String
  precision : String
  errorStatement : String
  transcriptDigest : String
  deriving Repr

/-- A theorem imported by citation with its carrier and conventions scoped.
The cited conclusion is not silently installed as a kernel assumption. -/
structure SourceScopedClaim (P : Prop) extends
    ClaimAnnotation P .sourceScoped where
  citation : String
  theoremLocator : String
  deriving Repr

/-- A search candidate or requested adapter, with no promotion authority. -/
structure ProposalClaim (P : Prop) extends
    ClaimAnnotation P .proposal where
  query : String
  guards : List String
  deriving Repr

namespace KernelClaim

/-- Kernel-checked claims may be eliminated to their propositions. -/
theorem holds {P : Prop} (claim : KernelClaim P) : P :=
  claim.proof

/-- Kernel authority is closed under implication. -/
def map {P Q : Prop} (f : P → Q) (claim : KernelClaim P)
    (provenance : ClaimProvenance) (scope : String) : KernelClaim Q :=
  { provenance := provenance
    scope := scope
    proof := f claim.proof }

/-- Kernel authority is closed under conjunction without changing either
input claim's historical record. -/
def and {P Q : Prop} (left : KernelClaim P) (right : KernelClaim Q)
    (provenance : ClaimProvenance) (scope : String) : KernelClaim (P ∧ Q) :=
  { provenance := provenance
    scope := scope
    proof := ⟨left.proof, right.proof⟩ }

end KernelClaim

/-- A decidable proposition whose decision procedure has been accepted by the
Lean kernel.  Unlike an external finite receipt, this packet really proves
`P`. -/
structure ReflectedClaim (P : Prop) [Decidable P] where
  provenance : ClaimProvenance
  scope : String
  accepted : decide P = true

namespace ReflectedClaim

/-- Kernel reflection promotes only because `of_decide_eq_true` is itself a
kernel-checked soundness bridge. -/
def toKernelClaim {P : Prop} [Decidable P]
    (claim : ReflectedClaim P) : KernelClaim P :=
  { provenance := claim.provenance
    scope := claim.scope
    proof := of_decide_eq_true claim.accepted }

theorem holds {P : Prop} [Decidable P] (claim : ReflectedClaim P) : P :=
  claim.toKernelClaim.proof

end ReflectedClaim

/-! ## Theory202 vocabulary bridge -/

/-- The five historical Theory202 labels. -/
inductive Theory202Authority where
  | nativeExact
  | finiteExhaustive
  | numericalProbe
  | sourceScoped
  | proposal
  deriving DecidableEq, Repr

/-- Historical exact Python reconstruction remains external until a Lean
theorem or reflected Lean checker is supplied. -/
def Theory202Authority.toClaimAuthority :
    Theory202Authority → Kind
  | .nativeExact => .externalExact
  | .finiteExhaustive => .finiteExhaustive
  | .numericalProbe => .numericalProbe
  | .sourceScoped => .sourceScoped
  | .proposal => .proposal

theorem theory202_native_exact_not_kernel_checked :
    Theory202Authority.nativeExact.toClaimAuthority ≠
      Kind.kernelChecked := by
  decide

theorem theory202_source_not_kernel_checked :
    Theory202Authority.sourceScoped.toClaimAuthority ≠
      Kind.kernelChecked := by
  decide

theorem theory202_proposal_not_kernel_checked :
    Theory202Authority.proposal.toClaimAuthority ≠
      Kind.kernelChecked := by
  decide

/-! ## Hostile controls: metadata cannot be eliminated as proof

The following records intentionally annotate `False`.  They show that a
well-typed receipt, citation, or proposal is only metadata.  Consequently no
uniform eliminator from any of these packet types to its indexed proposition
can exist in Lean's consistent logic.
-/

private def hostileProvenance (label : String) : ClaimProvenance :=
  { label := label
    carrier := "hostile-control"
    convention := "metadata-only"
    artifact := "none"
    digest := "not-a-proof" }

private def falseExternalReceipt : ExternalExactReceipt False :=
  { provenance := hostileProvenance "false-external-receipt"
    scope := "demonstrates absence of a proof field"
    checker := "untrusted-external-program"
    independentReconstruction := true
    transcriptDigest := "receipt-only" }

private def falseFiniteReceipt : FiniteExhaustiveReceipt False :=
  { provenance := hostileProvenance "false-finite-receipt"
    scope := "reported finite passes require a formal soundness bridge"
    checker := "untrusted-finite-program"
    carrierCardinality := 0
    reportedPass := true
    transcriptDigest := "receipt-only" }

private def falseNumericalReceipt : NumericalReceipt False :=
  { provenance := hostileProvenance "false-numerical-receipt"
    scope := "numerics illustrate but do not prove"
    method := "floating-point"
    precision := "unspecified"
    errorStatement := "none"
    transcriptDigest := "receipt-only" }

private def falseSourceClaim : SourceScopedClaim False :=
  { provenance := hostileProvenance "false-source-claim"
    scope := "a citation string is not a kernel theorem"
    citation := "unverified citation"
    theoremLocator := "none" }

private def falseProposal : ProposalClaim False :=
  { provenance := hostileProvenance "false-proposal"
    scope := "search visibility has zero promotion authority"
    query := "return False"
    guards := [] }

theorem no_universal_external_exact_promotion :
    ¬ (∀ P : Prop, ExternalExactReceipt P → P) := by
  intro promote
  exact promote False falseExternalReceipt

theorem no_universal_finite_exhaustive_promotion :
    ¬ (∀ P : Prop, FiniteExhaustiveReceipt P → P) := by
  intro promote
  exact promote False falseFiniteReceipt

theorem no_universal_numerical_promotion :
    ¬ (∀ P : Prop, NumericalReceipt P → P) := by
  intro promote
  exact promote False falseNumericalReceipt

theorem no_universal_source_promotion :
    ¬ (∀ P : Prop, SourceScopedClaim P → P) := by
  intro promote
  exact promote False falseSourceClaim

theorem no_universal_proposal_promotion :
    ¬ (∀ P : Prop, ProposalClaim P → P) := by
  intro promote
  exact promote False falseProposal

end EnvLean.ClaimAuthority

#print axioms EnvLean.ClaimAuthority.KernelClaim.holds
#print axioms EnvLean.ClaimAuthority.ReflectedClaim.holds
#print axioms EnvLean.ClaimAuthority.no_universal_external_exact_promotion
#print axioms EnvLean.ClaimAuthority.no_universal_finite_exhaustive_promotion
#print axioms EnvLean.ClaimAuthority.no_universal_numerical_promotion
#print axioms EnvLean.ClaimAuthority.no_universal_source_promotion
#print axioms EnvLean.ClaimAuthority.no_universal_proposal_promotion
