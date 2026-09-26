import Mathlib.Tactic

/-! General sequence and correspondence kernels, not a formalization of
the native solid category, elliptic geometry, or analytic convergence. -/
namespace Theory275

def left {V : Type*} (x : ℕ → V) : ℕ → V := fun n => x (n + 1)
def right {V : Type*} [Zero V] (x : ℕ → V) : ℕ → V
  | 0 => 0
  | n + 1 => x n

theorem left_right {V : Type*} [Zero V] (x : ℕ → V) :
    left (right x) = x := by
  funext n
  rfl

theorem right_left_defect {V : Type*} [AddGroup V] (x : ℕ → V) :
    right (left x) = fun n => x n - if n = 0 then x 0 else 0 := by
  funext n
  cases n with
  | zero => simp [right]
  | succ n => simp [right, left]

theorem quotient_shift_inverse {V W : Type*} [AddCommGroup V]
    [AddCommGroup W] (q : (ℕ → V) →+ W)
    (kills : ∀ v : V, q (fun n => if n = 0 then v else 0) = 0)
    (x : ℕ → V) : q (right (left x)) = q x := by
  rw [right_left_defect]
  change q (x - (fun n => if n = 0 then x 0 else 0)) = q x
  rw [map_sub, kills, sub_zero]

variable {E T C : Type*} [AddCommGroup E] [Module ℚ E]
  [AddCommGroup T] [Module ℚ T] [AddCommGroup C] [Module ℚ C]

theorem correspondence_response (f : E →ₗ[ℚ] T) (ft : T →ₗ[ℚ] E)
    (g : E →ₗ[ℚ] C) (gt : C →ₗ[ℚ] E) (a b : ℚ)
    (hf : ∀ x, ft (f x) = a • x) (hg : ∀ x, gt (g x) = b • x)
    (x : E) : f (gt (g (ft (f x)))) = (a * b) • f x := by
  simp only [hf, hg, map_smul, smul_smul]

#print axioms left_right
#print axioms right_left_defect
#print axioms quotient_shift_inverse
#print axioms correspondence_response
end Theory275
