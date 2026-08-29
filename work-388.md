# Work 388 — Transported Non-Diagonal Join Adapter

Status: complete. Date: 2026-08-29.

The first literal non-diagonal comparison map now exists at the formal chain
level.  If `G` is Work 387's fundamental Gauss–Manin gauge, then

```text
H = G^(-1),
F_lambda = F_join H
```

maps the fixed monomial frame of
`x^3+y^4+lambda*x^2 y^2` to the six character cycles in the
phase-decorated complete bipartite graph `K_(3,4)`.

The distinction between `G` and `H` matters: `G` expresses initial flat
vectors in the current frame, while `H` transports current raw coordinates
back to the diagonal basepoint.  Both inverse products are identity through
the declared `(lambda^7,u^2)` window.  Every nonzero transport coefficient
multiplies a literal Work-376 Fourier cycle, so all expanded edge terms have
zero boundary and the specialization at `lambda=0` is exactly the diagonal
join map.

The adapter carries more than rank.  Through `(lambda^6,u^2)`,

```text
K_lambda = H(u)^T K_join H(-u),
H M_lambda = M_join H.
```

The second identity is exact in the group ring
`Q[[lambda,u]][C3 x C4]`; it does not replace roots of unity by untracked
scalars.  The `x`-first and `y`-first contraction gauges give the same
connection, while the `C3 x C4` phase torsor remains essential.

This is a literal formal map into the join chain model, not yet a literal map
to analytic thimbles.  The join-to-Milnor and analytic `mu`-constant transport
legs remain classical theorem certificates; no vanishing paths are invented.

```text
report  Coh_poly/work388-nondiagonal-join-adapter/v1
digest  cf0153215502fe76ae2ba18fe387a6a1e6993ac5cf8294224ae13970f6a67b30
source  9db6c508f2d384e531132729d6e37e792966db4d3f58ea2118b6121b595e83f7
```

> **Freeze evidence, not ontology.**
