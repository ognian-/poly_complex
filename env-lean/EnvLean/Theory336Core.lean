import Mathlib

/- Stable algebraic kernels; topology, spectral domains and currents remain written proofs. -/
namespace Theory336

theorem producer_difference {M : Type*} [AddCommGroup M]
    (u v w z q : M) (hu : u + w = q) (hv : v + z = q) :
    v - u = w - z := by
  have h : u + w = v + z := hu.trans hv.symm
  calc
    v-u = (v+z)-u-z := by abel
    _ = (u+w)-u-z := by rw [← h]
    _ = w-z := by abel

theorem weighted_box_bound (a b n m r : ℕ) (hn : n ≤ r) (hm : m ≤ r) :
    a*n + b*m ≤ (a+b)*r := by
  calc
    a*n + b*m ≤ a*r + b*r := Nat.add_le_add (Nat.mul_le_mul_left a hn) (Nat.mul_le_mul_left b hm)
    _ = (a+b)*r := by ring

theorem two_factor_escape_inside_projection (r : ℕ) :
    2*r+1 ≤ 3*r ↔ 1 ≤ r := by omega

theorem positive_power_inverse (lam f : ℝ) (n : ℕ) (h : 0 < lam) :
    lam^n * (f / lam^n) = f := by
  have hn : lam^n ≠ 0 := pow_ne_zero n (ne_of_gt h)
  field_simp

end Theory336
#print axioms Theory336.producer_difference
#print axioms Theory336.weighted_box_bound
#print axioms Theory336.two_factor_escape_inside_projection
#print axioms Theory336.positive_power_inverse
