import Mathlib

set_option linter.style.header false

/-!
# Theory 246: finite boundary cost for addressed numeral folds

For a word of length `w`, a start position `s` crosses the block boundary at
position `b` exactly when `s < b < s + w`.  The candidate starts form an
interval of at most `w - 1` positions.  Taking a union over boundaries cannot
increase that bound beyond `(w - 1) * number_of_boundaries`, even when the
candidate intervals overlap.

This is the finite combinatorial boundary kernel.  It does **not** formalize
any prime-number estimate, normality theorem, or degree-uniform exceptional-set
bound used elsewhere in Theory 246.
-/

namespace EnvLean.Theory246Core

/-- Candidate starts of length-`w` words crossing the cut immediately before
position `b`.  Nat subtraction clips the interval at zero. -/
def crossingStarts (w b : ℕ) : Finset ℕ :=
  Finset.Ico (b + 1 - w) b

theorem crossing_start_mem {w b s : ℕ}
    (hleft : s < b) (hright : b < s + w) :
    s ∈ crossingStarts w b := by
  simp only [crossingStarts, Finset.mem_Ico]
  omega

theorem crossingStarts_card_le (w b : ℕ) :
    (crossingStarts w b).card ≤ w - 1 := by
  simp only [crossingStarts, Nat.card_Ico]
  omega

/-- The crossing-start cost of any finite family of cuts, without assuming
that the individual windows are disjoint. -/
theorem crossing_starts_union_card_le (w : ℕ) (cuts : Finset ℕ) :
    (cuts.biUnion (crossingStarts w)).card ≤ cuts.card * (w - 1) := by
  calc
    (cuts.biUnion (crossingStarts w)).card
        ≤ ∑ b ∈ cuts, (crossingStarts w b).card := Finset.card_biUnion_le
    _ ≤ ∑ _b ∈ cuts, (w - 1) := by
      apply Finset.sum_le_sum
      intro b _
      exact crossingStarts_card_le w b
    _ = cuts.card * (w - 1) := by simp

end EnvLean.Theory246Core

#print axioms EnvLean.Theory246Core.crossing_start_mem
#print axioms EnvLean.Theory246Core.crossingStarts_card_le
#print axioms EnvLean.Theory246Core.crossing_starts_union_card_le
