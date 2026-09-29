import Mathlib

/-! Small reusable algebraic kernels. No claim to formalize geometric
flatness, analytic domains, Hodge theory, or smooth de Rham realization. -/
namespace Theory321

theorem saturation_syzygy (w t a b : ℚ) :
    b * ((w-t)*a) - a*(w*b) = -t*(a*b) := by ring

theorem central_pair_identity (w a b : ℚ) :
    b*(w*a)-a*(w*b)=0 := by ring

theorem gaussian_norm (a b c d : ℚ) :
    (a*c-b*d)^2+(a*d+b*c)^2=(a^2+b^2)*(c^2+d^2) := by ring

theorem gaussian_associativity (a b c d e f : ℚ) :
    (a*c-b*d)*e-(a*d+b*c)*f = a*(c*e-d*f)-b*(c*f+d*e) := by ring

theorem spectral_mass (alpha : ℚ) (r k : ℕ) (hk : k ≤ r) :
    alpha*(k:ℚ)+alpha*((r-k:ℕ):ℚ)=alpha*(r:ℚ) := by
  rw [Nat.cast_sub hk]; ring

theorem trace_atom_loss (diff alpha rank : ℚ) :
    (diff+alpha*rank)-diff=alpha*rank := by ring

theorem reciprocal_fold (s : ℚ) :
    ((s-1/s)^2/2 : ℚ) = ((1/s-s)^2/2 : ℚ) := by ring

theorem metric_positive_at_fold (h22 h23 h33 : ℚ)
    (h : 0 < h22+2*h23+h33) : 0 < (h22+2*h23+h33)/8 := by linarith

#print axioms saturation_syzygy
#print axioms central_pair_identity
#print axioms gaussian_norm
#print axioms gaussian_associativity
#print axioms spectral_mass
#print axioms trace_atom_loss
#print axioms reciprocal_fold
#print axioms metric_positive_at_fold
end Theory321
