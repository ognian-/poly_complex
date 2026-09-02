# Work 798 — An exact ranked relation-core fixture

Status: complete. Date: 2026-09-02.

[apoly/exact_ranked_relation_core.py](apoly/exact_ranked_relation_core.py)
constructs a fresh finite cellular patch around the active Theory 53 feedback
core. Canonical evidence is in
[evidence/exact-ranked-relation-core-v1.json](evidence/exact-ranked-relation-core-v1.json).

## A relation patch with something left to discover

The fixture has eight observer vertices, twelve typed adapter edges, and four
known coherence faces. Its total boundary is exactly square-zero. The
ordinary Betti vector is

\[
(\beta_0,\beta_1,\beta_2)=(1,1,0).
\]

Thus the patch is connected, all known faces are independent, and one
relation cycle remains available for later attachment and holonomy tests.
The construction is deliberately neither an acyclic demonstration nor a
claim that this finite patch is the whole global relation complex.

## Rank is an optional coordinate

All twenty-four cells receive distinct rational ranks and every incidence
strictly lowers rank. These ranks are not dimensions: cells retain ordinary
dimensions zero, one, and two, while rank only orders and metrizes the
attachment filtration. Forgetting rank leaves the boundary and its homology
unchanged.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import exact_ranked_relation_core as m; print(m.self_check())'
```

Archive SHA-256:
`a2a9148fb94fb0b2ebd8c502b7a122d6f51fa659b89c9a98854b428d2ede2c5a`.
Report digest:
`b430112a34881bb75a96fd79fc39ef2198fa69b94ceb9e53e2c0c5290fa74b09`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
