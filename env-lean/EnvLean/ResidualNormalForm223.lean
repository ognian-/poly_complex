import Mathlib

set_option linter.style.header false

/-! # Typed residual-family firewall and exact counter laws -/

namespace EnvLean.ResidualNormalForm223

inductive Family where
  | additive | contour | factorization | fold | native | chain | heterogeneous
  deriving DecidableEq, Repr

inductive Residual : Family → Type where
  | additiveValue : ℤ → Residual .additive
  | contourDivisor : List (String × ℤ) → Residual .contour
  | factorCounter : List (String × ℤ) → Residual .factorization
  | foldCounter : List (String × ℤ) → Residual .fold
  | nativeDebt : Finset String → Residual .native
  | chainWords : List (List String × ℤ) → Residual .chain
  | heterogeneousPacket : List String → Residual .heterogeneous

def addAdditive : Residual .additive → Residual .additive → Residual .additive
  | .additiveValue a, .additiveValue b => .additiveValue (a + b)

theorem additive_cancellation :
    addAdditive (.additiveValue (-1)) (.additiveValue 1) = .additiveValue 0 := by
  rfl

def addMultiplicity (left right : ℤ) : ℤ := left + right

theorem factor_multiplicity_is_not_idempotent :
    addMultiplicity 2 3 = 5 ∧ addMultiplicity 1 1 ≠ 1 := by
  norm_num [addMultiplicity]

def chainLeibnizWords (f g h : String) : List (List String) :=
  [["map:" ++ h, "map:" ++ g, "R:" ++ f],
   ["map:" ++ h, "R:" ++ g, "map:" ++ f],
   ["R:" ++ h, "map:" ++ g, "map:" ++ f]]

theorem chain_leibniz_has_three_ordered_terms (f g h : String) :
    (chainLeibnizWords f g h).length = 3 := rfl

end EnvLean.ResidualNormalForm223

#print axioms EnvLean.ResidualNormalForm223.additive_cancellation
#print axioms EnvLean.ResidualNormalForm223.factor_multiplicity_is_not_idempotent
#print axioms EnvLean.ResidualNormalForm223.chain_leibniz_has_three_ordered_terms
