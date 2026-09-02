# Work 839 — Higher residuals obey an off-shell Bianchi law

Status: complete. Date: 2026-09-02.

[apoly/graded_residual_bianchi.py](apoly/graded_residual_bianchi.py)
tests the graded residual tower. Canonical evidence is in
[evidence/graded-residual-Bianchi-v1.json](evidence/graded-residual-Bianchi-v1.json).

## Curvature coheres before it vanishes

For adjacent maps define

\[
\Omega_k=d_{k-1}d_k.
\]

Associativity gives the exact off-shell identity

\[
\boxed{d_{k-2}\Omega_k=\Omega_{k-1}d_k.}
\]

All 6,561 small-matrix panels satisfy it, including 5,701 panels where the
common value is nonzero.  It is therefore a Bianchi compatibility, not a
disguised exactness assertion.

If `Omega_(k-1)=0`, the next curvature is a cycle under `d_(k-2)`; it need
not vanish.  Explicit controls show both that `Omega1=0` does not force
`Omega2=0` and that `Omega2=0` does not force `Omega1=0`.  The residual also
transforms covariantly under degreewise basis change even though raw boundary
matrices change.

This supplies a general algebraic backbone for a curved resolution.  The
next step is to determine when its second component has genuine
crossed-module provenance.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m graded_residual_bianchi
```

All 13 checks pass across 6,561 panels. Archive SHA-256:
`a32d664a14bd06812e5d787bf9e8515e51ec6cb3c30dba2b5d5ca766d485f8df`.
Report digest:
`9b0a9de343a6a8d03a59ced66c91050e9fa148ce488b36fdf9875de4821fcde9`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
