# Work log — the explicit-Δ braided Frobenius algebra: making the eq. 30
# crossing observable (theory-1.md §18.3, §18.4 eq. 30, §18.6; the direct
# sequel to work-27, executing its §9 named "single highest-leverage next
# move")

This log executes the single highest-leverage next move named by both
`work-26` §9 and `work-27` §9 — the **explicit-`Δ` braided Frobenius
algebra** — and is the direct, characterized sequel to work-27's
braided-distributivity-coherence deliverable.  Where work-27 showed
distributivity is braid-SOUND *at the value level* and located the eq. 30
`c_{A,A}` crossing `σ₁ ∈ B₄` but found it HIDDEN (its value model
decategorifies the formal sum before the crossing can be read), this log
takes the step work-27 named but could not take: build the genuine
explicit-`Δ` structure in which that crossing is an *observable,
falsifiable object* rather than a silent decategorification.

> **Theorem (machine-checked in Python, 19/19).**  Building the explicit
> comonoid `Δ` (and counit `ε`, monoid `m_×`) as genuine braided-Frobenius
> generators — with the Artin word **re-indexed** as the arity-changing
> generators act — makes the eq. 30 crossing *observable*.  The braided
> comonoid laws (coassociativity, counit) hold with the genuine machinery;
> cocommutativity **fails** (`c∘Δ = σ₀ ≠ Δ = ε`).  The eq. 30 RHS, read
> through the copy-resolved model, tracks the crossing from its
> **introduction** `σ₁ ∈ B₄` (the 2nd copy of `a` braided past `b` —
> work-27's `σ₁`) through its **descent** `σ₁ ↦ σ₀ ∈ B₂` on `(ab, ac)` as
> the two `m_×` merges re-index the Artin word.  The LHS carries `ε`; the
> RHS carries `σ₀` — so distributivity is a **crossing-introducing** rewrite
> at the morphism level, silent only at the value level.  **Two crossings
> are distinguished** with **independent killing mechanisms**: the
> cocommutativity `σ₀` (self-crossing of the copies, killed by the
> hypergraph axiom `c∘Δ = Δ`) and the distributivity `σ₀` (inter-summand,
> descended from `σ₁`, killed *at the value level* by the commutativity of
> addition `m_+`) (Part C).  The Frobenius / special laws carry **trivial
> braid** (`ε` both sides); all braid obstructions of the braided-Frobenius
> theory live in cocommutativity and distributivity — nowhere else (Part D).

> **Honest scope.**  This is the **third deliverable** of the braiding path
> (the characterized sequel to work-26's exploration-stage first cut and
> work-27's distributivity coherence).  It makes the eq. 30 crossing
> observable and distinguishes the two crossings and their killing
> mechanisms, but it does **not** build the braided-Frobenius Squier complex
> (the `b₁` measurement at this richer layer — a work-13-scale lift), nor
> impose the full hypergraph calculus as a rewrite system, nor the
> ribbon/twist (§18.6).  Each is named below as the characterized follow-up.

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy + **Sage**, whose `BraidGroup(n).left_normal_form()` is the faithful
Garside canonical key).  **One new module** (`apoly/bfrob.py`, ~600 lines:
the braided-Frobenius monomial domain, the arity-changing generator
re-indexing machinery, the comonoid laws, the eq. 30 crossing demonstrators
and the two-crossing distinction) and **one new experiment**
(`experiments/exp43_braided_frobenius.py`, 19/19 checks).  **No Environment B
(Julia), no Environment C (Lean), and no change to the prior `apoly/`
modules** — `apoly/circuit.py`, `critical.py`, `squier.py`, `braided.py`,
`braid.py`, `bdist.py` are line-for-line unchanged; the 42 prior experiments
reproduce **byte-for-byte** (exp41 32/32, exp42 22/22, exp27 23/23,
exp13/18/19/40 all exit 0); exp43 is the new cross-check.  The new API is
registered in `apoly/__init__.py` as the "Stage V (explicit-Δ braided
Frobenius algebra)" block.

---

## 0. Goal and scope

| ref. | object | status |
|---|---|---|
| work-27 §9 (i) | **the explicit-Δ braided Frobenius algebra** (the named sequel) | this log |
| work-27 Part D | **make the eq. 30 `c_{A,A}` crossing observable** | Part B (done) |
| work-27 Part D.2 | **the cocommutativity obstruction, refined** | Part A / C (done) |
| theory §18.3 | **repeated variables require copying** (`Δ`, `ε` explicit) | Part A (done) |
| theory §18.4 eq. 30 | **where `c_{A,A}` is threaded through `Δ`** | Part B (done) |

---

## 1. The opportunity

`work-27` closed the braided-distributivity-coherence deliverable with a
phase gate whose single named highest-leverage move was unambiguous:

> *"The single highest-leverage next move is **(i) the explicit-Δ braided
> Frobenius algebra**: it is where the eq. 30 crossing located in Part D
> becomes an observable, falsifiable object rather than a silent
> decategorification, and it is the direct sequel to both this log (the
> crossing is characterized but hidden) and work-26's named Frobenius
> scope."*

Two threads from work-27 converge on this step:

1. **The characterized-but-hidden crossing (work-27 Part D).**  work-27
   exhibited `σ₁ ∈ B₄` on the pre-`m_+` tensor `(a, b, a, c)` and showed `Δ`
   is not cocommutative (`c∘Δ = σ₀ ≠ Δ = ε`).  But both facts were
   *standalone demonstrators*: `eq30_crossing_word()` returns the crossing
   as a hand-built tuple, never wired into an evaluator, because work-27's
   value model (`eval_braid`) decategorifies the formal sum `m_+` *before*
   the crossing can be read — each summand of `ab + ac` is an independent
   braided monomial carrying braid `ε`, so the inter-summand `σ₁` is
   discarded.  The crossing is *named* but not *observable*.

2. **The implicit-copy assumption (theory §18.3).**  The theory's central
   structural warning — *"variable reuse implicitly assumes a chosen copying
   operation"* — is exactly what work-26's `COPY` node sidesteps: there
   `COPY` is the **identity-on-values decategorification** (the two
   occurrences of a copied variable are independent strands).  Making the
   copy *genuine* (the two occurrences *linked* by `Δ`, so a braiding
   between them is recorded) is the explicit-`Δ` step.

This log closes both: it builds the genuine `Δ` (and `ε`, `m_×`) as
braided-Frobenius generators, supplies the **copy-resolved** value model in
which the crossing survives the formal sum, and reads the eq. 30 crossing
*observably* — tracking it from its introduction (`σ₁ ∈ B₄`) through its
**descent** (`σ₁ ↦ σ₀ ∈ B₂`) to its inter-summand form.  In passing it
sharpens work-27's discussion: the `σ₀` of Part D.2 (cocommutativity) and
the `σ₁` of Part D.1 (eq. 30) are **two genuinely different crossings**,
killed by **two genuinely different coherences**.

---

## 2. The braided-Frobenius model

### 2.1 The setting

work-26's value domain is the **braided polynomial**: a formal `ℤ`-linear
combination of braided monomials `(word, braid)`, with `MUL` = ordered
tensor product (block-sum braids) and `ADD` = formal sum.  This is the
**braided-rig** layer — sharp for the braid group, but it decategorifies
`COPY` to the identity-on-values and discards inter-summand braids.  This
log works one layer *richer*: a **braided-Frobenius monomial**

```
(word, braid, siblings)
```

where `word` is the ordered strand labels, `braid` is the Artin word on
`len(word)` strands, and `siblings` is a **partition** of the positions into
`Δ`-families (positions descending from a common copy).  The generators
`Δ : A → A ⊗ A`, `ε : A → 1`, `c_{A,A}` (the Artin generator `σ`), and
`m_× : A ⊗ A → A` act on a BF-monomial, **re-indexing the Artin word** as
the strand count changes.  Canonical equality is the Garside left-normal-form
key (`bf_key`).

### 2.2 The load-bearing new machinery: braid re-indexing under arity change

`Δ`, `ε`, `m_×` change the strand count, so the Artin indices must be
re-based.  This is the technical content unavailable to work-26/27 (whose
`MUL` keeps the strand count fixed).  The three rules (`apoly/bfrob.py`,
`_reindex_insert` / `_reindex_delete` / `_reindex_merge`), each
cross-checked against the Garside normal form:

```
INSERT a strand at pos (Δ): strands ≥ pos shift right by 1.
    gen (i,s):  i < pos -> (i,s);   i ≥ pos -> (i+1,s)
    (Δ introduces no crossing of its own, so no generator is ever "split".)

DELETE strand pos (ε): strands > pos shift left by 1.
    gen (i,s):  i ∈ {pos-1,pos} -> REMOVED  (absorbed by the counit);
                i > pos          -> (i-1,s);   i < pos -> (i,s)

MERGE (pos,pos+1) into one at pos (m_×): strands > pos+1 shift left by 1.
    gen (i,s):  i = pos -> REMOVED  (absorbed by the merge);
                i > pos -> (i-1,s);   i < pos -> (i,s)
```

The merge rule's **boundary case** is the key fact this log establishes: a
generator crossing the *boundary* between the two merge groups — `σ_{pos+1}`,
crossing `(pos+1, pos+2)` — maps to `(pos, s)` on the merged system.  This is
exactly how the eq. 30 `σ₁ ∈ B₄` (crossing positions 1, 2 of `(a, b, a, c)`)
**descends** to `σ₀ ∈ B₂` on `(ab, ac)` after `m_× ⊗ m_×`: the crossing
sits on the boundary of the two merges, survives them, and lands as the
inter-summand braid.  (Validated: R-II `σ σ⁻¹ = id` and the Yang–Baxter
relation `σ₀σ₁σ₀ = σ₁σ₀σ₁` both still hold in the BF model — the
re-indexing does not corrupt the pure-crossing calculus.)

### 2.3 The sibling partition (the one subtlety)

The `siblings` field is maintained as a **transitively-closed partition**
(`_partition_canon`), not the per-`Δ` copy-tree.  This is what makes the
representation invariant under the comonoid's **coassociativity**: the two
bracketings `(Δ⊗id)∘Δ` and `(id⊗Δ)∘Δ` produce *different* copy-trees
(left-nested vs right-nested) but the *same* partition `{0,1,2}` (all three
strands descend from one `a`).  Coassociativity holds at the braid level
*because* the partition forgets the nesting tree and remembers only the
family.

---

## 3. The two crossings (the central refinement of work-27)

work-27 Part D exhibited `σ₁` (Part D.1) and `σ₀` (Part D.2) in separate
sub-parts and left their *relationship* implicit.  This log makes the
distinction sharp and constructive.  There are **two genuinely different
crossings**, killed by **two genuinely different coherences**:

### (i) The cocommutativity crossing `σ₀` — the self-crossing of the copies

```
c_{A,A} ∘ Δ  :  a  ->  (a, a)  with braid σ₀        Garside ('s',)
       Δ      :  a  ->  (a, a)  with braid ε         Garside ('1',)
```

`Δ` is **not cocommutative** in the free braided monoidal category with a
comonoid.  The `σ₀` here is the braiding of the **two outputs of `Δ` with
each other** — the two copies of `a`.  It is killed by the **hypergraph
axiom** `c ∘ Δ = Δ` (special commutative Frobenius), which *identifies*
`c∘Δ` with `Δ` and so reduces the `σ₀` to `ε`.  (Part A; `cocommutative()`
is `False`.)

### (ii) The distributivity crossing `σ₁ ↦ σ₀` — the copy braided past the *other* factor

The eq. 30 RHS on `a ⊗ b ⊗ c`, read stage by stage:

```
(Δ ⊗ id ⊗ id)      a⊗b⊗c  ->  a⊗a⊗b⊗c       (4 strands, braid ε, sibs {0,1})
(id ⊗ c_{A,A} ⊗ id)        ->  a⊗b⊗a⊗c       braid σ₁ ∈ B₄   Garside ('1','s1')
                                                  sibs {0,2}   (the two a's)
(m_× ⊗ m_×)                ->  ab⊗ac         braid σ₀ ∈ B₂   Garside ('s',)   ← DESCENT
(m_+)                      ->  ab + ac       (formal sum: σ₀ DISCARDED)
```

The `σ₁` (work-27's crossing) is the **2nd copy of `a` braided past `b`**.
It **descends** through `m_× ⊗ m_×` to `σ₀` on `(ab, ac)` — the
**inter-summand** crossing — and is then discarded by the formal sum `m_+`.
This `σ₀` is killed *at the value level* by the **commutativity of
addition**: `m_+` makes summands order-independent, so inter-summand braids
are irrelevant — which is exactly work-27 Part A's value-level
braid-soundness, now read as the *decategorification* that hides the
crossing.  (Part B / C; `eq30_descent()` returns `(('1','s1'), ('s',))`,
both nontrivial.)

### They are independent

The two `σ₀` crossings are **distinct obstructions with distinct killers**:
cocommutativity acts on the two *copies of one variable* (positions `0,1` of
`(a,a)`); distributivity acts on the two *summands* (positions `0,1` of
`(ab,ac)`), and arises from the copy braided past a *different* variable
(`b`).  The hypergraph axiom `c∘Δ = Δ` constrains only the copy-copy
braiding and leaves the copy-other braiding intact; the commutativity of
`m_+` constrains only the inter-summand braiding and leaves the copy-copy
braiding intact.  Neither coherence kills the other's crossing.  This is the
precise content of "the arithmetic × braiding interaction is coupled at
distributivity": the coupling is the distributivity crossing, and it is a
*separate* phenomenon from the (also genuine) cocommutativity obstruction.

---

## 4. Process narrative

1. **The question first.**  The cleanest falsifiable question — *is the eq.
   30 crossing observable once `Δ` is genuine?* — required a model richer
   than work-26's braided polynomials, one that does not decategorify the
   formal sum.  The minimal such model is a *single braided-Frobenius
   monomial* with the tensor structure kept through the `m_×` merges (Part
   B).  Building it surfaced the load-bearing technical problem.

2. **The re-indexing.**  work-26's `MUL` keeps the strand count fixed, so
   its braids never need re-basing.  The genuine `Δ`/`ε`/`m_×` change the
   strand count, and the Artin word must follow.  Deriving the three
   re-index rules (§2.2) — especially the *boundary case* of the merge,
   where a crossing on the merge boundary descends rather than being
   absorbed — was the step that made the eq. 30 descent `σ₁ ↦ σ₀`
   computable.  Cross-checking that R-II and Yang–Baxter still hold in the
   enriched model (Part A) confirmed the re-indexing does not corrupt the
   braid relations.

3. **The sibling partition.**  The first implementation recorded
   `Δ`-siblings as the per-`Δ` copy-tree, and *coassociativity failed* —
   `(Δ⊗id)∘Δ` and `(id⊗Δ)∘Δ` produced different sibling graphs (left- vs
   right-nested).  The fix was to maintain `siblings` as a
   transitively-closed **partition** (§2.3): coassociativity identifies the
   bracketings, and the partition forgets exactly the bracketing.  This is
   the one place the representation had to be chosen carefully to respect
   the comonoid law.

4. **Distinguishing the two crossings.**  work-27 discussed `σ₁` (Part
   D.1) and `σ₀` (Part D.2) separately; reading them together in one model
   made it clear they are *different* crossings with *different* killing
   mechanisms (§3).  The check that the hypergraph quotient kills
   cocommutativity but *not* distributivity (and conversely that the
   commutativity of addition kills distributivity but *not* cocommutativity)
   sharpened work-27's slightly-loose "a hypergraph category would kill the
   crossing" into the precise two-crossing picture.

5. **The Frobenius law's trivial braid.**  Building the Frobenius law
   `Δ∘m_× = (m_×⊗id)(id⊗Δ)` and checking both sides, it was immediate that
   *neither* carries a crossing — `Δ` and `m_×` are "vertical" and the
   braiding `c` does not appear.  So the Frobenius / special laws are purely
   algebraic compatibilities, and *all* the braid obstructions of the
   braided-Frobenius theory concentrate in cocommutativity and
   distributivity.  This isolates exactly where the crossings are (Part D).

### Why no `b₁` headline this log

work-26's headline was a `b₁` measurement (the braided Squier complex);
work-27's was a soundness theorem + localization resolution.  This log's
natural `b₁` analogue — the braided-*Frobenius* Squier complex — lives at
the *morphism-syntax* layer (0-cells = braided-Frobenius diagrams, 1-cells =
the Frobenius + braid rewrites, 2-cells = the coherence diamonds).  At the
*copy-resolved value* layer modelled here, distributivity is a
crossing-introducing rewrite (not an identity), so its `b₁` content is
nontrivial in principle — but measuring it requires the full oriented
`Rewrite` machinery of work-13–24 lifted to the braided-Frobenius setting
(work-13-scale), which is the characterized follow-up, not attempted here.
The honest deliverable of this log is the **observability theorem** (the
crossing is now an object) and the **two-crossing distinction**, not a `b₁`
number.

---

## 5. Verified results

### 5.1 exp43 — the five parts (19/19 PASS)

```
Part A — the braided comonoid laws (the genuine Δ machinery)
  [PASS] coassociativity (Δ⊗id)Δ = (id⊗Δ)Δ holds as a braided identity
  [PASS] counit (ε⊗id)Δ = id holds
  [PASS] counit (id⊗ε)Δ = id holds
  [PASS] R-II σ₀σ₀⁻¹ = id still holds in the BF model (re-indexing sound)
  [PASS] Yang–Baxter σ₀σ₁σ₀ = σ₁σ₀σ₁ still holds in the BF model

Part B — the eq. 30 crossing, made OBSERVABLE (copy-resolved)
  [PASS] stage-1 crossing is σ₁ ∈ B₄ (work-27's crossing, nontrivial)
  [PASS] the eq. 30 crossing DESCENDS through m_×⊗m_× to σ₀ ∈ B₂ (the NEW fact)
  [PASS] the descent σ₁(B₄) → σ₀(B₂) is faithful (both nontrivial)
  [PASS] the LHS carries NO crossing (ε); distributivity is crossing-introducing
  [PASS] the eq. 30 crossing is OBSERVABLE (RHS σ₀ ≠ ε, LHS = ε)

Part C — the TWO crossings distinguished, with INDEPENDENT killing
  [PASS] (i) Δ is NOT cocommutative in the free model (σ₀ ≠ ε)
  [PASS] (i) the hypergraph axiom c∘Δ = Δ KILLS the cocommutativity crossing
  [PASS] (ii) the commutativity of addition KILLS the eq. 30 crossing at the
         value level (copy-resolved σ₀ ≠ ε, but eval_braid's summands all carry ε)
  [PASS] the two crossings are independent (different objects, different killers)

Part D — the Frobenius law's braid content is TRIVIAL
  [PASS] the Frobenius law's two sides have EQUAL, trivial braid (ε = ε)
  [PASS] the special law m_×∘Δ has trivial braid (ε)

Part E — SYNTHESIS
  [PASS] value level: distributivity is braid-SILENT (eval_braid LHS == RHS)
  [PASS] morphism level: the copy-resolved distributivity RECORDS σ₁ ↦ σ₀
  [PASS] on 200 random single-strand (X,Y,Z): the eq. 30 crossing is ALWAYS
         σ₁(B₄) ↦ σ₀(B₂) (structural, data-independent)
```

### 5.2 The eq. 30 crossing, stage by stage

```
input a⊗b⊗c                       word (a,b,c)     braid ε         Garside ('1',)
(Δ⊗id⊗id)                         word (a,a,b,c)   braid ε         sibs {0,1}
(id⊗c_{A,A}⊗id)  ← introduction   word (a,b,a,c)   braid σ₁∈B₄     Garside ('1','s1')
(m_×⊗m_×)        ← DESCENT        word (ab,ac)     braid σ₀∈B₂     Garside ('s',)
(m_+)            ← discard        ab + ac          (formal sum; σ₀ gone)

LHS m_×∘(id⊗m_+)                  word (a(b+c),)   braid ε         (no crossing)
```

### 5.3 The two crossings (Part C)

```
(i) cocommutativity   c∘Δ(a) = ((a,a), σ₀)   Garside ('s',)   ≠   Δ(a) = ((a,a), ε)   ('1',)
    killed by the hypergraph axiom c∘Δ = Δ  (identifies σ₀ ↦ ε)

(ii) distributivity   eq.30 RHS tensor (ab,ac) carries σ₀   Garside ('s',)
     killed at the VALUE level by commutativity of m_+  (eval_braid: all summands ε)
```

---

## 6. Headline findings

1. **The eq. 30 crossing is now observable** (Part B).  With the explicit
   `Δ` and the copy-resolved model, the crossing is tracked from its
   introduction `σ₁ ∈ B₄` through its **descent** `σ₁ ↦ σ₀ ∈ B₂` (the
   `m_×` merges re-index the Artin word) to the inter-summand tensor
   `(ab, ac)`.  The LHS carries `ε`; the RHS carries `σ₀`.  work-27's
   characterized-but-hidden crossing is now a falsifiable object.

2. **The braided comonoid laws hold; cocommutativity fails** (Part A).  The
   genuine `Δ` satisfies coassociativity and the counit law (it introduces
   no crossing); `Δ` is **not** cocommutative (`c∘Δ = σ₀ ≠ Δ = ε`).  The
   arity-changing-generator re-indexing is sound (R-II and Yang–Baxter
   survive).

3. **Two crossings, two killers — and they are independent** (Part C).  The
   cocommutativity `σ₀` (self-crossing of the copies) is killed by the
   hypergraph axiom `c∘Δ = Δ`; the distributivity `σ₀` (inter-summand,
   descended from `σ₁`) is killed at the value level by the commutativity of
   addition.  Neither coherence kills the other's crossing — the central
   refinement of work-27's discussion.

4. **The Frobenius law's braid content is trivial** (Part D).  Both sides of
   the Frobenius and special laws carry `ε`; the laws are purely algebraic
   compatibilities.  All braid obstructions of the braided-Frobenius theory
   live in cocommutativity and distributivity — nowhere else.

---

## 7. The synthesis — the arithmetic × braiding coupling, located precisely

| question | answer (this log) |
|---|---|
| Is the eq. 30 crossing observable with explicit `Δ`? | **YES** (Part B: `σ₁ ∈ B₄ ↦ σ₀ ∈ B₂`) |
| Do the comonoid laws hold with genuine `Δ`? | **YES** — coassoc + counit; cocommutativity FAILS (Part A) |
| Is the cocommutativity `σ₀` the same as the eq. 30 `σ₀`? | **NO** — self-crossing vs inter-summand (Part C) |
| What kills the cocommutativity crossing? | the hypergraph axiom `c∘Δ = Δ` (Part C-i) |
| What kills the eq. 30 crossing? | the commutativity of addition, at the value level (Part C-ii) |
| Does the Frobenius law carry braid? | **NO** — trivial `ε`; purely algebraic (Part D) |
| Where do the braided-Frobenius braid obstructions live? | cocommutativity + distributivity, **only** |

The arithmetic × braiding interaction is **coupled precisely at the
distributivity rewrite**: at the value level it is silent (work-27 Part A),
and at the copy-resolved morphism level it is a genuine `σ₁ ↦ σ₀` crossing.
work-27's "the crossing is characterized but hidden" is now "the crossing is
characterized and **observable**" — and the hiding mechanism is exactly
named: the commutativity of addition `m_+`, a *different* coherence from the
hypergraph axiom that hides the cocommutativity crossing.

This refines work-27 §9's expectation ("the eq. 30 crossing becomes an
observable, falsifiable object"): it does, and making it observable
*separates* the two crossings work-27 had bundled — the cocommutativity
obstruction (a property of the copy `Δ` alone) and the distributivity
obstruction (a property of the copy braided past another factor).  The
braided-Frobenius theory has exactly two braid obstructions, each with its
own killing coherence.

---

## 8. Honest scope — what this log is NOT

This is the **third deliverable** of the braiding path.  It makes the eq. 30
crossing observable and distinguishes the two crossings, but the following
are the **characterized remaining scope**:

* **The braided-*Frobenius* Squier complex (the `b₁` measurement).**  At the
  copy-resolved morphism layer distributivity is a crossing-introducing
  rewrite (not an identity), so its `b₁` content is nontrivial in principle.
  Measuring it requires the oriented `Rewrite` machinery of work-13–24
  lifted to the braided-Frobenius setting (0-cells = BF-diagrams, 1-cells =
  Frobenius + braid rewrites, 2-cells = the coherence diamonds) — a
  work-13-scale lift.  The BF-monomial model and re-indexing machinery here
  are the substrate that complex would use.

* **The full hypergraph calculus as a rewrite system.**  This log
  *characterizes* the hypergraph quotient (impose `c∘Δ = Δ`, killing the
  cocommutativity crossing) but does not implement it as an oriented rewrite
  system with a confluence / Squier analysis.  That is where the
  connected-diagram normal form of special commutative Frobenius categories
  would become a computed object.

* **The ribbon / twist structure (§18.6).**  Reidemeister I fails
  (`σ_i² ≠ id`, work-26 Part C.4); a twist `θ_A` is what would make framed
  Reidemeister I hold.  Adding `θ` is the ribbon step, independent of the
  Frobenius structure.

* **Skein resolutions (§17.5) and categorification (§25.9).**  A crossing as
  a formal sum of smoothings; a Khovanov-style `C(K)` with `χ = Φ`.

* **The Lean formalization.**  The comonoid laws and the eq. 30 descent are
  now precise statements with checked computational models; formalizing the
  braid re-indexing (`σ₁ ↦ σ₀` under merge) as a Mathlib theorem about
  braids and Frobenius morphisms is a clean Lean target.

Each is sized to one work log; none is started here.

---

## 9. Reproducibility

```bash
# Environment A — Python + SymPy + Sage (the Garside normal form lives in Sage)
source $HOME/miniforge3/bin/activate && conda activate apoly
python experiments/exp43_braided_frobenius.py          # the experiment (~15 s)
```

Exits 0 with no errors/tracebacks.  All 19 checks pass.  The 42 prior
experiments reproduce byte-for-byte (`apoly/circuit.py`, `critical.py`,
`squier.py`, `braided.py`, `braid.py`, `bdist.py` are git-unchanged; only
`apoly/__init__.py` gains the new "Stage V (explicit-Δ braided Frobenius
algebra)" import block, and `apoly/bfrob.py` is new).  exp41 32/32; exp42
22/22; exp27 23/23; exp13, exp18, exp19, exp40 all exit 0.  **No Environment
B (Julia) and no Environment C (Lean)** — this is a Python-only log,
continuing the braiding path's exploration-stage discipline.

Every headline number reproduces: cocommutativity `c∘Δ` Garside `('s',)` ≠
`Δ` `('1',)`; eq. 30 stage-1 `σ₁ ∈ B₄` Garside `('1','s1')`; descent to
`σ₀ ∈ B₂` Garside `('s',)`; LHS `ε`; the two crossings independent;
Frobenius / special braid `ε`; 200/200 random single-strand `(X,Y,Z)` give
the same `σ₁ ↦ σ₀` descent.

---

## 10. The phase gate — the characterized follow-up

With this log the eq. 30 crossing is **observable** (Part B) and the two
crossings are **distinguished** with their killing mechanisms (Part C).  The
arithmetic × braiding coupling is located *precisely* at the distributivity
rewrite, silent at the value level and a genuine `σ₁ ↦ σ₀` crossing at the
morphism level.

* **What is done.**  The braided-Frobenius monomial domain and the
  arity-changing-generator re-indexing machinery (`apoly/bfrob.py`); the
  braided comonoid laws (coassociativity, counit, non-cocommutativity); the
  eq. 30 crossing made observable, with the `σ₁ ↦ σ₀` descent; the
  two-crossing distinction (cocommutativity vs distributivity) and their
  independent killing mechanisms; the Frobenius / special laws'
  trivial-braid characterization.

* **What is next (one work log each).**  (i) The braided-*Frobenius* Squier
  complex — the `b₁` measurement at the copy-resolved morphism layer
  (work-13-scale); (ii) the full hypergraph calculus as a rewrite system —
  the connected-diagram normal form of special commutative Frobenius as a
  computed object; (iii) the ribbon/twist (§18.6) — make framed Reidemeister
  I hold; (iv) the skein state-sum (§17.5) — Jones/HOMFLY; (v) the
  categorification `C(K)` (§25.9); (vi) the Lean formalization of the
  braid re-indexing and the comonoid laws.

The single highest-leverage next move is **(i) the braided-Frobenius Squier
complex**: it is where the now-observable `σ₁ ↦ σ₀` crossing acquires a
*homological* measurement (`b₁ > 0` at the morphism layer, vs `b₁ = 0` at
the value layer — the precise homological signature of the
decategorification), and it is the direct sequel to both this log (the
crossing is observable but unmeasured) and the work-13–24 Squier-complex arc
(the reusable oriented-`Rewrite` substrate).
