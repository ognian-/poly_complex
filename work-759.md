# Work 759 — Exact harmonic-Catalan parameter adapter

Status: complete. Date: 2026-09-02.

[apoly/harmonic_catalan_adapter.py](apoly/harmonic_catalan_adapter.py)
independently reconstructs the selected identities from arXiv:2608.29354v1
using exact rational arithmetic.  Its frozen evidence is
[evidence/harmonic-catalan-adapter-v1.json](evidence/harmonic-catalan-adapter-v1.json).

## Exact reconstruction

The adapter verifies the parameterized convolution

\[
\sum_{k=0}^{n}\binom{2k+x}{k}C_{n-k}
=\binom{2n+x+1}{n}
\]

as an equality of value, first derivative, and second derivative at 130
bounded rational samples through `n=12`.  It also verifies 81 instances of the
paper's half-integer binomial/Catalan bridge and 60 rational forms of its first
harmonic derivative identity.

The derivative values are not imported as tables.  Generalized binomials are
rebuilt as finite products in a three-component exact jet algebra.  The second
product rule retains its cross term.  A negative-parameter control produces
signed weights, freezing the distinction between an algebraic partition sum
and a probability distribution.

## Interpretation boundary

This is a strong analytic and combinatorial fixture for a weighted inside
chart.  It is not evidence that the cited paper supplies associahedral face
incidence, flip coherence, metric realization, or amplituhedral geometry.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import harmonic_catalan_adapter as m; print(m.self_check())'
```

All 13 checks pass.  Archive SHA-256:
`4b4ed4d663d615b2effbac75b038cf43d197486c4cf99d766db42d2575740120`.
Report digest:
`882a987ca4e9f1bb8a338b5ae145afccdbc3407b0622d5c882b730ba82c04386`.

> **Freeze evidence, not ontology.**
