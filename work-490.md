# Work 490 — canonical typed 2-complex format

Status: complete. Date: 2026-08-31.

## Outcome

A finite higher-incidence carrier now has a minimal versioned format.  Its
semantic core retains:

~~~text
vertices with typed roles and open decorations;
oriented edges with source, target, kind, and decorations;
2-cells with a base vertex and ordered signed attaching word;
sequential fold stages containing declared forest edges;
typed adapter slots for coefficient and transport interfaces;
provenance and a semantic archive digest.
~~~

Canonical JSON bytes are pinned separately from the semantic digest.
Attaching words remain ordered because a commutator and the empty word have
the same abelian cellular boundary but radically different holonomy
constraints.

## Nested-fold contract

Fold stages are validated sequentially with union-find.  Their combined
edges must form a forest, every declared fold edge appears in exactly one
stage, and no attaching word may use a fold edge.  These conditions isolate
the campaign's promised *whisker* case: the fold can remove presentation
trees without silently collapsing a graph cycle or changing a face word.

The format does not require every edge to be a fold edge.  Core loops and
other retained incidence remain untouched.

## Attaching-word contract

For every face, the validator starts at its declared base and traverses each
edge forward or backward according to orientation `+1` or `-1`.  Each step
must compose and the final vertex must equal the base.  This catches errors
that an abelian boundary matrix cannot see.

## Hostile validation

The synthetic killed-loop fixture round-trips byte-exactly.  Twelve attacks
are distinguished or rejected:

1. dangling endpoint;
2. duplicate edge identifier;
3. illegal orientation;
4. open attaching path;
5. wrong basepoint;
6. face word using a fold edge;
7. loop inserted into a fold stage;
8. edge repeated across stages;
9. incomplete fold partition;
10. missing adapter coefficient type;
11. unsealed semantic mutation;
12. byte-level serialization drift with unchanged decoded semantics.

Adapter slots require a coefficient type, transport law, and scope, but the
format deliberately does not enumerate or identify their ontologies.

No Work2 evidence is read and no Work2 2-cell is created.

~~~text
report  Coh_poly/work490-typed-two-complex-format/v1
digest  e7d661c76d818483408f28eecb7023ab68553a61351f79808ca11c0f6d82815c
~~~

> **Freeze evidence, not ontology.**
