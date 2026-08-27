# Work 177 — symbolic indexed route families and guarded scheduling

Status: complete.

Date: 2026-08-27.

Ninth work of the Witnessed Route / Cell Geometry campaign.

## 1. Outcome

Work 177 lifts the local route geometry of Work 176 over a symbolic index
domain without materializing the family.  For a pointwise family of supplied
Boolean cells

\[
\{Q_q(i)\}_{i\in D},
\tag{177.1}
\]

there are three distinct objects:

\[
\boxed{
\begin{array}{rcl}
\text{local route fiber at }i
  &=& \operatorname{Perm}_q,\\
\text{all route occurrences}
  &=& \displaystyle\coprod_{i\in D}\operatorname{Perm}_q,\\
\text{simultaneous route choices}
  &=& \displaystyle\prod_{i\in D}\operatorname{Perm}_q.
\end{array}}
\tag{177.2}
\]

The coproduct has \(|D|q!\) route vertices.  The product has
\((q!)^{|D|}\) vertices.  They are not interchangeable.

For a Q4 family with \(N=10^{12}\), the released object stores eleven
symbolic descriptors while denoting

```text
corner occurrences             16,000,000,000,000
route/top-simplex occurrences  24,000,000,000,000
internal dual edges            36,000,000,000,000
internal dual two-faces        14,000,000,000,000
witnessed Cech edges          276,000,000,000,000
simultaneous choices           24^(10^12)
```

Only two route words over eight requested base indices are observed: sixteen
route nodes.  No base family and no complete local fiber at any requested
index is materialized.

## 2. Indexed-lift theorem

Let \(D\) be a finite index type and suppose every \(i\in D\) is equipped
with a supplied, token-bearing Boolean \(q\)-cell.  Pointwise lifting gives:

1. one staircase top simplex for every \((i,\sigma)\in D\times S_q\);
2. one local internal-dual edge for every adjacent swap in \(\sigma\);
3. pointwise face restriction;
4. a disjoint union of local route permutohedra; and
5. a Cartesian product as the space of simultaneous route selections.

Thus the local counts scale linearly in the occurrence family:

\[
\begin{aligned}
V_{\amalg} &= |D|q!,\\
E_{\amalg} &= |D|\frac{q!(q-1)}2,\\
C^{\rm Cech}_{1,\amalg} &= |D|\binom{q!}{2}.
\end{aligned}
\tag{177.3}
\]

The theorem does not manufacture a Boolean cell from named axes.  The
source-cell witness remains a hypothesis at every index.

The executable range remains \(q\le4\), exactly the geometric range certified
by Work 176:

| \(q\) | corners/fiber | routes/fiber | dual edges/fiber | Cech edges/fiber | energy scale |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 0 | 1 |
| 1 | 2 | 1 | 0 | 0 | 1 |
| 2 | 4 | 2 | 1 | 1 | 2 |
| 3 | 8 | 6 | 6 | 15 | 6 |
| 4 | 16 | 24 | 36 | 276 | 24 |

## 3. Face and reindex naturality

For a route \(\sigma\) and a face-axis set \(A\), restriction deletes the
axes outside \(A\) while retaining the relative order:

\[
\sigma|_A=(\sigma_j:\sigma_j\in A).
\tag{177.4}
\]

An axis bijection \(g\) satisfies

\[
(g\sigma)|_{gA}=g(\sigma|_A).
\tag{177.5}
\]

Base reindexing acts on the first coordinate and local relabelling on the
second:

\[
e(i,\sigma)=(e(i),\sigma),
\qquad
g(i,\sigma)=(i,g\sigma).
\tag{177.6}
\]

Hence constant local actions commute with base reindexing.  Kendall distance
is invariant under the local relabelling because both route words receive the
same bijection.

```text
route/face checks                         443 / 0 failures
axis/face equivariance checks           9523 / 0 failures
base/face squares                       3544 / 0 failures
base route-node round trips             1632 / 0 failures
source-token checks                     1632 / 0 failures
axis-action round trips                  618 / 0 failures
Kendall-isometry checks                 6716 / 0 failures
base/local interchange squares          1584 / 0 failures
```

The source token is indexed and moves bijectively with the base coordinate;
equal displayed states do not merge roots.

## 4. A useful gauge obstruction

A base-dependent axis relabelling \(g_i\) is a fiber-coordinate decoration,
not one constant local map.  For a base reindex \(e\), the naïve equation

\[
e\,g_i=g_{e(i)}\,e
\tag{177.7}
\]

need not hold.  The two-point Q2 control uses the transposition of the base,
the identity gauge on one fiber, and the axis swap on the other.  All four
naïve route-node squares fail.

Transporting the decoration repairs the square:

\[
(e_*g)_{e(i)}=g_i.
\tag{177.8}
\]

All four transported squares pass.  Therefore naturality is not a claim that
local coordinates are globally constant; indexed decorations must travel
with the family.

## 5. Tiling changes the base chart, not the fiber

For \(T>0\), the Work-165 coordinate refinement lifts pointwise:

\[
(i,\sigma)
\longmapsto
(i\mathbin{//}T,i\bmod T,\sigma).
\tag{177.9}
\]

The inverse is guarded by

\[
i_oT+i_i<N.
\tag{177.10}
\]

All 64 base round trips and all 2,176 lifted route-node round trips pass.
Nine ragged cases are admitted with the live-point guard; \(T=0\) is
rejected.  The local route fiber is unchanged by this coordinate chart.

## 6. Higher coherence scales symbolically

The product in (177.2) makes independent local rewrites at distinct indices
commute.  If the local dual graph has \(v\) vertices and \(e\) edges, then the
number of squares contributed by two different factors of the \(N\)-fold
Cartesian product is

\[
\binom N2 e^2v^{N-2}.
\tag{177.11}
\]

This is a square *schema*, not an enumerated list.  For two finite fibers the
independent reconstruction gives:

| local cell | product vertices | cross-index squares | lifted local squares | lifted local hexagons |
|---|---:|---:|---:|---:|
| Q2 | 4 | 1 | 0 | 0 |
| Q3 | 36 | 36 | 0 | 12 |
| Q4 | 576 | 1296 | 288 | 384 |

For the trillion-fiber Q4 family the retained formulas are

\[
\begin{aligned}
\text{cross-index squares}
  &=\binom N2 36^2 24^{N-2},\\
\text{lifted local squares}
  &=N\cdot6\cdot24^{N-1},\\
\text{lifted local hexagons}
  &=N\cdot8\cdot24^{N-1}.
\end{aligned}
\tag{177.12}
\]

This is the first concrete compression result for higher rewrite coherence in
the campaign: independent transformations are retained by a product schema,
not rediscovered at every operation instance.

## 7. Schedule is not route choice or decomposition

Thirteen typed guards distinguish four kinds of change.

Accepted:

```text
independent base reversal        base schedule
independent positive tiling      coordinate refinement
constant axis relabelling        fiber isometry
adjacent route swap              witnessed local coherence
Kendall route path               composite witnessed coherence
ragged live tile                 guarded coordinate refinement
```

Rejected:

```text
Cech edge as dual edge           conflates common source with adjacency
missing-cell filler              infers a joint witness
matmul reverse-k                 violates ordered reduction dependences
Strassen as schedule             changes 8 products to 7
nonbijective base collapse       is not reindexing
zero tile                        has no coordinate chart
IEEE reassociation              lacks a bitwise/error certificate
```

A local route choice changes the selected lineage within a supplied cell.  It
is authorized by local dual geometry, but is not silently called a base
schedule permutation.  Strassen remains a decomposition change.  Approximate
floating transformations remain a separate certified layer.

## 8. Indexed subdivision energy

For disjoint support tokens, the indexed staircase map is block diagonal:

\[
T_{D,q}=I_D\otimes T_q.
\tag{177.13}
\]

Work 176's local identity therefore lifts exactly:

\[
\boxed{
T_{D,q}^{\mathsf T}T_{D,q}
=q!I_D.
}
\tag{177.14}
\]

All 150 Gram entries for base sizes \(0,1,2,5\) and dimensions zero through
four agree.  The symbolic proof is the block-support argument, not an
extrapolation from those samples.  As in Work 176, this does not imply unit
Hodge naturality.

## 9. Independent reconstruction and release gate

The clean reviewer reconstructs the factorial, face, reindex, Kendall,
tiling, product-coherence, lazy-count, guard, and block-energy censuses before
importing the production module.  It makes twelve public comparisons and
finds no mismatch.

```text
production digest  6b66e8aead5f39e62f2b61568960013990ecd68fb146c5c5a0d58ce9013bc7b1
clean digest       7d62b1551ce6811eee8e13487e47cf50c9312dc9c05348e2ff9fcecaca7840ab
public digest      6f953ecf6c56f7e48a46b0614c2f6e8cc0e77223869932e66c6324fc19d3c93d
combined digest    32edafb96dae7924823f120f2e0835888faba9096eceef8b8b83a42de0cc42e8
finite checks      28,122
finite failures    0
focused attacks    25
```

The predecessor reports are pinned but their experiments are not replayed.
Work 177 adds bounded evidence at the new interface.

## 10. What is frozen—and what is not

Frozen evidence:

- supplied Boolean route fibers lift pointwise over an indexed family;
- face restriction, base reindexing, and transported local relabelling obey
  the stated squares;
- local dual metrics are preserved by typed coordinate bijections;
- independent local rewrites produce symbolic Cartesian-product coherence;
- guarded tiling permits lazy finite observation; and
- factorial subdivision energy lifts blockwise.

Not frozen as ontology:

- not every indexed operation family has Boolean fibers;
- the disjoint route family is not the simultaneous-choice product;
- Cech completion is not internal dual geometry;
- route choice, scheduling, decomposition, and approximation are not one
  equivalence relation;
- the dimension-four certificate is not a claim about arbitrary cells;
- no complete compiler IR has been constructed; and
- indexed chain energy does not restore Hodge invariance.

The next work uses this typed separation when transferring route/cell ideas
to HDAG folds, EML DAGs, ETP and rank-skip structures, factor graphs, and
dependency posets.
