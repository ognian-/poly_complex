import Mathlib

/-!
The additive kernel of the Theory378 retained-rounding comparison.
These theorems do not prove a norm estimate, integrality of a particular
rounding function, a geometric realization, or a Hodge assertion.
-/

namespace Theory378

variable {A B C D E : Type*}
variable [AddCommGroup A] [AddCommGroup B] [AddCommGroup C]
variable [AddCommGroup D] [AddCommGroup E]

def roundingDefect (f : A →+ B) (rA : A → A) (rB : B → B) (x : A) : B :=
  rB (f x) - f (rA x)

theorem roundingDefect_comp (f : A →+ B) (g : B →+ C)
    (rA : A → A) (rB : B → B) (rC : C → C) (x : A) :
    roundingDefect (g.comp f) rA rC x =
      roundingDefect g rB rC (f x) + g (roundingDefect f rA rB x) := by
  simp only [roundingDefect, AddMonoidHom.comp_apply, map_sub]
  abel

theorem roundingDefect_eq_center_comparison (f : A →+ B)
    (rA : A → A) (rB : B → B) (x : A) :
    roundingDefect f rA rB x = f (x - rA x) - (f x - rB (f x)) := by
  simp only [roundingDefect, map_sub]
  abel

def correctedCochain (d : A →+ B) (rounding : A → A)
    (input cocycle : B) (lift : A) : B :=
  input - cocycle + d (lift - rounding lift)

theorem correction_naturality (F : B →+ D) (G : A →+ C)
    (d : A →+ B) (d' : C →+ D) (rounding : A → A)
    (rounding' : C → C) (commutes : ∀ x, F (d x) = d' (G x))
    (input cocycle : B) (lift : A) :
    F (correctedCochain d rounding input cocycle lift) -
        correctedCochain d' rounding' (F input) (F cocycle) (G lift) =
      d' (roundingDefect G rounding rounding' lift) := by
  simp only [correctedCochain, roundingDefect, map_add, map_sub, commutes]
  abel

end Theory378
