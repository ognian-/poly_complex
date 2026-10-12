import Mathlib

/-! Abstract reusable kernels. Concrete matrix KKT certificates, completed
modules, source hypotheses and geometric realizations are proved separately. -/
namespace Theory390PositiveTrace

theorem trace_composite_injective
    {R M N : Type*} [Ring R] [AddCommGroup M] [AddCommGroup N]
    [Module R M] [Module R N] [NoZeroSMulDivisors R M]
    (f : M →ₗ[R] N) (g : N →ₗ[R] M) (r : R) (hr : r ≠ 0)
    (h : ∀ x, g (f x) = r • x) : Function.Injective f := by
  intro x y hxy
  have hf : f (x - y) = 0 := by simp [map_sub, hxy]
  have hz : r • (x - y) = 0 := by rw [← h, hf, map_zero]
  exact sub_eq_zero.mp ((eq_zero_or_eq_zero_of_smul_eq_zero hz).resolve_left hr)

theorem cone_energy_minimum
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {ι : Type*} [Fintype ι] (x v : E) (dual slack : ι → ℝ)
    (hd : ∀ i, 0 ≤ dual i) (hs : ∀ i, 0 ≤ slack i)
    (stationarity : inner ℝ x v = ∑ i, dual i * slack i) :
    inner ℝ x x ≤ inner ℝ (x + v) (x + v) := by
  have h : 0 ≤ inner ℝ x v := by
    rw [stationarity]
    exact Finset.sum_nonneg (fun i _ => mul_nonneg (hd i) (hs i))
  rw [real_inner_add_add_self]
  have hv : 0 ≤ inner ℝ v v := real_inner_self_nonneg
  nlinarith

theorem independent_two_five_norm_image (a b c : ℤ)
    (h2 : a = 2 * b) (h5 : b = 5 * c) : 10 ∣ a := by
  refine ⟨c, ?_⟩
  rw [h2, h5]
  ring

#print axioms trace_composite_injective
#print axioms cone_energy_minimum
#print axioms independent_two_five_norm_image
end Theory390PositiveTrace
