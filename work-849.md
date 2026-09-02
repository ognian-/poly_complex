# Work 849 — Metric zero modes are a qualified shadow of higher relations

Status: complete. Date: 2026-09-02.

[apoly/higher_residual_metric.py](apoly/higher_residual_metric.py) tests the
quadratic geometry of an attachment residual. Canonical evidence is in
[evidence/higher-residual-metric-v1.json](evidence/higher-residual-metric-v1.json).

## The residual supplies its own Hessian geometry

For a boundary matrix `A` and higher attachment vector `v`, the Euclidean
defect energy is

\[
E(v)=\|Av\|^2=v^TA^TAv.
\]

All 625 bounded panels verify

\[
\boxed{\operatorname{Hess}E=2A^TA.}
\]

With a positive-definite target metric, zero energy is exactly residual
closure. This gives lengths, angles, and infinitesimal stiffness a canonical
source once a metric has been chosen; the Hessian is not an unrelated
decoration.

## What survives folding

All 64 two-sided signed-orthogonal fold panels preserve Frobenius energy. An
invertible shear changes the tested energy from 6 to 11 while preserving the
zero locus. Hence

\[
\text{isometric fold}\Rightarrow\text{length preservation},
\qquad
\text{invertible fold}\Rightarrow\text{closure preservation only}.
\]

The curvature retained by Work 847 can therefore be metrized, but its
magnitude is functorial only with declared metric transport.

## Two necessary guards

The boundary `(1,sqrt(2))` has the real zero mode
`(-sqrt(2),1)` but no nonzero integral point in the tested lattice—and in
fact none at all by coefficient independence. An indefinite metric also
makes the nonzero residual `(1,1)` isotropic. Real Gram geometry therefore
does not by itself recover integral syzygies, and zero energy detects closure
only under positivity.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m higher_residual_metric
```

All 14 checks pass. Archive SHA-256:
`47e3138dba17777a614340e9cb4a78bfc4b6ffb5b167f2406af8f03a72deee56`.
Report digest:
`7f109e771b4583462640f510e90bb8dc18da3cf6f00b55a0a8731b9b227f2953`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
