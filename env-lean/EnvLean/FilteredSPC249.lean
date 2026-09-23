import Mathlib

set_option linter.style.header false

/-!
# Finite filtered structural path compression

This file proves the finite algebraic kernel.  It does not assert that a
particular proof graph, chain contraction, geometric receiver, or nonlinear
operation satisfies the supplied certificates.  In particular the horizontal
solver and the positive-gain return are separate data.
-/

namespace EnvLean.FilteredSPC249

variable {X : Type*} [AddCommGroup X]

/-- Iterated horizontal map, with composition in the forward direction. -/
def hpow (D : X →+ X) : ℕ → X → X
  | 0, x => x
  | n + 1, x => D (hpow D n x)

/-- Finite geometric horizontal solver.  A DAG supplies the nilpotence
certificate, but nilpotence is kept as explicit input here. -/
def hsolve (D : X →+ X) : ℕ → X → X
  | 0, _ => 0
  | n + 1, y => y + D (hsolve D n y)

theorem hsolve_succ_increment (D : X →+ X) (n : ℕ) (y : X) :
    hsolve D (n + 1) y = hsolve D n y + hpow D n y := by
  induction n with
  | zero => simp [hsolve, hpow]
  | succ n ih =>
      change y + D (hsolve D (n + 1) y) =
        (y + D (hsolve D n y)) + D (hpow D n y)
      rw [ih, map_add]
      abel

/-- A genuine nilpotence certificate makes the finite horizontal evaluation
solve `x = y + D x`; graph acyclicity alone is not a diagonal solver. -/
theorem hsolve_equation (D : X →+ X) (m : ℕ)
    (nilpotent : ∀ y : X, hpow D m y = 0) (y : X) :
    hsolve D m y = y + D (hsolve D m y) := by
  have h := hsolve_succ_increment D m y
  rw [nilpotent y, add_zero] at h
  exact h.symm

theorem hpow_fixed (D : X →+ X) (z : X) (hz : D z = z)
    (n : ℕ) : hpow D n z = z := by
  induction n with
  | zero => rfl
  | succ n ih => simpa [hpow, ih] using hz

/-- Nilpotence also gives uniqueness of the horizontal solve. -/
theorem hsolve_unique (D : X →+ X) (m : ℕ)
    (nilpotent : ∀ y : X, hpow D m y = 0)
    (y x : X) (equation : x = y + D x) : x = hsolve D m y := by
  have solved := hsolve_equation D m nilpotent y
  have fixed : D (x - hsolve D m y) = x - hsolve D m y := by
    rw [map_sub]
    calc
      D x - D (hsolve D m y) =
          (y + D x) - (y + D (hsolve D m y)) := by abel
      _ = x - hsolve D m y := by rw [← equation, ← solved]
  have hz := hpow_fixed D (x - hsolve D m y) fixed m
  rw [nilpotent (x - hsolve D m y)] at hz
  exact sub_eq_zero.mp hz.symm

theorem hsolve_difference (D : X →+ X) (n : ℕ) (y z : X) :
    hsolve D n y - hsolve D n z = hsolve D n (y - z) := by
  induction n with
  | zero => simp [hsolve]
  | succ n ih =>
      change (y + D (hsolve D n y)) - (z + D (hsolve D n z)) =
        (y - z) + D (hsolve D n (y - z))
      rw [← ih]
      rw [map_sub]
      abel

/-- A filtration-preserving horizontal map gives a filtration-preserving
finite solver. -/
theorem hsolve_mem (D : X →+ X) (H : AddSubgroup X)
    (preserves : ∀ ⦃u : X⦄, u ∈ H → D u ∈ H)
    (n : ℕ) (y : X) (hy : y ∈ H) : hsolve D n y ∈ H := by
  induction n with
  | zero => exact H.zero_mem
  | succ n ih => exact H.add_mem hy (preserves ih)

theorem hsolve_preserves_difference (D : X →+ X) (H : AddSubgroup X)
    (preserves : ∀ ⦃u : X⦄, u ∈ H → D u ∈ H)
    (n : ℕ) (y z : X) (hyz : y - z ∈ H) :
    hsolve D n y - hsolve D n z ∈ H := by
  rw [hsolve_difference]
  exact hsolve_mem D H preserves n (y - z) hyz

/-- Positive gain of the return survives the separate degree-zero solve. -/
theorem solved_return_gain (F : ℕ → AddSubgroup X)
    (D : X →+ X) (m : ℕ) (b : X) (R : X → X)
    (preserves : ∀ r ⦃u : X⦄, u ∈ F r → D u ∈ F r)
    (delta r : ℕ) (x y : X)
    (gain : x - y ∈ F r → R x - R y ∈ F (r + delta))
    (hxy : x - y ∈ F r) :
    hsolve D m (b + R x) - hsolve D m (b + R y) ∈
      F (r + delta) := by
  apply hsolve_preserves_difference D (F (r + delta)) (preserves (r + delta))
  simpa only [add_sub_add_left_eq_sub] using gain hxy

/-- A fixed-point residual of the solved return gives an original-equation
residual at the same target grade. -/
theorem original_equation_residual (F : ℕ → AddSubgroup X)
    (D : X →+ X) (m : ℕ) (b : X) (R : X → X)
    (nilpotent : ∀ y : X, hpow D m y = 0)
    (preserves : ∀ r ⦃u : X⦄, u ∈ F r → D u ∈ F r)
    (A : ℕ) (x : X)
    (solved_residual : x - hsolve D m (b + R x) ∈ F A) :
    x - (b + D x + R x) ∈ F A := by
  let s := hsolve D m (b + R x)
  have hs : s = b + R x + D s := hsolve_equation D m nilpotent (b + R x)
  have hd : D (x - s) ∈ F A := preserves A solved_residual
  have hr : x - (b + D x + R x) = (x - s) - D (x - s) := by
    calc
      x - (b + D x + R x) =
          (x - s) - D (x - s) + (s - (b + R x + D s)) := by
            rw [map_sub]
            abel
      _ = (x - s) - D (x - s) := by rw [← hs]; simp
  rw [hr]
  exact (F A).sub_mem solved_residual hd

/-- A descending filtration and a positive-gain return certificate on an
invariant domain.  All assertions concern finite iterations only. -/
structure FiniteCertificate (X : Type*) [AddCommGroup X] where
  F : ℕ → AddSubgroup X
  antitone : ∀ ⦃r s : ℕ⦄, r ≤ s → F s ≤ F r
  B : Set X
  T : X → X
  invariant : ∀ ⦃x : X⦄, x ∈ B → T x ∈ B
  delta : ℕ
  positive : 0 < delta
  gain : ∀ ⦃x y : X⦄, x ∈ B → y ∈ B → ∀ r : ℕ,
    x - y ∈ F r → T x - T y ∈ F (r + delta)

/-- Successive calls to the return map. -/
def iterate (T : X → X) : ℕ → X → X
  | 0, x => x
  | n + 1, x => T (iterate T n x)

omit [AddCommGroup X] in
@[simp] theorem iterate_zero (T : X → X) (x : X) : iterate T 0 x = x := rfl
omit [AddCommGroup X] in
@[simp] theorem iterate_succ (T : X → X) (n : ℕ) (x : X) :
    iterate T (n + 1) x = T (iterate T n x) := rfl

namespace FiniteCertificate

variable (C : FiniteCertificate X) (x₀ : X) (hx₀ : x₀ ∈ C.B)
include hx₀

theorem iterate_mem (n : ℕ) : iterate C.T n x₀ ∈ C.B := by
  induction n with
  | zero => exact hx₀
  | succ n ih => exact C.invariant ih

/-- The quantitative increment bound behind every finite compilation. -/
theorem increment (r₀ : ℕ) (initial : C.T x₀ - x₀ ∈ C.F r₀)
    (n : ℕ) :
    iterate C.T (n + 1) x₀ - iterate C.T n x₀ ∈
      C.F (r₀ + n * C.delta) := by
  induction n with
  | zero => simpa [iterate] using initial
  | succ n ih =>
      have hg := C.gain (C.iterate_mem x₀ hx₀ (n + 1))
        (C.iterate_mem x₀ hx₀ n) (r₀ + n * C.delta) ih
      simpa only [iterate, Nat.succ_mul, Nat.add_assoc] using hg

/-- The compiled iterate has zero fixed-point residual in every reached
quotient; no completeness assumption enters this statement. -/
theorem residual (r₀ : ℕ) (initial : C.T x₀ - x₀ ∈ C.F r₀)
    (A N : ℕ) (reached : A ≤ r₀ + N * C.delta) :
    iterate C.T N x₀ - C.T (iterate C.T N x₀) ∈ C.F A := by
  have hi := C.increment x₀ hx₀ r₀ initial N
  have hn : -(iterate C.T (N + 1) x₀ - iterate C.T N x₀) ∈
      C.F (r₀ + N * C.delta) := (C.F _).neg_mem hi
  have he : iterate C.T N x₀ - C.T (iterate C.T N x₀) ∈
      C.F (r₀ + N * C.delta) := by
    simpa [iterate, neg_sub] using hn
  exact C.antitone reached he

/-- A uniform positive integer gain gives a simple computable depth bound.
The sharper ceiling depth is obtained by supplying `reached` directly. -/
theorem residual_at_grade (r₀ : ℕ)
    (initial : C.T x₀ - x₀ ∈ C.F r₀) (A : ℕ) :
    iterate C.T (A - r₀) x₀ -
      C.T (iterate C.T (A - r₀) x₀) ∈ C.F A := by
  apply C.residual x₀ hx₀ r₀ initial A (A - r₀)
  have hδ : 1 ≤ C.delta := C.positive
  have hmul : A - r₀ ≤ (A - r₀) * C.delta := by
    simpa using Nat.mul_le_mul_left (A - r₀) hδ
  omega

/-- All subsequent compiled answers represent the same class modulo the
target filtration step. -/
theorem stable_tail (r₀ : ℕ) (initial : C.T x₀ - x₀ ∈ C.F r₀)
    (A N : ℕ) (reached : A ≤ r₀ + N * C.delta) (k : ℕ) :
    iterate C.T (N + k) x₀ - iterate C.T N x₀ ∈ C.F A := by
  induction k with
  | zero => simp
  | succ k ih =>
      have hle : A ≤ r₀ + (N + k) * C.delta := by
        have hm : N * C.delta ≤ (N + k) * C.delta :=
          Nat.mul_le_mul_right C.delta (Nat.le_add_right N k)
        omega
      have hstep := C.increment x₀ hx₀ r₀ initial (N + k)
      have hstepA : iterate C.T (N + k + 1) x₀ -
          iterate C.T (N + k) x₀ ∈ C.F A := C.antitone hle hstep
      have hsum := (C.F A).add_mem hstepA ih
      have hdecomp : iterate C.T (N + (k + 1)) x₀ - iterate C.T N x₀ =
          (iterate C.T (N + k + 1) x₀ - iterate C.T (N + k) x₀) +
          (iterate C.T (N + k) x₀ - iterate C.T N x₀) := by
        rw [Nat.add_succ]
        abel
      rw [hdecomp]
      exact hsum

end FiniteCertificate

/-! ## Finite weighted paths

For a finite ranked vertex set, zero-weight edges must ascend in rank.  Every
positive integer-weight edge can reset the rank, but pays at least one unit.
The theorem bounds the length of a path below a target weight.  It preserves
the path object itself: no quotient of alternate routes is performed.
-/

universe u

inductive WeightedPath {V : Type u} (E : V → V → ℕ → Prop) : V → V → Type u
  | nil (a : V) : WeightedPath E a a
  | snoc {a b c : V} (p : WeightedPath E a b) (w : ℕ)
      (edge : E b c w) : WeightedPath E a c

namespace WeightedPath

variable {V : Type*} {E : V → V → ℕ → Prop}

def length {a b : V} : WeightedPath E a b → ℕ
  | .nil _ => 0
  | .snoc p _ _ => length p + 1

def weight {a b : V} : WeightedPath E a b → ℕ
  | .nil _ => 0
  | .snoc p w _ => weight p + w

theorem potential_bound (n : ℕ) (rank : V → Fin n)
    (zero_rises : ∀ ⦃b c : V⦄ ⦃w : ℕ⦄,
      E b c w → w = 0 → (rank b).val < (rank c).val)
    {a b : V} (p : WeightedPath E a b) :
    p.length + (rank a).val ≤ n * p.weight + (rank b).val := by
  induction p with
  | nil => simp [length, weight]
  | snoc p w edge ih =>
      rename_i mid last
      have hstep : 1 + (rank mid).val ≤ n * w + (rank last).val := by
        by_cases hw : w = 0
        · have hr := zero_rises edge hw
          simp only [hw, mul_zero, zero_add]
          omega
        · have hwpos : 1 ≤ w := by omega
          have hmul : n ≤ n * w := by
            calc
              n = n * 1 := by omega
              _ ≤ n * w := Nat.mul_le_mul_left n hwpos
          have hrank : (rank mid).val < n := (rank mid).isLt
          omega
      simp only [length, weight, Nat.mul_add]
      omega

theorem length_below_target (n A : ℕ) (rank : V → Fin n)
    (zero_rises : ∀ ⦃b c : V⦄ ⦃w : ℕ⦄,
      E b c w → w = 0 → (rank b).val < (rank c).val)
    {a b : V} (p : WeightedPath E a b) (below : p.weight < A) :
    p.length < n * A := by
  have hp := potential_bound n rank zero_rises p
  have hb : (rank b).val < n := (rank b).isLt
  have hm : n * (p.weight + 1) ≤ n * A :=
    Nat.mul_le_mul_left n below
  simp only [Nat.mul_add, mul_one] at hm
  omega

end WeightedPath

end EnvLean.FilteredSPC249
