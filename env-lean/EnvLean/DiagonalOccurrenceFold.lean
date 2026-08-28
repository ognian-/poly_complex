import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Typed diagonal occurrence folds

The theorem surface isolates the law shared by polynomial COPY and EML
sharing.  An occurrence-level tangent has two contributions; precomposition
with the diagonal adds them.  The norm triangle inequality compares
independent occurrence magnitudes with the diagonal-correlated magnitude.
The same equality lifts pointwise and commutes with observation and bijective
reindexing.  No chain-acyclicity, branch, or cost claim is inferred here.
-/

namespace EnvLean.DiagonalOccurrenceFold

def diagonal {V : Type*} (x : V) : V × V := (x, x)

def occurrenceTangent {V W : Type*} [Add W]
    (left right : V → W) (p : V × V) : W :=
  left p.1 + right p.2

theorem occurrenceTangent_diagonal {V W : Type*} [Add W]
    (left right : V → W) (x : V) :
    occurrenceTangent left right (diagonal x) = left x + right x := by
  rfl

theorem diagonal_error_bound {V W : Type*} [SeminormedAddCommGroup W]
    (left right : V → W) (x : V) :
    ‖occurrenceTangent left right (diagonal x)‖ ≤
      ‖left x‖ + ‖right x‖ := by
  simpa [occurrenceTangent, diagonal] using norm_add_le (left x) (right x)

def mapDiagonal {ι V W : Type*} (H : V × V → W) (x : ι → V) : ι → W :=
  fun i => H (diagonal (x i))

def mapOccurrence {ι V W : Type*} (H : V × V → W) (x : ι → V) : ι → W :=
  fun i => H (x i, x i)

theorem mapOccurrence_eq_mapDiagonal {ι V W : Type*}
    (H : V × V → W) (x : ι → V) :
    mapOccurrence H x = mapDiagonal H x := by
  rfl

def observe {ι W : Type*} (J : Finset ι) (f : ι → W) : {i // i ∈ J} → W :=
  fun i => f i.1

theorem observe_mapDiagonal {ι V W : Type*} (J : Finset ι)
    (H : V × V → W) (x : ι → V) :
    observe J (mapDiagonal H x) =
      fun i => H (diagonal (x i.1)) := by
  rfl

def reindex {ι κ V : Type*} (sigma : ι ≃ κ) (x : ι → V) : κ → V :=
  fun j => x (sigma.symm j)

theorem mapDiagonal_reindex {ι κ V W : Type*} (sigma : ι ≃ κ)
    (H : V × V → W) (x : ι → V) :
    mapDiagonal H (reindex sigma x) = reindex sigma (mapDiagonal H x) := by
  rfl

/-! The chain hypothesis is deliberately separate from the diagonal law. -/

structure TwoTermContraction (C₁ C₀ : Type*)
    [AddCommGroup C₁] [AddCommGroup C₀] where
  d : C₁ →+ C₀
  h : C₀ →+ C₁
  degreeZero : ∀ x, d (h x) = x
  degreeOne : ∀ z, h (d z) = z

theorem TwoTermContraction.cycle_eq_zero {C₁ C₀ : Type*}
    [AddCommGroup C₁] [AddCommGroup C₀]
    (c : TwoTermContraction C₁ C₀) (z : C₁) (closed : c.d z = 0) : z = 0 := by
  rw [← c.degreeOne z, closed]
  exact map_zero c.h

theorem TwoTermContraction.every_degreeZero_boundary {C₁ C₀ : Type*}
    [AddCommGroup C₁] [AddCommGroup C₀]
    (c : TwoTermContraction C₁ C₀) (x : C₀) : c.d (c.h x) = x :=
  c.degreeZero x

structure ThreeTermContraction (C₂ C₁ C₀ : Type*)
    [AddCommGroup C₂] [AddCommGroup C₁] [AddCommGroup C₀] where
  d₁ : C₁ →+ C₀
  d₂ : C₂ →+ C₁
  h₀ : C₀ →+ C₁
  h₁ : C₁ →+ C₂
  square : ∀ y, d₁ (d₂ y) = 0
  degreeZero : ∀ x, d₁ (h₀ x) = x
  degreeOne : ∀ z, h₀ (d₁ z) + d₂ (h₁ z) = z
  degreeTwo : ∀ y, h₁ (d₂ y) = y

theorem ThreeTermContraction.oneCycle_isBoundary {C₂ C₁ C₀ : Type*}
    [AddCommGroup C₂] [AddCommGroup C₁] [AddCommGroup C₀]
    (c : ThreeTermContraction C₂ C₁ C₀) (z : C₁) (closed : c.d₁ z = 0) :
    c.d₂ (c.h₁ z) = z := by
  have identity := c.degreeOne z
  simpa [closed] using identity

theorem ThreeTermContraction.twoCycle_eq_zero {C₂ C₁ C₀ : Type*}
    [AddCommGroup C₂] [AddCommGroup C₁] [AddCommGroup C₀]
    (c : ThreeTermContraction C₂ C₁ C₀) (y : C₂) (closed : c.d₂ y = 0) :
    y = 0 := by
  rw [← c.degreeTwo y, closed]
  exact map_zero c.h₁

section Factor

variable {R : Type*} [CommRing R]

theorem factor_diagonal (x y z : R) :
    x * y + x * z = x * (y + z) := by
  ring

theorem factor_tangent_diagonal (x y z dx dy dz : R) :
    y * dx + x * dy + z * dx + x * dz =
      (y + z) * dx + x * (dy + dz) := by
  ring

end Factor

theorem eml_tangent_diagonal (u du : ℝ) (hu : u ≠ 0) :
    Real.exp u * du - du / u = (Real.exp u - 1 / u) * du := by
  field_simp

end EnvLean.DiagonalOccurrenceFold
