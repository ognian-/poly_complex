import Mathlib

/-!
The integral-generation kernel of Theory261's character-stabilizer argument.
This proves an additive-group annihilator identity, not Tannakian realization,
cycle production, Smith-normal-form implementation, or the Hodge conjecture.
-/

namespace Theory261

variable {M G : Type*} [AddCommGroup M] [AddCommGroup G]

def Annihilates (e : M →+ G) (S : Set M) : Prop :=
  ∀ x ∈ S, e x = 0

theorem annihilates_closure_iff (e : M →+ G) (S : Set M) :
    Annihilates e (AddSubgroup.closure S : Set M) ↔ Annihilates e S := by
  constructor
  · intro h x hx
    exact h x (AddSubgroup.subset_closure hx)
  · intro h x hx
    have hle : AddSubgroup.closure S ≤ e.ker :=
      (AddSubgroup.closure_le e.ker).mpr (by
        intro y hy
        exact h y hy)
    exact hle hx

theorem same_generated_subgroup_same_annihilator (e : M →+ G)
    (S T : Set M) (h : AddSubgroup.closure S = AddSubgroup.closure T) :
    Annihilates e S ↔ Annihilates e T := by
  rw [← annihilates_closure_iff e S, h, annihilates_closure_iff e T]

theorem generators_determine_target_annihilator (e : M →+ G)
    (S : Set M) (K : AddSubgroup M) (h : AddSubgroup.closure S = K) :
    Annihilates e S ↔ Annihilates e (K : Set M) := by
  rw [← annihilates_closure_iff e S, h]

end Theory261
