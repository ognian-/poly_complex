# Residual transport has a spanning-tree holonomy normal form

Status: exact finite theorem established at Work 2098.

Let residual fibres of equal finite type be transported along a connected
graph.  Choose a rooted spanning tree.  A change of fibre frames makes every
tree edge the identity.  Each remaining chord then becomes the holonomy of
its fundamental cycle.

For the star tree rooted at `0`, the normalized chord `i--j` is

\[
 T'_{ij}=T_{0j}^{-1}T_{ij}T_{0i}=\kappa_{0ij}.           \tag{HN.1}
\]

Hence the complete transport system is recovered from:

\[
 \boxed{\text{tree frames} + \text{fundamental-cycle holonomies}.} \tag{HN.2}
\]

It extends to a strict functor on the pair groupoid precisely when every
chord holonomy is the identity.  For `K4` with `S3` fibres, all `6^6=46,656`
systems normalize exactly to `6^3=216` chord triples, each with `6^3=216`
based frame presentations.

There is a useful geometric distinction.  Three edges forming an unfilled
circle may carry nontrivial monodromy: no 2-cell says the loop is null.  The
same three transports on the boundary of a filled triangle have nonzero
curvature and fail the filler relation.  Thus higher incidence determines
which transport words are equations.  This directly connects residual
naturality to the Work2 native-filler boundary.

Conjugation preserves the cycle type and the number of fibre points moved.
Consequently

\[
 \mathcal E(T)=\sum_{e\notin\tau}\#\{a:T'_e(a)\ne a\}    \tag{HN.3}
\]

is a finite intrinsic metric observer of residual holonomy.  It is zero for
strict descent but need not vanish for a locally valid local system on an
unfilled base.  This gives the metric lineage a natural observable that
survives folding when chord addresses are retained.

Evidence: [normal-form certificate](evidence/Residual-holonomy-normal-form-v1.json).

