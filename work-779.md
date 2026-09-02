# Work 779 — Arbitrary separators and rank-skipping incidence

Status: complete. Date: 2026-09-02.

[apoly/arbitrary_separator_chart.py](apoly/arbitrary_separator_chart.py)
implements the first geometric parsing kernel of the new campaign. Frozen
evidence is in
[evidence/arbitrary-separator-chart-v1.json](evidence/arbitrary-separator-chart-v1.json).

## Arbitrary incidence can be charted locally

Five finite relational fixtures cover a one-port chain cut, a two-port star,
an opposite cut through a cycle, a rank-three-to-zero semantic skip, and a
noninterval cut through a four-input hyperedge. In every case, the inside is
projected to its exposed variables and separator, the outside is treated
likewise, and natural join followed by hiding reconstructs the direct global
relation exactly.

All 58 factor orders give the same result. An interface-only decoy is rejected
in every fixture, so packing by ports alone is demonstrably unsound. This is
the finite relational content of an arbitrary-separator CYK-style chart; it
does not assert tractability for unrestricted hypergraphs.

## Rank skip and chain repair remain different

For skip depths two through eight, an independent relative-coordinate model
constructs the paired cylinder

\[
dX=U_{r-1},\qquad dV_j=U_{j-1},\qquad dV_1=Y.
\]

Every model is square-zero and acyclic, with exactly `2d` relative
coordinates at depth `d`. The distinguished semantic path from `X` to `Y`
is retained separately; because an iterated chain differential is zero, it
cannot be that path. Seven one-branch controls show why the signed partner is
necessary.

This gives the meta-grammar a precise geometric substrate: arbitrary support
can be cut and recomposed, while a nonadjacent semantic attachment is never
mistaken for a boundary map.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import arbitrary_separator_chart as m; print(m.self_check())'
```

All 15 checks pass. Archive SHA-256:
`607629181835a822e24286fee109adc1bde18253225c276d48ae49f4b65869e1`.
Report digest:
`0758318d95813de16c75598096e76be646d113ec84ea877cbe6ebd94d702aba7`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
