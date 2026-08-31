# Work 481 — actual Work2 incidence atlas

Status: complete. Date: 2026-08-31.

## Outcome

Independent reconstruction from the 900 vertex rows and 508 edge rows finds
considerably more structure than the aggregate profile predicted:

~~~text
the Work2 graph is a family-preserving height-one star forest.
~~~

Every non-sink vertex has exactly one outgoing edge.  No vertex is both an
edge source and an edge target.  Consequently every directed history has
length at most one, and each nontrivial component is a star whose unique
center is its target.  There are no parallel edges.

## Complete component atlas

Only eight component shapes occur:

| shape | count | description |
|---|---:|---|
| `isolated-g0` | 10 | isolated generation-0 witness |
| `isolated-g1` | 13 | isolated generation-1 witness |
| `isolated-g2-residual` | 157 | exact Work2 side-miss residue |
| `choice-1` | 10 | one generation-2 choice over a generation-1 center |
| `choice-2` | 45 | two compatible choices over one center |
| `choice-3` | 94 | three compatible choices over one center |
| `choice-erasure-vee` | 54 | one compatible and one disjoint choice over one center |
| `erasure-vee` | 9 | generation 1 and 2 erase directly to one generation-0 center |

The size profile is therefore

~~~text
size 1: 180, size 2: 10, size 3: 108, size 4: 94.
~~~

There are 212 nontrivial components and 180 isolates.  Degrees are
`0:180, 1:518, 2:108, 3:94`.  All 508 sources have outdegree one; target
indegrees are `1:10, 2:108, 3:94`.

## Stronger frontier result

The 157 residual Work2-49 side misses are **exactly** the isolated
generation-2 vertices.  This is stronger than merely saying the residual
rows and closed connectors partition a 593-row frontier:

~~~text
productive choice  = an edge into a finite star fiber;
side miss           = a singleton fiber at generation 2.
~~~

This supplies a canonical release partition for the next descent work.  It
does not call the residue erroneous or permanently dead; it freezes its
actual incidence status.

## Preserved structure

Every edge preserves its Work2 family, hence every component is family
homogeneous.  The 16 compatible connector schemas survive as decorations of
the 436 compatible edges.  Raw witness multiplicities sum by generation to

~~~text
generation 0: 49,455
generation 1: 60,378
generation 2: 72,771
total:       182,604
~~~

recovering the original pair-enumeration sizes while the 900 vertices retain
the deduplicated germ geometry.  The atlas therefore supports both universal
history and weighted transfer without choosing between them.

Two negative fixtures ensure the structural claims are not hard-coded: a
directed path of length two violates source/target separation, and a doubled
edge has multigraph cycle rank one.

~~~text
report  Coh_poly/work481-work2-incidence-atlas/v1
digest  abb06cae6a2ee880384116cceb5d7e8e0a3a6cb6fa6fa77fd5976fa6e031e683
~~~

> **Freeze evidence, not ontology.**
