# Work 848 — Higher syzygies certify ETP cell deletion

Status: complete. Date: 2026-09-02.

[apoly/etp_syzygy_redundancy.py](apoly/etp_syzygy_redundancy.py)
tests when a residual-section component can be removed without changing the
filling locus. Canonical evidence is in
[evidence/ETP-syzygy-redundancy-v1.json](evidence/ETP-syzygy-redundancy-v1.json).

## A higher identity can be an operational certificate

For the cellwise residual section

\[
r=(x,y,x+y),
\]

the higher syzygy `(1,1,-1) r = 0` has a unit coefficient at every pivot.
Consequently any one component is reconstructed from the other two, over
every tested coefficient ring. All 54 modular panels confirm that deleting
one cell leaves the simultaneous zero locus unchanged.

This gives ETP a useful second-order operation: a proof-fibre cell may be
pruned when a realized higher relation reconstructs it.

## Closure alone is insufficient

For

\[
r=(2x,2y,x+y),
\qquad (1,1,-2)r=0,
\]

deleting the third component additionally requires cancellation by two. It is
safe on all 49 bounded integer panels and modulo odd primes, but fails four
times across the tested even moduli. Thus the correct rule is

\[
\boxed{
\text{higher syzygy} + \text{cancellable pivot}
\Longrightarrow \text{certified residual deletion}.}
\]

The adapter retains Work 824's indexed residual section. It does not
reinterpret the native one-operation ETP magma as additive arithmetic.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m etp_syzygy_redundancy
```

All 14 checks pass. Archive SHA-256:
`2aad58c7a464f0ece0e0caa10861f24a07d3a5b65f63c5d96a0f1e597093498f`.
Report digest:
`0cf8fe97882f280b189cbb33feb367cc6df7a184fb07b279c00736b1b8f0c932`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
