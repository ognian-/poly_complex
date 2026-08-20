# Work 2-24 — The path-discrepancy cochain on bucket triangles:
exact, facewise coherent, and cohomologically trivial

Status: complete.  Twenty-third implementation chunk of the lineage-2
charter (`work2-1.md` path P6 continuation; `work2-23.md` §8 named
this exact next cut: extend the discrepancy to length-3 bucket
triangles and test `delta d = 0`).  Scope selected, executed,
adversarially reviewed, and logged here.  One ledger row inserted
(`homology.phi-movegraph-cocycle`, now 129 records); no prior
lineage-2 module, experiment, or log touched.  The full lineage suite
`exp201`–`exp223` re-ran PASS after the chunk under the documented
activated `apoly` environment and project import path.

Date: 2026-08-23

Artifacts:

- `apoly/phi_movegraph_cocycle.py` — the bucket flag 2-complex,
  replayable `TriangleRow`, full-profile/capped-decode
  `CocycleCensusRow`, exact endpoint coboundary, compositional
  canonical transports, facewise Koszul-sign composition and local
  cancellation, deterministic lex-rank triangle sampler, and
  `cocycle_table`;
- `experiments/exp223_phi_movegraph_cocycle.py` — one deterministic
  fail-fast experiment (§A–§H, **35 gates**, 4m35s);
- `experiments/review223_probe.py` — the independent read-only review
  (R1–R6, §6; 11s);
- `work2-24.md` (this log);
- `theorem-ledger.json` — append-only insertion of the sanctioned row.

---

## 0. Scope selection and the decisive distinction

Work 2-23 §8 asked whether its discrepancy cochain extends
coherently to triples of paths in one canonical-endpoint bucket.  This
work answers exactly that question.  It also makes explicit a
distinction that was only implicit in Work 2-23:

1. the **canonical-bucket relation complex** has paths as vertices,
   every canonically-equal pair as an edge, and every triple in a
   bucket as a 2-simplex;
2. an **elementary move-coherence complex** would instead have
   canonical mesh classes/moves and only genuine local squares,
   pentagons, hexagons, and higher overlap cells.

Only (1) exists here.  Filling every triple is the flag-complex
completion of Work 2-23's declared relation, not a claim that every
triple is an elementary Pachner coherence.  This distinction controls
the result and the next step (§8).

## 1. The construction-level verdict: the cocycle is exact

For a path vertex `p`, define the endpoint potential

```text
f(p) = Phi(end(p)).
```

Work 2-23's oriented edge discrepancy is exactly

```text
d(p,q) = Phi(end(q)) - Phi(end(p)) = (delta f)(p,q).
```

Therefore on every oriented bucket triangle `(p0,p1,p2)`,

```text
(delta d)(p0,p1,p2)
  = d(p0,p1) + d(p1,p2) - d(p0,p2)
  = (f1-f0) + (f2-f1) - (f2-f0)
  = 0.
```

This is not a finite-evidence promotion: it is additive cancellation
from the definition.  The discrepancy is an **exact 1-cocycle**, so
its cohomology class on this complex is zero.  Moreover, every bucket
is the 2-skeleton of a simplex (and singleton/two-vertex degenerations
have no cycle), hence the declared bucket complex has `H_1 = 0`.

The answer to the Work-2-23 question is consequently sharper than
“closed”: **the candidate is cohomologically trivial on this relation
complex**.  The construction is too filled to support a nontrivial
reordering-obstruction class.

## 2. The measured 2-dimensional profile (§C)

The full combinatorial profile at the frozen depths is counted before
any cap:

```text
carrier                policy paths   edges  triangles  measured  capb  nz edges (0/1/2/3)
triangle               inert      31      23         13        13     0      13/0/0/0
triangle               letter     31      23         13        13     0      13/0/0/0
founding square         inert      78      66         92        32     1      32/0/0/0
founding square         letter     78      66         92        32     1      32/0/0/0
tetrahedron             inert     573    5555      52085       838    30     838/0/0/0
tetrahedron             letter    573    4087      34732      1034    28     694/0/340/0
octahedron              inert    7665  122473    3293149     11523   279    9522/0/2001/0
octahedron              letter   7665  106229    2652177     12607   303    7458/0/5132/17
grid-on-T2              inert    1963   10296      44115      4263   127    2463/0/1700/100
grid-on-T2              letter   1963   10296      44115      4263   127    3235/0/994/34
totals                          20620  259114    6120583     34618   896   24300/0/10167/151
```

There are 2003 canonical buckets, 1711 with at least one triangle.
All `6,120,583` triangles are counted exactly by `choose(n,3)` inside
their buckets.  Decode work is explicitly capped: all triangles when
a bucket has at most 24, otherwise 24 evenly spaced lexicographic
combination ranks (first and last included).  Thus **34,618 triangles
are measured**, and 896 capped buckets are declared.  Nothing below
passes off the decode sample as the full triangle population.

The nonzero-edge profile illustrates exactness.  Exactly one nonzero
edge is impossible: if two endpoint differences vanish, the third
does too.  Two nonzero edges occur 10,167 times.  Three nonzero edges
occur 151 times (17 octahedron-letter, 100 grid-inert, 34 grid-letter):
these are genuine nontrivial cancellations, not a claim that exactness
forces one edge to vanish.

## 3. The geometric/reordering decode really composes (§D)

Endpoint subtraction alone would establish §1 but would not show that
the Work-2-23 Koszul phenomenon survives coherently around a triangle.
Every measured triangle therefore carries three stronger screens.

1. **Transport composition.**  The canonical maps satisfy
   `tau02 = tau12 o tau01` vertex by vertex.  No triangle holonomy is
   left by the global canonical-ordering choice.
2. **Face-sign composition.**  For every originating face `F`, the
   generator-identity-matched signs satisfy
   `eps02(F) = eps01(F) eps12(tau01 F)`.  The Work-2-23 convention is
   retained: a killed fold has vacuous sign and is normalized `+1`.
3. **Local coboundary cancellation.**  In the coordinates of `F`,

   ```text
   (eps01-1) fold(F)
   + (eps12-1) eps01 fold(F)
   - (eps02-1) fold(F) = 0.
   ```

   This is checked before faces are summed, so the total zero is not
   concealing cross-face cancellation.

The census performs 464,210 such face-composition/local-cancellation
checks.  Of the measured triangles, 22,258 are sign-active, with
91,462 value-carrying flipped edge-faces.  Every edge discrepancy is
still coefficient-wise even and F2-invisible.  The first nonzero
tetrahedron-letter triangle has two nonzero edges and four flipped
edge-faces; it replays in all six orientations, and all three edges
agree in discrepancy and transport with Work 2-23's full
`RelationRow` measurement.

The table replays 539 triangle rows from guarded move descriptors
(all rows while small, then every 512th after the 64-row full-replay
cap) and cross-checks 40 edges with Work 2-23.  Both `TriangleRow` and
`CocycleCensusRow` first verify their field digest and then replay
semantics; this deliberately closes Work 2-23 R5's recorded gap where
`RelationRow.verifies` was a steps-based replay oracle rather than a
field-integrity check.

## 4. What was learned

The hoped-for “reordering-sign cocycle” splits into two statements:

- yes, the Work-2-23 total discrepancy is a coherent cocycle on
  bucket triangles, with a facewise Koszul realization;
- no, it cannot be a nontrivial obstruction there: it is the
  coboundary of endpoint `Phi`, and the bucket flag complex itself has
  no `H_1`.

This does not restore `Phi` on canonical mesh classes—Work 2-23's
nonzero discrepancies stand.  It diagnoses why the current
cohomological packaging adds no obstruction: the vertices still
remember entire paths/numbered endpoints, on which `Phi` is a global
0-cochain.  Quotienting to canonical mesh nodes is exactly where that
potential ceases to descend.

## 5. Process log and decisions

Self-caught/review-caught points:

1. **Policy-field forgery.**  The first triangle replay validated the
   policy name but did not bind it to the payload stored in each 1-3
   descriptor.  A row could therefore say `inert` while replaying
   `letter` steps.  `_require_policy_steps` now checks every 1-3
   payload against the declared policy; the false-policy attack fails.
2. **Over-strong orientation review.**  The first review demanded six
   distinct edge-value triples across the six orientations.  A
   two-nonzero-edge triangle has two equal endpoint potentials, so
   distinctness is not implied.  Replaced with the correct covariance
   formula for each ordered triple; all six pass.
3. **Premature nonzero-profile inference.**  The early tetrahedron
   rows suggested only zero or two nonzero edges.  The octahedron/grid
   rows produced 151 honest three-edge cancellations.  The log states
   only the valid universal consequence: exactly one is impossible.
4. **Replay scale.**  An initial 256-row/every-128th triangle replay
   schedule added redundant canonical work.  The frozen schedule is
   64 full then every 512th, plus 40 expensive Work-2-23 edge
   cross-checks; the exact numbers are exposed in every row.
5. **Witness-limit replay parameter.**  The final API audit found that
   a `CocycleCensusRow` stored its triangle cap but not a caller's
   non-default witness limit; `verifies` would therefore replay with
   the default.  The field is now sealed, serialized, and passed back
   into classification.  The final table digest is pinned by the
   experiment (`859f9113...859dbab`).

Decisions:

- **D1** — the complex is named the *canonical-bucket flag
  2-complex*.  “Elementary move complex” is forbidden wording for it.
- **D2** — full vertices/edges/triangles are counted; the decode uses
  the deterministic all-or-even-lex-rank-spread cap.  Counts and
  measurements are never conflated.
- **D3** — exactness is a construction-level identity; transport and
  face-sign tallies remain finite, fixture/depth/sample-scoped
  evidence.
- **D4** — keep the Work-2-23 generator-identity and zero-fold `+1`
  convention unchanged so edge comparisons are meaningful.
- **D5** — ledger id `homology.phi-movegraph-cocycle`; insertion is
  strictly additive (all 128 prior records and artifact entries
  value-identical to `git HEAD`).

## 6. Independent review record (read-only attack)

`experiments/review223_probe.py`, six findings, all recorded:

| id | finding | disposition |
|---|---|---|
| R1 | independent tetrahedron-letter bucket recount matches: 573 vertices, 4087 edges, 34732 triangles in 56 triangle-bearing buckets | recorded |
| R2 | 80 triangles re-derived by raw coefficient subtraction; every `d01+d12-d02` is zero; 11 carry a nonzero edge | recorded |
| R3 | probe-local canonical transports and bubble-sort odd-letter signs compose on 528 face traversals; each local coboundary factor vanishes | recorded |
| R4 | explicit F2 boundary-matrix ranks on every triangle/square bucket give `H1=0` independently of the module's construction-level field | recorded |
| R5 | all six orientations satisfy the correct covariant edge formulas and zero coboundary; field tamper with the old seal is rejected | recorded; repaired the over-strong review assertion in §5.2 |
| R6 | frozen imports only; no sympy; pyflakes clean; tetrahedron-letter census digest replays identically | recorded |

Disposition: no module-side defect stands after the self-caught policy
binding repair.  The review changed neither scope nor ledger status.

## 7. Nonclaims

No move-invariance claim for `Phi` over Z or F2, and no repair of
`Phi`: exactness says the discrepancy is a **trivial class on this
particular path-bucket complex**.  No claim that a bucket triangle is
an elementary commuting square, pentagon, hexagon, or Pachner
coherence; no elementary move-coherence complex has been built.  No
claim that all 6,120,583 triangles received the facewise decode—the
full number is counted, while 34,618 receive the declared measurement.
No exhaustive-depth, asymptotic, or label-policy classification.  No
meaning is assigned to a zero fold's vacuous sign.  No Z labels on
non-orientable carriers; no state sums (W43), `K^vee` (P9), covers
(P3), rewrite systems (P4), arithmetic-move combinations (P12),
`Phi` recovery (W58), succinctness (W91), or dimension-3 statement;
no proof of the frozen `phi_m`/`phi_z`/`phi_movegraph` machinery;
constructor stance throughout.

## 8. Next steps (charter §9 ordering)

The exact question named by Work 2-23 is settled, and it identifies
the missing structure rather than a nontrivial class:

1. **P6 continuation:** construct the quotient move/coherence complex
   with canonical mesh classes as nodes, guarded moves as edges, and
   only independently certified elementary overlap cells (commuting
   squares first; pentagon/hexagon shapes only if actually generated).
   The Work-2-23 endpoint discrepancy cannot simply be reused as the
   desired class—it is exact wherever endpoint `Phi` remains a global
   potential.  The next candidate must be transition/reordering data
   on quotient move edges, modulo changes of lift, with loop holonomy
   measured explicitly.  This is the smallest honest route to asking
   whether any nontrivial obstruction survives canonical quotienting.
2. **P12 terminal questions** remain behind their prerequisite
   fixtures; nothing here advances them by assertion.

No open obligation registered.
