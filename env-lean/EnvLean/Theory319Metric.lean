import Mathlib

/-! Stable algebraic kernel only: not the analytic local-box theorem or an
algebraicity proof for hyper-Kähler cycles. -/
namespace Theory319Metric
noncomputable def jet (m a b : ℝ) : ℝ :=
  (m*((-a+b+1)^2+(-a-3*b-1)^2)+(2*a+1)^2)/2

theorem weighted_sos (m a b : ℝ) :
    (5+2*m)*jet m a b-4*m =
    (m*((-a+b+1)-3*(-a-3*b-1))^2+
      (2*m*(-a+b+1)-3*(2*a+1))^2+
      (2*m*(-a-3*b-1)-(2*a+1))^2)/4 := by
  unfold jet
  ring

theorem weighted_bound (m a b : ℝ) (hm : 0 ≤ m) :
    4*m ≤ (5+2*m)*jet m a b := by
  have h := weighted_sos m a b
  have h1 := mul_nonneg hm (sq_nonneg ((-a+b+1)-3*(-a-3*b-1)))
  have h2 := sq_nonneg (2*m*(-a+b+1)-3*(2*a+1))
  have h3 := sq_nonneg (2*m*(-a-3*b-1)-(2*a+1))
  linarith

theorem zero_stratum (a b : ℝ) : jet 0 a b = (2*a+1)^2/2 := by
  unfold jet
  ring

theorem chern_twist (a b h m : ℚ) :
    (a+m*h)*(b+m*h)-m*h*(a+b)-(m*h)^2 = a*b := by ring

#print axioms weighted_sos
#print axioms weighted_bound
#print axioms zero_stratum
#print axioms chern_twist
end Theory319Metric
