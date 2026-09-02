# Work 799 — The boundary-square becomes a gap-localized sieve

Status: complete. Date: 2026-09-02.

[apoly/rank_gap_convolution_sieve.py](apoly/rank_gap_convolution_sieve.py)
decomposes the exact relation-core boundary by real-rank gap. Canonical
evidence is in
[evidence/rank-gap-convolution-sieve-v1.json](evidence/rank-gap-convolution-sieve-v1.json).

## Exactness separates into cancellation packets

Writing

\[
B=\sum_\delta B_\delta
\]

turns the global chain equation into

\[
\Omega_\sigma
=\sum_{\delta+\eta=\sigma}B_\delta B_\eta=0
\]

for every total gap. Every packet vanishes in the exact fixture. Deleting one
incidence from a known coherence face produces a sparse set of nonzero
packets whose entries are exactly the entries of the mutated `B^2`. The
reflection layer can therefore say where cancellation failed, not merely
that it failed.

## A useful positive and negative law

A character weight depending multiplicatively on rank gap preserves exact
cancellation because every competing two-step path has the same total gap.
The fresh fixture verifies this with `w(delta)=2^(20 delta)`. The tempting
noncharacter weight `w(delta)=1+delta` breaks square-zero.

Rank translation leaves the decomposition unchanged. Positive scaling
relabels the packets and preserves their vanishing. These facts make the
rank gauge explicit without mistaking the gap spectrum for topology.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import rank_gap_convolution_sieve as m; print(m.self_check())'
```

Archive SHA-256:
`b0983e6a70bf34f4bb9b2c611373771040a2336d0265bfc2a51e120fa1dd76f9`.
Report digest:
`521e5eea0408b717ca2fdc2e5b846641c9cc32b11be0dfe14363ab1d96d0d638`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
