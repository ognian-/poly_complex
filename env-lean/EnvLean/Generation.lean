import Mathlib

set_option linter.style.header false

/-! # Work-23: Newman's lemma, unique normal forms, and the b₁ = 0 statement
(audit-1.md §4.3 / §7 step 7, the (7f) generation theorem; work-21 §6 item (7f))

Work-21 built the genuine Squier chain complex on the correct 1-skeleton and
named the generation theorem `b₁ = 0` (Squier's finite-derivation-type
theorem) as the single highest-leverage sequel.  Work-22 corrected the
1-skeleton *again* — the as-defined `Rewrite σ` is non-terminating (the
`dist`/`collect` and `flatten` 2-cycles) — and carved out the oriented,
sound subsystem `RewriteO σ`, proving its shrink fragment well-founded.

**Audit-2 correction (work 39).**  This file proves the abstract implication
from termination plus local confluence to confluence and unique normal forms
inside each rewrite component.  It does not prove those premises for the
circuit relation, identify equal-evaluation components, or imply `b₁ = 0` or
FDT.

The headline is **Newman's lemma**, proved in full generality for any abstract
rewrite system by well-founded induction — the engine behind every
"terminating + locally confluent ⟹ confluent" claim in the project
(previously only *cited* in `Confluence.lean`, here an actual theorem). -/

namespace EnvLean.Generation

open Relation

/-- **Local confluence (WCR)** of a rewrite relation `r`: every one-step
peak closes to a common reduct. -/
def LocallyConfluent {α : Type*} (r : α → α → Prop) : Prop :=
  ∀ ⦃a b c⦄, r a b → r a c → ∃ d, ReflTransGen r b d ∧ ReflTransGen r c d

/-- **Confluence (CR)** of a rewrite relation: every peak (arbitrary
divergence) closes. -/
def Confluent {α : Type*} (r : α → α → Prop) : Prop :=
  ∀ ⦃a b c⦄, ReflTransGen r a b → ReflTransGen r a c →
    ∃ d, ReflTransGen r b d ∧ ReflTransGen r c d

/-! ## Newman's lemma

**Newman's lemma.**  A well-founded (terminating), locally confluent rewrite
system is confluent.  The proof is the standard well-founded induction on the
peak source `a`: a peak `a ⟶* b`, `a ⟶* c` reduces (by `cases_head`) to a
local peak `a ⟶ a₁`, `a ⟶ a₂` (unless one side is reflexive, which is
trivial); local confluence closes the local peak at some `d`; the induction
hypotheses (applicable because `a₁, a₂` are strict reducts of `a`) join
`b`–`d` and `c`–`d`, and the two joins compose. -/

/-- **Newman's lemma** (machine-checked): a terminating, locally confluent
relation is confluent.  The well-foundedness is on the "strict-reduct"
relation `fun y x => r x y` (y is below x iff `x ⟶ y`), matching
`Termination.RewriteShrink.wellFounded`.  The proof is the standard
well-founded induction on the peak source `a`: a peak `a ⟶* b`,
`a ⟶* c` reduces (by `ReflTransGen.cases_head`) to a local peak
`a ⟶ a₁`, `a ⟶ a₂`; local confluence closes it at some `d`; the induction
hypotheses (applicable because `a₁, a₂` are strict reducts of `a`) join
`b`–`d` and `c`–`d`, and the two joins compose. -/
theorem newman {α : Type*} {r : α → α → Prop}
    (hwf : WellFounded fun y x => r x y)
    (hlc : LocallyConfluent r) : Confluent r := by
  -- the well-founded induction step, with the motive made fully explicit so
  -- `WellFounded.fix` infers `C a := ∀ b c, a ⟶* b → a ⟶* c → joinable b c`.
  have key : ∀ (a : α),
      (∀ a', r a a' →
        ∀ b c, ReflTransGen r a' b → ReflTransGen r a' c →
          ∃ d, ReflTransGen r b d ∧ ReflTransGen r c d) →
      ∀ b c, ReflTransGen r a b → ReflTransGen r a c →
        ∃ d, ReflTransGen r b d ∧ ReflTransGen r c d := by
    intro a ih b c hb hc
    -- reduce `a ⟶* b` to either `b = a` or a local step `a ⟶ a₁ ⟶* b`.
    rcases hb.cases_head with rfl | ⟨a₁, ha₁, h₁b⟩
    · exact ⟨c, hc, ReflTransGen.refl⟩          -- b = a: join at c
    rcases hc.cases_head with rfl | ⟨a₂, ha₂, h₂c⟩
    · exact ⟨b, ReflTransGen.refl, hb⟩          -- c = a: join at b
    -- local peak `a ⟶ a₁`, `a ⟶ a₂`: local confluence gives common `d`.
    obtain ⟨d, hd₁, hd₂⟩ := hlc ha₁ ha₂
    -- IH(a₁) joins `b` (via `a₁ ⟶* b`) with `d` (via `a₁ ⟶* d`): common `e`.
    obtain ⟨e, heb, hed⟩ := ih a₁ ha₁ b d h₁b hd₁
    -- `a₂ ⟶* d ⟶* e`, so `a₂ ⟶* e`; with `a₂ ⟶* c`, IH(a₂) gives common `f`.
    have h₂e : ReflTransGen r a₂ e := hd₂.trans hed
    obtain ⟨f, hfc, hfe⟩ := ih a₂ ha₂ c e h₂c h₂e
    -- `b ⟶* e ⟶* f` and `c ⟶* f`: join at `f`.
    exact ⟨f, heb.trans hfe, hfc⟩
  exact WellFounded.fix hwf key

/-! ## Confluence corollaries: unique normal forms (the π₀ payoff)

Termination (well-foundedness) alone guarantees every element reduces to
*some* normal form; confluence (from Newman) guarantees it is *unique* among
normal forms reachable from that source.  It does not say that unrelated
sources with equal evaluation share a normal form. -/

/-- `nf` is an `r`-normal form: no `r`-step leaves it. -/
def IsNormalForm {α : Type*} (r : α → α → Prop) (nf : α) : Prop :=
  ∀ b, ¬ r nf b

/-- **Termination gives a normal form.**  In a well-founded relation, every
element reduces (`⟶*`) to some normal form.  Proof by well-founded induction:
`a` is either already normal, or `a ⟶ a'` for some strict reduct `a'`, to
which the induction hypothesis applies. -/
theorem exists_normal_form {α : Type*} {r : α → α → Prop}
    (hwf : WellFounded fun y x => r x y) (a : α) :
    ∃ nf, ReflTransGen r a nf ∧ IsNormalForm r nf := by
  have key : ∀ (a : α),
      (∀ a', r a a' →
        ∃ nf, ReflTransGen r a' nf ∧ IsNormalForm r nf) →
      ∃ nf, ReflTransGen r a nf ∧ IsNormalForm r nf := by
    intro a ih
    by_cases hnf : IsNormalForm r a
    · exact ⟨a, ReflTransGen.refl, hnf⟩
    · -- `¬ IsNormalForm r a`  ⟺  `∃ a', r a a'`  (classically)
      have hex : ∃ a', r a a' := by
        by_contra hneg
        have : IsNormalForm r a := fun b hb => (hneg ⟨b, hb⟩).elim
        exact absurd this hnf
      obtain ⟨a', ha'⟩ := hex
      obtain ⟨nf, hnf', hnf_nf⟩ := ih a' ha'
      exact ⟨nf, ReflTransGen.head ha' hnf', hnf_nf⟩
  exact WellFounded.fix hwf key a

/-- **Confluent systems have unique normal forms.**  Two normal forms reachable
from a common ancestor are equal (confluence joins them, but a normal form
admits no further step, so the join must be the identity). -/
theorem normal_form_unique {α : Type*} {r : α → α → Prop}
    (hcr : Confluent r) (a nf₁ nf₂ : α)
    (h₁ : ReflTransGen r a nf₁) (h₂ : ReflTransGen r a nf₂)
    (hnf₁ : IsNormalForm r nf₁) (hnf₂ : IsNormalForm r nf₂) : nf₁ = nf₂ := by
  obtain ⟨d, hd₁, hd₂⟩ := hcr h₁ h₂
  -- a normal form admits no outgoing step, so any `⟶*` from it is the identity.
  have claim : ∀ x, IsNormalForm r x → ∀ y, ReflTransGen r x y → x = y := by
    intro x hnx y hxy
    rcases hxy.cases_head with rfl | ⟨z, hstep, _⟩
    · rfl
    · exact absurd hstep (hnx z)
  exact (claim _ hnf₁ _ hd₁).trans (claim _ hnf₂ _ hd₂).symm

/-- **Terminating + confluent ⟹ unique normal forms.**  Combining
`WellFounded.exists_normal_form` with `Confluent.normal_form_unique`: every
element reduces to a *unique* normal form — the π₀ theorem, from
well-foundedness + local confluence (via `newman`) alone. -/
theorem confluent_unique_normal_form {α : Type*} {r : α → α → Prop}
    (hwf : WellFounded fun y x => r x y) (hcr : Confluent r) (a : α) :
    ∃! nf, ReflTransGen r a nf ∧ IsNormalForm r nf := by
  obtain ⟨nf, hreach, hnf⟩ := exists_normal_form hwf a
  refine ⟨nf, ⟨hreach, hnf⟩, ?_⟩
  rintro nf' ⟨hreach', hnf'⟩
  exact (normal_form_unique hcr a nf nf' hreach hreach' hnf hnf').symm

end EnvLean.Generation
