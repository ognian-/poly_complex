# Work 842 — Second-order residuals survive controlled presentation moves

Status: complete. Date: 2026-09-02.

[apoly/higher_tietze_residual_transport.py](apoly/higher_tietze_residual_transport.py)
tests nonabelian and linear presentation transport. Canonical evidence is in
[evidence/higher-Tietze-residual-transport-v1.json](evidence/higher-Tietze-residual-transport-v1.json).

## Covariance extends through the higher map

The nonabelian secondary residual is covariant under simultaneous
conjugation on all 1,296 `S3` panels.  Swapping the two identity faces and
reversing their transport gives the inverse residual up to the required
whisker on all 216 panels.

At the linear resolution level, a relator-basis change `U` and higher-cell
basis `V` act by

\[
d_2'=d_2U,
\qquad d_3'=U^{-1}d_3V,
\]

so

\[
\boxed{\Omega_1'=\Omega_1U,
\qquad \Omega_2'=\Omega_2V.}
\]

All 36 signed-permutation and elementary-shear panels satisfy the law.
Thirty-three change a raw matrix, while every exact tower remains exact.
Presentation equivalence is therefore witness transport, not literal array
equality, at the second level as well as the first.

This is a controlled subset—conjugation, identity orientation, signed bases,
and one relator shear—not a full Tietze groupoid theorem.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m higher_tietze_residual_transport
```

All 14 checks pass. Archive SHA-256:
`59744cd485df7c5f1ff0bdfb6fab626c43d18efe23c58c90cb6720c0a7318d45`.
Report digest:
`c0659be3c1881e9b3f9111a9185f429daec11c300576cae6abf485ec067267c6`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
