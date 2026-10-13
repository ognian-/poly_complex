# Exact Work2 memory and a marked cable receiver

These constructions use the literal 324 by 85 Work2 mark matrix. They do not
identify its original geometric carrier or physical clock with a finite graph.
The frozen question preceded the current atlas query and source selection.
The block inversion mechanism from 2609.21271v1 and the lumpability distinction
from 1212.4375 are applied with their finite-dimensional hypotheses. The
constrained minimum mechanism of 2609.34751 is independently derived below.

## Minimal retained linear memory

Let B be the first81 mark columns, R_jj=(1+(j mod3)/5)^2, L=B^t R B.
Partition its81 vertices into clusters. J has the cluster indicators as
columns; U has within-cluster differences e_i-e_last. They are orthogonal,
with positive Gram matrices G=J^tJ and H=U^tU. Set

    P=G^-1 J^t, Q=H^-1 U^t,
    A=PLJ, Bm=PLU, Cm=QLJ, D=QLU.

The actual generator is selfadjoint in the retained Gram: GBm=Cm^tH and
HD=D^tH. For the heat equation, write x=Jy+Uh. Eliminating h gives

    y'=-Ay + integral_0^t Bm exp(-(t-s)D) Cm y(s) ds
             - Bm exp(-tD) h(0).

Both the time-dependent kernel and initial hidden data matter. A static Schur
complement does not give this dynamics. For z>0 its resolvent is
(zI+A-Bm(zI+D)^-1Cm)^-1. The source's companion right-hand side is retained.

Let W span D^k im(Cm), k>=0. Finite-dimensional stabilization is exact. Since
D is H-selfadjoint, W and its H-orthogonal complement reduce D. The complement
is killed by Bm. Thus retaining W alone reproduces the kernel and every initial
hidden response. In a rational basis V for W, retain V^tHV and the H-orthogonal
left inverse (V^tHV)^-1V^tH; no Euclidean replacement is permitted.

Minimality is a linear-systems statement. The block Hankel matrix with blocks
GBm D^(i+j) Cm equals the Gram matrix of the reachable columns D^i Cm in H.
At stabilization its rank is dim W. Any finite linear time-invariant
realization of the same memory moments factors that Hankel matrix through its
state space, so it has at least dim W states. Our construction attains that
bound. This does not measure all microscopic path information or prove
minimality among nonlinear stochastic models.

Changed actual merges {0,1}+{3,4}, {0,1,2}, and three disjoint pairs give
minimal dimensions2,2,3. Exact moments and z=2,5 resolvents are checked.
A symmetric three-vertex control has a nonzero hidden space and zero memory,
so hidden dimension alone is not the answer. Constant averaging is invariant.
For these integer sum/difference coordinates, det[J,U] has absolute value
the product of cluster sizes:4,3,8 in the three cases. Their Smith forms
retain the lattice obstruction for this particular splitting. This is not a
theorem forbidding every integral realization.

## A chain map and an orthogonal map are different obligations

Suppose E=JP is vertex averaging and F is an edge projection satisfying
FB=BE. If F is selfadjoint for R, then B^tRFB=LE is symmetric, forcing
LE=EL. The changed merges fail this condition. Consequently no R-orthogonal
edge map can supply that chain square for those E, regardless of how it acts
on the remaining edge directions.

There is an explicit nonorthogonal idempotent chain lift. Let Ldagger be the
inverse on constants-perpendicular and zero on constants. Then

    F=B E Ldagger B^t R

has F B=B E and F^2=F, because E fixes constants and preserves their
orthogonal complement. This F is not R-selfadjoint. The exact324-dimensional
calculation checks the square, idempotence, and failure of selfadjointness.
No cup comparison or preservation of all85 original columns follows.

## A cable graph realizes the entire marked quadratic energy

Give each of the324 actual oriented dual edges a metric interval of length
ell_j=1/R_jj. Vertex potentials have minimized edge energy
sum_j (potential_difference_j)^2/ell_j = x^t L x.
For an edge current a_j, use the constant one-form a_j ds. Its energy is
sum_j ell_j a_j^2=a^t H a, H=R^-1. This is exactly the original Work2
quadratic form in its literal cell coordinates.

Write B0 for the first80 boundary columns, T for the four ambient columns,
N=[B0,T], K=(N^t R N)^-1. Imposing all84 independent original constraints
N^t a=z has unique minimum a=RNKz, of energy z^tKz. Any feasible perturbation
lies in ker N^t and is H-orthogonal to this minimum. The remaining240
circulation directions cost strictly positive energy unless zero. This keeps
every original column, including the redundant81st flux column.

The four ambient constraints are not automatically graph periods. Define

    S=(B0^t R B0)^-1 B0^t R T,
    Omega=T-B0 S, Y=R Omega, Theta=Omega^t R Omega.

Then B^tY=0. The four columns of Y are actual rational graph cycles, becoming
integral after their explicitly computed denominators are cleared. Pairing
with the edge-integral vector H a gives

    Y^t H a = a_ambient - S^t q_flux.

Thus an explicit flux-dependent shift, not an unmarked cast, identifies the
four graph periods. The energy separates exactly as

    q^t(B0^t R B0)^-1 q
    +(a_ambient-S^tq)^t Theta^-1 (a_ambient-S^tq).

Three changed84-dimensional inputs and hostile feasible perturbations verify
these identities. This is a one-dimensional graph with first Betti number244.
It does not replace the punctured abelian surface or its degree-three classes.

## Static energy does not fix a heat clock

With length measure in an edge interior, the positive-z Dirichlet-to-Neumann
matrix on an edge is sqrt(z) times the two by two matrix with diagonal
coth(sqrt(z)ell) and off-diagonal -csch(sqrt(z)ell). At z=0 it is the
conductance matrix. Its derivative is ell/6 times [[2,1],[1,2]]. Summing
these terms gives the exact positive mass matrix in the receipt, which has
nonzero off-diagonal entries and is not I. Therefore the cable dynamic
response begins L+z*mass+O(z^2), not L+zI. The finite vertex heat semigroup,
cable heat semigroup, and original RDIC/Gamma operator remain separately
typed. A common static energy is useful but supplies no equality of Hilbert
heat traces, domains or physical clocks.
