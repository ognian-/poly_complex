import Mathlib

set_option linter.style.header false

/-! # Reusable curved-receiver kernels for Theory227 -/

namespace EnvLean.CurvedReceiver227

variable {R V : Type*} [CommRing R] [AddCommGroup V] [Module R V]

/-- The universal doubled operator used to separate formal nilpotentization
from a native differential. -/
def nilpotentize (Q : V →ₗ[R] V) (p : V × V) : V × V :=
  (Q p.1 - Q (Q p.2), p.1 - Q p.2)

/-- The doubled operator squares to zero for every endomorphism `Q`; no
hypothesis that `Q²=0` is required. -/
theorem nilpotentize_square_zero (Q : V →ₗ[R] V) (p : V × V) :
    nilpotentize Q (nilpotentize Q p) = (0, 0) := by
  rcases p with ⟨x, y⟩
  simp [nilpotentize, map_sub]

structure LeakageProfile where
  domainDim : ℕ
  codomainDim : ℕ
  rank : ℕ

def fullOrbitLeakage : LeakageProfile := ⟨51, 144, 39⟩

def kernelDim (p : LeakageProfile) : ℕ := p.domainDim - p.rank
def cokernelDim (p : LeakageProfile) : ℕ := p.codomainDim - p.rank
def completedSquareDim (p : LeakageProfile) : ℕ :=
  p.domainDim + p.codomainDim - p.rank

theorem full_orbit_leakage_balance :
    kernelDim fullOrbitLeakage = 12 ∧
    cokernelDim fullOrbitLeakage = 105 ∧
    completedSquareDim fullOrbitLeakage = 156 := by
  decide

/-- The endpoint rank mismatch is enough to reject the claim that the two
recorded energies are the two Gram operators of one finite-rank map. -/
theorem endpoint_rank_separator : (6 : ℕ) ≠ 4 := by decide

/-- A map from a six-dimensional correction block to a four-dimensional one
cannot have rank six; this is the arithmetic core of the cap-cup obstruction. -/
theorem six_into_four_obstruction {r : ℕ} (hTarget : r ≤ 4) : r ≠ 6 := by
  omega

end EnvLean.CurvedReceiver227

#print axioms EnvLean.CurvedReceiver227.nilpotentize_square_zero
#print axioms EnvLean.CurvedReceiver227.full_orbit_leakage_balance
#print axioms EnvLean.CurvedReceiver227.six_into_four_obstruction
