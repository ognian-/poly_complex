# Work 749 — Pareto extraction and metric residuals

## Cost is not truth

Six realizations of one semantic map are assigned illustrative resource vectors
`(latency, memory, error)`.  Exact componentwise dominance leaves three Pareto
points.  Three cost algebras—latency-heavy, memory-heavy, and balanced—select
three different representatives.

The semantic key remains identical throughout.  Costs and approximation
certificates decorate representatives; they never decide equality.  This is
the extraction discipline needed for a chart that may later target different
hardware without rebuilding its relation space.

## The metric lost by a fold is a residual energy

For a surjective linear fold `F : Q^3 -> Q^2` with positive source Gram `G`,
the intrinsic quotient metric is

\[
Q=(F G^{-1}F^{\mathsf T})^{-1}.
\]

The `G`-orthogonal right inverse

\[
S_*=G^{-1}F^{\mathsf T}Q
\]

satisfies `F S_* = I` and `S_*^T G S_* = Q`.  Any other tested section has the
form `S=S_*+kr`, where `k` lies in `ker F`, and obeys

\[
S^{\mathsf T}GS-Q=(k^{\mathsf T}Gk)r^{\mathsf T}r.
\]

The excess is a nonzero positive-semidefinite rank-one metric on the collapsed
direction.  A fold therefore need not preserve the raw metric to preserve the
lost information: the quotient metric plus residual kernel energy does.

## Phantom information survives Schur elimination

A second exact panel enlarges a Hodge-like operator `H=I+d^T d` by two
contractible helper coordinates and coupling `B`:

\[
\widetilde H=
\begin{pmatrix}H+BB^{\mathsf T}&B\\B^{\mathsf T}&I\end{pmatrix}.
\]

Deleting the helper block leaves the wrong top operator.  Taking its Schur
complement returns `H` exactly, with the expected determinant factorization.
Thus a phantom-normalized chart can retain metric distortion as effective
boundary data instead of throwing it away during collapse.

These are finite rational controls, not a general Hodge theorem for every
chart realization or a performance claim for the illustrative cost vectors.

## Reproducibility

```bash
PYTHONPATH="$PWD/apoly" python3 apoly/chart_metric_cost.py
```

Frozen evidence: [chart-metric-cost-v1.json](evidence/chart-metric-cost-v1.json).
It records 25/25 checks and five caught mutations.  Archive SHA-256:
`572745f0a473d00d0da8068d1f624790b4d94539fe8301d91db50b2c57026e42`;
report digest:
`939ef576ac94b676ef794dd15346272ff4820807fe4c86b3ef8555670ef343da`.

## Status

**Exact finite metric identities promoted; global geometry and empirical cost
models remain open.**
