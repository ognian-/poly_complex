import Mathlib

namespace Theory356SevenReader

noncomputable section

def prefixPoint (r e : ℝ) (n : ℕ) (z : ℝ) : ℝ := e + r ^ n * z

def replacement (r eu ev : ℝ) (u v : ℕ) (x : ℝ) : ℝ :=
  ev + (r ^ v / r ^ u) * (x - eu)

theorem replacement_on_every_tail (r eu ev z : ℝ) (u v : ℕ) (hr : r ≠ 0) :
    replacement r eu ev u v (prefixPoint r eu u z) = prefixPoint r ev v z := by
  unfold replacement prefixPoint
  have hu : r ^ u ≠ 0 := pow_ne_zero _ hr
  field_simp
  ring

theorem replacement_inverse_on_every_point (r eu ev x : ℝ) (u v : ℕ) (hr : r ≠ 0) :
    replacement r ev eu v u (replacement r eu ev u v x) = x := by
  unfold replacement
  have hu : r ^ u ≠ 0 := pow_ne_zero _ hr
  have hv : r ^ v ≠ 0 := pow_ne_zero _ hr
  field_simp
  ring

theorem retained_label_tail_injective {I T O : Type*} (label : I → O)
    (h : Function.Injective label) :
    Function.Injective (fun p : I × T => (label p.1, p.2)) := by
  intro a b he
  apply Prod.ext
  · exact h (congrArg (fun p : O × T => p.1) he)
  · exact congrArg (fun p : O × T => p.2) he

end

end Theory356SevenReader
