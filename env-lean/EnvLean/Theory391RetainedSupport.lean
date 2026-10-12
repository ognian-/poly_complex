import Mathlib

/-! The finite positive-support kernel used to reduce retained chain sections.
Concrete gasket matrices, optimization, infinite completions and Chow maps
are independently checked/proved; this file makes no claims about them. -/
namespace Theory391RetainedSupport

theorem nonnegative_zero_sum_term
    {ι : Type*} [Fintype ι] (a b : ι → ℝ)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (h : ∑ i, a i * b i = 0) (k : ι) : a k * b k = 0 := by
  classical
  have hle : a k * b k ≤ ∑ i, a i * b i :=
    Finset.single_le_sum (fun i _ => mul_nonneg (ha i) (hb i)) (Finset.mem_univ k)
  rw [h] at hle
  exact le_antisymm hle (mul_nonneg (ha k) (hb k))

theorem positive_section_uses_pure_owner
    {ι κ : Type*} [Fintype ι] [Fintype κ]
    (p : ι → κ → ℝ) (s : κ → ι → ℝ)
    (hp : ∀ i k, 0 ≤ p i k) (hs : ∀ k j, 0 ≤ s k j)
    (hcol : ∀ k, ∑ i, p i k = 1)
    (hoff : ∀ i j, i ≠ j → ∑ k, p i k * s k j = 0)
    (j : ι) (k : κ) (hpos : 0 < s k j) : p j k = 1 := by
  classical
  have others : ∀ i, i ≠ j → p i k = 0 := by
    intro i hij
    have hzero := nonnegative_zero_sum_term (p i) (fun q => s q j)
      (hp i) (fun q => hs q j) (hoff i j hij) k
    exact (mul_eq_zero.mp hzero).resolve_right (ne_of_gt hpos)
  calc
    p j k = ∑ i, p i k := by
      symm
      apply Finset.sum_eq_single j
      · intro i _ hij
        exact others i hij
      · simp
    _ = 1 := hcol k

#print axioms nonnegative_zero_sum_term
#print axioms positive_section_uses_pure_owner
end Theory391RetainedSupport
