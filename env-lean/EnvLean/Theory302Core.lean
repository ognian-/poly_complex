import Mathlib
namespace Theory302

/-- Exact cancellation responsible for weak-probe ill conditioning. -/
theorem weak_probe_residual (a e c : ℝ) (h : 2+e*c ≠ 0) :
    a/(2+e*c)-a/2 = -e*c*a/(2*(2+e*c)) := by
  field_simp
  <;> ring

/-- A quartic skew pair preserves the defining hypersurface exactly. -/
theorem skew_pair_preserves (f g p q t : ℝ) :
    (f+t*q)*p+(g-t*p)*q=f*p+g*q := by ring

/-- Positive denominator guards transfer an upper interval bound. -/
theorem positive_ratio_upper (x b u : ℝ) (hb : 0 < b) (h : x ≤ u*b) :
    x/b ≤ u := (div_le_iff₀ hb).2 h

/-- A native nonzero leading term cannot vanish in a faithful quotient. -/
theorem injective_nonzero {A B : Type*} [Zero A] [Zero B]
    (f : A → B) (hf : Function.Injective f) (hz : f 0=0)
    (x : A) (hx : x ≠ 0) : f x ≠ 0 := by
  intro h
  apply hx
  apply hf
  simpa [hz] using h

#print axioms weak_probe_residual
#print axioms skew_pair_preserves
#print axioms positive_ratio_upper
#print axioms injective_nonzero
end Theory302
