# Work 844 — Squier diamonds carry proof curvature

Status: complete. Date: 2026-09-02.

[apoly/squier_proof_curvature.py](apoly/squier_proof_curvature.py) connects
the Work2 rewrite line to the higher presentation residual. Canonical evidence
is in [evidence/squier-proof-curvature-v1.json](evidence/squier-proof-curvature-v1.json).

## The chain boundary is only the abelian shadow

For two labelled rewrite steps `A,B`, compare the routes `AB` and `BA`. Their
signed edge multisets agree automatically, but their semantic comparison is

\[
\boxed{\kappa(A,B)=AB(BA)^{-1}.}
\]

On all 36 ordered `S3` pairs the abelian edge boundary vanishes. Only 18
nonabelian route diamonds close; the other 18 are explicit false zeros for the
linear boundary. The residual is context-covariant on all 216 triples:

\[
\kappa(gAg^{-1},gBg^{-1})=g\kappa(A,B)g^{-1}.
\]

Thus a Squier comparison cell and an identity-among-relators cell expose the
same typed pattern: compare two based composite boundaries before passing to
their chain shadow.

## Closure is not realization

The fixture deliberately supplies only the eleven unit-context structural
squares. Seven further route pairs close but have no supplied comparison cell.
This preserves the distinction

\[
\text{zero proof curvature}
\not\Rightarrow
\text{attached Squier cell}.
\]

No FDT or global Squier exactness conclusion is drawn. The result is an
adapter between proof geometry and second-order presentation geometry.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m squier_proof_curvature
```

All 14 checks pass. Archive SHA-256:
`c763f68b5f08b8a30246b5e2afbad1c1c16c44c9f30b06c0d383db76a9ad6e7d`.
Report digest:
`2eb5f21f02a6238e5f8e9c1a588b3210768d635dcf515f3df5bc9f5ca910416c`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
