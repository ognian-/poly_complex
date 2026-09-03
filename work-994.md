# Work 994 — the source potential has an exact nonlinear refinement fold

Status: complete. Date: 2026-09-03.

The compatible tower is constructed in
[apoly/kahler_harmonic_refinement_tower.py](apoly/kahler_harmonic_refinement_tower.py),
with frozen evidence in
[evidence/Kahler-harmonic-refinement-tower-v1.json](evidence/Kahler-harmonic-refinement-tower-v1.json).

## Theorem

For a strictly convex weak ramp `f`, subdivide a rank-one quiver edge into
`s` serial edges and decorate each with

\[
f_s(u)=\frac1s f(su).
\]

If the total metric difference is `λ`, Jensen's inequality gives

\[
\inf_{u_1+\cdots+u_s=\lambda}
\sum_i f_s(u_i)=f(\lambda),
\]

uniquely at `u_i=λ/s`.  Moreover `f_s'(λ/s)=f'(λ)`, so the source ramp
current is constant along the subdivided path.  All new vertices have zero
divergence and the original endpoint equation is unchanged.

At a `C²` point,

\[
f_s''(\lambda/s)=s f''(\lambda).
\]

Thus the refined Hessian is a serial network of conductances `s f''`; its
Schur fold is exactly the coarse Hessian.  This identifies Work 986's linear
conductance scaling as the tangent shadow of a nonlinear infimal-convolution
identity for the paper's own Kähler potential.

All 16 graph/refinement panels preserve energy, harmonicity, divergence, and
the Hessian Schur fold.  Nine nested panels verify `(f_s)_t=f_{st}`.  Hence
the factorial subdivision sequence `1,2,6,24,120,…` is a compatible virtual
tower needing no global materialization.

This is an exact source-facing result in the rank-one sector, not yet an
exhaustion of the full norm building or a removal of spherical completeness.

> **Freeze evidence, not ontology.**
