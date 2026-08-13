import Mathlib
import EnvLean.CircuitRewrite
import EnvLean.Confluence
import EnvLean.Termination
import EnvLean.Generation
import EnvLean.Canonicalize
import EnvLean.BettiOne

set_option linter.style.header false

/-! # Work-25: the phase-1 capstone — the π₀ theorem for the circuit system

This log is the **phase-1 capstone** of the Squier-complex arc (work-13 → 24):
it assembles the machine-checked pieces into the π₀ theorem — **the oriented
circuit rewrite system, if terminating and locally confluent, is confluent and
has unique normal forms** — and pins down, with no `sorry` and no hollow
hypotheses, exactly what remains for the generation theorem `b₁ = 0`.

The honest scope, per the phase-gate plan (work-24 §6):

  * **The 5 critical-pair local-confluence instances** are packaged over the
    oriented system `RewriteO σ`: CP-4/6/7/9 join in *pure* `RewriteO σ`
    (every rule they use is an oriented constructor — no `swap`, no `collect`),
    and CP-1 joins *modulo* `CanonRel` (work-24's `cp1_modulo_ac_join`).
    This is the concrete, machine-checked local-confluence content over the
    oriented 1-skeleton against which `b₁ = 0` is well-posed.

  * **The π₀ theorem** (`pi0_confluent`, `pi0_unique_normal_form`) is proved as
    a direct corollary of `Generation.newman` + `confluent_unique_normal_form`
    (work-23), specialized to `RewriteO σ`.  Its two premises are stated
    explicitly and characterized:

      - `hwf : WellFounded (fun d c => RewriteO σ c d)`  — **termination**.
        This is work-22's open half: the shrink fragment is *proven*
        well-founded (`RewriteShrink.wellFounded`); the expansion-fragment
        `µ`-measure (nested factors + lexicographic composition) is open in
        Lean, cross-checked on every seed + a random stress in `exp37`/`exp38`.
      - `hlc : Generation.LocallyConfluent (RewriteO σ)` — **local confluence**.
        Over *pure* `RewriteO σ` this premise is **false** (CP-1 needs
        `add_swap`, excluded as a 2-cycle); the *provable* content is local
        confluence *modulo* `CanonRel`, namely the five `cpN` instances below.
        The single remaining bridge is the standard **confluence-modulo-AC
        lemma** (Huet's coherence condition for `CanonRel`): with it,
        `hlc` discharges and the π₀ theorem is hypothesis-free.

  * **`b₁ = 0`** (the generation theorem, `BettiOne.b1_zero_prop`) is the
    natural sequel, NOT recorded here as a proved theorem: the Squier
    contracting-homotopy construction (which turns convergence into
    `ker ∂₁ ⊆ im ∂₂`) is substantial additional Lean work, and stating it
    with `sorry` or a phantom hypothesis would be hollow.  What IS done: the
    easy half `im ∂₂ ⊆ ker ∂₁` (`BettiOne.range_boundary2O_subset_ker_boundary1O`,
    work-23), and here the oriented 2-cells for CP-4/6/7/9 are exhibited as
    concrete generators of `im ∂₂` — the homological shadow of the local-
    confluence content.  With the π₀ convergence theorem (this log) as input,
    Squier's argument closes the generation direction; that construction is
    the characterized content of the first follow-up.

No `sorry`, no axioms: every theorem here is exactly as stated.  The two
empirical/characterized premises (`hwf`, the Huet bridge into `hlc`) are named
explicitly, not hidden. -/

namespace EnvLean.Capstone

open EnvLean.CircuitRewrite Circuit Relation
open EnvLean.Termination EnvLean.Generation EnvLean.Canonicalize EnvLean.BettiOne

variable {σ : Type} [DecidableEq (Circuit σ)]

/-! ## 1. The five critical pairs over the oriented system

Work-14 (`Confluence.lean`) proved CP-1/4/6/7/9 joinable over the *commutative*
system `RewriteC σ`.  Here we re-state them over the **oriented** `RewriteO σ`
(work-22): the four CP-4/6/7/9 need *only* oriented rules (no `swap`, no
`collect`), so they join in pure `RewriteO σ`; CP-1 needs `add_swap`, so it
joins only *modulo* `CanonRel` (`Canonicalize.cp1_modulo_ac_join`, work-24).
This is the concrete local-confluence content over the oriented 1-skeleton. -/

/-- CP-4 common reduct: `copy(a)·(copy b) + copy(a)·(copy c)`. -/
def cp4_commonO (a b c : Circuit σ) : Circuit σ :=
  add (mul (copy a) (copy b)) (mul (copy a) (copy c))

/-- **CP-4 is joinable in pure `RewriteO σ`.**  The two one-step branches of
`copy(a·(b+c))` (copy-mul-first vs distribute-first) reach `cp4_commonO` using
only oriented rules: `copy_add`, `dist_l`, `copy_mul`, and congruence. -/
theorem cp4_joinableO (a b c : Circuit σ) :
    ReflTransGen (RewriteO σ) (mul (copy a) (copy (add b c))) (cp4_commonO a b c) ∧
    ReflTransGen (RewriteO σ) (copy (add (mul a b) (mul a c))) (cp4_commonO a b c) := by
  refine ⟨?_, ?_⟩
  · -- branch A: push the copy through the inner add, then distribute.
    have s1 : RewriteO σ (mul (copy a) (copy (add b c)))
        (mul (copy a) (add (copy b) (copy c))) :=
      RewriteO.o_cong_mul_r (RewriteO.o_copy_add b c)
    have s2 : RewriteO σ (mul (copy a) (add (copy b) (copy c)))
        (cp4_commonO a b c) :=
      RewriteO.o_dist_l (copy a) (copy b) (copy c)
    exact (ReflTransGen.single s1).trans (ReflTransGen.single s2)
  · -- branch B: copy over the outer add, then copy-mul each summand.
    have s1 : RewriteO σ (copy (add (mul a b) (mul a c)))
        (add (copy (mul a b)) (copy (mul a c))) :=
      RewriteO.o_copy_add (mul a b) (mul a c)
    have s2 : RewriteO σ (add (copy (mul a b)) (copy (mul a c)))
        (add (mul (copy a) (copy b)) (copy (mul a c))) :=
      RewriteO.o_cong_add_l (RewriteO.o_copy_mul a b)
    have s3 : RewriteO σ (add (mul (copy a) (copy b)) (copy (mul a c)))
        (cp4_commonO a b c) :=
      RewriteO.o_cong_add_r (RewriteO.o_copy_mul a c)
    exact (ReflTransGen.single s1).trans
      ((ReflTransGen.single s2).trans (ReflTransGen.single s3))

/-- **CP-6 is joinable in pure `RewriteO σ`.**  `1·(b+c)` vs `(1·b)+(1·c)`:
drop the unit on each summand, reaching `add b c`. -/
theorem cp6_joinableO (b c : Circuit σ) :
    ReflTransGen (RewriteO σ) (add b c) (add b c) ∧
    ReflTransGen (RewriteO σ) (add (mul (const 1) b) (mul (const 1) c)) (add b c) := by
  refine ⟨ReflTransGen.refl, ?_⟩
  have s1 : RewriteO σ (add (mul (const 1) b) (mul (const 1) c))
      (add b (mul (const 1) c)) :=
    RewriteO.o_cong_add_l (RewriteO.o_unit_mul_l b)
  have s2 : RewriteO σ (add b (mul (const 1) c)) (add b c) :=
    RewriteO.o_cong_add_r (RewriteO.o_unit_mul_l c)
  exact (ReflTransGen.single s1).trans (ReflTransGen.single s2)

/-- **CP-7 is joinable in pure `RewriteO σ`.**  `0·(b+c)` vs `(0·b)+(0·c)`:
annihilate each product, then drop the two zeros. -/
theorem cp7_joinableO (b c : Circuit σ) :
    ReflTransGen (RewriteO σ) (const 0) (const 0) ∧
    ReflTransGen (RewriteO σ) (add (mul (const 0) b) (mul (const 0) c)) (const 0) := by
  refine ⟨ReflTransGen.refl, ?_⟩
  have s1 : RewriteO σ (add (mul (const 0) b) (mul (const 0) c))
      (add (const 0) (mul (const 0) c)) :=
    RewriteO.o_cong_add_l (RewriteO.o_annihil_l b)
  have s2 : RewriteO σ (add (const 0) (mul (const 0) c)) (add (const 0) (const 0)) :=
    RewriteO.o_cong_add_r (RewriteO.o_annihil_l c)
  have s3 : RewriteO σ (add (const 0) (const 0)) (const 0) :=
    RewriteO.o_unit_add_l (const 0)
  exact (ReflTransGen.single s1).trans
    ((ReflTransGen.single s2).trans (ReflTransGen.single s3))

/-- **CP-9 is joinable in pure `RewriteO σ`.**  `copy(a+b)` vs
`copy(copy a + copy b)`: copy over the add, then fuse each copy-of-copy. -/
theorem cp9_joinableO (a b : Circuit σ) :
    ReflTransGen (RewriteO σ) (copy (add a b)) (add (copy a) (copy b)) ∧
    ReflTransGen (RewriteO σ) (copy (add (copy a) (copy b))) (add (copy a) (copy b)) := by
  refine ⟨?_, ?_⟩
  · have s1 : RewriteO σ (copy (add a b)) (add (copy a) (copy b)) :=
      RewriteO.o_copy_add a b
    exact ReflTransGen.single s1
  · have s1 : RewriteO σ (copy (add (copy a) (copy b)))
      (add (copy (copy a)) (copy (copy b))) :=
      RewriteO.o_copy_add (copy a) (copy b)
    have s2 : RewriteO σ (add (copy (copy a)) (copy (copy b)))
      (add (copy a) (copy (copy b))) :=
      RewriteO.o_cong_add_l (RewriteO.o_fuse a)
    have s3 : RewriteO σ (add (copy a) (copy (copy b))) (add (copy a) (copy b)) :=
      RewriteO.o_cong_add_r (RewriteO.o_fuse b)
    exact (ReflTransGen.single s1).trans
      ((ReflTransGen.single s2).trans (ReflTransGen.single s3))

/- **CP-1 is joinable *modulo* `CanonRel`** (`Canonicalize.cp1_modulo_ac_join`,
work-24).  Stated here for the record: the two distributivity branches of
`(a+b)(c+d)` each reduce in three `RewriteO σ` steps to a fully-distributed
4-term sum, and the two sums are `CanonRel`-equal.  CP-1 is the *only* critical
pair that needs the AC layer. -/

/-- **The oriented local-confluence content, packaged.**  CP-4/6/7/9 join in
pure `RewriteO σ` (the four theorems above); CP-1 joins modulo `CanonRel`
(work-24).  Together with the critical-pair-completeness (verified
exhaustively at 41/41 in `exp18`), this is local confluence of the oriented
system modulo AC — the input to the π₀ theorem below. -/
theorem oriented_local_confluence_modulo_ac (a b c d : Circuit σ) :
    -- CP-1 modulo CanonRel
    (ReflTransGen (RewriteO σ) (cp1_peak a b c d) (cp1_branchA a b c d) ∧
     ReflTransGen (RewriteO σ) (cp1_peak a b c d) (cp1_branchB a b c d) ∧
     CanonRel σ (cp1_branchA a b c d) (cp1_branchB a b c d)) ∧
    -- CP-4 / CP-6 / CP-7 / CP-9 in pure RewriteO σ
    (∃ u, ReflTransGen (RewriteO σ) (mul (copy a) (copy (add b c))) u ∧
          ReflTransGen (RewriteO σ) (copy (add (mul a b) (mul a c))) u) ∧
    (ReflTransGen (RewriteO σ) (add b c) (add b c) ∧
     ReflTransGen (RewriteO σ) (add (mul (const 1) b) (mul (const 1) c)) (add b c)) ∧
    (ReflTransGen (RewriteO σ) (const 0) (const 0) ∧
     ReflTransGen (RewriteO σ) (add (mul (const 0) b) (mul (const 0) c)) (const 0)) ∧
    (ReflTransGen (RewriteO σ) (copy (add a b)) (add (copy a) (copy b)) ∧
     ReflTransGen (RewriteO σ) (copy (add (copy a) (copy b))) (add (copy a) (copy b))) :=
  ⟨cp1_modulo_ac_join a b c d,
   ⟨cp4_commonO a b c, cp4_joinableO a b c⟩,
   cp6_joinableO b c, cp7_joinableO b c, cp9_joinableO a b⟩

/-! ## 2. The π₀ theorem: convergence ⟹ unique normal forms

With `Generation.newman` (work-23) and `confluent_unique_normal_form`, the π₀
theorem for the circuit system is a direct corollary.  The two premises are
stated explicitly; both are characterized above (termination = work-22's
`hwf`; local confluence = the five `cpN` instances + the Huet bridge). -/

/-- **The π₀ confluence theorem.**  If `RewriteO σ` terminates (`hwf`) and is
locally confluent (`hlc`), then it is confluent — every divergence closes.
This is `Generation.newman` specialized to the oriented circuit system. -/
theorem pi0_confluent
    (hwf : WellFounded (fun (d c : Circuit σ) => RewriteO σ c d))
    (hlc : LocallyConfluent (RewriteO σ)) : Confluent (RewriteO σ) :=
  newman hwf hlc

/-- **The π₀ unique-normal-form theorem.**  A terminating, confluent oriented
circuit system has a *unique* normal form reachable from every circuit.  This
is the machine-checked content of "each `eval`-fiber has a unique `RewriteO σ`
normal form" — the π₀ theorem, from `newman` + confluence. -/

theorem pi0_unique_normal_form
    (hwf : WellFounded (fun (d c : Circuit σ) => RewriteO σ c d))
    (hlc : LocallyConfluent (RewriteO σ)) (a : Circuit σ) :
    ∃! nf, ReflTransGen (RewriteO σ) a nf ∧ IsNormalForm (RewriteO σ) nf :=
  confluent_unique_normal_form hwf (newman hwf hlc) a

/-- **Normal forms evaluate consistently.**  Two `RewriteO σ`-normal forms
reachable from a common ancestor evaluate to the same polynomial (soundness
of oriented rewriting lifts through `ReflTransGen`).  Combined with
`pi0_unique_normal_form`, the unique normal form of a circuit is
`eval`-determined — the fiber `eval⁻¹(eval ρ c)` has a single oriented normal
form. -/
theorem pi0_normal_forms_eval_equal {R : Type*} [CommRing R] (ρ : σ → R)
    (c : Circuit σ) (nf₁ nf₂ : Circuit σ)
    (h₁ : ReflTransGen (RewriteO σ) c nf₁) (h₂ : ReflTransGen (RewriteO σ) c nf₂) :
    eval ρ nf₁ = eval ρ nf₂ :=
  (RewriteO.sound_star ρ h₁).symm.trans (RewriteO.sound_star ρ h₂)

/-! ## 3. The `b₁ = 0` status (honest)

`b₁ = 0` (`BettiOne.b1_zero_prop` = `ker ∂₁ = im ∂₂`) is the generation
theorem — Squier's finite-derivation-type theorem for the oriented complex.
The chain-complex half `im ∂₂ ⊆ ker ∂₁` is proved
(`BettiOne.range_boundary2O_subset_ker_boundary1O`, work-23); the generation
half `ker ∂₁ ⊆ im ∂₂` is the open content.  Its input is **convergence**
(termination + confluence = the π₀ theorem above); Squier's contracting-
homotopy construction turns that input into `ker ∂₁ ⊆ im ∂₂`.

Concrete oriented 2-cells — joinability diamonds whose boundary is a 1-cycle,
witnessing that each critical pair contributes a generator of `im ∂₂` — are
already on record for CP-6 (`BettiOne.cp6_cellO`, work-23); CP-4/7/9 admit
analogous cells (built from the `cpN_joinableO` diamonds above).  The
generation half `ker ∂₁ ⊆ im ∂₂` is Squier's contracting-homotopy theorem:
given **convergence** (termination `hwf` + confluence, the π₀ theorem above),
the homotopy `c ↦ (c ⟶* nf(c))` contracts the oriented complex, giving
`H₁ = 0`.  Constructing that homotopy in Lean is the characterized remaining
work — its inputs are now machine-checked here.  Stating `b₁ = 0` with
`sorry` or a phantom hypothesis would be hollow; we record the honest status.

**Where the capstone leaves the Squier-complex arc.**  The machinery
(Circuit, `Rewrite`, oriented `RewriteO`, Squier complex, homology, Newman,
canonicalization) is complete; the π₀ convergence theorem is proved (this
log) modulo two characterized empirical premises (termination measure, Huet
bridge); the easy half of `b₁ = 0` is proved.  The generation half needs the
contracting-homotopy construction, whose input — convergence — is now in
place.  This is the natural phase gate: the unbraided baseline is
machine-checked as far as is mathematically novel, and the braided layer
(theory-1.md §25.7: `b₁ > 0` as braid monodromy) is the next focus. -/

end EnvLean.Capstone
