# Theory310 — independent review of the fixed genus-three cycle producer

Reviewer: the metric/lattice-gluing lane, distinct from the Hodge producer.
Read the complete Theory310 Hodge proof, code, and tests, and the relevant
inherited resolved degree64 transport and rank32 geometry in
Theory297–299. No source/corpus intake or atlas mutation was performed.
`automatic_promotions=0`.

Adjudication: **accepted at the stated receiver-local written-proof and
exact-computation authority**. No blocking mathematical defect found.
The review checked the actual quotient maps, resolved graph receiver,
deck adapter, and nonzero spanning argument; finite rank agreement alone
was not used as a cycle producer.

## Actual maps and their domains

The equation completing the square gives the degree4 map to
`H:V²=1-U⁸` exactly. The weighted-projective coordinate functions have no
common zero: y=z=0 would force x=0 on the source curve. For a generic H
point, y/z is fixed and x/z has four fourth-root choices. The swapped
map has the same proof. The genus3 compact curve is smooth: the eight
finite branch points are simple, and its two infinity points are smooth.
This establishes actual morphisms and degree, not a Hodge-rank match.

The phase/separation argument for the four native curve channels is
sound. The first genus3 channel is tau_x-fixed while the second has no
tau_x-invariant H1; the two extra elliptic channels are also nontrivial
under tau_x. Tau_y separates the second genus3 channel from the extras.
Finally swapping x,y acts with opposite signs on the two extras. These
polarization-preserving actions give pairwise orthogonality. The map
degrees4,4,8,8 then normalize the H1 projector. The proof correctly
avoids claiming Chow idempotence from this degree-one cohomology result.

For `chi=[xw:zv:yw:zu]`, all common zeros are exactly z=w=0. Each such
point has x,y,u,v units, so the base ideal is exactly(z,w), not merely an
ideal with that radical. On a blowup chart w=tz, the divided map is
`[xt:v:yt:u]`; u and v are units, so no infinitely-near base point remains.
The other chart is symmetric. Thus the64 ordinary point blowups really
resolve the map. The generic eight-root reconstruction on
`A⁸-C⁸ != 0` verifies degree8 independently of the later native degree64.

Common phases in the first and second curve pairs fix each base point,
and hence each exceptional divisor class. Their exceptional H2 character
is trivial. The pair-character4 sector therefore has no exceptional
correction, legitimizing the resolved push-pull identity on exactly the
named sector. This is the essential graph-theoretic step; an arbitrary
unresolved rational-map degree argument would not suffice.

## Independent reconstruction of the graph character receiver

For a surface character beta=(a,b,c,d), pullback of the actual monomials
`[xw:zv:yw:zu]` induces the two curve characters

    (a,c,b+d),  (d,b,a+c)  modulo8.                    (1)

On the AC/BD crossed sector these become `(a,c,4)` and `(d,b,4)`.
Independently enumerating all nonzero surface characters from scratch
gave exactly36 such pairs, bijectively equal to the full Cartesian square
of the six curve characters with third exponent4. No Theory310 producer
helper was imported in this check.

The actual map `q:(U,V)=(y/x,z⁴/x⁴)` has degree4 and is the quotient by
z->i z. Its H1 image is precisely this third-exponent4 subspace: among
nonzero primitive curve characters, invariance under that order4 action
forces the third exponent to be4. Thus after the resolved graph's
injectivity is proved, the degree16 product trace is injective on the
entire graph image. Every selected surface character line has a nonzero
coefficient in the resulting HxH correspondence. Dimension36 is a check
of this identified image, not a substitute for nonvanishing.

As a secondary exact check, the residue Hodge degree of each surface
character in(1) equals the sum of the two induced curve Hodge degrees.
The genus3 quotient is therefore consistent with the actual graph's
cohomological variance.

## Deck adapter and rational spanning

Scaling A acts on the first quotient as
`d:(U,V)->(zeta8^-1 U,-V)`. Scaling B acts on the second quotient as
`r:(U,V)->(zeta8 U,V)`. These actions are not interchangeable.
The actual automorphism

    J:(U,V)->(1/U,i V/U⁴)

satisfies `Jd=rJ`; its inverse has -i in place of i. It interchanges the
two points over U=0 with the two infinity points, so its rational formula
extends to the compact curve. Also `rho J=J_E rho`, as required for the
elliptic channels. The second native map's adapter consequently yields
the correct two deck characters before K averaging. The algebraic graph
class pairs dual eigenspaces, consistent with the required native
exponents -a,-b.

Once every intended coefficient is nonzero, applying powers of an
actual surface coordinate phase produces the claimed Vandermonde family.
A fresh exact computation in the cyclotomic field Q(zeta8), separate from
the producer's distinct-exponent assertion, evaluated all12 rational-orbit
Vandermonde determinants and found each nonzero. The36-line graph image,
46-character non-Tate crossed union, and channel factors then give336
independent rational cycle classes. Rationality here means Q-coefficients
on complex algebraic cycles, not that every individual graph is defined
over Q or descends to the unlabelled parameter base.

The graph correspondence variance, normalization by the degree4/8 curve
maps, and later division by the inherited resolved native degree64 are
kept separate. The nonzero-pair source/target isomorphism needed for this
last transport is exactly the inherited Theory297–298 receiver: selected
a,b are nonzero, so none leaves that certified scope.

## Rank accounting and retained boundaries

The old32-dimensional constant sector is contained in the new336-sector,
not disjoint from it. Thus the improvement is304, and the combined
**algebraicity-projector** rank is10507 with complement4200. This must not
be reported as10507 independent algebraic classes or4200 rational Hodge
classes: the broad inherited receivers have their own Hodge-class
algebraicity meaning. The new336 image itself is wholly(2,2) and spanned
by the actual constructed cycles.

The128 type-only directions remain unpromoted, and no cycle producer for
them was smuggled in through the character test. The singular boundaries,
root-cover choices, coefficient field, signed nature of cycles,
all-degree/Chow-idempotence nonclaims, and individual-descent guard are
appropriate. The proof of descended projectors uses invariance of the
actual images under root changes, not descent of each labelled generator.

Fresh exact reconstruction output was:

    graph source dimension36; complete genus3 tensor dimension36;
    non-Tate surface union46; rational orbits12;
    all cyclotomic Vandermonde determinants nonzero;
    native channel cycle rank336.

Reviewed artifact SHA256 values:

    theory310-hodge.md
      49d8242c87850a2781e7256e92f9fb014ee7ef96e7c9fe17800b662861940881
    theory310-hodge.json
      aa832a3b06299dea104c147a326d4d9b7caef649bbf7e5ebb6069012375fb94b
    apoly/theory310_hodge.py
      88f693ccfdf9adf1d54032abf17447db780052cff5d2e9aee22095a239fa45ec
    apoly/test_theory310_hodge.py
      851a40425605c8afbe30a9bbd6882493c3a5e7cc382798da48bae34699fbcadd

This is an independent mathematical review with exact finite
reconstruction, not a formalized proof of the geometry. Main-agent
adjudication and publication remain the promotion boundary.
