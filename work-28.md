# Work log — the explicit-Δ braided Frobenius algebra: making the eq. 30
# crossing observable (theory-1.md §18.3, §18.4 eq. 30, §18.6; the direct
# sequel to work-27, executing its §9 named "single highest-leverage next
# move")

> **Audit-2 correction (work 39).**  The generatorwise arity maps
> `_reindex_delete` and `_reindex_merge` do not descend to braid equivalence.
> At merge position zero the equal Yang–Baxter words
> `sigma0 sigma1 sigma0` and `sigma1 sigma0 sigma1` map to unequal `sigma0`
> and `sigma0^2` in `B2` (`exp54` §E).  Consequently the claimed descent,
> `BF` canonical keys that rely on it, and downstream classifications are not
> categorical invariants.  The work-45 stage is assigned to replace arity
> reindexing by typed multiplication/counit nodes in a braided PROP.

This log executes the single highest-leverage next move named by both
`work-26` §9 and `work-27` §9 — the **explicit-`Δ` braided Frobenius
algebra** — and is the direct, characterized sequel to work-27's
braided-distributivity-coherence deliverable.  Where work-27 showed
distributivity is braid-SOUND *at the value level* and located the eq. 30
`c_{A,A}` crossing `σ₁ ∈ B₄` but found it HIDDEN (its value model
decategorifies the formal sum before the crossing can be read), this log
takes a historical first attempt at that step: an explicit-`Δ` word
prototype.  The selected output is observable as stored data, but the model
does not define a braided-Frobenius morphism invariant.

> **Corrected result (the 19/19 historical checks remain reproducible).**
> The fixed-arity crossings and their Garside keys are valid.  The selected
> eq. 30 word `σ₁ ∈ B₄` is sent by the prototype to `σ₀ ∈ B₂`, but this
> is only a computation on that Artin-word spelling.  Generatorwise delete
> and merge are not braid homomorphisms: at position zero they send the
> Yang–Baxter-equal words `σ₀σ₁σ₀` and `σ₁σ₀σ₁` to unequal `σ₀`
> and `σ₀²` in `B₂`.  Therefore the claimed descent, the morphism-level
> observability theorem, and classifications built from arity-changing
> `bf_key`s do not follow.  They are historical, presentation-dependent
> diagnostics.  Typed multiplication and counit nodes are required.

> **Honest scope.**  This is the **third deliverable** of the braiding path
> (the characterized sequel to work-26's exploration-stage first cut and
> work-27's distributivity coherence).  It makes the eq. 30 crossing
> records a historical word-level crossing diagnostic, but it does **not**
> supply a braided-PROP semantics or build a valid braided-Frobenius Squier complex
> (the `b₁` measurement at this richer layer — a work-13-scale lift), nor
> impose the full hypergraph calculus as a rewrite system, nor the
> ribbon/twist (§18.6).  Each is named below as the characterized follow-up.

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy + **Sage**, whose `BraidGroup(n).left_normal_form()` is faithful at
fixed arity).  **One new module** (`apoly/bfrob.py`, ~600 lines: the
braided-Frobenius tuple domain, the now-known-unsafe arity word maps, the
empty-word law checks, and the eq. 30 word-path demonstrators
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
| work-27 Part D | **make the eq. 30 `c_{A,A}` crossing observable** | attempted; invalidated by YB counterexample |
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

This log historically attempted both using generatorwise word maps.  On the
chosen input spelling it records `σ₁ ∈ B₄` and later outputs `σ₀ ∈ B₂`.
Because equal braid words can have unequal outputs after delete/merge, that
pair is not a descent and cannot establish a distinction of categorical
obstructions.  It remains useful only as a reproducible path diagnostic.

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
`m_× : A ⊗ A → A` are represented by historical operations on a BF tuple.
At fixed arity the Garside key is canonical.  After an arity-changing word
map, `bf_key` is presentation-dependent and is not categorical equality.

### 2.2 Audit correction: the arity word maps are unsafe

The three routines below transform a chosen Artin-word spelling.  A Garside
normal form can canonicalize each fixed-arity output, but it cannot make the
arity transformation well-defined on input braid classes:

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

For the chosen eq. 30 spelling, the merge rule's boundary case maps a
generator crossing the *boundary* between the two merge groups — `σ_{pos+1}`,
crossing `(pos+1, pos+2)` — maps to `(pos, s)` on the merged system.  This is
how the prototype outputs `σ₀ ∈ B₂` from the selected `σ₁ ∈ B₄`
spelling.  It is not a well-defined boundary-crossing descent.  The decisive
counterexample is:

```
σ₀σ₁σ₀ = σ₁σ₀σ₁  in B₃,
but delete/merge at pos=0 gives σ₀ != σ₀² in B₂.
```

The R-II and Yang–Baxter checks quoted below apply before unsafe arity change;
they do not validate the word maps.

### 2.3 The sibling partition (the one subtlety)

The `siblings` field is maintained as a **transitively-closed partition**
(`_partition_canon`), not the per-`Δ` copy-tree.  This makes the sibling
field insensitive to **coassociativity** bracketing: the two
bracketings `(Δ⊗id)∘Δ` and `(id⊗Δ)∘Δ` produce *different* copy-trees
(left-nested vs right-nested) but the *same* partition `{0,1,2}` (all three
strands descend from one `a`).  This partition fact does not repair the
unsafe Artin-word maps.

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
For this spelling, the historical merge helper outputs `σ₀` on `(ab, ac)`.
That output is not invariant under braid equivalence.  The selected `σ₀` is
then discarded at the value level by the **commutativity of
addition**: `m_+` makes summands order-independent, so inter-summand braids
are irrelevant — which is exactly work-27 Part A's value-level
braid-soundness, now read as the *decategorification* that hides the
crossing.  (Part B / C; the compatibility-named `eq30_descent()` returns
`(('1','s1'), ('s',))` for this path, but does not compute a descent.)

### Historical independence hypothesis (not established)

The prototype suggested two `σ₀` crossings with distinct roles:
cocommutativity acts on the two *copies of one variable* (positions `0,1` of
`(a,a)`); distributivity acts on the two *summands* (positions `0,1` of
`(ab,ac)`), and arises from the copy braided past a *different* variable
(`b`).  The hypergraph axiom `c∘Δ = Δ` constrains only the copy-copy
braiding and leaves the copy-other braiding intact; the commutativity of
`m_+` constrains only the inter-summand braiding and leaves the copy-copy
braiding intact.  Neither coherence kills the other's crossing.  This is the
historical motivation for separating copy-copy and inter-summand crossings.
Because the latter uses the unsafe merge map, this calculation does not prove
that the proposed obstructions or their killers are categorical invariants.

---

## 4. Process narrative

1. **The question first.**  The cleanest falsifiable question — *is the eq.
   30 crossing observable once `Δ` is genuine?* — required a model richer
   than work-26's braided polynomials, one that does not decategorify the
   formal sum.  The minimal such model is a *single braided-Frobenius
   monomial* with the tensor structure kept through the `m_×` merges (Part
   B).  Building it surfaced the load-bearing technical problem.

2. **The re-indexing failure (audit correction).**  work-26's `MUL` keeps the strand count fixed, so
   its braids never need re-basing.  The genuine `Δ`/`ε`/`m_×` change the
   strand count, and the Artin word must follow.  Deriving the three
   original log applied the three word rules (§2.2) and obtained `σ₁ ↦ σ₀`
   on one path.  Work 39 found that equal Yang–Baxter representatives map to
   `σ₀` and `σ₀²`; therefore this is not descent.  The fixed-arity R-II and
   Yang–Baxter checks never validated the arity-changing routines.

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
   motivated a proposed two-crossing picture.  The inter-summand half remains
   a conjectural typed-diagram statement, not a result of this word model.

5. **The selected Frobenius paths' trivial stored words.**  Building the Frobenius law
   `Δ∘m_× = (m_×⊗id)(id⊗Δ)` and checking both sides, it was immediate that
   neither selected empty-word path carries a crossing.  This reproducible
   observation is not a classification theorem for a braided PROP, because
   those paths also use the unsafe arity maps.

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
Part A — historical BF-tuple checks
  [PASS] selected empty-word coassociativity tuples agree
  [PASS] selected empty-word left-counit tuples agree
  [PASS] selected empty-word right-counit tuples agree
  [PASS] fixed-arity R-II σ₀σ₀⁻¹ = id holds (does not test re-indexing)
  [PASS] fixed-arity Yang–Baxter σ₀σ₁σ₀ = σ₁σ₀σ₁ holds

Part B — historical eq. 30 word-path diagnostic
  [PASS] stage-1 crossing is σ₁ ∈ B₄ (work-27's crossing, nontrivial)
  [PASS] the chosen merge path outputs σ₀ ∈ B₂ (not a braid-class descent)
  [PASS] both stored path words are nontrivial (not a faithfulness result)
  [PASS] the selected LHS word is trivial while the selected RHS word is not
  [PASS] the chosen BF tuples differ (presentation-dependent diagnostic)

Part C — historical motivation for two crossing roles
  [PASS] (i) Δ is NOT cocommutative in the free model (σ₀ ≠ ε)
  [PASS] (i) the hypergraph axiom c∘Δ = Δ KILLS the cocommutativity crossing
  [PASS] value-level addition forgets the selected eq. 30 word output
  [PASS] the stored examples differ (not a categorical independence proof)

Part D — selected empty-word Frobenius diagnostics
  [PASS] the two historical paths store trivial braid (ε = ε)
  [PASS] the selected special-law path stores trivial braid (ε)

Part E — SYNTHESIS
  [PASS] value level: distributivity is braid-SILENT (eval_braid LHS == RHS)
  [PASS] historical word path: the selected distributivity spelling records σ₁ ↦ σ₀
  [PASS] on 200 random labels the same spelling gives the same word output
         (syntactic, not a braid-class invariant)
```

### 5.2 The eq. 30 crossing, stage by stage

```
input a⊗b⊗c                       word (a,b,c)     braid ε         Garside ('1',)
(Δ⊗id⊗id)                         word (a,a,b,c)   braid ε         sibs {0,1}
(id⊗c_{A,A}⊗id)  ← introduction   word (a,b,a,c)   braid σ₁∈B₄     Garside ('1','s1')
(m_×⊗m_×)        ← UNSAFE WORD MAP word (ab,ac)  braid σ₀∈B₂     Garside ('s',)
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

1. **The selected eq. 30 word path is reproducible** (Part B).  It records
   `σ₁ ∈ B₄` and the unsafe merge helper outputs `σ₀ ∈ B₂`.  The LHS
   stores `ε`; the RHS stores `σ₀`.  This is presentation-dependent and
   does not make the crossing a categorical observable.

2. **The fixed-arity and empty-word checks remain valid data** (Part A).
   The stored `c∘Δ` example has `σ₀` while `Δ` has `ε`.  The historical
   coassociativity/counit paths agree on empty braids.  The arity-changing
   generator re-indexing is not sound; fixed-arity R-II and Yang–Baxter do
   not test it.

3. **Two crossing roles were suggested** (Part C).  The
   cocommutativity `σ₀` (self-crossing of the copies) is killed by the
   hypergraph axiom `c∘Δ = Δ`; the distributivity `σ₀` (inter-summand,
   output from `σ₁`) is forgotten at the value level by commutative addition.
   Establishing independence requires a typed braided-PROP model.

4. **The selected Frobenius paths carry trivial stored words** (Part D).
   This does not classify the braid content of general Frobenius morphisms.

---

## 7. The synthesis — the arithmetic × braiding coupling, located precisely

| question | answer (this log) |
|---|---|
| What does the eq. 30 prototype compute? | selected word output `σ₁ ∈ B₄ ↦ σ₀ ∈ B₂` |
| Is that output a braid-class invariant? | **NO** — the YB counterexample gives `σ₀` vs `σ₀²` |
| Which part remains canonical? | fixed-arity Garside equality |
| What remains conceptually plausible? | copy-copy and inter-summand crossings should be separated in a typed PROP |
| What must replace these word maps? | explicit multiplication/counit morphism nodes |

The historical calculation motivated the right typed question, but did not
answer it.  Value-level distributivity remains braid-silent in work 27; the
claim that a genuine morphism-level crossing descends as `σ₁ ↦ σ₀` must be
re-derived in a typed braided PROP.  No classification or independence
theorem follows from the presentation-dependent BF keys.

---

## 8. Honest scope — what this log is NOT

This is retained as the **historical third deliverable** of the braiding
path.  Its fixed-arity data are valid; its arity-changing conclusions are not.

* **A typed braided-*Frobenius* Squier complex.**  Whether distributivity
  contributes a crossing or homology class must be posed at this layer.
  Measuring it requires the oriented `Rewrite` machinery of work-13–24
  lifted to the braided-Frobenius setting (0-cells = BF-diagrams, 1-cells =
  Frobenius + braid rewrites, 2-cells = the coherence diamonds) — a
  work-13-scale lift.  The unsafe re-indexing machinery here cannot be its
  semantic substrate.

* **The full hypergraph calculus as a rewrite system.**  This log
  *characterizes* the hypergraph quotient (impose `c∘Δ = Δ`, killing the
  cocommutativity crossing) but does not implement it as an oriented rewrite
  system with a confluence / Squier analysis.  That is where the
  connected-diagram normal form of special commutative Frobenius categories
  would become a computed object.

* **The ribbon / twist structure (§18.6).**  Reidemeister I curls are not
  represented by fixed-strand Artin words.  A tangle/ribbon extension adds
  twist/framing data; `σ_i² ≠ id` instead distinguishes `B_n` from `S_n`.

* **Skein resolutions (§17.5) and categorification (§25.9).**  A crossing as
  a formal sum of smoothings; a Khovanov-style `C(K)` with `χ = Φ`.

* **The Lean formalization.**  A typed multiplication/counit syntax and its
  coherence laws are the appropriate target.  The generatorwise `σ₁ ↦ σ₀`
  routine is a counterexample, not a theorem to formalize.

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
`Δ` `('1',)`; eq. 30 stage-1 `σ₁ ∈ B₄` Garside `('1','s1')`; the
selected word map outputs `σ₀ ∈ B₂` Garside `('s',)`; LHS `ε`; and
200/200 random label choices follow that same syntactic path.  None of the
arity-changing outputs is a categorical invariant.

---

## 10. The phase gate — the characterized follow-up

This log preserves a reproducible historical word calculation.  Work 39
withdraws its descent and invariant claims because generatorwise arity maps
fail Yang–Baxter equivalence.

* **What is reproducible.**  The BF tuple domain, fixed-arity Garside checks,
  empty-word examples, and selected `σ₁ ↦ σ₀` word output.

* **What is withdrawn.**  Sound arity re-indexing, categorical descent,
  morphism-level observability, and downstream invariant classifications.

* **What is next.**  (i) Replace generatorwise arity maps with a typed
  braided-PROP syntax; only then build its Squier complex.  (ii) The full
  hypergraph calculus as a rewrite system —
  the connected-diagram normal form of special commutative Frobenius as a
  computed object; (iii) the ribbon/twist (§18.6) — add tangle curl/twist
  data; (iv) the skein state-sum (§17.5) — Jones/HOMFLY; (v) the
  categorification `C(K)` (§25.9); (vi) a Lean formalization of the typed
  morphisms and coherence laws.

The single highest-leverage corrective move is a **typed braided-PROP
model**: only there can the proposed `σ₁` crossing acquire a
well-defined homological measurement, and it is the direct sequel to both this log (the
crossing is conjectural) and the work-13–24 Squier-complex arc
(the reusable oriented-`Rewrite` substrate).
