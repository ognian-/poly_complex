# Theory430: original CM3 polarization and the DGR surface

Candidate receiver-local derivation, awaiting independent review. This uses the
chosen CM3 complex structure of Theory430, not the old real metric as a Hodge
structure. No automatic promotion, native constructor, or formal proof follows.

Put O=Z[omega], omega=(1+sqrt(-3))/2. The exact unimodular matrix V in
`cm-carrier-probe-output-v1.json` identifies the original rank-four lattice,
with its new complex structure, with O^2. In these coordinates its Riemann
form is

    E = [[0,3,2,1],[-3,0,1,2],[-2,-1,0,3],[-1,-2,-3,0]].

With E(z,w)=Im(conjugate(z)^t H w)/Im(omega), the corresponding Hermitian
matrix is H=[[3,sqrt(-3)],[-sqrt(-3),3]]. It has determinant 6 and eigenvalues
3 +/- sqrt(3), hence is positive. Its type is (1,6), as previously checked.
For u,v in O, H[(u,v)] is a positive integral multiple of 3 unless u=v=0:
the diagonal terms are 3(N(u)+N(v)), and
Tr(sqrt(-3)*conjugate(u)*v) is divisible by 3. The minimum is 3, attained at
(1,0). This divisibility proof supplies a global minimum, not a box search.

There is only one positive definite rank-two O-Hermitian form of determinant
6 and minimum at least 3, up to GL(2,O). Here is an elementary reduction
argument. A shortest vector is primitive, since division by a nonunit strictly
reduces its norm. The Euclidean ring O is a PID, so extend it to a basis.
Write the resulting matrix [[a,b],[conjugate(b),c]], with a the minimum and
c >= a. Changing the second basis vector by a multiple of the first reduces
b modulo aO. The hexagonal lattice O has covering radius 1/sqrt(3), so
N(b) <= a^2/3. Consequently 6=ac-N(b) >= 2a^2/3, and a<=3.
The assumption a>=3 forces a=3. Now N(b)<=3 and
3c=6+N(b), with c>=3, force c=3 and N(b)=3. Every Eisenstein integer of norm
3 is a unit multiple of sqrt(-3); rescale one basis vector by that unit.
This gives H (the sign can be changed by a unit).

The primary source is Michael Semmel and Duco van Straten, *An abelian surface
with (1,6)-polarization*, Nonlinearity 26 (2013), 2973–2992,
doi:10.1088/0951-7715/26/11/2973, arXiv:1211.6200v2. The pinned author PDF is
recorded in `source-cache-additions-v1.json`. Sections 6–7, especially printed
pages 2983–2986, give a smooth degree-12 embedded surface A_c in P^5 for
parameters outside its discriminant, identify A_c with E(j=0)^2 for a=0,
and identify the hyperplane class as a (1,6)-polarization. The ideal is
displayed in Appendix C (four cubics and six quartics). Its divisor has
geometric genus 4 and one ordinary triple point, of delta-invariant 3.

Transport that source polarization to O^2. Its determinant is 6. A primitive
O-vector defines an embedded elliptic curve in E^2, and the value of the
Hermitian form is the degree of the restricted hyperplane line bundle. Since
this line bundle embeds that elliptic curve, its degree is at least 3.
Thus the preceding reduction applies: the source polarization is equivalent
to our H. We obtain an **abstract isomorphism of polarized abelian surfaces**
between the chosen original CM3 carrier and a smooth a=0 DGR compactification.
For actual ample line bundles rather than their polarization homomorphisms,
the remaining Pic^0 difference can be removed by a translation, because the
polarization isogeny surjects onto Pic^0 over C.

Consequences within this scope: our chosen polarization is very ample and has
h^0(L)=6, L^2=12 and h^0(2L)=24. The multiplication domain Sym^2 H^0(L) has
dimension 21, so at least three degree-two sections are absent from products
of degree-one sections. The source constructs three such additional functions
and uses them to extend its Hamiltonian fields. This is a concrete warning
for an equation compiler that assumes degree-one sections generate all degree
two sections. It is also a literature-controlled route to explicit projective
equations for our compact carrier.

The argument does **not** construct the explicit DGR-to-original marking or
coordinate change, select a rational field of definition for that change, or
identify the DGR divisor complement with the original 81-punctured surface.
It does not identify DGR dynamics with RDIC or the history Turing machine.
Those are separate questions. The source itself leaves an explicit product
splitting interesting to find. Next work should transcribe and check one
smooth Appendix-C ideal, construct its two elliptic projections and literal
integral H1 comparison, and retain the three missing quadratic sections.
The deformation a != 0 is a separate non-isotrivial candidate, not covered by
the CM3 identification. The source's general theorem and explicit equations
are established literature, not a novelty claim for this repository.
