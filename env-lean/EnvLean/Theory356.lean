import EnvLean.SafeEMLCompiler

/-! Local affine/prefix kernels only; no Navier-Stokes or Hodge theorem. -/
namespace Theory356
open EnvLean.DimensionalEquational.SafeEMLCompiler
open EnvLean.DimensionalEquational.SafeEMLCompiler.EMLTerm
set_option autoImplicit false
noncomputable section

def two : EMLTerm 3 := A .one .one
def four : EMLTerm 3 := A two two
def five : EMLTerm 3 := A four .one
def first : EMLTerm 3 := A (M_opt five (.var 0)) (N .one)
def third : EMLTerm 3 := M_opt (A (.var 2) .one) (R five)

theorem eval_five (v : Fin 3 → ℝ) : eval v five = 5 := by
  norm_num [five, four, two, eval_A, eval]

theorem dom_five (v : Fin 3 → ℝ) : Dom v five := by
  simp [five, four, two, dom_A_iff, Dom]

theorem first_domain (v : Fin 3 → ℝ) : Dom v first := by
  simp [first, dom_A_iff, dom_M_opt_iff, dom_N_iff, dom_five, Dom]

theorem first_affine (v : Fin 3 → ℝ) : eval v first = 5 * v 0 - 1 := by
  simp [first, eval_A, eval_M_opt, eval_five, eval_N, eval]
  ring

theorem third_domain (v : Fin 3 → ℝ) : Dom v third := by
  simp [third, dom_M_opt_iff, dom_A_iff, dom_R_iff, dom_five, eval_five, Dom]

theorem third_affine (v : Fin 3 → ℝ) : eval v third = (v 2 + 1) / 5 := by
  have positive : 0 < eval v five := by rw [eval_five]; norm_num
  rw [third, eval_M_opt, eval_A, eval_R v five positive, eval_five]
  simp [eval]
  ring

def prefixPoint (r e : ℝ) (n : ℕ) (z : ℝ) : ℝ := e + r ^ n * z
def replacement (r eu ev : ℝ) (u v : ℕ) (x : ℝ) : ℝ :=
  ev + (r ^ v / r ^ u) * (x - eu)

theorem replacement_on_every_tail (r eu ev z : ℝ) (u v : ℕ) (hr : r ≠ 0) :
    replacement r eu ev u v (prefixPoint r eu u z) = prefixPoint r ev v z := by
  unfold replacement prefixPoint
  have hu : r ^ u ≠ 0 := pow_ne_zero _ hr
  field_simp
  ring

theorem replacement_inverse (r eu ev x : ℝ) (u v : ℕ) (hr : r ≠ 0) :
    replacement r ev eu v u (replacement r eu ev u v x) = x := by
  unfold replacement
  have hu : r ^ u ≠ 0 := pow_ne_zero _ hr
  have hv : r ^ v ≠ 0 := pow_ne_zero _ hr
  field_simp
  ring

#print axioms first_affine
#print axioms third_affine
#print axioms replacement_on_every_tail
#print axioms replacement_inverse
end
end Theory356
