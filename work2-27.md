# Work 2-27 — Complete representative-groupoid curvature orbits:
all eight rooted candidates survive

Status: complete.  Twenty-sixth implementation chunk of the lineage-2
charter (`work2-1.md` path P6 continuation; `work2-26.md` §9 named this
exact next cut: replace six deterministic lifts by the complete finite
source-order/intermediate-automorphism orbit, test the eight candidates,
and use the 825 varying cells as controls).  Scope selected, executed,
independently attacked, and logged here.  One ledger row inserted
(`homology.phi-representative-orbits`, now 132 records); every prior
ledger record and artifact entry is value-identical to `git HEAD`.

Date: 2026-08-21

Artifacts:

- `apoly/phi_representative_orbits.py` — exact source-order quotient,
  first-target canonicalization state reconstruction, independent
  intermediate-automorphism closure, sealed `RepresentativeOrbitRow`,
  complete ten-row census, and semantic replay;
- `experiments/exp226_phi_representative_orbits.py` — deterministic,
  fail-fast experiment (§A–§F, **40 gates**, approximately 5m17s);
- `experiments/review226_probe.py` — independent read-only attack
  (R1–R6, approximately 5m10s; §7);
- `work2-27.md` (this log);
- `theorem-ledger.json` — strictly additive insertion of the bounded
  computed result.

---

## 0. Scope and the finite object

Work 2-26 admitted 1,878 rooted exact-footprint residual diamonds and
tested six deterministic numberings of each source.  It found 825
lift-varying cells, 833 ever-nonzero cells, and eight cells with one
nonzero value on all six lifts.  Its next-step criterion was explicit:
an orbit containing zero falsifies a candidate; a singleton nonzero
complete orbit makes the cell eligible for promotion as a genuine
representative/gauge obstruction.

This work computes that missing finite orbit.  It keeps the Work-2-26
cell generator exactly fixed: the same five carriers, two label
policies, 1,878 exact old/birth-footprint residual diamonds, and no
longer residual path.  The enlarged quantifier is solely over:

1. every numbering of the canonical source;
2. the induced deterministic canonicalization state at each first
   target; and
3. every independent postcomposition of the two intermediate
   canonicalization maps by an automorphism of their canonical nodes,
   hence every parallel residual quotient edge in those orbits.

No `Phi` value selects a state, edge, or cell.

## 1. Why the orbit is not an `n!` lifted-diamond loop

A source numbering is a total order on its vertices.  The complete
label-preserving automorphism group of the canonical source acts
freely on those total orders.  The constructor retains the
lexicographic minimum in each source-automorphism orbit.  Thus the
largest nine-vertex rows begin with

```text
all source orders              9! = 362,880
source automorphisms                    6
source-order orbit reps            60,480
```

For a guarded first branch `A`, one base target and its canonical form
are cached.  Every ordering of an isomorphic numbered target that
attains the same canonical key differs from the cached canonical
ordering by a target automorphism.  The frozen canonical-form search
selects the lexicographically first such ordering, so the numbered
target's deterministic canonicalization is recovered exactly as a
minimum over that complete automorphism orbit.  No fresh factorial
canonical search is needed.

The retained branch state is

```text
(c_A, u_A),
c_A = Phi(C_A) - Phi(after_A_lift),
u_A = induced automorphism of the canonical intermediate node.
```

The source-order representatives are then closed under every source
automorphism, and the resulting joint branch-state vectors are
deduplicated.  The largest row has only **384 distinct joint states**.
Only those states—not 362,880 separately rebuilt diamonds—enter the
1,878-cell orbit measurement.

Finally, both intermediate canonicalization maps are independently
postcomposed by their complete target automorphism groups.  This last
closure matters logically even when different automorphisms select
the same residual descriptor or curvature.

The exact compression profile is:

```text
carrier                policy  n!       |Aut|  order orbits  joint states
triangle               inert        6      1          6             2
triangle               letter       6      1          6             1
founding square         inert       24      1         24             2
founding square         letter      24      1         24             1
tetrahedron             inert       24      2         12             4
tetrahedron             letter      24      2         12             4
octahedron              inert      720      2        360             6
octahedron              letter     720      2        360             6
grid-on-T2              inert  362,880      6     60,480           384
grid-on-T2              letter 362,880      6     60,480           384
```

## 2. Curvature formula and completeness screens

The source-node correction is common to both branches and cancels.
For a local state the measured transition curvature is therefore

```text
kappa = (c_A - c_B)
        + [a(u_A residual_A) - a(u_B residual_B)].
```

Completeness is screened at four distinct levels.

1. Source total orders split into exactly `n!/|Aut(source)|` free
   orbits on every row.
2. Every induced target map belongs to the complete target
   automorphism group; escape is fail-closed.
3. Every one of the 11,268 Work-2-26 six-lift observations belongs to
   the complete state image, and the predecessor's `825/833/8`
   varying/ever/stable profile is reproduced exactly.
4. Experiment 226 compares the fast orbit reconstruction with the
   frozen direct canonicalizer on all 45 grid-letter root branches and
   all six old lifts (**270 cases**), and reconstructs every one of the
   12 tetrahedron-letter diamonds on all 24 source numberings through
   Work 2-26's raw `_measure_lift` path (**288 cases**).  All agree.

Every complete row is field-sealed and semantically replayed.  Every
curvature remains coefficient-wise even and zero after F2 reduction.

## 3. Complete 1,878-cell verdict

The complete curvature-orbit size distribution is:

```text
orbit size       cells
1                1,053
2                  176
3                  555
4                    4
5                   90
total            1,878
```

Exactly 1,866 orbits contain zero.  Exactly 825 cells have more than
one complete curvature value, and exactly 833 are nonzero somewhere.
These are the same varying/ever-nonzero classifications seen by the
six-lift screen: the full orbit enlarges some value sets but discovers
no additional varying cell and collapses no old control.

The row profile is:

```text
carrier                policy cells  states  six vary/ever/stable  complete vary/ever/zero/single-nz
triangle               inert      0      2         0/0/0                       0/0/0/0
triangle               letter     0      1         0/0/0                       0/0/0/0
founding square         inert      0      2         0/0/0                       0/0/0/0
founding square         letter     0      1         0/0/0                       0/0/0/0
tetrahedron             inert     12      4         0/0/0                       0/0/12/0
tetrahedron             letter    12      4         8/9/1                       8/9/9/1
octahedron              inert    144      6        54/54/0                    54/54/144/0
octahedron              letter   144      6        67/68/1                    67/68/141/1
grid-on-T2              inert    783    384       426/426/0                  426/426/783/0
grid-on-T2              letter   783    384       270/276/6                  270/276/777/6
totals                           1,878             825/833/8                  825/833/1,866/8
```

### Headline positive result

**None of the eight Work-2-26 candidates is falsified.**  Their full
orbits are:

```text
7 cells    {-4 alpha beta}
1 cell     {+4 alpha beta}
```

Thus all eight are promoted from “six-lift-stable candidates” to
**genuine nonzero representative-groupoid curvature obstructions on
the declared rooted exact-footprint cells**: they are invariant under
every source numbering and every independent intermediate
canonicalization/parallel-edge automorphism in this constructor.

This is a local finite obstruction verdict, not yet a cohomology
class (§8).

## 4. What actually moves the 825 varying curvatures

Work 2-26 correctly observed that renumbering can change the residual
quotient boundary selected after intermediate canonicalization.  The
complete independent automorphism closure now separates that boundary
change from its value contribution.

On these 1,878 cells:

```text
cells whose curvature changes at fixed (c_A-c_B)
under independent parallel residual-edge action                 0

cells whose curvature changes at fixed parallel residual pair
when (c_A-c_B) changes                                         825
```

The parallel residual menus are nontrivial (the experiment witnesses
at least four residual-edge pairs and at least sixteen local
automorphism states), but their independent action is
**curvature-neutral at fixed correction difference**.  All 825
variations are carried by `c_A-c_B`.

This refines the causal explanation; it does not erase the fact that
different parallel descriptors occur, and it makes no neutrality
claim for parallel edges outside this rooted cell set.

## 5. Process log and decisions

1. **A source/target-automorphism-only prototype was incomplete.**
   It kept the eight candidates but failed to contain known varying
   six-lift values.  The missing datum was the first-target correction
   `c_A`, not another residual descriptor.  The final state therefore
   stores the joint pair `(c_A,u_A)`.
2. **Canonical forms were not rerun for every numbering.**  The
   deterministic numbered-target ordering is derived from the full
   automorphism orbit of one cached canonical ordering.  Direct
   canonicalizer comparison on 270 grid cases confirms the derivation.
3. **Induced automorphisms were not mistaken for all choices.**  After
   the exact source-numbering image is built, each intermediate map is
   independently postcomposed by its entire automorphism group.
4. **Controls are complete, not illustrative.**  The same constructor
   is run on all 825 predecessor varying cells, not merely on the eight
   candidates.  Every control remains varying.
5. **Local obstruction is not cohomology.**  Singleton nonzero cell
   curvature is promoted only to the representative-groupoid statement
   quantified above.  No global complex, closed 2-cochain, or
   non-coboundary class is inferred.
6. **D1** — scope remains all and only the 1,878 Work-2-26 exact cells.
7. **D2** — ledger id `homology.phi-representative-orbits`; insertion
   is strictly additive (all 131 prior records/artifact entries compare
   value-identically with `git HEAD`).
8. **D3** — Experiment 226 passes all 40 gates with serialized table
   digest
   `5f23a8410b695fae46888ea1159d30f469ff525f6f3f6b768734f2657a8837f3`.
9. **D4** — the predecessor lineage regression `exp201`–`exp225`
   passes; combined with the final Experiment 226 run, the lineage is
   green through this chunk.

## 6. Exact experiment gates

Experiment 226 checks:

- all ten source numbering/group/orbit/state counts;
- all 1,878 cells and 11,268 predecessor six-lift controls;
- the exact complete orbit-size and zero/nonzero distributions;
- survival/value profile of all eight candidates;
- correction-versus-parallel action decomposition;
- all 288 tetrahedron raw numbered-lift reconstructions;
- all 270 grid-letter fast/direct canonicalization comparisons;
- full row semantic replay, parity/F2 screens, field tampering,
  re-sealed semantic forgery, exact-cell guards, frozen imports,
  pyflakes, cached determinism, and the serialized digest.

## 7. Independent review record (read-only attack)

`experiments/review226_probe.py`, six findings, all recorded:

| id | finding | disposition |
|---|---|---|
| R1 | independently enumerates all grid source-order automorphism orbits: 362,880 orders / 6 = 60,480 reps, deduplicating to 384 joint states | recorded |
| R2 | reconstructs all 288 tetrahedron diamond/numbering observations through the Work-2-26 raw-lift constructor; their images equal the compressed complete orbits | recorded |
| R3 | probe-local independent closure under both target groups leaves all eight candidates singleton nonzero with the exact `7 x -4`, `1 x +4` profile | recorded |
| R4 | recounts all 825 varying controls and 833 ever-nonzero cells; sampled decompositions are constant at fixed correction and vary at fixed residual pair | recorded |
| R5 | field-tampered and re-sealed semantic forgeries fail; uncertified residuals are refused | recorded |
| R6 | frozen imports only; no sympy or factorial lifted-diamond loop; pyflakes clean; table serialization deterministic | recorded |

Disposition: no module-side defect found; no change to the state
constructor, complete verdict, causal decomposition, or ledger status.

## 8. Nonclaims

The eight obstructions are local to the declared rooted depth-two
exact-footprint cells.  They do **not** yet define a cohomology class,
global `H_1/H_2` element, universal Pachner/Squier obstruction, or move
invariant.  The constructor does not glue duplicate rooted
presentations into a global complex, identify orientations among all
cell presentations, construct 3-cell closure relations, or test
whether a global obstruction cochain is closed/non-coboundary.

The 378 unresolved Work-2-26 overlaps may have longer or
broader-support resolutions.  No deeper root, residual length above
one, non-exact footprint, pentagon, hexagon, higher coherence,
confluence, completion, or asymptotic claim.  Parallel residual-edge
neutrality is measured only at fixed correction on these 1,878 cells.
No move-invariance or repair claim for `Phi`; every nonzero value is
even and F2-invisible.  No Z labels on non-orientable carriers; no
state sums (W43), `K^vee` (P9), covers (P3), rewrite completion (P4),
arithmetic-move combination (P12), `Phi` recovery (W58), succinctness
(W91), or dimension-3 claim; constructor stance throughout.

## 9. Recommended next scope (charter §9 ordering)

Because a nonzero complete representative orbit survives, the next P6
cut should now follow Work 2-26's conditional branch: build the
**global sparse critical complex and obstruction-cochain test**.

1. Glue canonical nodes, quotient-edge orbits, and the 1,878 declared
   residual cells across carrier/root presentations.  Deduplicate
   reversed branch order and automorphic copies with explicit cell
   orientations; keep support-disjoint flat cells as zero controls.
2. Define the representative-invariant obstruction assignment with
   coefficients in the measured even kernel (here the subgroup
   generated by `2 alpha beta`).  Prove its transformation rule under
   edge/cell orientation rather than importing the rooted convention.
3. Construct the smallest independently certified 3-cell/coherence
   relations needed to test closedness, then compute whether the
   surviving eight-cell assignment is a cocycle and whether it is a
   coboundary of any globally defined edge cochain.  Report the actual
   sparse-complex ranks/classes; do not infer them from local nonzero
   values.
4. Retain all 825 varying cells and all 206 support-disjoint flat cells
   as descent/orientation controls.  Only a closed non-coboundary class
   may be promoted to a cohomological obstruction.

The alternative longer-resolution attack on the 378 unresolved pairs
remains next if the global class vanishes or the sparse gluing requires
additional relation generators.  P12 terminal questions remain behind
their prerequisite fixtures.  No open obligation registered.
