# Work 681 — Metric-compatible lifts and face holonomy

Status: complete. Date: 2026-09-01.

Metric paths now carry two compositional observers rather than one.  Give an
oriented edge \(e:u\to v\) a nonnegative length \(\ell_e\) and a reversible
linear transport

\[
T_e:(V_u,G_u)\longrightarrow(V_v,G_v),\qquad
T_e^{\mathsf T}G_vT_e=G_u.
\tag{681.1}
\]

The lifted edge label is \((\ell_e,T_e)\).  Sequential composition is

\[
(\ell_2,T_2)\circ(\ell_1,T_1)
=
(\ell_1+\ell_2,T_2T_1).
\tag{681.2}
\]

Thus length and transport are complementary valuations of the same path.
They are not alternative names for one invariant.

## A triangle has two independent defects

For a triangle with edges \(01,12,02\), compare the two-edge path with the
direct edge.  Its scalar excess is

\[
\epsilon_{012}=\ell_{01}+\ell_{12}-\ell_{02}\geq0,
\tag{681.3}
\]

while its transport mismatch is the closed-face holonomy

\[
\boxed{H_{012}=T_{02}^{-1}T_{12}T_{01}.}
\tag{681.4}
\]

Equation (681.1) implies

\[
H_{012}^{\mathsf T}G_0H_{012}=G_0,
\]

so the residual is an isometry of the base fibre.  Under independent vertex
coordinate changes \(C_v\),

\[
G_v\mapsto C_v^{\mathsf T}G_vC_v,qquad
T_{uv}\mapsto C_v^{-1}T_{uv}C_u,
\]

and therefore

\[
\boxed{H_{012}\mapsto C_0^{-1}H_{012}C_0.}
\tag{681.5}
\]

The raw matrix is gauge-dependent; its conjugacy object and invariants such
as trace, determinant, and fixed-space codimension are not.

The exact panel uses all eight signed orthogonal \(2\times2\) transports,
four nonidentical unimodular vertex frames, and three further vertex-gauge
families.  All 320 oriented edge checks satisfy (681.1), all 160 reversals
are exact, all 512 triangle lifts compose, and all 1,536 gauge checks satisfy
(681.5).  Raw holonomy changes in 1,152 of those gauge comparisons while all
declared conjugacy signatures remain fixed.

## Scalar excess and holonomy are orthogonal observers

The candidate-free scalar grammar contains all 52 integer metric side triples
in \([1,4]\).  Their excesses cover every value from zero through seven.  The
512 transport assignments realize five conjugacy classes of face holonomy.
Across the 26,624 joint samples:

- every one of the eight scalar-excess fibres contains all five holonomy
  classes; and
- every one of the five holonomy fibres contains all eight scalar excesses.

Two controls make both failures of reflection literal.  Equal equilateral
lengths can carry identity or reflection holonomy, while identity transport
can accompany both the geodesic triple \((1,1,2)\) with excess zero and the
triple \((4,4,1)\) with excess seven.  Hence

\[
\boxed{
\epsilon\text{ does not determine }[H],
\qquad
[H]\text{ does not determine }\epsilon.}
\tag{681.6}
\]

Work 164's comparison-cell slack and Work 483's cycle holonomy are now exact
projections of one lifted path construction, but neither subsumes the other.

## Facewise gluing is nonabelian

Glue triangles \(012\) and \(023\) along edge \(02\), with every holonomy
based at vertex zero.  Direct multiplication gives

\[
\boxed{
H_{0123}=H_{023}H_{012}.}
\tag{681.7}
\]

The shared-edge transports cancel in the correct order.  All \(8^5=32,768\)
edge assignments satisfy (681.7).  Exactly 512 have both faces flat, whereas
4,096 have flat outer boundary.  In the remaining

\[
4,096-512=3,584
\]

cases, nontrivial face holonomies cancel at the outer boundary.  Therefore a
flat boundary loop does not reconstruct facewise flatness.  The two-cells
record where transport defect lives; retaining only the outer one-skeleton
forgets it.

This is strong evidence for the object-per-dimension direction:

\[
\begin{array}{c|c}
1\text{-cells} & (\ell_e,T_e)\\
2\text{-cells} & H_f\text{ with oriented gluing laws}.
\end{array}
\]

It also sharpens the metric-fold picture.  Edge compatibility is not
flatness, and the pair \((\epsilon,H)\) still does not retain path provenance;
Work 674's witness object remains the conservative layer when the actual
route matters.

No face holonomy is called universal curvature here.  That promotion would
require a declared normalization, dimensional carrier, and comparison law.
What is established is the gauge-covariant closed-cell defect and its exact
incidence composition.

The executable construction is
[`apoly/metric_holonomy_residual.py`](apoly/metric_holonomy_residual.py), with
evidence in
[`evidence/metric-holonomy-residual-v1.json`](evidence/metric-holonomy-residual-v1.json).

> **Freeze evidence, not ontology.**
