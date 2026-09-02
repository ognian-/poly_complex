# Work 752 — Guarded analytic charts, branches, jets, and integrals

## Exact finite jets

The analytic sector now has an executable chart semantics that never evaluates
floating-point transcendental functions.  Truncated Taylor series over `Q`
are centered at `x=0` for exponential and `y=1` for logarithm.  The standard
formal recurrences compute the EML jet

\[
E(x,y)=e^x-\log y
\]

through every order from one to ten.  At every order the checker verifies

\[
dE=e^x,dx-y^{-1}dy,
\quad e^{\log y}=y,
\quad \log(e^x)=x
\]

as local germs, and also constructs a cube-root jet whose cube is `y`.  This
makes finite jet lifting a functorial local operation rather than a collection
of numerical samples.

## Branches are chart data

Five logarithm lifts indexed by `k=-2,...,2` are retained.  The logarithm
constant changes by `2 pi i k`; an EML cell changes by the opposite multiple.
Overlap transitions satisfy a Čech cocycle, and one loop has monodromy one.

Thus `exp(log_k y)=y` is branch-independent, while `log(exp x)=x` is asserted
only on a chosen local lift; globally it differs by `2 pi i k`.  A zero-centered
logarithm is rejected before evaluation.  Branch and domain information belong
in the item key and outside action.

## Integration is a relative affine fiber

Termwise formal integration gives two primitives that differ by seven and have
the same derivative.  This explicitly realizes the fiber

\[
D^{-1}(f)=F+\ker D
\]

rather than pretending integration is a unary function.  On the oriented
interval the same panel verifies exactly:

* derivative after integration;
* the fundamental theorem/Stokes boundary sign; and
* integration by parts.

Reversing orientation negates the integral.  This connects the calculus layer
to object-per-dimension: functions live on endpoints, one-forms on the edge,
and the boundary supplies subtraction.

## Limits

The result concerns one-variable rational formal germs through order ten and a
symbolic branch lattice.  It is not global analytic continuation, convergence
of infinite series, a measure-theoretic integral, or raw EML reassociation.

## Reproducibility

```bash
PYTHONPATH="$PWD/apoly" python3 apoly/guarded_analytic_chart.py
```

Frozen evidence: [guarded-analytic-chart-v1.json](evidence/guarded-analytic-chart-v1.json).
It records 27/27 checks and five caught mutations.  Archive SHA-256:
`d32232f5826043038aa7fa808a0cc0d5bdd6ebaf2bd148983268cd269654c388`;
report digest:
`d64c7794a6ca132540f54bf5b0697641e9cf701009ff04d37e3e9d9d1381e1b1`.

## Status

**Formal-jet, branch, and finite calculus panels promoted; global analytic and
measure semantics remain open.**
