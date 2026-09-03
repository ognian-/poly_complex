# Work 904 — The source mass decreases on a genuine pure-differential sector

Status: complete. Date: 2026-09-03.

The calculation is implemented in
[apoly/pure_differential_mass_flow.py](apoly/pure_differential_mass_flow.py),
with canonical evidence in
[evidence/pure-differential-mass-flow-v1.json](evidence/pure-differential-mass-flow-v1.json).

## Closed solution of the source flow

Consider a one-vertex, finite two-term complex with simultaneously diagonal
differential and metric.  Let `z=r exp(i phi)`, with `r>0` and `0<phi<pi`,
and let `beta_j=|d_j|_h^2`.  The source curvature expression gives

\[
 \Omega_{0,j}=z e^{-\beta_j},\qquad
 \Omega_{1,j}=-z e^{-\beta_j}.
\]

Using the continuous degree branches `phi` and `phi-pi`, the metric flow is

\[
(\log h_0)'=-\phi,\qquad (\log h_1)'=\pi-\phi,
\]

so

\[
\beta_j(t)=\beta_j(0)e^{\pi t}.
\]

This is the paper's source mass, not Work 861's derived phase energy:

\[
\boxed{
m(t)=2r\sum_j e^{-\beta_j(t)},\qquad
m'(t)=-2\pi r\sum_j\beta_j(t)e^{-\beta_j(t)}\le0.}
\]

It is strictly decreasing exactly where the differential is nonzero, and
stationary on zero differential coordinates.  The calculation covers 1,320
rank-one panels and 120 diagonal direct-sum panels.

## Branch orientation and fold receipt

Choosing `arg(-z)=phi+pi` reverses the sign and makes the same expression
increase; assigning the same branch to both degrees makes it stationary.
The branch guard is therefore mathematical content, not bookkeeping.

On each coordinate,

\[
\boxed{\beta=-\log(m_{\rm coordinate}/2r).}
\]

Thus mass loss is the exponential shadow of the metric size of a
contractible differential pair before its asymptotic fold.  This gives the
fold and metric lines a direct source-level bridge.

The general noncommutative flow, branch crossings, and Question 5.18 remain
open.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m pure_differential_mass_flow
```

No historical Work was replayed.

> **Freeze evidence, not ontology.**
