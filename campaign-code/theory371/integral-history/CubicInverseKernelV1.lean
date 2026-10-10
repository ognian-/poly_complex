import Mathlib

namespace Theory371CubicInverse
noncomputable section

def c : ℝ := Real.sqrt 3
def a (x : ℝ) : ℝ := 3*c*x/2
def r (x : ℝ) : ℝ := Real.sqrt ((a x)^2+1)
def z (x : ℝ) : ℝ := a x+r x
def v (x : ℝ) : ℝ := Real.exp (Real.log (z x)/3)
def h (x : ℝ) : ℝ := (v x-(v x)⁻¹)/c

theorem c_pos : 0 < c := by exact Real.sqrt_pos.2 (by norm_num)
theorem c_sq : c^2=3 := by exact Real.sq_sqrt (by norm_num)
theorem r_sq (x : ℝ) : (r x)^2=(a x)^2+1 := by
  exact Real.sq_sqrt (by positivity)
theorem r_nonneg (x : ℝ) : 0 ≤ r x := Real.sqrt_nonneg _
theorem z_pos (x : ℝ) : 0 < z x := by
  have hs := r_sq x
  have hn := r_nonneg x
  unfold z
  by_contra hnz
  have hl : a x+r x ≤ 0 := le_of_not_gt hnz
  nlinarith

theorem v_pos (x : ℝ) : 0 < v x := Real.exp_pos _
theorem v_cube (x : ℝ) : (v x)^3=z x := by
  unfold v
  rw [← Real.exp_nat_mul]
  have hr : (3:ℝ)*(Real.log (z x)/3)=Real.log (z x) := by ring
  change Real.exp ((3:ℝ)*(Real.log (z x)/3))=z x
  rw [hr,Real.exp_log (z_pos x)]

theorem reciprocal_cube (x : ℝ) : ((v x)⁻¹)^3=r x-a x := by
  have hv : v x ≠ 0 := ne_of_gt (v_pos x)
  have he : (v x)^3*(r x-a x)=1 := by
    rw [v_cube,z]
    nlinarith [r_sq x]
  apply (mul_left_cancel₀ (pow_ne_zero 3 hv))
  rw [← mul_pow]
  simp [hv,he]

theorem cubic_identity (x : ℝ) : h x+(h x)^3=x := by
  have hc : c ≠ 0 := ne_of_gt c_pos
  have hv : v x ≠ 0 := ne_of_gt (v_pos x)
  have hc2 := c_sq
  have hc3 : c^3=3*c := by
    calc
      c^3=c*c^2 := by ring
      _=c*3 := by rw [hc2]
      _=3*c := by ring
  have cube_difference : (v x-(v x)⁻¹)^3+3*(v x-(v x)⁻¹)=2*a x := by
    calc
      _ = (v x)^3-((v x)⁻¹)^3 := by field_simp;ring
      _ = 2*a x := by rw [v_cube,reciprocal_cube,z];ring
  unfold h
  calc
    _ = ((v x-(v x)⁻¹)^3+3*(v x-(v x)⁻¹))/(3*c) := by
      rw [div_pow,hc3]
      field_simp
      ring
    _ = (2*a x)/(3*c) := by rw [cube_difference]
    _ = x := by unfold a;field_simp

end
end Theory371CubicInverse

#print axioms Theory371CubicInverse.z_pos
#print axioms Theory371CubicInverse.cubic_identity
