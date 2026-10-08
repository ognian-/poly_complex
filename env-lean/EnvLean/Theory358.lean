import Mathlib

/- Reusable norm/cycle lower bounds. The literal integral chains and the
   angular homotopy theorem remain separate mathematical premises. -/
namespace Theory358

theorem retained_cycle_bound {ι : Type*} (s : Finset ι)
    (c g : ι → ℝ) (r : ℝ) (hr : 0 ≤ r)
    (hg : ∀ i ∈ s, |g i| ≤ r) :
    |∑ i ∈ s, c i * g i| ≤ (∑ i ∈ s, |c i|) * r := by
  calc
    |∑ i ∈ s, c i * g i| ≤ ∑ i ∈ s, |c i * g i| :=
      Finset.abs_sum_le_sum_abs _ _
    _ = ∑ i ∈ s, |c i| * |g i| := by simp only [abs_mul]
    _ ≤ ∑ i ∈ s, |c i| * r := by
      apply Finset.sum_le_sum
      intro i hi
      exact mul_le_mul_of_nonneg_left (hg i hi) (abs_nonneg _)
    _ = (∑ i ∈ s, |c i|) * r := by rw [Finset.sum_mul]

theorem sharp_radius_from_retained_cycle
    {t r : ℝ} (lower : |t| ≤ 8 * r) : |t| / 8 ≤ r := by
  linarith

theorem centered_integer_distance (t : ℝ) (k : ℤ)
    (ht : |t| ≤ 1 / 2) : |t| ≤ |t + (k : ℝ)| := by
  have htl := (abs_le.mp ht).1
  have htu := (abs_le.mp ht).2
  by_cases hz : k = 0
  · simp [hz]
  by_cases hp : 1 ≤ k
  · have hkr : (1 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hp
    have hs : 0 ≤ t + (k : ℝ) := by linarith
    rw [abs_of_nonneg hs]
    exact abs_le.mpr ⟨by linarith, by linarith⟩
  · have hn : k ≤ -1 := by omega
    have hkr : (k : ℝ) ≤ -1 := by exact_mod_cast hn
    have hs : t + (k : ℝ) ≤ 0 := by linarith
    rw [abs_of_nonpos hs]
    exact abs_le.mpr ⟨by linarith, by linarith⟩

#print axioms retained_cycle_bound
#print axioms sharp_radius_from_retained_cycle
#print axioms centered_integer_distance
end Theory358
