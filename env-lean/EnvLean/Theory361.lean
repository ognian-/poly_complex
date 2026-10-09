import Mathlib

/- Small reusable kernels only. Actual manifolds, CP extension, Sobolev
   traces, clock integrals and geometric lattice maps remain written proofs. -/
namespace Theory361

theorem no_integer_third_inverse (k : ℤ) : 3*k ≠ 1 := by omega

theorem joint_clock_argument_strict (a b c : ℝ)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    1+c*(a+b) < (1+c*a)*(1+c*b) := by
  have h : 0 < c^2*a*b := mul_pos (mul_pos (sq_pos_of_pos hc) ha) hb
  nlinarith

theorem cell_quadratic_minorant (y l r : ℝ) (hlr : l < r) :
    (y < l ∨ r < y) → ((r-l)/2)^2 < (y-(l+r)/2)^2 := by
  intro h
  rcases h with h | h
  · have hp : 0 < (l-y)*(r-y) := mul_pos (by linarith) (by linarith)
    nlinarith
  · have hp : 0 < (y-l)*(y-r) := mul_pos (by linarith) (by linarith)
    nlinarith

theorem nonlinear_zero_preservation (f g : ℝ → ℝ)
    (hf : f 0=0) (hg : g 0=0) : (fun x => f x-g x) 0=0 := by
  simp [hf, hg]

#print axioms no_integer_third_inverse
#print axioms joint_clock_argument_strict
#print axioms cell_quadratic_minorant
#print axioms nonlinear_zero_preservation
end Theory361
