# Work 2-9 — `i_*`, the Heegaard datum, and the P8↔P9 weld

Status: complete.  Eighth implementation chunk of the lineage-2 charter
(`work2-1.md` path **P8 first step**; the continuation cut of `work2-8.md`
§10 step 1).  Scope selected, executed, adversarially reviewed, and
logged here.  One ledger row inserted (`homology.heegaard-datum`, now 114
records); no prior lineage-2 module, experiment, or log touched.

Date: 2026-08-21

Artifacts:

- `apoly/heegaard_data.py` — the genus-1 splitting extracted from the
  Work-2-8 product sphere with all screens; chain-level `i_*` with
  explicit bounding caps; the intersection form by cup transport and
  crossing counts; the datum, the Mayer-Vietoris block, the nine-pair
  landscape, the factor-swap automorphism; the interior core cycles with
  homology-replacement chains; the ambient bounding chains (`j_* = 0`);
- `experiments/exp208_heegaard_data.py` — one deterministic fail-fast
  experiment (§A–§H), byte-identical across runs;
- `work2-9.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

Work 2-8 §10 fixed this cut: "**P8 first step**: `i_*` on a certified
pair (torus boundary inside a solid-torus fixture); verify a longitude
bounds on one side; compute the `(H₁, ω, L₊, L₋)` datum for a genus-1
Heegaard splitting fixture."  All three charter clauses landed, plus the
P8↔P9 weld (ambient linking of the core realizations = ω — the content
that makes the datum extrinsic in the W45 sense).  §9 fences the rest:
no re-gluings (P3), no lens refinements, no embedding classification or
decorated cubes (later P8 steps), no arithmetic-invariance claims.

The enabling observation: **the Work-2-8 product sphere already IS the
genus-1 splitting.**  `∂(Δ²×Δ²) = (Δ²×∂Δ²) ∪ (∂Δ²×Δ²)` with common
boundary `Σ = ∂Δ²×∂Δ²` — the two solid tori are the 9+9 tetrahedra
classified by which factor fills a full Δ², and Σ is the 18 triangles
shared by one tetrahedron of each class.  Nothing new was built; the
splitting was *read off* the frozen fixture by incidence bookkeeping.

## 1. The certified pair (§A)

Screens, all fail-closed in the constructor: every one of the 36
triangles lies in exactly two tetrahedra (closed ambient); per side,
every triangle lies in 1 or 2 own tets with the 1-tet boundary exactly
Σ; `V±` betti `(1,1,0,0)`; every vertex link of `V±` a **disk**
(χ=1, `b₀=b₁=0`, edges in ≤2 link triangles — the cited classification
of compact surfaces names it); `χ(V₊)+χ(V₋)−χ(Σ) = 0 = χ(S³)`.

**An honest negative finding**: Σ (9v/27e/18t, betti (1,2,1), χ=0,
orientable) is **not** triangulation-isomorphic to the frozen
`torus_grid(3)` — same f-vector and all invariants agree, but the
exhaustive 9! relabelling search (review R4, unpruned) finds no
isomorphism: the staircase's wrap-square diagonals break the grid's
cyclic symmetry.  Σ is its own fixture; the W75 discipline recorded
(a shared profile is not a shared triangulation).

## 2. `i_*` measured, and the longitude sentence (§B)

Basis `a` = i-loop at j=0, `b` = j-loop at i=0.  Exact solves:
`i₊*(a) = 0` — **the loop bounds the single cap triangle `Δ²×{0} =
(0,3,6)`**, whose boundary literally is the loop; `i₊*(b)` = the
generator (no 2-chain exists); symmetrically `i₋*(b) = 0` via the cap
`{0}×Δ² = (0,1,2)`.  Both maps surject.  The charter sentence, measured:
**the longitude class `b` of `V₊` (it generates `H₁(V₊)`) bounds a disk
in `V₋`** — a single simplex — and symmetrically for `a`.  The
embedding-data table `([x], i₊*x, i₋*x)` for all four classes is the
smallest instance of intrinsic-versus-extrinsic separation: intrinsic
`F₂²`, extrinsic `(0,1)`-patterns, identical intrinsic profile with
distinct extrinsic data (the W45 shape).

## 3. ω by three routes (§C)

- **(i) cup transport**: the frozen engine on Σ gives the canonical
  cocycle cup block `C` and the evaluation pairing `P` against the
  certified loop basis; `W = PᵀC⁻¹P` (the cocycle-to-cycle transport of
  the Poincaré pairing) `= ((0,1),(1,0))`, symmetric hyperbolic.  Each
  cup column is additionally realized as evaluation pairings
  `<c, z> = #(z ∩ c^∨)` on an explicit primal cycle (the Work-2-8 §E
  machinery replayed on the Heegaard surface).
- **(iii) crossing count**: a 12-vertex barycentre-depth displaced
  parallel of `b` (a valid sd cycle; every consecutive pair a genuine sd
  edge) crosses the carrier of `a` in exactly one edge barycentre —
  `(1,0)`, the second column of W.  Review R3 displaces toward the
  *other* strip and counts again: still 1 — the count is
  displacement-independent.
- **(ii) ambient linking** of the off-surface cores (§F) — the third,
  genuinely extrinsic route.

Lagrangians: `L₊ = ker i₊* = span{a}`, `L₋ = span{b}`, distinct,
`ω|_{L±} = 0`, half-dimensional.

## 4. The datum, Mayer-Vietoris, the landscape (§D)

`(H₁(Σ), ω, L₊, L₋)` assembled; the MV block `(i₊*, i₋*) = ((0,1),(1,0))`
invertible, so `dim coker = dim(L₊ ∩ L₋) = 0`, agreeing with the
directly measured `dim H₁(S³; F₂) = 0` (betti (1,0,0,1)).  Mayer-Vietoris
is cited and used; the consequence is assembled from measured kernels.
The nine `(L₊, L₋)` line pairs: 3 same-line (dim H₁ = 1, the S²×S¹
profile), 6 distinct-line (0), the realized datum among the latter.
Recorded F₂ blindness: S³ is not separated from L(p,q), p odd.  The
coordinate swap (i,j)↦(j,i) is measured as an automorphism exchanging
the sides tetrahedron-by-tetrahedron, preserving Σ, swapping the loop
classes — the datum is symmetric.  **No alternative gluing is
constructed** (P3 discipline); the landscape is abstract linear algebra
plus one realized instance.

## 5. Bounding chains as embedding data (§E)

All four Σ-classes bound explicit 2-chains in the ambient S³: ∅, the
cap `(0,3,6)`, the cap `(0,1,2)`, their sum.  `j* = 0` with
certificates — the intrinsic `F₂²` dies entirely in the ambient, each
class by an explicit carrier.  This completes the charter's pair
`([x], i_*x)` with the third column `j*x`.

## 6. The P8↔P9 weld: cores, ambient linking, the refusal gate (§F)

Canonical **core cycles** at one subdivision: 18-edge interior-only sd
cycles through tetrahedron and interior-triangle barycentres (BFS
between cap barycentres), each certified homologous *in sd(V±)* to its
surface loop by an explicit 24-triangle chain — the off-surface
realizations of the longitude classes.  All carriers disjoint where
required.  Ambient linking (frozen Work-2-8 complement pipeline; every
certificate replayed):

> `lk(a, core₊) = 1`, `lk(a, core₋) = 0`, `lk(b, core₋) = 1`,
> `lk(b, core₊) = 0`, `lk(core₊, core₋) = 1` — **the two Heegaard cores
> are a Hopf pair** (independently confirmed by the spanning route:
> core₊ does not bound in the complement of core₋).

The measured law: **`lk(x, core of V_s) = ω(x, y_s)`** — the two rows of
the linking table ARE the two rows of W.  ω by three routes, one answer.

**The refusal gate (honest boundary of the machinery):** the on-surface
displaced representative `w̃` is a valid simple cycle, but it shares the
barycentre of the crossing edge (3,6) with sd(a) — the pipeline refuses
the pair.  Representatives of ω-nonzero classes ON Σ always share
carrier points; the crossing itself is the route-(iii) count; only the
off-surface realizations are linkable.  (Work 2-8's vertex-disjointness
proxy is exact for primal-edge cycles and belt pairs; this gate records
its honest boundary at sd level.)

## 7. Process log and decisions

Self-caught defects, all probe- or draft-side, the module's final form
clean (found by fail-closed replays during development):

- (1) kernel-vector convention inverted between construction and replay
  (caught by the constructor's own replay); (2) the Lagrangian check
  used the matrix-vector product instead of the quadratic value
  `vᵀWv`; (3) `CoreCycle` chain targets used family indices where
  position-in-edges was needed (two rounds: sphere-family vs
  sd(V±)-family, then family vs position); (4) tuple-membership bug in
  the ambient-chain class names (`"a" in ("a+b",)` is False); (5) a
  draft `verifies` required the solver to return *my* witness chain
  (solutions are only unique modulo im ∂₃ — the witness now replays on
  its own boundary, and the solver merely confirms feasibility);
  (6) review-probe-side: a wrong hand-written polyline (wrong square
  diagonal) and a missing closing edge — both caught by the validity
  screens, which is the point of them.

Decisions:

- **D1** — the splitting is *extracted* from the frozen fixture by
  incidence bookkeeping (side = which factor fills a Δ²-edge), not
  constructed afresh; all screens in the constructor, fail-closed.
- **D2** — `i_*` is measured by exact bounding solves with single-simplex
  witnesses; no rank arguments without carriers.
- **D3** — ω needs three routes because no single route is honest alone:
  cup is cochain-level, crossing counts are mesh-level but need the
  displacement lemma (sd polyline segments stay in triangles), ambient
  linking is extrinsic (and is the P9 weld).
- **D4** — the MV block is recorded as a matrix with a cited (not
  re-proved) sequence; the landscape is abstract plus one realized
  instance; F₂ blindness stated.
- **D5** — cores are canonical constructions (BFS, deterministic),
  interior-only by screen, with explicit homology-replacement chains.
- **D6** — the on-surface refusal is *logged as a gate*, not papered
  over: it is the honest boundary of the vertex-disjointness proxy.

Runtime ≈ 40 s; two independent runs byte-identical; exp201–207 re-run
byte-identical to their pre-Work-2-9 state (no prior module touched).

## 8. Independent review record (read-only attack)

| id | finding | disposition |
|---|---|---|
| R1 | fresh hand-rolled Gauss elimination (no hd/dc solvers): `a` bounds only in V₊, `b` only in V₋ — kernels replayed independently | recorded |
| R2 | all 36 triangle incidences and both sides' boundaries hand-recounted; Σ = the 18 shared | recorded |
| R3 | the opposite-strip displacement is also a valid cycle and also crosses once — ω(a,b)=1 displacement-independent | recorded |
| R4 | unpruned exhaustive 9! relabelling: Σ ≇ frozen `torus_grid(3)` confirmed | recorded |
| R5 | the single surface crossing of the a/b loops equals `lk(a, core₊) = 1` — surface crossing = ambient linking | recorded |
| R6 | all nine landscape predictions equal `dim(L₊ ∩ L₋)` by rank count | recorded |
| R7 | payload tampers (loop replaced by its parallel; MV column flipped) both `verifies() = False` after asserted inequality | recorded |
| — | probe-side errors during review (wrong diagonal in a hand polyline; missing closing edge) caught by the validity screens | no module defect |

Disposition: no module defect; R1–R7 recorded as positive backing.

## 9. Nonclaims

- No gluing rewrites, no alternative triangulations, no lens or integral
  statements (the F₂ datum cannot separate S³ from L(p,q), p odd).
- Mayer-Vietoris, Alexander duality (inside the frozen pipeline), the
  classification of (compact) surfaces, and the polytope boundary fact
  are citations; nothing is re-proved.
- No complement homology beyond Work 2-8's pipeline; no embedding
  classification, no decorated cubes, no higher-genus Heegaard data
  (later P8 steps); no `Phi_M` or arithmetic-invariance claims.
- Σ is *not* identified with the frozen grid torus (provably not
  isomorphic as triangulations; only invariants are shared).
- The Hopf cores and the measured law are instances in one fixture
  family — no classification of links or of genus-1 gluings is claimed.

## 10. Next steps (charter §9 ordering)

1. **P9 continuation** (the natural next full chunk): complement
   homology beyond the meridian — multi-component `B` (`dim H¹ = k`
   fail-closed to the component count), meridian systems, and the
   Alexander table `H̃ᵢ(S³ − A)` for cycle subcomplexes; the cores and
   the linking pipeline built here and in 2-8 are the carriers.
2. **P11 first step** (parallel option, now unblocked by 2-8+2-9): the
   fixture table — for each adjacent pair of levels
   (`~_embedded ⊂ ~_ring ⊂ ~_hom ⊂ ~_Φ`), one certified pair agreeing at
   the weaker level and separated at the stronger; the Σ/grid pair
   (identical profile, non-isomorphic) and the intrinsic/extrinsic table
   of §B are ready-made rows.
3. P2/P5 certificate paths remain available; no open obligation
   registered against them.
