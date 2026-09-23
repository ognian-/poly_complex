import Mathlib

set_option linter.style.header false

/-!
# Explicit finite coefficient-quotient kernel for FilteredSPC

`Jet A` is the canonical length-`A` rational coefficient vector for
`ℚ[t]/(t^A)`.  This file proves the reusable prefix-gain / finite-residual
kernel on that explicit finite receiver.  The concrete polynomial evaluator
and its Hensel gain are checked in the exact Python receipt, not proved here.
No completion or general Hensel theorem is asserted.
-/

namespace EnvLean.FilteredSPC252

/-- Canonical rational coefficient vectors of length `A`, representing
polynomial classes modulo `t^A`. -/
abbrev Jet (A : ℕ) := Fin A → ℚ

/-- Equality modulo `t^r` on a fixed finite target. -/
def Agree {A : ℕ} (r : ℕ) (x y : Jet A) : Prop :=
  ∀ k : Fin A, k.val < r → x k = y k

theorem agree_zero {A : ℕ} (x y : Jet A) : Agree 0 x y := by
  intro k hk
  omega

theorem agree_mono {A r s : ℕ} {x y : Jet A}
    (hrs : r ≤ s) (h : Agree s x y) : Agree r x y := by
  intro k hk
  exact h k (by omega)

theorem agree_all {A : ℕ} {x y : Jet A} (h : Agree A x y) : x = y := by
  funext k
  exact h k k.isLt

/-- Discard high coefficients, an executable quotient projection. -/
def restrict {A B : ℕ} (hBA : B ≤ A) (x : Jet A) : Jet B :=
  fun k => x ⟨k.val, lt_of_lt_of_le k.isLt hBA⟩

theorem restrict_eq_iff_agree {A B : ℕ} (hBA : B ≤ A) (x y : Jet A) :
    restrict hBA x = restrict hBA y ↔ Agree B x y := by
  constructor
  · intro h k hk
    have heq := congrFun h (⟨k.val, hk⟩ : Fin B)
    simpa [restrict] using heq
  · intro h
    funext k
    exact h ⟨k.val, lt_of_lt_of_le k.isLt hBA⟩ k.isLt

/-- A one-grade causal return on the quotient. The certificate is explicit:
any two inputs with the same first `r` coefficients have outputs with the
same first `r+1` coefficients. -/
structure Causal (A : ℕ) where
  T : Jet A → Jet A
  gain : ∀ (r : ℕ) (x y : Jet A), Agree r x y → Agree (r + 1) (T x) (T y)

def iterate {A : ℕ} (T : Jet A → Jet A) : ℕ → Jet A → Jet A
  | 0, x => x
  | n + 1, x => T (iterate T n x)

@[simp] theorem iterate_zero {A : ℕ} (T : Jet A → Jet A) (x : Jet A) :
    iterate T 0 x = x := rfl

@[simp] theorem iterate_succ {A : ℕ} (T : Jet A → Jet A) (n : ℕ) (x : Jet A) :
    iterate T (n + 1) x = T (iterate T n x) := rfl

namespace Causal

variable {A : ℕ} (C : Causal A) (x₀ : Jet A)

/-- The seed's degree-zero equation is an explicit separate obligation. -/
theorem increment (seed : Agree 1 (C.T x₀) x₀) (n : ℕ) :
    Agree (n + 1) (iterate C.T (n + 1) x₀) (iterate C.T n x₀) := by
  induction n with
  | zero => simpa [iterate] using seed
  | succ n ih =>
      have hg := C.gain (n + 1) (iterate C.T (n + 1) x₀)
        (iterate C.T n x₀) ih
      simpa [iterate, Nat.succ_eq_add_one, Nat.add_assoc] using hg

/-- After `A-1` returns, the residual is *zero in the target quotient*, not
merely asymptotically small in a completion. -/
theorem finite_fixed (positive : 0 < A)
    (seed : Agree 1 (C.T x₀) x₀) :
    C.T (iterate C.T (A - 1) x₀) = iterate C.T (A - 1) x₀ := by
  have h := C.increment x₀ seed (A - 1)
  have hA : A - 1 + 1 = A := by omega
  rw [hA] at h
  have he := agree_all h
  calc
    C.T (iterate C.T (A - 1) x₀) =
        iterate C.T ((A - 1) + 1) x₀ := rfl
    _ = iterate C.T A x₀ := by rw [hA]
    _ = iterate C.T (A - 1) x₀ := he

/-- A one-grade gain makes any target-quotient fixed point unique. -/
theorem fixed_unique (x y : Jet A) (hx : C.T x = x) (hy : C.T y = y) :
    x = y := by
  have h : ∀ n : ℕ, Agree n x y := by
    intro n
    induction n with
    | zero => exact agree_zero x y
    | succ n ih =>
        have hg := C.gain n x y ih
        simpa [hx, hy, Nat.succ_eq_add_one] using hg
  exact agree_all (h A)

/-- The compiled finite answer is independent of the admissible seed,
provided each seed passes its degree-zero equation. -/
theorem seed_independent (positive : 0 < A) (y₀ : Jet A)
    (seedX : Agree 1 (C.T x₀) x₀)
    (seedY : Agree 1 (C.T y₀) y₀) :
    iterate C.T (A - 1) x₀ = iterate C.T (A - 1) y₀ := by
  exact C.fixed_unique _ _
    (C.finite_fixed x₀ positive seedX)
    (C.finite_fixed y₀ positive seedY)

end Causal

end EnvLean.FilteredSPC252
