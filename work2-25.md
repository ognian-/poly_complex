# Work 2-25 — The rooted elementary quotient complex:
edge anomalies are gauge-dependent, all disjoint commuting squares are flat

Status: complete.  Twenty-fourth implementation chunk of the
lineage-2 charter (`work2-1.md` path P6 continuation;
`work2-24.md` §8 named this exact next cut: replace path vertices by
canonical mesh classes, build guarded quotient edges, and admit only
independently certified elementary commuting squares).  Scope
selected, executed, adversarially reviewed, and logged here.  One
ledger row inserted (`homology.phi-elementary-coherence`, now 130
records); no prior lineage-2 module, experiment, or log touched.  The
full lineage suite `exp201`–`exp224` re-ran PASS after the chunk under
the documented activated `apoly` environment and project import path.

Date: 2026-08-24

Artifacts:

- `apoly/phi_move_coherence.py` — canonical carrier representatives,
  transported guarded steps, closed-support independence,
  `QuotientEdgeRow` with six numbered lifts, natural raw interchange,
  `CommutingSquareRow` with quotient/anomaly/move curvature and
  endpoint holonomy, complete replay `CoherenceCensusRow`, and
  `coherence_table`;
- `experiments/exp224_phi_move_coherence.py` — one deterministic
  fail-fast experiment (§A–§H, **38 gates**, 2m41s);
- `experiments/review224_probe.py` — the independent read-only review
  (R1–R6, §6; 1m29s);
- `work2-25.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection

Work 2-24 settled the path-bucket question negatively for obstruction
theory: `d(p,q) = Phi(end q)-Phi(end p)` is the exact coboundary of a
global potential on path vertices.  Its §8 therefore asked for the
smallest complex on which that argument is no longer built into the
node type:

- nodes are canonical labeled-mesh classes;
- edges are guarded moves modulo canonical target identification;
- 2-cells are independently certified elementary move coherences;
- the measured data are lift transitions and loop holonomy, not the
  already-exact path discrepancy.

This work implements the first bounded version: **rooted depth one**
at each frozen carrier/policy row, with 2-cells only for two legal
moves whose **closed vertex supports are disjoint**.  Both orders must
replay and have canonically equal endpoints.  Disjoint support is a
sufficient local independence certificate, not a classification of
all commuting moves.  Overlapping critical pairs and any
pentagon/hexagon remain outside the scope (§7–§8).

## 1. Quotient edges and their transition correction (§A, §C)

Let `C` be the canonical representative of a labeled-mesh class.  A
guarded move produces a numbered raw target, then canonicalization:

```text
C --m--> raw(T) --tau--> C'.
```

The canonical edge transition anomaly is

```text
a(m) = Phi(C') - Phi(raw(T)).
```

For a different numbered lift `L` of `C`, the correct comparison must
include both endpoint corrections:

```text
a_L(m)
  = [Phi(C') - Phi(raw(T_L))] - [Phi(C) - Phi(L)],

move_defect_L + a_L(m) = Phi(C') - Phi(C).             (1)
```

Equation (1) is enforced on every edge/lift.  Every transition is
decoded face by face with Work 2-23's generator-identity Koszul rule,
is coefficient-wise even, and vanishes after F2 reduction.

The rooted quotient profile (node counts are **row-local root plus
target occurrences**, not global unique nodes) is:

```text
carrier                policy nodes edges  a!=0  lift vary/any  squares  active boundary
triangle               inert      2     1      0       0/0            0        0
triangle               letter     2     1      1       1/1            0        0
founding square         inert      2     1      0       0/0            0        0
founding square         letter     2     1      1       1/1            0        0
tetrahedron             inert      4     4      0       0/0            0        0
tetrahedron             letter     4     4      3       2/3            0        0
octahedron              inert     14    20      0       4/4            4        0
octahedron              letter    14    20      3       5/6            4        3
grid-on-T2              inert     13    45      0      15/15          99        0
grid-on-T2              letter    13    45      6       9/15          99       45
totals                            70   142     14      37/45         206       48
```

The 142 guarded root edges consist of 64 `1-3` and 78 `2-2`
moves, entering 40 parallel-target groups.  No legal root `3-1` move
occurs on these fixtures; this is measured data, not exclusion by
code.

At the canonical representatives, 128 edge anomalies vanish, six are
`2 alpha beta`, and eight are `4 alpha beta`; the same 14 edges are
face-sign-active.  That is not yet invariant information.

## 2. The lift test: edge anomalies are not invariants (§C, §E)

Each root edge is replayed on six deterministic numbered lifts of its
source (identity, reversal, two rotations, and two parity
interleavings), with faces, labels, and the move descriptor transported
together.  There are 852 lift-edge observations.

**Headline negative verdict:** the edge transition anomaly is
lift-dependent.

```text
37 / 142 edges take more than one transition value;
45 / 142 are nonzero on at least one lift;
105 edges take 1 distinct value, 15 take 2, and 22 take 3.
```

The first triangle-letter edge reads `2 alpha beta` on the canonical
lift but takes the six-lift sequence

```text
[2 alpha beta, 0, 0, 2 alpha beta, 2 alpha beta, 0].
```

Lift dependence is not caused solely by the fresh letter policy: the
grid-inert row has 15 varying edges even though all 45 canonical-lift
anomalies vanish.  What is invariant is the corrected quotient edge
value in (1): every one of the 852 observations produces the same
`Phi(C')-Phi(C)` for its quotient edge.

Thus the work does **not** promote `a(m)` to an invariant cochain.  It
uses the standard gauge behavior: changing node lifts changes edge
values by endpoint 0-cochain corrections; only oriented loop
curvature is eligible to be gauge-invariant.

## 3. The 206 certified elementary squares (§B, §D)

The closed-support convention is:

- `1-3`: the subdivided face;
- `2-2`: the union of the two faces incident to the flipped edge;
- `3-1`: the removed vertex's closed star.

Among all pairs of guarded root moves it produces exactly:

```text
98  squares of kind 1-3 / 1-3
108 squares of kind 1-3 / 2-2
206 total
```

No disjoint `2-2/2-2` or `3-1` square occurs on the roots.  For each
declared square, the implementation constructs four related objects.

1. **Raw interchange.**  Apply `A;B` and `B;A` without intermediate
   canonicalization.  Old surviving vertices map identically; fresh
   vertices are matched by which move created them.  The map is
   screened as a labeled-mesh isomorphism and decoded face by face.
2. **Quotient boundary.**  Canonicalize after every edge, transport
   the residual disjoint move through the canonicalization, and form
   the four-edge boundary anomaly.
3. **Endpoint holonomy.**  Compose both raw endpoint
   canonicalizations with the natural interchange to obtain an
   automorphism of the common canonical final node; record its cycle
   type and face signs.
4. **Gauge/lift attacks.**  Rebuild the raw square on all six numbered
   source lifts and apply four independent node-0-cochain shifts to
   the boundary edge values.

## 4. Square verdict: active edges, zero gauge-invariant holonomy

Forty-eight squares have at least one nonzero canonical boundary edge
anomaly (three octahedron-letter, 45 grid-letter), so their flatness is
not merely the absence of edge data.  Nevertheless, **every one of
the 206 squares** has:

```text
transition-anomaly curvature       = 0
move-defect curvature              = 0
raw AB-vs-BA discrepancy           = 0
corrected quotient curvature       = 0
canonical endpoint holonomy        = identity
endpoint holonomy sign activity    = 0
```

All 1,236 numbered-source-lift squares also have zero raw curvature
and zero natural-interchange face-sign activity; none varies between
lifts.  All 824 node-gauge-shift checks preserve the zero transition
curvature.  The anomaly curvature and move-defect curvature cancel by
construction after correction; on these fixtures they are separately
zero.

The exact bounded conclusion is therefore:

> **No nonzero gauge-invariant reordering holonomy occurs on the
> rooted support-disjoint commuting-square slice.**

This is materially different from saying there are no transition
effects: 14 canonical edges and 48 square boundaries are active, and
37 edges demonstrably change with the lift.  The loop data cancel.

Every one of the 142 edge rows and 206 square rows is field-sealed and
then completely replayed through its public constructor.  There is no
census cap in this work.

## 5. Process log and decisions

Self-caught points and scope decisions:

1. **One-sided lift correction would be wrong.**  The first prototype
   compared only `Phi(C')-Phi(raw target)` across source numberings.
   For a genuine lift change the source itself also has a reordering
   correction.  The frozen definition is the difference of target
   and source corrections in (1); every lift is screened against the
   corrected quotient value.
2. **Edge activity is not holonomy.**  The canonical edge probe found
   14 nonzero values, but the six-lift attack immediately showed 37
   gauge-varying edges.  The module keeps edge anomaly, corrected edge
   value, and square curvature in separate typed fields.
3. **Raw and quotient squares are separate.**  Direct `A;B/B;A`
   interchange and the boundary obtained by canonicalizing after each
   move answer different questions.  Both are constructed and both
   are zero here; neither is inferred from the other.
4. **Independence is certified, not guessed by endpoint equality.**
   Only disjoint closed supports generate 2-cells.  Canonically equal
   endpoints are a replay screen, never the generator predicate and
   never selected using `Phi`.
5. **No forced higher shapes.**  The first elementary slice produced
   squares only.  Pentagon/hexagon terminology is withheld until a
   residual/overlap constructor actually produces such cells.
6. **Replay parameters are sealed.**  `witness_limit` is stored in
   `CoherenceCensusRow` and passed back by `verifies`; the nondefault
   replay attack passes.  Both edge and square rows reject field
   tampering before semantic replay and reject a re-sealed semantic
   forgery by reconstruction.
7. **D1** — root-depth scope is declared in the module, row, ledger,
   and nonclaims; `70 nodes` is explicitly a sum of row-local
   occurrences.
8. **D2** — all edges/squares replay; no sampling/cap is needed at the
   measured scale (2m41s experiment runtime).
9. **D3** — ledger id `homology.phi-elementary-coherence`; insertion
   is strictly additive (all 129 prior records and artifact entries
   value-identical to `git HEAD`).
10. **D4** — the full lineage regression `exp201`–`exp224` passes;
    the final `exp224` run passes all 38 gates with serialized table
    digest `2eadcf46cb3758fb2e19414e5c0b23b502b5800bc7fc6edf843283ac34308cfd`.

## 6. Independent review record (read-only attack)

`experiments/review224_probe.py`, six findings, all recorded:

| id | finding | disposition |
|---|---|---|
| R1 | probe-local guarded enumeration and closed-support logic recount 142 edges and 206 squares (`98` 1-3/1-3, `108` 1-3/2-2) | recorded |
| R2 | independent endpoint subtraction and six-lift reconstruction reproduce 14 canonical anomalies, 37 varying edges, 45 ever-nonzero edges, and distinct profile `105/15/22` | recorded |
| R3 | all 206 raw squares and all 1,236 numbered-source-lift squares re-derived probe-side have zero branch discrepancy | recorded |
| R4 | all 206 module square certificates attacked: 48 have active boundary anomalies; every transition curvature, raw/lift face-sign count, and canonical endpoint holonomy is zero | recorded |
| R5 | independent gauge shift preserves the witness curvature; field-tampered and re-sealed semantic square forgeries fail | recorded |
| R6 | frozen imports only; no sympy; pyflakes clean; octahedron-letter census replays digest-identically | recorded |

Disposition: no module-side defect found; no change to scope, census,
or ledger status.

## 7. Nonclaims

No move-invariance or repair claim for `Phi`.  Edge transition
anomalies are **not invariants**—37 are explicitly lift-varying.  The
zero-holonomy verdict is finite and restricted to the 206 rooted
support-disjoint squares.  No overlapping-support critical pair,
deeper quotient graph, legal `3-1` square, `2-2/2-2` square,
pentagon, hexagon, higher coherence, `H_1/H_2`, asymptotic, or policy
classification is constructed or claimed.  Canonical forms and the
frozen guard/Koszul machinery are used and replayed, not re-proved.
No Z labels on non-orientable carriers; no state sums (W43), `K^vee`
(P9), covers (P3), rewrite-system completion (P4), arithmetic-move
combination (P12), `Phi` recovery (W58), succinctness (W91), or
dimension-3 claim; constructor stance throughout.

## 8. Next steps (charter §9 ordering)

The disjoint square sector is now exhausted and flat.  The next
logical P6 cut is the **overlapping critical-pair/residual-move
complex**:

1. From two overlapping guarded root moves `A,B`, enumerate legal
   residual moves after each branch without using `Phi` as a selector.
   Residual identity must be certified from transported support/birth
   data and canonical endpoint equality.
2. Admit a diamond only when both residual branches replay and an
   explicit endpoint isomorphism exists; classify the actually
   occurring overlap types (`1-3/1-3`, `1-3/2-2`, `2-2/2-2`, and
   inverse interactions).  Do not assume a pentagon or hexagon.
3. Apply the present edge-transition, lift-gauge, natural-interchange,
   and holonomy battery to those overlapping cells.  They are now the
   smallest possible source of local curvature: the disjoint sector
   contributes none.

P12 terminal questions remain behind their prerequisite fixtures.
No open obligation registered.
