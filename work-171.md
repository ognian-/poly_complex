# Work 171 — witnessed permutohedral route geometry

Status: complete.

Date: 2026-08-27.

Third work of the Witnessed Route / Cell Geometry campaign.

## 1. Outcome

Work 171 turns each Work-170 route set into its permutohedral comparison
geometry.  The result is positive, with one important qualification:

> Every adjacent swap has a literal source-square witness, but some higher
> route coherences require the whole joint source cell and cannot be reduced
> to one minimal source square.

Ordered set partitions construct every face through four axes:

| axes | permutohedron face vector |
|---:|---|
| 0 | \((1)\) |
| 1 | \((1)\) |
| 2 | \((2,1)\) |
| 3 | \((6,6,1)\) |
| 4 | \((24,36,14,1)\) |

Thus the factor \(Q_4\) gives the full three-dimensional permutohedron:
24 route vertices, 36 adjacent-swap edges, fourteen two-faces, and one top
cell.

## 2. Ordered partitions are the face coordinates

For a source cell with axes \(A\), an ordered partition

\[
B_1\mid B_2\mid\cdots\mid B_k
\tag{171.1}
\]

retains precisely the routes that execute every axis of \(B_i\) before every
axis of \(B_{i+1}\), while allowing arbitrary order inside each block.  Its
dimension and vertex count are

\[
\dim F=q-k,
\qquad
|F_0|=\prod_i |B_i|!.
\tag{171.2}
\]

Singleton blocks give a route vertex.  One two-axis block gives an edge.
One three-axis block gives the familiar six-route hexagon.  In four axes,
two two-axis blocks give a square, while one three-axis block and one
singleton give a hexagon.

All generic route graphs through \(q=4\) are connected, and every constructed
face has exactly the vertex count in (171.2).

## 3. Literal adjacent-swap squares

Consider two routes that differ by exchanging adjacent axes \(a,b\).  Axes
earlier in the common order are fixed to executed; axes later in the order
are fixed to skipped.  The remaining source face has the four root-corner
tokens

\[
I,\qquad I\cup\{a\},\qquad I\cup\{b\},\qquad I\cup\{a,b\}.
\tag{171.3}
\]

This is the actual \(Q_2\) face witnessing the route edge.  Work 171 verifies
the source-face digest, all four corner tokens, and equality of the two route
endpoints for every edge.

The exact primary counts are:

| sector | route vertices | swap edges | literal source squares |
|---|---:|---:|---:|
| factor \(Q_4\) | 24 | 36 | 36 |
| occurrence \(P_1\) | 1 | 0 | 0 |
| occurrence \(P_2\) | 3 | 0 | 0 |
| occurrence \(P_3\) | 17 | 3 | 3 |
| occurrence \(P_4\) | 208 | 129 | 129 |

No edge is admitted merely because its endpoints agree.

## 4. Higher witnesses and the first subtlety

Every higher permutohedron face retains the token of the one source cell that
jointly supplies all its route vertices.

For a face with one non-singleton block, the other singleton axes can be
fixed before or after it.  This gives a minimal source face:

- a two-axis source face for a swap edge;
- a three-axis source face for a route hexagon; and
- the full four-axis source face for the top factor permutohedron.

The six square two-faces of the four-axis permutohedron are different.  Each
encodes two separated two-axis reorderings.  No single source \(Q_2\) contains
the complete four-route history.  Their joint witness is the source \(Q_4\).

| factor higher witness | count |
|---|---:|
| two-faces | 14 |
| hexagons with minimal \(Q_3\) | 8 |
| squares requiring joint \(Q_4\) | 6 |
| all higher faces | 15 |
| higher joint witnesses | 15 |

The occurrence line supplies sixteen permutohedral two-faces, all the
hexagons over its degree-three source cells.  They have literal joint
source-cell witnesses.

This is useful structure, not a defect: the route-face dimension measures
coherence between execution orders, while the source witness dimension
measures how much state-cell jointness is needed to justify it.

## 5. Formal endpoint pairs versus source witnesses

Work 171 compares ordered pairs only; it does not yet build the full Čech
nerve.  For routes released to the same endpoint, it distinguishes:

\[
\text{formal endpoint pair}
\supseteq
\text{same-source witnessed pair}
\supseteq
\text{adjacent-swap pair}.
\tag{171.4}
\]

The factor fixture has one source cell, so its 576 formal ordered pairs are
all same-source; 72 ordered pairs are adjacent swaps.

Occurrence endpoints identify routes from many different cells:

| complex | routes | endpoint fibers | formal pairs | same-source pairs | cross-source formal pairs | adjacent ordered pairs |
|---|---:|---|---:|---:|---:|---:|
| \(P_1\) | 1 | \(1\) | 1 | 1 | 0 | 0 |
| \(P_2\) | 3 | \(1,2\) | 5 | 3 | 2 | 0 |
| \(P_3\) | 17 | \(1,2,2,2,10\) | 113 | 23 | 90 | 6 |
| \(P_4\) | 208 | \(1,2,2,2,2,2,2,5,5,5,10,10,10,10,140\) | 20,100 | 754 | 19,346 | 258 |

| aggregate pair class | count |
|---|---:|
| formal endpoint pairs | 20,795 |
| same-source witnessed pairs | 1,357 |
| cross-source formal pairs | 19,438 |
| adjacent-swap ordered pairs | 336 |

This is decisive evidence against identifying endpoint-kernel coherence with
source-witnessed route geometry.

## 6. Pairwise squares without a cube

A three-axis control supplies six route vertices and six separate adjacent
square witnesses, producing the \(S_3\) hexagon graph.  It deliberately
supplies no joint source three-cell.  Consequently the graph has one cycle,
but no permutohedral two-cell is admitted to fill it.

| pinned control | count |
|---|---:|
| Work 136 checkerboard pair support | 12 |
| joint triples per parity ensemble | 4 |
| missing joint triples per parity ensemble | 4 |
| Work 141 forward three-flags without a cube | 1 |

Pairwise evidence is therefore sufficient for the one-skeleton and
insufficient for the higher cell.

## 7. Independent reconstruction

The clean reviewer independently enumerates ordered partitions, adjacent
transpositions, connected components, face vectors, endpoint fibers, and the
no-cube control.  It does not import Work-171 production.  Twenty typed
projections agree.

| review layer | digest |
|---|---|
| clean | 410263b05397ca43472e431b83527442344412e04b50d764526c8eab19093593 |
| public | f24535cd5e34ec466ad2da88be5fe93be1cc7f6de478671f04cbd24a357a82d3 |
| combined | edd7f05d944c420074430a3b8983e8525087ec223de934e72e6ba4a394d2083a |

| frozen source | SHA-256 |
|---|---|
| production | ccfb0a10279b76770b6bb77f39966705bc2dd522d2e76520609aebb5002ef336 |
| review | c411891f8f5e407713470748efde8c7a494e75521ef9981027e1d3ca94a7a369 |
| gate | f6b8badc24527991eae74bfe150775a8df3cf563ca68e4825f62860e656f1a2e |

Production identifier:

    Coh_poly/work171-permutohedral-route-witnesses/v1

Production digest:

    08506a8f1068177ead10284535dfe46283a7656205277d26fc9cd3286c310c80

Release result:

    RESULT: 108 passed, 0 failed; 22 attacks rejected

No predecessor experiment is replayed.

## 8. Retained boundary

Work 171 does not claim:

- that a route permutohedron is the same object as its source state cube;
- a swap edge from endpoint equality without its source square token;
- a minimal source \(Q_2\) for separated-swap permutohedron squares;
- a joint cube or filled hexagon from pairwise square witnesses;
- that same endpoint implies a shared source witness;
- a full formal or witnessed Čech nerve;
- equality of the source-witnessed relation and the endpoint kernel pair;
- staircase signs or a route chain complex;
- a chain map, homology comparison, or transport of \(P_4\) torsion;
- metric, curvature, Hodge, indexed schedule, or HDAG results; or
- a path fibration or global route-cell ontology.

## 9. Next construction

Work 172 must orient the route simplices, construct the signed staircase sum,
prove its local boundary identity, and test whether these local chains glue
over the actual factor \(Q_4\) and the occurrence \(P_m\) faces.  Work 171
supplies the necessary route and witness tokens; it does not pre-decide the
signs.
