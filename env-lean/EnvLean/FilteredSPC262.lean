import EnvLean.FilteredSPC249

set_option linter.style.header false

/-!
# Quotient-kernel stability and finite horizontal/return transport

This is an abstract additive kernel, not a verification of the Python matrix
parser, a concrete filtration, HPL, ETP, or an infinite completed receiver.
The right inverse is explicit. Kernel stability is proved equivalent to the
actual induced-operator intertwining equation, and the resulting finite
solvers and iterates commute with the quotient.
-/

namespace EnvLean.FilteredSPC262

open EnvLean.FilteredSPC249

variable {X Y : Type*} [AddCommGroup X] [AddCommGroup Y]

/-- Preservation of the quotient kernel is exactly the missing descent
guard. A chosen right inverse computes the induced map but does not replace
this guard. -/
theorem kernel_stable_iff (q : X →+ Y) (j : Y →+ X)
    (hsection : ∀ y, q (j y) = y) (D : X →+ X) :
    (∀ x, q x = 0 → q (D x) = 0) ↔
      (∀ x, q (D x) = q (D (j (q x)))) := by
  constructor
  · intro stable x
    have hx : q (x - j (q x)) = 0 := by
      rw [map_sub, hsection, sub_self]
    have hd := stable (x - j (q x)) hx
    exact sub_eq_zero.mp (by simpa only [map_sub] using hd)
  · intro commute x hx
    calc
      q (D x) = q (D (j (q x))) := commute x
      _ = 0 := by simp [hx]

/-- Two effective sections yield the same quotient operator when its
kernel-stability guard holds. No identification of histories is asserted. -/
theorem induced_section_independent (q : X →+ Y) (j k : Y →+ X)
    (hj : ∀ y, q (j y) = y) (hk : ∀ y, q (k y) = y)
    (D : X →+ X) (stable : ∀ x, q x = 0 → q (D x) = 0)
    (y : Y) : q (D (j y)) = q (D (k y)) := by
  have h := (kernel_stable_iff q k hk D).mp stable (j y)
  simpa only [hj] using h

/-- Every finite horizontal power respects an actual intertwining square. -/
theorem horizontal_power_transport (q : X →+ Y) (D : X →+ X)
    (E : Y →+ Y) (commute : ∀ x, q (D x) = E (q x))
    (n : ℕ) (x : X) : q (hpow D n x) = hpow E n (q x) := by
  induction n with
  | zero => rfl
  | succ n ih =>
      simp only [hpow]
      rw [commute, ih]

/-- The finite nilpotent horizontal solver is a polynomial, hence descends
under the same square without any completion hypothesis. -/
theorem horizontal_solver_transport (q : X →+ Y) (D : X →+ X)
    (E : Y →+ Y) (commute : ∀ x, q (D x) = E (q x))
    (n : ℕ) (x : X) : q (hsolve D n x) = hsolve E n (q x) := by
  induction n with
  | zero => simp [hsolve]
  | succ n ih =>
      simp only [hsolve, map_add]
      rw [commute, ih]

/-- Surjectivity supplied by a section transfers the horizontal nilpotence
certificate, not just equality on selected test vectors. -/
theorem quotient_nilpotence (q : X →+ Y) (j : Y →+ X)
    (hsection : ∀ y, q (j y) = y) (D : X →+ X) (E : Y →+ Y)
    (commute : ∀ x, q (D x) = E (q x)) (m : ℕ)
    (nilpotent : ∀ x, hpow D m x = 0) (y : Y) :
    hpow E m y = 0 := by
  have h := horizontal_power_transport q D E commute m (j y)
  rw [nilpotent, map_zero, hsection] at h
  exact h.symm

/-- The solved affine return descends when BOTH native operators do. -/
theorem solved_return_transport (q : X →+ Y) (D R : X →+ X)
    (E S : Y →+ Y)
    (horizontal : ∀ x, q (D x) = E (q x))
    (returns : ∀ x, q (R x) = S (q x)) (m : ℕ) (b x : X) :
    q (hsolve D m (b + R x)) = hsolve E m (q b + S (q x)) := by
  rw [horizontal_solver_transport q D E horizontal, map_add, returns]

/-- Intertwining transports each finite iterate. The theorem neither
forgets alternative expansion histories nor asserts existence of a limit. -/
theorem iterate_transport {A B : Type*} (q : A → B) (T : A → A) (U : B → B)
    (commute : ∀ x, q (T x) = U (q x)) (n : ℕ) (x : A) :
    q (iterate T n x) = iterate U n (q x) := by
  induction n with
  | zero => rfl
  | succ n ih =>
      simp only [iterate]
      rw [commute, ih]

/-- The original equation residual is transported as an actual vector;
filtration membership needs a separately supplied filtered projection. -/
theorem residual_transport (q : X →+ Y) (D R : X →+ X)
    (E S : Y →+ Y)
    (horizontal : ∀ x, q (D x) = E (q x))
    (returns : ∀ x, q (R x) = S (q x)) (b x : X) :
    q (x - b - D x - R x) = q x - q b - E (q x) - S (q x) := by
  simp only [map_sub, horizontal, returns]

end EnvLean.FilteredSPC262
