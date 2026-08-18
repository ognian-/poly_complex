# Work 2-8 — `K^vee`: the barycentric dual complex, point incidence,
# constructed duality, and mod-2 linking

Status: complete.  Seventh implementation chunk of the lineage-2 charter
(`work2-1.md` path **P9 first step**; the continuation cut of `work2-7.md`
§10 step 2).  Scope selected, executed, adversarially reviewed, and
logged here.  One ledger row inserted (`homology.dual-complex`, now 113
records); no prior lineage-2 module, experiment, or log touched.

Date: 2026-08-21

Artifacts:

- `apoly/dual_complex.py` — the flag (barycentric) model over simplicial
  families; the closed combinatorial 3-manifold class with screens; the
  product-polytope `S^3` fixture; dual cells with the point-incidence,
  ball, complementary-pairing, incidence, and regular-CW certificates;
  the dual complex with the flag-derived boundary columns, the
  matrix-identity and duality snapshots; the cocycle transport and the
  PD cycle solver; the complement mesh, the belt meridian, and the three
  linking paths (`linking_number`, `linking_number_belt`,
  `linking_number_belt_belt`) with replayable certificates;
- `experiments/exp207_dual_complex.py` — one deterministic fail-fast
  experiment (§A–§H), runtime ≈ 5 min, byte-identical across runs;
- `work2-8.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

Work 2-7 §10 fixed this cut: "**P9 first step**: `K^vee` on a small
certified fixture — subdivision as *constructor* of duality; the
barycentric dual cells, point-incidence certificates, and `lk(A,B)` for
disjoint cycles on the W57-style plumbing data."  All four charter
clauses landed, plus two bonuses that belong to the path's own content
list (§1.8/P9: "complement homology; meridians" — both became executable
here because the *canonical* linking definition needs them) and the P12(vi)
preview (evaluation as transverse intersection of dual cells).
Nonclaims §9 fence the rest: no complement homology beyond the meridian
class, no integral/framed linking, no algebra on `K^vee`, no `Phi_M`.

## 1. Fixtures (§A)

The five frozen surfaces are replayed read-only.  The new fixture is the
**boundary of the staircase-triangulated `Delta^2 x Delta^2`**: 6 monotone
lattice paths give the 4-simplices, tets of multiplicity 1 are the
boundary — 9v/27e/36t/18tet, every triangle in exactly two tets, every
vertex link a chi-2 closed surface (an `S^2` by the cited classification
of closed surfaces), every edge link a circle, betti `(1,0,0,1)`, named
`S^3` by the cited polytope fact (the boundary of a convex 4-polytope is
`S^3`).  One barycentric subdivision (90v/522e/864t/432tet) passes the
same screens — the *ordinary* invariance side, cited as Work-2-4/2-5
territory and deliberately not re-measured as a claim.  `sd(T^2)`
renders as a frozen-screened surface fixture (54v/162e/108t, betti
`(1,2,1)`) — the jump edges (`v ⊊ t` flags) are genuine sd edges and the
frozen closed-surface screens accept them unchanged.

## 2. Dual cells and the point-incidence certificates (§B)

`D(sigma)` = the flags of `sd K` whose least element contains `sigma`
(the closed dual cell, a subcomplex); the open cell is its
relative-interior piece set; `sd(tau)` is the subdivided primal simplex.
Measured on **every simplex of every fixture** (54+31+108+14+100+90):

- **`D(sigma) cap sd(sigma) = {b(sigma)}`** — exactly one point, a
  single flag: the certificate the charter names;
- **`D(sigma) cap sd(tau) = empty` unless `sigma ⊆ tau`** — exhaustive
  over all pairs (10,000 pairs on `Sigma_2`); note the honest correction
  to the classic phrasing: the dual arc of an edge never touches its
  endpoint *vertices* (`tau ⊆ sigma` is not enough — the flag model
  forced this precision);
- **complementary pairs meet in one point iff `sigma = tau`** — the
  middle dimension realizes it (27/15/54/6/51 one-point pairs = #edges
  on the surfaces); in 3-D the count is honestly **0** by parity (no
  complementary pair has equal dimensions), while the point-incidence
  certificate itself holds in every dimension;
- **every closed dual cell is a ball** — a cone on its boundary
  (insertion-of-apex verified flag-wise), the boundary a certified
  sphere: circles (`S^1`), two points (`S^0`), empty (`S^{-1}`), and
  chi-2 closed surfaces (`S^2`) for the 3-complex vertices.

## 3. The constructor identity and the duality table (§C, §D)

The dual cells re-partition `|sd K|` into a **regular CW complex**:
pairwise intersections are exactly `D(sigma u tau)` — a common face of
both — or empty (exhaustive; e.g. 594 shared faces on `T^2`, 2430 on
`S^3`).  `partial^vee o partial^vee = 0` at every level, dual 2-cells
are polygons with every dual arc on exactly two of them.  Then the
charter's core stance, measured rather than assumed: the dual cellular
boundary columns, **derived from flag-set inclusions** (a dual cell is
on the boundary of another exactly when its open pieces lie in the
boundary flag set), equal the primal coboundary columns entry-by-entry —
`partial^vee = delta` on all six fixtures.  Consequently

> `H_k(K^vee; F_2) = H^{n-k}(K; F_2)` is *constructed data* — the dual
> cellular chain complex literally is the primal cochain complex —
> with the non-orientable fixtures (`RP^2`, `K`) first-class over `F_2`.

Betti tables: `T^2` (1,2,1), `RP^2` (1,1,1), `K` (1,2,1), `S^2`
(1,0,1), `Sigma_2` (1,4,1), `S^3` (1,0,0,1); review R1 cross-checks
through the frozen engine on the rendered sd fixtures (three routes, one
answer).  Subdivision as *constructor*, not preserver: no arithmetic
invariance is claimed anywhere (theory §10's obstruction is the stance,
not a re-measurement).

## 4. Evaluation as transverse intersection (§E)

A 1-cocycle transports to a **dual 1-cycle** `c^vee` (fail-closed
unless the support is a cocycle — exactly the dual closedness
condition).  The evaluation `<c, z> = #(z cap c^vee)` is then literally
a complementary point count (§2): the one place mesh transversality is
real.  The measured consequence — **Poincare duality at matrix level**:
for every cup column of the frozen Work-2-7 rings there is an explicit
primal cycle `z_d` (solved in the cycle space) whose evaluation row
reproduces the column: `T^2` `[[0,1],[1,0]]`, `RP^2` `[[1]]` (`x^2 = 1`
realized as a point count), `K` `[[0,1],[1,1]]` (`alpha_2^2 = 1`),
`Sigma_2` symplectic.  The solve succeeding *is* the measurement that
the cup functional factors through evaluation on actual cycles.

## 5. Linking (§F) — the definition and the discovery

**Why not the textbook routes.**  Mesh-honest intersection of a curve
with a spanning surface does not exist: an edge and a triangle of one
mesh never pierce interiors, and the naive incidence count
`sum_{e in A, t in C} [e subset t]` is *identically* the boundary
indicator of `B` evaluated on `A` (zero for disjoint pairs) — a
structural dead end, not a bug.  Push-offs need framings.  The canonical
resolution, which is also P9's own content list: **`lk(A,B) := <alpha_B,
A_sd>`**, where `alpha_B` is the meridian class of `H^1(|M| minus |B|;
F_2)`** (Alexander duality cited), identified by the **belt meridian**
— the sd-cycle of triangle/tet barycentres alternating around an edge of
`B` — and `A_sd` is A's subdivided representative inside the complement
mesh.  No bounding chains, no transversality choices; the complement
`H^1` dimension is asserted 1, fail-closed.

**The discovery.**  The first exhaustive pass reported "all 1,494
disjoint pairs unlinked, symmetric" — plausible, and *wrong*: two
solver defects (§7 D7) had corrupted the pipeline self-consistently.
After the rewrite (bitmask Gaussian with back-reduction, validated on
300 randomized brute-force trials), the honest table emerged:

- **3872 simple cycles** (≤ 8 edges), **1494 vertex-disjoint pairs**,
  lk measured in both directions: **8 Hopf pairs** (`lk = 1`) and 1486
  zeros; symmetry `lk(A,B) = lk(B,A)` on every pair;
- all 8 Hopf pairs confirmed by the **independent spanning route**
  (`A` does not bound a 2-chain in the complement of `B` iff `lk = 1`),
  plus 25 random zero pairs that do bound (review R4);
- no `A_3` chain among raw mesh cycles (searched — the 8 pairs do not
  extend to a disjoint triple);
- subdivision invariance measured (`0 -> 0` on the detour pair).

**The belt-detector law.**  `lk(z, belt_e) = [e in z]` — measured at
both mesh scales, replayed: the 3-dimensional face of the complementary
pairing, and the charter's "dual linking cells" made literal (linking
*is* intersection with dual cells).  This law is also what makes the
belt the canonical meridian witness.

## 6. The W57-style verification (§G)

Three pairwise-disjoint cycles — two belt meridians flanking the
row-triangle cycle — realize the measured matrix
`((.,1,0),(1,.,1),(0,1,.))`.  W57's frozen exact object
(`apoly.modular.e8_plumbing_linking_matrix`, the certified unimodular
E8 lattice) restricted to a chain subgraph and reduced mod 2 gives the
same off-diagonal pattern — **the plumbing-chain linking law**.  The
E8 diagonal (+-2 framings) is integral data, invisible mod 2: recorded
as out of scope (no self-linking of disjoint cycles exists in this
theory).

## 7. Process log and decisions

This chunk caught an unusual number of defects — twelve — precisely
because the flag-level model is unforgiving; each was found by a
fail-closed check or a cross-route disagreement, and the last one
matters most:

- (1) link triangles of a vertex built as 2-subsets *containing* `v`
  instead of `tau minus v`; (2) the edge-link screen deduplicated shared
  triangles instead of keying link edges by tetrahedra; (3) flags are
  inclusion-ordered, not numerically sorted — broke four call sites
  (sd renderings, belt lookups, A-chains); (4) the belt walk emitted
  half the circle (each tet spans two triangle-tet flags); (5) `sd`
  vertex links needed the `tau minus v` fix too; (6) the complement
  filter compared flag indices against simplex tuples (nothing was
  removed; `H^1 = 0`); (7) the PD solver was handed a density vector
  where the solver expects a row-index set (`set([1,0]) = {0,1}` —
  silently the wrong system); (8) the Gaussian lacked backward
  elimination — pivots not triangular, solutions wrong in degenerate
  orders; (9) kernel combos were unioned instead of mod-2 summed;
  (10) an evaluation column builder ORed instead of parity-summing;
  (11) `composite_zero` checked a global parity instead of per-cell
  composition; (12) **the combination of (7)+(8) produced a
  self-consistent, plausible, false all-zeros linking table** — caught
  only because the rewrite was followed by the independent spanning
  route.  Lesson recorded for the lineage: *a wrong engine can agree
  with itself*; every exhaustive table needs a second route before it
  is believed.

Decisions:

- **D1** — `lk` is defined via complement cohomology + belt meridian
  (canonical; the mesh-transversality analysis of §5 is recorded as the
  reason, not buried).
- **D2** — the belt-detector law `lk(z, belt_e) = [e in z]` is the
  measured bridge between linking and dual cells.
- **D3** — W57 verification = E8 chain-subgraph off-diagonal mod 2 on
  three pairwise-disjoint cycles; the integral diagonal is a nonclaim.
- **D4** — F_2 duality includes the non-orientable fixtures as
  first-class (the betti tables are the data).
- **D5** — the `S^3` fixture is the product-polytope boundary (polytope
  fact cited); Hopf pairs are machine-searched, not hand-planted.
- **D6** — the level ladder (belts live one subdivision finer than
  their mesh) forced the forbidden-set complement API and the
  witness-edge meridian identification; recorded as design, with the
  belt-belt path for the chain's zero entry.
- **D7** — after the false-table catch: bitmask Gaussian with backward
  elimination, validated on 300 randomized brute-force trials before
  any measurement was re-run.

Runtime ≈ 5 min; two independent runs byte-identical; exp201–206 re-run
byte-identical to their pre-Work-2-8 state (no prior module touched).

## 8. Independent review record (read-only attack)

| id | finding | disposition |
|---|---|---|
| R1 | cross-engine betti: dual-CW vs frozen engine on the rendered sd fixtures vs primal — three routes, one answer on K, RP^2, Sigma_2 | recorded |
| R2 | hand replay on `S^2`: every vertex-dual has 3 boundary arcs, every edge-dual 2 endpoints (the octahedral dual pattern) | recorded |
| R3 | beyond-builtin forgeries: cycle A swapped to a real mesh triangle; certificate replayed against a different mesh (fail-closed); belt certificate with a wrong meridian witness — all rejected | recorded |
| R4 | all 8 Hopf pairs re-confirmed by the spanning route; 25 random zero pairs bound in the complement; symmetry on all 1494 pairs | recorded |
| R5 | the E8 chain adjacency recomputed from the raw Dynkin edge list (no sage) matches the measured pattern | recorded |
| R6 | the belt-detector law on 6 random (cycle, edge) cases at the sd level | recorded |
| — | probe-side corrections during the review: an initial forgery used a nonexistent mesh edge (rejected by exception — re-cast with real edges); a belt-truncation tamper proved too weak to change the verified payload (replaced by the witness-edge forgery) | no module defect |

Disposition: no module defect; R1–R6 recorded as positive backing.

## 9. Nonclaims

- No arithmetic invariance: nothing here claims subdivision preserves
  `Phi_M` or any evaluation — the constructor stance is the point.
- Complement homology is used only through `dim H^1 = 1` and the
  meridian class; Alexander duality is cited, not re-proved; no knot
  types, no Jones/Alexander polynomials, no meridian *systems* for
  multi-component links (that is the P9 continuation).
- Linking is mod 2, for vertex-disjoint cycles, with `B` a single knot
  cycle in the certified `S^3` family; no self-linking, no framings
  (W57's +-2 diagonal is integral and out of scope), no oriented or
  integer linking.
- No graded or integral statements about `K^vee`; no multiplication
  algebra on the dual complex (P12(vi) remains future); no state sums;
  the classification of closed surfaces and the polytope boundary fact
  are citations that name fixtures.
- The 8 Hopf pairs and the belt chain are measured instances in one
  fixture family — no classification of links in this mesh is claimed.

## 10. Next steps (charter §9 ordering)

1. **P8 first step** (the natural next full chunk): `i_*` on a certified
   pair (torus boundary inside a solid-torus fixture); a longitude
   bounds on one side; the `(H_1, omega, L_+, L_-)` datum for a genus-1
   Heegaard splitting fixture.  The 3-manifold class and the linking
   machinery built here are the carriers.
2. **P9 continuation (parallel option)**: complement homology beyond
   the meridian — multi-component `B` (`dim H^1 = k` fail-closed to the
   component count), meridian systems, and the Alexander table
   `H~_i(S^3 minus A)` for cycle subcomplexes.
3. P2/P5 certificate paths remain available; no open obligation
   registered against them.
