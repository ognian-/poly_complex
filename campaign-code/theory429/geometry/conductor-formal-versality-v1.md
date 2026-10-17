# The local conductor deformation functor

This is an advisory proof for the fixed ambient polynomial algebra
A=Q[r,v,u,s] and its actual module B=Q[r,t], with v=t^m, u=rt,
s=t^(m+1), m=2 or3. It does not concern the global nonnormal image W.

For a local Artin Q-algebra R with maximal ideal m_R, let A0,B0,C0 be
polynomials of t-degree less than m over m_R R[r,v]. Put
C_R=R[r,v,t]/(t^m-v+C0). Make it an A⊗R-module by letting u act as
rt+A0 and s act as vt+B0. This is finite free of rankm over R[r,v], hence
R-flat; all actions commute. The two monic equations in u,s give the actual
finite-free Koszul resolution. There is no constraint on the coefficients.

The infinitesimal coefficient map is (-A0,-B0,C0) onto
Ext1_A(B,B)=B^3/B(-r,-t^m,m t^(m-1)), as proved and explicitly differentiated
in Theory428. Reducing polynomials to t-degree<m over Q[r,v] loses no tangent
class. This is more than three scalar parameters: the parameter space consists
of arbitrary such polynomial coefficients. Each individual Artin deformation
uses only finitely many coefficients at each of finitely many steps.

Here is the missing versality argument. Induct on the powers of the maximal
ideal of R. Assume an R/m_R^n deformation is represented by the companion
family, together with an isomorphism. Lift its coefficient polynomials
arbitrarily to R/m_R^(n+1). The companion construction is flat without further
equations, so it supplies one lift. The given deformation supplies another.
With the chosen identification downstairs, their difference is a class of
Ext1_A(B,B)⊗(m_R^n/m_R^(n+1)); this is the standard square-zero torsor
classification of module lifts. The displayed surjective tangent map changes
our lifted coefficients by exactly any prescribed difference class. The two
lifts therefore become isomorphic. This proves that every Artin deformation
is represented by this unrestricted coefficient family. The argument does not
assume uniqueness of parameters or absence of automorphisms.

Now given a small extension R'→R and any deformation over R, first represent
it by coefficients as above, then lift those coefficients arbitrarily to R'.
The same monic companion construction gives a flat lift. Thus the local module
deformation functor is formally smooth. Its nonzero Ext2 is an obstruction
space with a zero actual obstruction map on this functor; Ext2 itself is not
set to zero. This strengthens the earlier statement that every individual
first tangent integrates. The new ingredient is simultaneous unconstrained
coefficients plus induction matching every Artin deformation.

The proof uses the ordinary module deformation groupoid over a fixed A and a
specified special-fibre identification. It does not identify a deformation
functor with extra determinant, support, trace, polarization, algebra-structure,
or global gluing constraints. Those constraints can reintroduce obstructions.
In particular no global semiregularity conclusion or dimension16 closure follows.
