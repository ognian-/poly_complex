import Mathlib

/-!
An exact original-signature term gives six times a product. Rational
operations below use a changed, two-register receiver interpreted externally
as a quotient. They do not provide a scalar division constructor, an encoder,
a global differential equation, or an original-language multiplication term.
-/

namespace Theory383ProjectiveEML

def cubic {R : Type*} [CommRing R] (x : R) : R := x ^ 3 + x + 1

def mixed {R : Type*} [CommRing R] (x y : R) : R :=
  cubic (x + y + 1) - cubic (x + y) - cubic (x + 1) + cubic x -
  cubic (y + 1) + cubic y + cubic 1 - cubic 0

theorem mixed_eq {R : Type*} [CommRing R] (x y : R) :
    mixed x y = 6 * x * y := by
  simp only [mixed, cubic]
  ring

def pairValue {K : Type*} [Field K] (n d : K) : K := n / d

theorem denominator_nonzero {K : Type*} [Field K]
    (six : (6 : K) ≠ 0) {d v : K} (hd : d ≠ 0) (hv : v ≠ 0) :
    mixed d v ≠ 0 := by
  rw [mixed_eq]
  exact mul_ne_zero (mul_ne_zero six hd) hv

theorem projective_add {K : Type*} [Field K]
    (six : (6 : K) ≠ 0) (n u : K) {d v : K}
    (hd : d ≠ 0) (hv : v ≠ 0) :
    pairValue (mixed n v + mixed u d) (mixed d v) =
      pairValue n d + pairValue u v := by
  simp only [pairValue, mixed_eq]
  field_simp

theorem projective_mul {K : Type*} [Field K]
    (six : (6 : K) ≠ 0) (n u : K) {d v : K}
    (hd : d ≠ 0) (hv : v ≠ 0) :
    pairValue (mixed n u) (mixed d v) = pairValue n d * pairValue u v := by
  simp only [pairValue, mixed_eq]
  field_simp

theorem projective_inverse {K : Type*} [Field K] (n d : K) :
    pairValue d n = (pairValue n d)⁻¹ := by
  simp [pairValue, inv_div]

#print axioms mixed_eq
#print axioms denominator_nonzero
#print axioms projective_add
#print axioms projective_mul
#print axioms projective_inverse

end Theory383ProjectiveEML
