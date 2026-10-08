import Mathlib

/- A reusable, degree-local promotion guard.  An actual retraction and chain
square reflect fillings.  This does not produce the maps, a geometric cell,
or an analytic/Hodge construction. -/
namespace Theory357

theorem boundary_reflection
    {C D B E : Type*} (i : C → D) (r : D → C)
    (dC : B → C) (dD : E → D) (j : E → B)
    (retract : ∀ c, r (i c) = c)
    (chain_square : ∀ e, r (dD e) = dC (j e))
    (c : C) (e : E) (filling : dD e = i c) :
    dC (j e) = c := by
  rw [← chain_square e, filling, retract c]

theorem no_new_filling_of_retained_nonboundary
    {C D B E : Type*} (i : C → D) (r : D → C)
    (dC : B → C) (dD : E → D) (j : E → B)
    (retract : ∀ c, r (i c) = c)
    (chain_square : ∀ e, r (dD e) = dC (j e))
    (c : C) (nonboundary : ∀ b, dC b ≠ c) :
    ∀ e, dD e ≠ i c := by
  intro e filling
  exact nonboundary (j e)
    (boundary_reflection i r dC dD j retract chain_square c e filling)

#print axioms boundary_reflection
#print axioms no_new_filling_of_retained_nonboundary
end Theory357
