# Work 835 — Theory 55 publishes presentation-valued residual transfer

Status: complete. Date: 2026-09-02.

The campaign synthesis is published as [theory-55.md](theory-55.md), its
64-record status ledger as [theorem-ledger-55.json](theorem-ledger-55.json),
and its operational selector as
[presentation-residual-transfer-atlas.md](presentation-residual-transfer-atlas.md).
[apoly/presentation_residual_transfer_theorem.py](apoly/presentation_residual_transfer_theorem.py)
checks the publication against
[evidence/presentation-residual-transfer-theorem-v1.json](evidence/presentation-residual-transfer-theorem-v1.json).

## Promoted synthesis

The cyclic attachment residual from Theory 54 is now a special case of the
cell-indexed presentation residual

\[
\mathcal R_\rho(P)=(\rho(r_i)-I)_i.
\]

Fox's fundamental formula transfers each residual through generator
differences.  It remains meaningful off the exact locus as curvature; only
the simultaneous zero section admits the specialized Fox maps as a twisted
chain complex.  This exactness gate prevents numerical, determinant, or
aggregate-product shadows from silently becoming topology.

The resulting resolution ladder joins all eight lineages.  Based attaching
words refine the Work2 cellular boundary; ETP filling is the intersection of
cellwise zero loci; EML contributes a based winding lattice whose finite
projection meets the Smith kernel; Laurent Fox matrices and Fitting strata
upgrade factorization; representation intertwiners control fold descent; and
Gram/Hessian geometry is a qualified squared-minor shadow.

Object-per-dimension receives a particularly concrete higher cell:

\[
-D(r)-rD(s)+D(rs)=0,
\]

with associativity giving its next coherence.  Reflectivity also advances:
duplicate search derivations are compressed only through a verified higher
proof cell.  Search still raises review requests and never promotes claims.

## Formal and evidential surface

[env-lean/EnvLean/PresentationResidualTransfer.lean](env-lean/EnvLean/PresentationResidualTransfer.lean)
contains thirty-seven theorems in eight groups.  It compiles under Lean
4.33.0 with warnings as errors and no proof escapes.  The formal spine covers
noncommutative residual transport, product syzygies, cellwise filling,
Smith-count arithmetic, a Cauchy--Binet instance, representation descent,
optional witness packing, and exactness controls.  Free-group Fox calculus,
analytic continuation, representation varieties, numerical panels, and the
global categorical fibration remain outside its claims.

The publication checker pins 64 source artifacts, reads the eighteen current
campaign archives without rerunning historical Works, inherits all 238
passing checks, and records 54 closed/scoped statements plus ten explicit
reopenings.  Its own 34 publication checks pass.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import presentation_residual_transfer_theorem as m; print(m.self_check())'
```

Ledger SHA-256:
`6ecdbd7cacf367d8e510919e48df136f2f754e48e5919409c997a3cb1b5857ad`.
Archive SHA-256:
`c326225dec20e7aade319156b15cd72f1f1d98bf1e7af04afa35f7dcc2ee22f9`.
Report digest:
`bec4fce88660b1298d1abc90f5acd707025639356d5f9799fbb6ed2ea5b11a17`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
