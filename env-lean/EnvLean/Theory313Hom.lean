import Mathlib

namespace Theory313Hom

/-- The stable contraction kernel: a closed element is exact precisely when
its cohomological projection vanishes. The graded Hom and tensor sign formulas
which produce these hypotheses are proved in the accompanying mathematics,
not hidden inside this theorem. -/
theorem exact_iff_projection_zero
    {V H : Type*} [AddCommGroup V] [AddCommGroup H]
    (d k : V →+ V) (p : V →+ H) (i : H →+ V)
    (contraction : ∀ x, d (k x) + k (d x) = x - i (p x))
    (projection_boundary : ∀ x, p (d x) = 0)
    (r : V) (closed : d r = 0) :
    (∃ x, d x = r) ↔ p r = 0 := by
  constructor
  · rintro ⟨x, hx⟩
    rw [← hx]
    exact projection_boundary x
  · intro hp
    refine ⟨k r, ?_⟩
    have hr := contraction r
    simpa only [closed, hp, map_zero, add_zero, sub_zero] using hr

/-- Every primitive differs from a fixed one by a cohomological parameter
and an exact gauge. This retains all lower-component moduli, rather than
selecting a preferred primitive. Parameterization need not be injective. -/
theorem complete_primitive_decomposition
    {V H : Type*} [AddCommGroup V] [AddCommGroup H]
    (d k : V →+ V) (p : V →+ H) (i : H →+ V)
    (contraction : ∀ x, d (k x) + k (d x) = x - i (p x))
    (x x₀ r : V) (hx : d x = r) (hx₀ : d x₀ = r) :
    x = x₀ + i (p (x - x₀)) + d (k (x - x₀)) := by
  have hz : d (x - x₀) = 0 := by simp only [map_sub, hx, hx₀, sub_self]
  have hk := contraction (x - x₀)
  rw [hz, map_zero, add_zero] at hk
  rw [hk]
  abel

/-- With the differential-square and closed-inclusion hypotheses, the same
decomposition characterizes all solutions in both directions. -/
theorem primitive_iff_full_parameters
    {V H : Type*} [AddCommGroup V] [AddCommGroup H]
    (d k : V →+ V) (p : V →+ H) (i : H →+ V)
    (contraction : ∀ x, d (k x) + k (d x) = x - i (p x))
    (square_zero : ∀ x, d (d x) = 0)
    (inclusion_closed : ∀ t, d (i t) = 0)
    (x x₀ r : V) (base : d x₀ = r) :
    d x = r ↔ ∃ t l, x = x₀ + i t + d l := by
  constructor
  · intro hx
    exact ⟨p (x - x₀), k (x - x₀),
      complete_primitive_decomposition d k p i contraction x x₀ r hx base⟩
  · rintro ⟨t, l, rfl⟩
    simp only [map_add, base, inclusion_closed, square_zero, add_zero]

/-- A family of closed residuals has a solvable member iff its entire affine
cohomology family hits zero. The lower parameter carrier is unrestricted. -/
theorem full_family_solvable_iff
    {V H T : Type*} [AddCommGroup V] [AddCommGroup H]
    (d k : V →+ V) (p : V →+ H) (i : H →+ V)
    (contraction : ∀ x, d (k x) + k (d x) = x - i (p x))
    (projection_boundary : ∀ x, p (d x) = 0)
    (residual : T → V) (closed : ∀ t, d (residual t) = 0) :
    (∃ t x, d x = residual t) ↔ ∃ t, p (residual t) = 0 := by
  constructor
  · rintro ⟨t, x, hx⟩
    exact ⟨t, (exact_iff_projection_zero d k p i contraction
      projection_boundary (residual t) (closed t)).mp ⟨x, hx⟩⟩
  · rintro ⟨t, ht⟩
    obtain ⟨x, hx⟩ := (exact_iff_projection_zero d k p i contraction
      projection_boundary (residual t) (closed t)).mpr ht
    exact ⟨t, x, hx⟩

theorem transport_primitive
    {V : Type*} [AddCommGroup V] (d : V →+ V)
    (f t r : V) (solves : d f = r) : d (f + t) = r + d t := by
  rw [map_add, solves]

#print axioms exact_iff_projection_zero
#print axioms complete_primitive_decomposition
#print axioms primitive_iff_full_parameters
#print axioms full_family_solvable_iff
#print axioms transport_primitive

end Theory313Hom
