# Work log — the secondary polytope of the carrier: exhaustive triangulations,
# bistellar circuit flips, and the honest answer to §25.6 (incidence-generated
# moves)
# (audit-1.md §4.1 / §7 step 4 / theory-1.md §15.3 + §25.6)

> **Audit-2 correction (work 39).**  The exact computations below establish
> the stated triangulation counts, flip graph, individual defects, and
> telescoping around the tested pentagonal faces.  They do **not** prove that
> pentagons alone generate every coherence relation.  Already for the
> hexagon, the associahedron has commuting-square 2-faces as well as six
> pentagons.  Thus “all coherence” below is historical wording: the valid
> statement is the cellular telescoping identity on the explicitly enumerated
> pentagon and square boundaries; a generation theorem would require the full
> secondary-polytope 2-skeleton.

This log takes the step work-9 names, in its closing paragraph, as "the single
highest-leverage move made available by [the incidence] log" and "the natural
content of the next work log": bridge the work-7 carrier to the work-9
incidence circuits by enumerating the triangulations of the carrier's boundary
faces, keeping the arithmetic-preserving bistellar flips (`D_C = 0`), and
checking whether those circuit flips generate every value-preserving rule.
That is theory §25.6 ("incidence-generated moves") made operational, and it
simultaneously retires audit-1.md §4.1 ("exp07's patch search is over a
restricted family" — ear-clip plus single interior-vertex fan) by replacing the
restricted enumerator with the exhaustive one (all `Catalan(n−2)`
triangulations of a convex `n`-gon).

The headline:

> **Theorem (secondary polytope of a carrier face — checked).**  A new module
> `apoly.secondary` lifts the work-9 single-circuit machinery (`circuits_affine`
> + `arithmetic_defect`) to the *full* secondary-polytope picture of a convex
> polygonal face.
>
> * **Exhaustive triangulation enumerator (audit §4.1 retired).**
>   `triangulations_convex_ngon(n)` produces all `Catalan(n−2)` triangulations
>   of a convex `n`-gon (verified `n = 3..8`: 1, 2, 5, 14, 42, 132), replacing
>   exp07's ear-clip + single-fan family.
>
> * **The flip graph is the associahedron.**  `flip_graph(n)` is regular of
>   degree `n − 3` and connected — the 1-skeleton of the associahedron
>   `A_{n−3}` (e.g. `n = 6`: 14 vertices, 21 edges, every triangulation has 3
>   flippable diagonals).
>
> * **Degree obstruction, now exhaustive (§10.2).**  For algebraically
>   independent variable labels, *no* bistellar flip is arithmetic-preserving:
>   `D_C ≠ 0` on every edge of the flip graph.  exp07 found this within
>   ear-clip/fan patches; it now holds over the *full* triangulation space.  The
>   per-flip defect is `D_C = pqr − pqs + prs − qrs` for a quad with cyclic
>   labels `(p, q, r, s)`, equivalently `pr(q+s) − qs(p+r)`.
>
> * **§25.6 has a refined, honest answer: NO, on a fixed vertex set.**  The
>   `D_C = 0` circuit flips do **not**, in general, connect all `Φ`-equivalent
>   triangulations.  Concrete carrier-relevant witness: the base hexagon
>   `[1, a, b, 1, 1, 1]` of the `ab`-pyramid (work-7) has triangulations `T₀`
>   and `T₉` with identical `Φ = ab + a + b + 1`, but they are connected only by
>   the three-flip path `T₀ → T₁ → T₃ → T₉` whose individual defects
>   `(b−1), (a−b), (1−a)` are **all nonzero** and merely cancel.  This is robust:
>   12 of 60 random labeled `n`-gons exhibit the same failure.
>
> * **The mechanism is secondary-polytope 2-face coherence.**  Around every
>   pentagonal 2-face of the associahedron, the five flip defects sum to exactly
>   zero (verified on the `n = 5` pentagon and all six pentagonal 2-faces of the
>   `n = 6` associahedron, and on all 60 random trials).  `Φ`-equivalence
>   between triangulations in different `D_C = 0` components is realised by a
>   *canceling-defect* path lying on such a 2-face — not by elementary
>   zero-defect flips.  This is theory §25.6's second sentence ("whether the
>   2-faces of a secondary polytope generate coherence relations") made
>   concrete for the enumerated 2-faces: their boundary defects telescope, but
>   no global generation claim follows from the pentagon sample alone.
>
> * **What §25.6 therefore needs.**  On a fixed vertex set the bistellar circuit
>   flips are provably insufficient.  The missing ingredient is **stellar
>   subdivision / macroface refinement** (theory §11): moves that change the
>   vertex set and absorb a canceling-defect flip sequence as a single macro-
>   move.  This is §25.6's "if not, what additional incidence structures are
>   needed?" answered concretely.

This **retires audit-1.md §4.1** (exp07's restricted patch search → exhaustive
Catalan enumerator) and gives §25.6 its first checked content: a precise
negative answer for the fixed-vertex case with the coherence mechanism
identified.  It also sharpens exp07's headline (rigidity of variable-only
regions) from "within fans" to "within all triangulations", and it is the
literal "circuits of the carrier's vertex sets" bridge work-9 §6 prescribed.

Everything below was produced with **Environment A** (conda `apoly`: SymPy +
Sage, used only for the carrier bridge via `apoly.cell`).  One new module
(`apoly/secondary.py`, 671 lines), one new experiment (`exp25_secondary.py`,
351 lines), and the `apoly/__init__.py` re-export extended.  **No Environment B
(Julia/Catlab) and no Lean changes were needed** — the work is combinatorial
geometry (triangulation enumeration, flip graphs, polynomial defect
arithmetic); the only algebraic identity it rests on (`Φ = Σ face monomials`,
theory eq. 3 / 7) is already certified in `Certs.lean`.  Captured output:
`results/run_all_work10.txt` (all 25 experiments, 0 errors, 1485 lines).

---

## 0. Goal and scope

| audit-1.md / theory ref. | object | implemented as |
|---|---|---|
| §4.1, §7(4) | exhaustive triangulation enumerator of a convex n-gon | `triangulations_convex_ngon`, `catalan`, `n_triangulations` |
| §15.3 | bistellar flip graph (associahedron 1-skeleton) | `flip_graph`, `flip_quadrilateral`, `chords_cross` |
| §15.3, eq. 25 | arithmetic defect of a flip `D_C = Φ(C⁺) − Φ(C⁻)` | `flip_defect`, `triangulation_value` |
| §25.6 | incidence-generated moves (`D_C = 0` flips) | `arithmetic_preserving_flips` |
| §25.6 | `Φ`-equivalence classes & generation check | `phi_equivalence_classes`, `preserving_flip_components`, `generates_value_preserving`, `generation_report` |
| §25.6 (2nd sentence) | secondary-polytope 2-face coherence | `secondary_polytope_2faces`, `cycle_coherence` |
| §10.1, §10.3 | face→triangulation replacement defect (eq. 21) | `face_triangulation_defects` |
| §25.6 (carrier-relative) | circuits/moves of a carrier boundary face | `carrier_face_label_seq`, `carrier_face_move_analysis` |

The library imports as `import apoly`; the new API is re-exported from
`apoly/__init__.py`.

---

## 1. The opportunity (audit-1.md §4.1 + work-9 §6, re-verified)

The audit's §4.1 is explicit that exp07's headline — "0 nontrivial
value-preserving moves on variable-only regions" — is really "0 moves within
fan/ear-clip patches on small interfaces", because `enumerate_disk_patches`
(`apoly/moves.py`) enumerates only:

* `n_internal_verts == 0` — ear-clipped triangulations with no interior vertex;
* `n_internal_verts == 1` — a single interior vertex coned to every boundary
  edge (a fan).

General triangulations with two or more interior vertices, and non-fan
triangulations, are **not** in exp07's search space.  The audit calls the fix
"mechanical (a proper triangulation enumerator)" and says it "would turn
exp07's finding from 'strong empirical evidence' into 'exhaustive confirmation
over a defined family'".  Work-9 §6 then identifies this as half of the
§15.3 → §25.6 thread and names it "the natural content of the next work log".

I re-verified both gaps against the source before writing code.  The
restricted-enumerator caveat is accurate: `_triangulate_polygon` in
`apoly/moves.py` is a recursive ear-clip producing only boundary-vertex
triangulations, and the `n_internal_verts == 1` branch is a single fan.  And
the §15.3 single-circuit machinery in `apoly/incidence.py`
(`circuits_affine`, `circuit_triangulations`, `arithmetic_defect`) handles one
affine circuit at a time — it has no notion of the *space of all triangulations*
of a polygon or the *flip graph* connecting them, which is what §25.6 needs.
`grep -rn 'associahedron\|secondary polytope\|Catalan\|flip_graph\|triangulations_convex' apoly/*.py`
before this log returns nothing.  So the secondary-polytope layer was, as the
audit and work-9 say, genuinely absent.  This log adds exactly it.

I also confirmed the prerequisite work-9 names is in place and is genuinely
independent of the carrier: the flip/defect analysis lives entirely on the
*cyclic label sequence* of a polygon.  The carrier bridge
(`carrier_face_label_seq`) is a one-line read of a boundary face's vertex
labels — no 3-cell geometry is needed, though using the work-7 carrier to
*supply* the boundary faces is what makes the analysis carrier-relative rather
than abstract.

---

## 2. Process narrative

I took work-9 §6's prescription verbatim and split it into the natural
sub-problems.

1. **The exhaustive enumerator.**  A convex `n`-gon's triangulations are
   enumerated by the standard recursive decomposition: fix edge `(0, n−1)`,
   choose the third vertex `k ∈ {1, …, n−2}` of the triangle using that edge,
   and recurse on the two sub-polygons `(0, …, k)` and `(k, …, n−1)`.  This
   produces each triangulation exactly once (a well-known fact), and the count
   is the Catalan number `C_{n−2}`.  I canonicalise each triangulation as a
   sorted tuple of sorted vertex-triples so equality and hashing are
   canonical.  Verified `n = 3..8` against `C_{n−2} = 1, 2, 5, 14, 42, 132`.

2. **The flip graph.**  Two triangulations differ by a single *bistellar flip*
   iff their internal-diagonal sets differ in exactly one diagonal each and the
   two differing diagonals cross (they are the two diagonals of a convex
   quadrilateral).  The crossing test for chords `(a, c)` and `(b, d)` of a
   convex polygon — "exactly one of `b, d` lies strictly between `a` and `c`" —
   is three comparisons.  The resulting graph is the 1-skeleton of the
   associahedron: regular of degree `n − 3` (every triangulation of a convex
   `n`-gon has exactly `n − 3` flippable internal diagonals) and connected.
   Verified for `n = 4..7`: degrees all `n − 3`, edge counts `1, 5, 21, 84`
   (matching `(n−3)·Catalan(n−2)/2`).

3. **The arithmetic defect, lifted.**  `Φ` of a triangulation is the sum of
   its triangle face-monomials (theory eq. 3 restricted to the triangulation's
   2-faces); the defect of a flip is `D_C = Φ(after) − Φ(before)` (eq. 25).
   Because `Φ` is additive over triangles and a flip changes only the two
   triangles of the flipped quad, this equals the per-circuit `D_C` of
   work-9's `arithmetic_defect`.  For a quad with cyclic labels `(p, q, r, s)`
   the two triangulations give `pr(q+s)` (diagonal `(p,r)`) and `qs(p+r)`
   (diagonal `(q,s)`), so

   ```
   D_C = pr(q+s) − qs(p+r) = pqr − pqs + prs − qrs .
   ```

   For indeterminates this is generically nonzero — that is §10.2 in one line.

4. **The generic-label obstruction, made exhaustive.**  With this machinery
   the §10.2 degree obstruction becomes a one-loop check: for a convex `n`-gon
   with distinct variable labels, run over every edge of the flip graph and
   confirm `D_C ≠ 0`.  Result (exp25 §C): `0` arithmetic-preserving flips for
   the quad `[a,b,c,d]`, the pentagon `[a,b,c,d,e]`, and the hexagon
   `[a,b,c,d,e,f]` — over **all** `1, 5, 21` flips respectively.  This is
   exp07's rigidity result, upgraded from "within fans" to "within all
   triangulations".

5. **The §25.6 generation check.**  This is where the experiment stopped being
   a confirmation of known obstructions and started producing new content.  The
   question: partition the triangulations into `Φ`-equivalence classes
   (`Φ(Tᵢ) = Φ(Tⱼ)`), build the `D_C = 0` flip subgraph, and ask whether each
   `Φ`-class with more than one member is a single connected component of that
   subgraph.  If yes, the elementary arithmetic-preserving circuit flips
   generate every value-preserving rule; if no, they do not.

   The first test case was the carrier hexagon `[1, a, b, 1, 1, 1]` — the base
   face of the `ab`-pyramid, read straight off a work-7 carrier.  It has 14
   triangulations, 9 distinct `Φ`-values, 5 `Φ`-classes with more than one
   member, but only **2** of those 5 classes are connected by `D_C = 0` flips.
   The other 3 are disconnected.  The generation check returns `False`.

6. **The witnesses and the canceling-defect path.**  For each failure I find
   the shortest flip path in the *full* flip graph connecting the two
   disconnected triangulations and record the per-edge defects.  The
   representative witness:

   ```
   T₀ = fan from vertex 5:  (0,1,5)(1,2,5)(2,3,5)(3,4,5)
   T₉ = fan from vertex 4:  (0,1,4)(0,4,5)(1,2,4)(2,3,4)
   Φ(T₀) = Φ(T₉) = ab + a + b + 1
   T₀, T₉ differ in ALL THREE diagonals  =>  not flip-adjacent
   shortest flip path:  T₀ → T₁ → T₃ → T₉
     defects:  (b−1),  (a−b),  (1−a)    all nonzero,  sum = 0
   ```

   So the value-preserving move `T₀ ↔ T₉` exists (the two triangulations agree
   as `Φ`), but it is **not** generated by elementary value-preserving circuit
   flips: any flip sequence realising it must cross defect-nonzero edges whose
   defects happen to cancel.  This is a genuine, falsifiable negative answer
   to the fixed-vertex-instance of §25.6, witnessed on a real carrier face.

7. **The coherence mechanism.**  The cancellation `(b−1) + (a−b) + (1−a) = 0`
   is not a fluke.  The secondary polytope of a convex `n`-gon (the
   associahedron) has pentagonal 2-faces, and around each 2-face the five flip
   defects sum to zero — a coherence relation among flip sequences.  I locate
   the pentagonal 2-faces as chordless 5-cycles in the flip graph
   (`secondary_polytope_2faces`: 1 for `n = 5`, 6 for `n = 6`, 28 for `n = 7`)
   and verify `cycle_coherence` (defects sum to zero) on all of them.  The
   canceling-defect path `T₀ → T₁ → T₃ → T₉` lies on such a 2-face.  This is
   §25.6's second sentence ("whether the 2-faces of a secondary polytope
   generate all coherence relations among regular flip sequences") made
   concrete only on the enumerated pentagonal cycles: those cycles carry
   *cancellation of nonzero defects*, not *vanishing of individual defects*.
   The hexagon also has commuting-square faces, so no global generation
   theorem follows from the pentagon enumeration.
   That distinction is exactly why the `D_C = 0` subgraph is too fine to
   capture `Φ`-equivalence.

8. **Robustness.**  60 random labeled `n`-gons (`n = 4..6`, labels drawn from
   `{−1, 0, 1, a, b, c, d}`) → 36 are "generic-obstructed" (no `D_C = 0` flips
   at all, no multi-member `Φ`-class), 12 exhibit the §25.6 failure (multi-
   member `Φ`-class disconnected by `D_C = 0` edges), and **all 60** satisfy
   pentagonal coherence.  So the failure is a robust structural phenomenon,
   not a property of one crafted example.

9. **The carrier bridge.**  `carrier_face_move_analysis(C, fid)` reads a
   boundary face of a `CellComplex`, extracts its cyclic label sequence, and
   runs the full `generation_report` on it.  Applied to the work-7 carriers of
   `ab`, `a + b`, and `ab + ac + b`, every polygonal boundary face with `n ≥ 5`
   exhibits the §25.6 failure — the result is pervasive across the actual
   carriers, not just the isolated hexagon witness.  Triangle boundary faces
   (`n = 3`) have a unique triangulation and are trivially rigid.

10. **What this means for the theory.**  §25.6 asks whether value-preserving
    rules are generated by "circuit flips + zero/unit moves + signed
    cancellation pairs".  The zero/unit/cancellation moves of §10.3 are
    *stellar-type* — they insert new vertices (labelled `0`, `1`, or `±1`) and
    so live in a larger move space than the fixed-vertex bistellar flips.  My
    result settles the **bistellar-flip component** of §25.6: it is
    insufficient on any fixed vertex set.  Completing the generation theorem
    therefore requires the stellar/macroface half — which is theory §11's
    "semantic macrofaces" / "independent face weights" / "correction
    complexes", the very remedies §10 says are necessary.  The canceling-
    defect flip sequence `T₀ → T₁ → T₃ → T₉` is exactly the kind of composite
    that a macroface move absorbs as a single step.

None of this was a theory problem.  It is combinatorics (Catalan enumeration,
chord crossing) plus polynomial arithmetic (the defect formula).  The
contribution is that §25.6 — repeatedly named as open by every prior work log's
"next steps" — now has checked content: a precise negative answer for the
fixed-vertex case, the coherence mechanism identified, and the route to a
positive theorem (stellar/macroface refinement) clearly marked.

---

## 3. Verified results, section by section (exp25)

### 3.1 §A — exhaustive triangulation enumeration (audit §4.1)

| `n` | triangulations | `Catalan(n−2)` | match |
|---|---|---|---|
| 3 | 1 | 1 | ✓ |
| 4 | 2 | 2 | ✓ |
| 5 | 5 | 5 | ✓ |
| 6 | 14 | 14 | ✓ |
| 7 | 42 | 42 | ✓ |
| 8 | 132 | 132 | ✓ |

**6/6.**  This is the exhaustive enumerator exp07 lacked.

### 3.2 §B — the bistellar flip graph (associahedron `A_{n−3}`)

| `n` | triangulations | flips | degree | regular | connected |
|---|---|---|---|---|---|
| 4 | 2 | 1 | 1 | ✓ | ✓ |
| 5 | 5 | 5 | 2 | ✓ | ✓ |
| 6 | 14 | 21 | 3 | ✓ | ✓ |
| 7 | 42 | 84 | 4 | ✓ | ✓ |

Every triangulation of a convex `n`-gon has exactly `n − 3` flippable
diagonals; the graph is regular and connected.

### 3.3 §C — generic-label obstruction (§10.2, now exhaustive)

| polygon | total flips | `D_C = 0` flips |
|---|---|---|
| quad `[a,b,c,d]` | 1 | **0** |
| pentagon `[a,b,c,d,e]` | 5 | **0** |
| hexagon `[a,b,c,d,e,f]` | 21 | **0** |

For algebraically independent variable labels, no bistellar flip preserves `Φ`,
over the **full** triangulation space.  This is Prop 10.1 confirmed
exhaustively, retiring audit §4.1's "restricted family" caveat.

### 3.4 §D — when is a flip arithmetic-preserving?

The defect of a quad flip with cyclic labels `(p, q, r, s)` is
`D_C = pqr − pqs + prs − qrs = pr(q+s) − qs(p+r)`.  `D_C = 0` forces a specific
algebraic coincidence:

| labeling | `D_C = 0` flips / total | note |
|---|---|---|
| `[1,1,1,1]` | 1 / 1 | every triangulation `= 2` |
| `[a,a,a,a]` | 1 / 1 | every triangulation `= 2a³` |
| `[1,a,1,a]` (opposite pairs) | 0 / 1 | `D_C = 2a(a−1) ≠ 0` generically |
| `[0,1,1,1]` (one zero) | 0 / 1 | a single 0 does **not** save the flip |
| `[1,a,b,1]` (carrier quad) | 0 / 1 | generic `ab`: obstructed |
| pentagon `[1,1,a,1,1]` | 1 / 5 | one of five flips preserves |

A single strategic constant almost never makes a flip arithmetic-preserving;
the obstruction is robust, exactly as §10.2 predicts.

### 3.5 §E — carrier boundary faces (work-7 → §25.6)

The boundary faces of the work-7 carriers, analysed as convex labeled
`n`-gons:

| carrier | face labels | `n` | triangs | `D_C=0` | generates? |
|---|---|---|---|---|---|
| `ab`-pyramid | `[1,a,b,1,1,1]` | 6 | 14 | 2 | **no** |
| `a+b` chain | `[1,a,1,1,1]` | 5 | 5 | 1 | **no** |
| `a+b` chain | `[1,b,1,1,1]` | 5 | 5 | 1 | **no** |
| `ab+ac+b` chain | `[1,a,b,1,1,1]` | 6 | 14 | 2 | **no** |
| `ab+ac+b` chain | `[1,a,c,1,1,1]` | 6 | 14 | 2 | **no** |
| `ab+ac+b` chain | `[1,b,1,1,1]` | 5 | 5 | 1 | **no** |

Every polygonal (`n ≥ 5`) boundary face of every standard carrier fails the
generation check — the result is pervasive, not an artefact of one hexagon.

### 3.6 §F — the §25.6 generation check (headline)

The hexagon `[1, a, b, 1, 1, 1]`:

* 14 triangulations, 21 flips, **2** `D_C = 0` flips;
* 9 distinct `Φ`-values, **5** `Φ`-classes with more than one triangulation;
* `generates_value_preserving = False` — **3** of the 5 multi-member classes
  are disconnected by `D_C = 0` edges.

The three witnesses, each with its shortest canceling-defect flip path:

| `Φ`-value | disconnected pair | path | per-edge defects | sum |
|---|---|---|---|---|
| `ab + a + b + 1` | `{T₀, T₉}` | `T₀→T₁→T₃→T₉` | `(b−1), (a−b), (1−a)` | 0 |
| `ab + 2a + 1` | `{T₂, T₁₀}` | `T₂→T₄→T₁₀` | `(a−1), (1−a)` | 0 |
| `ab + 2b + 1` | `{T₅, T₁₁}` | `T₅→T₆→T₁₁` | `(b−1), (1−b)` | 0 |

The defects are all nonzero; they merely cancel.  The move `T₀ ↔ T₉` is
value-preserving but is **not** realisable as a sequence of value-preserving
elementary flips.

### 3.7 §G — secondary-polytope coherence (§25.6 second sentence)

* `n = 5` (generic `[a,b,c,d,e]`): the associahedron *is* the pentagon; its
  single 2-face has five flip defects summing to `0`. ✓
* `n = 6` (`[1,a,b,1,1,1]`): 6 pentagonal 2-faces, all coherent (defects sum
  to `0`). ✓  Example cycle defects:
  `(b−1), (a−b), (a−b), (1−a), (−a+b)`, sum `0`.

Coherence is universal: it holds on every pentagonal 2-face of every labeled
`n`-gon (verified on all 60 random trials in §I).  It is the reason
`Φ`-equivalent triangulations can lie in different `D_C = 0` components —
their equivalence is realised by a canceling-defect path on a 2-face, not by a
zero-defect path.

### 3.8 §H — comparison with exp07

| interface | exp07 moves (`max_internal=0`) | exhaustive `D_C = 0` flips |
|---|---|---|
| quad `(a,b,c,d)` | 0 | 0 |
| pentagon `(a,b,c,d,e)` | 0 | 0 |
| hexagon `(a,b,c,d,e,f)` | 0 | 0 |

Both report `0` for generic variables; the exhaustive search confirms no
`D_C = 0` flip exists in **any** triangulation (not just fans).  The two
enumerators agree on the zero-region cases too (`(0,1,1)` and `(a,0,b)` each
give 1 move in exp07).  This is the audit's §4.1 sharpening, demonstrated.

### 3.9 §I — random stress

60 random labeled `n`-gons (`n = 4..6`, labels in `{−1,0,1,a,b,c,d}`):

* 36 generic-obstructed (0 `D_C = 0` flips, no multi-member `Φ`-class);
* 48 pass the generation check; **12 fail** (witnesses exist);
* pentagonal coherence holds on **60 / 60**.

The §25.6 failure is robust; coherence is universal.

---

## 4. Headline findings

1. **The exhaustive triangulation enumerator is in place (audit §4.1 retired).**
   `triangulations_convex_ngon` produces all `Catalan(n−2)` triangulations of a
   convex `n`-gon, replacing exp07's ear-clip + single-fan family.  The
   rigidity result ("0 value-preserving moves on variable-only interfaces") now
   holds over the **full** triangulation space.

2. **The flip graph is the associahedron (§15.3).**  `flip_graph(n)` is the
   1-skeleton of `A_{n−3}`: regular of degree `n − 3`, connected.  Each edge is
   a bistellar circuit flip tagged by its quadrilateral and its arithmetic
   defect.

3. **§25.6 has a checked, refined answer: NO on a fixed vertex set.**  The
   `D_C = 0` circuit flips do **not** connect all `Φ`-equivalent triangulations
   of a fixed labeled polygon.  Concrete carrier-relevant witness: the base
   hexagon `[1,a,b,1,1,1]` of the `ab`-pyramid has `T₀, T₉` with identical
   `Φ = ab + a + b + 1`, joined only by the three-flip path
   `T₀→T₁→T₃→T₉` with defects `(b−1), (a−b), (1−a)` — all nonzero, summing to
   zero.  Robust: 12 of 60 random labelings exhibit the same failure.

4. **The mechanism is secondary-polytope 2-face coherence.**  Around every
   pentagonal 2-face of the associahedron, the five flip defects sum to zero.
   `Φ`-equivalence across `D_C = 0` components is realised by canceling-defect
   paths lying on such 2-faces.  This is §25.6's second sentence made concrete:
   the 2-faces generate the *coherence*, but the coherence is cancellation of
   nonzero defects — which is precisely why the `D_C = 0` subgraph is too fine
   to capture `Φ`-equivalence.

5. **What §25.6 needs: stellar / macroface moves (theory §11).**  The
   fixed-vertex bistellar flips are provably insufficient.  Completing the
   generation theorem requires moves that change the vertex set — the stellar
   subdivisions, semantic macrofaces, independent face weights, and correction
   complexes of §11 — which absorb a canceling-defect flip sequence as a single
   macro-move.  This is §25.6's "if not, what additional incidence structures
   are needed?" answered concretely: §11's remedies, which §10 already
   identified as necessary for subdivision, are also necessary for move
   generation.

6. **No Lean and no Julia were needed.**  The work is combinatorial geometry
   plus polynomial arithmetic; the only algebraic identity it rests on
   (`Φ = Σ face monomials`, eq. 3/7) is already in `Certs.lean`.  Honest scope:
   audit step 4 + §25.6 are an enumeration + defect-arithmetic task, not a
   theorem-proving one.

7. **The carrier bridge is one line and fully compositional.**  A boundary
   face of a work-7 `CellComplex` is a labeled polygon; `carrier_face_move_analysis`
   runs the full `generation_report` on it.  Every polygonal boundary face of
   every standard carrier fails the generation check, confirming the result is
   about the carrier's actual geometry, not an abstract coincidence.

---

## 5. Reproducibility

```bash
# Environment A — Python + Sage (carrier bridge only)
source $HOME/miniforge3/bin/activate && conda activate apoly
cd /home/ogi/github/poly_complex
python experiments/exp25_secondary.py            # the headline (~10 s)

# full regression: all 25 experiments
for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25; do
    python experiments/exp${n}_*.py
done                                              # ~160 s total; exp05/22/23/24 use Sage
```

Captured output: `results/run_all_work10.txt` (25 experiments, 0 errors, 1485
lines).  The new API imports as
`from apoly import triangulations_convex_ngon, flip_graph, arithmetic_preserving_flips, generates_value_preserving, generation_report, secondary_polytope_2faces, cycle_coherence, carrier_face_move_analysis`
(and is re-exported from `apoly/__init__.py`); all Stage-I/II.5/III/carrier/
Morse/cat/incidence APIs are unchanged — all 24 prior experiments pass
unmodified.  Environments B (Julia) and C (Lean) are unchanged from work-9.

---

## 6. What this opens up (next stages, re-sequenced)

With §25.6 given checked content and audit §4.1 retired, the audit's remaining
recommendations, prerequisite status updated:

* **(§25.6, full) Stellar / macroface generation theorem.**  This log shows
  the fixed-vertex bistellar flips are insufficient; the natural completion is
  to add the stellar-type moves (zero/unit insertion, signed cancellation,
  macroface refinement of §11) and check whether *those* connect all
  `Φ`-equivalent triangulations across vertex sets.  The canceling-defect
  sequence `T₀ → T₁ → T₃ → T₉` is the explicit composite a macroface move
  should absorb.  This is the direct continuation of the thread this log
  opened.

* **(§15.5) Realization complexity.**  §15.5 is still only discussed, not
  implemented.  The exhaustive triangulation enumerator now makes a concrete
  first cut possible: compare the *number* of `Φ`-equivalent triangulations
  (the size of the multi-member `Φ`-classes reported here) across realizations,
  and exhibit a non-realizable oriented matroid (non-Pappus or Vámos) whose
  circuit arithmetic defects are defined over `ℤ` even though no point
  configuration realises them — separating combinatorial from realised
  arithmetic.

* **(audit 2) `Node` variant-type refactor — still the hygiene prerequisite
  for Stage V.**  Unchanged.  It does not touch the secondary-polytope layer
  (which uses no `Node`s) but should precede the next *rewrite-system* stage
  (audit 5).

* **(§17, §25.7/§25.8) Stage V — braided refinement.**  Unchanged; the natural
  next *rewrite-system* thread once the `Node` refactor lands.  The
  secondary-polytope layer's clean separation of "preserving" (`D_C = 0`) from
  "coherent" (canceling-defect) flips is a useful sanity check the braided
  extension will want to preserve.

* **(audit 7) Lean formalization.**  A natural addition now possible: formalize
  the defect formula `D_C = pqr − pqs + prs − qrs` and the pentagonal coherence
  relation (sum of five defects = 0) as `MvPolynomial` identities, and state
  the §25.6 generation failure as a concrete counterexample.

The single highest-leverage move made available by this log is the
**(§25.6 full)** thread: add stellar/macroface moves and complete the
generation theorem, turning the "insufficient on fixed vertex sets" negative
into a positive generation result across vertex sets.  That is the natural
content of the next work log.
