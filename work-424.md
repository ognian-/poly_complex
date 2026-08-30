# Work 424 — Bar Moser Transport Is Strict

Status: complete. Date: 2026-08-30.

Let

```text
U=1-lambda^2*x/3,
W=-(y^2/3) partial_x+(lambda*x*y/6) partial_y.
```

The exact syzygy is

```text
W(f_lambda)=-U*partial_lambda(f_lambda).
```

Work 424 lets `W` act as a derivation on every slot of a normalized
Hochschild chain.  Across 38 nontrivial family chains, the literal equations
are

```text
[L_W,b_2]=0,
[L_W,B]=0,
[L_W,b_f]=b_(W(f)),
[partial_lambda,b_f]=b_(partial_lambda f).
```

Consequently

```text
partial_lambda+U^(-1)L_W
```

is a strict connection on the localized curved-Connes bar differential.
This holds on chains before folding, not just on six-dimensional homology.

The comparison with Gauss--Manin is a Cartan homotopy rather than a strict
identification.  On 180 polynomial differential forms,

```text
d iota_W+iota_W d=L_W,
df-wedge iota_W+iota_W df-wedge=W(f),
```

and therefore

```text
L_W/U
  = (partial_lambda f)/u
    + [df-wedge+u*d,iota_W]/(u*U).
```

The factorial HKR map intertwines the bar Lie action and the form Lie action
on every tested chain.  Thus strict Moser transport upstairs folds to
Gauss--Manin transport modulo the explicit Cartan filler.  Combined with
Work 423, the corrected folded periodic square is natural.

An important boundary remains: a connection transports completed cycles but
does not create one.  The current horizontal chain is still a first
perturbation jet, and the matrix-factorized diagonal has not yet selected it
as an MF Chern character.

```text
report  Coh_poly/work424-e6-bar-moser-connection/v1
digest  97f9e731828822fa0a0510ff8b1d8d06e0321eb29cb4ac107d5169e4ba3e5563
```

> **Freeze evidence, not ontology.**
