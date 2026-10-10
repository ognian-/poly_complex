import Mathlib

namespace Theory371FreshCubicReview

theorem dividedDifference_pos (a b : ℝ) : 0 < 1 + a^2 + a*b + b^2 := by
  nlinarith [sq_nonneg (a+b), sq_nonneg (a-b)]

theorem cubic_strictMono : StrictMono (fun a : ℝ => a+a^3) := by
  intro a b hab
  have hd : 0 < b-a := sub_pos.mpr hab
  have hp := mul_pos hd (dividedDifference_pos a b)
  nlinarith

theorem cubic_unique (a b : ℝ) (he : a+a^3=b+b^3) : a=b := by
  exact cubic_strictMono.injective he

theorem isotopy_denominator_pos (t y : ℝ) (ht : 0 ≤ t) : 0 < 1+3*t*y^2 := by
  have hs := sq_nonneg y
  have hp := mul_nonneg ht hs
  nlinarith

end Theory371FreshCubicReview

#print axioms Theory371FreshCubicReview.cubic_strictMono
#print axioms Theory371FreshCubicReview.cubic_unique
#print axioms Theory371FreshCubicReview.isotopy_denominator_pos
