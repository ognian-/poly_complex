import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Tokenized Boolean-cell routes

This file formalizes only the Work-170 generic core.  Corners are subsets of
the finite axis type, maximal monotone routes are permutations, all routes
have the same full endpoint, and coordinate correction preserves the released
base and commutes across indices.  It does not construct permutohedral cells
or a staircase chain map.
-/

namespace EnvLean.RouteCellCore

open Function

abbrev Corner (q : Nat) := Finset (Fin q)

abbrev Route (q : Nat) := Equiv.Perm (Fin q)

/-- The syntax-to-route correspondence retains the complete axis order. -/
def permutationRouteEquiv (q : Nat) : Equiv.Perm (Fin q) ≃ Route q :=
  Equiv.refl _

theorem corner_count (q : Nat) : Fintype.card (Corner q) = 2 ^ q := by
  simp [Corner]

theorem route_count (q : Nat) : Fintype.card (Route q) = Nat.factorial q := by
  rw [Fintype.card_perm, Fintype.card_fin]

/-- The partial state after the first `k` route positions. -/
def routePrefix {q : Nat} (route : Route q) (k : Nat) : Corner q :=
  Finset.univ.filter fun axis => (route.symm axis).val < k

theorem routePrefix_zero {q : Nat} (route : Route q) :
    routePrefix route 0 = ∅ := by
  ext axis
  simp [routePrefix]

theorem routePrefix_full {q : Nat} (route : Route q) :
    routePrefix route q = Finset.univ := by
  ext axis
  simp [routePrefix]

theorem routePrefix_monotone {q k l : Nat} (route : Route q) (h : k ≤ l) :
    routePrefix route k ⊆ routePrefix route l := by
  intro axis haxis
  simp only [routePrefix, Finset.mem_filter, Finset.mem_univ, true_and] at haxis ⊢
  omega

/-- A face keeps the root-axis type: it only deletes or inserts one axis. -/
def faceEmbed {q : Nat} (axis : Fin q) (executed : Bool)
    (corner : Corner q) : Corner q :=
  if executed then insert axis (corner.erase axis) else corner.erase axis

theorem faceEmbed_axis {q : Nat} (axis : Fin q) (executed : Bool)
    (corner : Corner q) :
    axis ∈ faceEmbed axis executed corner ↔ executed = true := by
  cases executed <;> simp [faceEmbed]

theorem faceEmbed_away {q : Nat} (axis other : Fin q) (executed : Bool)
    (corner : Corner q) (h : other ≠ axis) :
    other ∈ faceEmbed axis executed corner ↔ other ∈ corner := by
  cases executed <;> simp [faceEmbed, h]

/-- An axis relabelling transports the whole corner occurrence at once. -/
def relabelCorner {q : Nat} (symmetry : Equiv.Perm (Fin q))
    (corner : Corner q) : Corner q :=
  corner.map symmetry.toEmbedding

theorem relabelCorner_card {q : Nat} (symmetry : Equiv.Perm (Fin q))
    (corner : Corner q) :
    (relabelCorner symmetry corner).card = corner.card := by
  simp [relabelCorner]

structure RouteToken (q : Nat) where
  cellId : String
  order : Route q

/-- Keeping the order field prevents two permutations from becoming one
route token, regardless of any later display projection. -/
theorem routeToken_injective (q : Nat) (cellId : String) :
    Injective (fun order : Route q => RouteToken.mk cellId order) := by
  intro left right equality
  exact congrArg RouteToken.order equality

variable {I S D : Type*}

def releaseFamily (family : I → S × D) : I → S :=
  fun index => (family index).1

/-- Replace one defect coordinate by the selected zero/section value. -/
def correctAt [DecidableEq I] (selected : D) (index : I)
    (family : I → S × D) : I → S × D :=
  fun query => if query = index then ((family query).1, selected) else family query

theorem release_correctAt [DecidableEq I] (selected : D) (index : I)
    (family : I → S × D) :
    releaseFamily (correctAt selected index family) = releaseFamily family := by
  funext query
  by_cases h : query = index <;> simp [releaseFamily, correctAt, h]

theorem correctAt_idempotent [DecidableEq I] (selected : D) (index : I)
    (family : I → S × D) :
    correctAt selected index (correctAt selected index family) =
      correctAt selected index family := by
  funext query
  by_cases h : query = index <;> simp [correctAt, h]

theorem correctAt_commute [DecidableEq I] (selected : D) (left right : I)
    (family : I → S × D) :
    correctAt selected left (correctAt selected right family) =
      correctAt selected right (correctAt selected left family) := by
  by_cases hlr : left = right
  · subst right
    rfl
  · funext query
    have hrl : right ≠ left := Ne.symm hlr
    by_cases hl : query = left <;> by_cases hr : query = right <;>
      simp [correctAt, hl, hr, hlr, hrl]

end EnvLean.RouteCellCore
