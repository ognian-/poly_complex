# Work 409 — The Unary MF Trace Is Only a Socle Port

Status: complete. Date: 2026-08-30.

For the E6 Koszul factorization, two explicit odd cocycles are

```text
theta_x = wedge_x - x contraction_x,
theta_y = wedge_y - y^2 contraction_y.
```

Their tensor endomorphism cohomology is four-dimensional, with even basis
`1, theta_x theta_y`.  The relations

```text
theta_x^2=-x Id,     theta_y^2=-y^2 Id,
{delta,iota_x}=x Id, {delta,iota_y}=y Id
```

show why positive-degree scalars do not create more classes.

The object-level boundary--bulk formula gives

```text
tau(1)=0,
tau(theta_x theta_y)=-12*x*y^2,
Res(tau(theta_x theta_y))=-1.
```

Its image therefore has rank one and reaches exactly the Jacobian socle.  It
does not span the six-dimensional categorical Hochschild target.  This does
not refute the compact-generator or MF/HKR theorems: it proves that unary
endomorphism traces are the wrong carrier.  The next probe must retain
positive-length Hochschild words in the dg endomorphism algebra.

```text
report  Coh_poly/work409-e6-mf-boundary-bulk/v1
digest  696d7fa02c6b5e4a4c4174e3df2019f5a4c8edb508131de456d633b5cc28628b
```

> **Freeze evidence, not ontology.**
