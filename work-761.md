# Work 761 — Harmonic-Catalan chart benchmark

Status: complete. Date: 2026-09-02.

[apoly/harmonic_catalan_chart.py](apoly/harmonic_catalan_chart.py) turns the
paper's convolution into a packed weighted chart benchmark.  Evidence is
frozen in
[evidence/harmonic-catalan-chart-v1.json](evidence/harmonic-catalan-chart-v1.json).

## Discrete translation law

Writing

\[
A_x(n)=\binom{2n+x}{n},
\]

the central convolution has the compact form

\[
\boxed{A_x*C=A_{x+1}.}
\]

Consequently, repeated Catalan convolution acts as integer translation of the
continuous parameter:

\[
A_x*C^{*m}=A_{x+m}.
\]

Thirty exact panels verify this through five shifts and coefficient degree 16.
The equality holds simultaneously for value, first derivative, and second
derivative.  Thus discrete Catalan composition commutes with the smooth
parameter connection through the tested two-jet order.

This is a genuine strengthening of the chart interpretation: the Catalan
sequence is not merely counting vertices.  It acts on an analytic family of
weighted boundary states.  Altering the Catalan weights or replacing
convolution by pointwise multiplication destroys the shift law.

## Inside/outside statistics

Sixty positive panels through `n=20` recover the score-expectation and
local-Hessian-plus-covariance laws over the root alternatives.  Only 21 root
alternatives are needed at the largest size.  The resulting observer weights
associahedral parses, but still does not determine their flip incidence or
metric realization.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import harmonic_catalan_chart as m; print(m.self_check())'
```

All 14 checks pass.  Archive SHA-256:
`de73115b11122262f0ffe408e788dde85e20c43171c6f6277a5bb03713082ab2`.
Report digest:
`8feede962b8f99678de8543162885be5ad56b6e18621e4641dd7f3352c29e20e`.

> **Freeze evidence, not ontology.**
