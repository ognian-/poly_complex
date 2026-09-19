import EnvLean.AnnularTLAction

set_option linter.style.header false

/-!
# Noncrossing guards for link patterns

This module separates the order-topological predicate from finite Catalan
enumeration.  A matching is noncrossing when no two of its chords interleave
in the chosen linear cut of the boundary circle.  The predicate is invariant
under every order isomorphism, including changes of coordinates.
-/

namespace EnvLean.AnnularTLNoncrossing

open EnvLean.PerfectMatching
open EnvLean.AnnularTLAction

variable {α β R : Type*}

/-- Two unoriented chords cross when their ordered endpoint intervals
strictly interleave.  Endpoint order inside either chord is irrelevant. -/
def ChordsCross [LinearOrder α] (a b c d : α) : Prop :=
  (min a b < min c d ∧ min c d < max a b ∧ max a b < max c d) ∨
  (min c d < min a b ∧ min a b < max c d ∧ max c d < max a b)

theorem chordsCross_swap_chords [LinearOrder α] (a b c d : α) :
    ChordsCross a b c d ↔ ChordsCross c d a b := by
  simp only [ChordsCross]
  tauto

theorem chordsCross_swap_left [LinearOrder α] (a b c d : α) :
    ChordsCross b a c d ↔ ChordsCross a b c d := by
  simp [ChordsCross, min_comm, max_comm]

theorem chordsCross_swap_right [LinearOrder α] (a b c d : α) :
    ChordsCross a b d c ↔ ChordsCross a b c d := by
  simp [ChordsCross, min_comm, max_comm]

theorem not_chordsCross_self [LinearOrder α] (a b : α) :
    ¬ ChordsCross a b a b := by
  simp [ChordsCross]

/-- Strict interleaving is an invariant of an order isomorphism. -/
theorem chordsCross_orderIso_iff [LinearOrder α] [LinearOrder β]
    (equiv : α ≃o β) (a b c d : α) :
    ChordsCross (equiv a) (equiv b) (equiv c) (equiv d) ↔
      ChordsCross a b c d := by
  simp [ChordsCross]

/-- A perfect matching whose chords do not cross in a fixed linear cut. -/
def Noncrossing [LinearOrder α] (matching : Matching α) : Prop :=
  ∀ first second,
    ¬ ChordsCross first (matching.partner first)
      second (matching.partner second)

/-- Noncrossing is independent of an order-preserving change of labels. -/
theorem noncrossing_relabel_orderIso [LinearOrder α] [LinearOrder β]
    (matching : Matching α) (equiv : α ≃o β)
    (noncrossing : Noncrossing matching) :
    Noncrossing (matching.transport equiv.toEquiv) := by
  intro first second crossing
  apply noncrossing (equiv.symm first) (equiv.symm second)
  apply (chordsCross_orderIso_iff equiv _ _ _ _).mp
  simpa [Matching.transport_partner] using crossing

/-- Consequently noncrossing is exactly preserved, rather than merely
reflected, by an order isomorphism. -/
theorem noncrossing_relabel_orderIso_iff [LinearOrder α] [LinearOrder β]
    (matching : Matching α) (equiv : α ≃o β) :
    Noncrossing (matching.transport equiv.toEquiv) ↔ Noncrossing matching := by
  constructor
  · intro relabelled
    have pulledBack :=
      noncrossing_relabel_orderIso (matching.transport equiv.toEquiv)
        equiv.symm relabelled
    simpa [Matching.transport_trans] using pulledBack
  · exact noncrossing_relabel_orderIso matching equiv

/-- Reconnecting a pair which is already present leaves both the matching
and its noncrossing certificate unchanged. -/
theorem noncrossing_reconnect_of_paired [LinearOrder α] [DecidableEq α]
    (matching : Matching α) {left right : α}
    (noncrossing : Noncrossing matching)
    (paired : matching.Paired left right) :
    Noncrossing (matching.reconnect left right) := by
  rw [matching.reconnect_eq_self_of_paired paired]
  exact noncrossing

/-- The already-paired branch of a Temperley--Lieb generator preserves the
noncrossing sector over every coefficient semiring.  The genuinely planar
adjacent-reconnection branch needs a cyclic-order/adjacency package and is
deliberately not smuggled into this theorem. -/
theorem generator_preserves_noncrossing_of_paired
    [LinearOrder α] [DecidableEq α] [CommSemiring R]
    (delta : R) (matching : Matching α) {left right : α}
    (noncrossing : Noncrossing matching)
    (paired : matching.Paired left right) :
    Noncrossing (generator delta left right matching).matching := by
  exact noncrossing_reconnect_of_paired matching noncrossing paired

end EnvLean.AnnularTLNoncrossing

#print axioms EnvLean.AnnularTLNoncrossing.chordsCross_orderIso_iff
#print axioms EnvLean.AnnularTLNoncrossing.noncrossing_relabel_orderIso_iff
#print axioms EnvLean.AnnularTLNoncrossing.generator_preserves_noncrossing_of_paired
