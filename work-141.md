# Work 141 — Unit operation geometry, links, and Hodge shadows

## 1. Outcome

Work 141 makes the first exact metric pass over the witnessed operation-fold
lineage.  Its central result is a separation, not a single canonical metric:

\[
\boxed{
\begin{array}{c}
\text{directed state-graph metric}\
\text{local Boolean-cube charts}\
\text{forward operation link}\
\text{full topological corner link}\
\text{unit Hodge geometry}
\end{array}
\quad\text{are different typed objects.}}
\tag{141.1}
\]

All five carry useful information.  None may be recovered automatically from
the others.

Two discoveries drive the result.

First, Work 44's 83 native path-pair cells are not 83 Euclidean squares.
Only 35 have literal two-by-two square boundaries.  The remaining 48 are
bigons, triangles, or asymmetric path quadrilaterals.  The outgoing operation
link has one three-clique without a cube, while the full corner-link audit has
12 such cliques and already fails regularity because distinct cell corners
can have the same link support.

Second, every admitted occurrence-fold cell is locally an honest Boolean
cube, but the global partition quotient is naturally cubical-set/CW data, not
automatically a regular cube complex.  The quotient produces repeated corner
supports, additional link defects, and three exact open four-cube boundaries
in \(P_4\).

The implementation therefore freezes exact geometric evidence while refusing
the tempting global CAT(0) interpretation.

## 2. Metric types and conventions

Every released metric record names:

- its carrier and presentation;
- whether edges are directed and whether parallel edge tokens are retained;
- whether it is combinatorial, Euclidean-chart, link, or Hodge data;
- its coefficient system and boundary policy; and
- whether its cells are native, adapter-generated, or merely a shadow.

An elementary operation edge has combinatorial length one.  An admitted
\(q\)-fold Boolean cell receives the standard metric on \([0,1]^q\).  Its
axis certificate is exact:

\[
\lVert e_i\rVert^2=1,
\qquad
\langle e_i,e_j\rangle=0\quad(i\ne j),
\qquad
\lVert e_i-e_j\rVert^2=2.
\tag{141.2}
\]

No floating-point inverse cosine is needed.  Graph distance and local
Euclidean distance remain different: opposite corners of \(Q_2\) or \(Q_3\)
are two or three operation edges apart, but have Euclidean distances
\(\sqrt2\) and \(\sqrt3\) inside the chart.

## 3. Work 44: the carrier is not a cube complex

The exact native inventory remains

\[
(\#C_0,\#C_1,\#C_2)=(50,111,83).
\]

The two boundary-route lengths of its cells have census

| left/right lengths | cells |
|---:|---:|
| \((1,1)\) | 33 |
| \((2,1)\) | 9 |
| \((1,3)\) | 5 |
| \((3,1)\) | 1 |
| \((2,2)\) | 35 |

The 35 two-by-two cells alone have four distinct boundary edge tokens and
four distinct state vertices.  They split as

\[
29\ \text{overlap diamonds}
\quad+\quad
6\ \text{disjoint Peiffer squares}.
\tag{141.3}
\]

Every one receives a literal \(Q_2\) chart satisfying (141.2).  The record
keeps `square_shape` separate from `boolean_independence`: the 29 overlap
diamonds certify square-shaped confluence, whereas only the six disjoint
cells carry the native independence classification.

The other 48 cells are retained as native topological cells but receive no
cubical angle:

\[
33\ \text{bigons},\qquad
9\ \text{triangles},\qquad
6\ \text{one-versus-three path quadrilaterals}.
\]

A four-edge boundary is therefore not by itself a two-order operation
square.

## 4. Work-44 state-graph metric

All 111 directed rewrite tokens have length one.  Parallel tokens remain
distinct even though only 81 ordered endpoint pairs are adjacent.  Among the
223 nonidentity reachable ordered state pairs, the distance census is

\[
d_1:81,
\quad d_2:81,
\quad d_3:55,
\quad d_4:6.
\tag{141.4}
\]

Together with 50 identities this recovers Work 139's 273 forward-reachable
pairs.  The directed diameter is four.

Counting shortest **edge-token words**, rather than only vertex paths, gives

\[
1^{92},\quad2^{78},\quad3^{13},\quad4^{20},\quad6^{20},
\tag{141.5}
\]

or 487 geodesic words over the 223 pairs.  This is where retaining parallel
rewrite evidence changes the metric multiplicity.

After forgetting direction, the 1,225 unordered state pairs have distances

\[
d_1:81, d_2:384, d_3:398, d_4:228, d_5:104, d_6:30,
\tag{141.6}
\]

so the undirected diameter is six.

## 5. Forward and corner links disagree

### 5.1 Forward operation link

The forward link uses outgoing operation occurrences at their common source.
Across Work 44 it has 111 direction occurrences and 35 square edges.  Since
there are no native 3-cells, it has no witnessed link triangles.

Exactly one source link contains a three-clique: at state `v4`, directions

```text
edge 10  add-zero at root
edge 11  add-zero at (1,0)
edge 12  mul-one  at (1,)
```

are pairwise joined by native cells 8, 9, and 10, and all three pairwise
routes meet `v10`.  There is no native cube.  This is one exact forward
three-flag defect: a common endpoint and three pairwise cells do not
manufacture joint coherence.

### 5.2 Full topological corner links

The full corner construction keeps incoming and outgoing germs at every
corner of every literal square.  It has

\[
222\ \text{incident edge germs},
\qquad
140\ \text{square-corner incidences}.
\]

Those incidences collapse to 107 supported link edges, leaving 33 duplicate
corner-edge incidences.  The supported link graphs contain 12 triangle
cliques:

\[
1\text{ at }v4,
\qquad9\text{ at }v10,
\qquad2\text{ at }v48.
\tag{141.7}
\]

No clique has a native link triangle because Work 44 has no 3-cells.
However, the stronger warning comes first: repeated link-edge supports mean
this quotient is not an ordinary regular simplicial-link cube complex.
Consequently Work 141 makes no Gromov-link or CAT(0) inference.

## 6. Work-44 unit Hodge data

The native based chain complex admits a unit rational inner product regardless
of which 2-cells are cubical.  For

\[
\Delta_q=d_q^Td_q+d_{q+1}d_{q+1}^T,
\]

the full native Laplacian ranks and nullities are

\[
\operatorname{rank}(\Delta_0,\Delta_1,\Delta_2)=(49,111,62),
\qquad
\operatorname{null}(\Delta_0,\Delta_1,\Delta_2)=(1,0,21).
\tag{141.8}
\]

Since \(C_3=0\), every native two-cycle is unit-harmonic.  This statement is
basis- and weight-relative, even though its dimension agrees with homology.

Keeping all 111 edges but only the 35 square cells gives

\[
\operatorname{rank}d_2=34,
\qquad
\operatorname{null}\Delta=(1,28,1).
\tag{141.9}
\]

The six disjoint squares alone give

\[
\operatorname{rank}d_2=6,
\qquad
\operatorname{null}\Delta=(1,56,0).
\tag{141.10}
\]

Thus independence cells and all confluence squares define sharply different
Hodge sectors.

Work 139's missing native boundary `(28,47,-30)` remains missing.  Its formal
Čech triangle `(11,20,10)` contributes neither a native square edge nor a
native link filler here.

## 7. Occurrence-fold cells are locally Boolean

The admitted occurrence-fold complexes through arity four have chain ranks

\[
\begin{array}{c|c}
m& (\#C_0,\#C_1,\ldots)\\\hline
1&(1)\\
2&(2,1)\\
3&(5,6,3)\\
4&(15,31,33,16).
\end{array}
\tag{141.11}
\]

Every admitted cell with \(q\) current proposals is independently checked as
a \(q\)-cube chart with \(2^q\) distinct local outcomes and exactly \(2q\)
oriented faces.  Normalization transport is part of the face certificate.
Consequently all three \(P_3\) two-cells and all 33 \(P_4\) two-cells carry
\(Q_2\) charts, and all 16 \(P_4\) three-cells carry \(Q_3\) charts with

\[
(8\text{ vertices},12\text{ edges},6\text{ squares}).
\]

This local theorem survives even though global corner supports can identify.

## 8. Occurrence-state geodesics

The directed nonidentity state-pair distance data is

| complex | distance census | diameter |
|---|---|---:|
| \(P_2\) | \(d_1:1\) | 1 |
| \(P_3\) | \(d_1:6,d_2:1\) | 2 |
| \(P_4\) | \(d_1:31,d_2:13,d_3:1\) | 3 |

The unique distance-two endpoint pair in \(P_3\) has three geodesics.  In
\(P_4\), the geodesic-word multiplicity census is

\[
1^{31},\qquad2^3,\qquad3^{10},\qquad18^1.
\tag{141.12}
\]

The undirected distance censuses are

\[
P_3:(d_1:6,d_2:4),
\qquad
P_4:(d_1:31,d_2:49,d_3:25).
\tag{141.13}
\]

## 9. Graphic-matroid forward links

At a partition with \(k\) current blocks, forward merge directions are the
edges of \(K_k\), and witnessed joint directions are forests.  The outgoing
link is therefore the graphic-matroid independence complex in this bounded
fixture.

| \(k\) | link vertices | edges | triangles | missing triangle cliques |
|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 0 |
| 2 | 1 | 0 | 0 | 0 |
| 3 | 3 | 3 | 0 | 1 |
| 4 | 6 | 15 | 16 | 4 |

For \(k=3\), the three-cycle is the unique minimal dependence.  For \(k=4\),
the four missing triangles are the four triangles of \(K_4\).

The block-count profiles imply one forward defect in \(P_3\) and ten in
\(P_4\): six at the six three-block states and four at the discrete state.

## 10. Quotient corner links and open higher boundaries

The aggregate full corner audit for \(P_3\) has 12 direction germs and 12
square-corner incidences, but only nine supported link edges.  Its three
duplicate incidences demonstrate nonregular gluing.  Both the discrete and
fully merged states have a three-clique without a link triangle, so the full
corner count is two rather than the forward count one.

For \(P_4\), the aggregate census is

\[
\begin{array}{c|r}
\text{direction germs}&62\\
\text{square-corner incidences}&132\\
\text{supported link edges}&102\\
\text{duplicate edge incidences}&30\\
\text{cube-corner incidences}&128\\
\text{supported link triangles}&65\\
\text{duplicate triangle incidences}&63\\
\text{triangle cliques / missing}&85/20\\
\text{four-cliques / tetrahedral shells}&38/4.
\end{array}
\tag{141.14}
\]

The four tetrahedral shells include three exact open four-cube boundaries at
the discrete state.  Each is indexed by a four-cycle in \(K_4\).  For the
representative axes

\[
(01,12,23,03),
\]

all four three-axis subsets are forests and hence admitted \(Q_3\) faces, but
the four-axis family is cyclic and has no \(Q_4\) filler.  Its 16 subsets
produce only 12 distinct normalized outcomes; the fully merged outcome has
multiplicity five.

The smaller controls explain the obstruction:

\[
\text{triangle cycle}:8\text{ subsets}/5\text{ outcomes},
\qquad
\text{duplicate axis}:4/2.
\tag{141.15}
\]

An exact closed family of faces is therefore stored as `OpenHigherBoundary`,
never upgraded to a cell by boundary closure alone.

## 11. Hodge sees free cycles, not integral torsion

The unit rational Hodge nullities of the occurrence complexes are

\[
P_1:(1),\quad
P_2:(1,0),\quad
P_3:(1,0,1),\quad
P_4:(1,0,0,0).
\tag{141.16}
\]

The frozen \(P_3\) top cycle has coefficients \((1,-1,1)\), squared unit norm
three, and is harmonic.

The frozen \(P_4\) order-two cycle also has squared chain norm three, but its
rational harmonic projection is zero because

\[
d_3y=2z.
\tag{141.17}
\]

This is a sharp reminder that real or rational Hodge theory does not detect
integral torsion merely from the energy of a chosen chain representative.

## 12. Lineage and static controls

The Work-137 arm-lineage graph is a metric object different from the Work-44
state graph.  It has 111 edge-class vertices, 71 adjacency edges, and 124
strict reachable pairs with distances

\[
d_1:71,d_2:35,d_3:13,d_4:5.
\tag{141.18}
\]

Every reachable pair has a unique directed geodesic.  Only 77 endpoint
geodesics occur inside a selected source arm; 47 fail to lift, with failure
distances

\[
d_2:29,d_3:13,d_4:5.
\tag{141.19}
\]

This separates weak endpoint lifting from strong pathwise geodesic lifting.

Work 136's parity nerve is semi-simplicial display evidence, not an operation
state complex.  Its separately named candidate-link shadow has six direction
labels, 12 pair edges forming \(K_{2,2,2}\), and eight triangle cliques.  Each
parity jointly lifts four complementary triangles and misses four.  The raw
support complex has ranks \((6,12,4)\) and homology

\[
(\mathbb Z,\mathbb Z^3,0),
\]

while its raw occurrence nerve is four disjoint filled triangles.  No native
cubical metric is assigned.  The Work-137 parity spine further shows that
four of eight three-step geodesic words—16 after collar variants—lack a
source history.

Finally, Work 132's static \((P_2)^4\) census has 16 state combinations but
does not thereby acquire 24 squares, eight cubes, and one four-cube.  It gets
only four separately witnessed interval metrics.  Cross-axis angles remain
absent.

## 13. Formal surface

The generic Lean layer records the reusable implications rather than the
large finite censuses:

- directed multigraph paths retain edge identifiers;
- weak endpoint-geodesic lift and strong pathwise-geodesic lift are distinct;
- standard Boolean charts have exact unit Gram data;
- a link simplex carries a cube witness and therefore yields its clique;
- a missing triangle refutes three-flagness;
- link regularity is a separate prerequisite for cube-complex theorems;
- a closed open-cube boundary need not have a filler; and
- over the rationals, top cycles are harmonic while integral torsion becomes
  a rational boundary.

No formal or executable theorem states the converse `clique -> cube`.

## 14. Frozen claims and nonclaims

Promoted in the named finite scopes:

1. the exact Work-44 and \(P_1\)-through-\(P_4\) state metrics;
2. exact \(Q_2\)/\(Q_3\) charts only for replayed Boolean cells;
3. exact forward and full-corner link inventories with witnesses;
4. the listed missing-triangle and open-four-boundary defects;
5. the displayed unit rational Hodge calculations; and
6. the Work-137 geodesic-lifting negative.

Not promoted:

- all Work-44 cells are cubes;
- square shape implies disjoint independence;
- an endpoint, a clique, or a closed boundary supplies a higher cell;
- the full quotient corner links are regular simplicial links;
- any global CAT(0), sectional-curvature, or unrestricted coherence theorem;
- rational Hodge detects the \(P_4\) integral torsion class;
- the Work-136 parity nerve or Work-132 static product is a native operation
  cube complex; or
- semantic Čech simplices may be imported as native metric cells.

## 15. Reproducibility

The release experiment is

```bash
python experiments/exp156_unit_operation_geometry.py
```

It freezes the exact source boundary, production and independent digests,
all finite inventories, named negative controls, and the generic Lean surface.
The frozen implementation hashes are
`4f38302a70d6c3be8268cb8bfc7601210a93cc13995f141750398bf743bbfdf5`,
`68970f4db2960bcba9b3b3cd901a7e53e0ec58b242affd4fc77195971bebe6e1`,
and
`beb0c26fac878c081e21d498863207124d804774f2e61713911afc5145bd8b76`.
The production, clean reconstruction, and combined-review report digests are
respectively
`912ae2e88f697697385c6d4c64fe5f0119a67f0586c6c25c57ffcd75c4639402`,
`2b8edf32f58b5e1b5f2f80d2cd385c9ff3c503c5c42fee3e44f4db3a3cc35d63`,
and
`2fa05c65f72806a51a924bda1ef0eb4dc852010974b0eca477a68cbf06c2fe5f`.
The final independent release gate reports **72 passed, 0 failed; 21 attacks
rejected**.
