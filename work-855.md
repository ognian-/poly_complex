# Work 855 — Theory 56 publishes second-order residual geometry

Status: complete. Date: 2026-09-02.

The campaign synthesis is [theory-56.md](theory-56.md), its 56-record status
ledger is [theorem-ledger-56.json](theorem-ledger-56.json), and its operational
selector remains [second-order-residual-atlas.md](second-order-residual-atlas.md).
[apoly/second_order_residual_theorem.py](apoly/second_order_residual_theorem.py)
checks the publication against
[evidence/second-order-residual-theorem-v1.json](evidence/second-order-residual-theorem-v1.json).

## Promoted synthesis

A typed attachment tower carries one residual per adjacent composition,

\[
\Omega_k=d_{k-1}d_k,
\]

before exactness is imposed. The tower satisfies Bianchi compatibility,
transports through degreewise folds, and gives the exact curved-homotopy law

\[
D'(D'H+HD)-(D'H+HD)D=D'^2H-HD^2.
\]

Nonabelian quotient residuals and higher Fox transfer refine presentation
identities; proof curvature refines Squier edge cycles; relative attachment
rank strengthens object-per-dimension; higher Fitting support diagnoses
closure components; ETP uses cancellable syzygies for safe deletion; and
positive Gram/Hessian geometry metrizes the same residual without replacing
its coefficient data.

The strongest reflected cross-line theorem is

\[
\boxed{
\|Bw\|^2=w^TL_{K_3}w,
\qquad
\operatorname{Hess}\|Bw\|^2=2L_{K_3},}
\]

for the affine three-log EML deck-incidence triangle. Its diagonal deck
kernel is exactly the global branch shift forgotten by relative comparison.

## Formal and evidential surface

[env-lean/EnvLean/SecondOrderResidualGeometry.lean](env-lean/EnvLean/SecondOrderResidualGeometry.lean)
contains 33 theorems in eight groups. It compiles under Lean 4.33.0 with
warnings as errors and no proof escapes. It formalizes the stable algebraic
spine, factor and pivot controls, deck Laplacian, relative species, and
proof-coherent packing—not the explicitly open crossed-module, analytic,
FDT, or global categorical claims.

The ledger records 46 closed/scoped statements and ten live frontiers. The
publication checker reads eighteen fresh campaign archives without replaying
historical Works, inherits all 253 checks, verifies all 26 attacks, compiles
the formal file, and passes 29 publication checks.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m second_order_residual_theorem
```

Ledger SHA-256:
`bbd419efa4eda74dced33a2f2916d4a74c9d132802f95ffcabe92dca3eb0de9e`.
Archive SHA-256:
`fe4640eef273126a2f5fc836a1b00d383be47ef819c9724494817ea052820aa2`.
Report digest:
`acf66f5707ec1bf303cd5c24148579c56ed0d2a88eda74b2a348326c1a10a66b`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
