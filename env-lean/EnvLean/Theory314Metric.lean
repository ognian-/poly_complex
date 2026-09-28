import Mathlib

/-!
Reusable kernels for transporting a supplied minimum and proving a correction
period minimal. These do not formalize the geometric Hodge construction,
the singular groupoid, or the native lattice enumeration.
-/
namespace Theory314

theorem minimum_transport {α : Type*} (S T : Set α) (φ : α → α)
    (f g : α → ℚ) (c : ℚ) (x₀ : α)
    (hx₀ : x₀ ∈ S)
    (hmap : ∀ x ∈ S, φ x ∈ T)
    (hsurj : ∀ y ∈ T, ∃ x ∈ S, φ x = y)
    (henergy : ∀ x ∈ S, g (φ x) = f x + c)
    (hmin : ∀ x ∈ S, f x₀ ≤ f x) :
    φ x₀ ∈ T ∧ ∀ y ∈ T, g (φ x₀) ≤ g y := by
  constructor
  · exact hmap x₀ hx₀
  · intro y hy
    obtain ⟨x, hx, rfl⟩ := hsurj y hy
    rw [henergy x₀ hx₀, henergy x hx]
    linarith [hmin x hx]

theorem period_divisible_from_zero_fibre (c : ℤ → ℚ) (p q : ℤ)
    (hzero : ∀ n, c n = 0 ↔ p ∣ n)
    (hperiod : ∀ n, c (n + q) = c n) : p ∣ q := by
  apply (hzero q).mp
  have h₀ : c 0 = 0 := (hzero 0).mpr (dvd_zero p)
  simpa using (hperiod 0).trans h₀

theorem quadratic_correction_transport (E : ℤ → ℚ) (a : ℚ) (p : ℤ)
    (h : ∀ n, E (n+p) = E n + a * ((n+p : ℤ) : ℚ)^2 - a * (n : ℚ)^2) :
    ∀ n, E (n+p) - a * ((n+p : ℤ) : ℚ)^2 = E n - a * (n : ℚ)^2 := by
  intro n
  rw [h n]
  ring

theorem central_cocycle (x y x' y' x'' y'' : ℚ) :
    (x*y' - y*x') + ((x+x')*y'' - (y+y')*x'') =
    (x'*y'' - y'*x'') + (x*(y'+y'') - y*(x'+x'')) := by
  ring

end Theory314
