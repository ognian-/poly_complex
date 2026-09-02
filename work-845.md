# Work 845 — Object-per-dimension becomes a relative residual grammar

Status: complete. Date: 2026-09-02.

[apoly/relative_dimension_residual_tower.py](apoly/relative_dimension_residual_tower.py)
extends the carrier through a fourth attachment and shifts it between ambient
dimensions. Canonical evidence is in
[evidence/relative-dimension-residual-tower-v1.json](evidence/relative-dimension-residual-tower-v1.json).

## Relative rank, not a rigid absolute dimension

The tested interface assigns successive relative roles to boundary values,
generators, relations, identities among relations, and identities among those
identities. Three embeddings beginning in ambient dimensions 0, 2, and 5 have
the same relative attachment signature.

This turns the strongest form of object-per-dimension into a portable rule:

\[
\boxed{
\text{an object at relative rank }k
\text{ attaches to rank }k-1
\text{ and owns }\Omega_k=d_{k-1}d_k.}
\]

It does not force one mathematical species into one absolute geometric
dimension.

## A third residual is genuinely independent

The fixture has `Omega1 = Omega2 = 0`. Of nine bounded fourth attachments,
only three make `Omega3 = d3 d4` vanish. A curved fourth attachment therefore
fails while every lower level is exact, and it satisfies the next Bianchi
compatibility

\[
d_2\Omega_3=\Omega_2d_4.
\]

An attached zero map and an absent higher cell retain distinct species. The
relative grammar consequently preserves the recurring separation between
closure and realization at every tested rank.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m relative_dimension_residual_tower
```

All 14 checks pass. Archive SHA-256:
`78ab8126bbf808325c7283e755469877efddf5f0aac25ef47952274ce3307118`.
Report digest:
`b0e96b9cc57f19ab3e84bc4afc7938af6b3c62d63a944939bfb61dfa2175ac87`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
