# Work 765 — Smooth folds and the Jacobian-kernel law

Status: complete. Date: 2026-09-02.

[apoly/smooth_fold_jacobian.py](apoly/smooth_fold_jacobian.py) tests exact
quadratic semantics over the quotient plots.  Evidence is frozen in
[evidence/smooth-fold-jacobian-v1.json](evidence/smooth-fold-jacobian-v1.json).

## Promoted bounded theorem

For a surjective rational linear fold `q` and a scalar quadratic `F`, the
experiment verifies that `F=G∘q` exactly when both its linear coefficient and
its Hessian annihilate `ker q`.  A right inverse reconstructs `G`.  Across 32
panels, fiber values, coefficient reconstruction, and the chain rule all agree:

\[
J_{G\circ q}(x)=J_G(qx)q,
\qquad
\ker q\subseteq\ker J_{G\circ q}(x).
\]

Eighteen injected kernel-sensitive terms fail the criterion and admit no
reconstruction.

## Decisive near-miss

The pointwise converse is false.  With

\[
q(x,y)=x,
\qquad
F(x,y)=x+y^2,
\]

the Jacobian annihilates the vertical kernel at every tested point `(x,0)`, but
`F(x,0)≠F(x,1)` on the same fiber.  Seven exact witnesses prevent a local
critical-line observation from being promoted to global descent.

The sufficient converse is therefore frozen only for global quadratic
coefficient annihilation through a surjective linear fold.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import smooth_fold_jacobian as m; print(m.self_check())'
```

All 15 checks pass.  Archive SHA-256:
`66af580caa34011d4b1de48831845c5eb7a224a46b736d12a6210d6a28ee5287`.
Report digest:
`9a608e507744b7a096a1e5bdea89ae17ff1b3e2675c8b56509811d4b7e021f3c`.

> **Freeze evidence, not ontology.**
