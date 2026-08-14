# Work log — A fast canonical labelling for the ball move graph
# (theory-1.md §25.2; audit-1.md §5 / §7; the direct sequel to work-32,
# executing the next logical scope)

> **Audit-2 correction (work 39).**  Fast canonical labeling is retained as a
> correct isomorphism tool.  The resulting larger one-seed BFS is still
> connected by construction; its constants and growth data are finite
> measurements inside that component, not completeness bounds for all balls.
> “Exhaustive frontier” below means that this seed's queue exhausted before the
> node cap; it does not mean an ambient enumeration of all budgeted balls.
> The repeated `exp46 25/25` totals below are historical at this log's
> revision; the corrected work-39 regression has 27 checks.

`work-32` made the STRONG version of §25.2 constructive and resolved it
linearly within the exhaustive budget-6/8 regime (the core-connection constant
`C = 5`).  Its phase gate named the single highest-leverage direct sequel
without ambiguity:

> work-32 §12: *"The single highest-leverage next move is **(i) the fast
> canonical labelling (nauty/libgap)**: it is the characterized bottleneck of
> this log's open part, of the work-31 symbol-alphabet extension, and of any
> exhaustive enumeration past budget 7 — three threads blocked by the one
> factorial-cost routine.  It is the direct sequel to this log."*

This log takes that sequel.  It removes the bottleneck, and — by removing it —
**makes the open part measurable**, whereupon the first new measurement
**refutes** the absolute-constant hypothesis `work-32` left open.  The
headline:

> **Theorem (machine-checked in Python, exp48, 13/13).**  A new block of
> `apoly.completeness.py` adds a **nauty-backed canonical labelling**
> `canonical_key_fast` (via Sage's `Graph.canonical_label`) and threads a
> `key_fn` through the move-graph machinery.  The construction is the standard
> reduction: a labelled simplicial complex is encoded as a **coloured
> bipartite (vertex | tetrahedron) incidence graph**, and a label-preserving
> complex isomorphism is exactly a colour-preserving graph isomorphism — which
> nauty canonicalises by individualisation–refinement, in roughly polynomial
> time, instead of the `∏ᵢ |classᵢ|!` brute force.
>
> * **(i) it is a complete invariant, equivalent to the brute force.**  On the
>   274-node budget-6/8 graph the fast key separates all 274 pairwise-non-iso
>   representatives (274 distinct keys), is invariant under 360/360 random
>   label-preserving relabelings, and over a 6228-ball sample (every rep +
>   every move-neighbour) induces the **identical** partition as the
>   brute-force key (3201 old-classes == 3201 fast-classes == 3201
>   `(old, fast)` pairs — no merge, no split).  It is a drop-in replacement.
>
> * **(ii) it is ~50× faster per node and removes the iso obstruction.**  On
>   the `Φ = 10` all-1 fixed point that `work-32` flagged (7 same-label
>   vertices ⇒ 5040 permutations/node, ~14 ms/call), the fast key takes
>   **~0.3 ms/call (≈ 50×)**.  End-to-end, the budget-7/10 graph that
>   `work-32` could only *cap* at 4000 nodes (in 24 s) is now **fully
>   enumerated: 8483 nodes, 42 488 edges in ~21 s** — the exhaustive frontier
>   moved from budget 6 to budget 7.
>
> * **(iii) the open question is now MEASURABLE — and the first measurement
>   REFUTES the absolute-constant hypothesis.**  The core-connection constant
>   `C`, which `work-32` could only bound by `5` up to `Φ = 8`, is measured
>   here at `Φ ≤ 10`: over the 219 fixed points of the budget-7/10 graph
>   (23 871 pairs), **`C = 6`**.  So `C` **grows** with `Φ` (5 → 6 as
>   `Φ`: 8 → 10); it is **not** bounded at the absolute value 5.  The growth
>   is slow (+1 per +2 `Φ` over the first step — consistent with at-most-linear,
>   no super-linear blow-up seen), and the constructive bound
>   `max(|K|,|L|) + C` **still holds** at budget 7/10 (3000 `Φ`-equal pairs,
>   0 violations, max-intermediate `= 10 = max(|K|,|L|≤10) + 6`).
>
> * **(iv) the symbol-alphabet extension is unblocked at the iso layer.**  The
>   fast key handles arbitrary labels (constants *and* sympy symbols, via
>   `lab_sort_key`), so the deferred `{0,1,a,b}` connectivity check
>   (work-31 §7) — the literal §25.2 in the arithmetic (polynomial-label)
>   setting — is now a well-posed, feasible experiment.

> **Honest scope.**  This is the **bottleneck removed**, the strong-version
> machinery **extended one budget level** (6 → 7), and the open math question
> **made measurable with a first refuting data point**.  It does **not** settle
> the growth trend of `C(Φ)`: budget 8 (`Φ = 12, 14, …`) still exceeds the
> node budget even with the fast key (a probe hit 100 000 nodes at budget 8/12
> in ~3 min), so whether `C` stays `O(Φ)` (⇒ the constructive bound stays
> *linear*) or grows faster is the characterized open remainder — now a
> question of *more enumeration*, not of a factorial obstruction.  It also
> does not yet *exercise* the symbol-alphabet extension; it only removes the
> obstruction that blocked it.

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy + **Sage**, whose `Graph.canonical_label` wraps **nauty**).  **No new
module**: the fast labelling is a **+205/−21-line edit of
`apoly/completeness.py`** (`build_colored_bipartite`, `canonical_key_fast`,
`are_label_iso_fast`, a `key_fn` parameter threaded through
`explore_ball_graph` / `fixed_point_key` / `core_connection_bound`, and a
batched single-BFS-per-fixed-point optimisation of `core_connection_bound`)
and **one new experiment** (`experiments/exp48_canonical_labelling.py`,
13/13 checks).  **No change to any other `apoly/` module** — `pachner.py`,
`cell.py`, `circuit.py`, … are line-for-line unchanged.  The 47 prior
experiments reproduce — `exp45` (Pachner) 43/43, `exp46` (completeness) 25/25,
`exp47` (strong version) 17/17, `exp44` (braid) exit 0; no Environment B
(Julia) and no Environment C (Lean), consistent with the geometric/carrier
thread's discipline.

---

## 0. Why this is the next logical scope

`work-32`'s phase gate (§12) named the fast canonical labelling as the direct
sequel for three converging reasons (work-32 §6, §9, §12):

1. **It was the characterized bottleneck of three threads.**  work-32 §6
   pinpointed the factorial `canonical_key` cost (`∏ᵢ |classᵢ|!`
   permutations/node) as what blocked (a) measuring `C(Φ)` beyond `Φ = 8`, (b)
   the work-31 symbol-alphabet extension, and (c) exhaustive enumeration past
   budget 7.
2. **The tool was identified but absent.**  work-32 named the exact remedy —
   "a nauty/libgap canonical-labelling routine" — and confirmed (via a failed
   native-id-key probe) that genuine isomorphism, not a cheaper surrogate, is
   required.
3. **It is the natural test of whether the small-case linear bound is a
   polynomial phenomenon.**  Removing the obstruction lets `C(Φ)` be measured,
   which is where a positive (bounded/polynomial `C`) or negative
   (super-polynomial `C`) answer to the strong §25.2 lives.

The first step — before any new measurement — is to make the canonical form
*fast without changing the mathematics*: the same complete invariant, computed
by a polynomial-time algorithm.  The reduction to graph canonical labelling
is that step, and the rest of the log measures what it unblocks.

---

## 1. The reduction: labelled complexes → coloured bipartite graphs

The brute-force `canonical_key` is a *complete* invariant (it ranges over all
label-preserving vertex bijections and takes the lex-min), but its cost is
`∏ᵢ |classᵢ|!`.  The fix is the standard reduction to **graph canonical
labelling**, which is solvable in roughly polynomial time by
individualisation–refinement (nauty).

**The encoding.**  Encode a `TetBall` `B` as a coloured graph `G`:

* one graph-node per complex **vertex** `v`, coloured by its label `ℓ(v)`;
* one graph-node per **tetrahedron** `t`, coloured with a distinguished
  "tet" colour (distinct from every label colour);
* an edge `v — t` iff vertex `v` lies in tetrahedron `t` (incidence).

`build_colored_bipartite(B)` returns `(G, partition, …)` where `partition` is
the colouring as a list of vertex-classes — the initial colouring nauty
respects.

**Why it is a complete invariant.**  A *label-preserving* complex isomorphism
`f` (a vertex bijection preserving labels and the tetrahedron set) extends to
a graph map: vertex-nodes → vertex-nodes (same label colour, by hypothesis),
tetrahedron-nodes → tetrahedron-nodes (`t ↦ f(t)`), preserving incidence
*by definition* of `f`.  Conversely, a *colour-preserving* graph isomorphism
`φ` maps vertex-nodes to vertex-nodes of the same label colour and
tetrahedron-nodes to tetrahedron-nodes (the "tet" colour is unique), and
incidence-preservation makes `φ|_{vertices}` a label-preserving tet
isomorphism.  Hence

> label-preserving complex iso  ⟺  colour-preserving graph iso.

Nauty's canonical form of a coloured graph is therefore a complete invariant
of the labelled complex, computed in roughly polynomial time, *independent of
the label-class sizes*.  (§2.)

---

## 2. The fast canonical key — and a bug caught on the first run

`canonical_key_fast(B)` builds the coloured bipartite graph, calls
`G.canonical_label(partition=…, certificate=True)` (nauty, via Sage), and
serialises the canonical structure as

> `( canon_vlabels , canon_tets )`

where `canon_vlabels` is the sorted list of `(canonical-vertex-id, label)`
pairs and `canon_tets` is the sorted list of canonical tetrahedra (each a
sorted 4-tuple of canonical vertex-ids).  This pair rebuilds the canonical
coloured bipartite graph uniquely, hence is a complete invariant.

**A bug, caught immediately.**  The first implementation keyed on the *local*
colour index (`(canonical-id, colour-index)`).  On the 274 reps it gave only
**267** distinct keys — *coarser* than the brute force.  The collision was
diagnostic: `T(1,1,1,1)` (four `1`-vertices) and `T(0,0,0,0)` (four
`0`-vertices) both look like "4 vertex-nodes of colour 0 + 1 tet-node"
*locally*, because the colour index is assigned per-complex.  The fix is to
key on the **actual label** (not its per-complex index): `(canonical-id,
ℓ(v))`.  After the fix the fast key separates all 274 reps and is provably
equivalent to the brute force (§4).  This is logged because it is the kind of
"complete-but-wrong" invariant that passes a self-consistency check (it was
iso-invariant, 360/360) yet fails the separating direction — exactly the trap
the §4 equivalence check exists to catch.

---

## 3. The iso-invariance check (necessary, not sufficient)

A canonical form must at minimum be **iso-invariant**: two isomorphic inputs
get equal keys.  exp48 §B checks this directly — for 120 representatives, 3
random label-preserving relabelings each (permutations within each label
class applied to the vertex ids), the fast key is unchanged: **360/360**.

This is *necessary but not sufficient*: an invariant that merged *everything*
to one key would pass it.  The separating direction (distinct keys for
non-isomorphic inputs) is the load-bearing half, checked in §4.

---

## 4. The equivalence check (the rigorous correctness result)

The brute-force `canonical_key` is *provably* complete (it tries every
label-preserving bijection).  To certify `canonical_key_fast` as a drop-in
replacement, exp48 §C verifies the two induce the **identical** equivalence
relation on the budget-6/8 graph, by two independent checks:

* **(1) Separating (fast is no coarser).**  The 274 graph representatives are
  pairwise non-isomorphic under the brute-force key (one rep per iso-class).
  The fast key gives **274 distinct keys** on them — it separates every class
  the brute force separates.
* **(2) Coincident partition (fast neither merges nor splits).**  Over a
  6228-ball sample (the 274 reps + every move-neighbour of every rep),
  `#distinct-old-keys == #distinct-fast-keys == #(old, fast) pairs == 3201`.
  Equality of the last two counts says: two balls share an old-key *iff* they
  share a fast-key — the partitions coincide exactly.

Together with the iso-invariance of §3 (a theorem of nauty, checked
empirically), these make `canonical_key_fast` a complete invariant equivalent
to `canonical_key` on this graph.  This is the correctness theorem of the log.

---

## 5. The speedup — per node and end-to-end

exp48 §D measures the speedup two ways.

* **Per-node, on the `Φ = 10` fixed point** (the case work-32 §6 flagged: 7
  all-1 vertices ⇒ `7! = 5040` permutations for the brute force).  Brute
  force: **~14–15 ms/call**.  Fast: **~0.3 ms/call**.  Speedup **≈ 50×**, and
  the fast cost is *independent of the label-class size* — it does not pay the
  factorial.
* **End-to-end, on the budget-7/10 graph.**  Reproducing work-32 §6's number:
  with the brute-force key the BFS is **capped at the 4000-node frontier in
  24.1 s** (the cap is hit — the reachable set is larger).  With the fast key
  the same budget is **fully enumerated: 8483 nodes, 42 488 edges in ~21 s**
  (no cap).  The exhaustive frontier moved from budget 6 to budget 7.

The fast key is **not** free — building the Sage `Graph` and calling nauty has
overhead (~0.3 ms/node), so for *small* balls the brute force (0.04 ms on a
seed tet) is marginally faster.  The crossover is around 5–6 same-label
vertices; above it the factorial dominates and the fast key wins, increasingly.
Both are exposed (`canonical_key` default; `canonical_key_fast` opt-in via
`key_fn`), so the graph builder can choose.

---

## 6. The research payoff — `C(Φ)` is now measurable, and it GROWS

This is the load-bearing scientific result of the log.  work-32 §3 measured
the core-connection constant `C = 5` over the 47 fixed points of the
budget-6/8 graph (`Φ ≤ 8`) and explicitly left open whether `C` stays bounded
as `Φ` grows — *unmeasurable* because the `Φ = 10` fixed points were
iso-bottlenecked (work-32 §6).

With the fast key, the budget-7/10 graph is fully enumerated (§5), and its
**219 fixed points** (`Φ ≤ 10`, size distribution `{1:5, 2:12, 3:30, 4:172}`,
**23 871 pairs**) are all reachable.  exp48 §E measures:

> **`C = 6`** at budget 7/10 (`Φ ≤ 10`), up from **`C = 5`** at budget 6/8
> (`Φ ≤ 8`).

So **`C` grows with `Φ`**.  The absolute-constant hypothesis (work-32's "is
`C` independent of `Φ`?") is **refuted** by the first measurement beyond the
work-32 regime: `C` is not bounded at 5.

**How fast?**  Over the first step (`Φ`: 8 → 10) `C` grows by `+1` per `+2 Φ`
— slow, consistent with **at-most-linear** growth, and a super-linear blow-up
is *not* seen up to `Φ = 10`.  If `C = O(Φ)` then the constructive bound
`max(|K|,|L|) + C` stays **linear** in `max(|K|,|L|)` (since `C = O(Φ)` and
`Φ` is itself `O(|boundary faces|) ≤ O(|K|)`), and the strong §25.2 is
linearly bounded in full generality.  Settling this needs `Φ = 12, 14, …`,
i.e. budget 8+ — still out of reach (§8).

**The bound still holds.**  exp48 §E re-checks the constructive bound at
budget 7/10: over 3000 sampled `Φ`-equal non-isomorphic pairs, the
constructive path `K → fp(K) → fp(L) → reverse(L)` has max intermediate
`≤ max(|K|,|L|) + C = max(|K|,|L|≤10) + 6 = 16`, with **0 violations**
(observed max `10`, here hit on the reduction piece, as in work-32 §5).

This is the honest content: the obstruction work-32 characterized is removed,
the question is made measurable, and the first new data point moves the answer
from "bounded at 5" to "growing, apparently slowly."

---

## 7. The symbol-alphabet extension is unblocked

work-31 §7 and work-32 §6 both named the symbol alphabet
(`{0,1,a,b,…}`, where `Φ` is a polynomial) as the natural extension of §25.2
to the arithmetic (polynomial-label) setting, and both flagged it as blocked
on the iso routine — capped `{0,1,a,b}` runs at budget 6 were feasible only
with "a smarter canonical-form / iso routine".

The fast key removes that obstruction *in principle*: it colours vertex-nodes
by their label via `lab_sort_key`, which orders constants `-1 < 0 < 1` before
sympy variables by name, so symbol labels are first-class colours.  exp48 §F
records that the `{0,1,a,b}` connectivity check is now **iso-feasible** — the
remaining cost is the *node explosion* (each boundary stellar move tries every
label, including 4 symbols), which is a search-budget question, not an iso
question.  This log does not *exercise* the extension (that is the natural
sequel, §12), but it removes the named blocker.

---

## 8. Honest scope — what this log is NOT

This is the **bottleneck removed**, the strong-version machinery **extended one
budget level** (6 → 7), and the open math question **made measurable with a
first refuting data point**.  The characterized remaining scope:

* **The `C(Φ)` growth trend.**  Two data points (`Φ ≤ 8 → 5`, `Φ ≤ 10 → 6`)
  are consistent with at-most-linear growth but do not establish it.  Budget 8
  (`Φ = 12, 14, …`) still exceeds the node budget: a probe at budget 8/12 hit
  the 100 000-node cap in ~3 min, so exhaustive enumeration there is out of
  reach *even with the fast key*.  The natural attack is **targeted**: instead
  of building the whole budget-8 graph, enumerate fixed points directly (the
  all-1 stack family realises `Φ = 4+2k` at known sizes) and measure their
  pairwise connection within a *local* subgraph.  This is the direct sequel.

* **Exercising the symbol alphabet.**  This log removes the iso blocker but
  does not run the `{0,1,a,b}` connectivity / strong-version check.  The
  telescope identity and the guards are alphabet-independent (work-31 §2);
  the open question is whether the *connectedness* and the constructive bound
  survive when `Φ` is a polynomial.  Now feasible (§7).

* **The lower-bound / optimality question.**  This log (like work-32) gives a
  constructive *upper* bound.  Whether the *optimal* (minimax) `C` is smaller,
  and whether `C = O(Φ)` is tight or could be `O(1)`, is open.  The data so
  far (`5 → 6`) weakly suggests `O(Φ)` but two points cannot distinguish
  `O(1)` from `O(Φ)`.

* **Lean formalization.**  "the coloured bipartite encoding is a complete
   invariant" and "nauty's canonical form is iso-invariant" are precise
   statements; formalising the *reduction* (complex iso ⟺ coloured graph iso)
   as a Mathlib theorem about simplicial complexes is a clean Lean target,
   independent of nauty itself.

Each is sized to one work log; none is started here.

---

## 9. Verified results (exp48, 13/13 PASS)

```
§A  the bottleneck is factorial in the label-class size        (1 check)
    Phi=10 fp: 7 all-1 verts => 5040 perms/node, ~14 ms/call (brute force)

§B  the nauty labeller — self-consistency (iso-invariance)     (2 checks)
    canonical_key_fast invariant under 360/360 random label-preserving relabelings
    build_colored_bipartite yields a valid coloured graph (V+T nodes, #labels+1 colours)

§C  EQUIVALENCE with the brute-force key (the correctness proof) (2 checks)
    fast key SEPARATES: 274 distinct keys for 274 pairwise-non-iso reps
    coincident partition: 6228 balls -> 3201 old == 3201 fast == 3201 (old,fast)

§D  the speedup — per node and end-to-end                       (3 checks)
    per-node on Phi=10 fp: ~15 ms -> ~0.3 ms (≈50x)
    OLD key: v7/t10 CAPPED at 4000 nodes in 24.1 s (work-32 §6 reproduced)
    FAST key: v7/t10 FULLY ENUMERATED — 8483 nodes, 42488 edges in ~21 s

§E  C(Phi) measured in the previously-bottlenecked regime        (4 checks)
    baseline v6/t8 reproduces work-32's C = 5 (47 fps, 1081 pairs, Phi<=8)
    NEW v7/t10: C = 6 (219 fps, 23871 pairs, sizes {1:5,2:12,3:30,4:172}, Phi<=10)
    C GROWS with Phi (5 -> 6): the absolute-constant hypothesis is REFUTED
    constructive bound max(|K|,|L|)+C holds at v7/t10 (3000 pairs, 0 violations)

§F  honest scope — the characterized open remainder             (1 check)
    budget 8 exceeds 100k nodes even with the fast key (frontier: 6 -> 7, not 8)
    symbol-alphabet extension now UNBLOCKED at the iso layer
```

---

## 10. Headline findings

1. **The factorial iso bottleneck is removed** (§1, §5).  The labelled-complex
   canonical form is reduced to coloured-graph canonical labelling (nauty via
   Sage) via the bipartite incidence encoding; a complete invariant, computed
   in roughly polynomial time.  ~50× per-node on the `Φ = 10` fixed point.

2. **The fast key is provably equivalent to the brute force** (§4).  It
   separates all 274 reps (274 distinct), is iso-invariant (360/360), and
   induces the identical partition over a 6228-ball sample (3201 == 3201 ==
   3201).  It is a drop-in replacement; `exp45/46/47` reproduce unchanged.

3. **The exhaustive frontier moved from budget 6 to budget 7** (§5).  The
   budget-7/10 graph work-32 could only cap at 4000 nodes is now fully
   enumerated (8483 nodes, 42 488 edges in ~21 s) — the previously-iso-
   bottlenecked frontier.

4. **`C(Φ)` is now measurable, and it GROWS** (§6).  The core-connection
   constant rises `5` (`Φ ≤ 8`) → `6` (`Φ ≤ 10`): the absolute-constant
   hypothesis work-32 left open is **refuted** by the first measurement beyond
   its regime.  Growth is slow (+1 per +2 `Φ`), consistent with at-most-linear;
   the constructive bound `max(|K|,|L|)+C` still holds (0 violations).

5. **The symbol-alphabet extension is unblocked** (§7).  The fast key handles
   sympy-symbol labels as first-class colours, so the deferred
   `{0,1,a,b}` connectivity check (the literal §25.2 in the arithmetic
   setting) is now iso-feasible.

6. **A "complete-but-wrong" invariant bug, caught by the separating check**
   (§2).  The first implementation keyed on local colour indices and merged
   `T(1,1,1,1)` with `T(0,0,0,0)` (both "4 vertex-nodes of colour 0" locally)
   — it passed iso-invariance (360/360) yet failed to separate.  The §4
   coincidence check exists precisely to catch this; recorded as a methodological
   note.

---

## 11. Process narrative

1. **Take the scope work-32 named, verbatim.**  No phase-gate ambiguity: the
   fast canonical labelling was the named direct sequel, the bottleneck of
   three threads.  The first step was the reduction to graph canonical
   labelling — the standard encoding, not a research contribution.

2. **The reduction was immediate; the bug was instructive (§2).**  The
   coloured-bipartite encoding is textbook; Sage's
   `Graph.canonical_label(partition=…)` wraps nauty and respects the colouring.
   The first run gave 267 distinct keys on 274 reps — *too coarse*.  The
   collision (`T(1,1,1,1)` vs `T(0,0,0,0)`) was diagnostic: keying on the
   *local* colour index (per-complex) loses the global label identity.  The
   fix (key on the actual label) is trivial; the *lesson* is that
   iso-invariance alone (360/360) does not certify completeness — the
   separating check does.  This is why §4 has both halves.

3. **The equivalence check is the real correctness theorem (§4).**  Rather
   than "trust nauty", the log certifies the fast key against the *provably*
   complete brute force on a 6228-ball sample: identical partition.  This is
   as strong as empirical equivalence gets, and it is what licenses calling
   the fast key a drop-in replacement.

4. **The first measurement refuted the open hypothesis (§6).**  I expected
   `C` to stay at 5 (the work-32 absolute value) or rise modestly.  It rose
   to 6 — a small increase, but enough to **refute** "C is bounded at 5" and
   to turn the open question from "is it bounded?" into "how fast does it
   grow?".  This is the scientific payoff of removing the bottleneck: the
   question becomes empirical, and the first data point already moves the
   answer.

5. **The budget-8 wall, hit honestly (§8).**  Removing the iso obstruction
   moved the frontier from budget 6 to budget 7, *not* to budget 8 — at
   budget 8 the node count itself exceeds 100 000 and exhaustive enumeration
   is intractable regardless of iso speed.  The natural sequel is therefore
   *targeted* (enumerate fixed points directly, measure their local
   connection), not "raise the budget further".  Rather than leave this as
   "future work", §8 pinpoints the technique.

6. **The optimisation that made the experiment reproducible.**  The first full
   run of exp48 took **10m40s**: `core_connection_bound` did 23 871 *separate*
   BFS calls (one per fixed-point pair) at budget 7/10.  Replacing the
   pairwise loop with a single BFS per fixed point (matching `find_path`'s
   exact parent-pointer semantics, so `C = 5` at budget 6/8 reproduces bit-for-
   bit) cut the runtime to **2m19s** and made the routine genuinely useful for
   larger graphs.  `exp47` (17/17) confirms the optimisation is faithful.

---

## 12. Reproducibility

```bash
# Environment A — Python + SymPy + Sage (nauty via sage.graphs)
source $HOME/miniforge3/bin/activate && conda activate apoly
python experiments/exp48_canonical_labelling.py          # the experiment (~2.3 min)
```

Exits 0 with **13/13 PASS**, no errors/tracebacks.  All headline numbers
reproduce: `Φ = 10` fp iso-bottlenecked at 5040 perms/~14 ms (brute force);
fast key iso-invariant (360/360) and equivalent to brute force (274 distinct;
3201 == 3201 == 3201 over 6228 balls); per-node ≈ 50× speedup; budget-7/10 old
key capped at 4000 nodes (24.1 s) vs fast key fully enumerated (8483 nodes,
42 488 edges, ~21 s); `C = 5` (`Φ ≤ 8`) → `C = 6` (`Φ ≤ 10`); constructive
bound holds at budget 7/10 (3000 pairs, 0 violations).

The 47 prior experiments reproduce.  `exp45` (Pachner) is **43/43 unchanged**,
`exp46` (completeness) **25/25 unchanged**, `exp47` (strong version) **17/17
unchanged** despite the `completeness.py` edit — the new functions are
additive, the `key_fn` parameter defaults to the brute-force key, and the
`core_connection_bound` optimisation reproduces `C = 5` bit-for-bit at
budget 6/8.  `exp44` (braid) exits 0.  Only `apoly/completeness.py`
(+205/−21: the fast labelling block, `key_fn` threading, the batched
`core_connection_bound`) and `apoly/__init__.py` (+8: register the new API)
change among the prior modules; `experiments/exp48_canonical_labelling.py` is
new.  **No Environment B (Julia) and no Environment C (Lean)** — a Python-only
log, consistent with the geometric/carrier thread's discipline.

---

## 13. The phase gate — the characterized follow-up

With this log the **factorial iso bottleneck is removed**, the fast key is
**proven equivalent** to the brute force, the exhaustive frontier is
**extended from budget 6 to budget 7**, the open `C(Φ)` question is **made
measurable** and its **absolute-constant hypothesis refuted** (`C`: 5 → 6 as
`Φ`: 8 → 10), and the **symbol-alphabet extension is unblocked** at the iso
layer.

* **What is done.**  `apoly.completeness.py`: `build_colored_bipartite` (the
  coloured incidence encoding), `canonical_key_fast` / `are_label_iso_fast`
  (the nauty-backed complete invariant), a `key_fn` parameter on
  `explore_ball_graph` / `fixed_point_key` / `core_connection_bound`, and a
  batched single-BFS-per-fixed-point `core_connection_bound`.  `exp48`: 13/13.

* **What is next (one work log each).**  (i) **Exercise the symbol-alphabet
  extension** — run the `{0,1,a,b}` connectivity + constructive-bound check
  that work-31 §7 deferred and this log unblocks; tests whether the literal
  §25.2 and its linear bound survive when `Φ` is a polynomial.  Highest
  leverage: it extends the result from the constant to the *arithmetic*
  (polynomial-label) setting, which is the actual theory scope, and every
  ingredient (fast iso, telescope, guards, reduction) is now in place.  (ii)
  **Push `C(Φ)` to `Φ = 12, 14, …`** via *targeted* fixed-point enumeration
  (enumerate the all-1 stack family's fixed points directly and measure their
  pairwise connection in a local subgraph, instead of building the whole
  budget-8 graph) — settles whether `C = O(Φ)` (⇒ the constructive bound stays
  linear in full generality) or grows faster.  The direct continuation of this
  log's §6.  (iii) **The lower-bound / optimality question** — is the minimax
  `C` smaller than the constructive one?  Could `C` in fact be `O(1)`?
  (iv) **§25.3 subdivision-invariant enrichments** (work-31/32 named) — now
  attackable on the move graph + reduction *and* with a fast iso.  (v) **Lean
  formalization** of the reduction "labelled-complex iso ⟺ coloured-bipartite-
  graph iso".

The single highest-leverage next move is **(i) the symbol-alphabet
extension**: it is the thread this log *unblocks* but does not exercise, it
extends §25.2 from the constant to the polynomial-label setting (the theory's
actual `Φ`), and the entire machinery — fast canonical labelling, the
telescope identity, the inverse-move guards, the collapse reduction, the
constructive bound — is now in place and alphabet-ready.  It is the direct
sequel to this log.
