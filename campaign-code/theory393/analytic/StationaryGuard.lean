import Mathlib

namespace Theory393

-- The polynomial determinant used after clearing the three positive denominators.
theorem ordered_chart_coefficient_det (s t : ℝ) :
    (2*t*s^2 - 2*s*t^2) - ((s+t)*s^2 - 2*s*(s*t))
      + ((s+t)*t^2 - 2*t*(s*t)) = (t-s)^3 := by ring

-- A receiver-local negative support product rejects every positive ordered chart.
theorem positive_support_rejects_negative_product (s t p : ℝ)
    (hs : 0 < s) (ht : 0 < t) (hp : p < 0) (heq : p = s*t) : False := by
  have hst : 0 < s*t := mul_pos hs ht
  rw [heq] at hp
  linarith

-- Scalar polynomial shadow of the three-vector partial-transpose witness.
theorem entangled_witness_value :
    (3 - 6*(3/4 : ℚ))/27 = -1/18 := by norm_num

end Theory393
