import Mathlib

/-! Reusable algebraic kernels only. No geometric, integral-period, or
analytic completion claim is formalized by these lemmas. -/
namespace Theory296

theorem involutive_cocycle {G : Type*} [Group G] (σ : G ≃* G)
    (hσ : ∀ x, σ (σ x) = x) (b : G) :
    σ (b⁻¹ * σ b) = (b⁻¹ * σ b)⁻¹ := by
  simp only [map_mul, map_inv, hσ, mul_inv_rev, inv_inv]

theorem invariant_factor {G : Type*} [Group G] (σ : G ≃* G)
    (b r : G) (hr : σ r = r⁻¹) (hb : σ b = b * (r * r)) :
    σ (b * r) = b * r := by
  rw [map_mul, hb, hr]
  group

theorem integral_fill_lift {V W V' W' : Type*}
    [AddCommGroup V] [AddCommGroup W] [AddCommGroup V'] [AddCommGroup W']
    (d : V →+ W) (e : V' →+ W') (i : V' →+ V) (j : W' →+ W)
    (p : W →+ W') (h : W →+ V)
    (chain : ∀ x, d (i x) = j (e x))
    (retract : ∀ z, d (h z) = z - j (p z))
    (z : W) (w : V') (hw : e w = p z) : d (i w + h z) = z := by
  rw [map_add, chain, hw, retract]
  abel

theorem branch_half_residue (k : ℤ) :
    (-(1 + 2 * (k : ℚ)) ^ 2 / 2) - (-1 / 2 : ℚ) =
      -2 * ((k : ℚ) + (k : ℚ)^2) := by ring

#print axioms involutive_cocycle
#print axioms invariant_factor
#print axioms integral_fill_lift
#print axioms branch_half_residue

end Theory296
