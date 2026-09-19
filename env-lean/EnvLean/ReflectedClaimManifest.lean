import EnvLean.ClaimAuthority

set_option linter.style.header false

/-!
# Executable reflected-claim manifests

The formal half of the Theory 204 atlas/Lean round trip.  A manifest row is a
transport object, not a proof: kernel authority is recovered only by resolving
its declaration in the checked Lean environment.  The finite client below is
itself a genuine `ReflectedClaim`, so the exported declaration has a proof
term while the wire row merely records its address.
-/

namespace EnvLean.ReflectedClaimManifest

open EnvLean.ClaimAuthority

/-- Stable address and dependency fingerprints for one exported declaration. -/
structure ManifestRow where
  declaration : String
  moduleName : String
  propositionFingerprint : String
  sourceFingerprint : String
  dependencyFingerprints : List (String × String)
  deriving DecidableEq, Repr

/-- The deliberately boring wire representation makes serialization loss
visible and keeps the logical boundary independent of a JSON library. -/
abbrev WireRow := String × String × String × String × List (String × String)

def ManifestRow.toWire (row : ManifestRow) : WireRow :=
  (row.declaration, row.moduleName, row.propositionFingerprint,
    row.sourceFingerprint, row.dependencyFingerprints)

def ManifestRow.ofWire (row : WireRow) : ManifestRow :=
  { declaration := row.1
    moduleName := row.2.1
    propositionFingerprint := row.2.2.1
    sourceFingerprint := row.2.2.2.1
    dependencyFingerprints := row.2.2.2.2 }

theorem manifest_wire_roundTrip (row : ManifestRow) :
    ManifestRow.ofWire row.toWire = row := by
  cases row
  rfl

/-- A dependency is live only at the exact fingerprint recorded by the
manifest.  There is intentionally no fallback based on names alone. -/
def dependencyValid (recorded current : String) : Bool := recorded == current

theorem changed_dependency_invalid {recorded current : String}
    (changed : recorded ≠ current) :
    dependencyValid recorded current = false := by
  simp [dependencyValid, changed]

theorem unchanged_dependency_valid (fingerprint : String) :
    dependencyValid fingerprint fingerprint = true := by
  simp [dependencyValid]

def arithmeticProvenance : ClaimProvenance :=
  { label := "theory204-finite-arithmetic-reflection"
    carrier := "Nat"
    convention := "kernel decide"
    artifact := "EnvLean.ReflectedClaimManifest"
    digest := "resolved-by-environment-export" }

/-- A small end-to-end reflected client.  Its purpose is to test authority
transport, not to advertise a difficult arithmetic theorem. -/
def finiteArithmeticReflection : ReflectedClaim ((2 : Nat) + 3 = 5) where
  provenance := arithmeticProvenance
  scope := "finite round-trip client"
  accepted := by decide

theorem finiteArithmeticHolds : (2 : Nat) + 3 = 5 :=
  finiteArithmeticReflection.holds

/-- An external annotation can be serialized in the same transport layer but
still cannot be eliminated to its indexed proposition. -/
def externalTransportControl : ExternalExactReceipt ((2 : Nat) + 3 = 5) :=
  { provenance := arithmeticProvenance
    scope := "metadata-only hostile"
    checker := "external"
    independentReconstruction := true
    transcriptDigest := "not-kernel-authority" }

end EnvLean.ReflectedClaimManifest

