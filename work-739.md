# Work 739 — Geometric relation-chart charter

Status: complete. Date: 2026-09-02.

The campaign contract is frozen in
[geometric-relation-chart.md](geometric-relation-chart.md).  Its executable
charter is [apoly/geometric_chart_charter.py](apoly/geometric_chart_charter.py)
and its evidence is
[evidence/geometric-chart-charter-v1.json](evidence/geometric-chart-charter-v1.json).

## Frozen object

A chart item is keyed by a typed ordered boundary, a five-coordinate grade
vector, guards, orientation, presentation version, semantic theory, proof
status, residual, realization level, and cost.  Equal numerical values or
equal interfaces do not merge entries.

The initial incidence language has 13 production kinds and a nine-level
realization ladder from formal incidence through metric geometry.  Arbitrary
incidence is admitted as input, while computational claims are restricted to
bounded exposed-interface width.

## Rank-skip contract

A nonzero semantic skip remains a separate readout.  Its additive incidence
normalization must provide a private paired cylinder with explicit

\[
i,\quad q,\quad h,\qquad
qi=\operatorname{id},\qquad
iq-\operatorname{id}=\partial h+h\partial,
\]

and an acyclic relative phantom attachment.  Shared helpers are admitted only
after the cross-repair equation

\[
\delta_i\delta_j+\delta_j\delta_i=0
\]

is checked.  Neither construction is called a native geometric cell without
separate realization evidence.

## Discovery boundary

Four falsifiable targets are fixed before search:

1. the relative/Koszul double complex;
2. a nonlinear Plücker relation object;
3. a relation-aware positive boundary map; and
4. a typed context-action interface.

The candidate-blind protocol and twelve strong controls are frozen.  The
temporary phantom-pair reference was consulted and hashed, but all
load-bearing definitions are now inside the repository; it is not a future
dependency.  No historical Work executable was replayed.

## Reproduction

    PYTHONPATH="$PWD/apoly" python3 -c \
      'import geometric_chart_charter as m; print(m.self_check())'

Frozen report digest:

    c44b976bcfeb3f68bf0957d7b2a09ac4a976afcdc26da9da5696c2450d80113f

> **Freeze evidence, not ontology.**
