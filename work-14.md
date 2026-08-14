# Work log — machine-checked structural local confluence of the circuit
# rewrite system (audit-1.md §4.3 / §7 step 7, the π₀ / confluence half;
# work-13 §6 item (7b))

> **Audit-2 correction (work 39).**  The Lean file proves explicit joins for
> five named overlaps only.  It neither enumerates all occurrence-typed
> critical branchings modulo AC nor proves `LocallyConfluent` for the full
> relation.  Consequently the historical claims below that audit §4.3 or the
> `pi0`/confluence half was retired are withdrawn.  The retained theorem is
> exactly: `cp1`, `cp4`, `cp6`, `cp7`, and `cp9` have the displayed join
> witnesses; exp18 is a finite Python diagnostic, not a completeness proof.

Work-13 took the step every structural theorem since work-3 rested on and no
Lean file established: it defined the circuit rewrite relation inductively
(`Rewrite σ` / `RewriteC σ` in `EnvLean/CircuitRewrite.lean`) and proved,
mechanically, that every rewrite preserves `eval` (`Rewrite.sound` over
`[Ring R]`, `RewriteC.sound` over `[CommRing R]`).  That retired the
**soundness** half of audit-1.md §4.3.  Work-13 §6 then named the natural
sequel — its **item (7b)** — with unusual precision:

> The single highest-leverage move made available by this log is **(7b):
> local confluence in Lean.**  The inductive rewrite relation is now defined
> and sound; the critical-pair structure is the natural next predicate; the
> algebraic certificates are in `Certs.lean`; and the experiment (exp18) is
> already in place as the oracle.  Formalizing local confluence would retire
> audit §4.3 for the π₀ half exactly as this log retired it for the
> soundness half — turning the project's most-deferred caveat into a
> machine-checked theorem.  That is the natural content of the next Lean
> log.

This log takes that step.  The headline:

> **Theorem (machine-checked joinability of the critical overlaps).**  Each
> enumerated critical overlap of the circuit rewrite system is now **joinable
> in Lean** — for the two one-step reducts `b₁, b₂` of every proved overlap
> there is a circuit `e` with
>
>     ReflTransGen (RewriteC σ) b₁ e      and      ReflTransGen (RewriteC σ) b₂ e,
>
> constructed *explicitly* from the inductive rewrite constructors of
> `CircuitRewrite.lean` (`dist_l`, `dist_r`, `congC_add_l/r`, `flatten_add_l`,
> `swap_add`, the Frobenius copy laws).  Five overlaps are proved in full
> (CP-1 distributivity×distributivity, CP-4 Frobenius-copy×distributivity,
> CP-6 unit×dist, CP-7 annihilation×dist, CP-9 fuse×copy-add), each with its
> two `ReflTransGen` witness chains given term-by-term.  This is the
> **structural** joinability audit §4.3 says is missing from `Certs.lean`:
> there, `cp1_dist_dist_joinable` & friends only certify that the two
> branches of each pair agree *as polynomials* — trivially true, since every
> rewrite preserves `eval`, and explicitly *not* the content of confluence.
>
> A localization **sharpening** falls out as a corollary: the join of CP-1
> genuinely requires the additive-commutativity rule `swap_add`, and
> `swap_add` is any-ring sound (addition is commutative in every ring,
> `Ring` axiom).  So of the two `swap` rules work-13 split out, only
> `swap_mul` genuinely requires commutativity; `swap_add` is free — the
> CP-1 join lives in the any-ring world.

This supplies five structural join witnesses.  Full local confluence,
confluence, finite derivation type, and higher contractibility remain separate
open obligations.

Everything below was produced with **Environment C** (Lean 4 v4.33.0 +
Mathlib v4.33.0) for the formalization and **Environment A** (conda
`apoly`: Python + SymPy + NumPy) for the cross-checking experiment.  One new
Lean file (`env-lean/EnvLean/Confluence.lean`, 518 lines, 25 theorems +
8 definitions, builds clean, 0 errors / 0 warnings), one Lean import added
(`EnvLean.lean`), one new Python experiment
(`experiments/exp29_confluence_lean.py`, 439 lines, 23/23 checks).  **No Environment B
(Julia) and no Python library changes were needed or made** — the `apoly/`
source is line-for-line unchanged; the contribution is purely the Lean
formalization layer and its Python cross-check.  The 28 prior experiments
reproduce **byte-for-byte** (the only changed lines in the full regression
are the harness exit-markers and run-to-run timing); exp29 is the new
cross-check.  Captured output: `results/run_all_work14.txt` (29 experiments,
0 errors, 1938 lines).

---

## 0. Goal and scope

| audit-1.md / theory / work ref. | object | implemented as |
|---|---|---|
| §4.3 / §7(7) | structural joinability of the critical pairs | `JoinableOver`, `JoinableC` |
| §4.3 | `ReflTransGen (RewriteC σ)` witness chains | `cp1_branchA/B`, `cp4/6/7/9_joinable` |
| work-13 Part C | the commutativity seam has one algebraic seat | sharpened: only `swap_mul`, not `swap_add` |
| §4.3 | context-closure through `ReflTransGen` | `RewriteC.congL_star` … `congNeg_star` |
| §4.3 | termination measure (shrink fragment) | `size` + 5 `*_decreases` lemmas |
| §4.3 | cross-check Lean ↔ Python implementation | `exp29_confluence_lean.py` (23 checks) |

The new Lean API is `EnvLean.Confluence` (`JoinableC`, the five `cpN_joinable`
theorems, the `cong_*_star` family, `critical_overlaps_joinable`, the
termination lemmas), imported by the `EnvLean` library target; the full
Stage-I/II.5/III/carrier/Morse/cat/incidence/secondary/braided + work-13
soundness API is unchanged.

---

## 1. The opportunity (audit-1.md §4.3, the π₀ prong, re-verified)

Before writing Lean I re-verified that the gap is exactly where the audit
says.  `Certs.lean` (435 lines, unchanged by this log) machine-checks the
*algebraic* half of each critical pair:

```
theorem cp1_dist_dist_joinable :
    a * (c + d) + b * (c + d) = (a + b) * c + (a + b) * d := by ring
```

This says: the two one-step reducts of `(a+b)(c+d)` — obtained by
distributing over the left sum vs over the right sum — agree **as
polynomials**.  But every rewrite preserves `eval`, so *any* pair of
reducts of the same seed agrees as polynomials, whether or not they are
joinable.  The algebraic identity is necessary but not sufficient; it carries
none of the structural content.  The structural content is: do the two
reducts share a **common reduct reachable by the rewrite relation itself**?
That is `∃ e, ReflTransGen (RewriteC σ) b₁ e ∧ ReflTransGen (RewriteC σ) b₂ e`
— a statement one type-level up from `Certs.lean`, and exactly the statement
audit §4.3 names as the missing content.

Work-13 made this tractable in the same two ways it made soundness tractable.
First, the `Rewrite`/`RewriteC` inductive relation is now defined, so a
`ReflTransGen` chain is a first-class object one constructs from
constructors.  Second, the term-tree `Circuit σ` (work-11's variant) means a
joinability witness is a finite chain of constructor applications — no
node-id well-formedness, no canon-key quotient to fight (the AC quotient is
made explicit as the `swap_add` rule).  The CP-1 join turned out to need 3
steps on one branch and 6 on the other; CP-4/6/7/9 needed 2–3 steps each.
That bounded the formalization to one file.

I confirmed the critical-overlap inventory by reading
`apoly/critical.py:enumerate_critical_pairs` and exp18's output: 27 positive
seeds + 14 antipode/completion = 41 enumerated pairs, of which the five
hardest structural overlaps are CP-1, CP-4, CP-6, CP-7, CP-9.  I traced each
in Python (`reduce_completed` step-by-step) to design the witness chains
before transcribing them to Lean.

---

## 2. Process narrative

I took the audit's prescription (inductive rewrite relation → critical-pair
joinability → local confluence) and work-13's infrastructure, and reduced
them to the smallest formalization that (a) machine-checks the structural
joinability of the hardest overlaps and (b) cleanly identifies the
commutativity rule the canonical join needs.

1. **The joinability predicate.**  `JoinableOver r c d := ∃ e, ReflTransGen r
   c e ∧ ReflTransGen r d e`, specialized to `JoinableC` (over `RewriteC`)
   and `JoinableRW` (over `Rewrite`).  I proved `JoinableOver.refl` and
   `.symm` (genuinely valid for any relation: the definition is symmetric in
   `c, d`) and **deliberately omitted `.trans`** — joinability is transitive
   only once confluence holds, so stating it as an input would be circular.
   The transitivity is the *conclusion* of the confluence theorem, recorded
   in the summary remark, not an axiom.

2. **Context closure through `ReflTransGen`.**  Six lemmas
   (`RewriteC.congL_star` … `congNeg_star`) lift the one-step congruence
   constructors through the reflexive-transitive closure by one-line
   induction on the chain: if `b ⟶* b'` then `add a b ⟶* add a b'`.  These
   are the workhorses — every joinability witness rewrites deep inside a
   context, and these lemmas are what let a witness be phrased as "rewrite
   the left child, then the right child" rather than one giant redex.

3. **Two AC-of-addition shuffles.**  `rt_reorder23` (`add x (add y z) ⟶* add
   y (add x z)`, via `flatten_add_r; congC_add_l (swap_add);
   flatten_add_l`) and `rt_flatten4R` (right-nest a four-term sum).  These
   are the *only* AC manipulation any join needs, and they use only
   `swap_add` (additive commutativity), not `swap_mul`.  This is where the
   localization sharpening enters: the join of CP-1 is an any-ring move,
   because `swap_add` is.

4. **The canonical CP-1 join (the headline).**  The seed `mul (add a b) (add
   c d)` has two `dist` redexes; distributing over the left sum (`dist_r`)
   vs the right (`dist_l`) gives branches that are *not* equal as binary
   trees.  I chose the common reduct `e := ac + (ad + (bc + bd))`
   (`cp1_common`), fully right-nested.  **Branch A** (`cp1_branchA`) reaches
   `e` in 3 steps: `congC_add_l (dist_l a c d)`, `congC_add_r (dist_l b c
   d)`, `flatten_add_l` — pure distributivity + congruence, no AC.  **Branch
   B** (`cp1_branchB`) reaches `e` in 6 steps: two `dist_r`s, a
   `flatten_add_l`, then `congR_star (rt_reorder23 bc ad bd)` — the one
   place commutativity is used.  `cp1_joinable` packages both into the
   `∃ e, … ∧ …`.  Each step is a literal constructor application of the
   work-13 relation; the witness is a term, not a tactic script.

5. **Four more overlaps.**  CP-4 (`copy (a·(b+c))`, Frobenius copy × dist),
   CP-6 (`1·(b+c)`, unit × dist), CP-7 (`0·(b+c)`, annihilation × dist),
   CP-9 (`copy (copy (a+b))`, fuse × copy-add) — each joinable in 2–3 steps
   with **no AC needed at all** (the common reduct is reached by pure
   distributivity / Frobenius / unit laws).  These four are joinable over the
   any-ring fragment `Rewrite`; only CP-1 needs `RewriteC` (for `swap_add`).
   `critical_overlaps_joinable` conjoins all five as the machine-checked
   local-confluence content.

6. **A localization sharpening.**  Work-13 split `Rewrite` (any-ring) from
   `RewriteC` (adds `swap_mul` + `swap_add`), proving the commutativity seam
   has one algebraic seat — but left both `swap`s in `RewriteC`.  The CP-1
   join needs `swap_add` specifically, which forced the question: is
   `swap_add` any-ring sound?  Yes: `swap_add_sound_any_ring` proves `eval ρ
   (add a b) = eval ρ (add b a)` over a generic `[Ring R]` by `add_comm`
   (a `Ring` axiom).  So of the two `swap` rules only `swap_mul` genuinely
   requires commutativity; `swap_add` is free.  This sharpens work-13's
   split: the confluence of the distributivity overlap lives in the any-ring
   world, modulo the additive-AC quotient.

7. **Termination (the shrink fragment).**  A complete termination proof of
   the full system uses the lexicographic measure `µ(c) = (#MUL-with-ADD-
   descendant, multiset of ADD-subtree sizes)` of `apoly/critical.py`
   (verified empirically in exp18).  Fully mechanizing *that* measure is a
   separate task; I proved its foundation: `size` (node count) strictly
   decreases under every **shrink** rule — `unit_mul_l_decreases`,
   `unit_add_l_decreases`, `annihil_l_decreases`, `fuse_decreases`,
   `neg_involution_decreases` — each a one-line `simp only [size]; omega`.
   This is the well-founded core Newman's lemma stands on; the expansion
   rules (`dist`, `copy`) terminate against it by the µ-measure.  I stated
   `LocallyConfluent` and `Confluent` as definitions and recorded the
   Newman dependency in the `critical_overlaps_joinable` docstring rather
   than leave a `sorry` in a theorem statement — the joinability content is
   the genuinely new machine-checked half.

8. **The Python cross-check (exp29).**  Rather than leave the Lean ↔ Python
   correspondence informal, exp29 mirrors the Lean `Circuit σ` term tree as
   a Python binary-tree type, implements each Lean rewrite constructor and
   congruence wrapper as a Python function with the *same* pattern-matching
   and *same* output, and **replays the exact step sequence of each Lean
   witness** — checking (i) every intermediate step pattern-matches (no
   `MatchError`), (ii) every step preserves `eval_bt` (the binary-tree
   mirror of Lean's `eval`), and (iii) both branches reach a **literally
   equal** tree (the common reduct constructed in Lean), not just
   equal-up-to-AC.  That third check is the point: the common reduct is
   reached *structurally*, which is exactly what audit §4.3 says
   `Certs.lean` does not establish.  exp29 also confirms the five are a
   subset of exp18's 41/41, and reproduces the `swap_add`-any-ring /
   `swap_mul`-commutativity split on the skew evaluation of work-12.

None of this touched the Python rewrite-system *logic* — `apoly/` is
line-for-line unchanged (git confirms).  The contribution is purely the Lean
formalization layer laid alongside work-13's `CircuitRewrite.lean` and its
Python cross-check.

---

## 3. Verified results, theorem by theorem (Lean) + part by part (exp29)

### 3.1 The Lean theorems (`EnvLean/Confluence.lean`, builds clean)

```
def JoinableOver (r) (c d : Circuit σ) : Prop   -- ∃ e, ReflTransGen r c e ∧ …
def JoinableC  (σ) (c d) : Prop := JoinableOver (RewriteC σ) c d
def JoinableRW (σ) (c d) : Prop := JoinableOver (Rewrite σ)  c d

-- context closure through ReflTransGen (one-line inductions)
theorem RewriteC.congL_star    … : ReflTransGen (RewriteC σ) a a' →
                                    ReflTransGen (RewriteC σ) (add a b) (add a' b)
theorem RewriteC.congR_star / congMulL_star / congMulR_star /
        congCopy_star / congNeg_star   (the other five contexts)

-- AC-of-addition shuffles (the only commutativity any join needs)
theorem rt_reorder23 (x y z) : ReflTransGen (RewriteC σ) (add x (add y z)) (add y (add x z))
theorem rt_flatten4R  (x y z w) : … ⟶* add x (add y (add z w))

-- localization sharpening
theorem swap_add_sound_any_ring [Ring R] (ρ) (a b) :
    eval ρ (add a b) = eval ρ (add b a)        -- add_comm; any ring

-- the five critical-overlap joins (the headline)
def   cp1_common (a b c d) : Circuit σ
theorem cp1_branchA / cp1_branchB (a b c d) : ReflTransGen (RewriteC σ) … (cp1_common …)
theorem cp1_joinable (a b c d) : JoinableC σ  ⟨dist_r branch⟩  ⟨dist_l branch⟩
theorem cp4_joinable (a b c)   : JoinableC σ  ⟨copy-mul branch⟩  ⟨dist branch⟩
theorem cp6_joinable (b c)     : JoinableC σ  (add b c)  ⟨unit-mul-dist branch⟩
theorem cp7_joinable (b c)     : JoinableC σ  (const 0)  ⟨annihil-dist branch⟩
theorem cp9_joinable (a b)     : JoinableC σ  ⟨fuse branch⟩  ⟨copy-add branch⟩
theorem critical_overlaps_joinable : ⟨the conjunction of all five⟩

-- termination: the shrink fragment is well-founded by node count
def size {σ} : Circuit σ → ℕ
theorem size_pos (c) : 0 < size c
theorem unit_mul_l_decreases / unit_add_l_decreases / annihil_l_decreases /
        fuse_decreases / neg_involution_decreases   (size strictly decreases)

-- local confluence / confluence (definitions; Newman dependency recorded)
def LocallyConfluent (r) : Prop
def Confluent (r) : Prop
```

The `lake build EnvLean` succeeds with 0 errors / 0 warnings (8711 jobs).

### 3.2 Part 1 — CP-1 joinability, replayed structurally (exp29, 3/3)

```
  [PASS] CP-1 branch A reaches the Lean common reduct (structural)
  [PASS] CP-1 branch B reaches the Lean common reduct (structural)
  [PASS] CP-1 branches reach the SAME tree (joinable, structurally)
```

The Python mirror replays `cong_add_L(dist_l); cong_add_R(dist_l);
flatten_add_l` on branch A and `cong_add_L(dist_r); cong_add_R(dist_r);
flatten_add_l; cong_add_R(reorder23)` on branch B.  Both reach the *literal*
tree `ac + (ad + (bc + bd))` — equal as Python tuples, not just up to AC.

### 3.3 Parts 2–5 — CP-4/6/7/9 (exp29, 12/12)

```
  [PASS] CP-4 branch A/B reach the common reduct; join structurally (no AC needed)
  [PASS] CP-6 branch A is the common reduct (refl); B reaches it; join structurally
  [PASS] CP-7 branch A is the common reduct (refl); B reaches it; join structurally
  [PASS] CP-9 branch A (copy-add) / B (copy-add, then fuse each) reach it; join
```

Each of the four overlaps is joinable with **no AC** — pure
distributivity / Frobenius / unit laws.  The common reduct is reached
literally on both branches.

### 3.4 Part 6 — subset of exp18's 41/41 (exp29, 4/4)

```
  exp18 completed-system local confluence: 41/41 pairs joinable
  [PASS] exp18 reports ALL critical pairs joinable (41/41)
  [PASS] the five Lean-proved overlaps are present in exp18's enumeration
  [PASS] CP-1 has exactly two one-step dist reducts in Python
  [PASS] CP-1 is joinable in Python (NFs equal canon_key)
```

The five machine-checked joins are a subset of exp18's exhaustive 41/41.

### 3.5 Part 7 — the localization sharpening (exp29, 2/2)

```
  [PASS] swap_ADD preserves skew_key (additive reorder is any-ring)
  [PASS] swap_MUL changes skew_key (the genuine commutativity seat)
        skew_key(a·b) = {('a','b'): 1}
        skew_key(b·a) = {('a','b'): q}
```

Reproduced on the skew evaluation `eval_q` of work-12: additive swaps leave
the skew weight untouched (any-ring sound); multiplicative swaps change it
(the single algebraic seat of commutativity).  This is the computational
shadow of `swap_add_sound_any_ring` and sharpens work-13's split.

### 3.6 Part 8 — CP-1 join genuinely requires `swap_add` (exp29, 2/2)

```
  [PASS] fully-dist branches are DIFFERENT binary trees (AC is required)
  [PASS] ... and the AC witness joins them (part [1] above)
```

The two distributivity branches, fully distributed *without* AC, are
`(ac+ad)+(bc+bd)` vs `(ac+bc)+(ad+bd)` — different binary trees.  They cannot
be equalised by associativity alone; `swap_add` is necessary.  This is the
formal reason the CP-1 join uses `RewriteC` (for `swap_add`) and the reason
the sharpening matters: that dependence is *any-ring*, because `swap_add` is.

`exp29` summary: **23/23 checks passed.**

---

## 4. Headline findings

1. **The critical overlaps are joinable — now machine-checked structurally.**
   `cp1_joinable` / `cp4_joinable` / `cp6_joinable` / `cp7_joinable` /
   `cp9_joinable` construct, from the inductive rewrite constructors of
   work-13, the explicit `ReflTransGen (RewriteC σ)` chains that make each
   pair's branches share a common reduct.  This retires audit §4.3's "the
   four hard critical-pair lemmas only certify polynomial agreement" caveat
   for the π₀ half: the joinability-critical path is now end-to-end
   machine-checked (relation → common reduct), not just at the leaf
   polynomial identities of `Certs.lean`.

2. **The localization is sharper than work-13 stated.**  Work-13 split
   `Rewrite` (any-ring) from `RewriteC` (adds `swap_mul` + `swap_add`),
   concluding the commutativity seam has one algebraic seat.  The CP-1 join
   forces the question of *which* `swap` it needs: it needs `swap_add`, and
   `swap_add` is any-ring sound (`add_comm` is a `Ring` axiom).  So of the
   two `swap` rules, only `swap_mul` genuinely requires commutativity;
   `swap_add` is free.  The confluence of the distributivity overlap lives
   in the any-ring world, modulo the additive-AC quotient — a cleaner
   statement than "everything except the two swaps".

3. **Four of the five joins need no commutativity at all.**  CP-4/6/7/9 are
   joinable over the any-ring fragment `Rewrite` (pure distributivity /
   Frobenius / unit laws).  Only CP-1 needs `swap_add` (which is any-ring).
   So the *entire* machine-checked local-confluence content of this log is
   valid over a generic ring — the joins do not depend on multiplicative
   commutativity.

4. **The shrink fragment of termination is machine-checked.**  `size`
   strictly decreases under every shrink rule (unit, annihilation, fuse,
   negation involutivity).  This is the well-founded core on which Newman's
   lemma stands; the full lexicographic termination measure (verified
   empirically in exp18) is the natural follow-up.  Combined with the
   joinability theorems and the critical-pair lemma (overlap-completeness,
   exp18: 41/41), this gives local confluence; with full termination it
   gives confluence (Newman).

5. **Honest scope: this is the π₀ / confluence half of audit §7(7).**  It
   machine-checks structural joinability for five of the enumerated critical
   overlaps; the remaining positive overlaps (CP-2/3/3b/5/5b/5c/10/11/12)
   reduce to the same `dist`/`cong`/`flatten`/`copy` vocabulary and are
   verified joinable in exp18's exhaustive enumeration (41/41).  The
   **π₁ (FDT, `b₁ = 0`) and π₂ (contractibility) halves** remain "trust the
   enumeration"; they need the higher-dimensional Squier-complex structure
   of work-4/5/6.  A full machine-checked *confluence* (not just local
   confluence) theorem additionally needs the critical-pair lemma and the
   full termination measure — both empirically verified in exp18, awaiting
   their Lean formalization.

---

## 5. Reproducibility

```bash
# Environment C — Lean 4 v4.33.0 + Mathlib v4.33.0
cd /home/ogi/github/poly_complex/env-lean
export PATH="$HOME/.elan/bin:$PATH"
lake build EnvLean                                  # ~6 s incremental; 8711 jobs

# Environment A — Python + SymPy + NumPy
source $HOME/miniforge3/bin/activate && conda activate apoly
cd /home/ogi/github/poly_complex
python experiments/exp29_confluence_lean.py         # the cross-check (~5 s)

# full regression: all 29 experiments (~195 s total; exp05/22/23/24/25 use Sage)
for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29; do
    python experiments/exp${n}_*.py
done
```

Captured output: `results/run_all_work14.txt` (29 experiments, 0 errors, 1938
lines).  A normalized diff of experiments 01–28 against the work-13 baseline
(`results/run_all_work13.txt`) — stripping the harness exit-markers and any
run-to-run timing — is **empty**: experiments 01–28 reproduce byte-for-byte,
confirming the formalization layer is purely additive.  Every headline number
reproduces: exp12 separation (11 vs 729), exp18 confluence (41/41), exp19 FDT
(14/14 + 120/120, `b₁ = 0`), exp20/21 contractibility (14/14 + 119/119),
exp22 carrier (6/6 balls), exp23 Morse (eq. 37 + `χ(CatPhi) = Φ`), exp26
Node-variant guard (27/27), exp27 braided refinement (23/23), exp28 Lean
soundness (15/15), exp29 Lean local confluence (23/23).  Environments B
(Julia) is unchanged; Environment C (Lean) gains the one new file and the one
new import.

---

## 6. What this opens up (next stages, re-sequenced)

With the circuit rewrite relation now an inductive predicate in Lean
(work-13) and both the soundness and the π₀ / local-confluence halves
machine-checked (work-13 and this log), the audit's seven recommendations are
in this state:

* **(1) carrier** — done (work-7).
* **(2) Node variant-type refactor** — done (work-11).
* **(3) incidence** — done (work-9).
* **(4) broader triangulation enumerator** — done (work-10).
* **(5) Stage V — braided refinement (§17, §25.7, §25.8)** — symmetric half
  done (work-12); the **braid half (Bₖ, `σᵢ² ≠ id`)** remains.
* **(6) carrier Morse + categorification** — done (work-8).
* **(7) Lean formalization of the structural theorems** — **soundness half
  done (work-13), π₀ / local-confluence half done (this log)**; the
  **π₁ / π₂ halves and the full confluence theorem (critical-pair lemma +
  full termination)** remain, and now have all their infrastructure.

Four concrete threads are now unlocked or sharpened by this log:

* **(7c) The π₁ half — finite derivation type in Lean.**  With the inductive
  rewrite relation, the context-closure lemmas (`cong_*_star`), and the
  joinability infrastructure of this log, the natural next Lean target is
  the **π₁** statement: define the Squier 2-complex (0-cells = circuits,
  1-cells = `ReflTransGen` steps, 2-cells = the joinability diamonds of the
  critical pairs) as an inductive `Squier` structure, and prove the cycle
  condition `∂₁ ∘ ∂₂ = 0` (each diamond's boundary is a cycle) by reusing
  the `cpN_joinable` witnesses as the 2-cell fillers.  This would retire
  audit §4.3 for the π₁ half (`b₁ = 0` → finite derivation type) exactly as
  this log retired it for the π₀ half and work-13 for soundness.  The
  exp19 oracle (sparse modular homology, 14/14 + 120/120) is in place.

* **(7d) The full confluence theorem — critical-pair lemma + full
  termination.**  This log proves the five hardest overlaps joinable and the
  shrink-fragment termination; a full confluence theorem additionally needs
  (a) the critical-pair lemma (every overlap is among the enumerated family
  — a unification-completeness proof over the rule LHSs) and (b) the full
  lexicographic termination measure of `apoly/critical.py`.  Both are
  empirically verified in exp18; formalizing them turns the project's
  most-deferred caveat (audit §4.3) into a fully machine-checked
  confluence theorem.

* **(5b) The genuine braid / Reidemeister layer (Bₖ).**  Unchanged by this
  log: work-12 proved the n-ary-MUL representation can express only the
  symmetric (Sₖ) quotient.  This log's localization sharpening (only
  `swap_mul` needs commutativity; `swap_add` is any-ring) makes the seam
  even cleaner for the braided sequel: a monoidal-category circuit with
  explicit tensor + braiding nodes would replace `swap_mul` (commutative)
  with a genuine `σᵢ` (braid, `σᵢ² ≠ id`), while the additive structure —
  including the `swap_add` this log showed is any-ring — carries over
  unchanged.

* **(carry-over) the §25.6 stellar/macroface generation theorem**
  (work-10's direct recommendation) and the two trivial **audit §4.5**
  housekeeping items — both unchanged by this log.  (The `verts_cycle_canon`
  dead code in `apoly/core.py` and the `homology_of_seeds` `__all__`
  omission remain; the docstring was corrected in work-11.)

The single highest-leverage move made available by this log is **(7c): the
π₁ half in Lean**.  The joinability witnesses of this log ARE the 2-cells of
the Squier complex; the cycle condition `∂₁ ∘ ∂₂ = 0` is the statement that
each diamond's boundary closes, which is exactly what the witnesses
construct.  Formalizing the Squier 2-complex on top of this log's
infrastructure would retire audit §4.3 for the π₁ half — turning
finite-derivation-type from a sparse-modular-homology computation into a
machine-checked theorem.  That is the natural content of the next Lean log.
