# Work 841 — Higher Fox transfer resolves the secondary residual

Status: complete. Date: 2026-09-02.

[apoly/higher_fox_identity_transfer.py](apoly/higher_fox_identity_transfer.py)
linearizes identity-boundary residuals. Canonical evidence is in
[evidence/higher-Fox-identity-transfer-v1.json](evidence/higher-Fox-identity-transfer-v1.json).

## The off-shell coefficient is the identity residual itself

For two based boundary words `u,v`, put `q=uv^-1`.  Fox's inverse and product
rules give

\[
\boxed{D(q)=D(u)-qD(v).}
\]

All 882 bounded Fox columns satisfy this exact group-ring law.  The naïve
difference `D(u)-D(v)` fails in 480 columns and is recovered precisely on
the secondary exact locus `q=1`.  Thus the higher column is not merely a
kernel vector: away from closure it carries the full quotient as its
transport coefficient.

The representation residual has the parallel factorization

\[
uv^{-1}-I=(u-v)v^{-1},
\]

verified on all 216 `S3` transport panels, together with conjugation
covariance.  This links the nonabelian residual of Work 840 to Fox
linearization without claiming a universal second derivative.

The result sharpens object-per-dimension: a relation among relator
boundaries has both a nonlinear residual and a first-Fox tangent, and they
agree only through the displayed typed adapter.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m higher_fox_identity_transfer
```

All 13 checks pass. Archive SHA-256:
`57f5265f2ffc3cbadd5db8f7b89bb574652f776db7d90122e3196139e39dbae4`.
Report digest:
`a3d25b5dcd47e0d505801772ee94d2b4a345f7a710d65cad50d33be885953089`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
