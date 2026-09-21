import Mathlib

set_option linter.style.header false

/-! # Metric-shape algebra for Theory225 -/

namespace EnvLean.MetricShape225

/-- The degree-one normalized correlation of the two distinct cup lines. -/
def cupCorrelation (x : ℚ) : ℚ := x⁻¹

theorem cupCorrelation_two : cupCorrelation 2 = 1 / 2 := by
  norm_num [cupCorrelation]

theorem cupCorrelation_three : cupCorrelation 3 = 1 / 3 := by
  norm_num [cupCorrelation]

/-- A metric connection preserving both addressed lines would preserve their
correlation.  The exact degree-one values already contradict this between two
points of the positive chamber. -/
theorem two_distinct_cups_not_simultaneously_constant :
    cupCorrelation 2 ≠ cupCorrelation 3 := by
  norm_num [cupCorrelation]

theorem reciprocal_injective {x y : ℚ}
    (h : cupCorrelation x = cupCorrelation y) : x = y := by
  exact inv_injective (by simpa [cupCorrelation] using h)

/-- A second-fundamental-form packet keeps its tangential and normal parts
separate.  `purelyNormal` is structural, while full rank is a different field. -/
structure ShapePacket where
  sourceRank : ℕ
  tangentialRank : ℕ
  normalRank : ℕ

def purelyNormal (packet : ShapePacket) : Prop := packet.tangentialRank = 0

def boundedRanks : List ShapePacket :=
  [⟨1, 0, 1⟩, ⟨3, 0, 3⟩, ⟨12, 0, 12⟩]

theorem bounded_shape_packets_are_pure :
    ∀ packet ∈ boundedRanks, purelyNormal packet := by
  simp [boundedRanks, purelyNormal]

/-- The exact inverse-trace pinching excess found in degree two. -/
def pinchingExcess (x : ℚ) : ℚ := 2 * (x + 2) / (x * (x - 1) * (x + 1))

theorem pinchingExcess_at_four : pinchingExcess 4 = 1 / 5 := by
  norm_num [pinchingExcess]

theorem pinchingExcess_positive {x : ℚ} (hx : 1 < x) : 0 < pinchingExcess x := by
  have hx0 : 0 < x := lt_trans (by norm_num) hx
  have hm : 0 < x - 1 := sub_pos.mpr hx
  have hp : 0 < x + 1 := by linarith
  have hn : 0 < 2 * (x + 2) := by positivity
  exact div_pos hn (mul_pos (mul_pos hx0 hm) hp)

end EnvLean.MetricShape225

#print axioms EnvLean.MetricShape225.two_distinct_cups_not_simultaneously_constant
#print axioms EnvLean.MetricShape225.reciprocal_injective
#print axioms EnvLean.MetricShape225.pinchingExcess_positive
