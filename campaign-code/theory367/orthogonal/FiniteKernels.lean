import Mathlib

namespace Theory367

/-- Only the final integer consequence of the supplied RR identity.
The geometric RR identity and integral-cycle antecedents are not formalized. -/
theorem supplied_rr_cycle_parity (s d c a chi : Int)
    (h : 12 * chi = s - 2 * c + 18 * a + 15 * d) :
    ∃ k : Int, s - d = 2 * k := by
  refine ⟨6 * chi + c - 9 * a - 8 * d, ?_⟩
  omega

/-- The chain-square behind the finite Nygaard reduction map. -/
theorem finite_cone_reduction (p a gap : Nat) :
    p ^ a * p ^ gap = p ^ (a + gap) := by
  exact (pow_add p a gap).symm

end Theory367
