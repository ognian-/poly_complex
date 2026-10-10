import Mathlib

namespace Theory370RealEML
noncomputable section

def S (x y : ℝ) : ℝ := Real.exp x - Real.log y
def E (x : ℝ) : ℝ := S x 1
def zero : ℝ := S 1 (E (E 1))
def C (x : ℝ) : ℝ := S zero (E x)
def L (x : ℝ) : ℝ := C (S zero x)
def T (p x : ℝ) : ℝ := S (L p) (E x)
def a : ℝ := S 1 (E 1)
def minusOne (x : ℝ) : ℝ := T a (T (E 1) x)
def neg (x : ℝ) : ℝ := minusOne (C x)
def u (x : ℝ) : ℝ := S x (E x)
def difference (x y : ℝ) : ℝ := S x (E (T (u x) (neg y)))
def addition (x y : ℝ) : ℝ := difference x (neg y)

theorem E_eq (x : ℝ) : E x = Real.exp x := by simp [E,S]
theorem E_pos (x : ℝ) : 0 < E x := by rw [E_eq]; exact Real.exp_pos x
theorem zero_eq : zero = 0 := by simp [zero,S,E_eq]
theorem C_eq (x : ℝ) : C x = 1-x := by simp [C,S,zero_eq,E_eq]
theorem L_eq (x : ℝ) : L x = Real.log x := by rw [L,C_eq]; simp [S,zero_eq]
theorem T_eq (p x : ℝ) (hp : 0 < p) : T p x = p-x := by
  simp [T,S,L_eq,E_eq,Real.exp_log hp]
theorem a_eq : a = Real.exp 1 - 1 := by simp [a,S,E_eq]
theorem a_pos : 0 < a := by
  rw [a_eq]
  have h := Real.add_one_le_exp (1 : ℝ)
  linarith
theorem minusOne_eq (x : ℝ) : minusOne x = x-1 := by
  rw [minusOne,T_eq _ _ a_pos,T_eq _ _ (E_pos 1),a_eq,E_eq]
  ring
theorem neg_eq (x : ℝ) : neg x = -x := by rw [neg,minusOne_eq,C_eq];ring
theorem u_eq (x : ℝ) : u x = Real.exp x-x := by simp [u,S,E_eq]
theorem u_ge_one (x : ℝ) : 1 ≤ u x := by
  rw [u_eq]
  have h := Real.add_one_le_exp x
  linarith
theorem u_pos (x : ℝ) : 0 < u x := lt_of_lt_of_le (by norm_num) (u_ge_one x)
theorem difference_eq (x y : ℝ) : difference x y = x-y := by
  rw [difference,T_eq _ _ (u_pos x),neg_eq]
  simp [S,E_eq,u_eq]
  ring
theorem addition_eq (x y : ℝ) : addition x y = x+y := by
  rw [addition,difference_eq,neg_eq];ring

def two : ℝ := addition 1 1
def positiveProduct (p q : ℝ) : ℝ := E (addition (L p) (L q))
def square (x : ℝ) : ℝ :=
  difference (addition (positiveProduct (E x) (E x)) (positiveProduct (u x) (u x)))
    (positiveProduct two (positiveProduct (E x) (u x)))
def half : ℝ := E (neg (L two))
def scalePositive (x c : ℝ) : ℝ :=
  difference (positiveProduct (E x) c) (positiveProduct (u x) c)
def multiplication (x y : ℝ) : ℝ :=
  scalePositive (difference (difference (square (addition x y)) (square x)) (square y)) half
def reciprocal (x : ℝ) : ℝ := scalePositive x (E (neg (L (square x))))

theorem two_eq : two = 2 := by norm_num [two,addition_eq]
theorem two_pos : 0 < two := by rw [two_eq];norm_num
theorem positiveProduct_eq (p q : ℝ) (hp : 0 < p) (hq : 0 < q) :
    positiveProduct p q = p*q := by
  rw [positiveProduct,E_eq,addition_eq,L_eq,L_eq,Real.exp_add,
    Real.exp_log hp,Real.exp_log hq]
theorem positiveProduct_pos (p q : ℝ) (hp : 0 < p) (hq : 0 < q) :
    0 < positiveProduct p q := by rw [positiveProduct_eq p q hp hq];exact mul_pos hp hq
theorem square_eq (x : ℝ) : square x = x^2 := by
  rw [square,difference_eq,addition_eq,
    positiveProduct_eq _ _ (E_pos x) (E_pos x),
    positiveProduct_eq _ _ (u_pos x) (u_pos x),
    positiveProduct_eq _ _ two_pos (positiveProduct_pos _ _ (E_pos x) (u_pos x)),
    positiveProduct_eq _ _ (E_pos x) (u_pos x),two_eq,E_eq,u_eq]
  ring
theorem half_eq : half = (1/2 : ℝ) := by
  rw [half,E_eq,neg_eq,L_eq,two_eq,Real.exp_neg,Real.exp_log (by norm_num : (0:ℝ)<2)]
  norm_num
theorem half_pos : 0 < half := by rw [half_eq];norm_num
theorem scalePositive_eq (x c : ℝ) (hc : 0 < c) : scalePositive x c = x*c := by
  rw [scalePositive,difference_eq,
    positiveProduct_eq _ _ (E_pos x) hc,
    positiveProduct_eq _ _ (u_pos x) hc,E_eq,u_eq]
  ring
theorem multiplication_eq (x y : ℝ) : multiplication x y = x*y := by
  rw [multiplication,scalePositive_eq _ _ half_pos,difference_eq,difference_eq,
    square_eq,square_eq,square_eq,addition_eq,half_eq]
  ring
theorem square_pos (x : ℝ) (hx : x ≠ 0) : 0 < square x := by
  rw [square_eq];exact sq_pos_of_ne_zero hx
theorem reciprocal_eq (x : ℝ) (hx : x ≠ 0) : reciprocal x = x⁻¹ := by
  rw [reciprocal,scalePositive_eq _ _ (E_pos _),E_eq,neg_eq,L_eq,
    Real.exp_neg,Real.exp_log (square_pos x hx),square_eq]
  field_simp

end
end Theory370RealEML

#print axioms Theory370RealEML.u_pos
#print axioms Theory370RealEML.difference_eq
#print axioms Theory370RealEML.multiplication_eq
#print axioms Theory370RealEML.reciprocal_eq
