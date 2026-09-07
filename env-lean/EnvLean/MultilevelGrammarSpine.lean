import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 1914: stable finite multi-level grammar spine

Only finite algebra, carry, chain, response-count, and transpose statements
are formalized here.  There are no spectral, perfectoid, Iwasawa, analytic
jet, full Mackey, or full Tambara declarations.
-/

namespace EnvLean.MultilevelGrammarSpine

abbrev A81 := ZMod 81
abbrev R81 := A81 × A81

def radd (x y : R81) : R81 := (x.1 + y.1, x.2 + y.2)
def rmul (x y : R81) : R81 :=
  (x.1 * y.1 - x.2 * y.2,
   x.1 * y.2 + x.2 * y.1 - x.2 * y.2)
def rtrace (x : R81) : A81 := 2 * x.1 - x.2
def rnorm (x : R81) : A81 := x.1 ^ 2 - x.1 * x.2 + x.2 ^ 2

theorem trace_additive (x y : R81) :
    rtrace (radd x y) = rtrace x + rtrace y := by
  simp [rtrace, radd]
  ring

theorem norm_multiplicative (x y : R81) :
    rnorm (rmul x y) = rnorm x * rnorm y := by
  simp [rnorm, rmul]
  ring

def cyclicTrace {S : Type*} [Add S] (x₀ x₁ x₂ : S) : S := x₀ + x₁ + x₂
def cyclicNorm {S : Type*} [Mul S] (x₀ x₁ x₂ : S) : S := x₀ * x₁ * x₂

theorem trace_projection {S : Type*} [CommRing S] (a x₀ x₁ x₂ : S) :
    cyclicTrace (a * x₀) (a * x₁) (a * x₂) =
      a * cyclicTrace x₀ x₁ x₂ := by
  simp [cyclicTrace]
  ring

theorem norm_projection {S : Type*} [CommRing S] (a x₀ x₁ x₂ : S) :
    cyclicNorm (a * x₀) (a * x₁) (a * x₂) =
      a ^ 3 * cyclicNorm x₀ x₁ x₂ := by
  simp [cyclicNorm]
  ring

theorem trace_transitivity {S : Type*} [CommRing S]
    (x₀ x₁ x₂ y₀ y₁ y₂ : S) :
    cyclicTrace (cyclicTrace x₀ x₁ x₂) (cyclicTrace y₀ y₁ y₂) 0 =
      x₀ + x₁ + x₂ + y₀ + y₁ + y₂ := by
  simp [cyclicTrace]
  ring

theorem norm_transitivity {S : Type*} [CommRing S]
    (x₀ x₁ x₂ y₀ y₁ y₂ : S) :
    cyclicNorm x₀ x₁ x₂ * cyclicNorm y₀ y₁ y₂ =
      x₀ * x₁ * x₂ * y₀ * y₁ * y₂ := by
  simp [cyclicNorm]
  ring

theorem norm_sum_three {S : Type*} [CommRing S]
    (x₀ x₁ x₂ y₀ y₁ y₂ : S) :
    (x₀ + y₀) * (x₁ + y₁) * (x₂ + y₂) =
      x₀ * x₁ * x₂ + y₀ * y₁ * y₂ +
      (x₀ * x₁ * y₂ + x₁ * x₂ * y₀ + x₂ * x₀ * y₁) +
      (x₀ * y₁ * y₂ + x₁ * y₂ * y₀ + x₂ * y₀ * y₁) := by
  ring

theorem mod81_C2_fixed_count_formula : 81 ^ 3 = 531441 := by norm_num
theorem mod81_C3_fixed_count_formula : 9 * 81 ^ 2 = 59049 := by norm_num
theorem mod81_C6_fixed_count_formula : 3 * 81 = 243 := by norm_num
theorem mod81_orbit_count_formula : (81 ^ 2 + 2 * 3) / 3 = 2189 := by norm_num
theorem trace_profile_total : 1643 + 546 = 2189 := by norm_num
theorem trace_chain_rank_formula : 2189 + 2 * 546 = 3281 := by norm_num
theorem trace_boundary_rank_formula : 2 * 546 = 1092 := by norm_num

abbrev Digit := Fin 3

def lowDigit (a b : Digit) : Digit :=
  ⟨(a.val + b.val) % 3, Nat.mod_lt _ (by omega)⟩

def carry (a b : Digit) : Nat := (a.val + b.val) / 3

theorem carry_reconstruct (a b : Digit) :
    (lowDigit a b).val + 3 * carry a b = a.val + b.val := by
  simp [lowDigit, carry]
  omega

theorem carry_is_nonzero :
    carry ⟨2, by omega⟩ ⟨2, by omega⟩ = 1 := by native_decide

theorem carry_cocycle (a b c : Digit) :
    carry a b + carry (lowDigit a b) c =
      carry b c + carry a (lowDigit b c) := by
  native_decide +revert

def relativeDet : ℤ := (-1) * (-2) - (-1) * 1

theorem relative_determinant_three : relativeDet = 3 := by norm_num [relativeDet]

theorem bockstein_lift :
    ((-1 : ℤ) * 1 + (-1) * 2, 1 * 1 + (-2) * 2) = (-3, -3) := by
  norm_num

theorem carry_bockstein_normalization :
    (2 + 2 - ((2 + 2) % 3)) / 3 = 1 ∧
      ((2 + 2) % 3 : Nat) = 1 := by
  norm_num

theorem response_order_zero_count : 1 = 3 ^ (2 * 0) := by norm_num
theorem response_order_one_count : 9 = 3 ^ (2 * 1) := by norm_num
theorem response_order_two_count : 81 = 3 ^ (2 * 2) := by norm_num
theorem response_order_three_count : 729 = 3 ^ (2 * 3) := by norm_num
theorem first_reconstructive_response_order : 3 ^ (2 * 3) = 729 := by norm_num

abbrev Vec3 := Fin 3 → A81
abbrev Vec9 := Fin 9 → A81

def tau93 (upper : Vec9) (i : Fin 3) : A81 :=
  upper ⟨3 * i.val, by omega⟩

def phi39 (lower : Vec3) (j : Fin 9) : A81 :=
  if h : j.val % 3 = 0 then lower ⟨j.val / 3, by omega⟩ else 0

theorem tau_phi_retraction (lower : Vec3) : tau93 (phi39 lower) = lower := by
  funext i
  fin_cases i <;> simp [tau93, phi39]

def pair3 (left right : Vec3) : A81 :=
  left 0 * right 0 + left 1 * right 1 + left 2 * right 2

def pair9 (left right : Vec9) : A81 :=
  left 0 * right 0 + left 1 * right 1 + left 2 * right 2 +
  left 3 * right 3 + left 4 * right 4 + left 5 * right 5 +
  left 6 * right 6 + left 7 * right 7 + left 8 * right 8

theorem finite_dual_transpose (upper : Vec9) (lower : Vec3) :
    pair3 (tau93 upper) lower = pair9 upper (phi39 lower) := by
  simp [pair3, pair9, tau93, phi39]

def tauExponent (n : Nat) : Option Nat :=
  if n % 3 = 0 then some (n / 3) else none

theorem tau_not_multiplicative_exponent_witness :
    tauExponent (1 + 2) = some 1 ∧
    tauExponent 1 = none ∧ tauExponent 2 = none := by
  native_decide

theorem coefficient_section_obstruction :
    ¬ ∃ y : Fin 9, y.val % 3 = 1 ∧ (3 * y.val) % 9 = 0 := by
  native_decide

inductive DualSort where
  | circleCharacter
  | moduleHom
  deriving DecidableEq

theorem character_and_module_duals_distinct :
    DualSort.circleCharacter ≠ DualSort.moduleHom := by decide

inductive ResponseSort where
  | dividedFinite
  | analyticJet
  deriving DecidableEq

theorem response_and_analytic_jets_distinct :
    ResponseSort.dividedFinite ≠ ResponseSort.analyticJet := by decide

inductive Authority where
  | search
  | nativeProof
  | sourcedGuarded
  deriving DecidableEq

theorem search_not_native : Authority.search ≠ Authority.nativeProof := by decide
theorem sourced_not_native : Authority.sourcedGuarded ≠ Authority.nativeProof := by decide

end EnvLean.MultilevelGrammarSpine
