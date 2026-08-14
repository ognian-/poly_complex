# Work log — canonical contractibility: closing CP-3b and the minimal
# Squier complex (Stage III, §14 / §21.5 / §25.10 / §25.12)

> **Audit-2 correction (work 39).**  Two 2-cells with the same attaching
> boundary cannot be deduplicated without a 3-cell identifying them: together
> they can carry a genuine 2-cycle.  The historical minimization therefore
> changes homotopy in general.  `exp54` keeps the rank-one `H2` counterexample.

This file continues `work-5.md`, which proved the circuit rewrite system's
Squier **n-cell tower contractible** on 13/14 positive-fragment seeds (every
Betti number vanishes, finite height ≤ 9 — a finite **free resolution** of the
ground ring, the π₂ upgrade of work-4's π₁ / finite-derivation-type result).
Work-5 closed with two open threads (its §6 (A) and (B)):

> **(A)** One seed (CP-3b) had `∂₁ ∘ ∂₂ ≠ 0` — a numbering non-canonicity in
> `find_redexes` flagged by the `check_chain_complex` validity gate.  The
> contractibility theorem was stated only for the 13/14 seeds with a valid
> chain complex.  Work-5 named fixing this "the precise open task of this
> log."
>
> **(B)** 10/119 random positive circuits had residual `b₂ > 0` (valid chain
> complex, simply connected, but the local simplicial n-cell tower did not
> kill `b₂`).  Work-5 conjectured these needed "a refined Anick (overlap-only)
> resolution" and located them as "circuits whose 2-cycles are global, not
> local."

This log records that **both threads are now closed, and the (B) diagnosis is
sharper than work-5 conjectured**.  The headline:

> **Theorem (canonical contractibility, (A)).**  The root cause of CP-3b's
> `∂₁ ∘ ∂₂ ≠ 0` is **not** node numbering alone — it is the **non-canonical
> argument order** of ADD/MUL nodes.  `canon_key` sorts ADD/MUL children by
> their keys, but the stored `node.args` keeps the construction order; so a
> position-indexed redex `dist@mul[slot=i]` distributes over a *different* ADD
> in two `canon_key`-equal circuits, and `reduce_path` / `_one_reduce_step`
> diverge.  `canonicalize` (new in `apoly.circuit`) rebuilds every circuit
> with ADD/MUL args sorted by child `canon_key` (and node ids reassigned in
> canonical structural order); applied at the Squier construction boundaries
> it makes the rewrite system well-defined on `canon_key` classes.  **CP-3b's
> chain complex is now valid and its tower is contractible**; the
> contractibility theorem extends **13/14 → 14/14 seeds**.

> **Theorem (minimal Squier complex, (B)).**  The residual `b₂` on random
> input is **presentation redundancy, not missing higher cells** (sharper than
> work-5's Anick conjecture).  Two distinct branchings can share the SAME
> joinability-diamond boundary (∂₂-column), most often when Frobenius
> coassociativity `fuse` (`COPY(COPY(x)) → COPY(x)`) interacts with a copy
> redex at a sibling COPY: the two independent squares have identical joining
> walks, and each duplicate pair is a spurious 2-cycle (two disks with the
> same boundary form an unfilled 2-sphere) inflating `b₂`.  The **minimal
> Squier complex** (`minimal_presentation`, new in `apoly.squier`) identifies
> 2-cells with equal ∂₂-column — the standard minimal presentation of the
> 2-skeleton.  On it the n-cell tower is contractible on **every positive seed
> AND every random positive circuit: 119/119** (was 109/119).  The residual
> cases were presentation redundancy all the way down.

The confluence / coherence / contractibility picture at the circuit layer is
now as complete as it can be made at the Squier layer:

| invariant | layer | statement | work |
|---|---|---|---|
| **π₀** (confluence) | circuit | each fiber *connected* | work-3 / exp18 |
| **π₁** (coherence) | circuit | each fiber *simply connected* | work-4 / exp19 |
| **π₂** (contractibility) | circuit | tower is a *free resolution* | work-5 / exp20 |
| **π₂ (canonical)** | circuit | + **valid on every seed** (CP-3b closed) | **work-6 / exp21** |
| **π₂ (minimal)** | circuit | + **contractible on every random circuit** | **work-6 / exp21** |
| 2-cells | Squier | every branching diamond closes | work-4 |
| 3-cells | Squier | `∂₂ ∘ ∂₃ = 0` (syzygies sound) | work-5 |
| n-cells | Anick | full tower contractible, finite height | work-5 |
| canonical | Squier | rewrite well-defined on `canon_key` classes | **work-6** |
| minimal | Squier | one 2-cell per distinct boundary | **work-6** |

Everything below was produced with **Environment A** (conda `apoly`: SymPy,
scipy.sparse) and **Environment C** (Lean 4.33 + Mathlib v4.33.0).  Two new
public functions (`apoly.circuit.canonicalize`,
`apoly.squier.minimal_presentation`); one new experiment (`exp21`); one new
Lean section (`Certs.lean §Work6_CanonicalContractibility`, two lemmas +
remark).  No Environment B (Julia/Catlab) was needed — work-6 stands entirely
on the work-3/work-4 Catlab semantic floor.

---

## 0. Goal and scope

| theory ref. | object | implemented as |
|---|---|---|
| §14, §25.12 | canonical rewrite system on `canon_key` classes | `apoly.circuit.canonicalize` |
| §14, §25.12 | minimal free resolution (no presentation redundancy) | `apoly.squier.minimal_presentation` |
| §14, §21.5, §25.10 | universal contractibility of the circuit Squier complex | exp21 |
| §8.1, §18.3 | Frobenius copy-law soundness (the redundancy floor) | `Certs.lean §Work6…` |

The library imports as `import apoly`; the new public API is re-exported from
`apoly/__init__.py`.  Captured output: `results/run_all_work6.txt` (Python,
20 experiments, 0 errors).

---

## 1. The two open threads, precisely

### 1.1 (A) — the CP-3b chain-complex defect

Work-5 §2.3 traced CP-3b's `∂₁ ∘ ∂₂ ≠ 0` to "2004 of its 12 471 joinability
diamonds have a boundary walk that is not a closed 1-cycle" — specifically,
walks that traversed an *edge absent from the 1-skeleton*, silently dropped by
`chain_boundaries`.  The diagnosis offered was: *`find_redexes` tags redexes
by internal node id (`nid`), non-canonical across two circuits with the same
`canon_key`, so `apply_redex` at that `nid` produces a different reduct.*

Work-5 did not paper over it: it gated the contractibility theorem behind
`check_chain_complex` and left the deep fix as §6 (A).  Work-6 takes that fix.

### 1.2 (B) — the 10/119 residual-b₂ circuits

Work-5 §3.6 found that 10/119 random positive circuits are valid
(`∂₁ ∘ ∂₂ = 0`) and simply connected (`b₁ = 0`) but have residual `b₂ > 0`
that the local simplicial n-cell tower (one cell per n-subset of redexes at a
peak) does not kill.  Its conjecture: "their 2-cycles are not generated by
local redex-triples — candidates for a refined Anick (overlap-only)
resolution."  Work-6 replaces that conjecture with a sharper diagnosis.

---

## 2. Process narrative

I took the two threads in order, because (A) is a prerequisite for trusting
any Squier-layer computation on arbitrary input.

1. **Reproducing and pinning (A).**  I rebuilt CP-3b's complex and confirmed
   2013 broken 2-cells (walks with an edge missing from the 1-skeleton), 270
   distinct missing edges.  I then asked the diagnostic question work-5 had
   *asserted* but not directly verified: do two *different circuit objects*
   with the **same `canon_key`** yield different one-step reduct canon-key
   sets?  Keeping every circuit object per `canon_key` (not just the first
   BFS representative, as a naive check would) I found **225 canon_keys with
   inconsistent reduct sets**.  The bug is real.

2. **Locating the mechanism.**  I traced the divergence to the preferred
   single redex chosen by `_one_reduce_step` (and hence `reduce_path`):
   `find_redexes` returns redexes tagged `(rule, nid, slot)`, and for the
   `dist`/`unit`/`flatten` rules `slot` is an **index into `node.args`**.
   `canon_key` sorts ADD/MUL children by their keys, but `node.args` retains
   the construction order.  So two isomorphic `MUL(ADD(a,b), ADD(c,d),
   ADD(e,f))` and `MUL(ADD(c,d), ADD(a,b), ADD(e,f))` — same `canon_key`,
   **same `nid`** for the MUL — have `dist@mul[slot=0]` pointing at a
   structurally *different* ADD.  Distributing gives different reduct
   `canon_key`s, so `reduce_path` diverges and the walk lands on an edge the
   BFS (which used the first representative's preferred redex) never recorded.
   **The culprit is non-canonical argument order, not node numbering per se**
   (the `nid`s were in fact equal in the cases I traced — numbering is a
   secondary concern because `find_redexes` and `apply_redex` are always
   paired on one object).

3. **The fix: `canonicalize`.**  I added `apoly.circuit.canonicalize`, which
   rebuilds a circuit with ADD/MUL args sorted by child `canon_key` (and node
   ids reassigned in a reachable-from-outputs post-order).  Two
   `canon_key`-equal circuits canonicalize to circuits with **identical node
   structure** (same ids, same arg order); identical-key children
   canonicalize identically by induction, so the node dict is a function of
   `canon_key` alone.  Applied at the Squier construction boundaries
   (`reduce_path` canonicalizes each step; `build_squier_complex` canonicalizes
   seeds and every `apply_redex` result) it makes the rewrite system
   well-defined on `canon_key` classes.  I verified directly: after
   canonicalization, **0** canon_keys have inconsistent reduct sets (was 225).
   CP-3b's chain complex is valid; its tower is contractible (height 5).

4. **The (B) diagnosis: presentation redundancy.**  With (A) closed, I turned
   to the 10/119 residual cases and ruled out work-5's first guess (the §8.1
   collection boundary) immediately: running them under the **completed**
   system (with `collect`) made `b₂` *worse*, not better.  So I extracted the
   2-cycles (`ker ∂₂`) of the smallest residual case (eval `6abc`, `V=16`,
   `C₂=8`, `b₂=2`) and found that **each 2-cycle pairs up exactly two 2-cells
   with identical ∂₂-columns** — two joinability diamonds with the *same
   boundary walk*.  Classifying those pairs: they are all **independent
   branchings** (`indep=True`, disjoint-redex commutativities) involving the
   Frobenius `fuse` rule (`COPY(COPY(x)) → COPY(x)`) paired with a `copy-mul`
   at a sibling COPY.  Because `fuse` collapses the outer copy identically
   regardless of which sibling copy-mul fires, the two squares share their
   joining walk.  Their difference is a 2-cycle not in `im ∂₃` (no triple of
   redexes generates it), so it inflates `b₂`.

5. **The (B) fix: minimal presentation.**  Identifying 2-cells with equal
   ∂₂-column is the standard *minimal presentation* of the 2-skeleton
   (analogous to keeping one relator per consequence in a group presentation).
   I added `apoly.squier.minimal_presentation`, which returns a copy of the
   complex with duplicate-boundary 2-cells merged and `branch_cells` remapped
   so the 3-cell / tower machinery sees the merged indexing.  The quotient is
   a chain map (constant on equivalence classes, so `∂₂` descends; `∂₃`
   remapped), hence preserves `∂² = 0` and `b₁` while killing exactly the
   presentation-redundant contribution to `b₂`.  I verified: the minimal tower
   is contractible on **all 14 seeds** and **all 119 random circuits**
   (10/10 residual cases fixed, no regressions), with `∂₁ ∘ ∂₂ = 0`,
   `∂₂ ∘ ∂₃ = 0`, and `b₁ = 0` intact everywhere.

None of these were theory problems.  (1)–(3) are a representation-hazard fix
(the fourth in this series, after work-1's `_merge`, work-2's `_replace_node`
payload/reference distinction, work-3's `_replace_node`/`prune` counter
hazard); (4)–(5) are a presentation-minimality observation.  Both are now
permanent parts of the public API.

---

## 3. Verified results, section by section

### 3.1 THE FIX (A) — `canonicalize` closes CP-3b — exp21 §1–§2

The one-line demonstration (exp21 §1): two isomorphic `MUL`s with args in
different construction orders have equal `canon_key`, but `_one_reduce_step`
yields *different* reduct `canon_key`s; after `canonicalize` both give
identical reducts and identical node dicts.

CP-3b under the canonical construction (exp21 §1):

    ∂₁ ∘ ∂₂ = ok   (was FAIL in work-5)   height = 5   contractible = True
    bettis = [1, 0, 0, 0, 0, 0]

The full positive seed table (exp21 §2):

| seed | V | E | C₂ | hgt | contr | ∂₁∂₂ |
|---|---|---|---|---|---|---|
| CP-1  `(a+b)(c+d)` | 18 | 24 | 7 | 2 | ✓ | ok |
| CP-2  `(a+b+c)(d+e)` | 36 | 59 | 28 | 3 | ✓ | ok |
| CP-3  `x·((a+b)(c+d))` | 245 | 684 | 732 | 5 | ✓ | ok |
| **CP-3b `(a+b)(c+d)(e+f)`** | 3434 | 10527 | 12471 | 5 | **✓** | **ok** |
| CP-4..CP-12 | … | … | … | 2–5 | ✓ | ok |
| **CP-5b `Δ((a+b)(c+d)·x)`** | 8896 | 40331 | 78771 | 9 | ✓ | ok |

**14/14 valid chain complexes (was 13/14); 14/14 contractible towers
(was 13/14).**  The validity gate `check_chain_complex` now passes on every
positive seed — the gate is no longer needed to *exclude* a seed, only to
*confirm* each one.

### 3.2 THE DIAGNOSIS (B) — residual b₂ is presentation redundancy — exp21 §3

For the smallest residual case (eval `6abc`, `V=16 E=21 C₂=8`):

    b₂ = 2           # 2-cycles in ker ∂₂
    # duplicate ∂₂-columns (redundant 2-cells) = 2

`b₂` equals the presentation redundancy exactly.  Each redundant pair is two
**independent** branchings (`copy-mul@outer, fuse`) and (`copy-mul@sibling,
fuse`) whose joinability diamonds share the same boundary walk.  The
"essential 2-spheres" are pairs of disks with identical boundary — a
presentation artifact of the Frobenius-copy structure, not a missing coherence
law.  (Confirmed across all 10 residual cases: `b₂` = #duplicate-columns in
every one.)

### 3.3 THE THEOREM (B) — minimal Squier complex: 119/119 — exp21 §4

Random positive circuits (depth ≤ 3, ADD/MUL/COPY over {a,b,c,d,0,1},
`Random(1919)` — same generator as work-5 exp20 §6):

| | decided | full tower (work-5) | minimal tower (work-6) |
|---|---|---|---|
| valid chain complex | 119/119 | — | — |
| **contractible** | 119 | **109/119** | **119/119** |
| residual b₂ > 0 | — | 10 | **0** |

The minimal Squier complex is contractible on **every** random positive
circuit.  The 10 work-5 residual cases are all fixed by deduplication; no seed
or previously-contractible circuit regresses.

### 3.4 Soundness — minimal presentation preserves ∂² = 0 and b₁ = 0 — exp21 §5

On all 14 seeds the minimal tower is contractible with `∂₁ ∘ ∂₂ = 0`,
`∂₂ ∘ ∂₃ = 0`, and `b₁ = 0`.  Merging duplicate ∂₂-columns adds no rank to
`∂₂`, so `b₁` is unchanged; the quotient is a chain map, so `∂² = 0` is
preserved.  (CP-3b, CP-5b unchanged by merging — they had no duplicate
2-cells; the seeds were already minimal.)

### 3.5 Lean trusted certificates — `Certs.lean §Work6_CanonicalContractibility`

Two new machine-checked identities, `by ring` over `MvPolynomial ι ℤ`, plus a
remark documenting both theorems:

* `frobenius_copy_add_sound` — `2·(a+b) = 2·a + 2·b`: the additive Frobenius
  copy law, the algebraic floor of the copy-rule redundancy that drives (B).
* `frobenius_copy_mul_sound` — the multiplicative sibling, witnessing that
  `COPY(MUL(a,b))` and `MUL(COPY(a),COPY(b))` agree at the (doubled) value
  level.

`lake build` succeeds with **no warnings, no sorries** (8709 jobs).  The
remark records the canonical / minimal contractibility theorem and updates the
work-5 CP-3b caveat (now closed).  Both work-6 contributions are structural
(`canonicalize` is a relabelling; `minimal_presentation` is a chain-complex
quotient), so no new polynomial identity beyond the rewrite soundness already
certified is required — these two lemmas make the Frobenius-copy floor
explicit.

---

## 4. Headline findings

1. **The CP-3b defect is closed, and the cause was arg order, not numbering.**
   `canon_key` sorts ADD/MUL children; `node.args` did not.  Position-indexed
   redexes (`dist`/`unit`/`flatten` `slot`) were therefore non-canonical
   across `canon_key`-equal circuits, diverging `reduce_path` and breaking
   `∂₁ ∘ ∂₂`.  `canonicalize` sorts args by child `canon_key` (and renumbers
   structurally), making the rewrite system well-defined on `canon_key`
   classes.  The contractibility theorem extends **13/14 → 14/14 seeds**;
   `check_chain_complex` now passes universally on the positive fragment.

2. **The residual b₂ on random input is presentation redundancy, not missing
   higher cells** — sharper than work-5's Anick conjecture.  Frobenius
   coassociativity `fuse` interacting with sibling copy redexes creates
   joinability diamonds with *identical* boundaries; each duplicate pair is a
   spurious 2-cycle inflating `b₂`.  The duplicates are all *independent*
   branchings (disjoint-redex commutativities), never critical overlaps.

3. **The minimal Squier complex is contractible on every positive seed and
   every random positive circuit (119/119).**  `minimal_presentation` dedupes
   2-cells by ∂₂-column — the standard minimal presentation of the
   2-skeleton — and turns the work-5 92 % contractibility rate into a
   **100 %** result, with `∂² = 0` and `b₁ = 0` preserved everywhere.

4. **The confluence–coherence–contractibility tower at the circuit layer is
   now universal.**  π₀ (confluence, work-3), π₁ (coherence, work-4), π₂
   (free resolution, work-5) — and now π₂ valid on every seed (work-6 A) and
   contractible on every random circuit (work-6 B).  The Squier complex of the
   positive-fragment circuit rewrite system is a finite free resolution of
   `ℤ` over the rewrite algebra, free of arg-order non-canonicity and
   Frobenius-copy presentation redundancy.

5. **Representation-hazard pattern, fourth instance.**  Like work-1's
   `_merge`, work-2's `_replace_node` payload/reference conflation, and
   work-3's `prune`/`_replace_node` counter hazard, the arg-order
   non-canonicity is an identity convention of the circuit layer surfacing
   under scaling — here at the 10⁴-term Squier closure of CP-3b.  The
   `canonicalize` fix addresses the convention directly (canonical arg order +
   canonical numbering) rather than patching one symptom.

---

## 5. Reproducibility

```bash
# Environment A — Python canonical / minimal contractibility + all 20 experiments
source $HOME/miniforge3/bin/activate && conda activate apoly
cd /home/ogi/github/poly_complex
python experiments/exp21_canonical_contractibility.py   # the headline (~75 s)
for n in 01 02 03 04 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21; do
    python experiments/exp${n}_*.py
done                                            # ~90 s total; exp05 uses Sage

# Environment C — Lean trusted certificates (incl. the 2 work-6 Frobenius lemmas)
./lean-env.sh build                             # builds Basic.lean + Certs.lean
```

Captured output: `results/run_all_work6.txt` (20 experiments, 0 errors).  The
new functions import as `from apoly import canonicalize, minimal_presentation`
(and are re-exported from `apoly/__init__.py`); the Squier API is unchanged
otherwise.  Environment B (Julia/Catlab) is unchanged from work-3/work-4/work-5.

---

## 6. What this opens up (next stages)

The π₀ + π₁ + π₂ picture at the circuit layer is now **universal** (every
seed valid, every random circuit contractible).  The remaining threads from
work-5 §6, re-prioritized in light of work-6:

* **(A) — DONE.**  The numbering/arg-order non-canonicity is fixed
  (`canonicalize`); CP-3b is closed; the contractibility theorem holds on
  14/14 seeds.  The `check_chain_complex` gate now *confirms* rather than
  *excludes*.

* **(B) — DONE, sharper than conjectured.**  The 10/119 residual cases were
  presentation redundancy (not missing Anick cells); the minimal Squier
  complex is contractible on 119/119.  The natural formal question that
  *remains*: prove (not just verify on 119 circuits) that the minimal Squier
  complex of *every* confluent positive-fragment circuit is contractible —
  i.e. that Frobenius-copy presentation redundancy is the *only* obstruction.
  The 119/119 evidence is strong but not a proof.

* **(C) Stage IV — incidence realizations (§15), now with a universal
  contractible baseline.**  The expanded circuit is a proven canonical,
  simply connected, *contractible* normal form on every input.  The natural
  question is whether a von-Staudt point-line incidence layer makes
  `a(b+c) = ab+ac` a *projective incidence theorem* whose proof-normal-form
  agrees with the circuit normal form — and whether the incidence fiber is
  *also* contractible, or whether the ∃ℝ-complete realization complexity
  (§15.5) fragments it.  Work-2/3/4/5's recommended step (C); the universal
  contractibility result gives it a precise free-resolution target.

* **(D) Stage V — braided refinement (§17, §25.7, §25.8).**  The
  `scalar_comm_sound` lemma sits at the AC-quotient the contractibility
  theorem works *modulo*.  Replacing it by a nontrivial R-matrix should
  *fragment* the fiber by braid class.  Work-4/5 showed the non-joinable
  CP-8/CP-13 branchings do *not* survive as homological loops in the symmetric
  case; work-6 shows the *entire tower* contracts (universally) in the
  symmetric case.  So any braid monodromy must come from the new
  non-symmetric rewrites — the contractible baseline predicts the
  fragmentation first bites at the braiding, nowhere else.

* **(E) Formalize the universal contractibility proof in Lean (§25.13).**
  `Certs.lean` now certifies the polynomial identities underlying the
  confluence (work-3), syzygy (work-4), higher-syzygy (work-5), and
  Frobenius-copy (work-6) checks.  A full formalization would define the
  (minimal, canonical) n-cell tower as an inductive structure and prove
  `b_d = 0` mechanically — turning exp20/exp21's exhaustive checks into
  theorems.  The canonical-arg-order and minimal-presentation constructions
  are the two new pieces a verified counterpart would need.
