# Actual conic equations produce elliptic maps of the original curve

This is an append-only discovery after the initial Theory410 marking packet.
It supplies equations missing from that packet's general existence argument.
It does not yet identify the particular two P-marked Work2 elliptic quotients.

Write the actual compact curve as C: v^6=P(x)=x(x^2-1)(x^2-4). The certified
anti-conic equations on the double sextic have the special shape

    u^2+Q2(t,z)=0,       V=B3(t,z).

Containment in V^2+u^6=P6(t,z) gives the polynomial identity B3^2-Q2^3=P6.
Hence the following are genuine rational functions on the original curve:

    X=Q2(x,1)/v^2,       Y=B3(x,1)/v^3,
    Y^2=X^3+1.

The nonconstant rational map extends uniquely to a morphism from smooth
projective C to the smooth elliptic curve Eomega. The exact probe checks the
identity in the same degree192 coefficient field as the conic construction,
and checks that Q2 and B3 are coprime to the squarefree P. Thus at each of
the five finite branch points X has a pole of order2. At the unique point at
infinity ord(x)=-6 and ord(v)=-5; deg(Q2)=2, so X again has pole order2.
There are no other poles. Since X has pole divisor2[O] on Eomega, the map
has degree12/2=6. These equations do not depend on numerical period matching.

Differentiating the actual identity gives a particularly useful comparison:

    f^*(dX/Y) = h(x) dx/v^5,
    h = B3 Q2' - (2/3) Q2 B3'.

The quartic leading terms cancel, so deg(h)<=3. This is a literal algebraic
de Rham comparison in the primitive-six holomorphic sector, not merely a
dimension count. Under v→zeta6 v the target transforms by
(X,Y)→(zeta3^-1 X,-Y), retaining the actual deck character.

The probe evaluates twelve actual anti-conics from two common-field seeds.
Their h polynomials span the full four-dimensional space of cubics. Four
independent maps therefore induce an algebraic surjection

    Jac(C) → Eomega^4.

Its pullback on rational H1 is the complete rank-eight primitive-six sector.
No integral image index, connectedness of the entire kernel, or polarization
type of this four-factor map is asserted. In particular independent maps to
isomorphic elliptic curves need not supply a primitive integral basis.

Pair any one of these explicit degree6 maps with the already verified
degree8 map C→Eplus. The pullbacks of their holomorphic differentials lie in
disjoint primitive-six and even-character sectors. The resulting actual
formula C→Eplus×Eomega induces a surjection on Jacobians and rational H1
rank4. Thus explicit equations for a map to the compiler product are now
available on the fixed fibre, subject to the pinned compiler normalization.

What remains is specific and smaller: compare the integral Betti matrices
of these maps with the original twenty-cycle marking and P, normalize the
chosen Eomega equation against the compiler convention, and compute the
combined integral cup/polarization matrix. Those comparisons decide whether
the particular Work2 quotient is realized without multiplication by an
isogeny. Family transport, puncture avoidance, higher-dimensional cochains,
and the exceptional CM15/CM19 switch targets remain independent obligations.

The frozen earlier packet's phrase 'Eomega equations remain uncomputed' is
superseded for these maps. It remains meaningful only for the specifically
P-marked elliptic components, whose integral identification has not been
computed. The earlier evidence is preserved, not retrospectively rewritten.
