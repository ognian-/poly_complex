# Work log — Stage V (genuine braid layer): crossing-recording circuits and the braid group `B_k` as circuit monodromy

> **Audit-2 correction (work 39).**  `sigma_i^2 != 1` distinguishes the braid
> group from its symmetric-group quotient; it is not failure of Reidemeister I.
> R-I is controlled by twist/framing data.  Also, treating braid words as
> semantic 0-values produces definitional fragmentation; the intended
> intrinsic replacement is the colored braid action groupoid assigned to
> work 45.  Fixed-arity
> Garside normal forms and the R-II/R-III checks remain valid.

This log **kicks off the braiding path**, executing the single highest-leverage
next move named by `work-25` §6 and the long-deferred Stage-V frontier of
`audit-1.md` §7(5) / theory-1.md §16–§18, §25.7–§25.8.  Where `work-12` /
`exp27` deformed the commutativity seam to the **Manin quantum plane** and got
the **symmetric** (`S_k`) layer, this log realizes the **genuine braid**
(`B_k`) layer — the half exp27 explicitly named as its remaining scope — and
delivers the first `b₁` measurement of a braided Squier complex.

> **Corrected fixed-arity result (machine-checked in Python, 32/32).**  For
> each fixed strand count `n`, a circuit carries an *ordered* tuple
> of output strands and a crossing `σ_i` is recorded as **data** (an Artin
> generator appended to a braid word in `B_n`) — realizes the genuine braid
> group `B_k`, **not** the symmetric quotient `S_k` of exp27.  The defining
> property `σ_i² ≠ id` holds (Part A.2); the braid relations (Yang–Baxter /
> Reidemeister III, far-commute, Reidemeister II) hold as fixed-arity
> value-operations.  Reidemeister I is not expressible by monotone Artin braid
> words.  The single commutative fiber **splits into
> infinitely many braid-fibers** along commutativity (Part B); and the braided
> Squier complex on the crossing sub-system — the Cayley 2-complex of `B_n` —
> has **`b₁ > 0` when the Yang–Baxter 2-cell is withheld and `b₁ = 0` at every
> tested radius when it is attached** (Part D).  This finite-window result
> does not intrinsically classify monodromy as a `π₀`- rather than `b₁`-law.

> **Honest scope.**  This is the **exploration-stage first deliverable** of the
> braiding path (`work-25` §6: "the work-1/work-2 phase, not work-13").  It
> realizes the genuine `B_k` layer at the *monomial / braided-rig* level,
> where the braid group lives unambiguously and `σ_i² ≠ id` is sharp.  The
> full braided-Frobenius + distributivity coherence (theory §18.4 eq. 30
> threading `c_{A,A}` through `Δ`; §18.6 ribbon/twist; §17.5 skein; §25.9
> categorification) is the characterized remaining scope — exactly as exp27
> named it, now one step closer.

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy + **Sage**, whose `BraidGroup(n).left_normal_form()` is the faithful
Garside canonical key).  **One new module** (`apoly/braid.py`, ~600 lines:
the braided value domain, `eval_braid`, the `cross` node, the braided Squier
complex `BraidComplex` + `braid_homology`) and **one new experiment**
(`experiments/exp41_genuine_braid.py`, 32/32 checks).  **No Environment B
(Julia), no Environment C (Lean), and no change to the prior `apoly/` modules**
— `apoly/circuit.py`, `apoly/critical.py`, `apoly/squier.py`, `apoly/braided.py`
are line-for-line unchanged; the 40 prior experiments reproduce
**byte-for-byte** (exp27 23/23, exp13/18/19/40 all exit 0); exp41 is the new
cross-check.  The new API is registered in `apoly/__init__.py` as the "Stage V
(genuine braid layer)" block.

---

## 0. Goal and scope

| ref. | object | status |
|---|---|---|
| work-25 §6 | **kick off the braiding path** (the exploration-stage first deliverable) | this log |
| work-25 §6 / exp27 scope | **define a braided circuit model** | `apoly.braid.eval_braid`, `braided_key`, `cross` (Part A) |
| theory §25.8 / exp27 "B_k half" | **`σ_i² ≠ id`** (the genuine braid, not `S_k`) | Part A.2, C.4 (verified) |
| theory §17.2 / §25.7 | **fragmentation into braid-fibers + monodromy** | Part B (verified) |
| work-25 §6 / theory §25.10 | **build the braided Squier complex, hunt for `b₁ > 0`** | Part D (`b₁ > 0` found, characterized) |

---

## 1. The opportunity

`work-25` §6 closed the unbraided Squier-complex arc (work-13 → 24) at a
**phase gate** and named the single highest-leverage next move:

> *"The braiding layer is at the **exploration stage** (the work-1/work-2
> phase, not work-13): its first deliverable is a Python experiment defining a
> braided circuit model, building its Squier complex, and hunting for `b₁ > 0`.
> … The single highest-leverage next move is that first braiding experiment."*

`work-12` / `exp27` had already deformed the commutativity seam to the Manin
quantum plane `b·a = q·a·b` and measured the response: the
universal-contractible commutative fiber splits into several **skew-fibers**,
the split is localized exactly at the AC rewrites, and the `S_k` deck action on
ordered realizations is the §25.7 monodromy.  But it hit a hard ceiling it
named honestly:

> *"Because `s_i² = id` on the n-ary circuit, this is the `S_k` quotient, **not
> the braid group `B_k`**; genuine braid / Reidemeister monodromy
> (`σ_i² ≠ id`, R-matrix, over/under-crossings) requires crossing-recording
> circuits … the remaining Stage-V scope."*

The obstruction is structural: an adjacent-factor *swap* on the n-ary MUL is
**involutive** — there is nowhere to "record" a crossing — so the deformation
can only reach the symmetric quotient.  Reaching the genuine braid group
requires crossings to be **first-class data**.  This log builds that.

The recommended move (this log) is a **thin exploration-stage first cut**:
define the genuine `B_k` model at the monomial layer (where the braid group
lives unambiguously), prove `σ_i² ≠ id`, measure the fragmentation, build the
braided Squier complex, and characterize exactly where `b₁ > 0` — then name
the full braided-Frobenius / ribbon scope as the characterized follow-up,
exactly as exp27 did for this log.

---

## 2. The braided circuit model

### 2.1 The deformation: the free braided monoidal category

The commutative circuit layer quotiented commutativity in *implicitly*, by
`canon_key` sorting the arguments of every ADD/MUL.  The genuine braid layer
**records crossings as data**.  A circuit now carries:

* an **ordered tuple of output strands** (the MUL factors, kept in argument
  order — `mul(a,b)` and `mul(b,a)` are *different* 0-cells); and
* a **braid word** in the Artin generators `σ_0, …, σ_{n-2}` (and inverses) of
  `B_n`, `n` = #strands.  A crossing `σ_i` is realized either as an explicit
  structural node `Op("cross", (a,b))` (§2.3) or, equivalently at the value
  level, as appending `(i, ±1)` to the braid word.

Because the braid word strictly accumulates, **`σ_i² ≠ id`** — two crossings
are a *distinct* 0-cell from zero crossings, even though the underlying
variable order returns.  This is the defining `B_k`-vs-`S_k` difference.  The
commutative polynomial is the forgetful image "set every `σ_i ↦ id`".

### 2.2 The braided value domain (`apoly/braid.py`)

A **braided monomial** is a pair `(word, braid)`:
* `word : tuple[str, …]` — the ordered output strands, left to right;
* `braid : tuple[(int, ±1), …]` — an Artin word in `B_{len(word)}`.

Two braided monomials are equal iff their words are equal **and** their braids
are equal in `B_n`.  At fixed `n`, the **canonical key** is
`(word, Garside-left-normal-form)` computed by Sage's
`BraidGroup(n).left_normal_form()` — **fully faithful within `B_n`**.  It does
not supply maps between different braid groups.  Faithfulness is cross-checked
in exp41 Part C.5 against
the underlying permutation, the exponent sum, and the Burau matrix.

A **braided polynomial** is a formal `ℤ`-linear combination of braided
monomials (`dict` keyed by the canonical mono-key).  This is the precise
`B_k`-analogue of `apoly.braided`'s skew-polynomial.  The braided evaluation
`eval_braid : Circuit → BraidedPoly` is a (lax-)monoidal functor:

```
VAR(a)        ↦ { (("a",), ε) : 1 }
CONST(c)      ↦ { ((),        ε) : c }    (scalar — no strand)
MUL(X₁,…,Xₖ) ↦ ordered tensor product, factors kept in arg order,
                 braids combined by block sum (each child's braid acts on
                 its own block of strands, no crossing between blocks)
ADD(…)        ↦ formal sum (addition is symmetric — no braiding on +)
NEG(X)        ↦ −X
CROSS(a,b)    ↦ the braiding c_{A,B} : A⊗B → B⊗A  (§2.3)
COPY(x)       ↦ identity on values (the sound decategorification; the
                 genuine braided-Frobenius Δ threading c_{A,A} is §18.6 scope)
```

`braided_to_comm(eval_braid(c)) == eval_circuit(c)` for every circuit
(exp41 A.1: 16/16 critical-pair seeds + 300/300 random).  This is the defining
soundness: forgetting the braid recovers the commutative polynomial.

### 2.3 The crossing as a first-class node

`cross(a, b)` (and its inverse `cross_inv`) is an explicit `Op("cross", (a,b))`
node — a positive crossing of its two input blocks (the braiding
`c_{A,B} : A ⊗ B → B ⊗ A`).  Its evaluation swaps the two output blocks and
appends the `(n_a, n_b)`-block-crossing to the braid word.  On single-strand
inputs `cross(a,b)` is exactly the Artin generator `σ_1` (the block-sum in the
parent MUL places it at the correct absolute strand index).  The block-crossing
word `c_{m,n}` (move `m` strands past `n`) is the standard positive braid
(`exp41` verifies `c_{1,1}=σ_0`, `c_{1,2}=σ_0σ_1`, `c_{2,1}=σ_1σ_0`).

Because the crossing is **data**, `σ_i² ≠ id` is sharp:

```
eval_braid(mul(a,b))    = { (("a","b"), ε) : 1 }        # ordered ab, no braid
eval_braid(cross(a,b))  = { (("b","a"), σ_0) : 1 }      # crossed ba, braid σ_0
eval_braid(mul(b,a))    = { (("b","a"), ε) : 1 }        # ordered ba, no braid
                         #  ^ three DISTINCT braid-fibers
```

`cross(a,b)` is a distinct braid-fiber from *both* `mul(a,b)` and `mul(b,a)`
— the crossing is neither a reorder nor the identity.

---

## 3. Process narrative

1. **The braided value domain.**  Three primitives — `block_sum` (tensor
   product of braids, no inter-block crossing), `block_cross` (the
   `(m,n)`-block-crossing word), and `braid_nf_key` (Sage Garside normal form)
   — plus `_braided_mul_into` (ordered tensor product of braided polynomials)
   give the monoidal structure.  `eval_braid` is a one-pass DAG walk.

2. **Two bugs, found and fixed under the soundness check.**  The defining
   check `braided_to_comm(eval_braid(c)) == eval_circuit(c)` surfaced two
   defects that the experiment-as-test caught before any headline was claimed:
   * **The zero/unit conflation.**  `_braided_mul_into` opened with
     `if not acc: return dict(other)`, which treated the **zero** braided
     polynomial `{}` (empty dict, multiplicative *absorbing*) as the
     multiplicative *unit*.  So `mul(const(0), X)` returned `X` instead of `0`.
     Fix: `{}` is zero; the empty-`acc`/empty-`other` case returns `{}` (the
     double loop already does this once the misguided early return is gone).
   * **The copy duplicating strands.**  `_eval_copy` duplicated the strands
     (`w → w+w`), squaring the monomial, whereas `eval_circuit` treats `COPY`
     as identity-on-value (a sub-circuit `COPY(x)` contributes `value(x)` on
     its single read wire; the "2×" only arises when `COPY` is the whole
     top-level circuit, which both evals do alike by summing outputs).  Fix:
     `_eval_copy` is the identity.  (The genuine braided-Frobenius `Δ`
     threading `c_{A,A}` — theory §18.4 eq. 30 — is the §18.6 ribbon scope;
     here `Δ` is the sound decategorification.)
   After both fixes: 16/16 seeds + 300/300 random sound.  This is exactly the
   "experiments double as tests" hygiene `audit-1.md` §4.5 names.

3. **The defining `B_k` property (Part A.2).**  At the value level,
   `_braid_step((a,b), (), 0, +1)` applied `k` times gives the Artin word
   `σ_0^k`; the Garside keys for `k = 0,1,2,3` are `('1',), ('s',), ('s^2',),
   ('s^3',)` — four distinct keys.  `σ_0² ≠ id`, the obstruction exp27 could
   not realize on the n-ary circuit, holds.

4. **Fragmentation (Part B).**  The 6 ordered realizations of `abc` give 6
   distinct braid-fibers (vs exp27's 4 skew-fibers — here all 6 are distinct
   because the ordered *word* itself differs).  Beyond the orderings,
   `σ_0^k` for `k=0..7` give 8 distinct keys: **the braid-fiber set is
   infinite** (B_2 ≅ ℤ, torsion-free).  This is the precise `B_k` content —
   exp27's finite 4 skew-fibers were the `S_k` shadow.

5. **The R-matrix / fixed-arity braid relations (Part C).**  Yang–Baxter
   (`σ_i σ_{i+1} σ_i = σ_{i+1} σ_i σ_{i+1}`, B_3 and B_4), far-commute
   (`σ_0 σ_2 = σ_2 σ_0`, B_4), and Reidemeister II (`σ_i σ_i⁻¹ = id`) all hold
   as value-operations.  The missing relation `σ_i² = id` distinguishes `B_k`
   from its symmetric quotient `S_k`; it is not Reidemeister I.  R-I is a curl
   move outside fixed-strand monotone braid words.  The canonical key is
   cross-checked faithful at fixed arity against the permutation, the
   exponent sum, and the Burau matrix (faithful for B_3).

6. **The `b₁` hunt (Part D) — the headline.**  The braided Squier complex on
   the crossing sub-system is exactly the **Cayley 2-complex of `B_n`**
   (0-cells = braided values, 1-cells = `σ_i`, 2-cells = the braid relations).
   `build_braid_complex` BFS-explodes the ball of radius `L` and attaches the
   Yang–Baxter hexagons (Reidemeister III), far-commute squares, and (GF(2)-
   trivial) Reidemeister-II bigons; `braid_homology` computes `b₁` by sparse
   Gaussian elimination over GF(2), cross-checked GF(3).  At every tested
   radius:
   * **without the YB 2-cell:** `b₁ > 0` (the YB loop
     `σ_0 σ_1 σ_0 (σ_1 σ_0 σ_1)⁻¹` is an unfilled 1-cycle — the homological
     signature of the missing braid coherence);
   * **with the enumerated YB (+ far-commute) 2-cells:** `b₁ = 0` in the
     tested finite window.  This does not by itself prove simple connectivity.

### Why this `b₁` picture is the right one

The Cayley 2-complex of a group presentation `⟨S | R⟩` is the universal cover
of the presentation complex, hence **simply connected** (`b₁ = 0`) when all
relators `R` are attached as 2-cells.  For `B_n` the relators are exactly the
Yang–Baxter and far-commute equations.  The global presentation theorem and
the finite experiment are distinct: the former gives simple connectivity of
the full Cayley 2-complex; the latter reports `b₁ = 0` only in tested balls.  A
**third bug** (the "virgin identity" vs "`σ_0 σ_0⁻¹`-reduced identity" vertex
split) initially produced a spurious persistent `b₁ = 2`; fixing
`braid_nf_key` to return the consistent Sage identity key `('1',)` for `B_n`
(`n ≥ 2`) collapsed it to the reported finite-ball `b₁ = 0`.  The omitted
bigons for `σ_i² = id` would impose the **symmetric-group quotient**, not
Reidemeister I.  R-I curls are absent from the Artin-braid syntax.  Thus
`σ_i²` is a path to a distinct vertex, never a spurious loop.

---

## 4. Verified results

### 4.1 exp41 — the five parts (32/32 PASS)

```
Part A — eval_braid and σ_i² ≠ id
  [PASS] forgetting the braid recovers eval_circuit on all 16 critical-pair seeds
  [PASS] forgetting the braid recovers eval_circuit on 300 random circuits
  [PASS] σ_0² ≠ id  (the defining B_k property)
  [PASS] σ_0³ ≠ σ_0  (B_2 ≅ ℤ is torsion-free)
  [PASS] σ_0^k are all distinct for k=0,1,2,3 (the fiber is infinite)
  [PASS] the ordered WORD returns after σ_0² [only the braid differs]
  [PASS] cross(a,b) is sound (commutative projection = a·b)
  [PASS] cross(a,b) is a DISTINCT braid-fiber from mul(a,b)
  [PASS] cross(a,b) is a DISTINCT braid-fiber from mul(b,a) too
  [PASS] cross(a,b)·c  and  a·cross(b,c)  are sound
  [PASS] ...and they are DIFFERENT braid-fibers (σ_1 vs σ_2 in B_3)

Part B — FRAGMENTATION (§25.8)
  [PASS] abc splits into > 1 braid-fiber; 6 orderings -> 6 distinct fibers
  [PASS] a single crossing σ_0 produces a braid-fiber beyond the 6 orderings
  [PASS] σ_0^k are 8 distinct keys (the fiber is INFINITE — the B_k content)
  [PASS] a*(b+c) commutative fiber splits into > 1 braid-fiber; all comm-equal

Part C — the R-matrix: braid relations as value-operations (§17.2)
  [PASS] Yang–Baxter / Reidemeister III holds (B_3 and B_4)
  [PASS] far-commute holds in B_4 (σ_0 σ_2 = σ_2 σ_0)
  [PASS] Reidemeister II holds (σ_i σ_i⁻¹ = id)
  [PASS] symmetric-quotient relation is absent: σ_i² ≠ id (B_k vs S_k)
  [PASS] equal Garside-NF keys => equal exponent sum (consistency)
  [PASS] Yang–Baxter pair have the SAME Garside key (faithful: equal in B_3)
  [PASS] distinct keys => distinct Burau matrices on the B_3 samples

Part D — THE b₁ HUNT: the braided Squier complex (§25.7, §25.10)
  [PASS] b₁ > 0 when the Yang–Baxter 2-cell is WITHHELD   (B_3, L=3: b₁ = 6)
  [PASS] b₁ = 0 when the Yang–Baxter 2-cell is attached   (B_3, L=3: b₁ = 0)
  [PASS] b₁ = 0 at every TESTED radius with YB cells (B_3, L=3..6)
  [PASS] b₁ = 0 at every TESTED radius with YB + far-commute (B_4, L=3,4)
  [PASS] every position-RESPECTING arithmetic rewrite preserves the braid-fiber
  [PASS] the only braid-fiber-changing rules are the position-RELOCATING ones
         (dist, flatten) -- exactly exp27's localization, now at the B_k layer
  [PASS] the CROSSING rewrite changes the braid-fiber by construction

Part E — SYNTHESIS
  [PASS] the genuine B_k layer is distinguished from S_k by σ_i² ≠ id AND
         the infinite braid-fiber set
```

### 4.2 The `b₁` table (Part D)

```
B_3 (strands a,b,c), crossing generators σ_0, σ_1:
   L      V       E  YB cells  b₁(no cells)  b₁(+YB)
   3     47      52         6             6         0
   4    115     136        22            22         0
   5    263     324        62            62         0
   6    577     728       152           152         0

B_4 (strands a,b,c,d), generators σ_0, σ_1, σ_2:
   L      V  b₁(no cells)  b₁(+YB only)  b₁(+YB+farcomm)
   3    131             32             20                0
   4    469            156             88                0
```

Read: the 1-skeleton (no 2-cells) has `b₁ = E − V + 1` graph cycles, growing
with the ball; the Yang–Baxter hexagons (and, for `B_4`, the far-commute
squares) give `b₁ = 0` in every displayed finite ball.  This is consistent
with, but does not computationally prove, simple connectivity of the full
Cayley 2-complex.

### 4.3 The localization (Part D.4)

Of the arithmetic rewrites, the **position-respecting** rules (unit, annihil,
neg-*, copy-*, fuse, collect, const-fold) preserve the braid-fiber on every
seed — they are sound in any braided monoidal category.  The only
braid-fiber-changing rules are the **position-relocating** ones (`dist`,
`flatten-mul`) — exactly exp27's `COMM_DEPENDENT` set, now confirmed at the
`B_k` layer: their *reference implementation* appends/splices the
distributed/flattened subterm at a different position, sound only because
commutativity makes position irrelevant.  Position-preserving versions (cf.
exp27 C.2) would be braid-sound.  This is the work-25 §6 prediction —
"fragment exactly at the AC rewrites, nowhere else" — made precise.

---

## 5. Headline findings

1. **The genuine braid group `B_k` is realized** (`apoly/braid.py`): a
   crossing-recording circuit model where `σ_i² ≠ id` (Part A.2).  This clears
   the `S_k`-vs-`B_k` ceiling exp27 named as its remaining scope.  The
   canonical key is the fully-faithful Sage Garside normal form, cross-checked
   against the Burau matrix.

2. **The fixed-arity braid relations cohere** (Part C): Yang–Baxter /
   Reidemeister III, far-commute, and Reidemeister II hold as value-operations.
   The absent involutivity relation `σ_i² = id` is the `S_k` quotient, not
   Reidemeister I.  The object is `B_k`, not `S_k`.

3. **The fiber fragments infinitely** (Part B): one commutative fiber splits
   into **infinitely many** braid-fibers along commutativity (`σ_0^k` all
   distinct; `B_2 ≅ ℤ`) — vs exp27's finite 4 skew-fibers for `abc`.  This is
   the §25.8 `B_k` content and the §25.7 monodromy deck, now `B_k` not `S_k`.

4. **A finite-window `b₁` diagnostic is computed** (Part D).
   The braided Squier complex on the crossing sub-system is the Cayley
   2-complex of `B_n`: **`b₁ > 0` when the Yang–Baxter 2-cell is withheld,
   `b₁ = 0` at every tested radius when it is attached.**  This reports the
   chosen finite complexes; it does not establish an intrinsic `π₀`-versus-`b₁`
   classification.

5. **The localization lifts cleanly** (Part D.4): the position-respecting
   arithmetic rewrites are braided-sound (any braided monoidal category); only
   the position-relocating ones (`dist`, `flatten`) change the braid-fiber —
   exp27's localization, confirmed at the `B_k` layer.

---

## 6. Corrected synthesis — finite braid-key and homology diagnostics

| layer | `π₀` (fiber) | `b₁` (within a fiber-component) |
|---|---|---|
| commutative (work-4) | connected (1 component) | `0` (work-4) |
| symmetric `S_k` (exp27) | splits into **4** skew-fibers (finite) | `S_k` quotient — `s_i² = id` |
| **genuine `B_k` (this log)** | splits into **∞** stored braid keys | **`0`** in tested balls (with YB cells) |

The model has infinitely many fixed-arity braid keys.  In the tested finite
balls, attaching the enumerated Yang–Baxter cells changes `b₁` to zero.  The
former claim that this intrinsically locates monodromy in `π₀` rather than
`b₁` is stronger than these computations and is withdrawn.

---

## 7. Honest scope — what this log is NOT

This is the **exploration-stage first deliverable** of the braiding path.  It
realizes the genuine `B_k` layer at the *monomial / braided-rig* level, where
the braid group lives unambiguously and `σ_i² ≠ id` is sharp.  The following
are the **characterized remaining scope** (each named by exp27 and advanced one
step by this log):

* **The braided Frobenius + distributivity coherence** (theory §18.4 eq. 30).
  Here `COPY` is the sound identity-on-values decategorification; the genuine
  braided `Δ` threads `c_{A,A}` through the copy, and distributivity becomes
  the categorical equation `m_× ∘ (id ⊗ m_+) = m_+ ∘ (m_× ⊗ m_×) ∘
  (id ⊗ c_{A,A} ⊗ id) ∘ (Δ ⊗ id ⊗ id)`.  Modeling this explicitly (and checking
  its Squier coherence) is the natural sequel — it is where the
  arithmetic × braiding interaction acquires genuine crossing data (the
  distributivity critical pair `a(b+c)` with `Δ`-copied `a` and a `c_{A,A}`
  threaded).
* **The ribbon / twist structure** (§18.6).  Reidemeister I is not represented
  by fixed-strand Artin words.  A tangle/ribbon extension records curls via a
  twist `θ_A` and framing; `σ_i² ≠ id` remains the `B_k`-vs-`S_k` distinction.
* **Skein resolutions** (§17.5).  A crossing as a formal sum of smoothings
  (`Z(crossing) = α·Z(smooth_1) + β·Z(smooth_2)`) turns the theory into a state
  sum; the Reidemeister conditions become polynomial equations in `α, β` (the
  Jones/HOMFLY specialization).
* **Categorification** (§25.9).  A Khovanov-style `C(K)` with
  `χ(C(K)) = Φ(K)` — the cube of crossing resolutions — would distinguish
  complexes with equal `Φ` but different braid structure.
* **A Lean formalization** of the braided layer (the circuit `Rewrite` API of
  work-13–24 lifted to the braided setting; the Yang–Baxter 2-cell as a
  coherence law).

Each is sized to one work log; none is started here.

---

## 8. Reproducibility

```bash
# Environment A — Python + SymPy + Sage (the Garside normal form lives in Sage)
source $HOME/miniforge3/bin/activate && conda activate apoly
python experiments/exp41_genuine_braid.py            # the experiment (~25 s)
```

Exits 0 with no errors/tracebacks.  All 32 checks pass.  The 40 prior
experiments reproduce byte-for-byte (`apoly/circuit.py`, `apoly/critical.py`,
`apoly/squier.py`, `apoly/braided.py` are git-unchanged; only
`apoly/__init__.py` gains the new "Stage V (genuine braid layer)" import
block).  exp27 23/23; exp13, exp18, exp19, exp40 all exit 0.  **No Environment
B (Julia) and no Environment C (Lean)** — this is a Python-only exploration-stage
log, exactly as work-25 §6 scoped it.

Every headline number reproduces: `σ_0^k` keys `('1',), ('s',), ('s^2',),
('s^3',)`; `abc` → 6 braid-fibers (vs exp27's 4 skew-fibers); `σ_0^0..7` → 8
distinct keys (the infinite fiber); YB / far-commute / R-II hold; the
symmetric-quotient relation is absent; R-I is outside this syntax;
`b₁(B_3, L=3) = 6 → 0`, `b₁(B_3, L=6) = 152 → 0`, `b₁(B_4, L=4) = 156 → 0`.

---

## 9. The phase gate — the characterized follow-up

With this log the braiding path is **kicked off**: the genuine `B_k` layer is
realized, `σ_i² ≠ id` is proven, the fiber is shown to fragment infinitely,
and the braided Squier complex's `b₁` is measured (`> 0` without Yang–Baxter,
`= 0` with it, at every tested radius).  No intrinsic `π₀`/`b₁`
classification follows from that finite calculation.

* **What is done.**  The braided circuit model (`apoly/braid.py`); the
  defining `B_k` property; the braid-relation coherence; the infinite
  fragmentation; the braided Squier complex and the `b₁` characterization.

* **What is next (one work log each).**  (i) The braided Frobenius +
  distributivity coherence (eq. 30 with explicit `c_{A,A}` through `Δ`) — the
  arithmetic × braiding critical pair; (ii) the ribbon/twist (§18.6) — add
  the curl/twist data absent from Artin words; (iii) the skein state-sum
  (§17.5) — Jones/HOMFLY;
  (iv) the categorification `C(K)` (§25.9); (v) the Lean formalization
  (work-13's `Rewrite` API lifted).

The single highest-leverage next move is **(i) the braided distributivity
coherence**: it is where the arithmetic layer (work-1 → work-6, work-13 → 24)
and the braid layer (this log) first meet on genuinely crossing data, and it is
the direct sequel to both the work-25 §6 phase gate and the characterized
scope exp27 left open.
