# Theory277 — independent actual-residual and source-guard review

Verdict: accept the scoped normalization, degree-four product torsor,
full-affine proper-graph Chow presentation and guarded Saito source intake.
No correction is required. This does not establish ambient Chow vanishing
or nonvanishing, a projective-endpoint extension, a global Milnor model or
any standing hard gate. Main alone admits authoritative changes;
`automatic_promotions=0`. Author artifacts and the corpus mirror were not
changed.

## 1. Normalization, not a changed support

I reconstructed the substitutions from the original equations rather than
assuming the new surface is the intended receiver. On h!=0 the inverse
u=b/h,v=d/h gives q^2=s k uv. Substituting a=i(v^8-u^8) and
h^8=1+(u^4+v^4)^2 into the actual affine equation cancels identically.
The h v!=0 locus matches the defining residual open, including its a-sign.

The integral quadric Q_s has only its vertex as a singularity and is
normal. On u!=0 its function field is C(u,q). The divisor u^4+v^4=i
has equation q^8=4u^4(u^4-i); a root alpha of u^4-i is nonzero and
the constant term has valuation one there. Eisenstein gives its
irreducibility, hence a prime generic divisor with simple vanishing. The
other factor u^4+v^4+i is a unit at that divisor. Eisenstein for
h^8-[1+(u^4+v^4)^2] then proves N_s integral and the stated degree16
over the u,v plane.

The displayed monic eighth-power formulas for u and v are correct, with
i*a=u^8-v^8. They make the morphism finite onto its image even at h=0;
the dense residual open proves that this image is the actual reduced K_s,
not an added cover of another surface. The same formulas u=b/h,v=d/h
give birationality.

The two-row Jacobian gives precisely the eight singular points
u=v=q=0,h^8=1. If h!=0, its h-column forces the first row to vanish at
a rank drop. If h=0, C=u^4+v^4 has C^2=-1. For q!=0 the q-column
separates the rows; for q=0, uv=0 and exactly one of u,v is nonzero,
so the u,v minor is nonzero. Each remaining point is analytically the
quadric A1 singularity after eliminating h. Complete-intersection S2
and regularity in codimension one prove normality. A finite birational
normal source over integral K_s is its normalization.

The independent reconstruction checks these polynomial identities and
Jacobian minors using SymPy, not the author's polynomial dictionary code.
Neither computation by itself proves normality or integral geometry.

## 2. Actual cycle multiplicity and cover degree

Writing C=u^4+v^4,D=u^4-v^4,H=h^8 independently gives

    (a+iDC)(a-iDC)=-(D^2-1)(H-1-C^2).

On K_s the first factor vanishes; the other is generically the unit 2a.
The residual factor has simple h derivative on h!=0, after the etale
quadratic a-chart and the generic q-chart. The named denominators are
not identically zero: the product-cover values R=2,W=1,Y^4=257,H0^8=2
give C=1,D=255/257 and a=-255i/257. Integrality therefore makes the
generic-order argument legitimate. The residual multiplicity is one;
the inherited deleted-locus argument excludes additional surface terms.

For the product cover, work in the exact open coordinate ring A of N_s
with h,v,C invertible. R=q/(c_s v) already belongs to A and satisfies
R^2=u/v. Set E=1+R^8=C/v^4, a unit. The extension

    B=A[Y]/(Y^4-E),       W=vY,

is free of rank4. Its derivative4Y^3 is invertible, with inverse Y/(4E),
so it is finite etale. Conversely u=R^2W/Y,v=W/Y,q=c_s RW/Y recover
the entire ring, and h^8-W^8=1. These inverse ring maps identify B
with the stated product-open coordinate ring. This is stronger than an
unverified function-field parametrization. The diagonal mu4 action fixes
W/Y and is simply transitive on the four geometric sheets; its quotient
is exactly A. The ring identification and freeness prove the claimed
degree-four torsor, without assuming independent finite maps from labels.

The genera21 and9 follow respectively from the smooth plane-octic
formula and the degree4 map with eight ramification indices4 and four
unramified infinity points. They do not detect the signed ambient class.
The branch c_-=i c_+ gives p_-=tau_q p_+ literally, with no replacement
by an unspecified endpoint involution.

## 3. Proper graph and full-affine pushforward

The open maps are finite to K_s intersection U, hence proper to U, but
properness into full X does not follow. The manuscript correctly replaces
that missing step by a graph closure. P is integral, so the reduced graph
closure Gamma is one integral surface inside the product of the proper
curve-model product with N_+. Projection to N_+ is proper, dominant and
generically degree4. Thus its top-cycle pushforward is4[N_+]. This uses
generic degree of a proper map, not a guess about boundary Chow classes.

Composing with the finite normalization gives proper P_+:Gamma->X;
composing with tau_q gives P_- and sends the generic image to K_-.
Consequently each fundamental-cycle pushforward is4[K_s]. Combining
these with the actual inherited relation j_*c=-([K_+]-[K_-])/2 gives
exactly the coefficient-1/8 formula on full affine X. A reduced integral
closure has no separate boundary surface components, and smaller
exceptional loci do not add terms to pushforward of this top cycle.

Gamma need not be proper over C. Only properness over the affine target
is used. The compactification of the two curve factors therefore does
not silently compactify the endpoint. The equality is a native signed
correspondence presentation, not an evaluation of that pushforward.

The observer separator is also appropriately bounded. Both normalizations
and the source product are abstractly isomorphic across the signs. An
embedding-blind numerical assignment gives equal values, whereas an
extension of the inherited support functional would give-64 on the
residual difference. This excludes that shortcut, not all ambient
functionals or equality of the actual cycles.

## 4. Exact Saito source and remaining adapters

I read the pinned mirrored TS0n.tex passages105–245,459–740,1308–1495,
1550–1602, verified the TeX/archive/metadata digests, and checked the
selected theorem statements. Theorem2.5 indeed concerns shifted
vanishing cycles phi[-1], with tensor-product monodromy and no
isolated-singularity assumption. The nonzero-critical-value guard is
on the chosen coefficient complexes, not merely on terminology.
Theorem5.3 uses the mixed-Hodge-module convention and the twisted
external product. Its formulas5.1–5.3 retain eigenvalue-dependent
Hodge/weight shifts and the beta/nilpotent comparison correction.
The intake does not erase those distinctions or certify the whole proof.

For the supplied constant rational complexes on the smooth affine source
spaces, direct differentiation gives Crit(f)={0} and
Crit(g)={b^4=d^4}. Thus all critical values are zero and the theorem's
local nonzero-value guard holds, despite g being nonisolated. The
Jacobian quotient for f has basis q^i h^j,0<=i,j<7, hence dimension49.
The g=1 fibre splits into the two stated disjoint affine quartics.

These checks do not control infinity or identify the fibre f+g=-1 with
a chosen global/local Milnor model. Nor do they carry the two actual
proper maps P_+,P_- into a filtered vanishing-cycle receiver. Those
same-cycle, rational and filtration comparisons remain explicit debt.
The product-cover construction was manual local algebra, not a theorem
extracted from the Saito paper.

All exact reconstruction checks pass. No full source proof, formal kernel,
Chow computation, global topology computation or ambient period was
claimed or executed. The strongest remaining test is the actual
anti-character pushforward in CH_2(X)_Q, preserving its two maps.
