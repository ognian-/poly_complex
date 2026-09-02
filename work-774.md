# Work 774 — Lean spine for typed smooth transport

Status: complete. Date: 2026-09-02.

[env-lean/EnvLean/SmoothWeightedTransport.lean](env-lean/EnvLean/SmoothWeightedTransport.lean)
formalizes the campaign's stable algebraic core in 23 theorems. The compiler
and source audit is
[apoly/smooth_weighted_formal.py](apoly/smooth_weighted_formal.py), with frozen
evidence in
[evidence/smooth-weighted-formal-v1.json](evidence/smooth-weighted-formal-v1.json).

## Formalized scope

Nine theorem groups cover:

- fibrewise descent and annihilation of a linear fold kernel;
- the full second-product jet and nonlinear second-chain residual;
- critical-point and connection-corrected Hessians;
- quotient-gradient and metric-right-inverse formulas;
- determinant multiplicativity and determinant-line frame covariance;
- potential holonomy, gauge conjugacy, and transport composition;
- representation-relative 2-cell filling and nonfilling;
- commutation of a transport with every iterated derivative;
- outside/dual transport, its separation from inverse and isometry; and
- additive residue together with its loss modulo integral periods.

The generic jet-naturality theorem is the formal mechanism behind the
all-orders Catalan consequence: once a parameter-independent transport
commutes with one derivative, induction makes it commute with every iterate.
The finite Catalan identity itself remains in exact executable evidence rather
than being silently generalized inside Lean.

## Audit

Lean 4.33.0 compiles the file with warnings treated as errors and empty
standard output/error. The source contains no `sorry`, `axiom` declaration, or
`admit`. Formalization deliberately excludes finite search counts,
diffeological realization, analytic branch existence, general monodromy
classification, and global completeness.

## Reproduction

```bash
python3 apoly/smooth_weighted_formal.py
```

All 18 checks pass. Archive SHA-256:
`3330317cfbd71b8435bf3c70925e870d720423a794948c6dcfeb7fbbf0155dde`.
Report digest:
`00b9a15243754533a44f07dd57828e569c18d7e77e75a9246d900f434d71c106`.

> **Freeze evidence, not ontology.**
