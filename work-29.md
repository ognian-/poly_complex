# Work log — the braided-Frobenius Squier complex: locating the braid
# obstructions homologically (theory-1.md §14, §16, §18.4 eq. 30, §25.10;
# audit-1.md §7(5); the characterized sequel to work-28, executing its §10
# named "single highest-leverage next move — the braided-Frobenius Squier
# complex")

> **Audit-2 correction (work 39).**  This complex inherits work 28's invalid
> generatorwise arity reindexing, so its `BF` keys and same-key/different-key
> obstruction classes are presentation-dependent diagnostics, not invariants
> of a braided PROP.  Moreover `b1` changes after relations are attached and
> cannot intrinsically classify a relation as a `pi0`- versus `b1`-law.  The
> finite matrices remain reproducible historical data only.

This log executes the single highest-leverage next move named by `work-28`
§10 — the **braided-Frobenius Squier complex** — and is the direct sequel to
work-28's explicit-`Δ` word prototype.  It builds a finite labeled complex
from the BF tuples and measures its matrices.  Because work 28's delete/merge
maps fail braid equivalence, this is a presentation-dependent historical
complex, not the Cayley-Squier complex of a braided Frobenius PROP.

> **Corrected status (the exp44 matrices remain reproducible).**  The
> historical BF-tuple graph partitions its selected relations into two kinds:
>
> * a **stored-key cycle** — the relation's two paths have the SAME `bf_key`
>   via DIFFERENT generator paths, forming a 1-cycle (bigon or hexagon) that the
>   relation's 2-cell fills.  These are **coassociativity** (`b₁ 1→0`), the
>   **counit law** (`b₁ 2→0`), **Yang-Baxter** (`b₁ > 0 → 0` in the tested balls),
>   far-commute, and R-II.
>
> * a **stored-key separation** — the relation's two paths have DIFFERENT
>   `bf_key`s, so the relation *identifies* two distinct 0-cells; its
>   separation is visible in this graph, not an intrinsic hom-set invariant.  These
>   are **cocommutativity** (historically labeled `|Hom(A, A²)| = ℤ → 1`
>   under `c∘Δ = Δ`), the **special law** (word quotient), the
>   **Frobenius law** (word quotient, trivial braid), and **distributivity**
>   (eq. 30, the characterized sequel).
>
> The numerical cycle ranks and boundary-matrix ranks describe this chosen
> finite presentation.  They do not classify braided-Frobenius coherence:
> `bf_key` is presentation-dependent after unsafe arity changes, and `b₁`
> also changes with the attached relation set.  In particular, the historical
> discussion below that calls one law "`π₀`" and another "`b₁`" is not an
> intrinsic dichotomy.
>
> **Historical interpretation.**  In this graph, `c∘Δ` and `Δ` have different
> stored keys, while the fixed-arity Yang–Baxter paths form a cycle.  Those
> are reproducible graph facts.  Calling the first intrinsically "`π₀`" and
> the second the unique "`b₁` obstruction" of braided-Frobenius theory goes
> beyond the model and is withdrawn.  work-28's distributivity word output remains the
> work-13-scale sequel — its `σ₁ ↦ σ₀` lives at the copy-resolved tensor layer,
> and measuring its `b₁` requires the BF-polynomial (formal-sum) layer where
> `m_+` lives, after a typed semantics is supplied.

> **Honest scope.**  This is the **fourth deliverable** of the braiding path
> (the characterized sequel to work-26's `B_k` exploration, work-27's
> distributivity coherence, and work-28's explicit-`Δ` algebra).  It builds the
> historical BF-tuple complex and measures its finite matrices.  It does
> **not** define a categorical invariant or build the BF-polynomial
> distributivity Squier complex (the eq. 30 `b₁` measurement — the
> work-13-scale sequel, characterized in Part E), nor impose the full hypergraph
> calculus as an oriented rewrite system, nor the ribbon/twist (§18.6).  Each is
> named below as the characterized follow-up.

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy + **Sage**, whose `BraidGroup(n).left_normal_form()` is faithful at
fixed arity).  **One new module** (`apoly/bfsquier.py`, ~580 lines:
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

That quoted prediction is now withdrawn pending typed semantics.

work-28 was explicit that this is a **work-13-scale lift** — the oriented
`Rewrite` machinery of work-13–24 lifted to the braided-Frobenius setting — and
named its honest scope accordingly.  This log takes the *tractable core* of
that step: rather than the full BF-polynomial distributivity term-rewriting
system (which lives at the formal-sum `m_+` layer where the eq. 30 crossing is
a same-arity crossing-introducing rewrite), it builds the braided-Frobenius
**Cayley-Squier 2-complex** on the copy/comonoid generators and measures `b₁`.

Two facts converge to make this the right tractable core:

1. **The historical crossing path was still unmeasured.**  work-28's
   `bfrob.py` tracks one eq. 30 spelling from `σ₁ ∈ B₄` to an unsafe
   word-map output `σ₀ ∈ B₂`.
   But that model is purely *compositional* — it records the crossing as a
   feature of a single BF-mono, never wiring it into a Squier complex where the
   crossing's *coherence* (the 1-loops it creates, the 2-cells that fill them)
   can be measured.  This log supplies that wiring.

2. **A finite labeled complex is a tractable historical diagnostic.**  The pure-braid Cayley-Squier
   complex (work-26 Part D, `apoly/braid.py`) already measures `b₁` for the
   braid relations (Yang-Baxter).  Extending it from braids `(word, braid)` to
   BF-monos `(word, braid, siblings)` with the copy/merge generators is
   mechanical in the BFS, and the homology machinery (sparse `∂₁, ∂₂` over
   GF(2)/GF(3)) lifts directly.  What is *not* mechanical — and is this log's
   historical analysis grouped each BF relation by whether selected paths
   had the same stored key.  This grouping is not categorical classification.

---

## 2. The braided-Frobenius Cayley-Squier 2-complex

### 2.1 The setting

work-26's braided Squier complex (`build_braid_complex`) builds the **Cayley
2-complex of `B_n`** on a ball of braided monomials: 0-cells = `(word, braid)`,
1-cells = the Artin generators `σ_i^{±1}`, 2-cells = the braid relations
(Yang-Baxter hexagons, far-commute squares, R-II bigons).  Its headline
(work-26 Part D): `b₁ > 0` when the Yang-Baxter 2-cells are withheld and
`b₁ = 0` in the tested finite balls when they are attached.

This log historically extends that data structure to BF tuples.  A 0-cell is
`(word, braid, siblings)` (work-28), identified by a stored `bf_key`.  Garside
normalization is faithful only for its fixed-arity braid component; a key
reached through unsafe arity maps is presentation-dependent.  The
1-cells are the **labeled generator applications**

```
σ_i^{±1}   (the braiding c_{A,A}; arity unchanged)
Δ@i        (the comonoid copy;       arity +1, records the two new positions as Δ-siblings)
ε@i        (the counit;              arity −1)
m_×@i      (the monoid multiplication; arity −1)
```

each recorded as a DISTINCT **directed labeled edge** `(src, dst, label)`.  The
2-cells are selected purported relations, attached along boundary walks in
this historical graph.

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

## 3. Historical stored-key grouping — not an invariant classification

The experiment used the following diagnostic inside its chosen finite graph:

> **Historical rule used by exp44.**  A selected pair contributes a cycle iff its two sides
> evaluate to the SAME `bf_key` (`f(v) = g(v)` as BF-monos) via DIFFERENT
> generator paths — then those paths form a 1-cycle that the relation's 2-cell
> fills.  If the two sides evaluate to DIFFERENT `bf_key`s, the relation is a
> stored-key separation in this graph.  This is a graph construction rule,
> not an intrinsic `π₀`/`b₁` theorem for braided-Frobenius relations.

### 3.1 Stored-key cycles in the historical graph

| relation | LHS `bf_key` | RHS `bf_key` | cell | measurement |
|---|---|---|---|---|
| coassociativity `(Δ⊗id)Δ=(id⊗Δ)Δ` | `((a,a,a),ε,{0,1,2})` | same | bigon | `b₁ 1→0` |
| counit `(ε⊗id)Δ=id=(id⊗ε)Δ` | source key | same | bigon + round-trip | `b₁ 2→0` |
| Yang-Baxter `σ_iσ_{i+1}σ_i=σ_{i+1}σ_iσ_{i+1}` | `('s0*s1*s0',)` | same | hexagon | `b₁ >0→0` in tested balls |
| far-commute, R-II | (braid-equal) | same | square / bigon | (braid) |

These selected cells fill cycles in the constructed graph.  Coassociativity
and the counit law are **algebraic** (trivial braid, `ε` both sides — work-28
Part D); Yang-Baxter, far-commute, R-II are the **braid** coherences.

### 3.2 Stored-key separations in the historical graph

| relation | LHS `bf_key` | RHS `bf_key` | historical label |
|---|---|---|---|
| **cocommutativity** `c∘Δ=Δ` | `((a,a),σ₀,{0,1})` | `((a,a),ε,{0,1})` | `\|Hom(A,A²)\|: ℤ → 1` |
| special `m_×∘Δ=id` | `((aa,),ε,{})` | `((a,),ε,{})` | word quotient |
| Frobenius `Δ∘m_×=(m_×⊗id)(id⊗Δ)` | `((ab,ab),ε,{0,1})` | `((a,ab),ε,{0,1})` | word quotient (ε braid) |
| **distributivity** (eq. 30) | `((ab,ac),σ₀,{0,1})` (RHS tensor) | `((ab+c,),ε,{})` (LHS) | `σ₁↦σ₀` at the tensor layer |

These are pairs whose selected outputs have unequal stored keys.  In this
presentation, imposing the relation identifies two graph vertices; this does
not compute an intrinsic hom-set invariant.  For the fixed-arity family
`cᵏ∘Δ`, the distinct Garside keys `('1',), ('s',), ('s²',), …` are valid
data.  Interpreting every other row categorically requires a typed semantics.

### 3.3 Audit correction to the original reading

The experiment establishes only facts about its constructed graph.  The
fixed-arity Yang–Baxter hexagon is sound.  The claimed intrinsic split between
"`π₀` laws" and "`b₁` laws" is withdrawn: `b₁` depends on which relations
are attached, and unsafe arity maps make the BF vertices presentation-
dependent.  A typed braided PROP is required before any homological
classification of cocommutativity, Frobenius, counit, or distributivity.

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
   reported `b₁ = 0` in the tested balls (matching work-26) appeared.

4. **The historical stored-key grouping.**  In the constructed graph, the
   coassociativity bigon gave `b₁ 1→0` (a genuine cycle), while cocommutativity
   `c∘Δ` vs `Δ` refused to form a cycle at all — `c∘Δ` and `Δ` have *different*
   `bf_key`s, so they are different 0-cells, and there is no 1-cycle for a
   cocommutativity 2-cell to fill.  This is a feature of the chosen graph,
   not an intrinsic `π₀`-versus-`b₁` discovery.
   Enumerating `cᵏ∘Δ` for `k = 0..5` gives distinct fixed-arity Garside
   keys; that sequence remains valid data.

5. **The corrective sequel.**  The eq. 30 word path uses work-28's unsafe
   `σ₁ ↦ σ₀` routine at the copy-resolved *tensor* layer
   (`eq30_rhs_tensor`), where the LHS and RHS tensors have different arities (1
   strand vs 2) and so are not even comparable as same-arity BF-monos.
   Measuring its `b₁` requires the BF-*polynomial* (formal-sum) layer where
   `m_+` collapses the arity difference and distributivity becomes a same-arity
   crossing-introducing rewrite — the oriented `Rewrite` machinery of
   work-13–24 lifted to BF-polynomials.  That is the work-13-scale sequel,
   characterized here, not attempted.  It must begin with typed semantics.

### Why this is the *tractable core* of the named sequel

work-28 honestly scoped its sequel as "work-13-scale."  This historical
computation produced a finite labeled complex and its `b₁` matrices.  It also
exposed a useful question for a future typed model.  A valid BF-polynomial
term-rewriting Squier complex remains future work.  The former classification
theorem is withdrawn; the finite matrices are reproducible data.

---

## 5. Verified results

### 5.1 exp44 — historical finite-graph checks (all PASS)

The labels below are corrected descriptions of the reproducible outputs;
they are not claims about an intrinsic braided PROP.

```
[1] stored-key grouping in the historical graph
    cycle rows     : coassociativity, counit, Yang-Baxter, far-commute, R-II
    separated rows : cocommutativity, special, Frobenius, distributivity

[2] (A) selected coassociativity paths form a cycle in this graph
    comonoid {A, A², A³} with Δ:  V=3 E=3 cycle_rank=1
    WITHOUT coassoc 2-cell: b₁=1   WITH: b₁=0   (1 cell)

[3] (A′) selected counit paths form cycles in this graph
    comonoid with Δ, ε:  V=3 E=4 cycle_rank=2
    WITHOUT counit 2-cells: b₁=2   WITH: b₁=0   (3 cells)

[4] (B) YANG-BAXTER — fixed-arity braid cycle
    seed A³ (three Δ-siblings), B₃ ball of crossings:
       radius   V    E   with YB   no YB
            2   17   32        0       0
            3   47  104        0       6
            4  115  272        0      22
    with YB+R-II: b₁=0 in the tested finite balls
    with R-II only (YB withheld): b₁>0 growing (the YB hexagon unfilled)

[5] (C) COCOMMUTATIVITY examples have different stored keys
    Δ(a)   bf_key braid = ('1',)
    c∘Δ(a) bf_key braid = ('s',)    (DIFFERENT -> quotient)
    cᵏ∘Δ (k=0..5) keys: [('1',),('s',),('s²',),('s³',),('s⁴',),('s⁵',)]
    fixed-arity family cᵏ∘Δ has distinct keys; quotient would identify them

[6] (D) selected FROBENIUS / SPECIAL paths have separated keys
    special    m_×∘Δ=((aa,),ε)  ≠  id=((a,),ε)         (word quotient)
    Frobenius  Δ∘m_×=((ab,ab),ε) ≠ (a,ab)=((a,ab),ε)  (word quotient, ε braid)

[7] (E) DISTRIBUTIVITY (eq. 30) — the characterized sequel
    stage-1 tensor (B₄): ((a,b,a,c), σ₁)   Garside ('1','s1')
    RHS tuple   (B₂):    ((ab,ac), σ₀)      Garside ('s',)   (unsafe word output)
    LHS tensor:          ((ab+c,), ε)        (single strand, no crossing)
    selected word path σ₁(B₄) → σ₀(B₂):  (('1','s1'), ('s',))

[8] SYNTHESIS — finite-graph picture only
    fixed-arity Yang-Baxter supplies the sound braid cycle.
    all arity-changing classifications require typed reimplementation.
```

### 5.2 The Yang-Baxter convergence (Part B), in detail

```
BF Cayley-Squier complex on A³ = ((a,a,a), ε, {0,1,2}), generators σ_0, σ_1:

  radius  vertices  edges   with YB+R-II    with R-II only (YB withheld)
      2       17      32      b₁ = 0              b₁ =  0
      3       47     104      b₁ = 0              b₁ =  6
      4      115     272      b₁ = 0              b₁ = 22

=> with the enumerated Yang-Baxter 2-cells attached, b₁ = 0 in these tested
   finite balls.
   With YB withheld, b₁ grows with radius: the YB hexagon σ₀σ₁σ₀(σ₁σ₀σ₁)⁻¹
   is an unfilled 1-cycle.  The fixed-arity braid calculation is sound; the
   sibling-decorated extension is only a historical graph diagnostic.
```

### 5.3 Historical stored-key comparison

```
(i) cocommutativity  c∘Δ(a) = ((a,a),σ₀)  ≠  Δ(a) = ((a,a),ε)
    different stored bf_key in this graph
    fixed-arity cᵏ∘Δ keys are distinct

(ii) distributivity  eq. 30 RHS tensor (ab,ac) carries σ₀;  LHS single strand ε
     unsafe word-map output; not a descent or invariant

sound fixed-arity fact: Yang-Baxter paths form the braid hexagon
```

---

## 6. Headline findings

1. **A historical BF-tuple labeled complex is built and measured**
   (Part A/B).  Extending work-26's pure-braid data structure with the
   `Δ, ε, m_×, σ` generators (labeled multiedges), the four 2-cell families
   (coassoc, counit, YB, farcomm, R-II) are attached and `b₁` computed over
   GF(2)/GF(3).  Coassociativity `b₁ 1→0`; counit `b₁ 2→0`; Yang-Baxter
   `b₁ > 0 → 0` in the tested finite balls.

2. **The selected paths are grouped by stored-key equality** (Part C).
   This separates rows inside the constructed graph, but it is not an
   intrinsic `b₁`/`π₀` classification.

3. **The cocommutativity examples have different stored keys** (Part C).
   The fixed-arity family `cᵏ∘Δ` has distinct Garside keys.  Calling this an
   intrinsic hom-set or `π₀` classification is withdrawn.

4. **Yang-Baxter supplies the sound fixed-arity braid cycle** (Part B).
   The displayed finite-ball numbers reproduce.  The stronger claim that it
   is the sole obstruction of a braided-Frobenius theory is not established.

5. **Typed semantics is the corrective sequel** (Part E).  The historical
   `σ₁ ↦ σ₀` output cannot serve as substrate.  Multiplication, counit,
   and distributivity must remain typed nodes before a Squier complex or
   homology invariant is defined.

---

## 7. Corrected synthesis

| question | answer (this log) |
|---|---|
| What is sound? | fixed-arity braid equality and the Yang–Baxter finite-ball calculation |
| What remains reproducible? | all listed vertices, edges, matrices, and stored-key comparisons |
| What is not invariant? | any BF key/classification reached through generatorwise arity change |
| Can `b₁` intrinsically label a law? | **NO** — it depends on the chosen cells/relations |
| What is required next? | a typed braided-PROP syntax |

The old "exactly one `b₁` and one `π₀` obstruction" conclusion is withdrawn.
The finite graph remains useful as a regression fixture, not as a
classification theorem for braided-Frobenius theory.

---

## 8. Honest scope — what this log is NOT

This is retained as the **historical fourth deliverable**.  It measures a
presentation-dependent finite complex and does not classify BF relations.

* **A typed BF-polynomial distributivity Squier complex.**  The historical
  eq. 30 `σ₁ ↦ σ₀` output is not a descent (different
  arity LHS/RHS).  Measuring its `b₁` requires lifting to BF-*polynomials*
  (formal sums of BF-monos, with `m_+`), where distributivity becomes a
  same-arity crossing-introducing rewrite and its critical pairs (e.g.
  `(a+b)(c+d)`) form diamonds whose two paths carry different crossings.  This
  is the oriented `Rewrite` machinery of work-13–24 lifted to BF-polynomials —
  the work-13-scale sequel.  `bfrob.py`'s arity maps cannot be its foundation.

* **The hypergraph quotient as an oriented rewrite system.**  This log
  displays selected cocommutativity keys but does not
  implement `c∘Δ = Δ` (and the special/Frobenius laws) as oriented rewrite
  rules with a confluence / Squier analysis on the quotient.  That is where the
  connected-diagram normal form of special commutative Frobenius categories
  would become a computed object.

* **The ribbon / twist structure (§18.6).**  Reidemeister I curls are outside
  fixed-strand Artin words.  A tangle/ribbon layer adds twist/framing data;
  `σ_i² ≠ id` instead distinguishes `B_n` from `S_n`.

* **Skein resolutions (§17.5) and categorification (§25.9).**  A crossing as a
  formal sum of smoothings; a Khovanov-style `C(K)` with `χ = Φ`.

* **The Lean formalization.**  Formalize typed generators and coherence first;
  the withdrawn `b₁`/`π₀` classification is not a theorem target.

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
with YB withheld; cocommutativity `Δ` braid `('1',)` vs `c∘Δ` braid `('s',)`;
special `(aa,)≠(a,)`; Frobenius `(ab,ab)≠(a,ab)`; and the historical
eq. 30 word output `(('1','s1'),('s',))`.  The last arity-changing comparisons
are presentation-dependent.

The 43 prior experiments reproduce byte-for-byte (`apoly/bfrob.py`, `braid.py`,
`bdist.py`, `braided.py`, `circuit.py`, `critical.py`, `squier.py` are
git-unchanged; only `apoly/__init__.py` gains the new "Stage V (braided-Frobenius
Squier complex)" import block, and `apoly/bfsquier.py` is new).  exp41 32/32;
exp42 22/22; exp43 19/19; exp19, exp27 exit 0.  **No Environment B (Julia) and
no Environment C (Lean)** — this is a Python-only log, continuing the braiding
path's exploration-stage discipline.

---

## 10. The phase gate — the characterized follow-up

This log leaves a reproducible finite BF-tuple graph and matrix calculation.
Work 39 withdraws its interpretation as a categorical Squier complex and its
`b₁`/`π₀` classification theorem.

* **What is reproducible.**  The historical BF graph, its labeled edges and
  selected cells, and all reported matrix ranks.

* **What is withdrawn.**  Functorial arity change, invariant BF keys,
  categorical descent, and the `b₁`-versus-`π₀` classification.

* **What is next.**  (i) Define a typed braided PROP with multiplication and
  counit retained as nodes; only then build its Squier complex.  (ii) The
  **hypergraph quotient as an oriented rewrite system** —
  `c∘Δ = Δ`, the special law, the Frobenius law as rewrite rules, with the
  connected-diagram normal form as the computed confluence output.  (iii) The
  **ribbon/twist** (§18.6).  (iv) The **skein state-sum** (§17.5).  (v) The
  **categorification `C(K)`** (§25.9).  (vi) A **Lean formalization** of the
  typed generators and coherence laws.

The single highest-leverage corrective move is the typed braided-PROP model.
The historical BF graph can remain a regression fixture, but it must not be
lifted as semantic substrate.
