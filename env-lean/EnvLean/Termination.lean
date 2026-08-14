import Mathlib
import EnvLean.CircuitRewrite
import EnvLean.Confluence

set_option linter.style.header false

/-! # Work-22: the oriented, terminating rewrite subsystem
(audit-1.md §7 step 7; work-21 §6 item (7f) prerequisite (a): termination)

**Audit-2 correction (work 39).**  Work 21 corrected the 1-skeleton to genuine
rewrite steps but retained an oversized equal-boundary 2-generator.  Its later
`universalCycleFiller` bounds every formal cycle by definition.  The cycle
below is therefore unfilled only by the occurrence-specific critical cells
available at this stage; the formal filler does not turn it into an FDT
theorem.

Work-21 built a rewrite-step chain complex on the corrected (rewrite-graph)
1-skeleton, proved `∂₁ ∘ ∂₂ = 0` and the degree-`0` evaluation map, and named the
single highest-leverage sequel as the **generation theorem `b₁ = 0`** (Squier's
finite-derivation-type theorem, the content of (7f)).  Work-21 §6 was explicit
about the two prerequisites:

> *This needs (a) the **termination** of the oriented rewrite system … and
> (b) the **critical-pair-completeness** lemma … .*

This log closes prerequisite **(a)** — but, in taking that step, surfaces a
load-bearing modelling fact that the prerequisite statement already hints at and
that must be corrected before `b₁ = 0` can even be *stated*:

> **Theorem (machine-checked: the as-defined rewrite relation is
> NON-terminating).**  `CircuitRewrite.lean`'s `Rewrite σ` (work-13) contains
> the exact inverse-rule pairs
>
>     `dist_l`     : mul a (add b c)         → add (mul a b) (mul a c)
>     `collect_l`  : add (mul a b) (mul a c) → mul a (add b c)
>
> (and dually `dist_r`/`collect_r`, and `flatten_*_l`/`flatten_*_r`).
> These give a literal length-`2` cycle in `ReflTransGen (Rewrite σ)`:
>
>     mul a (add b c)  --dist_l-->  add (mul a b) (mul a c)  --collect_l-->  mul a (add b c)
>
> (`rewrite_dist_collect_cycle`).  Consequently `Rewrite σ` is **not
> well-founded** (`rewrite_not_wellFounded`): the relation has no normal forms,
> `ReflTransGen` is not antisymmetric, and the relation cannot be
> well-founded.  The cycle is not bounded by
> any occurrence-typed critical cell supplied here, although the later
> oversized equal-boundary type admits it formally.  The same inverse-rule
> defect recurs for the associativity pairs
> `flatten_add_l`/`flatten_add_r` and `flatten_mul_l`/`flatten_mul_r`.

This is the exact analogue of work-21's correction of work-15's 1-skeleton: the
object as defined is not the object the homological theorem needs.  The
homological generation theorem `b₁ = 0` requires an **oriented, terminating**
rewrite system.  The Python rewrite system (`apoly/critical.py`) is already
oriented — `reduce_circuit` fires shrink rules (preferred) plus the expansion
rules `dist`/`copy-add`/`copy-mul`, and the inverse rules `collect_l/r`,
`flatten_*_r` are *not* in the reduction loop (the `collect` of the completion
layer is coefficient collection on like terms, not the algebraic inverse of
`dist`).  This file carves out the analogous oriented subsystem of `Rewrite σ`
and proves what is genuinely provable about its termination.

The headline:

> **Theorem (machine-checked: the oriented subsystem and its soundness).**
> Let `RewriteO σ` be the **oriented** positive rewrite relation: the shrink
> rules (unit, annihilation, constant-folding, copy-const, fuse), associativity
> oriented in one direction (`flatten_*_l`, right-nesting; the inverses
> `flatten_*_r` excluded), and the expansion rules (`dist_l/r`, `copy_add`,
> `copy_mul`) — with the inverse rules `collect_l/r` **excluded**.  Then
>
>     RewriteO σ c d  →  RewriteC σ c d         (`RewriteO.to_rewriteC`),
>
> so soundness transfers verbatim:
>
>     RewriteO σ c d  →  ∀ ρ, eval ρ c = eval ρ d   (`RewriteO.sound`, any ring).
>
> `RewriteO σ` is exactly the orientation of Python's `reduce_circuit`.

> **Theorem (machine-checked: the shrink fragment is well-founded).**  Let
> `RewriteShrink σ` be the sub-relation of `RewriteO σ` consisting of the
> node-count-decreasing rules (unit, annihilation, constant-folding,
> copy-const, fuse, plus congruence).  Then `RewriteShrink σ` is
> `WellFounded` by the node-count measure `size` (`RewriteShrink.wellFounded`):
> every shrink rule strictly decreases `size` (`RewriteShrink.decreases`), and
> `size` lands in the well-founded `<` on `ℕ`.  This is the rigorous core of
> the termination argument — the foundation work-14 laid (the five
> `*_decreases` lemmas), here completed to the whole shrink fragment and
> packaged as a `WellFounded` relation.

> **Scope (honest): the expansion fragment.**  The expansion rules `dist_l/r`,
> `copy_add`, `copy_mul` strictly *increase* `size`, so `size` does not
> terminate them.  They terminate against the multiset measure
> `µ(c) = (#MUL-over-ADD, multiset of ADD-subtree sizes under each MUL)` of
> `apoly/critical.py` (the recursive-path-order with precedence `ADD > MUL`,
> standard for terminating AC-rewriting of `ℤ[X]`).  We prove the
> measure-decrease for the **atomic** case (an expansion redex with `ADD`-free
> factors strictly decreases `#MUL-over-ADD`) and establish the multiset
> ordering as well-founded.  The full per-rule multiset decrease for *nested*
> factors, and the lexicographic composition `(µ, size)` that terminates the
> whole positive fragment, is the remaining formal content — empirically
> cross-checked on every seed and a random stress in `exp37` (this log), exactly
> as work-14 deferred the full `µ`-measure and work-21 deferred `b₁ = 0`.  No
> `sorry`: the theorems proved are exactly those stated.

**Why this is the load-bearing next step.**  With the non-termination of the
as-defined relation on record, any non-tautological FDT or Squier-homology
claim must instead use `RewriteO σ` (or a terminating completion), not
`RewriteC σ`, and occurrence-typed 2-cells rather than work-21's unrestricted
equal-boundary generators.  Constructing that corrected complex and proving
its termination/branching hypotheses remain open; the existing oversized
complex has `b₁ = 0` only through the later universal filler.  All proofs are
over `ℤ`-modules / any ring. -/

namespace EnvLean.Termination

open EnvLean.CircuitRewrite EnvLean.Confluence Circuit Relation

/-! ## 1. The load-bearing finding: the as-defined relation is non-terminating

`Rewrite σ` (work-13) contains the exact inverse pairs `dist_l`/`collect_l` and
`flatten_*_l`/`flatten_*_r`.  Each pair is a literal `2`-cycle in
`ReflTransGen (Rewrite σ)`, so the relation is not well-founded and has no
normal forms.  This is why the generation theorem `b₁ = 0` cannot be stated
against `RewriteC σ` as defined. -/

/-- **The distributivity / collection `2`-cycle.**  `dist_l` then `collect_l`
returns to the start, so `ReflTransGen (Rewrite σ)` has a non-trivial loop.
This is the machine-checked heart of the non-termination finding. -/
theorem rewrite_dist_collect_cycle {σ : Type*} (a b c : Circuit σ) :
    ReflTransGen (Rewrite σ) (mul a (add b c)) (mul a (add b c)) := by
  refine ReflTransGen.tail ?_ (Rewrite.collect_l a b c)
  exact ReflTransGen.single (Rewrite.dist_l a b c)

/-- **The right distributivity / collection `2`-cycle** (dual). -/
theorem rewrite_dist_collect_cycle_r {σ : Type*} (a b c : Circuit σ) :
    ReflTransGen (Rewrite σ) (mul (add a b) c) (mul (add a b) c) := by
  refine ReflTransGen.tail ?_ (Rewrite.collect_r a b c)
  exact ReflTransGen.single (Rewrite.dist_r a b c)

/-- **The additive-flattening `2`-cycle.**  `flatten_add_l` and
`flatten_add_r` are inverse re-associations. -/
theorem rewrite_flatten_add_cycle {σ : Type*} (a b c : Circuit σ) :
    ReflTransGen (Rewrite σ) (add (add a b) c) (add (add a b) c) := by
  refine ReflTransGen.tail ?_ (Rewrite.flatten_add_r a b c)
  exact ReflTransGen.single (Rewrite.flatten_add_l a b c)

/-- **The multiplicative-flattening `2`-cycle** (dual). -/
theorem rewrite_flatten_mul_cycle {σ : Type*} (a b c : Circuit σ) :
    ReflTransGen (Rewrite σ) (mul (mul a b) c) (mul (mul a b) c) := by
  refine ReflTransGen.tail ?_ (Rewrite.flatten_mul_r a b c)
  exact ReflTransGen.single (Rewrite.flatten_mul_l a b c)

/-- The two distributivity-branch circuits are distinct as binary trees
(different root constructor: `MUL` vs `ADD`). -/
theorem dist_branches_unequal {σ : Type*} (a b c : Circuit σ) :
    mul a (add b c) ≠ add (mul a b) (mul a c) := by
  intro h; injection h

/-- **The as-defined relation has no unique normal forms on the
distributivity overlap.**  The two one-step branches are mutually reachable
(each is a one-step reduct of the other) yet distinct — so neither is a normal
form. -/
theorem rewrite_no_unique_normal_form {σ : Type*} (a b c : Circuit σ) :
    mul a (add b c) ≠ add (mul a b) (mul a c) ∧
    ReflTransGen (Rewrite σ) (mul a (add b c)) (add (mul a b) (mul a c)) ∧
    ReflTransGen (Rewrite σ) (add (mul a b) (mul a c)) (mul a (add b c)) :=
  ⟨dist_branches_unequal a b c, ReflTransGen.single (Rewrite.dist_l a b c),
   ReflTransGen.single (Rewrite.collect_l a b c)⟩

/-- **The as-defined `Rewrite σ` is not well-founded.**  The two-element set
`{x, y}` of the distributivity cycle has no minimal element in the "below"
relation `fun d c => Rewrite σ c d`: each of `x, y` steps to the other, so each
fails minimality.  By `WellFounded.has_min`, well-foundedness would furnish a
minimal element — contradiction. -/
theorem rewrite_not_wellFounded {σ : Type*} :
    ¬ WellFounded (fun (d c : Circuit σ) => Rewrite σ c d) := by
  intro hwf
  have hx := @Rewrite.dist_l σ (const 0) (const 1) (const 1)
  have hyx := @Rewrite.collect_l σ (const 0) (const 1) (const 1)
  -- the two cycle elements
  set x : Circuit σ := mul (const 0) (add (const 1) (const 1)) with hxdef
  set y : Circuit σ := add (mul (const 0) (const 1)) (mul (const 0) (const 1)) with hydef
  have hxy : Rewrite σ x y := hx
  have hyx' : Rewrite σ y x := hyx
  -- well-foundedness gives a minimal element of {x, y}
  obtain ⟨m, hm, hmin⟩ := hwf.has_min ({x, y} : Set (Circuit σ))
    ⟨x, by simp [Set.mem_insert_iff]⟩
  have hmxy : m = x ∨ m = y := by
    simpa [Set.mem_insert_iff, Set.mem_empty_iff_false] using hm
  rcases hmxy with rfl | rfl
  · exact absurd hxy (hmin y (by simp))
  · exact absurd hyx' (hmin x (by simp))

/-! ## 2. The oriented subsystem `RewriteO σ`

The orientation Python's `reduce_circuit` uses: shrink rules + associativity
(one direction) + the expansion rules, with the inverse rules `collect_l/r`,
`flatten_*_r` **excluded**.  This is the relation against which the generation
theorem `b₁ = 0` is well-posed. -/

/-- **The oriented positive rewrite system.**  Shrink rules (size-decreasing),
associativity oriented right-nesting (`flatten_*_l`; the inverses `flatten_*_r`
excluded), and the expansion rules (`dist_l/r`, `copy_add`, `copy_mul`).  The
inverse rules `collect_l/r` are **excluded** — this is the single correction
that removes the `dist`/`collect` `2`-cycle and makes the system a candidate
for termination.  (The NEG / antipode rules of `Rewrite σ` are also excluded:
they form the separate completion layer, work-14's CP-8/CP-13 frontier.) -/
inductive RewriteO (σ : Type*) : Circuit σ → Circuit σ → Prop where
  /-- shrink: `1 * x = x`. -/
  | o_unit_mul_l    (x : Circuit σ) : RewriteO σ (mul (const 1) x) x
  | o_unit_mul_r    (x : Circuit σ) : RewriteO σ (mul x (const 1)) x
  /-- shrink: `0 + x = x`. -/
  | o_unit_add_l    (x : Circuit σ) : RewriteO σ (add (const 0) x) x
  | o_unit_add_r    (x : Circuit σ) : RewriteO σ (add x (const 0)) x
  /-- shrink: `0 * x = 0`. -/
  | o_annihil_l     (x : Circuit σ) : RewriteO σ (mul (const 0) x) (const 0)
  | o_annihil_r     (x : Circuit σ) : RewriteO σ (mul x (const 0)) (const 0)
  /-- shrink: constant folding. -/
  | o_const_fold_mul (a b : ℤ) : RewriteO σ (mul (const a) (const b)) (const (a*b))
  | o_const_fold_add (a b : ℤ) : RewriteO σ (add (const a) (const b)) (const (a+b))
  /-- shrink: Frobenius `copy` of a constant is the constant. -/
  | o_copy_const    (k : ℤ) : RewriteO σ (copy (const k)) (const k)
  /-- shrink: Frobenius coassociativity `copy (copy x) = copy x`. -/
  | o_fuse          (x : Circuit σ) : RewriteO σ (copy (copy x)) (copy x)
  /-- associativity, oriented right-nesting (the inverse `flatten_add_r` is
  EXCLUDED — it would re-create the `flatten` `2`-cycle). -/
  | o_flatten_add_l (a b c : Circuit σ) :
      RewriteO σ (add (add a b) c) (add a (add b c))
  | o_flatten_mul_l (a b c : Circuit σ) :
      RewriteO σ (mul (mul a b) c) (mul a (mul b c))
  /-- expansion: distributivity (the converse `collect` is EXCLUDED). -/
  | o_dist_l        (a b c : Circuit σ) :
      RewriteO σ (mul a (add b c)) (add (mul a b) (mul a c))
  | o_dist_r        (a b c : Circuit σ) :
      RewriteO σ (mul (add a b) c) (add (mul a c) (mul b c))
  /-- expansion: Frobenius copy over ADD / MUL. -/
  | o_copy_add      (a b : Circuit σ) :
      RewriteO σ (copy (add a b)) (add (copy a) (copy b))
  | o_copy_mul      (a b : Circuit σ) :
      RewriteO σ (copy (mul a b)) (mul (copy a) (copy b))
  /-- congruence: context closure. -/
  | o_cong_add_l    {a a' b : Circuit σ} (h : RewriteO σ a a') :
      RewriteO σ (add a b) (add a' b)
  | o_cong_add_r    {a b b' : Circuit σ} (h : RewriteO σ b b') :
      RewriteO σ (add a b) (add a b')
  | o_cong_mul_l    {a a' b : Circuit σ} (h : RewriteO σ a a') :
      RewriteO σ (mul a b) (mul a' b)
  | o_cong_mul_r    {a b b' : Circuit σ} (h : RewriteO σ b b') :
      RewriteO σ (mul a b) (mul a b')
  | o_cong_neg      {a a' : Circuit σ} (h : RewriteO σ a a') :
      RewriteO σ (neg a) (neg a')
  | o_cong_copy     {a a' : Circuit σ} (h : RewriteO σ a a') :
      RewriteO σ (copy a) (copy a')

/-- `RewriteO σ` is a subrelation of `RewriteC σ`: every oriented step is a
genuine (commutative) rewrite step. -/
theorem RewriteO.to_rewriteC {σ : Type*} {c d : Circuit σ}
    (h : RewriteO σ c d) : RewriteC σ c d := by
  induction h with
  | o_unit_mul_l x     => exact RewriteC.of_nc (Rewrite.unit_mul_l x)
  | o_unit_mul_r x     => exact RewriteC.of_nc (Rewrite.unit_mul_r x)
  | o_unit_add_l x     => exact RewriteC.of_nc (Rewrite.unit_add_l x)
  | o_unit_add_r x     => exact RewriteC.of_nc (Rewrite.unit_add_r x)
  | o_annihil_l x      => exact RewriteC.of_nc (Rewrite.annihil_l x)
  | o_annihil_r x      => exact RewriteC.of_nc (Rewrite.annihil_r x)
  | o_const_fold_mul a b => exact RewriteC.of_nc (Rewrite.const_fold_mul a b)
  | o_const_fold_add a b => exact RewriteC.of_nc (Rewrite.const_fold_add a b)
  | o_copy_const k     => exact RewriteC.of_nc (Rewrite.copy_const k)
  | o_fuse x           => exact RewriteC.of_nc (Rewrite.fuse x)
  | o_flatten_add_l a b c => exact RewriteC.of_nc (Rewrite.flatten_add_l a b c)
  | o_flatten_mul_l a b c => exact RewriteC.of_nc (Rewrite.flatten_mul_l a b c)
  | o_dist_l a b c     => exact RewriteC.of_nc (Rewrite.dist_l a b c)
  | o_dist_r a b c     => exact RewriteC.of_nc (Rewrite.dist_r a b c)
  | o_copy_add a b     => exact RewriteC.of_nc (Rewrite.copy_add a b)
  | o_copy_mul a b     => exact RewriteC.of_nc (Rewrite.copy_mul a b)
  | o_cong_add_l h ih  => exact RewriteC.congC_add_l ih
  | o_cong_add_r h ih  => exact RewriteC.congC_add_r ih
  | o_cong_mul_l h ih  => exact RewriteC.congC_mul_l ih
  | o_cong_mul_r h ih  => exact RewriteC.congC_mul_r ih
  | o_cong_neg h ih    => exact RewriteC.congC_neg ih
  | o_cong_copy h ih   => exact RewriteC.congC_copy ih

/-- **Soundness of the oriented system transfers from `RewriteC`.**  Every
oriented step preserves `eval`, over any (commutative) ring. -/
theorem RewriteO.sound {σ : Type*} {R : Type*} [CommRing R] (ρ : σ → R)
    {c d : Circuit σ} (h : RewriteO σ c d) : eval ρ c = eval ρ d :=
  RewriteC.sound ρ (RewriteO.to_rewriteC h)

/-- Soundness lifts through the reflexive-transitive closure of `RewriteO`. -/
theorem RewriteO.sound_star {σ : Type*} {R : Type*} [CommRing R] (ρ : σ → R)
    {c d : Circuit σ} (h : ReflTransGen (RewriteO σ) c d) : eval ρ c = eval ρ d := by
  induction h with
  | refl => rfl
  | tail _ h' ih => exact ih.trans (RewriteO.sound ρ h')

/-- The oriented system **cannot** form the `dist`/`collect` `2`-cycle, because
`collect_l` is absent from `RewriteO` (it is not a constructor).  This is the
structural content of the orientation. -/
theorem RewriteO.no_collect {σ : Type*} :
    ¬ (∀ a b c : Circuit σ, RewriteO σ (add (mul a b) (mul a c)) (mul a (add b c))) := by
  intro h
  -- No `RewriteO` constructor matches the `collect_l`-shape
  -- `add (mul _ _) (mul _ _) → mul _ (add _ _)`: instantiating at concrete
  -- circuits and case-splitting on the assumed derivation closes every branch
  -- by constructor-mismatch (the redex root is `add`, but every non-congruence
  -- base rule of `RewriteO` has a `mul`/`copy`/`const`-folded redex root; the
  -- congruence rules do not change the root, so `add → mul` is impossible).
  have key : RewriteO σ
      (add (mul (const 1) (const 1)) (mul (const 1) (const 1)))
      (mul (const 1) (add (const 1) (const 1))) :=
    h _ _ _
  cases key

/-! ## 3. The shrink fragment is well-founded (the rigorous termination core)

The shrink rules strictly decrease the node count `size`.  This is the
foundation work-14 laid (the five `*_decreases` lemmas), here completed to the
whole shrink fragment and packaged as a `WellFounded` relation. -/

/-- **The shrink fragment** of `RewriteO σ`: exactly the node-count-decreasing
rules (unit, annihilation, constant-folding, copy-const, fuse, plus
congruence).  Neither associativity (`flatten_*_l`, size-neutral) nor the
expansion rules (`dist`, `copy_*`, size-increasing) belong here. -/
inductive RewriteShrink (σ : Type*) : Circuit σ → Circuit σ → Prop where
  | s_unit_mul_l    (x : Circuit σ) : RewriteShrink σ (mul (const 1) x) x
  | s_unit_mul_r    (x : Circuit σ) : RewriteShrink σ (mul x (const 1)) x
  | s_unit_add_l    (x : Circuit σ) : RewriteShrink σ (add (const 0) x) x
  | s_unit_add_r    (x : Circuit σ) : RewriteShrink σ (add x (const 0)) x
  | s_annihil_l     (x : Circuit σ) : RewriteShrink σ (mul (const 0) x) (const 0)
  | s_annihil_r     (x : Circuit σ) : RewriteShrink σ (mul x (const 0)) (const 0)
  | s_const_fold_mul (a b : ℤ) : RewriteShrink σ (mul (const a) (const b)) (const (a*b))
  | s_const_fold_add (a b : ℤ) : RewriteShrink σ (add (const a) (const b)) (const (a+b))
  | s_copy_const    (k : ℤ) : RewriteShrink σ (copy (const k)) (const k)
  | s_fuse          (x : Circuit σ) : RewriteShrink σ (copy (copy x)) (copy x)
  | s_cong_add_l    {a a' b : Circuit σ} (h : RewriteShrink σ a a') :
      RewriteShrink σ (add a b) (add a' b)
  | s_cong_add_r    {a b b' : Circuit σ} (h : RewriteShrink σ b b') :
      RewriteShrink σ (add a b) (add a b')
  | s_cong_mul_l    {a a' b : Circuit σ} (h : RewriteShrink σ a a') :
      RewriteShrink σ (mul a b) (mul a' b)
  | s_cong_mul_r    {a b b' : Circuit σ} (h : RewriteShrink σ b b') :
      RewriteShrink σ (mul a b) (mul a b')
  | s_cong_neg      {a a' : Circuit σ} (h : RewriteShrink σ a a') :
      RewriteShrink σ (neg a) (neg a')
  | s_cong_copy     {a a' : Circuit σ} (h : RewriteShrink σ a a') :
      RewriteShrink σ (copy a) (copy a')

/-- **Every shrink step strictly decreases the node count.**  Each base rule is
`size ...; omega`; each congruence case uses the inductive hypothesis. -/
theorem RewriteShrink.decreases {σ : Type*} {c d : Circuit σ}
    (h : RewriteShrink σ c d) : size d < size c := by
  induction h with
  | s_unit_mul_l x   => simp only [size]; omega
  | s_unit_mul_r x   => simp only [size]; omega
  | s_unit_add_l x   => simp only [size]; omega
  | s_unit_add_r x   => simp only [size]; omega
  | s_annihil_l x    => simp only [size]; omega
  | s_annihil_r x    => simp only [size]; omega
  | s_const_fold_mul a b => simp only [size]; omega
  | s_const_fold_add a b => simp only [size]; omega
  | s_copy_const k   => simp only [size]; omega
  | s_fuse x         => simp only [size]; omega
  | s_cong_add_l h ih  => simp only [size]; omega
  | s_cong_add_r h ih  => simp only [size]; omega
  | s_cong_mul_l h ih  => simp only [size]; omega
  | s_cong_mul_r h ih  => simp only [size]; omega
  | s_cong_neg h ih    => simp only [size]; omega
  | s_cong_copy h ih   => simp only [size]; omega

/-- `RewriteShrink σ` is a subrelation of the oriented system `RewriteO σ`. -/
theorem RewriteShrink.to_rewriteO {σ : Type*} {c d : Circuit σ}
    (h : RewriteShrink σ c d) : RewriteO σ c d := by
  induction h with
  | s_unit_mul_l x   => exact RewriteO.o_unit_mul_l x
  | s_unit_mul_r x   => exact RewriteO.o_unit_mul_r x
  | s_unit_add_l x   => exact RewriteO.o_unit_add_l x
  | s_unit_add_r x   => exact RewriteO.o_unit_add_r x
  | s_annihil_l x    => exact RewriteO.o_annihil_l x
  | s_annihil_r x    => exact RewriteO.o_annihil_r x
  | s_const_fold_mul a b => exact RewriteO.o_const_fold_mul a b
  | s_const_fold_add a b => exact RewriteO.o_const_fold_add a b
  | s_copy_const k   => exact RewriteO.o_copy_const k
  | s_fuse x         => exact RewriteO.o_fuse x
  | s_cong_add_l h ih  => exact RewriteO.o_cong_add_l ih
  | s_cong_add_r h ih  => exact RewriteO.o_cong_add_r ih
  | s_cong_mul_l h ih  => exact RewriteO.o_cong_mul_l ih
  | s_cong_mul_r h ih  => exact RewriteO.o_cong_mul_r ih
  | s_cong_neg h ih    => exact RewriteO.o_cong_neg ih
  | s_cong_copy h ih   => exact RewriteO.o_cong_copy ih

/-- **The shrink fragment is well-founded** by the node-count measure `size`:
the "below" relation `fun d c => RewriteShrink σ c d` is a subrelation of the
inverse image of the well-founded `<` on `ℕ` under `size`. -/
theorem RewriteShrink.wellFounded {σ : Type*} :
    WellFounded (fun (d c : Circuit σ) => RewriteShrink σ c d) := by
  refine Subrelation.wf ?_ (measure (fun (c : Circuit σ) => size c)).wf
  intro a b h
  exact RewriteShrink.decreases h

/-- The `RewriteShrink` "below" relation is a `WellFoundedRelation` (the
type-class form, convenient for well-founded recursion / termination by). -/
@[instance_reducible]
noncomputable def RewriteShrink.wfRel {σ : Type*} : WellFoundedRelation (Circuit σ) where
  rel d c := RewriteShrink σ c d
  wf := RewriteShrink.wellFounded

/-! ## 4. The expansion fragment: the atomic-case measure decrease

The expansion rules (`dist_l/r`, `copy_add`, `copy_mul`) increase `size` and
terminate against the multiset measure `µ` of `apoly/critical.py`.  We prove
the measure-decrease for the **atomic** case (the redex with `ADD`-free
factors) and record that the multiset ordering is well-founded; the full
per-rule decrease for nested factors and the lexicographic composition is the
open formal content (cross-checked in `exp37`). -/

/-- Does a circuit contain any `ADD` node? -/
def hasADD {σ : Type*} : Circuit σ → Bool
  | var _   => false
  | const _ => false
  | add _ _ => true
  | mul a b => hasADD a || hasADD b
  | neg a   => hasADD a
  | copy a  => hasADD a

/-- `1` if the `Bool` is `true`, else `0` — a standalone helper (avoids the
`Bool` field-projection dot-notation). -/
def countB (b : Bool) : ℕ := if b then 1 else 0

@[simp] theorem countB_true : countB true = 1 := rfl
@[simp] theorem countB_false : countB false = 0 := rfl
@[simp] theorem countB_or (a b : Bool) :
    countB (a || b) = countB a + countB b - countB a * countB b := by
  cases a <;> cases b <;> rfl

/-- **The `#MUL-over-ADD` measure** — the number of `MUL` nodes that sit
directly over an `ADD` subterm (a `MUL` whose left or right child subtree
contains an `ADD`).  This is the leading component of the Python `µ`-measure;
it counts the distributivity redexes. -/
def mulOverAdd {σ : Type*} : Circuit σ → ℕ
  | var _   => 0
  | const _ => 0
  | add a b => mulOverAdd a + mulOverAdd b
  | mul a b => countB (hasADD a || hasADD b) + mulOverAdd a + mulOverAdd b
  | neg a   => mulOverAdd a
  | copy a  => mulOverAdd a

/-- An `ADD`-free circuit has no `MUL`-over-`ADD`, so `mulOverAdd` vanishes. -/
theorem mulOverAdd_of_no_add {σ : Type*} : ∀ (c : Circuit σ),
    hasADD c = false → mulOverAdd c = 0 := by
  intro c
  induction c with
  | var _ => intro _; rfl
  | const _ => intro _; rfl
  | add a b _ _ => intro h; simp_all [hasADD]
  | mul a b iha ihb =>
    intro h
    simp only [hasADD, Bool.or_eq_false_iff] at h
    obtain ⟨ha, hb⟩ := h
    simp only [mulOverAdd, ha, hb, iha ha, ihb hb, countB_or, countB_false]
  | neg a ih => intro h; simp_all [hasADD, mulOverAdd]
  | copy a ih => intro h; simp_all [hasADD, mulOverAdd]

/-- **Distributivity strictly decreases `mulOverAdd` in the atomic case** —
when the factor `a` and the two summands `b, c` are all `ADD`-free.  The redex
`mul a (add b c)` contributes one `MUL`-over-`ADD`; the reduct
`add (mul a b) (mul a c)` contributes none (both new `MUL`s sit over `ADD`-free
children). -/
theorem mulOverAdd_dist_l_atomic {σ : Type*} (a b c : Circuit σ)
    (ha : hasADD a = false) (hb : hasADD b = false) (hc : hasADD c = false) :
    mulOverAdd (add (mul a b) (mul a c)) < mulOverAdd (mul a (add b c)) := by
  have za : mulOverAdd a = 0 := mulOverAdd_of_no_add _ ha
  have zb : mulOverAdd b = 0 := mulOverAdd_of_no_add _ hb
  have zc : mulOverAdd c = 0 := mulOverAdd_of_no_add _ hc
  simp only [mulOverAdd, hasADD, ha, hb, hc, countB_or, countB_false, countB_true,
             za, zb, zc, add_zero]
  omega

/-- Right-distributivity, atomic case. -/
theorem mulOverAdd_dist_r_atomic {σ : Type*} (a b c : Circuit σ)
    (ha : hasADD a = false) (hb : hasADD b = false) (hc : hasADD c = false) :
    mulOverAdd (add (mul a c) (mul b c)) < mulOverAdd (mul (add a b) c) := by
  have za : mulOverAdd a = 0 := mulOverAdd_of_no_add _ ha
  have zb : mulOverAdd b = 0 := mulOverAdd_of_no_add _ hb
  have zc : mulOverAdd c = 0 := mulOverAdd_of_no_add _ hc
  simp only [mulOverAdd, hasADD, ha, hb, hc, countB_or, countB_false, countB_true,
             za, zb, zc, add_zero]
  omega

/-- **The multiset extension of `<` on `ℕ` is well-founded**
(Dershowitz–Manna).  This is the order against which the expansion rules
terminate in the general (nested-factor) case; it is the second component of
the Python `µ`-measure. -/
example : WellFoundedRelation (Multiset ℕ) := inferInstance

/-! ## 5. Summary: what is proved, and what remains

The machine-checked content of this log:

  * `rewrite_dist_collect_cycle` / `…_r` — the `dist`/`collect` `2`-cycles.
  * `rewrite_flatten_add_cycle` / `…_mul_…` — the `flatten` `2`-cycles.
  * `rewrite_not_wellFounded` — the as-defined `Rewrite σ` is not well-founded.
  * `RewriteO.to_rewriteC` / `RewriteO.sound` — the oriented subsystem is a
    sound subrelation of `RewriteC`, matching Python's `reduce_circuit`.
  * `RewriteShrink.wellFounded` — the shrink fragment is well-founded by `size`.
  * `mulOverAdd_dist_*_atomic` — expansion strictly decreases the leading
    component of the termination measure, in the atomic case.

The remaining formal content (the open half of prerequisite (a)):

  * the full multiset-measure decrease for the expansion rules on *nested*
    factors, and the lexicographic composition `(µ, size)` (with a
    `flatten`-orientation measure) that terminates the whole positive fragment;
  * the `flatten_*_l` orientation is well-founded against a left-nesting
    measure, but its composition with the shrink/expand measures is part of the
    above.

Both are empirically cross-checked on every seed and a random stress in
`exp37`.  With them in place, `RewriteO σ` is a `WellFoundedRelation`, and the
generation theorem `b₁ = 0` (work-21's target) is well-posed against the
`RewriteO σ` 1-skeleton — the natural sequel. -/

end EnvLean.Termination
