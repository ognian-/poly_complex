import Mathlib

namespace Theory305

/-- Curvature of an actual inverse. Existence of that inverse in the
completion is a separate written argument, not a formal denominator. -/
theorem inverse_commutator {R : Type*} [Ring R] (s c v : R)
    (hcv : c * v = 1) (hvc : v * c = 1) :
    s * v - v * s = -(v * (s * c - c * s) * v) := by
  calc
    s * v - v * s = v * c * s * v - v * s * c * v := by
      simp only [hvc, one_mul, mul_assoc, hcv, mul_one]
    _ = -(v * (s * c - c * s) * v) := by noncomm_ring

/-- The bounded-support moment inequality; no arbitrary Fujita comparison
or convergence theorem is smuggled into this finite algebraic kernel. -/
theorem first_second_moment {ι : Type*} (S : Finset ι) (t : ι → ℝ) :
    (∑ i ∈ S, t i) ^ 2 ≤ (S.card : ℝ) * ∑ i ∈ S, t i ^ 2 := by
  simpa using (Finset.sum_mul_sq_le_sq_mul_sq S (fun _ : ι => (1 : ℝ)) t)

def heisMul (g h : ℚ × ℚ × ℚ) : ℚ × ℚ × ℚ :=
  (g.1 + h.1, g.2.1 + h.2.1, g.2.2 + h.2.2 + g.1 * h.2.1)

def orderedMassey (g h : ℚ × ℚ × ℚ) : ℚ :=
  -g.1 * h.2.2 - g.1 * (g.1 - 1) / 2 * h.2.1

/-- The ordered two-cocycle identity, including the cup-square correction.
The topological K(pi,1) and period comparison remain written mathematics. -/
theorem ordered_massey_cocycle (g h k : ℚ × ℚ × ℚ) :
    orderedMassey h k - orderedMassey (heisMul g h) k +
      orderedMassey g (heisMul h k) - orderedMassey g h = 0 := by
  dsimp [orderedMassey, heisMul]
  ring

def heisScale (p q : ℚ) (g : ℚ × ℚ × ℚ) : ℚ × ℚ × ℚ :=
  (p * g.1, q * g.2.1, p * q * g.2.2)

/-- The precise correction required for scaling of the chosen ordered
representative. Its right side is a multiple of delta(-z)=A cup B. -/
theorem ordered_massey_scaling (p q : ℚ) (g h : ℚ × ℚ × ℚ) :
    orderedMassey (heisScale p q g) (heisScale p q h) -
      p ^ 2 * q * orderedMassey g h =
        q * (p - p ^ 2) / 2 * (g.1 * h.2.1) := by
  dsimp [orderedMassey, heisScale]
  ring

#print axioms inverse_commutator
#print axioms first_second_moment
#print axioms ordered_massey_cocycle
#print axioms ordered_massey_scaling
end Theory305
