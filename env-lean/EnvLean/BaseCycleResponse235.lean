import Mathlib

set_option linter.style.header false

/-! # Stable base-cycle and response kernels extracted from Theory 235 -/

namespace EnvLean.BaseCycleResponse235

section Digits

variable {R : Type*} [CommSemiring R]

/-- Little-endian positional evaluation. -/
def evalDigits (b : R) : List R → R
  | [] => 0
  | d :: ds => d + b * evalDigits b ds

@[simp] theorem evalDigits_nil (b : R) : evalDigits b [] = 0 := rfl

@[simp] theorem evalDigits_cons (b d : R) (ds : List R) :
    evalDigits b (d :: ds) = d + b * evalDigits b ds := rfl

/-- Concatenation is positional gluing, not unordered union. -/
theorem evalDigits_append (b : R) (xs ys : List R) :
    evalDigits b (xs ++ ys) = evalDigits b xs + b ^ xs.length * evalDigits b ys := by
  induction xs with
  | nil => simp [evalDigits]
  | cons x xs ih =>
      simp [evalDigits, ih, pow_succ]
      ring

theorem evalDigits_singleton (b d : R) : evalDigits b [d] = d := by
  simp [evalDigits]

theorem evalDigits_two (b d₀ d₁ : R) : evalDigits b [d₀, d₁] = d₀ + b * d₁ := by
  simp [evalDigits]

/-- One carry relation preserves the positional value. -/
theorem carry_step (b c d q : R) (j : ℕ) (h : c = d + b * q) :
    c * b ^ j = d * b ^ j + q * b ^ (j + 1) := by
  rw [h, pow_succ]
  ring

/-- A marked digit has a canonical prefix/digit/suffix response. -/
theorem marked_digit_response (b pre digit suf : R) (suffixLength : ℕ) :
    b ^ (suffixLength + 1) * pre + digit * b ^ suffixLength + suf =
      b ^ suffixLength * (b * pre + digit) + suf := by
  rw [pow_succ]
  ring

end Digits

section Cycles

variable {M : Type*} [Monoid M]

theorem pow_period (b : M) (n r : ℕ) (h : b ^ r = 1) :
    b ^ (n + r) = b ^ n := by
  rw [pow_add, h, mul_one]

theorem pow_period_multiple (b : M) (n r k : ℕ) (h : b ^ r = 1) :
    b ^ (n + k * r) = b ^ n := by
  rw [Nat.mul_comm k r, pow_add, pow_mul, h, one_pow, mul_one]

theorem nested_phase_fold (b : M) (n r k s : ℕ) (h : b ^ r = 1) :
    b ^ (n + k * r + s) = b ^ (n + s) := by
  rw [Nat.mul_comm k r, pow_add, pow_add, pow_mul, h, one_pow, mul_one, ← pow_add]

end Cycles

section DeckResponse

variable {R : Type*} [CommRing R]

/-- The first exponent jet is an additive deck cocycle. -/
theorem firstJet_deck_cocycle (value log deck k l : R) :
    value * (log + k * deck) - value * (log + l * deck) =
      value * (k - l) * deck := by ring

/-- The second jet retains both the deck difference and the two sheet labels. -/
theorem secondJet_deck_cocycle (value log deck k l : R) :
    value * (log + k * deck) ^ 2 - value * (log + l * deck) ^ 2 =
      value * (k - l) * deck * (2 * log + (k + l) * deck) := by ring

/-- Integer-exponent value descent is weaker than response descent. -/
theorem value_descends_when_deck_factor_is_one (value deckFactor : R)
    (h : deckFactor = 1) : value * deckFactor = value := by simp [h]

theorem nonzero_first_response_over_rat :
    (3 : ℚ) * ((5 : ℚ) + 2 * 7) - 3 * (5 + 0 * 7) = 42 := by norm_num

end DeckResponse

section Collision

variable {R : Type*} [CommRing R]

theorem a1_linear_divided_difference (u : R) : u - (-u) = 2 * u := by ring

theorem a1_anti_invariant_changes_sign (u : R) :
    (-u) - (-(-u)) = -(u - (-u)) := by ring

theorem a1_invariant_sum (u : R) : u + (-u) = (-u) + (-(-u)) := by ring

end Collision

section Syndrome

structure Word3 where
  x : Bool
  y : Bool
  z : Bool
  deriving DecidableEq, Repr

def words3 : List Word3 :=
  [⟨false, false, false⟩, ⟨false, false, true⟩,
   ⟨false, true, false⟩, ⟨false, true, true⟩,
   ⟨true, false, false⟩, ⟨true, false, true⟩,
   ⟨true, true, false⟩, ⟨true, true, true⟩]

def syndrome (w : Word3) : Bool × Bool := (xor w.x w.z, xor w.y w.z)

def weight (w : Word3) : Nat := w.x.toNat + w.y.toNat + w.z.toNat

def response (s : Bool × Bool) : List Nat :=
  List.ofFn fun k : Fin 4 => (words3.filter fun w => syndrome w == s).countP fun w => weight w == k

theorem response00 : response (false, false) = [1, 0, 0, 1] := by decide
theorem response01 : response (false, true) = [0, 1, 1, 0] := by decide
theorem response10 : response (true, false) = [0, 1, 1, 0] := by decide
theorem response11 : response (true, true) = [0, 1, 1, 0] := by decide

def coarseSyndrome (w : Word3) : Bool :=
  let s := syndrome w
  xor s.1 s.2

def coarseResponse (s : Bool) : List Nat :=
  List.ofFn fun k : Fin 4 => (words3.filter fun w => coarseSyndrome w == s).countP fun w => weight w == k

theorem coarseResponse0 : coarseResponse false = [1, 1, 1, 1] := by decide
theorem coarseResponse1 : coarseResponse true = [0, 2, 2, 0] := by decide

theorem booleanSupportLosesMultiplicity :
    (coarseResponse true).map (fun n => decide (n > 0)) = [false, true, true, false] := by
  decide

end Syndrome

section FiniteCoordinates

theorem root_coordinate_cardinality : Fintype.card (Fin 3 × Fin 3 × Fin 3 × Fin 3) = 81 := by
  norm_num

theorem first_congruence_coordinate_cardinality :
    Fintype.card (Fin 9 × Fin 9 × Fin 9 × Fin 9) = 6561 := by norm_num

theorem one_reduction_fibre_cardinality :
    Fintype.card (Fin 3 × Fin 3 × Fin 3 × Fin 3) = 81 := by norm_num

theorem rank343_response_profile : (7 ^ 3, 7 ^ 3 - 1, 7 ^ 3) = (343, 342, 343) := by
  norm_num

theorem work_range_size : 33056 - 32417 + 1 = 640 := by norm_num

end FiniteCoordinates

end EnvLean.BaseCycleResponse235

#print axioms EnvLean.BaseCycleResponse235.evalDigits_append
#print axioms EnvLean.BaseCycleResponse235.pow_period_multiple
#print axioms EnvLean.BaseCycleResponse235.firstJet_deck_cocycle
#print axioms EnvLean.BaseCycleResponse235.response00
#print axioms EnvLean.BaseCycleResponse235.root_coordinate_cardinality
