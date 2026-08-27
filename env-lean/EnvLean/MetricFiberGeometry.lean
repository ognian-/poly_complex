import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Metric release maps and sections

A nonexpanding release makes every right-inverse section noncontracting.  If
the section is nonexpanding too, it is an isometric embedding.  This is the
generic metric core used by Work 164; the choice of metrics remains explicit.
-/

namespace EnvLean.MetricFiberGeometry

open Function

variable {R S : Type*} [PseudoMetricSpace R] [PseudoMetricSpace S]

def Nonexpanding (q : R → S) : Prop :=
  ∀ left right, dist (q left) (q right) ≤ dist left right

theorem section_noncontracting (q : R → S) (sigma : S → R)
    (releaseNonexpanding : Nonexpanding q)
    (rightInverse : RightInverse sigma q) (left right : S) :
    dist left right ≤ dist (sigma left) (sigma right) := by
  calc
    dist left right = dist (q (sigma left)) (q (sigma right)) := by
      rw [rightInverse left, rightInverse right]
    _ ≤ dist (sigma left) (sigma right) :=
      releaseNonexpanding (sigma left) (sigma right)

theorem section_isometry_of_nonexpanding (q : R → S) (sigma : S → R)
    (releaseNonexpanding : Nonexpanding q)
    (sectionNonexpanding : Nonexpanding sigma)
    (rightInverse : RightInverse sigma q) : Isometry sigma := by
  apply Isometry.of_dist_eq
  intro left right
  apply le_antisymm
  · exact sectionNonexpanding left right
  · exact section_noncontracting q sigma releaseNonexpanding rightInverse left right

end EnvLean.MetricFiberGeometry
