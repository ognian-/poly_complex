# Work 883 — EML higher jets carry a graded gauge law

Status: complete. Date: 2026-09-03.

The executable formal-series laboratory is
[apoly/eml_higher_jet_transport.py](apoly/eml_higher_jet_transport.py),
with evidence in
[evidence/EML-higher-jet-transport-v1.json](evidence/EML-higher-jet-transport-v1.json).

## Exact third-jet cell

At `x(0)=0`, `y(0)=1`, the EML gate has derivatives

\[
\begin{aligned}
z_0&=1,\\
z_1&=x_1-y_1,\\
z_2&=x_2+x_1^2-y_2+y_1^2,\\
z_3&=x_3+3x_1x_2+x_1^3-y_3+3y_1y_2-2y_1^3.
\end{aligned}
\]

All 15,625 integral input-jet panels agree exactly with truncated formal
`exp` and `log` series over the rationals.

## New transport law

For a hidden coordinate change `u -> s u`, third-order composition remains
unchanged only with the graded action

\[
u_k\longmapsto s u_k,
\qquad f_k\longmapsto s^{-k}f_k.
\]

The uniform first-order contragredient rule fails at higher order.  This is
a useful correction to the first-jet gauge picture: the jet fibre is graded,
and each derivative order has its own weight.

`x` and `x+x^2` separate first from second jets; zero and `x^3` separate
second from third.  No finite jet is identified with a full germ, and branch
choice is not reconstructed by the formal coefficients.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m eml_higher_jet_transport
```

All 17 checks pass across 15,625 EML panels and 4,374 graded-gauge panels.
Archive SHA-256:
`b0545fe696428cdf5df6c5e2168cb0868c7526b3f17e323a1d0a4b7c8ad6c7d0`.
Report digest:
`9b23a1861feac72ee8c56cd101e6a7f97645b2c34186540c22ca851ea8f0cf2d`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
