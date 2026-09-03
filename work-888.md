# Work 888 — A truncation tower adds one unresolved witness bit per stage

Status: complete. Date: 2026-09-03.

The executable finite tower is
[apoly/truncation_witness_tower.py](apoly/truncation_witness_tower.py),
with evidence in
[evidence/truncation-witness-tower-v1.json](evidence/truncation-witness-tower-v1.json).

## Strict finite transport

Let `R_N=F2[t]/(t^N)`.  The 45 tested truncations satisfy

\[
\pi_K^N\pi_N^M=\pi_K^M
\]

strictly and preserve addition and multiplication.  Every fibre of
`R_M->R_N` has exactly `2^(M-N)` elements.  In particular, each adjacent
map has a two-point fibre: one new coefficient bit is the relative witness
between stages.

## Finite-stage obstruction

A complete compatible prefix sequence through level `M` determines its
element of `R_M`; the proper sequence stopping at `M-1` does not.  Terms of
valuation at least `N` disappear at level `N`, so no fixed finite observer
is faithful on all higher stages.

This strengthens the nested-fold interpretation: the tower is not merely a
list of approximations, but a strict chain of uniform witness extensions
whose relative fibres are the associated-graded coefficient layers.
It remains a finite model.  No infinite completion, adjunction, or Barr--Beck
hypothesis is inferred.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m truncation_witness_tower
```

All 17 checks pass across 59,384 composition and 123,792 ring panels.
Archive SHA-256:
`fb193eb8b8fbfab354b15fa6095774bf9ecf3f15c82bd17944181297e93f0505`.
Report digest:
`6d5467c6db9d04c2d277bab67ac41533c184a321073bd0f1ccd8b3d0899b58c3`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
