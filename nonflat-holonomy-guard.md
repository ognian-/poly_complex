# Nonflat holonomy guard

Status: exact hostile control at Work 2380. Date: 2026-09-09.

Replace the flat transition word `(J,J,J,J)` by `(J,J,J,I)`.  On the tensor
sign line the total holonomy is now `H=-1`.  Under a basepoint gauge change,
the raw affine period transforms as

```text
K' = K + (1-H)t_0 = K+2t_0.
```

Hence `K` itself is not gauge invariant.  Only its class in
`coker(1-H)=Z/2` survives.  The flat classification of Work 2377 therefore
cannot be reused under nontrivial holonomy without changing the target type.

Evidence: [certificate](evidence/Nonflat-holonomy-guard-v1.json).
