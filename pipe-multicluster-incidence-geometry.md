# Incidence geometry of the multi-cluster chart groupoid

Status: exact realization theorem and weighted hostile control established at
Work 2078.

Represent a facet `F` by its incidence vector `chi_F` in the Euclidean
coordinate space of its word positions.  In every prefix chart, the prefix
part of `chi_F` is constant and the variable part is precisely the shifted
incidence vector of the triangular pipe facet.  Therefore, after subtracting
one witness or the chart barycenter, the chart map is an orthogonal coordinate
inclusion:

\[
\langle i_c(p)-i_c(p_0),i_c(q)-i_c(p_0)\rangle
=
\langle p-p_0,q-p_0\rangle.
\tag{MC.78.1}
\]

All 241 centered Gram matrices agree exactly.  Consequently the chart spans
preserve pair lengths, angles, affine ranks, and every Gram-determinant
squared volume in this realization.  This upgrades the flip-distance theorem
to an explicit fibrewise Euclidean theorem.

The exact hypothesis is load-bearing.  For a diagonal ambient metric `M`, the
residual on the fibre difference space `V_w` is

\[
\mathcal E_c=(i_c^*M-I)|_{V_w}.
\tag{MC.78.2}
\]

Using the position-weighted metric with coordinate weight `j+1`, all 386
nontrivial witness-pair panels have positive squared-length residual.  Thus
combinatorial isometry does not force metric isometry; it does so here only
for metrics whose pullback is the source metric on the variable suffix
directions.  Constant prefix coordinates never contribute to pair geometry.

This is the Euclidean geometry of the incidence embedding, not a claim that
every multi-cluster complex has a convex multi-associahedral realization or
that an unrelated standard realization uses the same metric.

Evidence: [geometry certificate](evidence/Pipe-multicluster-incidence-geometry-v1.json).
