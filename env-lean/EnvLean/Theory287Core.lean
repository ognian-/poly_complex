import Mathlib

/-! Reusable algebraic kernels only: no formal analytic or Hodge assertion. -/
namespace Theory287

theorem right_regular_powers_ne_zero {R : Type*} [MonoidWithZero R]
    [Nontrivial R] (c : R) (hc : Function.Injective (fun x : R => x*c)) :
    ∀ n : ℕ, c^n ≠ 0 := by
  intro n
  induction n with
  | zero => simp
  | succ n ih =>
    intro h
    rw [pow_succ] at h
    have he : c^n * c = (0 : R)*c := by simpa using h
    exact ih (hc he)

theorem third_resolvent_numerator (x t : ℝ) :
    x*(1+t*x/2)*(1+t*x/4)/3
      -2*x*(1+t*x)*(1+t*x/4)
      +8*x*(1+t*x)*(1+t*x/2)/3
      -x*(1+t*x)*(1+t*x/2)*(1+t*x/4)
      = -t^3*x^4/8 := by ring

theorem frame_two_entry_bound (a b η : ℝ)
    (ha : |a| ≤ η) (hb : |b| ≤ η) : |a+b| ≤ 2*η := by
  calc
    |a+b| ≤ |a|+|b| := abs_add_le _ _
    _ ≤ 2*η := by linarith

theorem shifted_transfer_solution (H P a : ℂ) (h : (a-1)*H=a*P)
    (ha : a≠1) : H=a*P/(a-1) := by
  apply (eq_div_iff (sub_ne_zero.mpr ha)).2
  simpa [mul_comm] using h

#print axioms right_regular_powers_ne_zero
#print axioms third_resolvent_numerator
#print axioms frame_two_entry_bound
#print axioms shifted_transfer_solution
end Theory287
