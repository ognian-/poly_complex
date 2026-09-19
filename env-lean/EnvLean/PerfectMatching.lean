import Mathlib

set_option linter.style.header false

/-!
# Perfect matchings as fixed-point-free involutions

A finite link pattern is represented by its partner permutation.  The carrier
is not required to be finite in this foundational module; finiteness enters
only in the matrix and enumeration clients.
-/

namespace EnvLean.PerfectMatching

/-- A perfect matching is a fixed-point-free involutive permutation. -/
@[ext] structure Matching (α : Type*) where
  partner : Equiv.Perm α
  noFixed : ∀ x, partner x ≠ x
  involutive : Function.Involutive partner

namespace Matching

variable {α β γ : Type*}

/-- The symmetric pairing relation carried by a matching. -/
def Paired (matching : Matching α) (left right : α) : Prop :=
  matching.partner left = right

@[simp] theorem partner_partner (matching : Matching α) (x : α) :
    matching.partner (matching.partner x) = x :=
  matching.involutive x

theorem paired_symm {matching : Matching α} {left right : α}
    (paired : matching.Paired left right) :
    matching.Paired right left := by
  change matching.partner right = left
  rw [← paired, matching.partner_partner]

theorem paired_ne {matching : Matching α} {left right : α}
    (paired : matching.Paired left right) : left ≠ right := by
  intro equal
  exact matching.noFixed left (paired.trans equal.symm)

theorem paired_iff_partner {matching : Matching α} {left right : α} :
    matching.Paired left right ↔ matching.partner left = right :=
  Iff.rfl

/-- A transposition commutes with relabeling after its endpoints are
relabelled. -/
theorem swap_trans_natural [DecidableEq α] (equiv : Equiv.Perm α)
    (left right : α) :
    (Equiv.swap left right).trans equiv =
      equiv.trans (Equiv.swap (equiv left) (equiv right)) := by
  ext x
  by_cases leftCase : x = left
  · subst x
    simp
  · by_cases rightCase : x = right
    · subst x
      simp
    · have relabelledLeft : equiv x ≠ equiv left := by
        exact fun equality ↦ leftCase (equiv.injective equality)
      have relabelledRight : equiv x ≠ equiv right := by
        exact fun equality ↦ rightCase (equiv.injective equality)
      simp [Equiv.swap_apply_def, leftCase, rightCase,
        relabelledLeft, relabelledRight]

/-- Relabel a matching by a permutation. -/
def relabel (matching : Matching α) (equiv : Equiv.Perm α) : Matching α where
  partner := equiv.symm.trans matching.partner |>.trans equiv
  noFixed := by
    intro x fixed
    have pulledBack := congrArg equiv.symm fixed
    simp only [Equiv.trans_apply, equiv.symm_apply_apply] at pulledBack
    exact matching.noFixed (equiv.symm x) pulledBack
  involutive := by
    intro x
    simp only [Equiv.trans_apply, equiv.symm_apply_apply]
    rw [matching.partner_partner, equiv.apply_symm_apply]

/-- Transport a matching between equivalent carrier types.  This is the
type-changing form of `relabel`; it is useful when an order isomorphism or a
finite-model equivalence changes the ambient type. -/
def transport (matching : Matching α) (equiv : α ≃ β) : Matching β where
  partner := equiv.symm.trans matching.partner |>.trans equiv
  noFixed := by
    intro x fixed
    have pulledBack := congrArg equiv.symm fixed
    simp only [Equiv.trans_apply, equiv.symm_apply_apply] at pulledBack
    exact matching.noFixed (equiv.symm x) pulledBack
  involutive := by
    intro x
    simp only [Equiv.trans_apply, equiv.symm_apply_apply]
    rw [matching.partner_partner, equiv.apply_symm_apply]

@[simp] theorem transport_partner (matching : Matching α)
    (equiv : α ≃ β) (x : β) :
    (matching.transport equiv).partner x =
      equiv (matching.partner (equiv.symm x)) :=
  rfl

@[simp] theorem transport_refl (matching : Matching α) :
    matching.transport (Equiv.refl α) = matching := by
  ext x
  rfl

theorem transport_trans (matching : Matching α) (first : α ≃ β)
    (second : β ≃ γ) :
    (matching.transport first).transport second =
      matching.transport (first.trans second) := by
  ext x
  simp [transport_partner]

theorem paired_transport_iff (matching : Matching α) (equiv : α ≃ β)
    (left right : α) :
    (matching.transport equiv).Paired (equiv left) (equiv right) ↔
      matching.Paired left right := by
  simp [Paired]

@[simp] theorem relabel_partner (matching : Matching α)
    (equiv : Equiv.Perm α) (x : α) :
    (matching.relabel equiv).partner x =
      equiv (matching.partner (equiv.symm x)) :=
  rfl

@[simp] theorem relabel_refl (matching : Matching α) :
    matching.relabel (Equiv.refl α) = matching := by
  ext x
  rfl

/-- Relabeling is functorial in the label permutation. -/
theorem relabel_trans (matching : Matching α) (first second : Equiv.Perm α) :
    (matching.relabel first).relabel second =
      matching.relabel (first.trans second) := by
  ext x
  simp [relabel_partner]

theorem paired_relabel_iff (matching : Matching α)
    (equiv : Equiv.Perm α) (left right : α) :
    (matching.relabel equiv).Paired (equiv left) (equiv right) ↔
      matching.Paired left right := by
  simp [Paired]

/-- Reconnect the strands incident to `left` and `right` by conjugating with
the transposition that exchanges `partner left` and `right`.

For distinct `left,right`, the new matching pairs them.  If they were already
paired, the transposition is the identity and the matching is unchanged. -/
def reconnect [DecidableEq α] (matching : Matching α)
    (left right : α) : Matching α :=
  matching.relabel (Equiv.swap (matching.partner left) right)

theorem reconnect_eq_self_of_paired [DecidableEq α]
    (matching : Matching α) {left right : α}
    (paired : matching.Paired left right) :
    matching.reconnect left right = matching := by
  rw [Paired] at paired
  simp [reconnect, paired]

theorem reconnect_partner_left [DecidableEq α]
    (matching : Matching α) {left right : α} (distinct : left ≠ right) :
    (matching.reconnect left right).partner left = right := by
  have left_ne_partner : left ≠ matching.partner left :=
    Ne.symm (matching.noFixed left)
  simp [reconnect, relabel_partner, Equiv.swap_apply_def,
    distinct, left_ne_partner]

theorem reconnect_paired [DecidableEq α]
    (matching : Matching α) {left right : α} (distinct : left ≠ right) :
    (matching.reconnect left right).Paired left right :=
  matching.reconnect_partner_left distinct

theorem reconnect_partner_right [DecidableEq α]
    (matching : Matching α) {left right : α} (distinct : left ≠ right) :
    (matching.reconnect left right).partner right = left :=
  paired_symm (matching.reconnect_paired distinct)

/-- Reconnecting a pair a second time changes no matching data. -/
theorem reconnect_idempotent [DecidableEq α]
    (matching : Matching α) {left right : α} (distinct : left ≠ right) :
    (matching.reconnect left right).reconnect left right =
      matching.reconnect left right :=
  reconnect_eq_self_of_paired _ (matching.reconnect_paired distinct)

/-- Reconnection is natural under every relabeling permutation. -/
theorem reconnect_relabel [DecidableEq α]
    (matching : Matching α) (equiv : Equiv.Perm α)
    (left right : α) :
    (matching.reconnect left right).relabel equiv =
      (matching.relabel equiv).reconnect (equiv left) (equiv right) := by
  rw [reconnect, reconnect, relabel_trans, relabel_trans]
  simp only [relabel_partner, equiv.symm_apply_apply]
  rw [swap_trans_natural]

end Matching

end EnvLean.PerfectMatching

#print axioms EnvLean.PerfectMatching.Matching.paired_symm
#print axioms EnvLean.PerfectMatching.Matching.transport_trans
#print axioms EnvLean.PerfectMatching.Matching.paired_transport_iff
#print axioms EnvLean.PerfectMatching.Matching.relabel_trans
#print axioms EnvLean.PerfectMatching.Matching.reconnect_paired
#print axioms EnvLean.PerfectMatching.Matching.reconnect_idempotent
#print axioms EnvLean.PerfectMatching.Matching.reconnect_relabel
