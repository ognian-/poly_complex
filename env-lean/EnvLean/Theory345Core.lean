import Mathlib

/- Reusable kernels, not formal proofs of cellular native membership,
   sheaf/Chow realization, operator domains or spectral asymptotics. -/
namespace Theory345

theorem normalized_idempotent {R : Type*} [Ring R] (p : R)
    (h : (1-p)*p=0) : p*p=p := by
  rw [sub_mul, one_mul] at h
  exact (sub_eq_zero.mp h).symm

def alternating {R : Type*} [Ring R] (t : R) : ℕ → R
  | 0 => 0
  | n+1 => alternating t n + (-t)^n

theorem cyclic_telescoping {R : Type*} [CommRing R] (t : R) (n : ℕ) :
    (1+t)*alternating t n = 1-(-t)^n := by
  induction n with
  | zero => simp [alternating]
  | succ n ih =>
    rw [alternating, mul_add, ih, pow_succ]
    ring

theorem split_projector {R M N : Type*} [CommRing R]
    [AddCommGroup M] [AddCommGroup N] [Module R M] [Module R N]
    (i : M →ₗ[R] N) (r : N →ₗ[R] M) (h : r.comp i = LinearMap.id) :
    (i.comp r).comp (i.comp r) = i.comp r := by
  ext x
  have hx : r (i (r x)) = r x := congrArg (fun f : M →ₗ[R] M => f (r x)) h
  exact congrArg i hx

theorem cubical_degree2_pair_sign (a b c d : ℤ) :
    a*b*(-(c*d)) = -(a*b*c*d) := by ring

theorem divisor_top_not_positive :
    (2 * (-1 : ℤ) * (-1) = 2) ∧ ¬ (0 < (-1 : ℤ)) := by norm_num

theorem gradient_transport_recombination (e a b q : ℝ) :
    (e*b-2*a*e)+(q+(1-e)*b+2*a*e) = b+q := by ring

#print axioms normalized_idempotent
#print axioms cyclic_telescoping
#print axioms split_projector
#print axioms cubical_degree2_pair_sign
#print axioms divisor_top_not_positive
#print axioms gradient_transport_recombination
end Theory345
