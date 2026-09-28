# Theory314 — independent review of the degree-two non-Tate producer

Verdict: **PASS with the stated receiver and branch scope**. No blocking
mathematical gap was found. This review reconstructs the new degree-two
map, its kernel classification, the Hodge-rank bound and the native Gram
normalization. It does not promote the claim by agreement or test counts.
`automatic_promotions=0`; the parent owns authoritative integration.

The reviewer previously constructed the separate Work2 geometry lane, not
this Hodge producer. Read-only inspection covered the new proof, code,
tests and JSON, and necessary inherited inputs from Theory297/298/312/313.
The companion records the exact checked bytes. No Hodge files were edited.
Those pins precede the parent's announced editorial correction below;
preserve them as the actual review target, not as a claim that later bytes
were already read. The external recognition paper contributes no theorem
needed for this proof; its existing digest was checked, but its large
supplementary computations were not independently validated.

## 1. Literal quotient, extension and differential

For y^2=X(X^2+A X+B), independently set

    z=X+A+B/X,  Y=y(1-B/X^2).

Expansion gives the target equation Y^2=z(z^2-2A z+A^2-4B), with residual
equal to (1-B/X^2)^2 times the source residual. The target discriminant is
exactly256 B(A^2-4B)^2. The stated new branches have B and A^2-4B nonzero.
The involution (X,y)->(B/X,-B y/X^2) preserves the two target functions and
squares to the identity. It is nontrivial on the source function field.
Conversely X satisfies X^2+(A-z)X+B=0 and y is recovered generically from
Y and X. Therefore the map has degree exactly2, not merely degree at most2.

At the two kernel points, O and (0,0), the target functions have pole
orders2,3. Smoothness gives X order2 in the local parameter y at(0,0).
Both map to target infinity. The smooth proper-curve extension argument
covers every other apparent affine denominator: there is no demand that
these rational expressions be a globally basepoint-free coordinate tuple.
Origin preservation on the cubic gives a genuine elliptic isogeny. The
subsequent quartic adapter need not preserve a prescribed quartic origin;
its graph and H1 pullback are the data used later.

Direct differentiation gives dz/Y=dX/y. Independently checking the inverse
x0=R+q^2, y0=sqrt(2)q x0 proves the cubic/quartic birational equivalence.
Its differential is dq/R=dx0/(sqrt(2)y0). The normalization
z=k(x0+1), Y=k*l*y0, l^2=k, therefore gives

    b_s^*(dq/R)=(l/h) dx/y=(l*r_c/h) dX_J/Y_J.

This is nonzero. The maps between genus-one smooth curves are unramified
by Riemann--Hurwitz, so composing with the inherited degree16 curve maps
gives degree32 and retains total ramification40. Nothing here identifies
the inherited degree16 maps as etale.

## 2. The degree-two locus is genuinely exhaustive in its stated domain

Every degree-two map between complex genus-one curves becomes an isogeny
after translating the target origin. Its kernel then has one nonidentity
2-torsion point. On J_u that point is one of the three cubic roots. Thus
testing root0 and the two roots e of e^2+8e+8(1+u)=0 exhausts kernels.

Rather than importing the producer's c6 factor, I formed c6 from the
Weierstrass b-invariants of the quotient cubic. For a=-2A and b=A^2-4B,
c6=-(4a)^3+36(4a)(2b). This gives

    root0: c6=16384(9u+7),
    root e: c6=64(3e+8)(63e^2+240e-64).

For a smooth complex elliptic curve c6=0 is equivalent to j1728. This use
of j classifies possible quotient targets; it does not construct the new
maps. The maps were already supplied and checked independently above.

The resultant with the nonzero-root equation, using this full c6 rather
than its primitive factor, is

    2097152(9u-7)(3969u^2+1026u-4991).

The scalar differs from the producer's512 because c6 includes its64
factor and the root equation has degree2; the zero locus agrees exactly.
Including root0 gives the claimed four distinct smooth u values. The
polynomial is squarefree and coprime to u^2-1, so no singular normalized
fibre is being counted as an isogeny target.

Eliminating u independently through v(u^2-1)=4u^2 gives

    new factor: -16(512v^2+2287232v-24910081),
    full locus: -256(8v+49)^2(512v^2+2287232v-24910081).

This recovers the two new base squares and exposes the old-base collision.
Both new branches have source j287496, so no degree-one map to E_i exists.
Their degree2 is minimal for the specified normalized elliptic factors.

Nonblocking wording correction: the phrase "two old square values" should
read "the two old u branches with their common square value -49/8". The
new formulas and the degree-two classification are unaffected. Different
choices of c, hence u, are labelled adapters; no claim is made that every
fourth-root choice on one base fibre has the same degree-two formula.

## 3. Both channels and native normalization

The inherited geometric inputs, read because this proof uses them, are:
the actual Theta_N with adjoint square2048 and self-pairing4096; the
degree16 orthogonal two-channel trace matrix; the actual multiplicity deck
matrix M=[[0,1],[-1,0]]; and the resolved degree64 native comparison with
nonzero-character exceptional exclusion. Theory297 gives the explicit
resolution and exclusion. Theory298, lines339–343, supplies equal source
and target rank and hence surjectivity onto that invariant receiver;
degree64 alone would not have implied that surjectivity.

Applying the same b_s to both channels gives

    e_i,* e_j^*=b_s,* (16 delta_ij) b_s^*=32 delta_ij.

The rational H1 map of the degree-two isogeny is invertible, so it changes
the elliptic identification and pairing scale, not the multiplicity deck
action. In particular the separate plus channel is still not deck-stable.
The surface characters2222 and6666 still have nonzero first two entries,
so the exceptional exclusion is unchanged by this curve-side isogeny.

For an independent smaller K calculation, use the8-dimensional space
Q^2 tensor Q^2 tensor N, with

    Ks=M tensor I tensor M,  Kt=I tensor M tensor M,
    P=(I+Ks)(I+Kt)/4.

These are commuting involutions on this receiver; this is not a claim
that the actual geometric group K has order4. Exact arithmetic gives
rank(P)=2, and rank8 after restoring both elliptic H1 factors. If J_++
inserts a fixed plus/plus channel, then J_++^t P J_++=I/4. The other three
channel insertions give respectively g, g and -1 times its projection.
This verifies the complete overcount control without using the producer's
chosen32-dimensional L matrix.

There is a direct pairing argument for the same factor. The unaveraged
cycle has square32^2*4096. Each nonidentity term in the effective K average
pairs the seed against an orthogonal channel in at least one curve.
Consequently averaging divides its norm by4, giving1048576. The resolved
degree64 pullback identity then divides the native pairing by64:

    C^2=1048576/64=16384,  C.g^*C=0,
    Gram(C,g^*C)=16384 I_2.

The zero mixed pairing follows from the inherited Theta_N/g pairing and
the same channel-orthogonality argument. The cup-dual multiplier1/16384
and orthonormal multiplier1/128 are therefore correct. Replacing64 by a
curve or surface-map degree would fail this independent reconstruction.

## 4. Precisely what the rational span claim says

For each of the two surface characters, the surviving elliptic H1 factors
contribute dimensions1,2,1 in consecutive Hodge degrees. Adding the types
(2,0),(0,2) of N yields receiver Hodge numbers(1,2,2,2,1). Thus the
complex (2,2) space has dimension2. The actual two algebraic cycle classes
have nondegenerate rational Gram matrix, so they are independent and their
complex span is all that (2,2) space. Equivalently they exhaust

    R_Q intersect H^(2,2)

inside this named rank8 rational receiver at each declared labelled pair
of new loci. It does not identify the whole native H4 Hodge space, nor does
it assert that the generic h22 directions are rational away from these
loci. The cycle operations have Q coefficients on complex varieties;
"rational" here is not a claim that the cycles are defined over Q or that
individual labelled generators descend to the unlabelled parameter base.

The surface N projector kills surface divisors by Hodge type and surface
H0,H4 by nontrivial character. The varying curve projectors remain
orthogonal to the fixed ones even after a special isogeny. Therefore this
really supplies the claimed non-divisor-product special span in the4072
complement, without changing the uniform10635 receiver or adding ranks
across distinct fibres. The four channel pairs and g translates span two
classes, not eight, and their relations are cohomological rather than
asserted Chow equalities.

## 5. Checks and retained limits

A fresh script importing only SymPy and ordinary Python support modules
reconstructed the map identities, kernel c6/resultants, both quadratic
branches and their smoothness, quartic inverse/differential,8-dimensional
multiplicity projector, all channel relations and Hodge numbers. It did
not import the Theory314 Hodge producer. All16 recorded dependency,
artifact and source digests matched at review time. Separately, all nine
producer tests pass; their successful execution corroborates rather than
replaces the arguments above. The mpmath deprecation warning has no
mathematical role. No formal/kernel-checked Hodge proof is asserted.

No additional source hypothesis, modular height bound or missing producer
is needed for this bounded degree-two result. Larger isogeny degrees,
other surface orbits, all rational Hodge loci, integral saturation, absolute
native periods, individual generator descent and broad benchmark discharge
remain open. Geometry wording was also checked: it already says every
TOP flag contains v, so no frozen geometry receipt was changed.
