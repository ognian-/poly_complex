# Theory329 — proper-section trace and marked native cap chains

## A literal five-dimensional Work2 trace

On the Fermat cubic X consider the compact real semialgebraic family

`Y_t={x0+x1=0, x2+x3+t x4=0}∩X`, `0≤t≤1`.

Each section is proper: in its P3 the equation is
`G_t=−3t x3² x4−3t² x3 x4²+(1−t³)x4³+x5³`.
The affine-cone coordinate algebra is free over the polynomial algebra in
(t,x1,x3,x4), with basis1,x5,x5², because G_t is monic in x5. Its graded
pieces are therefore flat over the parameter, as is the projective family.
It is a degree-three cone with common vertex `[x1:x3:x4:x5]=[1:0:0:0]`.
For t>0 its plane cubic is smooth: the derivative equations force x5=0,
x4≠0, x3=−t x4/2 and t³=4, outside the interval. At t=0 it is
`(x4+x5)(x4+zeta3 x5)(x4+zeta3² x5)`; the three distinct factors give
exactly the three inherited planes with multiplicity1.

Let W be the closure in `[0,1]×X` of the oriented trace over its smooth
fibre loci. Orientation is increasing t followed by the complex orientation
of the surface. The common vertex traces a real1-dimensional stratum; the
central shared line is real2-dimensional. Every other stratum is a smooth
real5-dimensional interior or a real4-dimensional endpoint. These singular
sets have codimension at least3 in the trace. The reduced factorization at
each generic central component identifies its limiting orientation and
multiplicity as +1. Thus the fundamental semialgebraic chain/current has

`∂W=[Y_1]−[P0]−[P1]−[P2]`.

One justification is to triangulate this compact semialgebraic family
compatibly with its strata and endpoint fibres: the oriented top simplices
cancel on interior four-faces; there are no four-dimensional singular
strata to contribute a boundary. Projection to X preserves the boundary.
Equivalently it is the integration current on the same actual oriented
trace. This constructs a specific native geometric chain, not just the
equation h²=ΣPi. It proves the Work2 cycle relation by permitted geometric
motion and retains the central degeneration. The finite triangulation is
not emitted by the runtime; effectivity of an enumerated singular certificate
remains distinct from this geometric construction. No arbitrary moving
lemma or all-cycle native-filler claim follows. The triangulation/integration
premise is source-scoped to [Ohmoto–Shiota, Theorem1.1 and Proposition4.2](https://arxiv.org/pdf/1505.03970):
the actual endpoint/stratum and orientation checks above supply the native
fundamental relative chain to which that result is applied.

## Actual marked graph, cap and push

Use the marked abelian graph from Theory328 with real torus coordinates
`(r1,gamma1,r2,gamma2)` and integer graph matrix B=`[I4;M⊗I2]`,
M=`[[1,2],[2,1]]`. Its fundamental singular chain is the explicit sum of
24 affine Freudenthal simplices of the unit four-cube, mapped by B modulo
the marked lattice. Opposite faces agree by integral translation; its
boundary is literally zero. The complex lattice is the original positive
period-matrix lattice, not a newly substituted flat metric.

The supplied class `nu_f=−dr1∧dr2` is represented by the oriented transverse
inverse image r1=r2=0. Its intersection with the graph is the actual gamma
two-torus. Since `nu_f∧dgamma1∧dgamma2` equals the complex domain orientation,
the cap has positive gamma orientation. Its fundamental chain consists of
two affine triangles. Projecting to the imaginary-period quotient gives
the native torus map B_gamma=`[[1,0],[0,1],[1,2],[2,1]]`. Its boundary again
cancels literally; its six coordinate integrals are the corresponding
2×2 minors, ending in −3. The degree4 bare push is zero; it is not this
degree2 operator.

## Explicit subdivision coherence

For an affine simplex sigma, define Sd recursively by coning Sd(∂sigma)
to its barycentre; Sd fixes zero-simplices. Define H0=0 and

`H(sigma)=Cone_b(Sd(sigma)−sigma−H(∂sigma))`.

Induction uses `∂Cone_b(c)=c−Cone_b(∂c)` for the relevant augmented-zero
chains to prove `∂H+H∂=Sd−id`. All vertices, coefficients and simplex
maps are retained exactly as rationals, including degenerate higher
simplices (legitimate singular simplices). The runtime checks this identity
and endpoint cancellations on the actual two-torus cap chain; generic
dimension1–3 instances independently stress the chain operator. The same
induction supplies the dimension4 argument without pretending those
tests formalize arbitrary singular chain theory.

This is refinement of the supplied geometric cap, not a universal literal
identity between arbitrary cap implementations. Changing the vertical
orientation, forgetting the cocycle, or replacing the degree-changing
operation by bare projection is rejected. The actual maps and alternate
class-level proof are both retained. `automatic_promotions=0`.
