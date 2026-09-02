# Work 812 — Exact-ranked reflection is an optional witness fibre

Status: complete. Date: 2026-09-02.

[apoly/ranked_reflective_chart.py](apoly/ranked_reflective_chart.py) integrates
the campaign’s new observers without replacing the Theory 53 chart.
Canonical evidence is in
[evidence/ranked-reflective-chart-v1.json](evidence/ranked-reflective-chart-v1.json).

## Base and fibre

The eight-field Theory 53 key remains the base. A fifteen-field optional
witness fibre now carries:

- real-rank frame, exactness, gap packet, and attachment provenance;
- tangent class modulo gauge and finite-integration obstruction;
- phase gauge class, representation, and based local-system witness;
- twisted homology, Fourier frame, and Hodge/metric frame;
- separate coefficient-descent and operator-fold residuals; and
- polynomial-factor presentation.

An empty fibre forgets losslessly to the old chart. A populated fibre forgets
only through a receipt listing every dropped field and hashing its witness.
Supplying the retained fibre reconstructs it; a one-coordinate mutation does
not. This is a finite operational fibration, not a claim that a global stack
has been constructed.

## Packing now protects the discoveries

Sixteen items differing in one optional coordinate remain sixteen packed
keys, even though interface-only projection collapses them to one. Thirty-two
duplicate derivations pack to sixteen items while preserving multiplicity.
The packer also rejects equal keys with unequal semantic digests.

Three new collisions explain why the extra coordinates matter:

1. canonical coefficient descent and symmetry-induced operator descent have
   the same exact fold residual but different coefficient residuals;
2. two cyclotomic root strata have the same `H2` and metric Hessian but
   different factor presentations;
3. windings one and three have the same square-root phase shadow but different
   based witnesses.

No coordinate is declared globally mandatory. It must remain in the packing
key exactly when the corresponding observer is requested or its loss matters.

## Typed production extension

Thirteen productions expose rank, gap, attachment, deformation, phase,
twisted homology, Fourier/Hodge, the two descent gates, and cyclotomic
presentation. Eight malformed dependency panels are rejected: among them
homology after failed square-zero, Hodge data without phase/metric context,
and factorization without attachment provenance.

The result is a safe substrate for reflective ablation: the search can test
whether these lenses help while the old semantics and every observed loss
remain recoverable.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import ranked_reflective_chart as m; print(m.self_check())'
```

Archive SHA-256:
`cbce8711e69a2f86a0ee176fa87748c24ad5406a569c38ce16af38263424c750`.
Report digest:
`6df4ca666a6fc8e917ed94df1bb96bac52ac2e45a3723acfd9ef203b02da1f26`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
