# Work 764 — D-topological shadow and homological comparison

Status: complete. Date: 2026-09-02.

[apoly/d_topology_homology.py](apoly/d_topology_homology.py) derives finite
`D`-topologies from plot schemas and computes the homology of their
specialization-order nerves.  Evidence is frozen in
[evidence/d-topology-homology-v1.json](evidence/d-topology-homology-v1.json).

## Derived topological shadow

A subset is declared `D`-open only when its inverse image is upper-open in
every plot domain.  The resulting topology, specialization order, order nerve,
and boundary ranks over `F₂` are all computed rather than supplied.

Nine panels recover the expected distinctions:

- an interval and an open path are contractible;
- triangle, square, and pentagon links each have `H₁=1`;
- a figure-eight has `H₁=2`;
- two intervals have `H₀=2`; and
- filling a triangle or pentagon kills its boundary class.

Combining homology with connected 2-regular incidence accepts exactly the
triangle, square, and pentagon ambiguity links.  It rejects the open path and
figure-eight near-misses used by Theory 51.

## Sieve boundary

Homology alone does not distinguish a square from a pentagon, and the
topological shadow forgets jets, metrics, and connections.  It is therefore a
useful prioritization layer, not a semantic coherence certificate.  The
smooth/topological adapter now has a concrete split: smooth sheaf data lives
over plots; cycle structure lives in the derived `D`-shadow.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import d_topology_homology as m; print(m.self_check())'
```

All 16 checks pass.  Archive SHA-256:
`b0a742c3da94c56c7815895b272a3be7d153669c22b0f347fa13a6cb426719ab`.
Report digest:
`f26db2a1a1c349d246eee7b1035263c390c5c4a66f3134ca9752fa4e4b8be689`.

> **Freeze evidence, not ontology.**
