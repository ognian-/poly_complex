import Mathlib

/- These reusable algebraic kernels do not formalize projective smoothness,
semialgebraic fundamental chains, meromorphic integration or metric gluing. -/
namespace Theory329

theorem scroll_comparison_inverse (a b : ℚ) :
    (7*(3*a+3*b)-3*(3*a+7*b))/12=a ∧
    (-3*(3*a+3*b)+3*(3*a+7*b))/12=b := by
  constructor <;> ring

theorem scroll_gram_nonsingular : (3:ℚ)*7-3*3=12 := by norm_num

theorem scroll_normal_chern : (6:ℚ)*3+3*(-5)+8-4=7 := by norm_num

theorem primitive_scroll_square : (7:ℚ)-2*3+3=4 := by norm_num

theorem marked_cap_orientation : (-1:ℤ)*(-1)=1 := by norm_num

theorem fracture_kernel {A : Type*} [AddGroup A] (r v : A)
    (h : r-v=0) : r=v := sub_eq_zero.mp h

theorem inverse_contracts {A : Type*} (x inv : A → A)
    (h : ∀ a, x (inv a)=a) (a : A) : x (inv a)=a := h a

theorem boundary_homotopy_kernel {A : Type*} [AddCommGroup A]
    (d : A →+ A) (a b h : A) (eq : d h=a-b) : a=b+d h := by
  rw [eq]
  abel

end Theory329
#print axioms Theory329.scroll_comparison_inverse
#print axioms Theory329.scroll_gram_nonsingular
#print axioms Theory329.scroll_normal_chern
#print axioms Theory329.primitive_scroll_square
#print axioms Theory329.marked_cap_orientation
#print axioms Theory329.fracture_kernel
#print axioms Theory329.inverse_contracts
#print axioms Theory329.boundary_homotopy_kernel
