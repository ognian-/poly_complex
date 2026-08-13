# Work log — Ball-preserving completeness (theory-1.md §25.2; audit-1.md §5 /
# §7; the direct sequel to work-30, executing the next logical scope)

`work-30` closed the audit's last untouched §5 theory section (§12, Pachner
moves and topological state sums) and, in its closing "phase gate", named the
single highest-leverage next move unambiguously:

> work-30 §13: *"The single highest-leverage next move is **(i) §25.2
> ball-preserving completeness**: it is the geometric open question this log's
> machinery exists to attack, it retires an audit §25 item, and it is the
> natural test of whether the Pachner + conservation-law framework is
> **complete** for the arithmetic (not just **sound**, which §B–D establish).
> It is the direct sequel to this log."*

This log takes that sequel.  It makes §25.2 **computational** on the work-30
machinery and answers it **in the small**: the literal question **holds**
(verified exhaustively within a vertex/tet budget); the strong version
(polynomial intermediate size) is the characterized open remainder.  Along the
way the enumeration surfaced — and this log fixes — **two missing
PL-admissibility guards** on the inverse Pachner moves that work-30 delivered
without, the §12 instance of the recurring *as-defined ≠ as-needed* correction.

The headline:

> **Theorem (machine-checked in Python, exp46, 25/25).**  A new module
> `apoly.completeness.py` builds the **ball-preserving move graph** (BFS within
> a vertex/tet budget, modulo label-preserving isomorphism) on the work-30
> `TetBall` carrier, and on it establishes three things:
>
> * **(i) the two inverse moves were under-guarded (a correctness fix).**  The
>   `3→2` and boundary-`3→1` moves, as work-30 defined them, lack the symmetric
>   PL-admissibility guard that the `2→3` and boundary-`1→3` moves carry.  In a
>   non-inverse context they silently produce a **non-manifold** complex (a face
>   in three tetrahedra) or **close the boundary** into a 3-sphere.  The guards
>   — "the equatorial / ring face must not already be a face of another tet" —
>   are added to `apoly.pachner.py`; `exp45` is unaffected (43/43, it only ever
>   applies the inverse moves as genuine inverses) and the guarded enumeration
>   produces 0 non-balls over 1500 fully-checked nodes.
>
> * **(ii) the conservation defect telescopes, so §25.2 is pure
>   graph-reachability.**  For a move `m: B → B'` the defect is
>   `Δ(m) = Φ(B) − Φ(B')`; along any path `K = B₀ → … → Bₙ = L` the defects
>   telescope to `Σ Δ(mᵢ) = Φ(K) − Φ(L)`.  Hence `Φ(K) = Φ(L)` **iff the path's
>   total defect is zero — automatically, for every path.**  §25.2 therefore
>   imposes *no* extra "the defects must cancel" constraint beyond Φ-equality:
>   it is exactly reachability in the ball-preserving move graph.  The local
>   conservation law (eq. 21) is the local avatar of this global telescope.
>
> * **(iii) the ball graph is connected in the small — §25.2 (literal) holds.**
>   For the constant alphabet `{0,1}` the exhaustive graph (≤6 vertices, ≤8
>   tetrahedra, 274 nodes, 1254 edges) is a **single connected component**, and
>   a panel of **eleven independently constructed** balls (all single-tet
>   `{0,1}`-labelings, four bipyramids, two `1→4`-subdivided tets, two
>   `realize_glued` carriers) all lie in it.  All **14 782** Φ-equal
>   non-isomorphic pairs are mutually reachable by ball-preserving paths, every
>   one of them defect-zero by the telescope.  The mechanism (§D): a boundary
>   stellar subdivision makes a previously-rigid original vertex collapsible,
>   so even the boundary **label structure is not an obstruction** — there is no
>   rigid "core" separating components.  Concretely `T(1,1,1,1) → T(0,0,0,0)`
>   in **8 moves**, four `(b1→3, b3→1)` pairs each trading a `1`-vertex for a
>   `0`-vertex.

> **Honest scope.**  This is the **operational core of §25.2** plus its
> resolution in the small.  It does **not** prove §25.2 in full generality
> (that needs an argument that the connectivity observed at budget 6/8 persists
> at every budget, i.e. that no second component appears for larger balls), and
> it does **not** settle the **strong** version — whether the intermediate
> complexes can be bounded **polynomially** in the input sizes.  The
> measured intermediate-size statistics (mean 5.9, max 8 tetrahedra on
> 400 Φ-equal pairs within budget) are consistent with a polynomial bound but
> do not establish it; characterizing the growth trend as the budget is raised
> is the direct sequel.  The two inverse-move guards are a genuine correctness
> fix to work-30's delivered module, not a scope reduction.

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy + **Sage**, whose `SimplicialComplex.homology()` is the independent
ball/non-manifold oracle).  **One new module** (`apoly/completeness.py`, ~480
lines: the move graph, the canonical label-preserving-iso form, Φ-fiber
partitioning, the telescope/path machinery, the independent-target
reachability panel, the strong-version statistics) and **one new experiment**
(`experiments/exp46_completeness.py`, 25/25 checks).  **Two lines of `apoly/`
change**: `apoly/pachner.py` gains the two inverse-move guards + `is_valid_3_2`
(+75/−8), and `apoly/__init__.py` registers the new API (+26).  The 44 prior
experiments reproduce — `exp45` (Pachner) is 43/43 unchanged, `exp22` (carrier),
`exp41`/`exp44` (braid) exit 0; no Environment B (Julia) and no Environment C
(Lean), consistent with the geometric/carrier thread's discipline.

---

## 0. Why this is the next logical scope

work-30 built the §12 machinery (the `TetBall` substrate, the four Pachner
moves, the boundary stellar moves, the conservation defect, the state sum) and
ended by naming §25.2 as the direct sequel, for three converging reasons:

1. **The machinery exists to attack it.**  work-30 §5.3 observed that §25.2
   "reduces to: *is the boundary-Pachner graph on a fixed `Φ`-class
   connected?*  This is now a well-posed, attackable question on the machinery
   this log builds."
2. **It retires an audit §25 item.**  audit-1.md §1 lists §25.2 as ❌ untouched
   (needs a real carrier); the carrier (work-7) and the Pachner layer (work-30)
   are now in place.
3. **It is the natural test of completeness vs soundness.**  work-30
   established *soundness* (interior moves preserve `Φ`; boundary moves change
   it by the defect).  §25.2 asks the converse: is the move set *complete* —
   can every `Φ`-equality be realized?

This log takes that scope.  The first thing it does — before any completeness
claim — is make the question precise and computational, which is where the two
missing guards (§1) and the telescope identity (§2) enter.

---

## 1. The two missing PL-admissibility guards (the correctness fix)

### 1.1 The bug, surfaced by enumeration

work-30's §3.2 added a PL-admissibility guard to the **`2→3`** move: the apex
edge `pq` must be **new** (not already an edge of the complex), else the three
new triangles around `pq` collide with existing faces and the result is
non-manifold.  work-30 verified the **inverse** moves (`4→1`, `3→2`,
boundary-`3→1`) only as genuine inverses (exp45 §B), where the guard is
automatically satisfied.

The completeness enumeration does **not** restrict to inverse contexts: it
applies every admissible move in every context the BFS reaches.  Within the
first few hundred nodes it hit two failures, both of the same class:

* **`3→2` on a non-`2→3`-originating configuration.**  An internal edge `pq`
  shared by three tetrahedra `{p,q,a,b},{p,q,b,c},{p,q,c,a}` (a bipyramid with
  equator `{a,b,c}`) is a valid `3→2` site *geometrically*, but if the
  equatorial face `{a,b,c}` is **already a face of another tet**, collapsing
  puts `{a,b,c}` in three tetrahedra → **non-manifold**.  (Concrete 7-tet ball
  in exp46 §A: edge `{0,2}`, equator `{1,3,4}`, already a face of `{0,1,3,4}`;
  the unguarded move yields face `{1,3,4}` in 3 tets.)

* **boundary-`3→1` closing the boundary.**  A boundary vertex `v` of degree 3
  whose ring `{a,b,c}` is **already a boundary face** of some other tet:
  collapsing `v` turns `{a,b,c}` internal, and (in the minimal case) the
  boundary loses four triangles and gains none — closing up into a **3-sphere**
  with no boundary.  (Concrete 7-tet ball in exp46 §A: vertex 5, ring
  `{2,3,4}`, already the boundary face of `{0,2,3,4}`; the unguarded collapse
  yields a closed complex, `is_ball = False`.)

### 1.2 The fix

Both are the **symmetric counterparts** of the existing guards:

| move | existing guard (work-30) | new guard (this log) |
|---|---|---|
| `2→3` | apex edge `pq` must be **new** | — |
| `3→2` | — | equatorial face `{a,b,c}` must be **new** (not a face of any tet) |
| boundary-`1→3` | the subdivided face must be a **boundary** face | — |
| boundary-`3→1` | — | the ring face `{a,b,c}` must be **new** (not a face of any tet) |

`is_valid_3_2(B, edge)` and the guard inside `find_boundary_3_1_vertices` are
added to `apoly/pachner.py`.  `find_3_2_edges` and `find_boundary_3_1_vertices`
now filter by them, so the move enumerators only ever return PL-valid sites.
With the guards in place, the guarded enumeration produces **0 non-balls** over
1500 fully `is_ball`-checked nodes (exp46 §A) and over the entire 274-node
exhaustive graph.  This is the §12 instance of the recurring *as-defined ≠
as-needed* correction (work-22 for the rewrite system, work-26 for the braid
Cayley complex, work-30 §3.2 for the `2→3` move itself) — here at the inverse
moves, which work-30 tested only as inverses.

`exp45` is **unaffected** (43/43): it applies `3→2` / `boundary-3→1` only as
genuine inverses of `2→3` / `boundary-1→3`, where the new guards are
automatically satisfied.  The `4→1` move needed **no** new guard: its existing
`outer not in B.tets` check plus a face-count-preservation argument (each face
of the collapsed tet keeps the same incidence count) is sufficient.

---

## 2. The telescope identity: §25.2 is pure graph-reachability

### 2.1 The identity

For a single move `m: B → B'` the conservation defect (work-30) is
`Δ(m) = Φ(B) − Φ(B')`.  It is a local quantity — the change in the face
polynomial across the move.  Along a path `K = B₀ → B₁ → … → Bₙ = L` the
defects telescope:

> `Σᵢ Δ(mᵢ) = (Φ(B₀)−Φ(B₁)) + (Φ(B₁)−Φ(B₂)) + … + (Φ(Bₙ₋₁)−Φ(Bₙ)) = Φ(K) − Φ(L)`.

exp46 §B verifies this on **200 random paths** through the exhaustive graph:
in every case `Σ Δ(mᵢ) == Φ(start) − Φ(end)`, exactly.

### 2.2 The consequence for §25.2

§25.2 asks whether `Φ(K) = Φ(L)` is realizable by a ball-preserving path.  By
the telescope, `Φ(K) = Φ(L)` **iff the path's total defect is zero** — and this
holds for **every** path between them, automatically.  There is no separate
"the boundary defects must cancel" constraint to engineer: any ball-preserving
path between `Φ`-equal endpoints is defect-zero by construction.

This dissolves the natural first guess about what could obstruct §25.2 — that
one might need to carefully arrange boundary moves whose defects cancel.  One
does not.  The conservation law (eq. 21) is the **local avatar** of this global
telescope; the global statement carries no extra arithmetic content.  §25.2 is
therefore **exactly** graph-reachability in the ball-preserving move graph:
*are `K` and `L` in the same connected component?*

This reframing is the load-bearing conceptual move of the log.  It is what
makes the question computational: build the graph, partition by `Φ`, test
reachability.

---

## 3. The ball-preserving move graph

### 3.1 The move set (undirected)

The graph's nodes are 3-balls (tetrahedral, on the work-30 `TetBall` carrier);
its edges are the six ball-preserving moves, enumerated in both directions so
the graph is **undirected** and connectivity is well-defined:

| move | action | `Φ` effect |
|---|---|---|
| interior `1→4` / `4→1` | add / collapse an interior vertex (label 0) | preserved |
| interior `2→3` / `3→2` | flip two tets ↔ three (both guarded) | preserved |
| boundary `1→3` / `3→1` | stellar-subdivide / collapse a boundary vertex | changed by `Δ` |

Every edge keeps the result a 3-ball — by the guards (§1) for the inverse
moves, and by PL-fact for the forward moves.  `explore_ball_graph` cross-checks
`is_ball` (Sage homology) on each newly discovered node (or on a sample for the
large capped runs, `sample_verify_ball`), catching any residual guard gap.

### 3.2 The canonical form (label-preserving isomorphism)

To make the BFS finite, nodes are quotiented by **label-preserving
isomorphism** — a vertex bijection preserving labels and the tetrahedron set.
`canonical_key(B)` is the lexicographically-smallest tet-id representation over
all label-preserving vertex orderings (permutations within each label class),
prefixed by the sorted label signature.  It is a **complete invariant**: two
balls have equal keys iff they are label-preserving-isomorphic.  Cost is
`Πᵢ |classᵢ|!` permutations — cheap for the small balls §25.2 is tested on
(budget ≤ 7).

### 3.3 A methodological correction: BFS-from-one-seed is tautologically connected

A subtle point that shaped this log: a BFS from a single seed explores, by
definition, **that seed's connected component** — so reporting "1 component"
from a single-seed BFS is **tautological** and evidences nothing about whether
*other* components exist.  (The first draft of the analysis fell into exactly
this trap.)  The non-tautological test is the **independent-target panel**
(exp46 §C): construct balls by *other means* (single tets with all labelings,
bipyramids, `realize_glued` carriers) and ask whether their canonical keys lie
in the explored graph.  Reachability of independently-constructed targets is
genuine evidence for connectivity; reachability within a single BFS frontier is
not.

---

## 4. The label-transformation mechanism (the surprise)

### 4.1 The path `T(1,1,1,1) → T(0,0,0,0)`

The single most illuminating object in the log.  `T(1,1,1,1)` (a tetrahedron,
four `1`-vertices, `Φ = 4`) and `T(0,0,0,0)` (four `0`-vertices, `Φ = 0`) are
connected by an **8-move** ball-preserving path:

```
step  tets  verts  Φ   labels              move
 0     1     4     4   [1,1,1,1]           (seed)
 1     3     5     3   [0,1,1,1,1]         b1→3  (add a 0-vertex on a face)
 2     1     4     1   [0,1,1,1]           b3→1  (collapse a now-collapsible 1-vertex)
 3     3     5     1   [0,0,1,1,1]         b1→3
 4     1     4     0   [0,0,1,1]           b3→1
 5     3     5     0   [0,0,0,1,1]         b1→3
 6     1     4     0   [0,0,0,1]           b3→1
 7     3     5     0   [0,0,0,0,1]         b1→3
 8     1     4     0   [0,0,0,0]           b3→1
```

It is four `(b1→3, b3→1)` pairs, each **trading one `1`-vertex for one
`0`-vertex**.  The total defect telescopes to `Φ(start) − Φ(end) = 4 − 0 = 4`,
checked.

### 4.2 Why there is no rigid-core obstruction

The natural worry (which this log's first draft espoused, wrongly) is that the
**original** vertices of a tetrahedron are *rigid* — non-collapsible, because
each sits in three boundary triangles with three distinct bulk apices, so no
`3→1` can remove it — and therefore their labels are component-invariants,
obstructing §25.2.  The path above refutes this: **a boundary stellar
subdivision changes the original vertices' bulk-incidence and makes them
collapsible.**  After step 1 (subdividing face `{a,b,c}`), the opposite vertex's
three incident tetrahedra now share a single apex, and step 2 collapses it.
There is no rigid "core" of permanently-non-collapsible vertices; subdivision
dissolves the rigidity.  Hence even the boundary label structure is not an
obstruction, and `Φ`-equality does not hide a label-invariant separator.

This is the positive content of §25.2 in the small: the move set is rich enough
to transform any ball into any other (within budget), labels included.

---

## 5. Verified results (exp46, 25/25 PASS)

```
§A  the two missing PL guards (3→2, boundary 3→1)        (10 checks)
    3→2 demo: 7-tet ball, edge {0,2} spine, equator {1,3,4} already shared
       guarded is_valid_3_2 / find_3_2_edges REJECT the site
       unguarded move WOULD give a non-ball (face {1,3,4} in 3 tets)
    b3→1 demo: 7-tet ball, vertex 5 degree-3, ring {2,3,4} already a face
       guarded find_boundary_3_1_vertices REJECTS it
       unguarded collapse WOULD close the boundary (3-sphere, not a ball)
    guarded enumeration: 0 non-balls over 1500 fully-checked nodes

§B  the defect telescopes — §25.2 is pure reachability     (2 checks)
    Σ Δ(mᵢ) == Φ(start) − Φ(end) on 200 random paths
    every Φ-equal path is automatically defect-zero

§C  the ball graph is connected — §25.2 holds in the small (4 checks)
    exhaustive {0,1} graph (≤6 verts, ≤8 tets): 274 nodes, 1254 edges, 1 comp
    independent panel: 11/11 balls reachable from T(1,1,1,1)
    cross-seed: T(1,1,1,1) in T(0,0,0,0)'s component; components coincide

§D  the label-transformation mechanism                     (4 checks)
    T(1,1,1,1) → T(0,0,0,0) in 8 moves (4× (b1→3, b3→1))
    uses only boundary stellar moves; b1→3/b3→1 counts balance
    total defect = 4 = Φ(1⁴) − Φ(0⁴)

§E  Φ-fibers non-trivial yet connected                     (3 checks)
    8 Φ-values realized by >1 non-isomorphic ball
        {0:164, 1:44, 2:23, 3:17, 4:10, 5:6, 6:6, 8:4}
    200 sampled Φ-equal non-iso pairs all mutually reachable, all defect-zero

§F  the strong version — intermediate-size statistics      (2 checks)
    400 Φ-equal pairs: mean distance 5.2 (max 12)
    mean max-intermediate tets 5.9 (max 8 = budget cap)
```

The exhaustive `{0,1}` graph realizes **14 782** Φ-equal non-isomorphic pairs,
**all 14 782** mutually reachable, **0** unreachable.

---

## 6. Headline findings

1. **The two inverse Pachner moves were under-guarded** (§A).  The `3→2` and
   boundary-`3→1` moves, as work-30 delivered them, silently produce a
   non-manifold complex or a closed 3-sphere when applied outside a genuine
   inverse context.  The symmetric guards (equatorial / ring face must be new)
   are added; `exp45` is 43/43 unchanged; the guarded enumeration is clean.
   This is the §12 instance of the recurring as-defined/as-needed correction,
   here at the inverse moves — surfaced by the very completeness enumeration
   this log builds.

2. **The defect telescopes; §25.2 is pure graph-reachability** (§B).  Along any
   path `Σ Δ(mᵢ) = Φ(K) − Φ(L)`, so `Φ(K) = Φ(L)` iff the path is
   defect-zero — automatically, for every path.  The local conservation law
   (eq. 21) is the local avatar; there is no extra arithmetic obstruction.
   §25.2 is exactly: *are `K` and `L` in the same connected component of the
   ball-preserving move graph?*

3. **The ball graph is connected in the small — §25.2 (literal) holds** (§C, §E).
   For the constant alphabet `{0,1}`, the exhaustive graph (274 nodes) is one
   component; an independent panel of 11 balls is fully reachable; all 14 782
   Φ-equal non-isomorphic pairs are mutually reachable.  The connectivity is
   non-tautological (independent targets, cross-seed), not a BFS artefact.

4. **There is no rigid-core obstruction** (§D).  The path `T(1,1,1,1) →
   T(0,0,0,0)` in 8 moves shows that boundary stellar subdivision makes
   original vertices collapsible, so even the boundary label structure is not
   a component-invariant.  The first draft of this log predicted such an
   obstruction; the enumeration refuted it.  This is the honest course
   correction.

5. **The strong version is open but measured** (§F).  Within budget, shortest
   connecting paths are short (mean 5.2 moves) with modest intermediate size
   (mean 5.9, max 8 tetrahedra).  Consistent with a polynomial bound, but not
   established: proving it needs the budget raised and the growth trend
   characterized.

---

## 7. Honest scope — what this log is NOT

This is the **operational core of §25.2** plus its resolution **in the small**.
The following are the **characterized remaining scope**:

* **§25.2 in full generality.**  The connectivity is verified *exhaustively*
  only up to budget 6 vertices / 8 tetrahedra (and a capped 1500-node check at
  budget 7/10).  A proof that no second component appears at larger budgets —
  i.e. that the move set is complete for *all* 3-balls, not just the small ones
  — is open.  The natural attack: show every ball reduces to a canonical
  single-tet representative (the `T(1,1,1,1) → T(0,0,0,0)` path of §D is the
  seed of such a reduction), then invoke Pachner's theorem for the interior.

* **The strong version (polynomial intermediate size).**  §25.2 asks not just
  for *a* ball-preserving path but for one whose intermediate complexes are
  bounded **polynomially** in the input sizes.  The measured statistics (§F)
  are consistent with this but the budget is too small to read off a growth
  trend.  Characterizing `max_intermediate_size` vs. input size as the budget
  scales is the direct sequel — and the place where a negative answer (a pair
  needing exponentially-large intermediates) would live.

* **Symbol alphabets.**  The exhaustive check is over the constant alphabet
  `{0,1}` (where `Φ` is an integer).  Symbol alphabets (`{0,1,a,b,…}`) explode
  the node count (each boundary stellar move tries every label); capped runs at
  `{0,1,a,b}` show the same single-component structure, but an exhaustive
  symbol check is out of reach without a smarter canonical-form / iso routine.
  The telescope identity and the guards are alphabet-independent; the
  connectivity claim is verified for constants and sampled for symbols.

* **Lean formalization.**  The two new guards (`is_valid_3_2`, the
   boundary-`3→1` ring-face guard) and the telescope identity
   `Σ Δ(mᵢ) = Φ(K) − Φ(L)` are precise statements; formalizing "the guarded
   inverse moves preserve ball-ness" and "the defect telescopes" as Mathlib
   theorems about simplicial complexes is a clean Lean target.

Each is sized to one work log; none is started here.

---

## 8. Process narrative

1. **Take the scope work-30 named.**  No phase-gate ambiguity: work-30 §13
   named §25.2 as the direct sequel, for the three reasons in §0.  The first
   step was to make it computational — build the move graph.

2. **The enumeration bit back, twice (§1).**  The very first probe — a BFS from
   `T(1,1,1,1)` — raised `AssertionError: move 3-2 produced a non-ball` within
   34 nodes; after fixing that, `move b3-1 produced a non-ball` within 274.
   Both were the same class of bug work-30 had fixed for the `2→3` move but not
   its inverse: a missing PL-admissibility guard.  The completeness enumeration
   is a far harsher test than exp45's "apply the inverse as an inverse" — it
   applies every move in every context.  This is the recurring
   as-defined/as-needed correction surfacing under enumeration pressure.

3. **The telescope identity, found by staring at the defect (§2).**  The first
   framing of §25.2 was "boundary moves cost a defect; a `Φ`-preserving
   sequence is one whose defects sum to zero — is that achievable?"  Writing
   out the sum made the telescope obvious: `Σ Δ(mᵢ) = Φ(K) − Φ(L)` always.  The
   "defects must cancel" framing dissolved — §25.2 is pure reachability.  This
   halved the problem.

4. **The methodological trap, caught (§3.3).**  The first connectivity analysis
   reported "1 component" from a single-seed BFS — tautologically true, since a
   BFS explores one component by definition.  The fix is the
   independent-target panel: construct balls by other means and ask whether
   they land in the graph.  This is the difference between "the BFS frontier is
   connected" (trivial) and "the whole space is one component" (the claim).

5. **The predicted obstruction, refuted (§4).**  The first theoretical pass
   predicted a "rigid-core" obstruction: original tetrahedron vertices are
   non-collapsible, so their labels are component-invariants, so `Φ`-equal balls
   with different label cores are unreachable → §25.2 (literal) is false.  The
   enumeration produced `T(0,0,0,0)` *in* `T(1,1,1,1)`'s component (distance 8),
   refuting the prediction: subdivision makes original vertices collapsible.
   The honest course correction — the obstruction theory was wrong, the graph is
   connected — is recorded in §4.2 rather than papered over.

6. **The strong version, scoped honestly (§7).**  The measured intermediate-size
   statistics are encouraging but the budget is too small to claim a polynomial
   bound.  Rather than overclaim, §F reports the measurements and §7
   characterizes the growth-trend characterization as the open sequel.

---

## 9. Reproducibility

```bash
# Environment A — Python + SymPy + Sage
source $HOME/miniforge3/bin/activate && conda activate apoly
python experiments/exp46_completeness.py          # the experiment (~25 s)
```

Exits 0 with **25/25 PASS**, no errors/tracebacks.  All headline numbers
reproduce: the two guards reject the demo sites and the unguarded moves would
give a non-ball / closed 3-sphere; the guarded enumeration is clean (0 non-balls
over 1500 nodes); `Σ Δ(mᵢ) = Φ(start) − Φ(end)` on 200 paths; the exhaustive
`{0,1}` graph is 274 nodes / 1 component; the 11-ball independent panel is fully
reachable; `T(1,1,1,1) → T(0,0,0,0)` in 8 moves; 14 782 Φ-equal pairs all
reachable; shortest-path mean distance 5.2, mean intermediate 5.9 tets.

The 44 prior experiments reproduce.  `exp45` (Pachner) is **43/43 unchanged**
despite the `pachner.py` edit — the two new guards are automatically satisfied
whenever the inverse moves are applied as genuine inverses (which is all exp45
does).  `exp22` (carrier), `exp41` / `exp44` (braid) exit 0.  Only
`apoly/pachner.py` (+75/−8: the guards + `is_valid_3_2`) and
`apoly/__init__.py` (+26: register `is_valid_3_2` and the new
`apoly.completeness` API) change among the prior modules; `apoly/completeness.py`
(~480 lines) and `experiments/exp46_completeness.py` are new.  **No Environment B
(Julia) and no Environment C (Lean)** — a Python-only log, consistent with the
geometric/carrier thread's discipline.

---

## 10. The phase gate — the characterized follow-up

With this log the §25.2 question is **made computational**, the inverse-move
correctness gap is **closed**, the telescope identity **reduces it to pure
reachability**, and the literal question is **answered in the small**
(connected; all Φ-equal pairs reachable).

* **What is done.**  `apoly.completeness.py`: the ball-preserving move graph
  (six moves, undirected, guarded); the label-preserving-iso canonical form;
  Φ-fiber partitioning; the telescope / path machinery; the independent-target
  reachability panel; the strong-version statistics.  `apoly/pachner.py`: the
  two missing inverse-move guards.  `exp46`: 25/25.

* **What is next (one work log each).**  (i) **§25.2 in full generality** —
  prove the connectivity persists at every budget; the natural route is a
  reduction-to-canonical-single-tet argument seeded by the §D path.  (ii)
  **The strong version** — raise the budget, characterize the
  `max_intermediate_size` growth trend; this is where a positive (polynomial
  bound) or negative (exponential blow-up) answer lives.  (iii) **Symbol
  alphabets** — exhaustive connectivity over a symbol alphabet needs a faster
  iso routine (nauty / canonical labelling) but would extend the literal result
  to the arithmetic (polynomial-label) setting.  (iv) **§25.3
  subdivision-invariant enrichments** — now attackable on the
  `state_sum` / `pentagon_pair` machinery (work-30) *and* the move graph (this
  log): solve the local Pachner-invariance polynomial equations and check the
  solutions' global behaviour on the connected graph.  (v) **Lean
  formalization** of the two new guards and the telescope identity.

The single highest-leverage next move is **(ii) the strong version**: it is the
part of §25.2 this log leaves genuinely open, the move graph + statistics
machinery is in place to measure it, and it is the natural test of whether the
small-case connectivity is a *polynomial* phenomenon (the useful answer) or
merely an *existential* one.  It is the direct sequel to this log.
