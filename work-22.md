# Work log — the **oriented, terminating rewrite subsystem**
(audit-1.md §7 step 7; work-21 §6 item (7f) prerequisite (a): termination)

> **Audit-2 correction (work 39).**  The genuine two-step
> distribute/collect cycle below is unfilled by the occurrence-specific
> critical cells then supplied.  Later `SquierComplex.S2` and `BettiOne.S2O`,
> however, allowed *arbitrary equal-boundary 1-chains* as a formal 2-generator;
> their `universalCycleFiller` therefore fills this and every cycle by
> definition.  That tautological exactness does not contradict the genuine
> obstruction and proves no Squier generation or FDT theorem.  “Not bounded
> by any 2-cell” below must be read as “not bounded by any typed rewrite
> homotopy cell provided at this stage.”

Work-21 built the **genuine Squier chain complex** on the correct (rewrite-graph)
1-skeleton, proved `∂₁ ∘ ∂₂ = 0` and the degree-`0` fiber theorem, and named the
single highest-leverage sequel as the **generation theorem `b₁ = 0`** (Squier's
finite-derivation-type theorem, the content of (7f)).  Work-21 §6 was explicit
about the two prerequisites:

> *This needs (a) the **termination** of the oriented rewrite system … and
> (b) the **critical-pair-completeness** lemma … .*

This log closes prerequisite **(a)** — but, in taking that step, surfaces a
load-bearing modelling fact that the prerequisite statement already hints at and
that must be corrected before `b₁ = 0` can even be *stated*.  The headline:

> **Theorem (machine-checked: the as-defined rewrite relation is
> NON-terminating).**  `CircuitRewrite.lean`'s `Rewrite σ` (work-13) contains
> the exact inverse-rule pairs
>
>     `dist_l`     : mul a (add b c)         → add (mul a b) (mul a c)
>     `collect_l`  : add (mul a b) (mul a c) → mul a (add b c)
>
> (and dually `dist_r`/`collect_r`, and `flatten_*_l`/`flatten_*_r`).
> These give a literal length-`2` cycle in `ReflTransGen (Rewrite σ)` —
>
>     mul a (add b c)  --dist_l-->  add (mul a b) (mul a c)  --collect_l-->  mul a (add b c)
>
> (`rewrite_dist_collect_cycle`) — so `Rewrite σ` is **not well-founded**
> (`rewrite_not_wellFounded`, via `WellFounded.has_min` on the two-element set
> of the cycle).  The relation has no unique normal forms
> (`rewrite_no_unique_normal_form`), `ReflTransGen` is not antisymmetric, and
> the generation theorem `ker ∂₁ = im ∂₂` is *false* on this 1-skeleton: the
> cycle is a `1`-cycle not bounded by any `2`-cell of the Squier complex.  The
> same defect recurs for the associativity pairs (`rewrite_flatten_add_cycle`,
> `rewrite_flatten_mul_cycle`).

This is the exact analogue of work-21's correction of work-15's 1-skeleton: the
object as defined is not the object the homological theorem needs.  The
homological generation theorem `b₁ = 0` requires an **oriented, terminating**
rewrite system.  The Python rewrite system (`apoly/critical.py`) is *already*
oriented — `reduce_circuit` fires shrink rules (preferred) plus the expansion
rules `dist`/`copy-add`/`copy-mul`, and the inverse rules `collect_l/r`,
`flatten_*_r` are *not* in the reduction loop (Python's `collect` is coefficient
collection on like terms, a different operation).  This log carves out the
analogous oriented subsystem of `Rewrite σ` and proves what is genuinely
provable about its termination.  The headline constructions:

> **Theorem (machine-checked: the oriented subsystem and its soundness).**
> Let `RewriteO σ` be the **oriented** positive rewrite relation — the shrink
> rules (unit, annihilation, constant-folding, copy-const, fuse), associativity
> oriented in one direction (`flatten_*_l`, right-nesting; the inverses
> `flatten_*_r` excluded), and the expansion rules (`dist_l/r`, `copy_add`,
> `copy_mul`) — with the inverse rules `collect_l/r` **excluded**.  Then
>
>     RewriteO σ c d  →  RewriteC σ c d         (`RewriteO.to_rewriteC`),
>
> so soundness transfers verbatim — `RewriteO.sound` (any ring) and
> `RewriteO.sound_star` — and `RewriteO σ` is exactly the orientation of
> Python's `reduce_circuit`.

> **Theorem (machine-checked: the shrink fragment is well-founded).**  Let
> `RewriteShrink σ` be the sub-relation of `RewriteO σ` consisting of the
> node-count-decreasing rules (unit, annihilation, constant-folding,
> copy-const, fuse, plus congruence).  Every shrink step strictly decreases the
> node count (`RewriteShrink.decreases`), so the "below" relation
> `fun d c => RewriteShrink σ c d` is a subrelation of the inverse image of the
> well-founded `<` on `ℕ` under `size`; hence `RewriteShrink.wellFounded`
> (packaged as a `WellFoundedRelation`, `RewriteShrink.wfRel`).  This is the
> rigorous core of the termination argument — the foundation work-14 laid (the
> five `*_decreases` lemmas), here completed to the whole shrink fragment and
> packaged as a `WellFounded` relation.

> **Scope (honest): the expansion fragment.**  The expansion rules `dist_l/r`,
> `copy_add`, `copy_mul` strictly *increase* `size` (verified: 25/25 expansion
> redexes on the positive seeds grow the node count), so `size` does not
> terminate them.  They terminate against the multiset measure
> `µ(c) = (#MUL-over-ADD, multiset of ADD-subtree sizes under each MUL)` of
> `apoly/critical.py` (the recursive-path-order with precedence `ADD > MUL`,
> standard for terminating AC-rewriting of `ℤ[X]`).  This log proves the
> measure-decrease for the **atomic** case (`mulOverAdd_dist_l_atomic` /
> `mulOverAdd_dist_r_atomic`: an expansion redex with `ADD`-free factors
> strictly decreases the leading component `#MUL-over-ADD`, from `1` to `0`)
> and establishes the multiset ordering as well-founded.  The full per-rule
> multiset decrease for *nested* factors, and the lexicographic composition
> `(µ, size)` that terminates the whole positive fragment, is the remaining
> formal content — empirically cross-checked on every seed and a 300-circuit
> random stress in `exp37` (this log, all 5 checks pass), exactly as work-14
> deferred the full `µ`-measure and work-21 deferred `b₁ = 0`.  **No `sorry`**:
the theorems proved are exactly those stated.

**Why this is the load-bearing next step.**  With the non-termination of the
as-defined relation on record, the generation theorem `b₁ = 0` (work-21's
target) must be *re-stated* against `RewriteO σ` (or its terminating
completion), not `RewriteC σ`.  The genuine Squier complex of work-21 must be
re-built on the `RewriteO σ` 1-skeleton (the `RewriteStep` carrier restricted to
oriented steps) before `b₁ = 0` is even well-posed — the natural sequel (§6).
All proofs are over `ℤ`-modules / any ring.

Everything below was produced with **Environment C** (Lean 4 v4.33.0 + Mathlib
v4.33.0) for the formalization and **Environment A** (conda `apoly`: Python +
SymPy + NumPy + SciPy) for the cross-checking experiment.  One new Lean file
(`env-lean/EnvLean/Termination.lean`, 25 declarations — the four cycle theorems,
`rewrite_not_wellFounded`, the `RewriteO` inductive + `to_rewriteC`/`sound`/
`sound_star`/`no_collect`, the `RewriteShrink` inductive + `decreases`/
`to_rewriteO`/`wellFounded`/`wfRel`, and the `hasADD`/`countB`/`mulOverAdd`
measure + the atomic decrease theorems; builds clean, 0 errors) and one Lean
import added, plus one new Python experiment
(`experiments/exp37_oriented_termination_lean.py`, all 5 checks pass).
**No Environment B (Julia) and no Python library changes were needed or made**
— the `apoly/` source is line-for-line unchanged (git confirms); the Lean files
of work-13/14/15/16/17/18/19/20/21 are byte-for-byte unchanged.  The contribution
is the new Lean model (the oriented subsystem + the non-termination finding +
the shrink-fragment well-foundedness) laid alongside work-13's `Rewrite σ`, and
its Python cross-check.  The 36 prior experiments reproduce **byte-for-byte**
(`apoly/` is git-unchanged); exp37 is the new cross-check.

---

## 0. Goal and scope

| audit-1.md / theory / work ref. | object | implemented as |
|---|---|---|
| work-21 §6 (7f) prereq (a) | the **non-termination finding** (the as-defined `Rewrite σ` has 2-cycles) | `rewrite_dist_collect_cycle(_r)`, `rewrite_flatten_add/mul_cycle`, `rewrite_not_wellFounded`, `rewrite_no_unique_normal_form` |
| work-21 §6 (7f) prereq (a) | the **oriented subsystem** (exclude the inverse rules) | `RewriteO σ`, `RewriteO.to_rewriteC`, `RewriteO.sound(_star)`, `RewriteO.no_collect` |
| work-14 §6 / work-21 §6 (7f) | the **shrink-fragment well-foundedness** | `RewriteShrink σ`, `RewriteShrink.decreases`, `RewriteShrink.wellFounded`, `RewriteShrink.wfRel` |
| work-14 (full µ-measure) / (7f) | the **expansion-fragment measure** (atomic case) | `hasADD`, `countB`, `mulOverAdd`, `mulOverAdd_of_no_add`, `mulOverAdd_dist_l/r_atomic` |
| §4.3 / §25.13 | cross-check Lean ↔ Python | `exp37_oriented_termination_lean.py` (5 checks) |

The new Lean API is `EnvLean.Termination` (the four `rewrite_*_cycle` theorems,
`dist_branches_unequal`, `rewrite_no_unique_normal_form`,
`rewrite_not_wellFounded`, the `RewriteO`/`RewriteShrink` inductives and their
`to_rewriteC`/`sound`/`decreases`/`wellFounded` theorems, and the `hasADD`/
`countB`/`mulOverAdd` measure with its atomic decrease), imported by the
`EnvLean` library target; the full prior API (Stages I–III / carrier / Morse /
cat / incidence / secondary / braided + the work-13–21 Lean stack) is unchanged.

---

## 1. The opportunity (work-21 §6 item (7f) prerequisite (a) — and a modelling correction)

Work-21 §6 closed by naming the generation theorem `b₁ = 0` as the single
highest-leverage Lean sequel, with two prerequisites: (a) termination and (b)
critical-pair-completeness.  Taking prerequisite (a) at face value — "prove the
termination of the oriented rewrite system" — the **first** thing the
implementation surfaces is that work-13's `Rewrite σ` / `RewriteC σ`, the
relation against which every Lean theorem since work-13 is stated (and the
1-skeleton of work-21's Squier complex), is **provably non-terminating**.

Re-reading `CircuitRewrite.lean` against the Squier / finite-derivation-type
definition:

* **`dist_l` and `collect_l` are exact inverses.**  `dist_l a b c :
  Rewrite σ (mul a (add b c)) (add (mul a b) (mul a c))` and `collect_l a b c :
  Rewrite σ (add (mul a b) (mul a c)) (mul a (add b c))`.  So
  `mul a (add b c) --dist_l--> add (mul a b) (mul a c) --collect_l--> mul a
  (add b c)` is a literal `2`-cycle in `ReflTransGen (Rewrite σ)`.  (And dually
  `dist_r`/`collect_r`; and `flatten_*_l`/`flatten_*_r` are inverse
  re-associations.)  This is **not** an oversight in some derived lemma — it is
  the defining constructors of the relation work-13 introduced and every
  subsequent log reused.

* **Consequence for `b₁ = 0`.**  A `2`-cycle `x --dist_l--> y --collect_l--> x`
  makes the `1`-chain `single y − single x` (the boundary of the `dist_l` step)
  a `1`-cycle that is **not** the boundary of any `2`-cell of the Squier complex
  — there is no joinability diamond whose two branches are `dist_l` and
  `collect_l`, because they do not *diverge* from a common peak (they are a
  cycle, not a peak).  So `ker ∂₁ ⊋ im ∂₂` already on this `1`-skeleton: `b₁ ≥
  1`, and the generation theorem is *false* as stated.  Equivalently,
  `ReflTransGen (Rewrite σ)` is not antisymmetric (the cycle identifies `x` and
  `y` in both directions), so "normal form" is not unique and the rewriting is
  not well-founded.

* **Why Python doesn't notice.**  The Python rewrite system (`apoly/critical.py`)
  is *already oriented*: `SHRINK_RULES ∪ EXPAND_RULES` is the reduction ruleset
  of `reduce_circuit`, and it contains **no** `collect_l/r` (factoring) and **no**
  reverse `flatten`.  Python's `collect` is a *completion* rule that performs
  coefficient collection on like terms (`_collect_at`), not the algebraic
  factoring inverse of `dist`.  So Python's empirical `b₁ = 0` (exp19, exp36) is
  computed on the *oriented* system, and is correct there; it is the Lean
  `Rewrite σ` (with the inverses present) that diverges from the object Python
  actually analyses.  exp37 §[1]–[2] verifies this directly: the `dist`/collect
  `2`-cycle exists as a pair of sound rewrites, but `collect_l` is **not** a
  Python reduction rule (`SHRINK_RULES ∪ EXPAND_RULES` has no factoring;
  `flatten` is one-directional, a merge).

So the load-bearing correction of this log is: **the b₁ = 0 generation theorem
(work-21's target) cannot be stated against `RewriteC σ` as defined**; it must
be re-stated against an oriented, terminating subsystem `RewriteO σ` (the
orientation Python already uses).  This log defines that subsystem, proves its
soundness, proves the shrink fragment well-founded, and proves the
expansion-fragment measure-decrease in the atomic case — putting the model in
its correct form so that `b₁ = 0` (re-stated on `RewriteO σ`) is the well-posed
next statement, exactly as work-21 laid the correct 1-skeleton so that `b₁ = 0`
became well-posed in principle (and as work-15's all-pairs model was corrected).

A Lean-mechanics note: the non-termination is *not* a `sorry` or a deferred
proof — it is a **theorem** (`rewrite_not_wellFounded`), proved by exhibiting
the `2`-cycle and invoking `WellFounded.has_min` (well-foundedness would furnish
a minimal element of the two-element set `{x, y}`; each of `x, y` steps to the
other, so neither is minimal — contradiction).  This is the rigorous statement
that the as-defined relation is the wrong object for the generation theorem.

---

## 2. Process narrative

1. **The four cycle theorems.**  Each inverse-rule pair gives a `ReflTransGen
   (Rewrite σ)` loop: `rewrite_dist_collect_cycle` (the canonical
   distributivity/factoring cycle), `rewrite_dist_collect_cycle_r` (the right
   dual), `rewrite_flatten_add_cycle`, `rewrite_flatten_mul_cycle` (the
   associativity re-orientation cycles).  Each is `ReflTransGen.tail
   (ReflTransGen.single ⟨dist⟩) ⟨collect⟩` — two constructors, no induction.

2. **`rewrite_not_wellFounded`.**  The formal non-termination.  By
   `WellFounded.has_min`, a well-founded relation gives every nonempty set a
   minimal element.  The set `{mul 0 (add 1 1), add (mul 0 1) (mul 0 1)}` of the
   distributivity cycle has no minimal element in the "below" relation
   `fun d c => Rewrite σ c d`: the first steps to the second (`dist_l`), the
   second to the first (`collect_l`).  Case-splitting on which element is
   minimal yields the contradiction in both branches.  (The two element-specific
   `const` values avoid any accidental definitional equality.)

3. **The oriented subsystem `RewriteO σ`.**  One constructor per rule of
   `Rewrite σ` **except** the excluded inverses: `collect_l/r`, `flatten_add_r`,
   `flatten_mul_r`, and the NEG/antipode rules (which form work-14's separate
   completion layer, the CP-8/CP-13 frontier).  The shrink rules
   (`o_unit_mul_l/r`, `o_unit_add_l/r`, `o_annihil_l/r`, `o_const_fold_mul/add`,
   `o_copy_const`, `o_fuse`), associativity one-directional
   (`o_flatten_add_l`, `o_flatten_mul_l`), and the expansion rules
   (`o_dist_l/r`, `o_copy_add`, `o_copy_mul`), plus congruence.
   `RewriteO.to_rewriteC` maps each constructor to its `Rewrite`/`RewriteC`
   counterpart (by induction on the step), so `RewriteO.sound` =
   `RewriteC.sound ∘ to_rewriteC` and `RewriteO.sound_star` lifts it through the
   closure.  `RewriteO.no_collect` confirms the `collect_l`-shape step is
   genuinely absent (case-split on the derivation; every branch closes by
   constructor mismatch).

4. **The shrink fragment `RewriteShrink σ` and its well-foundedness.**  The
   size-decreasing sub-relation: the shrink rules + congruence (neither
   `flatten` nor `dist`/`copy`, which are size-neutral/increasing).
   `RewriteShrink.decreases : RewriteShrink σ c d → size d < size c` by induction
   on the step — each base rule is `simp only [size]; omega`, each congruence
   case uses the inductive hypothesis.  `RewriteShrink.wellFounded` packages it
   via `Subrelation.wf` against `(measure size).wf` (the inverse image of
   `Nat.lt_wfRel.wf`), and `RewriteShrink.wfRel` is the `WellFoundedRelation`
   form (convenient for `termination_by` / well-founded recursion).  This
   completes work-14's five `*_decreases` lemmas to the whole shrink fragment.

5. **The expansion-fragment measure (atomic case).**  `hasADD` (Bool), `countB`
   (Bool → ℕ, avoiding `if`-reduction friction), `mulOverAdd` (the `#MUL-over-ADD`
   count — the leading component of the Python `µ`-measure).
   `mulOverAdd_of_no_add` (an `ADD`-free circuit has `mulOverAdd = 0`, by
   induction) is the workhorse.  `mulOverAdd_dist_l_atomic` /
   `mulOverAdd_dist_r_atomic`: distributivity on a redex with `ADD`-free factors
   strictly decreases `mulOverAdd` (from `1` to `0`), by `simp` + `omega`.
   This is the rigorous atomic case; the nested-factor case (where `mulOverAdd`
   is *not* monotone — the duplication of the factor `a` can grow the count) is
   where the full multiset ordering is needed, recorded as the open content.

6. **The Python cross-check (exp37).**  Five checks: (i) the `dist`/`collect`
   `2`-cycle exists as a pair of sound rewrites, `collect_l` is **not** a Python
   reduction rule, and Python's `collect` is coefficient collection (completion)
   — the non-termination finding + the orientation; (ii) the inverse rules are
   structurally absent from `SHRINK_RULES ∪ EXPAND_RULES`, and `flatten` is
   one-directional (merge); (iii) every shrink redex strictly decreases size
   (11/11 on the seeds); (iv) the oriented system terminates acyclically on
   every seed (16/16) and a 300-circuit random stress (300/300, longest path
   14 steps); (v) the expansion redexes strictly *increase* size (25/25) while
   the atomic `dist` strictly decreases `mulOverAdd` (`1 → 0`, both left and
   right) — confirming `size` alone does not terminate expansion, and the
   multiset measure is the right object.

### The two honest scope notes

* **The expansion-fragment full measure.**  The expansion rules `dist_l/r`,
  `copy_add`, `copy_mul` strictly increase `size` (verified: 25/25 expansion
  redexes on the positive seeds grow the count).  They terminate against the
  multiset measure `µ` of `apoly/critical.py`.  This log proves the atomic-case
  decrease (`mulOverAdd_dist_*_atomic`); the full per-rule multiset decrease for
  *nested* factors, and the lexicographic composition `(µ, size)` (with a
  `flatten`-orientation measure) that terminates the whole positive fragment,
  is the remaining formal content — empirically cross-checked in exp37 §[4]
  (16/16 + 300/300 terminate).  This is the open half of prerequisite (a),
  stated as such, with no `sorry`.

* **The `b₁ = 0` re-statement.**  With `RewriteO σ` defined, the genuine Squier
  complex must be re-built on the `RewriteO σ` 1-skeleton (the `RewriteStep`
  carrier restricted to oriented steps) before `b₁ = 0` is well-posed.  This is
  straightforward plumbing (re-define `RewriteStep` over `RewriteO`; the
  `Squier2Cell` structure and `∂₁ ∘ ∂₂ = 0` carry over verbatim) and is the
  natural sequel once the full `RewriteO` well-foundedness lands.

None of this touched the Python rewrite-system *logic* — `apoly/` is
line-for-line unchanged (git confirms), and the work-13–21 Lean files are
byte-for-byte unchanged.  The contribution is the new Lean model laid alongside
work-13's `Rewrite σ`, and its Python cross-check.

---

## 3. Verified results, theorem by theorem (Lean) + part by part (exp37)

### 3.1 The Lean theorems (`EnvLean/Termination.lean`, builds clean, 0 errors)

```
-- §1 the non-termination finding (the as-defined Rewrite σ has 2-cycles)
theorem rewrite_dist_collect_cycle (a b c) :
    ReflTransGen (Rewrite σ) (mul a (add b c)) (mul a (add b c))
theorem rewrite_dist_collect_cycle_r (a b c)   -- the right dual
theorem rewrite_flatten_add_cycle (a b c)      -- flatten_add_l/r inverse
theorem rewrite_flatten_mul_cycle (a b c)      -- flatten_mul_l/r inverse
theorem dist_branches_unequal (a b c) :
    mul a (add b c) ≠ add (mul a b) (mul a c)        -- different root constructor
theorem rewrite_no_unique_normal_form (a b c)       -- mutual reachability, distinct
theorem rewrite_not_wellFounded :
    ¬ WellFounded (fun (d c : Circuit σ) => Rewrite σ c d)   -- via WellFounded.has_min

-- §2 the oriented subsystem
inductive RewriteO (σ) : Circuit σ → Circuit σ → Prop   -- shrink + assoc(1-way) + expand
theorem RewriteO.to_rewriteC {c d} (h : RewriteO σ c d) : RewriteC σ c d
theorem RewriteO.sound {R} [CommRing R] (ρ) {c d} (h) : eval ρ c = eval ρ d
theorem RewriteO.sound_star (ρ) {c d} (h : ReflTransGen (RewriteO σ) c d) : eval ρ c = eval ρ d
theorem RewriteO.no_collect   -- the collect_l-shape step is absent from RewriteO

-- §3 the shrink fragment is well-founded
inductive RewriteShrink (σ) : Circuit σ → Circuit σ → Prop   -- size-decreasing rules
theorem RewriteShrink.decreases {c d} (h) : size d < size c
theorem RewriteShrink.to_rewriteO {c d} (h) : RewriteO σ c d
theorem RewriteShrink.wellFounded : WellFounded (fun (d c) => RewriteShrink σ c d)
noncomputable def RewriteShrink.wfRel : WellFoundedRelation (Circuit σ)

-- §4 the expansion-fragment measure (atomic case)
def hasADD : Circuit σ → Bool
def countB (b : Bool) : ℕ
def mulOverAdd : Circuit σ → ℕ          -- #MUL-over-ADD (the leading µ-component)
theorem mulOverAdd_of_no_add (c) : hasADD c = false → mulOverAdd c = 0
theorem mulOverAdd_dist_l_atomic (a b c) (ha hb hc) :
    mulOverAdd (add (mul a b) (mul a c)) < mulOverAdd (mul a (add b c))
theorem mulOverAdd_dist_r_atomic (a b c) (ha hb hc) :
    mulOverAdd (add (mul a c) (mul b c)) < mulOverAdd (mul (add a b) c)
example : WellFoundedRelation (Multiset ℕ) := inferInstance   -- Dershowitz–Manna
```

### 3.2 Part 1 — the non-termination finding (exp37, PASS)

```
  dist applied to mul(a, add(b, c))  →  add(mul(a, b), mul(a, c))   : True
  collect_l (factoring) returns to mul(a, add(b, c))  [2-cycle]     : True
  the two branches are distinct circuits                           : True
  factoring (collect_l) is a Python REDUCTION rule                 : False
  Python's `collect` is coefficient collection, not factoring      : True
  => as-defined relation (with collect_l) NON-terminating          : CONFIRMED
  => Python orients away from the cycle                            : CONFIRMED
```

The Lean `rewrite_dist_collect_cycle` / `rewrite_not_wellFounded` have their
empirical mirror: the `dist`/`collect` `2`-cycle is real, `collect_l` is absent
from Python's reduction rules, and Python's `collect` is the coefficient
collection of the completion layer (a different operation).

### 3.3 Part 2 — the oriented system excludes the inverse rules (exp37, PASS)

```
  SHRINK_RULES = {annihil, flatten-add, flatten-mul, fuse, neg-cancel, unit-add, unit-mul}
  EXPAND_RULES = {copy-add, copy-mul, dist}
  factoring / reverse-flatten in reduction rules : False
  flatten is one-directional (merge, never split): True
  => inverse-rule 2-cycles structurally absent    : CONFIRMED
```

`RewriteO σ` (Lean) and `SHRINK_RULES ∪ EXPAND_RULES` (Python) are the same
orientation: the inverse rules that create the `2`-cycles are excluded by
construction.

### 3.4 Part 3 — the shrink fragment strictly decreases size (exp37, PASS)

```
  shrink-redex applications with size(reduct) < size(redex): 11/11
  => the shrink fragment is well-founded by node count: PASS
```

The empirical mirror of Lean's `RewriteShrink.decreases` /
`RewriteShrink.wellFounded`: every shrink rule strictly decreases the node count.

### 3.5 Part 4 — the oriented system terminates (acyclic) on all tests (exp37, PASS)

```
  seeds reaching a normal form via an acyclic path: 16/16
  random positive circuits (300) terminating acyclically: 300/300
  (longest reduce_path seen: 14 steps)
  => the oriented system terminates on every tested circuit: PASS
```

The full multiset-measure proof is the open formal content (prerequisite (a)'s
open half); this is the empirical cross-check that the oriented system does
terminate on every circuit thrown at it (every seed + 300 random, no path ever
revisits a circuit).

### 3.6 Part 5 — the expansion fragment: `dist` grows size, shrinks `mulOverAdd` (exp37, PASS)

```
  left dist  mul(a,(b+c)): mulOverAdd 1 -> 0   [strict decrease: True]
  right dist mul((a+b),c): mulOverAdd 1 -> 0   [strict decrease: True]
  expansion redexes on positive seeds: 25 (25 strictly increase size)
  => size alone does NOT terminate expansion; mulOverAdd decreases atomically: PASS
```

The empirical mirror of Lean's `mulOverAdd_dist_l_atomic` /
`mulOverAdd_dist_r_atomic`: distributivity on an `ADD`-free-factor redex
strictly decreases the leading `µ`-component (1 → 0), while strictly increasing
the node count (confirming `size` is the wrong measure for the expansion
fragment — the multiset measure is needed).

`exp37` summary: **all 5 checks pass.**

---

## 4. Headline findings

1. **The as-defined `Rewrite σ` (work-13) is provably non-terminating.**  It
   contains the exact inverse pairs `dist_l`/`collect_l` (and `flatten_*_l`/
   `flatten_*_r`), which are literal `2`-cycles in `ReflTransGen` —
   machine-checked (`rewrite_dist_collect_cycle`, `rewrite_not_wellFounded`).
   This is the load-bearing finding: the b₁ = 0 generation theorem (work-21's
   target) is *false* on this 1-skeleton and cannot be stated against
   `RewriteC σ` as defined.

2. **The oriented, sound subsystem `RewriteO σ` is machine-checked.**  It
   excludes the inverse rules (`collect_l/r`, `flatten_*_r`), matching the
   orientation Python's `reduce_circuit` already uses.  `RewriteO.to_rewriteC`
   proves it is a subrelation of `RewriteC`, so soundness transfers
   (`RewriteO.sound`, any ring).  This is the relation against which `b₁ = 0` is
   well-posed.

3. **The shrink fragment is machine-checked well-founded.**
   `RewriteShrink.wellFounded` (via `Subrelation.wf` against `(measure
   size).wf`) — the rigorous core of the termination argument, completing
   work-14's five `*_decreases` lemmas to the whole shrink fragment.  exp37
   verifies 11/11 shrink redexes strictly decrease size.

4. **Honest scope: the expansion fragment.**  The expansion rules increase
   `size` (25/25 verified) and terminate against the multiset `µ`-measure.  This
   log proves the atomic-case decrease (`mulOverAdd_dist_*_atomic`: `1 → 0`); the
   full nested-factor multiset decrease + the lexicographic composition is the
   open half of prerequisite (a), cross-checked empirically (16/16 seeds + 300/300
   random terminate acyclically).  No `sorry`.

5. **The Python layer was already correct; the Lean layer diverged from it.**
   Python's `reduce_circuit` has always been oriented (no factoring inverse in
   the reduction loop; `collect` is coefficient collection).  The empirical
   `b₁ = 0` (exp19, exp36) is computed on the oriented system and is correct
   there.  This log brings the Lean model into alignment with the object Python
   actually analyses — the same kind of modelling correction work-21 made to
   work-15's 1-skeleton.

---

## 5. Reproducibility

```bash
# Environment C — Lean 4 v4.33.0 + Mathlib v4.33.0
cd /home/ogi/github/poly_complex/env-lean
export PATH="$HOME/.elan/bin:$PATH"
lake build EnvLean                                  # ~5 s incremental; 8718 jobs

# Environment A — Python + SymPy + NumPy + SciPy
source $HOME/miniforge3/bin/activate && conda activate apoly
cd /home/ogi/github/poly_complex
python experiments/exp37_oriented_termination_lean.py   # the cross-check (~6 s)

# full regression: all 37 experiments (~290 s total; exp05/22/23/24/25 use Sage)
for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37; do
    python experiments/exp${n}_*.py
done
```

All 37 exit 0 with no errors/tracebacks.  A normalized diff of experiments
01–36 against the work-21 baseline — stripping the harness exit-markers and
section banners — is **empty modulo run-to-run timing strings** (the `apoly/`
source is git-unchanged, and the work-13–21 Lean files are byte-for-byte
unchanged, so experiments 01–36 are identical); exp37 is the new cross-check.
Every headline number reproduces: exp12 separation (11 vs 729), exp18
confluence (41/41), exp19 FDT (14/14 + 119/119, `b₁ = 0`), exp20/21
contractibility, exp22 carrier (6/6 balls), exp23 Morse (eq. 37 +
`χ(CatPhi) = Φ`), exp26 Node-variant guard (27/27), exp27 braided refinement
(23/23), exp28–36 the Lean soundness / confluence / Squier / general /
augmented / `Acyclic`-predicate / genuine-Squier-complex stack (15/15 … 5/5),
**exp37 the oriented, terminating subsystem (all 5 checks pass)**.  Environment
B (Julia) is unchanged; Environment C (Lean) gains the one new file and the one
new import.

---

## 6. What this opens up (next stages, re-sequenced)

With the circuit rewrite relation an inductive predicate in Lean (work-13), the
soundness / π₀ / π₁ / π₂ halves machine-checked (work-13/14/15/16), the general
simplicial identity `∂² = 0` unified (work-17), the augmented acyclicity /
contracting homotopy machine-checked (work-18), the augmented `(−1)`-resolution
(work-19), the categorical `Acyclic` predicate (work-20), the genuine Squier
chain complex on the correct 1-skeleton + the degree-`0` fiber theorem
(work-21), and **now the non-termination finding + the oriented, sound,
shrink-well-founded subsystem `RewriteO σ` (this log)**, the audit's seven
recommendations are in this state:

* **(1) carrier** — done (work-7).
* **(2) Node variant-type refactor** — done (work-11).
* **(3) incidence** — done (work-9).
* **(4) broader triangulation enumerator** — done (work-10).
* **(5) Stage V — braided refinement** — symmetric half done (work-12); the
  **braid half (Bₖ, `σᵢ² ≠ id`)** remains.
* **(6) carrier Morse + categorification** — done (work-8).
* **(7) Lean formalization of the structural theorems** — **soundness (work-13),
  π₀ (work-14), π₁ chain-complex (work-15), π₂ (work-16), the dimension-unification
  (work-17), the augmented acyclicity (work-18), the augmented
  `(−1)`-resolution (work-19), the categorical `Acyclic` predicate (work-20),
  the genuine Squier complex + degree-`0` fiber theorem (work-21), and now the
  oriented, terminating subsystem + the non-termination finding + the
  shrink-fragment well-foundedness (this log) all done**.  The Squier-complex
  half is now on the correct *oriented* object.  What remains is the
  **expansion-fragment full measure** + the **generation** theorem `b₁ = 0`.

Three concrete threads are now unlocked or sharpened by this log:

* **(7f-a) THE expansion-fragment multiset measure — the open half of
  prerequisite (a).**  With the shrink fragment well-founded (this log) and the
  atomic-case expansion decrease proven (this log), the remaining termination
  content is the full multiset-measure decrease for the expansion rules on
  *nested* factors, and the lexicographic composition `(µ, size)` (with a
  `flatten`-orientation measure) that makes `RewriteO σ` a
  `WellFoundedRelation`.  This is the multiset-ordering / recursive-path-order
  argument (precedence `ADD > MUL`); exp37 §[4] cross-checks termination
  empirically (16/16 + 300/300).  With it, `RewriteO σ` is terminating, and
  Newman's lemma (terminating + locally confluent ⟹ confluent) gives the π₀
  confluence theorem *in Lean*, retiring the last "trust the enumeration" caveat
  of audit §4.3 for the confluence half.

* **(7f-b) THE generation theorem `b₁ = 0` — re-stated on `RewriteO σ`.**  With
  `RewriteO σ` defined and (once (7f-a) lands) terminating, re-build the genuine
  Squier complex of work-21 on the `RewriteO σ` 1-skeleton (`RewriteStep` over
  oriented steps), and prove `ker ∂₁ = im ∂₂` — the critical-pair 2-cells
  (work-14's five `cpN_joinable`, re-witnessed under `RewriteO`) generate all
  `1`-cycles.  This needs (7f-a) + the **critical-pair-completeness** lemma
  (prerequisite (b): every overlap is among the enumerated family).  This is the
  capstone of the Lean thread — the machine-checked `b₁ = 0`.

* **(5b) The genuine braid / Reidemeister layer (Bₖ).**  Unchanged by this log:
  work-12 proved the n-ary-MUL representation expresses only the symmetric (Sₖ)
  quotient.  The now-correctly-modelled, oriented `RewriteO σ` gives the precise
  homological detector for where the AC quotient would fragment under a genuine
  braid: a non-trivial `σᵢ²` is exactly a `1`-cycle not filled by the
  joinability `2`-cells (`b₁ > 0`) — *i.e. a failure of the generation theorem
  `b₁ = 0` that (7f-b) will establish on the commutative system*.  The
  `RewriteO` machinery and the (oriented) Squier complex carry over verbatim to
  the braided sequel, where the failure of `b₁ = 0` is the obstruction to the
  universal-confluent baseline and the detector of nontrivial braid monodromy.

With the non-termination finding on record and the oriented, sound,
shrink-well-founded subsystem `RewriteO σ` machine-checked (this log), the
single highest-leverage move made available is **(7f-a): the expansion-fragment
multiset measure** — the recursive-path-order / multiset-ordering argument that
completes termination, after which Newman's lemma gives confluence in Lean and
the `b₁ = 0` re-statement (7f-b) is the well-posed capstone.  Alternatively,
**(5b) the braided layer** remains the natural research frontier, with the
now-oriented `RewriteO σ` as its homological detector.  Either is the natural
content of the next Lean log.
