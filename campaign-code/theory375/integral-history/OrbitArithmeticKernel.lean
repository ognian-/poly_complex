import Mathlib

namespace Theory375

/-- The actual native stabilizer/intersection argument is an external input. -/
theorem unit_period_excludes_three_divisibility (a : ℤ) : 3 * a ≠ 1 := by
  omega

/-- Arithmetic last step of the native orbit bound; orbit-stabilizer and the
geometric stabilizer bound are explicit hypotheses, not formalized geometry. -/
theorem orbit_card_at_least_twenty_seven (orbit stabilizer : ℕ)
    (hcard : orbit * stabilizer = 81) (hstab : stabilizer ≤ 3) :
    27 ≤ orbit := by
  nlinarith

/-- The entropy equality candidate uses these actual externally computed sizes. -/
theorem concrete_orbit_card : 27 * 3 = (81 : ℕ) := by
  norm_num

end Theory375
