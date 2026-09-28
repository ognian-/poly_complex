import Mathlib

namespace Theory311
variable {R : Type*} [Ring R]

/-- Removing a subordinate projector leaves another projector. This does
not supply the geometric nilpotence or realization hypotheses. -/
theorem subordinate_difference (q p : R) (hq : q*q=q) (hp : p*p=p)
    (hqp : q*p=p) (hpq : p*q=p) :
    (q-p)*(q-p)=q-p := by
  calc
    (q-p)*(q-p)=q*q-q*p-p*q+p*p := by noncomm_ring
    _=q-p := by rw [hq,hqp,hpq,hp]; abel

/-- A nilpotent residual between subordinate idempotents is zero. Useful
after an actual normalized retract and a source-scoped nilpotence premise. -/
theorem subordinate_equal (q p : R) (hq : q*q=q) (hp : p*p=p)
    (hqp : q*p=p) (hpq : p*q=p) (hn : IsNilpotent (q-p)) : q=p := by
  apply sub_eq_zero.mp
  exact (show IsIdempotentElem (q-p) from
    subordinate_difference q p hq hp hqp hpq).eq_zero_of_isNilpotent hn

#print axioms subordinate_difference
#print axioms subordinate_equal
end Theory311
