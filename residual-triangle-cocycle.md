# Residual triangle curvature is gauge-covariant and satisfies Bianchi

Status: nonabelian finite theorem established at Work 2096.

For invertible edge transports, define

\[
 \kappa_{ijk}=T_{ik}^{-1}T_{jk}T_{ij}\in\operatorname{Aut}(A_i). \tag{RC.1}
\]

This is the exact difference between staged and direct transport.  Under a
change of fibre coordinates

\[
 T'_{ij}=u_jT_{ij}u_i^{-1},
\]

it transforms by

\[
 \boxed{\kappa'_{ijk}=u_i\kappa_{ijk}u_i^{-1}.}          \tag{RC.2}
\]

Hence identity curvature is coordinate-independent, and a nonidentity
defect cannot be made strict merely by reframing the residual fibres.

On four charts, associativity of the length-three path gives the
noncommutative Bianchi equation

\[
 \boxed{
 \kappa_{ik\ell}\kappa_{ijk}
 =\kappa_{ij\ell}
   \bigl(T_{ij}^{-1}\kappa_{jk\ell}T_{ij}\bigr).}
                                                               \tag{RC.3}
\]

All `6^6=46,656` assignments of `S_3` transports to the six edges of a
tetrahedron satisfy all 24 ordered versions of (RC.3), for 1,119,744 exact
checks.  Gauge covariance passes another 31,104 checks.

There is an important correction to loose earlier language.  On a simplex,
`kappa` is the curvature/coboundary of the supplied edge cochain.  It can be
nonzero and impossible to remove by chart gauges while still not represent
a nontrivial cohomology class in `H^2` of the simplex.  In the abelian `C_2`
control, all eight chart gauges leave the nonzero defect unchanged.  A true
cohomology class requires a base or coefficient 2-group with the relevant
global topology.

In ordinary `FinSet`, two unequal path functions have no 2-morphism between
them.  Reading (RC.1) as a comparison cell therefore requires a target such
as action groupoids or torsors where fibre automorphisms are retained.  This
is precisely the enrichment that the global relation complex needs.

Evidence: [curvature certificate](evidence/Residual-triangle-cocycle-v1.json).

