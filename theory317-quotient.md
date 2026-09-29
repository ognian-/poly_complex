# Theory317 — invariant Laurent primitives and the overlap-period obstruction

Theory316's Euler argument covers polynomial forms on a linear affine space.
It does not automatically cover a localization or a punctured chart. Here is
an explicit extension and its exact missing global datum.

Let T=(G_m)^n over a characteristic-zero field and L a full-rank sublattice of
its character lattice Z^n. The isogeny to the quotient torus has pullback
character lattice L. Write a finite invariant Laurent one-form as

    alpha=sum_(m in L) z^m sum_j a_(m,j) dlog z_j.

It is closed iff m_i a_(m,j)=m_j a_(m,i) for every m,i,j, since Laurent
monomials are linearly independent and d(z^m)=z^m sum m_j dlog z_j.
For m!=0 this says a_m=c_m m. Its primitive is c_m z^m. For m=0 it gives
no condition: a_0 is an arbitrary constant logarithmic covector. Therefore

    alpha=d(sum_(m!=0)c_m z^m)+sum_j a_(0,j) dlog z_j.  (1)

This decomposition is unique up to an additive constant in the primitive.
It is invariant, and the exact part descends to the quotient because m lies
in L. A closed invariant Laurent one-form has a Laurent primitive precisely
when a_0=0. Over C this is also the criterion for a globally single-valued
holomorphic primitive: integrating around the coordinate circle gives
2*pi*i*a_(0,j), and all those periods must vanish. This implication is not
an arbitrary Hodge algebraicity or global quotient-smoothness theorem.

## Coordinate and finite-cover transport

Let B have columns a Z-basis of L and set w_k=z^(B_column_k). If m=B r then
the descended monomial is w^r. Since dlog w=B^t dlog z, the covector becomes
b_m=B^-1 a_m. In particular the period/residue coordinate changes by B^-1;
it is not a coordinate-free list of the same numbers. The finite cover degree
is |det B|. In dimension1 with w=z^d, dz/z=(1/d)dw/w: division by d is
required over rational/complex coefficients. It cannot silently be used
in an integral logarithmic lattice or in characteristic dividing d.

For the diagonal mu2 action on (C*)², use B=[[1,0],[1,2]], so w1=xy,w2=y².
Then dlog x=dlog w1-(1/2)dlog w2. It is invariant and descends, but has no
global holomorphic primitive. By contrast d(xy+y²) descends with primitive
w1+w2. These have the same basic overlap domains but different period data.

## The overlap is an actual higher incidence

Choose simply connected logarithm patches. Locally the primitive of dlog z
is Log_i z, and on an overlap Log_j-Log_i=2*pi*i*n_ij with integer locally
constant n_ij. Triple sums vanish where all branches coexist. A global
primitive exists precisely when these constant differences admit a compatible
zero-cochain correction. Winding around the puncture prevents that correction
for dlog z. Thus cocycle consistency is not the same as cocycle triviality.
The obstruction belongs to the gluing of the chosen analytic functions, not
to failure of the ordinary cellular boundary square.

This is a concrete local-to-global RDIC adapter: local expression/EML branches,
factorized monomials, overlap occurrences, and a retained period covector.
The executable receiver uses two variables, a literal integral basis B and
finite rational Laurent terms; the argument above proves every finite n and
does not rely on those enumeration bounds.
