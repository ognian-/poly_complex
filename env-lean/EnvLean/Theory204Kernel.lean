import EnvLean.RootedPathCertificate
import EnvLean.AdjoinedQuiverSpine
import EnvLean.NativeK7TL6
import EnvLean.ReflectedClaimManifest
import EnvLean.LaurentCyclicAction
import EnvLean.FiniteTLClients
import EnvLean.K7TwoCellLift

set_option linter.style.header false

/-!
# Theory204 formal-kernel barrel

This barrel activates every formal module produced in Theory204.  It records
only statements whose proofs are in Lean: the explicit K7/TL6 one-skeleton
certificate, the authority-safe reflected claim, two-sided cyclic Laurent
action, finite noncrossing/TL clients, and the abstract native two-cell lift
criterion.  The 300-face integral lift through 780 TL diamonds remains an
independently reconstructed exact finite computation rather than being
silently promoted to kernel authority.
-/

namespace EnvLean.Theory204Kernel

/-- The six formal lanes activated by the Theory204 campaign. -/
inductive Lane where
  | nativeGraph
  | proofAuthority
  | cyclicLaurent
  | finiteTL
  | twoCellLift
  | integration
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.nativeGraph, .proofAuthority, .cyclicLaurent, .finiteTL, .twoCellLift,
    .integration]

theorem lanes_length : lanes.length = 6 :=
  rfl

/-- The old cardinality-only graph receipt is now discharged by actual finite
carriers and a native rooted-path certificate. -/
theorem native_graph_bundle :
    Fintype.card NativeK7TL6.Vertex = 132 ∧
      Fintype.card NativeK7TL6.CommonEdge = 210 ∧
      Fintype.card NativeK7TL6.K7Edge = 330 ∧
      Fintype.card NativeK7TL6.TL6Edge = 476 :=
  NativeK7TL6.native_cardinalities

/-- Reflection authority and dependency invalidation remain compatible: a
kernel-reflected client proves its proposition, while a changed fingerprint
invalidates the dependency record. -/
theorem authority_roundtrip_bundle :
    (2 : Nat) + 3 = 5 ∧
      ReflectedClaimManifest.dependencyValid "old" "new" = false := by
  exact ⟨ReflectedClaimManifest.finiteArithmeticHolds,
    ReflectedClaimManifest.changed_dependency_invalid (by decide)⟩

/-- The finite TL client simultaneously retains the native Catalan carrier,
rotation coherence, and a deliberately lossy closure observer. -/
theorem finite_tl_bundle :
    Fintype.card FiniteTLClients.TL6Basis = 5 ∧
      (∀ basis, FiniteTLClients.iterateRotate6 6 basis = basis) ∧
      ¬ Function.Injective FiniteTLClients.closureLoops6 := by
  exact ⟨FiniteTLClients.tl6_card,
    FiniteTLClients.rotate6_period,
    FiniteTLClients.closureLoops6_not_injective⟩

/-- Observer-zero does not manufacture a receiver-native filler. -/
theorem native_filler_separation :
    ∃ (boundary₁ boundary₂ : ℚ →ₗ[ℚ] ℚ) (cycle : ℚ),
      boundary₁ cycle = 0 ∧ ¬ ∃ tube, boundary₂ tube = cycle :=
  K7TwoCellLift.cycle_without_native_filler

end EnvLean.Theory204Kernel

#print axioms EnvLean.Theory204Kernel.native_graph_bundle
#print axioms EnvLean.Theory204Kernel.authority_roundtrip_bundle
#print axioms EnvLean.Theory204Kernel.finite_tl_bundle
#print axioms EnvLean.Theory204Kernel.native_filler_separation
