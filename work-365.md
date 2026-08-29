# Work 365 — EML Jets and Jacobian/Trace Proof Cells

Status: complete. Date: 2026-08-29.

Twelve supplied characteristic-zero EML charts now lift to exact rational
jets of orders six through eight. Coefficientwise,

```text
E(x,y)=exp(x)-log(y),
dE=exp(x) dx-dy/y,
```

and every relational residual and chain-rule residual vanishes. This gives
EML a concrete automatic-differentiation role without extending exp/log
semantics to characteristic `p`; six wild controls remain algebraic relations
with inertia data.

Seventy exact external proof cells now cover:

```text
8   trace-dual/discriminant pairings,
8   residue/Hessian/Milnor identities,
36  cotangent short exact tower sequences,
10  signed Jacobian occurrence folds,
8   declared Jacobian/wedge chain isomorphisms.
```

Every cell has children, carrier declarations, literal boundaries, and
occurrence addresses. The frozen ETP constructor count remains zero before
and after, and the declared vanishing cells retain their missing geometric
naturality rather than hiding it in proof syntax.

```text
report  Coh_poly/work365-jacobian-eml-etp-jets/v1
digest  7bb767dceaf68cb553125a0c90a3d89a178715a2d423f4ee96f41370888d9100
source  422391d2798bacc357e6e067780bb849651271a0b00b25f732d1aeca8973f417
```

> **Freeze evidence, not ontology.**
