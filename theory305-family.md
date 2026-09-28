# Theory305 — a reducible quartic wall produces four actual component cycles

Main-agent receiver-local draft; independent review pending. This is a
special fiber of the existing native P1 family, not a claim that the Hilbert
scheme became singular or that new cohomology classes were automatically
created. Work over C with fixed a^4=2 and i²=-1.

Join two surface4 seeds. In block j write the lower quadric
q_j=x_(j,0)²-a x_(j,1)x_(j,2), and quartics

    R_j=x_(j,3)^4, Q_j=i(x_(j,1)^4+x_(j,2)^4),
    p_j=R_j-Q_j, h_j=R_j+Q_j.

The actual family inside the smooth Fermat octic X of dimension6 is

    (q1,q2,p1+t h2,p2-t h1).                            (1)

Theory303 proved it flat over P1, with fundamental class independent of t
on this component, and saturated CI multidegree(2,2,4,4), degree64.

## The complex parameter t=i is a real geometric wall

At t=i, invertible constant row operations transform the two quartics into

    R1+i R2,          Q1-i Q2.                          (2)

Choose eta=exp(pi i/8) and lambda_j=i^j eta^-1 for j=0,...,3, so
lambda_j^4=-i. The first polynomial of (2) factors into FOUR DISTINCT
linear factors x_(1,3)-lambda_j x_(2,3). This gives four actual component
schemes

    Z_j=V(q1,q2,Q1-iQ2,x_(1,3)-lambda_j x_(2,3)) in X.   (3)

Each has multidegree(2,2,4,1), dimension3 and degree16. The coefficient
extension eta is explicit; the old rational-parameter interface did not
already cover t=i, and no change to its frozen input contract is made.

## Reducedness and multiplicity one are proved, not inferred from factoring

It remains to show that (3) is integral and the union has no hidden
multiplicity. Parametrize each quadric cone by
(x0,x1,x2)=(sqrt(a) uv,u²,v²), and similarly by (r,s) for the second block.
Their product coordinate ring is the invariant subring of C[u,v,r,s] under
the two independent sign changes (u,v)->(-u,-v), (r,s)->(-r,-s).
The quartic Q1-iQ2 pulls back to

    i(u^8+v^8)+(r^8+s^8).

This homogeneous Fermat polynomial defines a smooth surface in P3: its
four partial derivatives have no common projective zero. It is irreducible,
since two positive-degree projective surface components in P3 would meet,
and their intersection would be singular in the product equation. Its
affine quotient ring is therefore a domain. Taking invariants in
characteristic zero is exact, and the invariant polynomial has
(F)C[u,v,r,s] intersect invariants = (F)invariants (average the quotient).
Hence the corresponding two-quadric/quartic quotient D is a domain.

After eliminating x_(1,3) in (3), its coordinate ring is D[x_(2,3)], a
domain. It is a complete intersection, so the projective ideals are
saturated and there are no embedded components. In D[x_(1,3),x_(2,3)] the
four distinct linear factors are prime and none divides another. Successive
primality shows their ideal intersection equals their product. Therefore
the special fiber is reduced with exactly the four integral components
Z_j, each with multiplicity one. They meet along x_(1,3)=x_(2,3)=0, the
common integral surface Proj(D); the chosen parameter curve P1 remains smooth.
No smoothness assertion about the ambient Hilbert scheme is intended.

Consequently the flat-family identity has the stronger integral form

    [Z_t]=[Z_0]=sum_(j=0)^3 [Z_j] in CH³(X),             (4)

and degrees64=4*16. Applying any actual rational graph projector transports
(4), but does not imply that one Z_j separately equals one quarter of the
family class. Permuting components, multiplicities and integral divisibility
remain different questions. Nor are these sixfold cycles classes in the
rank175 SURFACE lattice from the integral lane.

## What this adds

This is an explicit finer algebraic generator family extracted from the
orthogonal cycle geometry, and a literal integral Chow decomposition. It
provides actual equations and component addresses for later pairing/projector
experiments. A proof that these classes enlarge an existing integral lattice
requires separate intersection and membership calculations; none is asserted
here. The companion checks exact wall row operations, factor product,
parameter/coordinate coefficient extension and the degree identity.

Automatic promotions are zero; this result is not yet independently reviewed.
