# Theory428: the entire persistent ten-dimensional octic sector

Advisory mathematical proof, pending root and independent review. All dimensions
below are dimensions of rational marked classes in the **actual 36-dimensional
span of the 64 Theory427 central cycle presentations**. They are not dimensions
of all Hodge classes of an arbitrary octic. All constructions are in characteristic
zero on a sufficiently small smooth complex parameter neighbourhood of the
Fermat point; finite base changes and rational correspondence denominators are
retained. No assertion of rational coefficient-field descent is made.

## 1. Exact finite computations and the all-order statement

Write the native fourfold as

    x0^8+x1^8-x2^8+x3^8+x4^8-x5^8+s*x0^4*x1^4+t*x3^4*x4^4=0.

The code `probe_octic_higher_jets_v1.py` starts from every full primitive
Jacobian polynomial in Theory427, including the holomorphic-volume factor.
For pole order h=1,2 it expands the genuine residues after varying s,t. The
coefficient of s^i t^j is

    (-1)^(i+j) binomial(h+i+j-1,i+j) binomial(i+j,i).

Fermat reduction uses

    x^b/F^ell = (b_r-7)/(8*epsilon_r*(ell-1))
                    * x^(b-8e_r)/F^(ell-1)

in primitive cohomology. A remainder exponent 7 gives zero. These are identities
of residue classes, rather than a numerical continuation of period values.
At the central Fermat fibre, the standard numerator monomials with all
exponents at most six in degrees two and ten give respectively the Jacobian
bases for F4 and F3/F4. Their residue lifts therefore form a basis of F3.
On the smooth family F3 is a holomorphic vector bundle of constant rank;
the determinant of these lifted sections is nonzero at the central fibre.
After shrinking the neighbourhood they remain a local frame. Consequently
testing precisely these numerator monomials loses no Hodge equation; excluded
nonstandard monomials are not additional independent local tests.
The full rational coefficient kernel contains the 28 relations among the 64
presentations. The first-order kernel has class dimension 22. On each of the
precise Theory294 curved branches k=1 and k=2 the cubic jet cuts it to dimension
12. Orders four through seven give the same kernel.

Finite agreement is not used to infer convergence or algebraicity. For all
orders, write i=i0+2u,j=j0+2v with i0,j0 in {0,1}. Fix a class monomial p and
residue test monomial m. The reduction counts are

    r_a = floor((m_a+increment_a)/8).

At base parity require h+i0+j0-sum(r_a)=3. Apart from common factorials,
each reduced coefficient is a fixed rational multiple of

    product_a ((7-p_a)/8)_(r_a)
    * product_{a=0,1} ((7-p_a)/8+r_a)_u
    * product_{a=3,4} ((7-p_a)/8+r_a)_v.

The program groups by (h,m,i0,j0, the two unordered shifted numerator pairs).
Vanishing of every finite grouped coefficient forces vanishing at every u,v.
The grouped matrix has rational rank 26 and exactly the same coefficient
kernel as the independently generated two-variable jets: its class kernel is
ten-dimensional. Thus these ten classes stay Hodge on the full smooth local
two-parameter family. Conversely the finite jet rank bounds that kernel by ten.

The old two-dimensional V_k is algebraic along its Theory294 branch, with
Theory296 relative existence and Theory422 moving equations already supplied.
Its coefficient vectors increase the constant coefficient-kernel rank from
38 to 40 for both k=1,2. Therefore the Hodge classes in the given 36-dimensional
span on either exact branch are precisely

    constant ten-dimensional space direct_sum V_k.

Ten of the twenty extra tangent directions are obstructed at order three; the
other ten persist on the whole parameter surface. This classifies the whole
specified span, without reopening the already proved rank-two existence.

## 2. The actual domination and a six-dimensional exceptional sector

Use the Theory295 degree-64 rational map from

    Y=C_s x C_t x T8,
    C_s: z^8=x^8+y^8+s*x^4*y^4,
    T8: A^8+B^8-C^8-D^8=0,

given by [Awx:Awy:Czw:Bzu:Bzv:Dzw]. Resolve its graph by a sequence
of blow-ups of smooth centres, q:Ytilde->Y, p:Ytilde->X. The map p is
generically finite of degree 64. All maps used here are actual algebraic maps.

The group (mu8)^4/diagonal acting on T8 acts equivariantly through the
target. For the Fermat character alpha=(p0+1,...,p5+1), the surface character is

    beta=(alpha0+alpha1,alpha3+alpha4,alpha2,alpha5) mod 8.

The ten surviving character lines are listed literally in
`octic-constant-geometry-output-v1.json`. Six have beta=(0,0,6,2),
(0,0,4,4), or (0,0,2,6). None of these nontrivial characters occurs in
H*(T8): the primitive middle characters have every entry nonzero, whereas
H0,H4 and the ambient middle class have trivial character, and H1=H3=0.
The surface group still acts on the entire deformed family, so this exclusion
is not confined to the Fermat fibre. Rational character projectors are obtained
by summing the Galois orbits; the selected sectors are Galois stable.

It follows that q_*p^*delta=0 for every rational class in this six-dimensional
Hodge sector. The blow-up cohomology decomposition then places p^*delta in the
exceptional summands. In degree four those summands are H2(Z)(-1) and
H0(Z)(-2) for smooth centres Z of dimension at most two. The (2,2) part of
H2(Z)(-1) consists of divisor classes on Z by Lefschetz (1,1); the H0 part
is algebraic as well. Thus p^*delta is algebraic, and

    delta=(1/64) p_*p^*delta

is algebraic. The argument requires rational Hodge classes: an individual
complex eigenvector need not itself be a rational class. It gives existence of
cycles supported through the exceptional construction, not a printed list of
native polynomial ideals or a new effective degree bound.

## 3. Four non-Tate characters and matching elliptic quotient maps

The other four constant lines have beta=(2,2,2,2) or (6,6,6,6). For both
curve factors their Fermat characters belong exactly to

    (1,5,2), (5,1,2), (3,7,6), (7,3,6).

These characters are matched by actual algebraic elliptic quotients, not by
dimension counting. On C_s with y=1 set

    W=z^2/x, V_+=x^2+x^-2, V_-=x^2-x^-2.

Then

    V_+^2=W^4+2-s,      V_-^2=W^4-2-s,
    pullback(dW/V_+)=(x^4-1)dx/z^6,
    pullback(dW/V_-)=(x^4+1)dx/z^6.

Each map has degree eight: x is one of four roots of the quadratic equation
in x^2 obtained from V, and z is one of two roots of z^2=Wx. The two pulled
back forms are independent, with coefficient determinant -2. Together with
their conjugates they give exactly the four stated central character lines.
The subgroup x->i*x,z->zeta8*z persists for all s, and its corresponding
rank-four rational sub-local-system is precisely the sum of these quotient
images. Equivalently, the images are flat algebraic correspondence images;
central equality and equal rank extend over the smooth neighbourhood.

For s unequal to +/-2 the quotients are smooth genus-one curves. After choosing
fourth roots of 2-s and -2-s they become fixed elliptic curves with j=1728.
Retain this finite base change. The same construction holds for C_t.

The finite map T8->T4 given by coordinate squares has degree eight and pulls
the primitive quartic characters (1,1,1,1),(3,3,3,3) to the required beta.
The Fermat quartic surface T4 is dominated with generic degree four by
C4 x C4, via [wx:wy:zu:zv], where each C4 has z^4=x^4+y^4.
Its three degree-two elliptic quotient maps, in the affine chart, are

    (X,Y)=(z,x^2), (x,z^2), (z/x,1/x^2).

Their equations are Y^2=X^4-1, Y^2=X^4+1, Y^2=X^4-1 and their differentials
pull back to x*dx/z^3, dx/z^2, -dx/z^3. These form the complete holomorphic
basis of C4. Consequently Jac(C4) is isogenous to a product of three
elliptic curves with CM by Q(i). This conclusion follows from the actual
maps and differential ranks, without needing a classification of CM surfaces.

The Hodge ring of a power of one CM elliptic curve is generated by divisors:
over Q(i), split H1 into its two weight characters. Every invariant exterior
monomial has equally many of each and is a product of balanced degree-two
monomials. Descent says that the rational invariant space is generated by
rational degree-two Hodge classes; Lefschetz (1,1) makes these algebraic.
Pullback and norm for the finite curve maps, the resolved surface domination,
and the inverse isogenies as rational correspondences therefore make every
rational Hodge class in the indicated curve/curve/surface factor algebraic.

For one of our four native classes delta, q_*p^*delta lies in exactly this
factor by the explicit character calculation. Lift its algebraic representative
by q^*. The difference from p^*delta is exceptional and algebraic by Section2.
Pushing forward and dividing by64 proves delta algebraic on the native octic.
This proves algebraicity of the remaining four constant classes, hence of all
ten and of the full twelve-dimensional curved-branch sector above.

## 4. Rejected shortcut and remaining effectivity

The genuine fixed genus-three quotient H^2=Z^8+1 supplied by the analytic
lane has an endomorphism-span dimension suggesting ten. It does not match
these ten marked characters: its curve pullback sector has the other exponent
equal to four, unlike the four-character sector used here. The dimensional
coincidence is not a correspondence comparison and was rejected. The elliptic
maps above replace that missing comparison.

The proof constructs rational algebraic correspondences and proves existence
for the new classes. It does not yet expand native ideals for those classes,
certify a minimal degree or multiplicity budget, produce a field-of-definition
descent certificate, identify original24/Pham integral markings, or identify
cycles in Chow rather than cohomology. Those are persistent successor tasks.
The completed Theory422 rank-two moving equation recipe and bounds remain
completed operands. No Hodge conjecture beyond the explicitly specified
36-dimensional span is claimed.
