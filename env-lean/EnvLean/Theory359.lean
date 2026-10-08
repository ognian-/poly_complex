import Mathlib

/- These reusable kernels formalize saturation and retained diagonal choices.
   Native incidences, geometric maps and analytic domains remain premises. -/
namespace Theory359

theorem finite_cap_saturation {ι : Type*} (s : Finset ι)
    (f : ι → ℝ) (cap : ℝ)
    (hle : ∀ i ∈ s, f i ≤ cap)
    (hsum : ∑ i ∈ s, f i = (s.card : ℝ) * cap) :
    ∀ i ∈ s, f i = cap := by
  have hz : ∑ i ∈ s, (cap - f i) = 0 := by
    simp only [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul]
    rw [hsum]
    ring
  have hnonneg : ∀ i ∈ s, 0 ≤ cap - f i := by
    intro i hi
    exact sub_nonneg.mpr (hle i hi)
  intro i hi
  have h := (Finset.sum_eq_zero_iff_of_nonneg hnonneg).mp hz i hi
  linarith

theorem positive_superposition_bound {ι : Type*} (s : Finset ι)
    (a g : ι → ℝ) (cap : ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i)
    (hg : ∀ i ∈ s, |g i| ≤ cap) :
    |∑ i ∈ s, a i * g i| ≤ (∑ i ∈ s, a i) * cap := by
  calc
    |∑ i ∈ s, a i * g i| ≤ ∑ i ∈ s, |a i * g i| :=
      Finset.abs_sum_le_sum_abs _ _
    _ = ∑ i ∈ s, a i * |g i| := by
      apply Finset.sum_congr rfl
      intro i hi
      rw [abs_mul, abs_of_nonneg (ha i hi)]
    _ ≤ ∑ i ∈ s, a i * cap := by
      apply Finset.sum_le_sum
      intro i hi
      exact mul_le_mul_of_nonneg_left (hg i hi) (ha i hi)
    _ = (∑ i ∈ s, a i) * cap := by rw [Finset.sum_mul]

theorem retained_diagonal_kernel {ι R : Type*} [AddGroup R]
    (j : ι) (f : ι → R) :
    (∀ i, f i - f j = 0) ↔ (∃ a : R, ∀ i, f i = a) := by
  constructor
  · intro h
    exact ⟨f j, fun i => sub_eq_zero.mp (h i)⟩
  · rintro ⟨a, h⟩ i
    rw [h i, h j, sub_self]

#print axioms finite_cap_saturation
#print axioms positive_superposition_bound
#print axioms retained_diagonal_kernel
end Theory359
