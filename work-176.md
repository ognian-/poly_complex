# Work 176 — orthoscheme duality, declared metrics, and Hodge dependence

Status: complete.

Date: 2026-08-27.

Eighth work of the Witnessed Route / Cell Geometry campaign.

## 1. Outcome

Work 176 identifies the geometric relation that was still missing between
Works 171 and 172:

\[
\boxed{
\begin{array}{c}
\text{monotone routes through a supplied Boolean }q\text{-cell}
\\[1mm]
\longleftrightarrow
\\[1mm]
\text{top orthoschemes in its staircase triangulation},
\end{array}}
\tag{176.1}
\]

and, in the released range \(q\le4\),

\[
\boxed{
\text{the route permutohedron is the internal dual cell around the
long cube diagonal}.}
\tag{176.2}
\]

Adjacent route swaps are exactly pairs of top simplices sharing an internal
codimension-one facet.  Their dual-graph distance is Kendall distance.  The
six routes of a supplied \(Q_3\) therefore form the hexagonal dual cell seen
in Work 171; the 24 routes of a supplied \(Q_4\) form the
\((24,36,14,1)\) three-dimensional permutohedron with six square and eight
hexagonal faces.

This is not merely a matching count.  Prefix vertices, every simplex
intersection, determinant-one Gram matrices, and opposite-side facet signs
were checked literally.

The second result is an equally useful boundary:

\[
T_q^{\mathsf T}T_q=q!I.
\tag{176.3}
\]

Thus route multiplicity is exactly the unit-chain energy inflation of the
staircase subdivision map in degree \(q\).  Integral homology is preserved,
but unit Hodge geometry generally is not: 28 of 31 subdivision/Laplacian
squares fail.

## 2. One route, one orthoscheme

For a route \(\sigma\in S_q\), let

\[
v_k=e_{\sigma(1)}+\cdots+e_{\sigma(k)},
\qquad 0\le k\le q.
\tag{176.4}
\]

The simplex

\[
[v_0,v_1,\ldots,v_q]
\tag{176.5}
\]

is the staircase simplex indexed by that route.  Relative to \(v_0\), its
Gram matrix is

\[
G_q(i,j)=\min(i,j).
\tag{176.6}
\]

For example,

\[
G_4=
\begin{pmatrix}
1&1&1&1\\
1&2&2&2\\
1&2&3&3\\
1&2&3&4
\end{pmatrix},
\qquad \det G_4=1.
\tag{176.7}
\]

Every orthoscheme therefore has Euclidean volume \(1/q!\), and the \(q!\)
routes tile unit \(Q_q\) with total volume one.

| \(q\) | corners | routes/top simplices | internal facets | boundary facets | dual face vector |
|---:|---:|---:|---:|---:|---|
| 0 | 1 | 1 | 0 | 0 | \((1)\) |
| 1 | 2 | 1 | 0 | 2 | \((1)\) |
| 2 | 4 | 2 | 1 | 4 | \((2,1)\) |
| 3 | 8 | 6 | 6 | 12 | \((6,6,1)\) |
| 4 | 16 | 24 | 36 | 48 | \((24,36,14,1)\) |

All \(292\) unordered simplex-pair comparisons through \(q=4\) satisfy

\[
\#(\Delta_\sigma\cap\Delta_\tau)=q
\iff
d_K(\sigma,\tau)=1.
\tag{176.8}
\]

For every one of the 43 internal facets, the two exclusive simplex vertices
have opposite determinant signs relative to the common affine hyperplane.
The declared Euclidean realization is therefore flat across each internal
staircase facet.

## 3. Kendall geometry is dual geometry

The route-dual graph has one vertex per route and one edge per adjacent swap.
Its distance is the Kendall inversion distance.  For \(S_4\), the unordered
distance census is

```text
distance 1  36 pairs
distance 2  60 pairs
distance 3  72 pairs
distance 4  60 pairs
distance 5  36 pairs
distance 6  12 pairs
```

The diameter is six.  The six commuting-swap squares and eight braid
hexagons are exactly the two-face census of the \(S_4\) permutohedron.

The source-cell hypothesis remains essential.  A supplied \(Q_3\) gives the
dual hexagonal filler.  Work 171's control has the same six route vertices,
six adjacent-swap edges, and cycle rank one, but only separately supplied
squares and no joint source three-cell.  Its filled dual-cell count remains
zero.

Similarly, occurrence \(P_4\) has 16 genuine three-cells and hence 16 genuine
dual hexagons, but no four-cell and hence no three-dimensional dual
permutohedron.  Work 141's three open four-shells are not upgraded to fillers.

## 4. Five declared distances remain different

The same route carries several legitimate but nonidentical measurements.

1. In the cubical one-skeleton, a monotone route has length \(q\), equal to
   the endpoint graph distance, so its graph path excess is zero.
2. In the embedded Euclidean cube, the endpoint chord has squared length
   \(q\); the axis path makes \(q-1\) orthogonal turns and is nongeodesic for
   \(q\ge2\).
3. In the abstract unit-simplex metric on its staircase simplex, the direct
   endpoint edge has length one, so the route-word excess is \(q-1\).
4. Between routes, the internal-dual metric is Kendall distance.
5. In the witnessed route Čech complex, all routes from one source cell span
   a full simplex.

These metrics live on different typed sets.  In particular, route vertices
are not corner vertices: a route indexes a top simplex whose vertices are
corners.

## 5. The Čech simplex is not the dual permutohedron

For one \(q\)-cell, the witnessed source Čech component is

\[
\Delta^{q!-1}
\tag{176.9}
\]

on the route occurrences.  The internal dual object has the permutohedron
face vector.  They agree on vertices, but the Čech completion adds every
pairwise edge:

| \(q\) | dual edges | witnessed Čech edges | extra edges |
|---:|---:|---:|---:|
| 2 | 1 | 1 | 0 |
| 3 | 6 | 15 | 9 |
| 4 | 36 | 276 | 240 |

The factor root realizes the last row literally.  Across occurrence \(P_4\),
the native dual graphs have 129 edges, while the witnessed source components
have 273 edges, a gap of 144.  The full-simplex completion records common
source comparability; it is neither the internal dual cell nor the staircase
triangulation.

## 6. Route count is subdivision energy

Let the native and simplicial chain bases both have unit inner product.
Distinct native cells have disjoint support-tagged top simplices, and every
degree-\(q\) cell contributes exactly \(q!\) coefficients of magnitude one.
Consequently all 31 degree maps across the nine Work-173 carriers satisfy

\[
T_q^{\mathsf T}T_q=q!I.
\tag{176.10}
\]

The unweighted map is isometric only in degrees zero and one.  In degree two
it doubles squared norm; in degree three it multiplies by six; in degree four
by 24.  This is the chain-level metric shadow of route multiplicity.

The carrier census is:

| carrier | route/top-simplex occurrences | dual edges | native Hodge nullity |
|---|---:|---:|---|
| factor \(Q_4\) | 168 | 108 | \((1,0,0,0,0)\) |
| occurrence \(P_1\) | 1 | 0 | \((1)\) |
| occurrence \(P_2\) | 3 | 0 | \((1,0)\) |
| occurrence \(P_3\) | 17 | 3 | \((1,0,1)\) |
| occurrence \(P_4\) | 208 | 129 | \((1,0,0,0)\) |
| disjoint colored \(Q_4\) | 168 | 108 | \((1,0,0,0,0)\) |
| coupled colored triangle | 20 | 3 | \((1,2,0)\) |
| coarse colored \(P_4\) | 297 | 159 | \((1,5,6,0)\) |
| fine colored \(P_4\) | 397 | 228 | \((1,6,10,0)\) |

Native and subdivided rational Hodge nullities agree, as required by the
chain equivalence.  Their Laplacians and spectra do not.  For factor \(Q_4\),
the trace changes from

```text
native       (64,160,144,56,8)
subdivided   (130,460,666,456,120).
```

The unit Hodge square \(\Delta_{\mathrm{sub}}T=T\Delta_{\mathrm{native}}\)
fails in all five factor degrees and in 28 of the 31 carrier degrees overall.

## 7. Hodge naturality needs metric and coface data

Signed occurrence relabellings and factor-coordinate permutations are unit
isometries.  They commute with both native and subdivided Hodge Laplacians:

| family | degree checks | native failures | subdivided failures |
|---|---:|---:|---:|
| occurrence permutations | 119 | 0 | 0 |
| factor permutations | 120 | 0 | 0 |

Singleton insertion gives the sharper control.  Its native and simplicial
basis maps are isometric injections and are exact chain maps, yet all six
native and all six subdivided Hodge squares fail.  The upper-Laplacian term
depends on target cofaces that are absent from the source:

\[
d_{q+1}d_{q+1}^{\mathsf T}.
\tag{176.11}
\]

Therefore

\[
\boxed{\text{isometric chain-map naturality does not imply Hodge naturality}.}
\tag{176.12}
\]

A suitable theorem needs a stronger coface or adjoint compatibility
hypothesis.

## 8. Rational Hodge, mod-two homology, and torsion

The \(P_3\) free top cycle has squared unit norm three natively and six after
subdivision.  It remains rational harmonic, with

\[
b_{\mathbb Q}(P_3)=b_{\mathbb F_2}(P_3)=(1,0,1).
\tag{176.13}
\]

The \(P_4\) order-two cycle has the same norm pair \((3,6)\), but its rational
class and harmonic projection vanish.  Mod two it becomes visible:

\[
b_{\mathbb Q}(P_4)=(1,0,0,0),
\qquad
b_{\mathbb F_2}(P_4)=(1,0,1,1).
\tag{176.14}
\]

Both tuples survive subdivision.  The extra mod-two degrees are the torsion
class and its universal-coefficient companion.  Meanwhile both formal route
Čech complexes have zero positive homology.  Neither representative norm nor
rational unit Hodge nor endpoint completion can replace the integral chain
model.

## 9. Independent reconstruction

The clean reviewer imports no Work-176 production code.  It independently
enumerates prefix simplices and ordered partitions, reconstructs every
Kendall-distance census and shared-facet count, recomputes all nine
\(T^{\mathsf T}T\) identities and Hodge traces, calculates mod-two Betti
numbers, and rereads only the literal witness inventories.

Eight aggregate public comparisons agree.

| review layer | digest |
|---|---|
| clean | 112fdadf3fbb429586cb9e69f073f3bf5fe9bc27b7061d5a2911bcffadde3626 |
| public | 6a0e7ff295faae046af421788237455a447901c316e993ed209e5c774d7ed011 |
| combined | 77b8f665caea1e159235e39e472d4f9722532aa95eac25d9c031762d771424c2 |

Production identifier and digest:

```text
Coh_poly/work176-route-dual-hodge-geometry/v1
ea559ab42b65b70271a25145ed22f9c5921e898793ba81a2bb9606d1ce18bd72
```

Frozen source hashes:

```text
production  4a1e4d064bd2ef4047f323c2518487a6f3282d3df9e410f2c1c27b9e13ddb192
review      296235f809e26cf8c41314682491c1f9dff16f03cd83bb3f4ae7f4ba30032732
gate        26616bf16ce31d923e3038d756773652337b7fe6c61058b4e2f0a90384f47c99
```

Release result:

    RESULT: 103 passed, 0 failed; 18 attacks rejected

No predecessor experiment is replayed.

## 10. Retained boundary

Work 176 does not claim:

- that the route permutohedron is the source state cube;
- that route vertices are cube-corner vertices;
- that the witnessed Čech simplex is the internal dual cell;
- a dual filler without its supplied source cell;
- invariance of unit chain-basis Hodge geometry under subdivision;
- Hodge naturality from chain naturality alone;
- detection of integral torsion by rational Hodge data;
- identity of Euclidean, cubical, simplex, Kendall, and Čech metrics;
- global CAT(0), Regge-curvature, or angle-deficit conclusions from flat
  internal orthoscheme facets; or
- an intrinsic metric or Hodge structure on arbitrary computational
  complexes.

## 11. Next step

Work 177 should lift the newly identified local package to **symbolic indexed
families**.  A finite schema should represent \(\operatorname{Map}_D\),
\(\operatorname{Reduce}_D\), and tiled/reindexed route fibers without
materializing their instances.  Schedule maps, semantic decomposition maps,
and dual-route geometry must remain separate, with guarded legality for
dependences, reduction algebra, and numerical reassociation.
