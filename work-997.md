# Work 997 — weak-ramp harmonicity factors into flow and cycle holonomy

Status: complete. Date: 2026-09-03.

The source-facing adapter is
[apoly/kahler_ramp_flow_adapter.py](apoly/kahler_ramp_flow_adapter.py), with
frozen evidence in
[evidence/Kahler-ramp-flow-adapter-v1.json](evidence/Kahler-ramp-flow-adapter-v1.json).

## Adapter theorem

For every weak ramp in Definition 6.17, `g_a=f'_a` is a continuous strictly
increasing bijection from `R` to the positive reals.  Put

\[
y_a=g_a((Bx+c)_a).
\]

Then the paper's rank-one harmonic equation is equivalent to two differently
typed conditions:

\[
B^Ty=\theta,qquad y_a>0,
\]

and

\[
g^{-1}(y)-c\in\operatorname{im}B.
\]

The second condition is nonlinear zero holonomy.  Equivalently, for every
cycle `z ∈ ker(Bᵀ)`,

\[
z\cdot(g^{-1}(y)-c)=0.
\]

The metric logarithms are then reconstructed up to one common rescaling per
connected component.

## Tree theorem and cycle control

On a connected tree, `ker(Bᵀ)` on edge coordinates is zero.  Divergence
therefore determines the edge flow uniquely; if that flow is positive,
inverse ramps reconstruct the unique harmonic metric class.  Four exact
panels establish this for a genuinely source-admissible `C¹` weak ramp,
without a Hessian or spherical completeness.

Cycles supply the missing relative dimension.  In five controls, adding a
cycle circulation preserves `Bᵀy=θ` but violates inverse-ramp holonomy.  Thus
divergence alone cannot be promoted to the source equation.

This is also an object-per-dimension realization with mathematical force:
vertex cells carry log norms, edge cells carry positive ramp currents, and
cycle 2-cells impose nonlinear integrability.  It exposes the source problem
as a system of linear balance equations coupled to nonlinear cycle equations,
a form suited to both factorization and reflective search.

> **Freeze evidence, not ontology.**
