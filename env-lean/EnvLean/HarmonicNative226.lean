import Mathlib

set_option linter.style.header false

/-! # Native-retraction and minimal-factor kernels for Theory226 -/

namespace EnvLean.HarmonicNative226

variable {R V W : Type*} [Field R]
  [AddCommGroup V] [Module R V] [AddCommGroup W] [Module R W]

/-- A projector natural for `N` forces the image under `N` of every fixed
target vector to be fixed by the source projector.  This is the abstract core
of the bounded native-harmonic no-go theorem. -/
theorem naturality_forces_fixed
    (P : V →ₗ[R] V) (Q : W →ₗ[R] W) (N : W →ₗ[R] V)
    (hNat : P.comp N = N.comp Q) {w : W} (hw : Q w = w) :
    P (N w) = N w := by
  have h := LinearMap.congr_fun hNat w
  simpa [LinearMap.comp_apply, hw] using h

/-- One witnessed leakage vector refutes a natural retraction onto the named
source submodule. -/
theorem no_natural_retraction_of_leakage
    (H : Submodule R V) (P : V →ₗ[R] V) (Q : W →ₗ[R] W) (N : W →ₗ[R] V)
    (hImage : ∀ v, P v = v → v ∈ H)
    {w : W} (hw : Q w = w) (hLeak : N w ∉ H) :
    P.comp N ≠ N.comp Q := by
  intro hNat
  exact hLeak (hImage (N w) (naturality_forces_fixed P Q N hNat hw))

structure LeakageProfile where
  domainDim : ℕ
  codomainDim : ℕ
  rank : ℕ

def boundedLeakage : LeakageProfile := ⟨51, 42, 37⟩

def kernelDim (p : LeakageProfile) : ℕ := p.domainDim - p.rank
def cokernelDim (p : LeakageProfile) : ℕ := p.codomainDim - p.rank

theorem bounded_leakage_balance :
    kernelDim boundedLeakage = 14 ∧
    cokernelDim boundedLeakage = 5 ∧
    (boundedLeakage.domainDim : ℤ) - boundedLeakage.codomainDim = 9 := by
  decide

/-- The elementary dimension consequence used by every factorization of the
rank-37 leakage map.  The premise is supplied by the ordinary rank inequality. -/
theorem correction_carrier_at_least_37 {k : ℕ} (h : 37 ≤ k) : ¬ k < 37 := by
  omega

end EnvLean.HarmonicNative226

#print axioms EnvLean.HarmonicNative226.naturality_forces_fixed
#print axioms EnvLean.HarmonicNative226.no_natural_retraction_of_leakage
#print axioms EnvLean.HarmonicNative226.bounded_leakage_balance
