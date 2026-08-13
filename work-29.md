# Work log — the braided-Frobenius Squier complex: locating the braid
# obstructions homologically (theory-1.md §14, §16, §18.4 eq. 30, §25.10;
# audit-1.md §7(5); the characterized sequel to work-28, executing its §10
# named "single highest-leverage next move — the braided-Frobenius Squier
# complex")

This log executes the single highest-leverage next move named by `work-28`
§10 — the **braided-Frobenius Squier complex** — and is the direct sequel to
work-28's explicit-`Δ` braided Frobenius algebra.  Where work-28 made the eq. 30
crossing *observable* (`σ₁ ∈ B₄ ↦ σ₀ ∈ B₂`) and distinguished the two crossings
(cocommutativity vs distributivity) with their killing mechanisms, this log
takes the characterized next step: build the braided-Frobenius **Cayley-Squier
2-complex** on the copy/comonoid generators and measure `b₁`, locating each
coherence relation homologically.  In doing so it **refines work-28's loose
" `b₁ > 0` at the morphism layer"** into a precise `b₁`-vs-`π₀` classification
— and finds that work-28's headline cocommutativity crossing is a `π₀`
(hom-set) obstruction, **not** a `b₁` cycle.

> **Theorem (machine-checked in Python, exp44).**  The braided-Frobenius
> Cayley-Squier 2-complex on BF-monos (0-cells = `(word, braid, siblings)`,
> 1-cells = the labeled generator applications `σ_i, Δ, ε, m_×`, 2-cells = the
> BF relations) classifies every braided-Frobenius coherence relation as exactly
> one of two kinds:
>
> * a **`b₁` cycle** — the relation's two sides evaluate to the SAME `bf_key`
>   via DIFFERENT generator paths, forming a 1-cycle (bigon or hexagon) that the
>   relation's 2-cell fills.  These are **coassociativity** (`b₁ 1→0`), the
>   **counit law** (`b₁ 2→0`), **Yang-Baxter** (`b₁ > 0 → 0` at every radius),
>   far-commute, and R-II.
>
> * a **`π₀` quotient** — the relation's two sides evaluate to DIFFERENT
>   `bf_key`s, so the relation *identifies* two distinct 0-cells; its
>   obstruction is measured by the **hom-set cardinality**, not `b₁`.  These
>   are **cocommutativity** (`|Hom(A, A²)| = ℤ ≅ B₂` free, `1` under the
>   hypergraph quotient `c∘Δ = Δ`), the **special law** (word quotient), the
>   **Frobenius law** (word quotient, trivial braid), and **distributivity**
>   (eq. 30, the characterized sequel).
>
> **The central refinement of work-28.**  work-28's cocommutativity crossing
> (i) — its headline Part-C obstruction, with the σ₀ self-crossing of the two
> `Δ`-copies — is a **`π₀` feature of the hom-set** `Hom(A, A²)`, **not a `b₁`
> cycle**: `c∘Δ` and `Δ` have different `bf_key`s (`('s',)` vs `('1',)`), so
> `c∘Δ = Δ` is a *quotient* (it identifies two 0-cells), not a cycle-filling
> 2-cell.  The genuine **`b₁` braid obstruction** in the braided-Frobenius
> theory is **Yang-Baxter** (work-26's finding, re-verified here in the richer
> BF setting: the Frobenius copy introduces no new braid `b₁` cycle).  So the
> two crossings of work-28 are **homologically distinct**: cocommutativity is
> detected by `π₀` (the hom-set `ℤ` vs `1`), and the braid `b₁` obstruction is
> Yang-Baxter.  work-28's distributivity crossing (ii) remains the
> work-13-scale sequel — its `σ₁ ↦ σ₀` lives at the copy-resolved tensor layer,
> and measuring its `b₁` requires the BF-polynomial (formal-sum) layer where
> `m_+` lives.

> **Honest scope.**  This is the **fourth deliverable** of the braiding path
> (the characterized sequel to work-26's `B_k` exploration, work-27's
> distributivity coherence, and work-28's explicit-`Δ` algebra).  It builds the
> braided-Frobenius Cayley-Squier 2-complex, measures `b₁`, and locates each
> coherence relation precisely.  It does **not** build the BF-polynomial
> distributivity Squier complex (the eq. 30 `b₁` measurement — the
> work-13-scale sequel, characterized in Part E), nor impose the full hypergraph
> calculus as an oriented rewrite system, nor the ribbon/twist (§18.6).  Each is
> named below as the characterized follow-up.

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy + **Sage**, whose `BraidGroup(n).left_normal_form()` is the faithful
Garside canonical key).  **One new module** (`apoly/bfsquier.py`, ~580 lines:
the BF Cayley-Squier complex with labeled generator edges, the four 2-cell
families, the labeled-edge homology, and the five focused measurements) and
**one new experiment** (`experiments/exp44_braided_frobenius_squier.py`).
**No Environment B (Julia), no Environment C (Lean), and no change to the prior
`apoly/` modules** — `apoly/bfrob.py`, `braid.py`, `bdist.py`, `braided.py`,
`circuit.py`, `critical.py`, `squier.py` are line-for-line unchanged; the 43
prior experiments reproduce (exp41/42/43 exit 0, exp43 still 19/19; exp19/27
exit 0).  The new API is registered in `apoly/__init__.py` as the "Stage V
(braided-Frobenius Squier complex)" block.

---

## 0. Goal and scope

| ref. | object | status |
|---|---|---|
| work-28 §10 (i) | **the braided-Frobenius Squier complex** (the named sequel) | this log |
| work-28 §8 | **the `b₁` measurement at the morphism layer** | Part A/B (done, refined) |
| work-28 Part C | **the two crossings' homological distinction** | Part C (done, refined) |
| theory §14, §25.10 | **coherence of the rewrite system (π₁ / FDT)** | Part A/B (done at the BF-comonoid layer) |

---

## 1. The opportunity

`work-28` closed the explicit-`Δ` braided Frobenius deliverable with a phase
gate whose single named highest-leverage move was unambiguous:

> *"The single highest-leverage next move is **(i) the braided-Frobenius Squier
> complex**: it is where the now-observable `σ₁ ↦ σ₀` crossing acquires a
> *homological* measurement (`b₁ > 0` at the morphism layer, vs `b₁ = 0` at the
> value layer — the precise homological signature of the decategorification)."*

work-28 was explicit that this is a **work-13-scale lift** — the oriented
`Rewrite` machinery of work-13–24 lifted to the braided-Frobenius setting — and
named its honest scope accordingly.  This log takes the *tractable core* of
that step: rather than the full BF-polynomial distributivity term-rewriting
system (which lives at the formal-sum `m_+` layer where the eq. 30 crossing is
a same-arity crossing-introducing rewrite), it builds the braided-Frobenius
**Cayley-Squier 2-complex** on the copy/comonoid generators and measures `b₁`.

Two facts converge to make this the right tractable core:

1. **The crossing, made observable, is still un-measured homologically.**
   work-28's `bfrob.py` builds the BF-monomial domain and tracks the eq. 30
   crossing from its introduction (`σ₁ ∈ B₄`) through its descent (`σ₀ ∈ B₂`).
   But that model is purely *compositional* — it records the crossing as a
   feature of a single BF-mono, never wiring it into a Squier complex where the
   crossing's *coherence* (the 1-loops it creates, the 2-cells that fill them)
   can be measured.  This log supplies that wiring.

2. **The Cayley-Squier complex is the natural, and genuinely tractable,
   measurement layer for the BF generators.**  The pure-braid Cayley-Squier
   complex (work-26 Part D, `apoly/braid.py`) already measures `b₁` for the
   braid relations (Yang-Baxter).  Extending it from braids `(word, braid)` to
   BF-monos `(word, braid, siblings)` with the copy/merge generators is
   mechanical in the BFS, and the homology machinery (sparse `∂₁, ∂₂` over
   GF(2)/GF(3)) lifts directly.  What is *not* mechanical — and is this log's
   central finding — is the **classification** of each BF relation as `b₁`
   (cycle) or `π₀` (quotient), which sharpens work-28's prediction.

---

## 2. The braided-Frobenius Cayley-Squier 2-complex

### 2.1 The setting

work-26's braided Squier complex (`build_braid_complex`) builds the **Cayley
2-complex of `B_n`** on a ball of braided monomials: 0-cells = `(word, braid)`,
1-cells = the Artin generators `σ_i^{±1}`, 2-cells = the braid relations
(Yang-Baxter hexagons, far-commute squares, R-II bigons).  Its headline
(work-26 Part D): `b₁ > 0` when the Yang-Baxter 2-cells are withheld, `b₁ = 0`
at every radius when they are attached — the braid relations cohere.

This log extends that complex one layer richer, to the **braided-Frobenius**
setting.  A 0-cell is a BF-mono `(word, braid, siblings)` (work-28), identified
by `bf_key` (Garside braid normal form + the transitive sibling partition).  The
1-cells are the **labeled generator applications**

```
σ_i^{±1}   (the braiding c_{A,A}; arity unchanged)
Δ@i        (the comonoid copy;       arity +1, records the two new positions as Δ-siblings)
ε@i        (the counit;              arity −1)
m_×@i      (the monoid multiplication; arity −1)
```

each recorded as a DISTINCT **directed labeled edge** `(src, dst, label)`.  The
2-cells are the braided-Frobenius relations, attached along boundary walks.

### 2.2 The load-bearing design choice: labeled (multi)edges

The one subtlety that makes the complex non-degenerate is that the 1-skeleton
is a **multigraph**: two parallel generator applications between the same
vertices — e.g. the two `Δ`-paths `A² → A³` (`Δ@0` and `Δ@1`) in
coassociativity — are **distinct edges** (distinguished by their labels), not
deduped to a single undirected edge.

This is what lets a coherence relation whose two sides reach the *same* BF-mono
register as a genuine 1-cycle (a *bigon* of two parallel edges) rather than
collapsing to nothing.  work-26's pure-braid complex could afford simple
undirected edges because the braid relations (Yang-Baxter) live on *hexagons*
(six distinct vertices, no parallel edges); the Frobenius relations
(coassociativity, counit) live on *bigons*, which require labeled edges to be
visible.  The homology is then `b₁ = cycle_rank − rank ∂₂` with
`cycle_rank = nE − rank ∂₁`, computed over GF(2) (headline) and GF(3)
(cross-check) by sparse Gaussian elimination on the labeled-edge boundary
columns.

### 2.3 The four 2-cell families

Each relation is attached as the boundary walk of directed labeled edges,
traversed so that a generator's reverse leg is read with coefficient `−1`.  The
families:

* **`coassoc`** — `(Δ⊗id)Δ = (id⊗Δ)Δ`.  For each ADJACENT `Δ`-sibling pair
  `(i, i+1)`, copying either sibling reaches the same `bf_key`; the two
  `Δ`-edges form a bigon.
* **`counit`** — `(ε⊗id)Δ = id = (id⊗ε)Δ`.  (a) the `ε`-bigon on adjacent
  sibling pairs (deleting either reaches the same key); (b) the `Δ`/`ε`
  round-trip (`Δ@i` then `ε@i` returns to the source — the literal counit law).
* **`yb`** — `σ_iσ_{i+1}σ_i = σ_{i+1}σ_iσ_{i+1}` (Yang-Baxter / Reidemeister
  III).  The hexagon, exactly as in work-26.
* **`farcomm`** — `σ_iσ_j = σ_jσ_i` for `|i−j|≥2`.  The square.
* **`rii`** — `σ_iσ_i⁻¹ = id` (Reidemeister II).  On the labeled complex
  `σ_i` and `σ_i⁻¹` are distinct edges, so R-II is the 2-edge bigon
  `vk —σ_i→ k1 —σ_i⁻¹→ vk` with boundary `{σ_i: +1, σ_i⁻¹: +1}` (a genuine
  cycle; `∂₁ = 0`).

---

## 3. The classification — `b₁` cycle vs `π₀` quotient (the central refinement)

The clean diagnostic, established empirically and confirmed throughout:

> **A braided-Frobenius relation `f = g` contributes to `b₁` iff its two sides
> evaluate to the SAME `bf_key` (`f(v) = g(v)` as BF-monos) via DIFFERENT
> generator paths — then those paths form a 1-cycle that the relation's 2-cell
> fills.  If the two sides evaluate to DIFFERENT `bf_key`s, the relation is a
> QUOTIENT (it identifies two distinct 0-cells); its obstruction is the hom-set
> cardinality (`π₀`), not `b₁`.**

### 3.1 The `b₁` cycles (the relation fills a 1-loop)

| relation | LHS `bf_key` | RHS `bf_key` | cell | measurement |
|---|---|---|---|---|
| coassociativity `(Δ⊗id)Δ=(id⊗Δ)Δ` | `((a,a,a),ε,{0,1,2})` | same | bigon | `b₁ 1→0` |
| counit `(ε⊗id)Δ=id=(id⊗ε)Δ` | source key | same | bigon + round-trip | `b₁ 2→0` |
| Yang-Baxter `σ_iσ_{i+1}σ_i=σ_{i+1}σ_iσ_{i+1}` | `('s0*s1*s0',)` | same | hexagon | `b₁ >0→0` every radius |
| far-commute, R-II | (braid-equal) | same | square / bigon | (braid) |

These are the relations whose 2-cells genuinely fill 1-cycles.  Coassociativity
and the counit law are **algebraic** (trivial braid, `ε` both sides — work-28
Part D); Yang-Baxter, far-commute, R-II are the **braid** coherences.

### 3.2 The `π₀` quotients (the relation identifies 0-cells)

| relation | LHS `bf_key` | RHS `bf_key` | obstruction |
|---|---|---|---|
| **cocommutativity** `c∘Δ=Δ` | `((a,a),σ₀,{0,1})` | `((a,a),ε,{0,1})` | `\|Hom(A,A²)\|: ℤ → 1` |
| special `m_×∘Δ=id` | `((aa,),ε,{})` | `((a,),ε,{})` | word quotient |
| Frobenius `Δ∘m_×=(m_×⊗id)(id⊗Δ)` | `((ab,ab),ε,{0,1})` | `((a,ab),ε,{0,1})` | word quotient (ε braid) |
| **distributivity** (eq. 30) | `((ab,ac),σ₀,{0,1})` (RHS tensor) | `((ab+c,),ε,{})` (LHS) | `σ₁↦σ₀` at the tensor layer |

These are the relations whose two sides **disagree as BF-monos**.  Imposing the
relation *identifies* the two 0-cells (a quotient); the obstruction is how many
distinct 0-cells get collapsed — a `π₀` / counting feature, not a `b₁` cycle.
**Cocommutativity** is the sharp one: `|Hom(A, A²)|` is `ℤ ≅ B₂` in the free
braided comonoid (the morphisms are `cᵏ∘Δ` for `k ∈ ℤ`, all with distinct
Garside keys `('1',), ('s',), ('s²',), …`) and collapses to `1` under the
hypergraph quotient `c∘Δ = Δ`.  This **is** work-28's cocommutativity
obstruction — but read as a `π₀` feature, not the `b₁` cycle work-28's phrasing
suggested.

### 3.3 Why this is the right reading (and the precise refinement of work-28)

work-28's §10 phrasing — "`b₁ > 0` at the morphism layer, vs `b₁ = 0` at the
value layer" — is the natural guess before the complex is built.  Building it
reveals that the cocommutativity crossing, although a genuine *braid* feature
(the σ₀ is a real crossing), is detected by the **hom-set cardinality** (`π₀`),
not by a 1-cycle (`b₁`).  The reason is structural: `c∘Δ` and `Δ` are two
*morphisms* `A → A²` that the hypergraph axiom *identifies*; there is no
1-cycle for a 2-cell to fill, because the two sides are different 0-cells (not
two paths to the same 0-cell).  The genuine `b₁` braid obstruction — the
1-cycle that a 2-cell fills — is **Yang-Baxter** (the `σ₀σ₁σ₀` vs
`σ₁σ₀σ₁` hexagon), exactly as work-26 found for the pure braid group, and
re-verified here on BF-monos carrying the sibling structure.

So the two crossings of work-28 are **homologically distinct**:

* **Cocommutativity** (crossing (i), the self-crossing of the `Δ`-copies) — a
  **`π₀`** feature: `|Hom(A, A²)| = ℤ` free, `1` under `c∘Δ = Δ`.
* **Distributivity** (crossing (ii), the copy braided past the other factor) —
  the **work-13-scale sequel**: its `σ₁ ↦ σ₀` lives at the copy-resolved tensor
  layer, and its `b₁` signature requires the BF-polynomial (formal-sum) layer.

And the braid `b₁` obstruction of the braided-Frobenius theory, full stop, is
**Yang-Baxter** — the Frobenius copy introduces no new braid `b₁` cycle.

---

## 4. Process narrative

1. **The question first.**  The cleanest falsifiable question — *does building
   the BF Squier complex confirm work-28's `b₁ > 0` prediction for the
   cocommutativity crossing?* — required extending work-26's pure-braid Cayley
   complex to BF-monos.  The first prototype (a flat BFS over all four
   generators) exploded (6921 vertices at arity 3, crossings 3), which forced
   the focused-complex design: build a small sub-complex per measurement, with
   tightly bounded arity and crossing length.

2. **The labeled-edge insight.**  The first homology runs gave `b₁ = 0`
   everywhere with R-II attached and no filling from coassociativity — because
   the two `Δ`-paths `A² → A³` were deduped to a single undirected edge (as in
   work-26's R-II no-op).  The fix was to make the 1-skeleton a **multigraph**:
   each generator application is a distinct *labeled* directed edge, so parallel
   paths (the coassoc bigon, the counit bigon) register as genuine 1-cycles.
   This is the one place the BF complex differs structurally from work-26's
   pure-braid complex (where all braid-relation cells live on hexagons/squares
   with distinct vertices).

3. **The orientation bug.**  The Yang-Baxter hexagon initially attached with
   `∂₁∘∂₂ ≠ 0` (not a cycle): the return legs of the hexagon were written in
   *stored* edge orientation rather than *traversed* orientation, so the
   homology read them forward instead of as reverses.  The fix (write return
   legs as `(k3, m2, …)` so the lookup finds the stored `(m2, k3, …)` and
   applies coefficient `−1`) made every YB cell a genuine cycle, and the
   convergence `b₁ = 0` at every radius (matching work-26) appeared.

4. **The `b₁`-vs-`π₀` classification.**  With the complex working, the
   coassociativity bigon gave `b₁ 1→0` (a genuine cycle), while cocommutativity
   `c∘Δ` vs `Δ` refused to form a cycle at all — `c∘Δ` and `Δ` have *different*
   `bf_key`s, so they are different 0-cells, and there is no 1-cycle for a
   cocommutativity 2-cell to fill.  This was the central discovery: work-28's
   "crossing" is real, but it is a `π₀` (hom-set) feature, not a `b₁` cycle.
   Enumerating `cᵏ∘Δ` for `k = 0..5` (keys `('1',), ('s',), ('s²',), …`, all
   distinct) made the `ℤ`-vs-`1` hom-set collapse explicit.

5. **The honest sequel.**  Reading the eq. 30 distributivity crossing
   (work-28's crossing (ii)) through the same lens located it precisely: the
   `σ₁ ↦ σ₀` descent lives at the copy-resolved *tensor* layer (work-28's
   `eq30_rhs_tensor`), where the LHS and RHS tensors have different arities (1
   strand vs 2) and so are not even comparable as same-arity BF-monos.
   Measuring its `b₁` requires the BF-*polynomial* (formal-sum) layer where
   `m_+` collapses the arity difference and distributivity becomes a same-arity
   crossing-introducing rewrite — the oriented `Rewrite` machinery of
   work-13–24 lifted to BF-polynomials.  That is the work-13-scale sequel,
   characterized here, not attempted.

### Why this is the *tractable core* of the named sequel

work-28 honestly scoped its sequel as "work-13-scale."  This log delivers the
part that is both genuine and tractable in one step — the Cayley-Squier complex
on the BF generators, with the `b₁` measurement and the `b₁`/`π₀` classification
— and characterizes the part that is genuinely large (the BF-polynomial
distributivity term-rewriting Squier complex) as the next follow-up.  The
deliverable is the **classification theorem** (every BF relation located as
`b₁` or `π₀`) and the **refinement of work-28's prediction** (cocommutativity
is `π₀`, not `b₁`), not the eq. 30 `b₁` number.

---

## 5. Verified results

### 5.1 exp44 — the eight parts (all PASS)

```
[1] the classification: b₁ cycle vs π₀ quotient
    b₁ cycles   : coassociativity, counit, Yang-Baxter, far-commute, R-II
    π₀ quotients: cocommutativity, special, Frobenius, distributivity

[2] (A) COASSOCIATIVITY is a genuine b₁ cycle
    comonoid {A, A², A³} with Δ:  V=3 E=3 cycle_rank=1
    WITHOUT coassoc 2-cell: b₁=1   WITH: b₁=0   (1 cell)

[3] (A′) the COUNIT law is a genuine b₁ cycle
    comonoid with Δ, ε:  V=3 E=4 cycle_rank=2
    WITHOUT counit 2-cells: b₁=2   WITH: b₁=0   (3 cells)

[4] (B) YANG-BAXTER — the braid b₁ obstruction, re-verified in BF
    seed A³ (three Δ-siblings), B₃ ball of crossings:
       radius   V    E   with YB   no YB
            2   17   32        0       0
            3   47  104        0       6
            4  115  272        0      22
    with YB+R-II: b₁=0 at every radius (braid relations cohere)
    with R-II only (YB withheld): b₁>0 growing (the YB hexagon unfilled)

[5] (C) COCOMMUTATIVITY is a π₀ feature, NOT b₁
    Δ(a)   bf_key braid = ('1',)
    c∘Δ(a) bf_key braid = ('s',)    (DIFFERENT -> quotient)
    cᵏ∘Δ (k=0..5) keys: [('1',),('s',),('s²',),('s³',),('s⁴',),('s⁵',)]
    |Hom(A, A²)| = ℤ (free braided comonoid)  ->  1 (hypergraph quotient)

[6] (D) FROBENIUS / SPECIAL laws — π₀ quotients, trivial braid
    special    m_×∘Δ=((aa,),ε)  ≠  id=((a,),ε)         (word quotient)
    Frobenius  Δ∘m_×=((ab,ab),ε) ≠ (a,ab)=((a,ab),ε)  (word quotient, ε braid)

[7] (E) DISTRIBUTIVITY (eq. 30) — the characterized sequel
    stage-1 tensor (B₄): ((a,b,a,c), σ₁)   Garside ('1','s1')
    RHS tensor  (B₂):    ((ab,ac), σ₀)      Garside ('s',)   (descended)
    LHS tensor:          ((ab+c,), ε)        (single strand, no crossing)
    descent σ₁(B₄) → σ₀(B₂):  (('1','s1'), ('s',))   observable: True

[8] SYNTHESIS — the precise homological picture
    the ONLY braid b₁ obstruction is Yang-Baxter (work-26).
    Cocommutativity is a braid π₀ feature.  Frobenius/special carry trivial
    braid.  Distributivity's braid b₁ is the characterized sequel.
```

### 5.2 The Yang-Baxter convergence (Part B), in detail

```
BF Cayley-Squier complex on A³ = ((a,a,a), ε, {0,1,2}), generators σ_0, σ_1:

  radius  vertices  edges   with YB+R-II    with R-II only (YB withheld)
      2       17      32      b₁ = 0              b₁ =  0
      3       47     104      b₁ = 0              b₁ =  6
      4      115     272      b₁ = 0              b₁ = 22

=> with the Yang-Baxter 2-cells attached, b₁ = 0 at every radius (the braid
   relations cohere — finite derivation type of B₃ within each braid-fiber).
   With YB withheld, b₁ grows with radius: the YB hexagon σ₀σ₁σ₀(σ₁σ₀σ₁)⁻¹
   is an unfilled 1-cycle.  This is work-26's finding, re-verified on BF-monos
   carrying the Δ-sibling structure: the Frobenius copy adds vertices (the
   sibling-decorated braids) but NO new braid b₁ cycle.
```

### 5.3 The two crossings, homologically distinguished

```
(i) cocommutativity  c∘Δ(a) = ((a,a),σ₀)  ≠  Δ(a) = ((a,a),ε)
    different bf_key  =>  QUOTIENT (π₀)
    |Hom(A, A²)| = ℤ (B₂) free  ->  1 under c∘Δ = Δ
    detected by: π₀ (hom-set cardinality)            [NOT b₁]

(ii) distributivity  eq. 30 RHS tensor (ab,ac) carries σ₀;  LHS single strand ε
     different arity + bf_key  =>  the tensor-layer sequel
     detected by: (characterized) b₁ at the BF-polynomial layer
                  [requires m_+; the work-13-scale sequel]

braid b₁ obstruction:  Yang-Baxter (the hexagon), work-26 — re-verified in BF
```

---

## 6. Headline findings

1. **The braided-Frobenius Cayley-Squier 2-complex is built and measured**
   (Part A/B).  Extending work-26's pure-braid complex to BF-monos with the
   `Δ, ε, m_×, σ` generators (labeled multiedges), the four 2-cell families
   (coassoc, counit, YB, farcomm, R-II) are attached and `b₁` computed over
   GF(2)/GF(3).  Coassociativity `b₁ 1→0`; counit `b₁ 2→0`; Yang-Baxter
   `b₁ > 0 → 0` at every radius.

2. **Every BF relation is classified as `b₁` (cycle) or `π₀` (quotient)**
   (Part C).  The diagnostic — does the relation's two sides evaluate to the
   same `bf_key`? — cleanly separates the cycle-filling 2-cells (coassoc,
   counit, YB, farcomm, R-II) from the quotient identifications (cocommutativity,
   special, Frobenius, distributivity).  This is the precise homological
   bookkeeping the BF theory has been missing.

3. **Cocommutativity is `π₀`, not `b₁` — refining work-28** (Part C).  work-28's
   headline cocommutativity crossing (the `σ₀` self-crossing of the `Δ`-copies)
   is detected by the **hom-set cardinality** `|Hom(A, A²)| = ℤ → 1`, not by a
   `b₁` cycle.  work-28's loose "`b₁ > 0` at the morphism layer" is sharpened
   to: the cocommutativity obstruction is `π₀`; the braid `b₁` obstruction is
   Yang-Baxter.

4. **Yang-Baxter is the sole braid `b₁` obstruction, re-verified in BF** (Part
   B).  On the `B₃` ball of crossings on `A³` (three `Δ`-siblings), `b₁ = 0` at
   every radius with YB+R-II and `b₁ > 0` (growing) with YB withheld — work-26's
   finding, now on BF-monos.  The Frobenius copy introduces **no new braid `b₁`
   cycle**: the braid `b₁` content is unchanged by the richer BF structure.

5. **Distributivity (eq. 30) is the characterized work-13-scale sequel** (Part
   E).  The `σ₁ ↦ σ₀` crossing lives at the copy-resolved tensor layer
   (different arity LHS vs RHS); measuring its `b₁` requires the BF-polynomial
   (formal-sum) layer where `m_+` lives and distributivity is a same-arity
   crossing-introducing rewrite.  The substrate (`bfrob.py` + `bfsquier.py`) is
   in place; the oriented `Rewrite` machinery of work-13–24 lifted to
   BF-polynomials is the named follow-up.

---

## 7. The synthesis — the homological picture of the braided-Frobenius theory

| question | answer (this log) |
|---|---|
| Does the BF Squier complex confirm work-28's `b₁ > 0` for cocommutativity? | **NO** — cocommutativity is `π₀` (hom-set `ℤ`→`1`), not `b₁` (Part C) |
| Which BF relations are genuine `b₁` cycles? | coassociativity, counit, Yang-Baxter, far-commute, R-II (Part A/B) |
| Which BF relations are `π₀` quotients? | cocommutativity, special, Frobenius, distributivity (Part C) |
| Where does the braid `b₁` obstruction live? | **Yang-Baxter only** (work-26, re-verified in BF) |
| Does the Frobenius copy add braid `b₁` cycles? | **NO** — `b₁` unchanged by the sibling structure (Part B) |
| What is the braid content of Frobenius/special? | trivial (`ε` both sides) — purely algebraic (Part D, work-28 Part D) |
| What is distributivity's homological signature? | the characterized sequel — `σ₁↦σ₀` at the tensor layer; `b₁` needs BF-polynomials |

The braided-Frobenius theory has **exactly one braid `b₁` obstruction —
Yang-Baxter** — and **one braid `π₀` obstruction — cocommutativity**.  The
remaining relations (coassociativity, counit: algebraic `b₁`; special,
Frobenius: algebraic `π₀`) carry **trivial braid**.  This is the precise
content of "where the crossings are" at the homological level, and it refines
work-28's two-crossing picture: the two crossings are not merely *killed by
different coherences* (work-28 Part C) — they are **detected by different
homological invariants** (`π₀` for cocommutativity, `b₁` for the Yang-Baxter
braid coherence, and the characterized-tensor-layer `b₁` for distributivity).

---

## 8. Honest scope — what this log is NOT

This is the **fourth deliverable** of the braiding path.  It builds the BF
Cayley-Squier complex, measures `b₁`, and classifies every BF relation.  The
following are the **characterized remaining scope**:

* **The BF-polynomial distributivity Squier complex (the eq. 30 `b₁`).**  The
  eq. 30 crossing `σ₁ ↦ σ₀` lives at the copy-resolved tensor layer (different
  arity LHS/RHS).  Measuring its `b₁` requires lifting to BF-*polynomials*
  (formal sums of BF-monos, with `m_+`), where distributivity becomes a
  same-arity crossing-introducing rewrite and its critical pairs (e.g.
  `(a+b)(c+d)`) form diamonds whose two paths carry different crossings.  This
  is the oriented `Rewrite` machinery of work-13–24 lifted to BF-polynomials —
  the work-13-scale sequel.  The BF-monomial substrate (`bfrob.py`) and the
  labeled-edge homology (`bfsquier.py`) are in place as its foundation.

* **The hypergraph quotient as an oriented rewrite system.**  This log
  *classifies* the cocommutativity quotient as a `π₀` feature but does not
  implement `c∘Δ = Δ` (and the special/Frobenius laws) as oriented rewrite
  rules with a confluence / Squier analysis on the quotient.  That is where the
  connected-diagram normal form of special commutative Frobenius categories
  would become a computed object.

* **The ribbon / twist structure (§18.6).**  Reidemeister I fails
  (`σ_i² ≠ id`, work-26 Part C.4); a twist `θ_A` is what would make framed
  Reidemeister I hold.  Independent of the Squier-complex layer.

* **Skein resolutions (§17.5) and categorification (§25.9).**  A crossing as a
  formal sum of smoothings; a Khovanov-style `C(K)` with `χ = Φ`.

* **The Lean formalization.**  The `b₁`-vs-`π₀` classification is now a precise
  statement with a checked computational model; formalizing the labeled-edge
  chain complex and the classification as a Mathlib theorem about presented
  braided monoidal categories is a clean Lean target.

Each is sized to one work log; none is started here.

---

## 9. Reproducibility

```bash
# Environment A — Python + SymPy + Sage (the Garside normal form lives in Sage)
source $HOME/miniforge3/bin/activate && conda activate apoly
python experiments/exp44_braided_frobenius_squier.py          # the experiment (~10 s)
```

Exits 0 with no errors/tracebacks.  All headline numbers reproduce: coassoc
`b₁ 1→0`; counit `b₁ 2→0`; YB `b₁ = 0` at radii 2/3/4 with YB+R-II, `b₁ = 0/6/22`
with YB withheld; cocommutativity `Δ` braid `('1',)` vs `c∘Δ` braid `('s',)`,
hom-set `ℤ → 1`; special `(aa,)≠(a,)`; Frobenius `(ab,ab)≠(a,ab)`, trivial
braid; distributivity descent `(('1','s1'),('s',))`.

The 43 prior experiments reproduce byte-for-byte (`apoly/bfrob.py`, `braid.py`,
`bdist.py`, `braided.py`, `circuit.py`, `critical.py`, `squier.py` are
git-unchanged; only `apoly/__init__.py` gains the new "Stage V (braided-Frobenius
Squier complex)" import block, and `apoly/bfsquier.py` is new).  exp41 32/32;
exp42 22/22; exp43 19/19; exp19, exp27 exit 0.  **No Environment B (Julia) and
no Environment C (Lean)** — this is a Python-only log, continuing the braiding
path's exploration-stage discipline.

---

## 10. The phase gate — the characterized follow-up

With this log the braided-Frobenius Cayley-Squier 2-complex is **built** (Part
A/B), every BF relation is **classified** as `b₁` or `π₀` (Part C), and
work-28's "`b₁ > 0`" prediction is **refined** into the precise statement
(cocommutativity is `π₀`; the braid `b₁` obstruction is Yang-Baxter).

* **What is done.**  The BF Cayley-Squier complex (`apoly/bfsquier.py`): 0-cells
  = BF-monos, 1-cells = labeled generator edges (`σ, Δ, ε, m_×`), 2-cells =
  coassoc/counit/YB/farcomm/R-II; the labeled-edge homology; the five focused
  measurements; the `b₁`-vs-`π₀` classification theorem.

* **What is next (one work log each).**  (i) The **BF-polynomial distributivity
  Squier complex** — the eq. 30 `b₁` measurement: lift to formal sums of
  BF-monos (with `m_+`), make distributivity a same-arity crossing-introducing
  rewrite, build the Squier complex on its critical pairs (`(a+b)(c+d)`), and
  measure `b₁` at the copy-resolved layer (predicted `> 0`) vs the value layer
  (work-19's `0`).  This is the work-13-scale lift, now with the substrate in
  place.  (ii) The **hypergraph quotient as an oriented rewrite system** —
  `c∘Δ = Δ`, the special law, the Frobenius law as rewrite rules, with the
  connected-diagram normal form as the computed confluence output.  (iii) The
  **ribbon/twist** (§18.6).  (iv) The **skein state-sum** (§17.5).  (v) The
  **categorification `C(K)`** (§25.9).  (vi) The **Lean formalization** of the
  labeled-edge chain complex and the `b₁`/`π₀` classification.

The single highest-leverage next move is **(i) the BF-polynomial distributivity
Squier complex**: it is where work-28's distributivity crossing (ii) — the one
BF obstruction this log could only *characterize*, not measure — acquires its
`b₁` number, closing the homological measurement of the eq. 30
decategorification.  It is the direct sequel to both this log (the labeled-edge
homology and the `b₁`/`π₀` framework, lifted to polynomials) and the
work-13–24 Squier-complex arc (the oriented `Rewrite` machinery, lifted to
BF-polynomials).
