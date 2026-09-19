import Mathlib

set_option linter.style.header false

/-!
# Kauffman loop cocycles and low-degree bar contraction

The diagrammatic construction of the cocycle is external finite/source
evidence.  This file proves the reusable algebra once the cocycle law is given.
-/

namespace EnvLean.KauffmanCocycle

variable {M A : Type*} [Monoid M] [AddCommMonoid A]

structure LoopCocycle (M A : Type*) [Monoid M] [AddCommMonoid A] where
  value : M → M → A
  left_normalized : ∀ element, value 1 element = 0
  right_normalized : ∀ element, value element 1 = 0
  identity : ∀ first second third,
    value first second + value (first * second) third =
      value second third + value first (second * third)

def twistedMul (cocycle : LoopCocycle M A) (left right : M × A) : M × A :=
  (left.1 * right.1, left.2 + right.2 + cocycle.value left.1 right.1)

theorem twistedMul_assoc (cocycle : LoopCocycle M A)
    (first second third : M × A) :
    twistedMul cocycle (twistedMul cocycle first second) third =
      twistedMul cocycle first (twistedMul cocycle second third) := by
  apply Prod.ext
  · simp [twistedMul, mul_assoc]
  · simp only [twistedMul]
    calc
      first.2 + second.2 + cocycle.value first.1 second.1 + third.2 +
          cocycle.value (first.1 * second.1) third.1 =
        first.2 + second.2 + third.2 +
          (cocycle.value first.1 second.1 +
            cocycle.value (first.1 * second.1) third.1) := by ac_rfl
      _ = first.2 + second.2 + third.2 +
          (cocycle.value second.1 third.1 +
            cocycle.value first.1 (second.1 * third.1)) := by
        rw [cocycle.identity first.1 second.1 third.1]
      _ = first.2 + (second.2 + third.2 + cocycle.value second.1 third.1) +
          cocycle.value first.1 (second.1 * third.1) := by ac_rfl

theorem twisted_left_identity (cocycle : LoopCocycle M A) (element : M × A) :
    twistedMul cocycle (1, 0) element = element := by
  ext <;> simp [twistedMul, cocycle.left_normalized]

theorem twisted_right_identity (cocycle : LoopCocycle M A) (element : M × A) :
    twistedMul cocycle element (1, 0) = element := by
  ext <;> simp [twistedMul, cocycle.right_normalized]

section Bar

variable [AddCommGroup A]

/-- Degree-zero extra-degeneracy identity on a bar generator. -/
theorem bar_extra_degree_zero (element : M) :
    ((Finsupp.single (1 * element) (1 : ℤ) - Finsupp.single 1 1) +
      Finsupp.single 1 1 : M →₀ ℤ) = Finsupp.single element 1 := by
  simp

/-- Degree-one extra-degeneracy identity on a bar generator. -/
theorem bar_extra_degree_one (first second : M) :
    ((Finsupp.single (1 * first, second) (1 : ℤ) -
        Finsupp.single (1, first * second) 1 +
        Finsupp.single (1, first) 1) +
      (Finsupp.single (1, first * second) 1 -
        Finsupp.single (1, first) 1) : (M × M) →₀ ℤ) =
      Finsupp.single (first, second) 1 := by
  simp

/-- Degree-two extra-degeneracy identity on a bar generator. -/
theorem bar_extra_degree_two (first second third : M) :
    ((Finsupp.single (1 * first, second, third) (1 : ℤ) -
        Finsupp.single (1, first * second, third) 1 +
        Finsupp.single (1, first, second * third) 1 -
        Finsupp.single (1, first, second) 1) +
      (Finsupp.single (1, first * second, third) 1 -
        Finsupp.single (1, first, second * third) 1 +
        Finsupp.single (1, first, second) 1) :
        (M × M × M) →₀ ℤ) = Finsupp.single (first, second, third) 1 := by
  simp

end Bar

end EnvLean.KauffmanCocycle

#print axioms EnvLean.KauffmanCocycle.twistedMul_assoc
#print axioms EnvLean.KauffmanCocycle.bar_extra_degree_zero
#print axioms EnvLean.KauffmanCocycle.bar_extra_degree_one
#print axioms EnvLean.KauffmanCocycle.bar_extra_degree_two
