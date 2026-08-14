import Mathlib

set_option linter.style.header false

/-!
# Work 66: literal signed-monomial faces versus a factored DAG

For

`p_n = ∏ i : Fin n, (1 + x_i)`

the distributive expansion is indexed by all subsets of `Fin n`.  A flat
literal face-sum presentation records, for every such squarefree monomial,
the number of positive and negative active faces carrying it.  Its coefficient
is their signed difference.  The structure also records active faces on all
other monomials in `otherActive`; omitting their individual names can only make
the lower bound weaker.

The theorem `cube_activeFaces_lower_bound` proves that coefficient `1` at all
`2^n` squarefree monomials forces at least `2^n` active faces.  The explicit
expanded signature attains equality.  Separately, `sharedDAGSize` counts the
`n` additions and `n-1` binary multiplications in the concrete factored DAG,
and is at most `2*n`.  No geometric carrier, unrestricted circuit-minimality,
or Morse/circuit inequality is asserted here.
-/

namespace EnvLean.CarrierSignature

open BigOperators

abbrev SquarefreeMonomial (n : ℕ) := Finset (Fin n)

/-- Positive/negative literal active-face multiplicities on the support of
`p_n`, plus a count of active faces on every other monomial. -/
structure FlatLiteralSignature (n : ℕ) where
  positive : SquarefreeMonomial n → ℕ
  negative : SquarefreeMonomial n → ℕ
  otherActive : ℕ

/-- The signed coefficient represented at one squarefree monomial. -/
def FlatLiteralSignature.coeff (σ : FlatLiteralSignature n)
    (monomial : SquarefreeMonomial n) : ℤ :=
  (σ.positive monomial : ℤ) - σ.negative monomial

/-- Total active faces, including faces outside the squarefree target support. -/
def FlatLiteralSignature.activeFaces (σ : FlatLiteralSignature n) : ℕ :=
  (∑ monomial : SquarefreeMonomial n,
    (σ.positive monomial + σ.negative monomial)) + σ.otherActive

/-- Coefficient `l1` norm on the squarefree target support. -/
def FlatLiteralSignature.coefficientL1 (σ : FlatLiteralSignature n) : ℕ :=
  ∑ monomial : SquarefreeMonomial n, (σ.coeff monomial).natAbs

/-- The coefficient `l1` norm of `p_n`: one for every subset monomial. -/
def cubeCoefficientL1 (n : ℕ) : ℕ :=
  ∑ _monomial : SquarefreeMonomial n, 1

/-- Distributive expansion of `p_n`, valid in every commutative semiring. -/
theorem product_one_add_expansion {R : Type*} [CommSemiring R]
    (x : Fin n → R) :
    (∏ i, (1 + x i)) =
      ∑ monomial : SquarefreeMonomial n, ∏ i ∈ monomial, x i := by
  simpa using
    (Finset.prod_one_add (f := x) (Finset.univ : Finset (Fin n)))

/-- There are exactly `2^n` subset monomials in the expansion. -/
theorem cubeCoefficientL1_eq_two_pow (n : ℕ) :
    cubeCoefficientL1 n = 2 ^ n := by
  simp [cubeCoefficientL1, Fintype.card_finset]

/-- The signed triangle inequality: coefficient `l1` never exceeds the
number of literal active faces, including possible off-support faces. -/
theorem coefficientL1_le_activeFaces (σ : FlatLiteralSignature n) :
    σ.coefficientL1 ≤ σ.activeFaces := by
  unfold FlatLiteralSignature.coefficientL1
    FlatLiteralSignature.activeFaces FlatLiteralSignature.coeff
  have hsum :
      (∑ monomial : SquarefreeMonomial n,
        ((σ.positive monomial : ℤ) - σ.negative monomial).natAbs) ≤
      ∑ monomial : SquarefreeMonomial n,
        (σ.positive monomial + σ.negative monomial) := by
    exact Finset.sum_le_sum fun monomial _ ↦ by
      simpa using Int.natAbs_sub_le
        (σ.positive monomial : ℤ) (σ.negative monomial : ℤ)
  omega

/-- The genuine flat signed-monomial lower bound for `p_n`. -/
theorem cube_activeFaces_lower_bound (σ : FlatLiteralSignature n)
    (hcoeff : ∀ monomial, σ.coeff monomial = 1) :
    2 ^ n ≤ σ.activeFaces := by
  rw [← cubeCoefficientL1_eq_two_pow]
  calc
    cubeCoefficientL1 n = σ.coefficientL1 := by
      simp [cubeCoefficientL1, FlatLiteralSignature.coefficientL1, hcoeff]
    _ ≤ σ.activeFaces := coefficientL1_le_activeFaces σ

/-- The literal expanded presentation: one positive face per subset monomial. -/
def expandedSignature (n : ℕ) : FlatLiteralSignature n where
  positive := fun _ ↦ 1
  negative := fun _ ↦ 0
  otherActive := 0

theorem expandedSignature_coeff (monomial : SquarefreeMonomial n) :
    (expandedSignature n).coeff monomial = 1 := by
  simp [FlatLiteralSignature.coeff, expandedSignature]

/-- The lower bound is sharp in the literal face-sum model. -/
theorem expandedSignature_activeFaces (n : ℕ) :
    (expandedSignature n).activeFaces = 2 ^ n := by
  simp [FlatLiteralSignature.activeFaces, expandedSignature,
    Fintype.card_finset]

/-- Operation count of the displayed factored binary DAG: `n` additions and
`n-1` multiplications (the `n=0` circuit is the constant leaf). -/
def sharedDAGSize (n : ℕ) : ℕ := n + (n - 1)

theorem sharedDAGSize_linear (n : ℕ) : sharedDAGSize n ≤ 2 * n := by
  unfold sharedDAGSize
  omega

theorem sharedDAGSize_exact {n : ℕ} (hn : 0 < n) :
    sharedDAGSize n = 2 * n - 1 := by
  unfold sharedDAGSize
  omega

/-- From `n=3` onward, the displayed linear DAG is strictly smaller than the
literal coefficient support. -/
theorem sharedDAGSize_lt_two_pow {n : ℕ} (hn : 3 ≤ n) :
    sharedDAGSize n < 2 ^ n := by
  induction n, hn using Nat.le_induction with
  | base => norm_num [sharedDAGSize]
  | succ n hn ih =>
      calc
        sharedDAGSize (n + 1) ≤ 2 * sharedDAGSize n := by
          unfold sharedDAGSize
          omega
        _ < 2 * (2 ^ n) := by omega
        _ = 2 ^ (n + 1) := by simp [pow_succ, Nat.mul_comm]

/-- The formal Work-66 separation: an exponential literal-face lower bound
and a concrete linear shared/factored DAG upper bound for the same family. -/
theorem flat_face_vs_shared_dag (σ : FlatLiteralSignature n)
    (hcoeff : ∀ monomial, σ.coeff monomial = 1) :
    2 ^ n ≤ σ.activeFaces ∧ sharedDAGSize n ≤ 2 * n :=
  ⟨cube_activeFaces_lower_bound σ hcoeff, sharedDAGSize_linear n⟩

/-- The strict finite gap, combined with the literal active-face lower bound. -/
theorem flat_face_strict_gap {n : ℕ} (hn : 3 ≤ n)
    (σ : FlatLiteralSignature n)
    (hcoeff : ∀ monomial, σ.coeff monomial = 1) :
    sharedDAGSize n < 2 ^ n ∧ 2 ^ n ≤ σ.activeFaces :=
  ⟨sharedDAGSize_lt_two_pow hn, cube_activeFaces_lower_bound σ hcoeff⟩

/-- The same separation stated directly in the two complexity measures. -/
theorem sharedDAGSize_lt_activeFaces {n : ℕ} (hn : 3 ≤ n)
    (σ : FlatLiteralSignature n)
    (hcoeff : ∀ monomial, σ.coeff monomial = 1) :
    sharedDAGSize n < σ.activeFaces :=
  lt_of_lt_of_le (sharedDAGSize_lt_two_pow hn)
    (cube_activeFaces_lower_bound σ hcoeff)

end EnvLean.CarrierSignature
