# Work 863 — Nonlinear quiver Hessians unify the Laplacian sector

Status: complete. Date: 2026-09-02.

The executable metric study is
[apoly/nonlinear_quiver_hessian.py](apoly/nonlinear_quiver_hessian.py),
with canonical evidence in
[evidence/nonlinear-quiver-hessian-v1.json](evidence/nonlinear-quiver-hessian-v1.json).

## Exact nonlinear lift

For an oriented incidence matrix `B`, edge offsets `c`, and rank-one
potential

\[
S(x)=\sum_a f_a((Bx+c)_a)-\theta^Tx,
\]

direct differentiation gives

\[
\boxed{
\nabla S=B^Tf'(Bx+c)-\theta,
\qquad
\operatorname{Hess}S=B^T\operatorname{diag}(f''_a)B.}
\]

With positive edge weights, the quadratic form is a sum of weighted squared
edge differences.  All 63 nonempty directed graphs on three labelled
vertices have kernel dimension equal to their number of weakly connected
components and nonnegative energy on every bounded probe.

## Two prior metrics become charts of one law

For an oriented triangle with constant weight `2`,

\[
\operatorname{Hess}S=2L_{K_3},
\]

exactly the Work 855 EML deck Hessian.  Work 861's aligned mass-measure
Hessian is another weighted complete-graph instance.  Thus deck incidence,
phase spread, and nonlinear quiver balancing meet through the same
incidence-Hessian construction without identifying their semantic inputs.

## Necessary separations

A nonlinear triangle with edge field `(1,1,1)` has zero vertex gradient
because the equal tensions circulate, but its edge residual is nonzero.
Criticality is therefore not edge flatness.  Reversing all orientations
leaves the Hessian unchanged, disconnected graphs add zero modes, and a
negative edge weight makes the form indefinite.

Finally, a positive real Hessian is not by itself a Kähler metric: no complex
structure, closed `(1,1)` form, or categorical metric semantics has yet been
supplied.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m nonlinear_quiver_hessian
```

All 13 checks pass. Archive SHA-256:
`05a85eafa76674d2b2a5211701c6704852c148350f710b709abe7715963eb022`.
Report digest:
`43682edccb79cbcbdbf1938bd4aa2712739e22eda6a116d12e062ddfc0b13edd`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
