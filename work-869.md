# Work 869 — The comonadic metric tower is a nested relative fold

Status: complete. Date: 2026-09-02.

The executable truncation study is
[apoly/truncated_comonadic_metric_tower.py](apoly/truncated_comonadic_metric_tower.py),
with canonical evidence in
[evidence/truncated-comonadic-metric-tower-v1.json](evidence/truncated-comonadic-metric-tower-v1.json).

## Symbolic approximation without expansion

In the `t`-adic model, the canonical approximants of `P=R` are

\[
\boxed{J_n=\operatorname{cofib}(t^{n+1}:R\to R)=R/(t^{n+1}).}
\]

The first seven stages have dimensions `1,...,7`; every adjacent transition
has a one-dimensional kernel, and staged truncation agrees with direct
truncation.  Their `Fitt_0` ideals `(t^{n+1})` have the same reduced support
but strictly increasing thickness.  Localization at `t` kills every stage.

This is a parameterized nested fold: the quotient base forgets an entire
virtual family, while the witness tower and factor valuation retain exactly
how much was lost.  A finite stage cannot reconstruct the completion—`0`
and `t^{n+1}` already collide modulo `J_n`.

## Representative descent

For the Work 868 witnesses `W_q=R plus k^q`, the chain

\[
W_4\rightsquigarrow W_3\rightsquigarrow\cdots\rightsquigarrow W_0
\]

keeps the localized object and central charge fixed, lowers mass by two at
each step, lowers phase energy strictly, and terminates at the one-phase
witness.  This is a finite realization of representative optimization, not
a proof of the paper's general minimizing-flow desideratum.

The transition composites `J_(n+2)->J_n` are nonzero.  Hence the approximation
tower must not be mislabeled a Theory 56 chain complex; its relation is by
nested quotient/fold structure, not square-zero adjacency.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m truncated_comonadic_metric_tower
```

All 13 checks pass. Archive SHA-256:
`38b202a97228e7791186fe8a9de3ebf08a439673856220020c03b70ba1712314`.
Report digest:
`23b6f58326d89e427c891242365ffd1de0a67970ddf35c4aa7df3ed2b02a7783`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
