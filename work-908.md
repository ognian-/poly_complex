# Work 908 — Independent reconstruction finds a finite universal defect and a new Gram-to-phase adapter

Status: complete. Date: 2026-09-03.

The clean reconstruction is
[apoly/proof_kahler_independent_reconstruction.py](apoly/proof_kahler_independent_reconstruction.py),
with canonical evidence in
[evidence/proof-kahler-independent-reconstruction-v1.json](evidence/proof-kahler-independent-reconstruction-v1.json).

## Finite witness-map defect theorem

For any finite witness map `w:W->T`, free linearization gives

\[
\boxed{k[W]\xrightarrow{\partial_w}k[T].}
\]

If a target `t` has `m_t` witnesses, then

\[
\boxed{
\dim H_1=\sum_t\max(m_t-1,0),\qquad
\dim H_0=|\{t:m_t=0\}|.}
\]

This one theorem natively contains direct-versus-factorized paths,
compressed references versus persistent source proofs, and finite witnesses
versus typed obligations.  Work 897 supplies its composition exact sequence.
Fresh reconstruction checks all 780 multiplicity profiles of length at most
four and an independent finite-map composition census.  Exact proof forests
and transparent compression are therefore composable acyclic instances, not
merely compatible implementation choices.

## Presentation distortion produces exact-graph phase

The most valuable unprompted cross-link starts from an invertible
presentation frame `U`.  Its metric residual

\[
H=U^*U-I
\]

is symmetric, hence is the Hessian of the quadratic function
`f_U(x)=x^T H x/2`.  The exact Lagrangian graph `graph(epsilon df_U)` has

\[
\boxed{
\det(I+i\varepsilon H)
=(1-\varepsilon^2\det H)+i\varepsilon\operatorname{tr}H.}
\]

Thus presentation-metric distortion feeds the polynomial/minor phase adapter
from Work 905.  All 66 rational panels pass.  The observer is strict:
`U=diag(7/5,1/5)` has nonzero
`H=diag(24/25,-24/25)` but phase zero for every positive scale.  Pulling the
metric back kills `H`, as Work 902 predicts.

## Review verdict

All twenty search requests are reconstructed; two analogy-only requests stay
open.  Four of five proposed grammar extensions receive explicit finite or
realized scopes.  All twenty-four withheld attacks are caught.  Conjectures
3.4, 5.8, and 7.10 and Questions 5.18 and 6.24 remain globally open; the
campaign has proved sectors and reductions, not renamed them as solutions.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m proof_kahler_independent_reconstruction
```

No historical Work was replayed.

> **Freeze evidence, not ontology.**
