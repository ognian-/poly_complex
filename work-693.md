# Work 693 — One associahedral complex, several exact metrics

Status: complete. Date: 2026-09-01.

This Work independently reconstructs the associahedra of quadrilaterals
through heptagons and places three exact convex Euclidean realizations on the
same labelled triangulation complex:

1. secondary/GKZ coordinates from a rational convex parabola polygon;
2. Loday coordinates from binary-tree subtree products; and
3. kinematic coordinates from the exact ABHY affine equations with all
   constants equal to one.

The executable atlas is
[`apoly/associahedral_metric_atlas.py`](apoly/associahedral_metric_atlas.py),
with archive
[`evidence/associahedral-metric-atlas-v1.json`](evidence/associahedral-metric-atlas-v1.json).
Sage verifies every convex hull and its one-skeleton exactly.

## Independent combinatorics

The module starts only from noncrossing diagonals and imports no historical
vertex ordering.  It obtains:

| polygon | dimension | triangulations | flips | facets | flip diameter |
|---:|---:|---:|---:|---:|---:|
| 4 | 1 | 2 | 1 | 2 | 1 |
| 5 | 2 | 5 | 5 | 5 | 2 |
| 6 | 3 | 14 | 21 | 9 | 4 |
| 7 | 4 | 42 | 84 | 14 | 5 |

For every size and realization, exact convex-hull enumeration recovers the
same dimension, vertex count, flip edges, and facets.  The (f)-vectors are

```text
n=4: (1,2,1)
n=5: (1,5,5,1)
n=6: (1,14,21,9,1)
n=7: (1,42,84,56,14,1).
```

The atlas therefore contains 63 labelled vertices, 111 flips, and 12 exact
convex realizations.

## Metric separation

Each realization inherits the standard ambient Euclidean metric.  Its
normalized squared flip-edge profile is frozen before comparison.  At
(n=5,6,7), the GKZ, Loday, and kinematic profiles are pairwise distinct.
Hence they are not related by a combinatorial isometry followed by one global
scale.  This is a metric distinction on one common face complex, not a change
of associahedral combinatorics.

The symmetry comparison is even sharper:

| metric | (n=5,6,7) strict dihedral stabilizer size |
|---|---:|
| unit flip-graph distance | (2n) |
| GKZ Euclidean distance | 2 |
| Loday Euclidean distance | 2 |
| kinematic Euclidean distance | 2 |

Thus the full abstract dihedral symmetry survives the graph metric but is
broken by each selected coordinate realization to a reflection-sized
subgroup.  Orbital compression must state which metric and action it uses.

## Three coordinate meanings

The secondary coordinate of vertex (i) is the sum of normalized areas of
triangles containing (i).  The Loday coordinate at an internal binary-tree
gap is

\[
x_i=(\text{left subtree leaves})(\text{right subtree leaves}).
\]

The kinematic vertices solve

\[
X_{i,j}+X_{i+1,j+1}-X_{i,j+1}-X_{i+1,j}=1
\]

together with (X_d=0) for the diagonals of the corresponding
triangulation; every remaining (X_d) is nonnegative in the bounded panel.

These constructions agree on vertex and face labels but not on distances.
The flip metric, tangent Euclidean metrics, and later canonical form therefore
remain separately typed observers.

## Consequence

The associahedron is now a controlled family where:

- combinatorial coherence is fixed;
- metric realization varies substantially;
- symmetry may be lost by realization; and
- the distortion between realization adapters can be computed without
  disputing the underlying topology.

This makes facet-product and chosen-ear maps meaningful metric experiments
rather than comparisons between unrelated coordinate lists.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" sage -c \
  'import associahedral_metric_atlas as m; m.self_check()'
```

Frozen report digest:

```text
06b0876f7828ceb58a05ae59ec325ef0136b85080003ea5c62ea6f5e8bff518e
```
