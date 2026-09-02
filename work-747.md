# Work 747 — Packed polygon inside/outside charts

## Result

The geometric chart now compresses a genuinely large ambiguity family rather
than merely recognizing isolated motifs.  For a rooted labelled convex
`n`-gon, the interval recurrence

\[
I(i,j)=\sum_{i<k<j} I(i,k)I(k,j)
\]

packs every triangulation into interval items.  The root count is exactly
`Catalan(n-2)` for every tested `3 <= n <= 14`.

At `n=14`, the root represents 208,012 triangulations using 91 interval items
and 364 stored split alternatives.  The full derivations are not materialized.
An exact unranking operation can nevertheless extract any requested
triangulation; the first and last representatives are distinct and each has
the required eleven diagonals.

## Inside and outside

For a diagonal cutting off a subpolygon of gap `g`, the chart records

\[
\operatorname{Inside}=C_{g-1},\qquad
\operatorname{Outside}=C_{n-g-1}.
\]

Their product counts global triangulations containing that particular
diagonal.  Thus packing does not discard contextual multiplicity: the same
inside item can be useful in differently large outside worlds.

Independent brute unranking through the octagon produces 196 distinct
triangulations in total, with no collisions and exactly `n-3` diagonals each.
The table also checks the quadratic item formula `n(n-1)/2` and cubic split
formula `choose(n,3)`.

## Meaning

This is the first concrete sense in which the chart can outperform an
expanded derivation graph.  Catalan-many presentations become a polynomial
packed object while retaining extraction and outside-use counts.  It does not
yet compress arbitrary global relation complexes; the result is scoped to
rooted convex polygons and their interval separators.

## Reproducibility

```bash
PYTHONPATH="$PWD/apoly" python3 apoly/packed_polygon_chart.py
```

Frozen evidence: [packed-polygon-chart-v1.json](evidence/packed-polygon-chart-v1.json).
It records 24/24 checks and five caught mutations.  Archive SHA-256:
`5959bfc2f04b8489d4eab3d22ecb4374563cf3b9dcfd8b6ee339558f84de5d89`;
report digest:
`8065b58551e9580822ed4fe0672a106a61fbe8c18765e98b113721055d2d5d51`.

## Status

**Promoted for rooted polygon triangulations; general separator packing is
open.**
