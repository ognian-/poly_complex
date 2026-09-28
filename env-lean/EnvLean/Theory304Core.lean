import Mathlib

namespace Theory304

/-- The primitive-divisor inference after the geometric square bound has
been supplied. This does not formalize Voisin's geometric theorem. -/
theorem no_divisible_square (k q : ℚ) (hk : 2 ≤ k) (hq : q ≤ -12) :
    k ^ 2 * q ≠ -24 := by
  intro h
  have hk2 : 4 ≤ k ^ 2 := by nlinarith
  have hm : k ^ 2 * q ≤ 4 * q := by
    exact mul_le_mul_of_nonpos_right hk2 (by linarith)
  nlinarith

/-- An injective refinement retaining the full incoming boundary map
reflects and preserves boundary membership. No integral/torsion claim is
inferred from a rational instantiation. -/
theorem boundary_iff {K U V T : Type*} [Field K]
    [AddCommGroup U] [Module K U] [AddCommGroup V] [Module K V]
    [AddCommGroup T] [Module K T]
    (E : U →ₗ[K] V) (B : T →ₗ[K] V) (b : T →ₗ[K] U)
    (hE : Function.Injective E) (hB : E.comp b = B) (u : U) :
    (∃ t, B t = E u) ↔ (∃ t, b t = u) := by
  have hb (t : T) : E (b t) = B t := LinearMap.congr_fun hB t
  constructor
  · rintro ⟨t, ht⟩
    exact ⟨t, hE ((hb t).trans ht)⟩
  · rintro ⟨t, ht⟩
    exact ⟨t, (hb t).symm.trans (congrArg E ht)⟩

/-- The intertwining identity behind normalization of a moved quadratic
generator. Invertibility of the near-identity normalizer is a separate
nilpotent-ideal argument. -/
theorem quadratic_intertwiner {R : Type*} [Ring R]
    (u u' v : R) (hv : v * u = 1) (huv : u * v = 1)
    (hs : u' * u' = u * u) :
    u' * (1 + u' * v) = (1 + u' * v) * u := by
  calc
    u' * (1 + u' * v) = u' + (u' * u') * v := by noncomm_ring
    _ = u' + (u * u) * v := by rw [hs]
    _ = u' + u := by rw [mul_assoc, huv, mul_one]
    _ = (1 + u' * v) * u := by
      simp only [add_mul, one_mul, mul_assoc, hv, mul_one]
      exact add_comm _ _

/-- A near-identity element with cubic-zero displacement has a two-sided
finite geometric inverse; applicable to the quadratic lift normalizer. -/
theorem cubic_geometric_inverse {R : Type*} [Ring R] (r : R)
    (h : r ^ 3 = 0) :
    (1 + r) * (1 - r + r ^ 2) = 1 ∧
    (1 - r + r ^ 2) * (1 + r) = 1 := by
  constructor <;> calc
    _ = 1 + r ^ 3 := by noncomm_ring
    _ = 1 := by rw [h, add_zero]

#print axioms no_divisible_square
#print axioms boundary_iff
#print axioms quadratic_intertwiner
#print axioms cubic_geometric_inverse
end Theory304
