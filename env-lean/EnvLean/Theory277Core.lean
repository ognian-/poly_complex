import Mathlib.Tactic
import Mathlib.Algebra.Ring.GeomSum

/-! Reusable nilpotent localization and collision-wall kernels only.
No native solid-category, Chow, Mellin integral or asymptotic formalization. -/
namespace Theory277
open Finset

theorem nilpotent_geometric_inverse {R : Type*} [Ring R]
    (x : R) (n : ℕ) (h : x ^ n = 0) :
    (∑ i ∈ range n, x ^ i) * (1-x) = 1 := by
  rw [geom_sum_mul_neg, h, sub_zero]

theorem nilpotent_bezout_denominator {R : Type*} [CommRing R]
    (a b r s z : R) (n : ℕ) (bezout : r*a+s*b=1)
    (nilpotent : (r*(a-b*z))^n=0) :
    b*((r*z+s)*(∑ i ∈ range n, (r*(a-b*z))^i))=1 := by
  have he : b*(r*z+s)=1-r*(a-b*z) := by
    calc
      b*(r*z+s) = (r*a+s*b)-r*(a-b*z) := by ring
      _ = 1-r*(a-b*z) := by rw [bezout]
  calc
    b*((r*z+s)*(∑ i ∈ range n, (r*(a-b*z))^i)) =
        (∑ i ∈ range n, (r*(a-b*z))^i)*(b*(r*z+s)) := by ring
    _ = 1 := by rw [he]; exact nilpotent_geometric_inverse _ _ nilpotent

theorem critical_weight_is_unique (a b c : ℝ) (hb : 0<b) (hc : 0<c)
    (wall : 2*a=a+b+c) : b<a ∧ c<a := by
  constructor <;> linarith

#print axioms nilpotent_geometric_inverse
#print axioms nilpotent_bezout_denominator
#print axioms critical_weight_is_unique
end Theory277
