# Work 993 — the rank-one Kähler potential is a nonlinear harmonic network

Status: complete. Date: 2026-09-03.

The source-native dictionary and exact panels are in
[apoly/kahler_harmonic_native_dictionary.py](apoly/kahler_harmonic_native_dictionary.py),
with frozen evidence in
[evidence/Kahler-harmonic-native-dictionary-v1.json](evidence/Kahler-harmonic-native-dictionary-v1.json).

## Native dictionary

Sixteen entries now distinguish the paper's actual weak ramps, metrized
representations, `Core` functor, harmonic norms, norm spaces, Kähler
potential, harmonic paths, asymptotic filtrations, and open conjecture from
their framework adapters.  In particular, a source harmonic norm is a norm
whose associated graded `Core` object is semistable; it is not by definition
a scalar graph-harmonic function.

## Exact rank-one bridge

Example 6.25 is nevertheless an exact intersection.  Let `B` be the oriented
quiver incidence matrix, `λ = Bx+c`, and

\[
y_a=f'_a(\lambda_a).
\]

Then the paper's potential satisfies

\[
\nabla S=B^Ty-\theta.
\]

Its critical equation is therefore precisely the nonlinear divergence law
`Bᵀy = θ`.  If the ramps are `C²` at the point, then

\[
\operatorname{Hess}S
=B^T\operatorname{diag}(f''_a(\lambda_a))B.
\]

For positive weights on a connected quiver this is a weighted graph
Laplacian.  Its kernel is exactly common rescaling of every vertex norm, and
after fixing that gauge its inverse is the Green operator already developed
by the fold line.  Four exact exponential-ramp panels verify all of these
claims.

This is stronger than an analogy: our Green machinery is the local inverse
of a native source Hessian in the rank-one sector.  The guard matters,
however—Definition 6.17 assumes only `C¹` weak ramps, so a Hessian, positive
conductances, or a uniform spectral gap cannot be silently inferred.

The definitions and equations are taken from
[*Towards Categorical Kähler Geometry*](https://arxiv.org/abs/2609.00978v1),
especially Definitions 6.17–6.20 and Example 6.25.

> **Freeze evidence, not ontology.**
