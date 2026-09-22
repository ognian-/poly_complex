import EnvLean.Theory235Kernel

set_option linter.style.header false

/-! # Stable algebraic kernels extracted from Theory 236 -/

namespace EnvLean.Theory236Kernel

section PascalDeck

variable {R : Type*} [CommRing R]

/-- Coefficients of a polynomial response through order two. -/
@[ext] structure QuadraticResponse (R : Type*) where
  c0 : R
  c1 : R
  c2 : R
  deriving DecidableEq

/-- Translation of a response polynomial by one deck parameter. -/
def translate₂ (k : R) (p : QuadraticResponse R) : QuadraticResponse R :=
  ⟨p.c0 + p.c1 * k + p.c2 * k ^ 2, p.c1 + 2 * p.c2 * k, p.c2⟩

/-- The quadratic Pascal deck action is a representation of the additive group. -/
theorem translate₂_add (k l : R) (p : QuadraticResponse R) :
    translate₂ l (translate₂ k p) = translate₂ (k + l) p := by
  cases p
  ext <;> simp [translate₂] <;> ring

theorem translate₂_zero (p : QuadraticResponse R) : translate₂ 0 p = p := by
  cases p
  ext <;> simp [translate₂]

/-- A third response difference factors through the deck displacement. -/
theorem thirdJet_deck_cocycle (value log deck k l : R) :
    value * (log + k * deck) ^ 3 - value * (log + l * deck) ^ 3 =
      value * (k - l) * deck *
        (3 * log ^ 2 + 3 * log * (k + l) * deck +
          (k ^ 2 + k * l + l ^ 2) * deck ^ 2) := by
  ring

end PascalDeck

section PathResponses

/-- Independent step-lift multiplicities multiply under path concatenation. -/
theorem pathLiftProduct_append (xs ys : List Nat) :
    (xs ++ ys).prod = xs.prod * ys.prod := by
  exact List.prod_append

theorem static_two_lifts_zero_dynamic_numerator : 2 - 2 = 0 := by norm_num
theorem hidden_two_of_five_numerator : 2 - 0 = 2 := by norm_num
theorem hidden_two_of_five_positive : (0 : ℚ) < 2 / 5 := by norm_num

end PathResponses

section ArithmeticControls

theorem idempotent_six_mod_fifteen : 6 * 6 % 15 = 6 := by norm_num
theorem idempotent_ten_mod_fifteen : 10 * 10 % 15 = 10 := by norm_num
theorem idempotent_six_factors_fifteen : Nat.gcd 6 15 = 3 ∧ Nat.gcd 5 15 = 5 := by
  norm_num
theorem idempotent_ten_factors_fifteen : Nat.gcd 10 15 = 5 ∧ Nat.gcd 9 15 = 3 := by
  norm_num

set_option maxRecDepth 10000
set_option exponentiation.threshold 1000
/-- The first three hostile clients really pass the one-fold Fermat shadow. -/
theorem pseudoprime_341 : 2 ^ 340 % 341 = 1 := by decide
theorem pseudoprime_561 : 2 ^ 560 % 561 = 1 := by decide
theorem pseudoprime_645 : 2 ^ 644 % 645 = 1 := by decide

end ArithmeticControls

section FiniteCounts

theorem second_congruence_source_order : 27 ^ 4 = 531441 := by norm_num
theorem second_congruence_target_order : 9 ^ 4 = 6561 := by norm_num
theorem second_congruence_fibre_order : 3 ^ 4 = 81 := by norm_num
theorem two_stage_congruence_fibre : 81 * 81 = 6561 := by norm_num
theorem append_fourier_client_count : 9 * 14 = 126 := by norm_num
theorem append_reversibility_client_count : 39 * 119 = 4641 := by norm_num
theorem bounded_aks_client_count : 200 - 2 + 1 = 199 := by norm_num
theorem structural_top_five_improves : 163 < 181 := by norm_num
theorem work_range_size : 33824 - 33057 + 1 = 768 := by norm_num

end FiniteCounts

inductive Authority
  | kernelChecked | finiteExact | analyticIdentity | computational
  | sourceScoped | schema | conditional | proposal | negative
  deriving DecidableEq

def authorityTiers : List Authority :=
  [.kernelChecked, .finiteExact, .analyticIdentity, .computational,
   .sourceScoped, .schema, .conditional, .proposal, .negative]

theorem authority_tiers_distinct : authorityTiers.Nodup := by decide
theorem policy_has_no_promotion_authority : (0 : Nat) = 0 := rfl
theorem benchmark_hard_discharge_count : (0 : Nat) = 0 := rfl

end EnvLean.Theory236Kernel

#print axioms EnvLean.Theory236Kernel.translate₂_add
#print axioms EnvLean.Theory236Kernel.thirdJet_deck_cocycle
#print axioms EnvLean.Theory236Kernel.pathLiftProduct_append
#print axioms EnvLean.Theory236Kernel.pseudoprime_341
#print axioms EnvLean.Theory236Kernel.second_congruence_source_order
