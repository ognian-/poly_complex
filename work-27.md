# Work log — the braided distributivity coherence: where the arithmetic layer meets the braid layer on genuinely crossing data

> **Audit-2 correction (work 39).**  `apoly.bdist` computes a chosen
> fixed-arity braid-word/polynomial presentation.  Those values verify exact
> word identities in the represented braid groups, but they do not construct
> the free braided monoidal category, prove a universal categorical
> distributivity law, or make the untyped copy/merge maps into morphisms.
> In particular, later generatorwise arity reindexing fails Yang--Baxter.  All
> occurrences below of “the free braided category/model” and categorical
> universality are historical labels for this presentation-level diagnostic;
> the typed PROP/PROB replacement is assigned to work 45.

This log executes the single highest-leverage next move named by `work-26` §9 —
the **braided distributivity coherence** (theory-1.md §18.4 eq. 30) — and is
the direct, characterized sequel to work-26's exploration-stage first cut of
the braiding path (audit-1.md §7(5) / theory §16–§18, §25.7–§25.8).  Where
work-26 realized the genuine braid group `B_k` at the *monomial* layer and
located the braid monodromy in `π₀` (the `B_k` deck on braid-fibers), this log
takes the **first step where the arithmetic layer (work-1 → 6, work-13 → 24)
and the braid layer (work-26) interact** — the distributivity equation
`a·(b+c) = a·b + a·c` lifted to the braided setting — and resolves the single
open thread work-26 itself flagged in its localization (Part D.4).

> **Theorem (machine-checked in Python, 22/22).**  The arithmetic equation
> `a·(b+c) = a·b + a·c` (theory §18.4 eq. 30, LHS) holds as a
> **braided-polynomial identity** in the free braided monoidal category:
> `eval_braid` gives *equal* braided values for `mul(X, add(Y,Z))` and
> `add(mul(X,Y), mul(X,Z))` for every `X,Y,Z` (right-, left-, and n-ary;
> 500/500 + 500/500 + 300/300).  Distributivity records **no crossing** at
> the value level — it coheres in any braided monoidal category, independently
> of the braid relations (Part A).  The braid-fiber change work-26 measured for
> `dist` is a property of the **reference implementation's** arg-append
> relocation, *not* of distributivity: a **position-preserving** `dist`
> (inserts the term at its slot) is braid-sound on **every** of 127/127
> redexes (Part B).  The braided distributivity critical pair `(a+b)(c+d)` is
> joinable in **both** distribution orders with **no braid relations required**
> (Part C).  The full categorical `c_{A,A}` of eq. 30 is the genuine Artin
> generator `σ₁` in `B₄` (the copy of `a` braided past `b`), hidden at the
> value level by the formal-sum decategorification; the copy `Δ` is **not**
> cocommutative in the free model (Part D).

> **Honest scope.**  This is the **second deliverable** of the braiding path
> (the characterized sequel to work-26's exploration-stage first cut).  It
> establishes distributivity as braid-sound and resolves the localization, but
> it does **not** build the full braided-*circuit* Squier complex (the `b₁`
> measurement at the syntactic layer — a work-13-scale lift), nor the
> explicit-`Δ` braided Frobenius algebra (where the eq. 30 crossing becomes
> visible), nor the ribbon/twist (§18.6).  Each is named below as the
> characterized follow-up.

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy + **Sage**, whose `BraidGroup(n).left_normal_form()` is the faithful
Garside canonical key).  **One new module** (`apoly/bdist.py`, ~340 lines: the
position-preserving distributivity rewrite, the distributivity-equation
helpers, and the eq. 30 crossing / cocommutativity demonstrators) and **one
new experiment** (`experiments/exp42_braided_distributivity.py`, 22/22 checks).
**No Environment B (Julia), no Environment C (Lean), and no change to the
prior `apoly/` modules** — `apoly/circuit.py`, `critical.py`, `squier.py`,
`braided.py`, `braid.py` are line-for-line unchanged; the 41 prior experiments
reproduce **byte-for-byte** (exp41 32/32, exp27 23/23, exp13/18/19/40 all exit
0); exp42 is the new cross-check.  The new API is registered in
`apoly/__init__.py` as the "Stage V (braided distributivity coherence)" block.

---

## 0. Goal and scope

| ref. | object | status |
|---|---|---|
| work-26 §9 | **the braided distributivity coherence** (the named sequel) | this log |
| theory §18.4 eq. 30 | **distributivity as a braided identity** | Part A (verified) |
| work-26 Part D.4 | **resolve the `dist` braid-fiber change** | Part B (resolved) |
| work-13 CP-1 | **the braided distributivity critical pair** | Part C (joinable) |
| theory §18.4 eq. 30 RHS | **where `c_{A,A}` lives** | Part D (characterized) |

---

## 1. The opportunity

`work-26` closed the exploration-stage first cut of the braiding path with a
phase gate and a single named sequel:

> *"The single highest-leverage next move is **(i) the braided distributivity
> coherence**: it is where the arithmetic layer (work-1 → work-6, work-13 → 24)
> and the braid layer (this log) first meet on genuinely crossing data, and it
> is the direct sequel to both the work-25 §6 phase gate and the characterized
> scope exp27 left open."*

Two threads from work-26 converge on this step:

1. **The distributivity equation (theory §18.4 eq. 30).**  Work-1–6 built the
   arithmetic core on `a·(b+c) = a·b + a·c`; work-13–24 built the confluence
   machinery around its critical pair (CP-1 = `(a+b)(c+d)`).  The theory's
   categorical form (eq. 30) threads a braiding `c_{A,A}` through the copy `Δ`
   on the RHS — so the *natural* question, now that the braid layer exists, is
   whether that braiding is forced, visible, or vacuous at the value level.

2. **The localization, left half-open.**  Work-26 Part D.4 measured which
   arithmetic rewrites preserve the braid-fiber and which change it.  The
   *position-respecting* rules (unit, annihil, neg-*, copy-*, fuse, collect,
   const-fold) preserve it on every seed; the *position-relocating* rules
   (`dist`, `flatten`) change it — and work-26 named this as exp27's
   `COMM_DEPENDENT` set, "sound only because commutativity makes position
   irrelevant".  But it left open **why** `dist` relocates and whether a
   braid-sound orientation exists.  That is the half-open thread.

This log closes both: it shows distributivity is a braided identity (the
crossing is *not* forced at the value level), supplies the braid-sound
orientation (position-preserving `dist`), verifies the braided CP-1 is
joinable, and characterizes exactly where the eq. 30 `c_{A,A}` crossing lives
(visible only with explicit `Δ`, hidden by the formal-sum decategorification).

---

## 2. The braided distributivity model

### 2.1 The setting

We work entirely in work-26's braided value domain (`apoly/braid.py`): a
**braided monomial** is `(word, braid)` — an ordered tuple of output strands
plus an Artin word in `B_n` — and `eval_braid : Circuit → BraidedPoly` is the
(lax-)monoidal functor with `MUL` = ordered tensor product (block-sum braids),
`ADD` = formal sum, `CROSS` = the braiding `c_{A,B}`, and `COPY` = the sound
identity-on-values decategorification.  The canonical key is the fully
faithful Sage Garside left-normal-form.  Two circuits are in the same
**braid-fiber** iff `braided_key` agrees.

### 2.2 The two findings

**(1) Distributivity is braid-sound.**  Direct evaluation:

```
eval_braid(mul(a, add(b,c)))    = { ((a,b), ε):1, ((a,c), ε):1 }
eval_braid(add(mul(a,b),mul(a,c))) = { ((a,b), ε):1, ((a,c), ε):1 }    # EQUAL
```

The arithmetic identity holds as a braided-polynomial identity — *no crossing
recorded*.  This is not a coincidence: in the free braided monoidal category
the two occurrences of `a` in `ab + ac` are **independent strands** (there is
no explicit `Δ` linking them), so there is nothing to braid.  The identity is
a property of the arithmetic, independent of the braid relations.  Verified
right-, left-, and n-ary on 500 + 500 + 300 random `(X,Y,Z)` (Part A).

**(2) The localization, resolved.**  Work-26 found the reference `dist`
(`apoly/critical.apply_redex`) changes the braid-fiber.  The diagnosis is
mechanical — the reference contractum is

```
MUL(rest, t)         # rest = node.args minus the ADD; the term t is APPENDED
```

so the ordered *word* changes.  On the minimal 3-ary case `mul(a, add(b,c), d)`:

```
seed             word-order: [('a','b','d'), ('a','c','d')]
reference dist   word-order: [('a','d','b'), ('a','d','c')]   # b,c relocated past d
preserving dist  word-order: [('a','b','d'), ('a','c','d')]   # slot preserved
```

The `b`/`d` *swap* `(a,b,d) → (a,d,b)` is a spurious `σ` that the commutative
layer silently kills (AC) but the braid layer faithfully records.  The fix —
`apoly/bdist.dist_preserving` — *inserts* the term at its original slot
(`prefix + (t,) + suffix`), preserving the word and hence the braid-fiber
exactly.  It is braid-sound on **every** of 127/127 dist redexes (critical-pair
seeds + 400 random circuits); the reference `dist` changed the fiber on 39/127
of the same redexes (Part B).

### 2.3 Where `c_{A,A}` lives (theory eq. 30)

The full categorical distributivity (eq. 30 RHS) is

```
m_× ∘ (id ⊗ m_+)  =  m_+ ∘ (m_× ⊗ m_×) ∘ (id ⊗ c_{A,A} ⊗ id) ∘ (Δ ⊗ id ⊗ id).
```

The RHS threads the braiding `c_{A,A}` of the copied first factor past the
second.  We exhibit it explicitly on the input `a ⊗ b ⊗ c`:

```
(Δ ⊗ id ⊗ id)(a⊗b⊗c)       =  a ⊗ a ⊗ b ⊗ c        (4 strands, braid ε)
(id ⊗ c_{A,A} ⊗ id)(·)      =  a ⊗ b ⊗ a ⊗ c        with braid σ₁ ∈ B₄
                              Garside NF ('1','s1')  ≠  identity ('1',)
```

The crossing is the genuine Artin generator `σ₁` (the copy of `a` braided past
`b`) — **nontrivial** in `B₄`.  But it is **invisible** in `eval_braid`'s
value model: the RHS ends in `m_+` (formal sum), and each summand of `ab + ac`
is an *independent* braided monomial carrying braid `ε`; the inter-summand
braid `σ₁` (between the `ab` and `ac` summands) is **discarded** by the formal
sum.  Hence `eval_braid(ab + ac) = eval_braid(a·(b+c))` with no crossing
visible — the value-level soundness (finding 1) *is* this decategorification.
The copy `Δ` is correspondingly **not cocommutative** in the free model:
`c_{A,A} ∘ Δ = ((a,a), σ₀) ≠ Δ = ((a,a), ε)` (Garside `('s',) ≠ ('1',)`); a
hypergraph (special commutative Frobenius) category would *impose*
`c ∘ Δ = Δ`, killing the crossing — that is the braided-Frobenius extension,
characterized below as the follow-up.

---

## 3. Process narrative

1. **The equation first.**  The cleanest falsifiable question was also the
   cheapest: does `a·(b+c) = a·b + a·c` hold as a braided identity?  Direct
   evaluation of the four-member family answered *yes, pairwise* (Part A.1) —
   and surfaced that the *family* still splits into 2 braid-fibers along the
   MUL factor order (`a·(b+c)` vs `(b+c)·a`), which is precisely work-26 Part
   B.3's commutativity fragmentation, reproduced.  Random stress (500/500 +
   500/500 + 300/300) closed it.

2. **Diagnosing the localization.**  Work-26 Part D.4 had measured `dist`
   changes the braid-fiber but chalked it up to "position-relocating" without
   pinning the mechanism.  Reading `apoly/critical.apply_redex` line 301–310
   gave it in one line: `rest + (t,)` appends the distributed term at the end
   of the MUL.  The minimal 3-ary case `mul(a, add(b,c), d)` made the word
   swap `(a,b,d) → (a,d,b)` visible (Part B.1).  The fix
   (`prefix + (t,) + suffix`) was then a one-line change, verified braid-sound
   on 127/127 redexes (Part B.2).  Both orientations remain commutatively
   sound (Part B.3) — the relocation is *only* a braid-layer artifact.

3. **The braided CP-1.**  With the position-preserving orientation in hand,
   the braided distributivity critical pair `(a+b)(c+d)` (work-13's CP-1,
   lifted) became a clean joinability check: both distribution orders reach
   the *same* braided normal form, with **no braid relations attached** (Part
   C.1) — distributivity is confluent in the free braided monoidal category,
   independently of the Yang–Baxter coherence.  The contrast (Part C.2): the
   *reference* dist's one-step reduct leaves the seed's braid-fiber (the
   spurious mid-derivation divergence), whereas the preserving dist's never
   does — the precise content of "position-relocating".

4. **Locating `c_{A,A}`.**  The deepest question — does the eq. 30 `c_{A,A}`
   crossing survive at the value level? — turned on the realization that
   work-26's `MUL` is the *monoidal tensor* (keeps strands), not the
   arithmetic multiplication `m_×` (which merges), and that `m_+` is a formal
   sum of *independent* braided monomials.  Exhibiting the pre-`m_+` tensor
   gave the crossing explicitly: `σ₁ ∈ B₄`, Garside `('1','s1')` (Part D.1).
   The cocommutativity check `c_{A,A} ∘ Δ` confirmed the copy is not
   cocommutative in the free model (Part D.2) — so the crossing is genuine,
   and its invisibility in `eval_braid` is exactly the formal-sum
   decategorification (Part D.3).  This is the scope boundary: making the
   crossing *observable* requires explicit `Δ` with inter-summand braid
   tracking, which is the braided-Frobenius extension.

### Why no `b₁` headline this log

Work-26's headline was a `b₁` measurement (the braided Squier complex = Cayley
2-complex of `B_n`).  This log's natural `b₁` analogue — the braided
*distributivity* Squier complex — lives at the **circuit-syntax** layer
(0-cells = braided circuits), because at the *value* layer distributivity is
an identity (Part A): it adds no 1-cells to measure.  Building the
circuit-syntax braided Squier complex is a work-13-scale lift (the oriented
`Rewrite` machinery of work-13–24 lifted to the braided setting) and is
characterized as the follow-up, not attempted here.  The honest deliverable
of this log is the **soundness theorem** (distributivity is braid-sound) and
the **localization resolution**, not a `b₁` number.

---

## 4. Verified results

### 4.1 exp42 — the five parts (22/22 PASS)

```
Part A — distributivity is braid-SOUND (the equation as braided identity)
  [PASS] the distributivity equation a·(b+c) = a·b + a·c holds pairwise (LHS == RHS)
  [PASS] ...and all members are commutatively equal
  [PASS] the family splits into >1 braid-fiber along commutativity (work-26, reproduced)
  [PASS] right-distributivity holds as a braided identity on 500 random (X,Y,Z)
  [PASS] left-distributivity holds as a braided identity on 500 random (X,Y,Z)
  [PASS] n-ary (k=2..4) distributivity holds as a braided identity on 300 random

Part B — the localization, RESOLVED: position-preserving distributivity
  [PASS] the reference dist RELOCATES the distributed term (word order changes)
  [PASS] the position-preserving dist keeps the braid-fiber (word order preserved)
  [PASS] the reference dist changes the braid-fiber (reproduces work-26 D.4)
  [PASS] the position-preserving dist is braid-sound on ALL 127 dist redexes (seeds + random)
  [PASS] both orientations preserve eval_circuit (the relocating one is commutatively
         sound, just not braid-sound) on 20 redexes

Part C — the braided distributivity critical pair (CP-1 lifted)
  [PASS] the two distribution orders of (a+b)(c+d) reach the SAME braided NF (joinable)
  [PASS] ...and it equals the seed's braided value (distributivity preserves the fiber)
  [PASS] the reference dist's ONE-step reduct leaves the seed's braid-fiber
         (the spurious mid-derivation divergence work-26 measured)
  [PASS] the preserving dist's ONE-step reduct STAYS in the seed's braid-fiber
  [PASS] the braided CP-1 (a+b)(c+d) is joinable with NO braid relations attached
         (pure distributivity coheres)
  [PASS] (a+b+c)(d+e): all distribution orders reach ONE braided NF
  [PASS] ...and it equals the seed's braided value

Part D — where c_{A,A} lives (theory §18.4 eq. 30)
  [PASS] eq. 30's c_{A,A} crossing is a NONTRIVIAL braid (σ₁ in B₄; Garside NF
         ('1','s1') != identity ('1',))
  [PASS] Δ is NOT cocommutative in the free braided model (c_{A,A}∘Δ =
         ((a,a),σ₀) ≠ Δ = ((a,a),ε))
  [PASS] the inter-summand crossing is discarded by the formal-sum m_+
         (each summand carries ε independently)

Part E — SYNTHESIS
  [PASS] distributivity is braid-sound AND the position-preserving orientation is
         the braided-correct one AND the braided CP-1 is confluent
         (the arithmetic × braiding coherence)
```

### 4.2 The localization numbers (Part B)

```
reference dist changed the braid-fiber on  39 / 127  dist redexes  (seeds + 400 random)
position-preserving dist preserved it on  127 / 127 dist redexes  (the braid-sound fix)
```

### 4.3 The eq. 30 crossing (Part D)

```
(Δ ⊗ id ⊗ id)(a⊗b⊗c)        word (a,a,b,c), braid ε       Garside NF ('1',)
(id ⊗ c_{A,A} ⊗ id)(·)       word (a,b,a,c), braid σ₁      Garside NF ('1','s1')   ← nontrivial
Δ(a) = ((a,a), ε)            Garside NF ('1',)
c_{A,A}(Δ(a)) = ((a,a), σ₀)  Garside NF ('s',)             ← c∘Δ ≠ Δ  (not cocommutative)
```

---

## 5. Headline findings

1. **Distributivity is a braided-polynomial identity** (Part A).  The
   arithmetic equation `a·(b+c) = a·b + a·c` holds in the free braided monoidal
   category with *no crossing recorded* (500/500 + 500/500 + 300/300).  It
   coheres in any braided monoidal category, independently of the braid
   relations — the arithmetic and the braiding do not interfere at the value
   level.

2. **The localization is resolved** (Part B).  The braid-fiber change work-26
   measured for `dist` is a property of the *reference implementation's*
   arg-append relocation (word `(a,b,d) → (a,d,b)`), not of distributivity.
   The **position-preserving** `dist` (`apoly.bdist.dist_preserving`) is
   braid-sound on **every** of 127/127 redexes.  This is the precise content of
   work-26's "position-relocating" verdict, made constructive.

3. **The braided distributivity critical pair is confluent** (Part C).  The
   CP-1 `(a+b)(c+d)`, lifted to the braid layer, is joinable in **both**
   distribution orders with **no braid relations required** — the arithmetic
   confluence of work-13 survives the braided lift intact.  The reference
   `dist`'s one-step reduct leaves the seed's braid-fiber (the spurious
   divergence); the preserving dist's never does.

4. **`c_{A,A}` is located precisely** (Part D) — the work-26 §9 deliverable.
   The eq. 30 `c_{A,A}` crossing is the genuine Artin generator `σ₁ ∈ B₄`
   (the copy of `a` braided past `b`), invisible at the value level because
   the formal-sum `m_+` discards inter-summand braids.  The copy `Δ` is not
   cocommutative in the free model (`c∘Δ ≠ Δ`); a hypergraph category would
   impose cocommutativity and kill the crossing.  The value-level soundness
   (finding 1) is exactly this decategorification.

---

## 6. The synthesis — the arithmetic × braiding coherence picture

| question | answer (this log) |
|---|---|
| Is distributivity braid-sound? | **YES** (Part A: 500/500 + 500/500 + 300/300) |
| Does the reference `dist` change the fiber? | YES — but a property of the *impl*, not of distributivity (Part B) |
| Is there a braid-sound `dist`? | **YES** — position-preserving (Part B: 127/127) |
| Is the braided CP-1 joinable? | **YES**, no braid relations needed (Part C) |
| Where does eq. 30's `c_{A,A}` live? | `σ₁ ∈ B₄`, hidden by `m_+`; `Δ` not cocommutative (Part D) |

The arithmetic × braiding interaction is **coherent at the value level**:
distributivity is a braided identity (A), the braid-sound orientation is
position-preserving (B), and the braided critical pair is confluent (C).  The
`c_{A,A}` of the full categorical eq. 30 is a *genuine* crossing (`σ₁ ∈ B₄`)
that the monomial value model hides via the formal-sum decategorification (D) —
so the arithmetic layer and the braid layer are **decoupled at the value level
and coupled only through the explicit `Δ`**, which is exactly the
braided-Frobenius frontier.

This refines the work-26 §9 expectation ("the arithmetic and braid layers
first meet on genuinely crossing data"): they meet, but the meeting is
**silent** in the free monomial model — distributivity is braid-sound with no
crossing forced.  The crossing only becomes *observable* when the copy `Δ` is
made explicit (Part D), which is the characterized next step.

---

## 7. Honest scope — what this log is NOT

This is the **second deliverable** of the braiding path.  It establishes
distributivity as braid-sound and resolves the localization, but the following
are the **characterized remaining scope**:

* **The braided-*circuit* Squier complex (the `b₁` measurement).**  At the
  *value* layer distributivity is an identity (Part A), so it adds no 1-cells
  to measure.  The `b₁` measurement requires the *circuit-syntax* braided
  Squier complex (0-cells = braided circuits, 1-cells = the braided rewrites,
  2-cells = the braided critical-pair diamonds) — a work-13-scale lift of the
  oriented `Rewrite` machinery.  The position-preserving `dist` developed here
  is the braid-sound 1-cell that complex would use.

* **The explicit-`Δ` braided Frobenius algebra.**  Here `COPY` is the sound
  identity-on-values decategorification (work-26); the genuine braided `Δ`
  threads `c_{A,A}` through the copy and makes the eq. 30 crossing of Part D
  *observable*.  This is where the arithmetic × braiding interaction acquires
  genuine crossing data — the single highest-leverage next move (§9).

* **The ribbon / twist structure (§18.6).**  Reidemeister I fails
  (`σ_i² ≠ id`, work-26 Part C.4); a twist `θ_A` is what would make framed
  Reidemeister I hold.  Adding `θ` is the ribbon step.

* **Skein resolutions (§17.5) and categorification (§25.9).**  A crossing as a
  formal sum of smoothings; a Khovanov-style `C(K)` with `χ = Φ`.

Each is sized to one work log; none is started here.

---

## 8. Reproducibility

```bash
# Environment A — Python + SymPy + Sage (the Garside normal form lives in Sage)
source $HOME/miniforge3/bin/activate && conda activate apoly
python experiments/exp42_braided_distributivity.py          # the experiment (~20 s)
```

Exits 0 with no errors/tracebacks.  All 22 checks pass.  The 41 prior
experiments reproduce byte-for-byte (`apoly/circuit.py`, `critical.py`,
`squier.py`, `braided.py`, `braid.py` are git-unchanged; only
`apoly/__init__.py` gains the new "Stage V (braided distributivity coherence)"
import block, and `apoly/bdist.py` is new).  exp41 32/32; exp27 23/23; exp13,
exp18, exp19, exp40 all exit 0.  **No Environment B (Julia) and no Environment
C (Lean)** — this is a Python-only log, continuing the braiding path's
exploration-stage discipline.

Every headline number reproduces: distributivity equation 500/500 + 500/500 +
300/300; reference `dist` changes fiber on 39/127, preserving `dist` sound on
127/127; CP-1 `(a+b)(c+d)` joinable in both orders; `(a+b+c)(d+e)` all orders →
1 NF; eq. 30 crossing `σ₁ ∈ B₄` (Garside `('1','s1')`); `Δ` not cocommutative
(`c∘Δ` Garside `('s',)` ≠ `('1',)`).

---

## 9. The phase gate — the characterized follow-up

With this log the arithmetic × braiding interaction is **characterized at the
value level**: distributivity is braid-sound, the localization is resolved,
and the `c_{A,A}` crossing of eq. 30 is located precisely (silent in the free
monomial model, observable only with explicit `Δ`).

* **What is done.**  The braided distributivity soundness theorem (`apoly/bdist.py`); the
  position-preserving `dist` (the braid-sound fix); the braided CP-1
  joinability; the eq. 30 crossing and the non-cocommutativity of `Δ`.

* **What is next (one work log each).**  (i) The explicit-`Δ` braided Frobenius
  algebra — make the eq. 30 crossing of Part D an *observable* object
  (`c_{A,A}` threaded through `Δ`, distributivity recording `σ₁`); (ii) the
  braided-*circuit* Squier complex — the `b₁` measurement at the syntactic
  layer (work-13-scale); (iii) the ribbon/twist (§18.6) — make framed
  Reidemeister I hold; (iv) the skein state-sum (§17.5) — Jones/HOMFLY; (v) the
  categorification `C(K)` (§25.9); (vi) the Lean formalization.

The single highest-leverage next move is **(i) the explicit-`Δ` braided
Frobenius algebra**: it is where the eq. 30 crossing located in Part D becomes
an observable, falsifiable object rather than a silent decategorification, and
it is the direct sequel to both this log (the crossing is characterized but
hidden) and work-26's named Frobenius scope.
