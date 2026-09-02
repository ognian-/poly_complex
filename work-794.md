# Work 794 — Lean spine for the reflective meta-grammar

Status: complete. Date: 2026-09-02.

[env-lean/EnvLean/ReflectiveMetaGrammar.lean](env-lean/EnvLean/ReflectiveMetaGrammar.lean)
formalizes the stable algebraic core reconstructed in Work 793. The compiler
and source audit is
[apoly/reflective_meta_grammar_formal.py](apoly/reflective_meta_grammar_formal.py),
with evidence in
[evidence/reflective-meta-grammar-formal-v1.json](evidence/reflective-meta-grammar-formal-v1.json).

## Formalized spine

Twenty-eight theorems in eight groups establish:

- additive residual recovery, whiskering, and the twisted composition law;
- the rank lower bound for any linear residual factorization;
- nonabelian group-residual recovery, conjugacy, and cocycle transport;
- the general recursive residual telescope and exact fold iteration;
- exact cochains are closed and have zero periods, solution sets are affine
  over the kernel, and a complete period packet gives the converse;
- the monomial discriminant–ramification–delta arithmetic identity;
- homology/holonomy, metric, signed-weight, Pareto, second-jet, and rank-skip
  controls; and
- the rule that unequal observer packets cannot be packed into one chart
  item.

The central operator identity is proved for every unital associative ring,
not just the matrices sampled in Work 791:

\[
A^nQ-QB^n
=\operatorname{Prop}_n(AQ-QB).
\]

The cellular theorem is intentionally conditional on a complete family of
period functionals. This accurately records the mathematical role of the
homological sieve instead of pretending closedness is global exactness.

## Audit boundary

Lean 4.33.0 compiles the file with warnings treated as errors and empty
standard output/error. The source has no `sorry`, axiom declaration, or
`admit`. It does not formalize finite ranking counts, analytic branch
existence, general monodromy classification, sheaf realization, or global
grammar completeness.

## Reproduction

```bash
python3 apoly/reflective_meta_grammar_formal.py
```

All 21 checks pass. Archive SHA-256:
`6c1e42dfca97c3c7ec22cd1c066a1ebaee14f65dc3e5d320b6c6ef92017c2c13`.
Report digest:
`9a15bd6deb8738365b579afc8a8f72685ef7944f4d498447d9afb721800e0a4c`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
