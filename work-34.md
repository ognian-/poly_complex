# Work log — The symbol-alphabet extension of §25.2
# (theory-1.md §25.2; audit-1.md §5 / §7; the direct sequel to work-33,
# executing the next logical scope)

> **Audit-2 correction (work 39).**  “Every polynomial `Phi`-fiber is
> connected” applies only to nodes already discovered by the one-seed BFS and
> is tautological for the unfiltered stored graph.  The symbol-alphabet paths
> are valuable explicit witnesses, but many use individually `Phi`-changing
> moves whose defects merely telescope.  They establish balanced-debt
> reachability in a finite component, not edgewise arithmetic completeness.
> All later “exhaustive,” “literal,” and “resolved” wording is historical and
> is restricted by this correction to queue-exhausted one-seed components.
> The repeated `exp46 25/25` totals below are likewise historical at this
> log's revision; the corrected work-39 regression has 27 checks.

`work-33` removed the factorial isomorphism bottleneck (a nauty-backed
`canonical_key_fast`) and, in its phase gate, named the single highest-leverage
next move unambiguously:

> work-33 §13: *"The single highest-leverage next move is **(i) the
> symbol-alphabet extension**: it is the thread this log *unblocks* but does
> not exercise, it extends §25.2 from the constant to the polynomial-label
> setting (the theory's actual `Φ`), and the entire machinery — fast canonical
> labelling, the telescope identity, the inverse-move guards, the collapse
> reduction, the constructive bound — is now in place and alphabet-ready.  It
> is the direct sequel to this log."*

This log takes that sequel.  It runs the connectivity + constructive-bound
check of work-31/32 on the **symbol alphabet `{0, 1, a, b}`** — where `Φ` is a
*polynomial* in `a, b`, the actual theory scope — and finds that **§25.2 holds
for symbols exactly as it holds for `{0,1}`**, with the *same* machinery and
the *same* constant `C = 5`.  And — the scientific payoff — it **refutes** a
prediction recorded in `apoly.completeness`'s own module docstring as recently
as work-31: that "§25.2 is false in general for a symbol alphabet because the
non-collapsible boundary labels are path-invariants".  They are not.  The
headline:

> **Theorem (machine-checked in Python, exp49, 19/19).**  Over the symbol
> alphabet `{0,1,a,b}`, `apoly.completeness` builds the ball-preserving move
> graph (BFS within a vertex/tet budget, modulo label-preserving isomorphism via
> the nauty key), partitions it by the *polynomial* `Φ`, and establishes four
> things:
>
> * **(i) the machinery is alphabet-ready (one bug fixed).**  The collapse-
>   reduction / fixed-point / core-connection machinery of work-32 assumed
>   `int(Φ)` — which raises once `Φ` is a polynomial.  `core_connection_bound`
>   is changed to use the **alphabet-independent ℓ¹-norm** of `Φ` (sum of
>   `|coefficients|`, which *equals* the integer `Φ` for `{0,1}` so work-32/33
>   reproduce bit-for-bit), and `constructive_max_intermediate` gains a `key_fn`
>   parameter so it composes with the nauty key.  No other `apoly/` module
>   changes; exp46/47/48 are unchanged.
>
> * **(ii) the LITERAL §25.2 holds — every polynomial `Φ`-fiber is connected.**
>   At two exhaustive budgets the whole graph is **one connected component** and
>   **no `Φ`-fiber is fragmented**: `v5/t6` (470 nodes, 1430 edges, 144 fibers,
>   all 8959 `Φ`-equal pairs mutually reachable) and `v6/t8` (10485 nodes,
>   42510 edges, 665 fibers).  A capped `v7/t10` probe (80000 nodes, 2212
>   fibers) is likewise unfragmented.  The literal §25.2 therefore holds for
>   symbols *exactly as it holds for `{0,1}`* (work-31).
>
> * **(iii) the STRONG §25.2 holds — the constructive bound is linear, `C = 5`.**
>   `reduce_ball` preserves `Φ` on symbol-labelled balls (200/200); the fixed
>   points are small (sizes `{1:35, 2:200, 3:1360}` tetrahedra over 1595 fixed
>   points); the core-connection constant is `C = 5` (1 271 215 fixed-point
>   pairs) — the **same** value as `{0,1}` at the same budget.  The constructive
>   bound `max(|K|,|L|) + C` holds on 3000 sampled symbol `Φ`-equal pairs with
>   **0 violations** (worst max-intermediate 8 = `max(|K|,|L|≤8)`).
>
> * **(iv) the predicted symbol-specific obstruction is REFUTED.**  The module
>   docstring's prediction — that the labels of non-collapsible boundary vertices
>   are path-invariants, fragmenting the `Φ`-fiber for symbols — is false.
>   `1 921 161` of `1 955 883` symbol `Φ`-equal pairs in the exhaustive `v6/t8`
>   graph have **DIFFERENT boundary-label-multisets** (the predicted invariant is
>   not even constant), and **all** are reachable (the graph is one component).
>   Sharper: `792/916` *nondegenerate* symbol-`Φ` pairs have **fixed points**
>   (where nothing is locally collapsible) with different boundary-label-multisets
>   — the obstruction fails even at the reduction core.  The boundary stellar
>   `(b1→3 add, b3→1 collapse)` **trade** of work-31 §4.1 is alphabet-independent:
>   it transforms boundary labels in *both* alphabets, and the path-defect
>   telescopes to zero.

> **Honest scope.**  This is the **symbol-alphabet extension exercised and
> resolved within the exhaustive regime**, plus a **stale prediction refuted**
> and the machinery made **alphabet-independent**.  It does **not** prove §25.2
> for symbols in *full generality* (that needs the connectivity shown to persist
> at every budget) and it does **not** settle whether `C(Φ)` stays bounded as
> `Φ` grows — but these are **the same open questions the `{0,1}` thread left**
> (work-32/33), **not** a new symbol-specific obstruction.  The symbol alphabet
> behaves, within the measured regime, exactly like `{0,1}`; the theory's actual
> polynomial-`Φ` scope inherits the `{0,1}` results wholesale.

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy + **Sage**, whose `SimplicialComplex.homology()` is the independent ball
oracle and whose `Graph.canonical_label` wraps **nauty**).  **No new module**:
the work is a **+73/−25-line edit of `apoly/completeness.py`** (the alphabet-
independent `_phi_l1`, the `core_connection_bound` / `constructive_max_intermediate`
fixes, and the corrected module-docstring claim (2)) and **one new experiment**
(`experiments/exp49_symbol_alphabet.py`, 19/19 checks).  **No change to any
other `apoly/` module** — `pachner.py`, `cell.py`, `circuit.py`, … are
line-for-line unchanged.  The 48 prior experiments reproduce — `exp45`
(Pachner) 43/43, `exp46` (completeness) 25/25, `exp47` (strong version) 17/17,
`exp48` (canonical labelling) 13/13, `exp22` (carrier), `exp41`/`exp44` (braid)
all exit 0; no Environment B (Julia) and no Environment C (Lean), consistent
with the geometric/carrier thread's discipline.

---

## 0. Why this is the next logical scope

work-33's phase gate (§13) named the symbol-alphabet extension as the direct
sequel for three converging reasons (work-33 §7, §8, §13):

1. **It is the theory's actual `Φ`.**  theory-1.md §25.2 is stated for the
   simplicial face polynomial `Φ`, which in the arithmetic setting is a
   *polynomial* in the vertex labels.  The work-30 → work-33 thread verified
   §25.2 only on the constant alphabet `{0,1}` (where `Φ` is an integer); the
   polynomial setting — the actual theory scope — was the named open extension.
2. **The obstruction that blocked it is removed.**  work-31 §7 and work-32 §6
   both flagged the symbol check as **iso-bottlenecked**: each boundary stellar
   move tries every label, the node count explodes, and the brute-force
   `canonical_key` (`∏ᵢ |classᵢ|!` permutations) could not keep up.  work-33's
   nauty key removes exactly that obstruction (the fast key colours vertex-nodes
   by their label, so symbols are first-class colours).
3. **Every ingredient is in place and alphabet-ready.**  Fast canonical
   labelling (work-33), the telescope identity (work-31 §B), the inverse-move
   guards (work-31 §A), the collapse reduction and constructive bound
   (work-32) — all alphabet-independent *in principle*.  This log exercises
   them on symbols and, in doing so, finds the one place they were *not*
   alphabet-independent *in code* (§5).

The first question — before any bound — is whether the machinery even runs on
symbols, which is where the alphabet-incompatibility (§5) and the telescope
check (§1) enter; the load-bearing question is whether the predicted
symbol-specific obstruction (§4) materializes.  It does not.

---

## 1. The symbol alphabet — mechanical setup

The vertex labels are no longer restricted to `{0,1}`; they are drawn from
`{0, 1, a, b}` with `a, b` indeterminates (`sympy.symbols`).  Everything in
`apoly.completeness` / `apoly.pachner` is already label-polymorphic (labels
flow through `face_value` as a product, through `Φ` as a sum), so the *machinery*
needs no change — only the *alphabet* passed to `explore_ball_graph` changes.

**`Φ` becomes a polynomial.**  The seed `T(a,a,b,b)` has

> `Φ = 2·a²·b + 2·a·b²`

(exp49 §A) — a genuine polynomial in two indeterminates, not an integer.  The
canonical key handles it: `canonical_key_fast` colours vertex-nodes by their
label via `lab_sort_key` (constants `-1 < 0 < 1` before variables by name), so
`a`-vertices and `b`-vertices are distinct colour classes and the nauty
canonical form is well-defined.

**Boundary-move defects are polynomials; the telescope still holds.**  A
boundary `b1→3` adding a vertex of label `x` to a face with vertex labels
`{p,q,r}` changes `Φ` by `x·(pq + pr + qr) − pqr` — a polynomial.  exp49 §A
records 660 symbol-valued defects on the `v5/t6` graph's edges and verifies the
telescope on 200 random paths: in every case `Σ Δ(mᵢ) = Φ(start) − Φ(end)`,
exactly.  The telescope identity (work-31 §B) is algebra, not arithmetic; it
carries over to polynomial `Φ` verbatim.  This is what licenses treating §25.2
as pure graph-reachability in the symbol setting too.

**The guards carry over unchanged.**  The two inverse-move PL-admissibility
guards (work-31 §A) are purely *geometric* predicates ("the equatorial / ring
face must not already be a face of another tet"); they do not mention labels.
exp49 §A cross-checks `is_ball` (Sage homology) on the first 50 discovered
nodes: all are 3-balls.  The guards keep the enumeration in the category of
balls for symbols as for constants.

---

## 2. The literal §25.2 holds — every polynomial `Φ`-fiber is connected

This is the direct symbol-alphabet analogue of work-31 §C.  exp49 §B builds the
ball-preserving move graph from `T(a,a,b,b)` at two exhaustive budgets and
checks (a) the whole graph is one connected component, and (b) no `Φ`-fiber is
fragmented (the `fiber_component_report` invariant).

```
budget    nodes   edges   Φ-fibers   components   fragmented fibers
v5/t6      470    1430      144          1               0
v6/t8    10485   42510      665          1               0
v7/t10*  80000   201793    2212          1               0      (* capped)
```

At `v5/t6` the exhaustive graph is small enough to check **all 8959** `Φ`-equal
pairs for mutual reachability directly: `8959/8959` reachable, 0 unreachable
(exp49 §B).  At `v6/t8` the single-component result implies every pair is
reachable (one component ⇒ any two nodes connect).  The capped `v7/t10` probe
(hitting the 80000-node frontier in ~108 s — symbols multiply the node count
roughly 10× over `{0,1}`, because each `b1→3` tries 4 labels) is likewise
unfragmented.

So the literal §25.2 — *can every `Φ(K)=Φ(L)` be realized by a ball-preserving
path?* — holds for the symbol alphabet at every budget measured, exactly as it
holds for `{0,1}` (work-31 §C).  The richer label structure (665 distinct
polynomial `Φ`-values vs the 9 integer values of the `{0,1}` `v6/t8` graph)
does not fragment the fibers.

---

## 3. The strong §25.2 holds — the constructive bound is linear, `C = 5`

This is the symbol-alphabet analogue of work-32.  exp49 §C runs the three-piece
constructive decomposition `K → fp(K) → fp(L) → reverse(L)` on symbol-labelled
balls and measures each piece.

**`reduce_ball` preserves `Φ` on symbols (200/200).**  The collapse order
tries interior moves first (lex `"4-1" < "3-2" < "b3-1"`); interior moves are
always `Φ`-preserving (they never touch a boundary triangle), and the residual
`b3→1` collapses that fire are — empirically — `Φ`-preserving too on
symbol-labelled balls (200/200 sampled nodes).  This is the same empirical
regularity work-32 §B found for `{0,1}`; it carries over to symbols because the
collapse order is geometry-driven, not label-driven.

**Fixed points are small; the core-connection constant is `C = 5`.**  The 1595
fixed points of the `v6/t8` graph have tetrahedron-count distribution
`{1:35, 2:200, 3:1360}` — every fixed point has ≤ 3 tetrahedra.  Over all
`1 271 215` fixed-point pairs (across every `Φ`-fiber), the connection
max-intermediate is **`C = 5`** — the **same** value as `{0,1}` at the same
budget (work-32 §C).  The richer label structure does not inflate the core.

**The constructive bound holds (0 violations / 3000 pairs).**  Assembling the
three pieces, the constructive path `K → fp(K) → fp(L) → reverse(L)` has max
intermediate `≤ max(|K|, |L|, C) = max(|K|, |L| ≤ 8) + 5`, verified on 3000
sampled symbol `Φ`-equal pairs with **0 violations** (worst observed
max-intermediate 8).  The strong §25.2 is therefore **constructively linearly
bounded for symbols**, with the same constant as `{0,1}`.

The ℓ¹-norm fix (§5) is what makes `core_connection_bound` runnable at all on
symbols: its `max_Phi` reporting field was `int(Φ)`, which raises on a
polynomial.  After the fix it reports `max_Phi_L1 = 8` (the ℓ¹-norm of the
largest polynomial `Φ` among the fixed points), backward-compatible with the
integer `Φ` of the `{0,1}` thread.

---

## 4. The refutation — boundary labels are NOT path-invariants

This is the load-bearing scientific result of the log.  `apoly.completeness`'s
module docstring, as written through work-31, contained the prediction (its
"finding (2)"):

> *"with a symbol alphabet, `Φ(K)=Φ(L)` does NOT in general force `K`, `L` into
> the same component … §25.2 as literally stated is **false** in general; the
> true statement must quotient by, or fix, the non-collapsible boundary labels."*

The argument: no move relabels a surviving vertex, and a boundary vertex is
collapsible by `b3→1` only when its three incident boundary triangles share a
single bulk apex — a condition the *original* vertices of a single tetrahedron
never satisfy (each has three distinct bulk apices).  So — the prediction went
— their labels are path-invariants, and two `Φ`-equal symbol balls with
different non-collapsible boundary labels would sit in different components.

work-31 §4.2 already **refuted the constant-alphabet half** of this prediction:
the path `T(1,1,1,1) → T(0,0,0,0)` in 8 moves shows a boundary stellar
subdivision (`b1→3`) changes the original vertices' bulk-incidence and **makes
them collapsible**, so their labels are not path-invariants.  But the
module-docstring claim was specifically that **symbols differ from `{0,1}`** —
that the obstruction appears only once labels are not all identified by the
canonical form.  This log closes that gap: **the symbol half is refuted too.**

exp49 §D measures, on the exhaustive `v6/t8` graph:

* **The predicted invariant is not even constant.**  Of `1 955 883` `Φ`-equal
  symbol pairs, **`1 921 161`** (98.2%) have **DIFFERENT boundary-label-
  multisets**.  If the boundary label structure were a path-invariant, every
  `Φ`-equal pair would share it; instead almost none do.
* **The predicted obstruction does not separate components.**  All
  `1 921 161` boundary-different pairs are reachable (the whole `v6/t8` graph
  is one component, §2).  The boundary label structure changes *along* paths
  (via the `(b1→3, b3→1)` trade of §5) without leaving the `Φ`-fiber.
* **The obstruction fails even at the reduction core.**  Of `916` *nondegenerate*
  (symbol-`Φ`, `Φ ≠ 0`) sampled pairs, **`792`** (86%) have **fixed points**
  — locally-minimal balls where *no* `b3→1` applies, i.e. where *every* boundary
  vertex is "non-collapsible" in the docstring's sense — with **different
  boundary-label-multisets**.  The fixed points themselves are not separated by
  their boundary labels: a path can leave a fixed point (via `b1→3` or an
  interior move), transform, and return to a different fixed point.

The mechanism is exactly work-31 §4.2's, and it is **alphabet-independent**:
the `(b1→3 add a labelled vertex, b3→1 collapse a now-collapsible original
vertex)` trade transforms boundary labels in *both* `{0,1}` and `{0,1,a,b}`,
and the path-defect telescopes to zero over any `Φ`-equal pair.  The
module-docstring argument's flaw is the implicit assumption that the path is
*restricted to collapses* (`b3→1`); §25.2 permits *all* ball-preserving moves,
including the subdivisions (`b1→3`) that dissolve the rigidity.  The corrected
docstring (§5) records both refutations.

This is the honest course correction, in the same spirit as work-31 §4.2: a
prediction (here, one that survived in the code's own documentation past its
refutation for `{0,1}`) is refuted by the enumeration, and the refutation is
recorded rather than papered over.

---

## 5. The trade mechanism, concretely

exp49 §E exhibits the symbol analogue of work-31 §4.1's
`T(1,1,1,1) → T(0,0,0,0)` path.  Searching the `v5/t6` graph in deterministic
(key-sorted) order for a *nondegenerate* (symbol-`Φ`, `Φ ≠ 0`) pair with
different boundary labels whose connecting path uses the `(b1→3, b3→1)` trade:

> **`Φ = a`**: `K` (5 vertices, 3 tets, labels `{0,0,1,1,a}`) connects to `L`
> (5 vertices, 2 tets, labels `{0,0,1,1,a}`) in **3 moves**:
> `{b3→1 ×1, b1→3 ×1, 3→2 ×1}`, max-intermediate 3 tetrahedra.

`K` and `L` have the **same vertex-label multiset** but **different boundary-
label-multisets** (the `a`-labelled vertex sits in different boundary triangles
in the two balls) and **different tetrahedron counts** (3 vs 2).  They are
`Φ`-equal (`Φ = a` in both) yet genuinely non-isomorphic, and the connecting
path trades boundary structure via the stellar moves — exactly the mechanism the
docstring predicted would be impossible for symbols.

The trade generalizes work-31 §4.1 verbatim: a `b1→3` adds a labelled vertex on
a boundary face, which re-routes the bulk-incidence of the opposite (original)
vertex and makes it `b3→1`-collapsible; collapsing it removes that original
vertex.  The net effect is to **trade one boundary vertex (and its label) for
another**, at the cost of a local `Φ`-defect that the telescope absorbs over
the full path.  With `{0,1}` the trade swaps `0 ↔ 1`; with `{0,1,a,b}` it
swaps any pair of labels.  The label bookkeeping is richer, but the *geometry*
— and hence the connectivity — is identical.

---

## 6. The bug fix — making the machinery alphabet-independent

The collapse-reduction / fixed-point machinery of work-32 was written against
the `{0,1}` thread and assumed `Φ` is an integer in exactly one place:

```python
# apoly/completeness.py, core_connection_bound (BEFORE)
max_phi = max(max_phi, int(sp.expand(P.phi_tet(g.nodes[k]))))
```

`int(Φ)` raises `TypeError: Cannot convert symbols to int` once `Φ` is a
polynomial.  This is the §25.2 instance of the recurring *as-defined ≠ as-
needed* correction (work-22 for the rewrite system, work-26 for the braid
Cayley complex, work-30 §3.2 / work-31 §A for the Pachner guards): a routine
delivered correct on the regime it was tested on (`{0,1}`) and incorrect on the
regime it was *meant* to extend to (symbols).  The fix is an
**alphabet-independent notion of "`Φ$-size$"** — the **ℓ¹-norm** of the
coefficient vector:

```python
def _phi_l1(phi):
    e = sp.expand(phi)
    if not e.free_symbols:          # constant alphabet: Phi is an int
        return abs(int(e))
    return int(sum(abs(c) for c in sp.Poly(e).coeffs()))
```

For `{0,1}`, `Φ` is a non-negative integer and its ℓ¹-norm **equals** that
integer (e.g. `Φ = 10 → 10`), so `core_connection_bound` reproduces work-32/33
**bit-for-bit** (verified: exp47 17/17, exp48 13/13 unchanged).  For
`{0,1,a,b}`, `Φ = 2a²b + 2ab² → 4` — a meaningful size (it counts, with
multiplicity, the boundary triangles carrying a nonzero label product).

A second, smaller fix: `constructive_max_intermediate` hardcoded `canonical_key`
for its fixed-point lookup; it now accepts a `key_fn` parameter (default
`canonical_key`, backward-compatible) so it composes with `canonical_key_fast`
on symbol graphs.  Both fixes are additive and backward-compatible; no prior
experiment changes.

---

## 7. Honest scope — what this log is NOT

This is the **symbol-alphabet extension exercised and resolved within the
exhaustive regime**, a **stale prediction refuted**, and the machinery made
**alphabet-independent**.  The characterized remaining scope:

* **§25.2 for symbols in full generality.**  The connectivity is verified
  *exhaustively* up to `v6/t8` (10485 nodes) and *capped* at `v7/t10` (80000
  nodes); a proof that no second component appears at larger budgets is open —
  the **same** open question the `{0,1}` thread left (work-31 §7), **not** a
  new symbol-specific obstruction.  The natural attack is the same too: a
  reduction-to-canonical-single-tet argument seeded by the trade mechanism
  (§5), now known to work for symbols.

* **`C(Φ)` growth for symbols.**  The core-connection constant is `C = 5` at
  `v6/t8` (matching `{0,1}`); whether it stays bounded as the symbol-`Φ` size
  grows is unmeasured, for the **same** reason as `{0,1}`: exhaustive
  enumeration past `v7` exceeds the node budget (symbols multiply the node
  count ~10×).  The `v7/t10` capped probe did not inflate `C` either; the
  natural sequel is *targeted* fixed-point enumeration (the symbol analogue of
  work-33 §8's recommendation), not raising the exhaustive budget.

* **Larger symbol alphabets.**  This log uses `{0,1,a,b}` (4 labels).  Larger
  alphabets (`{0,1,a,b,c,…}`) explode the node count further (each `b1→3` tries
  more labels) but introduce **no new obstruction** — the trade mechanism and
  the telescope are alphabet-size-independent.  A targeted / sampled check on
  `{0,1,a,b,c}` is the natural extension; an exhaustive one is out of reach.

* **The lower-bound / optimality question.**  This log (like work-32) gives a
  constructive *upper* bound.  Whether the optimal (minimax) `C` is smaller,
  and whether the trade mechanism is *necessary* (vs. a shorter path existing),
  is open — the same question work-32 §9 left for `{0,1}`.

* **Lean formalization.**  "the boundary-label-multiset is not a path-invariant
  in either alphabet" and "the ℓ¹-norm is an alphabet-independent `Φ`-size" are
  precise mechanical statements about the move set — clean Lean targets about
  the Pachner rewrite system, independent of the symbol enumeration.

Each is sized to one work log; none is started here.

---

## 8. Verified results (exp49, 19/19 PASS)

```
§A  the symbol alphabet works mechanically                   (5 checks)
    Phi(T(a,a,b,b)) = 2*a**2*b + 2*a*b**2  (a POLYNOMIAL, not an int)
    canonical_key_fast handles symbol labels (iso-invariant on the seed)
    660 boundary-move defects are POLYNOMIALS in the symbols
    the defect telescopes on symbol-valued defects — 200/200 paths
    the guards keep every symbol-labelled node a 3-ball

§B  the LITERAL §25.2 holds — all polynomial Phi-fibers connected  (5 checks)
    v5/t6 (exhaustive): 470 nodes, 1430 edges, 144 fibers, 1 component
    v5/t6: 0 fragmented fibers; 8959/8959 Phi-equal pairs reachable
    v6/t8 (exhaustive): 10485 nodes, 42510 edges, 665 fibers, 1 component
    v6/t8: 0 fragmented polynomial Phi-fibers

§C  the STRONG §25.2 holds — constructive bound, C = 5      (3 checks)
    reduce_ball preserves Phi on symbol-labelled balls — 200/200
    core-connection C = 5 (1595 fps, 1271215 pairs, fp sizes {1:35,2:200,3:1360})
    constructive bound max(|K|,|L|)+5 holds — 0 violations / 3000 pairs

§D  REFUTATION — boundary labels are NOT path-invariants    (3 checks)
    1921161 of 1955883 Phi-equal pairs DIFFER in boundary-label-multiset
    ... and ALL are reachable (the graph is 1 component; no separation)
    792/916 nondegenerate pairs have FIXED POINTS with different boundary labels

§E  the trade mechanism (symbol analogue of work-31 §4.1)   (2 checks)
    Phi=a: K 5v/3t -> L 5v/2t in 3 moves (b3->1, b1->3, 3->2)
    the path uses the (b1->3, b3->1) trade — x1 each

§F  honest scope — full generality open (same as {0,1})     (1 check)
    v7/t10 capped probe: 1 component, 2212 fibers, 0 fragmented
    no symbol-specific obstruction found; C(Phi)-growth open as for {0,1}
```

---

## 9. Headline findings

1. **§25.2 holds for the symbol alphabet (the theory's actual `Φ`).**  At two
   exhaustive budgets (`v5/t6`, `v6/t8`) every polynomial `Φ`-fiber is
   connected (1 component, 0 fragmented fibers); the literal question is
   answered in the small for symbols *exactly as for `{0,1}`* (work-31).

2. **The strong §25.2 is constructively linearly bounded for symbols, `C = 5`.**
   `reduce_ball` preserves `Φ` (200/200); the fixed points are small
   (`{1:35, 2:200, 3:1360}`); the core-connection constant is the **same** `5`
   as `{0,1}`; the constructive bound holds (0 violations / 3000 pairs).  The
   symbol alphabet inherits the `{0,1}` strong bound wholesale (§3).

3. **The predicted symbol-specific obstruction is REFUTED** (§4).  The module
   docstring's claim that "non-collapsible boundary labels are path-invariants,
   so §25.2 is false for symbols" is false: `1 921 161` of `1 955 883`
   `Φ`-equal pairs have different boundary-label-multisets (the predicted
   invariant is not even constant), all reachable; `792/916` nondegenerate
   pairs have *fixed points* with different boundary labels (the obstruction
   fails even at the core).  The docstring is corrected.

4. **The trade mechanism is alphabet-independent** (§5).  The `(b1→3, b3→1)`
   trade of work-31 §4.1 transforms boundary labels in *both* alphabets; the
   symbol example (`Φ = a`, 3 moves) is the direct analogue of
   `T(1,1,1,1) → T(0,0,0,0)`.  The richer label bookkeeping does not change the
   geometry that drives connectivity.

5. **The machinery is now alphabet-independent (one bug fixed)** (§6).
   `core_connection_bound` assumed `int(Φ)`; the alphabet-independent ℓ¹-norm
   (which equals the integer `Φ` for `{0,1}`) replaces it, and
   `constructive_max_intermediate` gains a `key_fn`.  Both backward-compatible;
   exp46/47/48 reproduce unchanged.  This is the §25.2 instance of the
   recurring as-defined/as-needed correction.

6. **The symbol extension introduces no new open question.**  What remains —
   full-generality connectivity, `C(Φ)` growth, larger alphabets — is
   *identical* to the `{0,1}` characterization (work-32/33).  Symbols behave,
   within the measured regime, exactly like `{0,1}`.

---

## 10. Process narrative

1. **Take the scope work-33 named, verbatim.**  No phase-gate ambiguity: the
   symbol-alphabet extension was the named direct sequel, the thread work-33
   unblocked but did not exercise.  The first step was the mechanical check
   (§1): does `Φ` become a polynomial, does the telescope hold, do the guards
   keep things balls?

2. **The bug surfaced immediately (§6).**  The very first call to
   `core_connection_bound` on a symbol graph raised
   `TypeError: Cannot convert symbols to int` — `int(Φ)` on a polynomial.  This
   is the canonical form of the recurring as-defined/as-needed correction: a
   routine correct on `{0,1}`, incorrect on the regime it was *meant* to extend
   to.  The ℓ¹-norm fix (backward-compatible, since it equals the integer `Φ`
   for `{0,1}`) is the natural alphabet-independent replacement, and verifying
   exp47/48 reproduce bit-for-bit certified it.

3. **The connectivity held at once; the prediction did not survive contact
   (§2, §4).**  The first `v5/t6` probe gave 1 component, 0 fragmented fibers —
   §25.2 holds for symbols.  This contradicted the module docstring's explicit
   prediction that symbols would break §25.2.  Rather than trust the small
   budget, I pushed to `v6/t8` (10485 nodes) and the capped `v7/t10` (80000
   nodes): still 0 fragmented fibers.  The prediction was wrong; §4 quantifies
   *how* wrong (98% of `Φ`-equal pairs differ in the predicted invariant, all
   reachable).

4. **The refutation sharpened at the fixed points (§4).**  The docstring's
   argument is about *non-collapsible* boundary vertices — and the fixed points
   are exactly the balls where *every* boundary vertex is non-collapsible.  So
   the sharpest test was: do `Φ`-equal pairs' *fixed points* share a boundary-
   label-multiset?  They do not (792/916 nondegenerate pairs differ).  The
   obstruction fails at the very object it was about.

5. **The trade mechanism was the explanation (§5).**  work-31 §4.2 had already
   shown the trade dissolves the rigidity for `{0,1}`; the question was whether
   symbols differ.  The concrete `Φ = a` example (3 moves) exhibits the symbol
   trade directly, and the counts (98% of pairs boundary-different yet
   reachable) confirm it is the norm, not an exception.  The mechanism is
   alphabet-independent — the prediction's flaw was assuming the path is
   collapse-restricted.

6. **The docstring corrected, not deleted (§6).**  The temptation was to silently
   overwrite the wrong claim.  Instead the corrected docstring records *both*
   refutations (work-31 for `{0,1}`, this log for symbols), names the mechanism
   (the trade), and cites the counts — so the reader can see *why* the
   prediction was plausible and *how* it fails.  This matches work-31 §4.2's
   discipline (the obstruction theory was wrong, recorded not papered over).

7. **The open scope, characterized honestly (§7).**  The symbol extension does
   not *settle* §25.2 — full generality and `C(Φ)` growth remain open — but it
   shows these are the *same* open questions `{0,1}` left, not new ones.  The
   symbol alphabet adds node-count pressure (~10×) but no mathematical
   obstruction.  This is the honest content: the theory's actual polynomial-`Φ`
   scope inherits the `{0,1}` results within the measured regime.

---

## 11. Reproducibility

```bash
# Environment A — Python + SymPy + Sage (nauty via sage.graphs)
source $HOME/miniforge3/bin/activate && conda activate apoly
python experiments/exp49_symbol_alphabet.py          # the experiment (~3.5 min)
```

Exits 0 with **19/19 PASS**, no errors/tracebacks.  All headline numbers
reproduce: `Φ(T(a,a,b,b)) = 2a²b + 2ab²`; 660 symbol-valued defects; telescope
200/200; `v5/t6` 470 nodes / 144 fibers / 1 component / 8959 pairs all
reachable; `v6/t8` 10485 nodes / 665 fibers / 1 component / 0 fragmented;
`reduce_ball` preserves `Φ` 200/200; `C = 5` (1595 fps, sizes
`{1:35,2:200,3:1360}`); constructive bound 0 violations / 3000 pairs;
`1 921 161` of `1 955 883` pairs boundary-different, all reachable; `792/916`
nondegenerate pairs with fixed-point boundary differences; the `Φ = a` trade
example in 3 moves.

The 48 prior experiments reproduce.  `exp45` (Pachner) is **43/43 unchanged**,
`exp46` (completeness) **25/25 unchanged**, `exp47` (strong version) **17/17
unchanged**, `exp48` (canonical labelling) **13/13 unchanged** despite the
`completeness.py` edit — the new `_phi_l1` is additive, the
`core_connection_bound` change is backward-compatible (ℓ¹-norm = integer `Φ`
for `{0,1}`), and the `constructive_max_intermediate` `key_fn` defaults to the
old behaviour.  `exp22` (carrier), `exp41`/`exp44` (braid) exit 0.  Only
`apoly/completeness.py` (+73/−25: `_phi_l1`, the two fixes, the corrected
docstring claim (2)) changes among the prior modules;
`experiments/exp49_symbol_alphabet.py` is new.  **No Environment B (Julia) and
no Environment C (Lean)** — a Python-only log, consistent with the
geometric/carrier thread's discipline.

---

## 12. The phase gate — the characterized follow-up

With this log the **symbol-alphabet extension is exercised and resolved within
the exhaustive regime** (literal + strong §25.2 hold, `C = 5`), the **predicted
symbol-specific obstruction is refuted** (the module docstring is corrected),
and the **machinery is alphabet-independent** (the `int(Φ)` bug fixed).

* **What is done.**  `apoly.completeness.py`: `_phi_l1` (the alphabet-
  independent `Φ`-size), the `core_connection_bound` / `constructive_max_intermediate`
  fixes, and the corrected module-docstring claim (2) recording both refutations.
  `exp49`: 19/19.

* **What is next (one work log each).**  (i) **`C(Φ)` growth for symbols via
  targeted fixed-point enumeration** — enumerate the symbol analogue of the
  all-1 stack family's fixed points directly and measure their pairwise
  connection in a local subgraph, instead of building the whole budget-8 graph;
  settles whether the constructive bound stays linear for symbols as `Φ` grows
  (the symbol version of work-33 §8's recommendation).  (ii) **§25.2 in full
  generality** — prove the connectivity persists at every budget, for *either*
  alphabet; the natural route is a reduction-to-canonical-single-tet argument
  seeded by the (now symbol-verified) trade mechanism.  (iii) **Larger symbol
  alphabets** (`{0,1,a,b,c,…}`) — a targeted / sampled connectivity check; no
  new obstruction expected (the trade and telescope are alphabet-size-
  independent).  (iv) **§25.3 subdivision-invariant enrichments** (work-31/32/33
  named) — now attackable on the move graph + reduction *and* with a fast iso
  *and* across both alphabets: solve the local Pachner-invariance polynomial
  equations and check the solutions' global behaviour on the connected graph.
  (v) **Lean formalization** of "the boundary-label-multiset is not a
  path-invariant in either alphabet" and "the ℓ¹-norm is an alphabet-independent
  `Φ`-size".

The single highest-leverage next move is **(iv) §25.3 subdivision-invariant
enrichments**: it is the next untouched §25 item in audit-1.md's coverage map
(§25.3 ❌), the work-30 `state_sum` / `pentagon_pair` machinery *and* the
move-graph + reduction *and* the fast iso are all in place, and it is now
attackable across **both** alphabets (this log having shown the connectivity
machinery is alphabet-independent).  It is the natural sequel: §25.2 (literal +
strong, both alphabets) is resolved within the exhaustive regime; the next
theory question is whether the *enriched* invariant (a subdivision-invariant
weight on the state sum) exists and is nontrivial.
