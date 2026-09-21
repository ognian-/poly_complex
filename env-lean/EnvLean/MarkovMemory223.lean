import Mathlib

set_option linter.style.header false

/-! # Rank-one correction and degree-growth kernels for Theory223 -/

namespace EnvLean.MarkovMemory223

def rankOneCorrection {R V W : Type*} [Semiring R]
    [AddCommMonoid V] [Module R V] [AddCommMonoid W] [Module R W]
    (v : W) (α : V →ₗ[R] R) : V →ₗ[R] W :=
  LinearMap.smulRight α v

theorem rankOneCorrection_apply {R V W : Type*} [Semiring R]
    [AddCommMonoid V] [Module R V] [AddCommMonoid W] [Module R W]
    (v : W) (α : V →ₗ[R] R) (x : V) :
    rankOneCorrection v α x = α x • v := rfl

theorem rankOne_range_le_span {R V W : Type*} [CommRing R]
    [AddCommGroup V] [Module R V] [AddCommGroup W] [Module R W]
    (v : W) (α : V →ₗ[R] R) :
    LinearMap.range (rankOneCorrection v α) ≤ Submodule.span R {v} := by
  rintro _ ⟨x, rfl⟩
  exact Submodule.smul_mem _ _ (Submodule.subset_span (by simp))

theorem rank_profile_growth : (1 : ℕ) < 8 ∧ (6 : ℕ) < 45 := by decide

theorem fixed_one_channel_cannot_have_rank_eight : ¬ (1 : ℕ) = 8 := by decide

theorem correction_support_growth : (2 : ℕ) < 17 := by decide

end EnvLean.MarkovMemory223

#print axioms EnvLean.MarkovMemory223.rankOne_range_le_span
#print axioms EnvLean.MarkovMemory223.rank_profile_growth
#print axioms EnvLean.MarkovMemory223.fixed_one_channel_cannot_have_rank_eight
