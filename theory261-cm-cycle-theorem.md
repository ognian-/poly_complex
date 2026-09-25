# Theory261 — explicit rational cycles on every power of a CM elliptic curve

This is a native constructive proof of a classical special case, not a new
proof of the unrestricted Hodge conjecture and not an application of a
fourfold theorem to an octic. Its purpose is to supply genuine geometric
inputs for the stabilizer and object-addressed search receivers.

Fix E=C/(Z+iZ), origin O, and the oriented integral basis a=dx,b=dy of H^1.
An algebraic model is y^2=x^3-x, with multiplication by i given by
(x,y) -> (-x,i y). The substitution respects the equation. Its graph is
therefore algebraic. On E^n write a_j,b_j for the factor bases.

Let H_j be the pullback of [O]. For j<k let Delta_(jk) and Gamma_(jk)
be the pullbacks of the diagonal and graph of multiplication by i from E^2.
These define n^2 integral divisor combinations:

\[
 H_j,\qquad C_{jk}=H_j+H_k-\Delta_{jk},\qquad
 D_{jk}=\Gamma_{jk}-H_j-H_k.
\]

Their cohomology classes, with the above orientation, are respectively

\[
 a_jb_j,\qquad a_jb_k-b_ja_k,\qquad a_ja_k+b_jb_k.
\]

For example the graph's Poincare dual is
(a_k+b_j)(b_k-a_j)=a_jb_j+a_kb_k+a_ja_k+b_jb_k;
the analogous difference forms give the diagonal. These are actual Chow
divisors, not formal Hodge labels.

## All-powers generation theorem

For every n and 0<=p<=n, products of p of these n^2 divisors span all
rational Hodge classes in H^(2p)(E^n,Q). Consequently the rational cycle
class map is surjective onto the Hodge classes on every E^n.

Proof. Put z_j=a_j+i b_j and bar z_j=a_j-i b_j. The H_j span the
diagonal z_j bar z_j terms after scalar extension. For j<k, C_(jk) and
D_(jk) span the two mixed terms z_j bar z_k and z_k bar z_j over C:

\[
 z_j\bar z_k=D_{jk}-i C_{jk},\qquad
 z_k\bar z_j=-D_{jk}-i C_{jk}.
\]

Thus the complexified algebraic divisor span is all H^(1,1), of dimension
n^2. Every basis monomial z_(i_1)...z_(i_p) bar z_(j_1)...bar z_(j_p)
of H^(p,p) is, up to its exterior sign, a product of p such mixed terms.
Hence the image V_Q of rational divisor products has complexification
H^(p,p). Its dimension is binomial(n,p)^2, the maximum possible dimension
of H^(2p)(E^n,Q) intersect H^(p,p). The rational subspaces coincide.
All products used are intersections of specified algebraic divisors, so a
rational linear preimage is an actual CH^p class. This proof establishes
spanning, not injectivity of the Chow cycle map or effectivity of every
representative. End proof.

The dimension argument is descent for rational vector spaces, not an assertion
that the displayed z-monomials individually have rational coordinates.
It does not require identifying integral cycle saturation.

## Native bounded synthesis and independent checks

[The receiver](apoly/theory261_cm_cycles.py) works for 1<=n<=4, all p in
range, on the exact exterior basis. The derivation J(a_j)=b_j,
J(b_j)=-a_j acts on degree 2p with kernel exactly H^(p,p), since its
complex eigenvalue on H^(r,s) is a nonzero multiple of r-s unless r=s.
The receiver constructs divisor-product columns, verifies J annihilates
them and that their rank equals dim ker J=binomial(n,p)^2, then solves
the rational linear system for the supplied class. A nonzero J response
is an exact non-Hodge obstruction for that class. A foreign carrier such
as the Fermat octic, floating coordinates or an unspecified identification
is rejected, not coerced to this example.

For E^2 the ordered divisor Gram of H_1,H_2,Delta,Gamma_i is

\[
 \begin{pmatrix}0&1&1&1\\1&0&1&1\\1&1&0&2\\1&1&2&0\end{pmatrix}.
\]

The diagonal/graph intersection consists of O and (0,0), each transverse
because 1-i has nonzero tangent action. Their primitive combinations C,D
have Gram diag(-2,-2). The determinant -4 of the full Gram is not, by
itself, a theorem of ambient integral saturation.

## Stabilizer comparison and limits

For the two separate norm-one tori acting on H^1(E) factors, the primitive
diagonal has nonzero weights (1,-1) and (-1,1). Their common stabilizer is
the diagonal torus. Both weight components are nonzero by the displayed
cohomology formula. This is an actual algebraic-cycle calibration of the
character-kernel constructor. Scaling this cycle by two preserves that
stabilizer; replacing its characters by their doubles leaves a mu_2 residual.

The all-n elementary proof above is retained as an alternative to an imported
Tannakian argument. Neither one constructs a nonsplit octic cycle, a
semiregular replacement, an integral Hodge basis or a general CM-fourfold
cycle algorithm. Automatic promotions remain zero.
