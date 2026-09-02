# Work 837 — Curved second-order residual charter

Status: complete. Date: 2026-09-02.

The campaign contract is [second-order-residual-campaign.md](second-order-residual-campaign.md).
Its executable boundary is
[apoly/second_order_residual_charter.py](apoly/second_order_residual_charter.py),
with canonical evidence in
[evidence/second-order-residual-charter-v1.json](evidence/second-order-residual-charter-v1.json).

## Reopening rather than rediscovery

The initial repository retrospect changed the campaign's center.  Theories
36--38 already contain Peiffer transport, surviving identity-module classes,
Laurent polynomial fillers, presentation matrices, actual 4-cells, and
finite resolution fragments.  These are frozen inputs, not new targets.

The actual frontier is their intersection with Theory 55.  For a graded
tower define `Omega_k=d_(k-1)d_k`.  Theory 55 identifies `Omega_1` with the
relator residual section.  The campaign asks whether higher `Omega_k` carry
typed failures of identities among relations before exactness, and how they
transport through presentation moves, folds, proof complexes, factorization,
ETP, metrics, EML branches, and reflection.

Fifteen targets and twenty-six adversarial controls distinguish crossed
identities from chain cycles, integral syzygies from specialized kernels,
coefficient relations from attached cells, exact zeros from metric
near-misses, and proof cells from matching outputs.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m second_order_residual_charter
```

All 12 checks pass. Archive SHA-256:
`a5d852b2bd1b21f322e01617bde6cc1f02a4cc8b9a76f871b0303c5ef6da3eae`.
Report digest:
`00075d7ec7f7603bc627a2daed6cc76fd489437af61826c6c5ec6ad9c6c32254`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
