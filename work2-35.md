# Work 2-35 — Graded depth-two overlap completion and path relations

Status: complete.  Thirty-fourth implementation chunk of the lineage-2
charter (`work2-1.md` paths **P4**, **P6** and **P12(v)**; execution of the
recommendation in `work2-34.md` §10).  The complete declared depth-two
escalation of the 3,105 Work-2-34 misses was implemented, enumerated, closed
over every semantic-label member, independently reviewed and logged here.
One additive ledger row was inserted
(`homology.graded-long-resolutions`, now 140 records); all 139 prior records
and artifact mappings remain value-identical to `git HEAD`.

Date: 2026-08-22

Artifacts:

- `apoly/graded_long_resolutions.py` — complete depth-0/1/2 residual paths,
  exact/one-ring tiering, first-meeting endpoint strata, all-presentation
  semantic closure, graded lifts, homological interaction stream,
  representative path complex and anti-forgery seals;
- `experiments/exp234_graded_long_resolutions.py` — deterministic fail-fast
  experiment (§A–§G, 38 gates, digest
  `f3dc7d27b2a34979216c41041c2844ee7d7e16a2ef5385b4bef58478e3af1c01`);
- `experiments/review234_probe.py` — independent read-only attack (seven
  findings, §7);
- `work2-35.md` (this log);
- `theorem-ledger.json` — append-only insertion of the computed row.

---

## 0. Executed scope and finite stopping rule

Work 2-34 joined 33,966 of the 37,071 overlapping forward-root pairs and
left exactly 3,105 pairs in 138 sealed geometric orbits.  This work executes
its recommendation exactly:

1. read only those 138/3,105 misses from the pinned predecessor;
2. enumerate guarded residual paths of depth **0, 1 or 2** on each branch;
3. search first with old support inside the two root supports' union, and
   enlarge to the closed source one-ring only after a complete exact miss;
4. exclude every source return and adjacent provenance-node backtrack;
5. retain every labelled endpoint orbit in the lexicographically first
   `(sum depth, max depth)` stratum and every Cartesian branch presentation
   of it;
6. transport every retained path-pair polygon to every actual semantic
   member, recomputing endpoints, defects and `Phi_M` nodes;
7. lift every member polygon over all sixteen residuals, interact it with all
   45 degree-correct homological rules, and measure the representative path
   graph and polygon boundary matrix over `F_2`.

Including depth zero matters: “depth at most two” permits one branch to stop
immediately after its root move.  No such earlier meeting was silently
excluded.  The search score is ordered first by total residual depth and then
by maximum branch depth, so all and only globally first meetings in the tier
are promoted.

The exact finite boundary is therefore:

```text
one named 3x3 torus source
the 3,105 predecessor misses / 138 geometric orbits only
forward root pairs only
0, 1 or 2 residual moves on either branch
root-support union, then conditional closed source one-ring
current-branch births only
source returns and adjacent provenance backtracks excluded
```

## 1. Complete residual search and endpoint admission

For every branch node the generator considers all guarded moves:

- `1-3` on every current face with each of sixteen fresh labels;
- `2-2` on every current edge;
- `3-1` at every current vertex.

Old support must lie in the active tier and every non-old support vertex must
be a birth actually present on that branch.  The public Work-2-34
constructors build depth-one candidates; the same guarded local constructor
and exact defect seal builds depth two.  Search never selects by `Phi_M`,
defect or curvature.  It intersects canonical labelled carrier keys that fix
all old identities and quotient only birth numbering, then reconstructs an
explicit old-fixed, face- and label-preserving endpoint map.

The compact search key uses integer birth ranks rather than Work 2-34's
readable tagged strings.  It has exactly the same birth-permutation
equivalence relation; every promoted equality is independently checked by
the public explicit endpoint-map constructor.  Cryptographic path seals are
computed only at promotion, after exhaustive construction and endpoint
intersection, rather than for the more than one million discarded
exploratory paths.

The final tier and depth census is:

```text
input orbit representatives                         138
input semantic pairs                              3,105

exact-tier resolved orbits                              137
one-ring resolved orbits                                  1
bounded-unresolved orbits                                 0

depth score (3,2) / (4,2)                         136 / 2
remaining bounded pairs                                  0
```

The 138 representatives consist of 120 `1-3/1-3`, sixteen
`1-3/2-2`, and two `2-2/2-2` root pairs.  The complete branch enumeration
constructed 276 depth-zero paths, 13,884 depth-one paths and 1,314,800
depth-two paths across both sides.  Of the two `(4,2)` cases:

- parent orbit 614 (27 semantic pairs) resolves exactly, with 32 endpoint
  strata and 32 path-pair polygons;
- parent orbit 609 (54 semantic pairs) is the sole exact miss.  Its union
  `(0,1,3,5,7)` expands to all nine source vertices, and the one-ring has
  104,476 guarded depth-two paths on each side before yielding 256 endpoint
  strata and 256 path-pair polygons.

The one-ring is conditional, not blended into the exact search.  Its sole
use is recorded with the expanded old support and complete branch counts.
The retained first-meeting data is:

```text
labelled endpoint orbits                                1,056
endpoint/depth strata                                  1,056
representative path-pair polygons                      1,792
```

The 1,792 representative polygons have the following complete guard-kind
profile:

| root kind | left residual kinds | right residual kinds | polygons |
|---|---|---|---:|
| `1-3/1-3` | `1-3,2-2` | `1-3` | 720 |
| `1-3/1-3` | `1-3` | `1-3,2-2` | 720 |
| `1-3/2-2` | `2-2,2-2` | `1-3` | 32 |
| `1-3/2-2` | `2-2` | `1-3,2-2` | 32 |
| `2-2/2-2` | `1-3,2-2` | `1-3,2-2` | 272 |
| `2-2/2-2` | `2-2,2-2` | `2-2,2-2` | 16 |

Every miss, if any, is present as a `bounded_unresolved` row with its tier,
support and branch counts.  Such a row is a bounded negative search result,
not a nonconfluence certificate.

## 2. Every path presentation and every semantic member

A first-meeting endpoint can have more than one path presentation.  This
work does not collapse those presentations into a single witness.  Each
`MeetingStratum` retains the complete left and right path families and their
Cartesian product; every path has all residual descriptors, guarded move
digests, exact defects, provenance-node keys and `Phi_M` nodes.

Every one of those representative path pairs is transported through every
geometric-orbit member.  If the root branches swap under the transporting
automorphism, the residual paths swap with them.  Old vertices travel by the
recorded torus map; deterministic branch births remain ids 9, 10, and so on.
The transported paths are rebuilt move by move, screened again for source
returns and adjacent backtracks, and admitted only when the public endpoint
map fixes surviving old identities and preserves every face and label.

The exact closure is:

```text
representative path-pair polygons                      1,792
semantic member polygons                              44,064
identity endpoint maps                               18,144
birth-permuting endpoint maps                        25,920
```

For both branches of every member polygon,

```text
XOR move defects = Phi_M(final) + Phi_M(source),
```

the two totals agree, their complete Poincare-dual transports agree, and the
full endpoint `Phi_M` payload agrees.  The representative-orbit and member
digests are respectively

```text
93f52052d3a89101dfbac11214f61eb304261d9691effee3496c7aff9cecc27c
4d1c6d1f098a290e2bdda739458e7be9be6bd96a4f03a807af1c93392632dccd
```

## 3. Complete graded lifts and homological interactions

Every semantic polygon is lifted from each of the sixteen canonical graded
source residuals.  Each branch applies the complete PD transport of each
measured move defect and checks the residual at the source, every root and
residual node, and the endpoint.  Exact total-defect and labelled-endpoint
agreement makes both endpoint chains literal equals.  The measured
normalization profile is again

```text
degree-zero nonidentity edge histories       0
degree-one nonidentity face histories        0
degree-two nonliteral comparisons            0
```

The complete lift count is

```text
44,064 polygons x 16 residuals
  = 705,024 member lifts.
```

Every member polygon is then interacted with the full Work-2-32 menu:

```text
44,064 x 16 x (27 degree-zero + 18 degree-one)
  = 31,726,080 rows.
```

The degree split is:

| homological degree | rows |
|---:|---:|
| 0 | 19,035,648 |
| 1 | 12,690,432 |

All 31,726,080 rows join at raw chain level and preserve the
complete residual at every arithmetic node.  Their deterministic stream
digest is
`c3964c3c041e2f5eed75dc830b054867b75e4657278f34de8c6f6de5b0cab72f`.

## 4. Representative path complex and higher relations

The retained representative presentations define a finite directed path
graph.  Vertices are labelled carrier provenance orbits fixing old ids;
edges are exact directed move occurrences sealed by their move digest.  Each
retained path pair supplies one `F_2` polygon boundary.  The implementation
checks directly that every polygon has zero vertex incidence, then performs
deterministic bit-pivot elimination on the full polygon-to-edge matrix.

The exact complex census is:

```text
path vertices                                         1,588
path edges                                            3,379
connected components                                     1
graph cycle rank                                      1,792

polygon rows                                          1,792
distinct polygon boundaries                          1,792
duplicate polygon rows                                   0
zero-boundary polygon rows                                0
rank(partial_2)                                      1,792

H1 rank = graph cycles - rank(partial_2)                 0
kernel(partial_2) rank                                  0
```

`kernel(partial_2)` is the exact vector space of relations among these
declared representative polygon rows.  Here it is zero: every polygon
boundary is distinct and the 1,792 rows are linearly independent.  Their
span also equals the graph's complete 1,792-dimensional cycle space, so this
new-sector presentation has `H1=0` without adjoining a 3-cell.  Predecessor
squares/diamonds have not yet been assembled into the same matrix, however;
these zero ranks are not a completeness theorem for a rooted or global
Squier complex.

The path-complex, edge and polygon-boundary digests are

```text
path complex       541c0ee849baccbe8202c696d994d332f76a094883ee375a16b4c93b4a339fd9
edges              457b092f6a37e46eaeeedb67f21af8cede2732df4bef9b83d1bb8acefc89fffa
polygon boundaries cd71ae663c42a39144dc02449f88fd469220750b3b67e95ff95ceb47a57e6704
```

## 5. Replay, performance and security decisions

1. **Depth zero is explicit.**  The stationary residual path after a root is
   a real search node, so “at most two” is literal rather than shorthand for
   depths one and two.
2. **Tiering is fail-closed.**  The one-ring constructor is called only when
   the complete exact-tier endpoint intersection is empty.  The active old
   support is sealed in every row.
3. **No vacuous reversible joins.**  A residual endpoint equal to the source
   is rejected, and a node equal to the node two steps earlier is rejected as
   an adjacent inverse backtrack.
4. **Every presentation survives promotion.**  Endpoint strata store all
   left/right path families; semantic closure, lifts and homological
   interactions cover their full Cartesian products.
5. **Quotient geometry does not quotient semantics.**  The 138 searches use
   torus geometry, but all actual old-label members are rebuilt.  Endpoint
   maps may permute births only.
6. **Search seals are delayed, not weakened.**  Discarded exploratory paths
   are not cryptographically hashed.  Every retained path, stratum, orbit,
   semantic member, interaction stream and matrix stream is sealed and
   replayed.
7. **Higher relations remain typed measurements.**  The boundary kernel is
   published as candidate higher coherence, with no automatic cell
   attachment and no inference that the finite family is globally complete.

## 6. Validation and independent review

Experiment 234 passes 38 gates.  It pins both predecessor
digests and the exact 138/3,105 input, checks depth-0/1/2 completeness,
conditional tiering, every support/backtrack screen, endpoint multiplicity,
all nested seals, semantic-member coverage, endpoint maps, defect telescopes,
PD transports, every lift and interaction, the complete path-complex ranks,
re-sealed forgeries, dependency boundaries, nonclaims, pyflakes and the final
table seal.

Its complete certificate digest is

```text
f3dc7d27b2a34979216c41041c2844ee7d7e16a2ef5385b4bef58478e3af1c01
```

`experiments/review234_probe.py` produced seven findings:

| id | independent finding | disposition |
|---|---|---|
| R1 | independently recovered the exact predecessor census and two-tier support discipline | recorded |
| R2 | replayed every retained representative path through public guarded constructors and reconstructed its labelled endpoint | recorded |
| R3 | reconstructed every transported semantic-label path-pair polygon | recorded |
| R4 | independently rebuilt every sixteen-residual lift digest | recorded |
| R5 | recomputed the complete homological interaction stream with raw masks | recorded |
| R6 | independently rebuilt the path graph, polygon matrix, ranks and higher kernel | recorded |
| R7 | rejected a re-sealed telescope forgery and confirmed dependency/nonclaim boundaries | recorded |

Disposition: no module-side defect found; every claimed count and digest was
reproduced.

The validation session completely rebuilt the pinned Work-2-34 predecessor;
both harnesses read that immutable object at digest
`423e62436821c5a8f5cbfdeca0c3a58cb8d8ff7f1d3e4ce6dd3642a28df10adf`.

## 7. What this says about a global theorem

This result materially sharpens the shape of a plausible global theorem,
but it is still finite evidence rather than that theorem.

1. **The frozen root-forward obstruction is closed in the declared cut.**
   All 3,105 predecessor misses resolve, so together with the 12,384
   disjoint squares and 33,966 shallow overlap joins, all 49,455 unordered
   forward-root pairs on the named base carrier have explicit joins.
2. **A small residual-depth bound is strongly suggested locally.**  The
   remaining hard peaks have the measured depth profile above, and support
   enlargement is confined to one orbit.  This is
   evidence for a finite local-template theorem, not a bound on arbitrary
   descendant carriers.
3. **The graded part continues to be formal once arithmetic endpoints
   exist.**  Every new path telescope, all sixteen lifts and every
   homological interaction join.  No independent graded obstruction appears;
   a future theorem should factor into an arithmetic endpoint theorem and a
   functorial PD-transport theorem.
4. **The new long-polygon sector is internally coherent.**  Its polygon
   boundaries are a basis of its full path-cycle space: both `H1` and the
   boundary kernel vanish.  This removes a local higher obstruction rather
   than assuming it away.  Assembly with the predecessor cells can still
   create cross-sector relations, so a zero pair miss count alone does not
   supply global coherent completion.
5. **Reversibility still dictates a groupoid theorem.**  With inverse moves
   and explicit backtrack deletion but no well-founded orientation, the
   natural target remains a coherent Squier/groupoid completion, not a
   terminating normal-form or Church-Rosser theorem.

The remaining global gap is now cleanly separated into two parts: assemble
and complete the finite rooted 2-complex, then prove that arbitrary
descendant-carrier critical peaks reduce to finitely many transported local
schemas.  Neither reduction is established here.

## 8. Nonclaims

- Search completeness is only for the 3,105 frozen predecessor pairs,
  residual depth at most two, the root-support union and conditional closed
  source one-ring, with the declared non-backtracking convention.
- The zero remaining input census is not a universal residual-depth bound
  and does not imply that arbitrary descendant peaks join.
- Only forward root descriptors on one carrier are paired.  Inverse-root
  peaks at descendants and arbitrary reachable-carrier peaks remain outside
  the cut.
- The representative path complex contains this new polygon sector only.
  Its `H1` is not the `H1` of the complete rooted or global Squier complex;
  its zero boundary kernel does not classify cross-sector or descendant
  higher relations.
- Reversible primitive moves remain unoriented.  There is no termination,
  normal form, completion, Church-Rosser or global confluence theorem.
- `Phi_M` remains non-invariant.  The construction transports its measured
  defect and does not repair it.
- This is the named torus over `F_2`.  It does not merge with or supersede
  the integral bounded Works 2-23--2-30.
- No other-manifold, cover, embedding, dimension-3, `Phi`-recovery or
  succinctness claim is made.

## 9. Recommended next scope

The next logical cut is the **assembled rooted coherent presentation and
descendant-schema audit**:

1. assemble the Work-2-33 disjoint squares, Work-2-34 shallow overlap
   diamonds and this work's long polygons into one labelled root-forward
   path complex, identifying shared carrier vertices and directed arithmetic
   edges by replay rather than by digest coincidence alone;
2. compute its complete `F_2` polygon boundary rank, `H1` and
   `kernel(partial_2)`, classify minimal triangle/prism/cube relations and
   adjoin only explicitly replayed 3-cells needed for the measured kernel;
3. enumerate inverse and mixed-orientation critical schemas on the immediate
   descendant carriers, quotient them by link type and labelled provenance,
   and test whether every schema transports to the assembled rooted cells
   modulo the declared backtrack relations;
4. formulate a conditional coherent-groupoid theorem only if that audit
   supplies a finite descendant reduction; otherwise publish the first
   escaping schema as the next bounded obligation.

This is the smallest next scope that connects the now-measured root polygons
to a genuinely global argument.  Increasing residual depth again on the
same frozen inputs would no longer address the principal gap.
