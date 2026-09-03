# Work 950 — Čech totalization and the Catalan inverse limit commute for a reason

Status: complete. Date: 2026-09-03.

The executable double-complex audit is
[apoly/cech_rlim_catalan_residual.py](apoly/cech_rlim_catalan_residual.py),
with evidence in
[evidence/Cech-Rlim-Catalan-residual-v1.json](evidence/Cech-Rlim-Catalan-residual-v1.json).

## Result

For the quadratic torsor, the periodic Čech/group complex is

\[
V\xrightarrow{\sigma-1}V\xrightarrow{1+\sigma}V
\xrightarrow{\sigma-1}\cdots .
\]

Because two is invertible over the chosen 3-adic base, alternating half-
projectors give an explicit contraction onto invariants.  Across nine tower
levels and seven cochain degrees, `d^2=0`, the contraction identity, and
Catalan equivariance all hold.  The differentials, homotopies, and Catalan
operators also commute with every truncation.

The desired interchange is therefore valid in this declared model for two
independent reasons:

1. coordinate truncations are surjective, hence Mittag–Leffler and have
   vanishing `lim^1`; and
2. the Čech direction has a uniform, tower-compatible contraction.

Consequently both orders recover the invariant completed Catalan object.
This is substantially stronger than levelwise exactness.

Two residual controls remain.  The finite-support tail tower has an explicit
nonzero `lim^1`, and reduction of the sign model to characteristic two loses
the averaging contraction and retains group cohomology.  Thus the result is
not generalized to arbitrary inverse towers or coefficients.

> **Freeze evidence, not ontology.**
