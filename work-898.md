# Work 898 — Factorization has an intrinsic two-degree defect complex

Status: complete. Date: 2026-09-03.

The implementation is
[apoly/factorization_defect_complex.py](apoly/factorization_defect_complex.py),
with evidence in
[evidence/factorization-defect-complex-v1.json](evidence/factorization-defect-complex-v1.json).

## Path-to-endpoint complex

Let `P` be the set of witnessed paths through a middle witness and `D` the
set of compatible direct lifts.  Pasting supplies an endpoint map `P->D`.
Its free linearization is the two-term complex

\[
\boxed{k[P]\xrightarrow{\partial}k[D].}
\]

If a direct lift `d` has `m_d` factorizations, then

\[
\boxed{
\dim H_1=\sum_d\max(m_d-1,0),\qquad
\dim H_0=|\{d:m_d=0\}|.}
\]

Thus `H_1` records alternative factorizations and `H_0` records direct lifts
which do not factor.  The boundary is an isomorphism exactly when every
direct lift factors uniquely.  This turns Theory 58's direct-versus-pasted
inclusion into a native object-per-dimension obstruction rather than a table
of fibre counts.

All 15,547 relation configurations with one source and middle/target sizes at
most three are checked over `F_2`, `F_3`, and `F_5`.  Ambiguity and missing
lifts can coexist, including panels where their Euler difference is zero.

## Torsor factorization fibres

When the `m` paths above one endpoint form a finite group torsor, its kernel
is the augmentation module of dimension `m-1`.  A group-invariant averaging
section exists exactly when the coefficient characteristic does not divide
`m`.  A basis choice always gives a non-equivariant linear section, but that
is not a canonical semantic branch.

This supplies an exact bridge among factorization, proof paths, witness
torsors, homological degree, and coefficient ramification.  It does not turn
a formal factorization into a Kähler, EML, ETP, or Work2 realization.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m factorization_defect_complex
```

No historical Work was replayed.

> **Freeze evidence, not ontology.**
