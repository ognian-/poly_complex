# Fresh receiver probe: the actual Fermat conic bundle and its normalized covers

This is an advisory packet for root adjudication, not an atlas admission. The original question/proposal was frozen before the exact computation. A later explicit elliptic-map proposal was also frozen before its seven additional checks. Automatic promotions=0. No old constructor was replayed. The new receiver was suggested by an actual current search retrieving Theory308; it is not an instance of Theory308's receiver.

## 1. The actual conic and all discriminant singularities

Let X be sum x_i^3=0 in P4 over Q, and take the actual Q-line L given by x1=-x0,x3=-x2,x4=0. Projection has coordinates [u:v:w]=[x0+x1:x2+x3:x4]. The plane through L associated to that point is parametrized by

    (a,tu-a,b,tv-b,tw).

The exact expansion is F=tQ with

    Q=3u a²+3v b²-3t(u²a+v²b)+t²(u³+v³+w³).

The t=0 component is L. With A=a-tu/2,B=b-tv/2, the residual conic is

    3u A²+3v B²+(t²/4)H=0, H=u³+v³+4w³.

Both the original symmetric matrix and diagonal matrix have determinant (9/4)uvH. The scalar 9/4 is irrelevant to the reduced discriminant and is not an integral homology determinant. Thus D is the union of two lines U:u=0,V:v=0 and smooth plane cubic C:H=0. C is smooth since all three partial derivatives vanish only at the affine origin. Its intersection with each line comprises three distinct nonzero points. U and V meet at [0:0:1], which is outside C. The seven crossings are transverse ordinary nodes, with no triple point.

Over a smooth point of D the diagonal conic has rank2. At U∩V its rank is1, and at each U∩C or V∩C it is1. These are double-line fibres. This explicitly rejects a smooth-discriminant, everywhere-étale Prym import. X itself is smooth in characteristic0 by the Fermat partial derivatives. The blowup Y=Bl_L X is smooth projective and the resolved projection is the standard conic bundle; using the latter identification as a theorem input requires the standard blowup/projection construction, not just the polynomial expansion.

## 2. All three normalized component covers

On C with u=1 put v=-s². Its component-choice cover has

    S: 4w³=s⁶-1, involution sigma(s,w)=(-s,w).

A residual line has A=sB and parametrization

    (sB+t/2,t/2-sB,B-s²t/2,-B-s²t/2,tw).

Substituting gives t³(1-s⁶+4w³)/4, identically zero on S. The square root is sqrt(-v/u), not sqrt(v/u). The normalization cover S→C has three simple branch points where v=0 and three where u=0: v/u has a simple zero or pole at each. It is connected because a function with these odd valuations is not a square. Riemann–Hurwitz gives genus(S)=4. The superelliptic formula, including the three points at infinity, independently gives4. At infinity use r=1/s and W=w/s², so 4W³=1-r⁶. The three r=0 points are nonsingular and sigma fixes each, giving the required three infinity branch points.

On U take v=1. The two lines are parametrized by the connected cover

    T: y²=-3(1+4w³), involution y→-y,
    (a,-a,t(3+y)/6,t(3-y)/6,tw).

The actual Fermat substitution is t³(y²+3+12w³)/12. The three finite roots are simple, and infinity is a fourth branch point. The smooth projective normalization therefore has genus1. V has the identical equation, with the roles of the first and second coordinate pairs reversed. Both covers ramify at their three C crossings and at U∩V.

Each node of D thus has exactly one ramification point on each of its two normalized branches. Gluing those two points gives a *candidate* admissible-cover node with local pattern xy=0→uv=0, u=x²,v=y² and involution(x,y)→(-x,-y). These explicit branches and signs satisfy the expected local model. Identification of that glued model with the actual finite Fano scheme at the double-line fibre remains an import/audit condition below; the affine equations alone do not prove all scheme-theoretic gluing.

The base dual graph has3 vertices,7 edges and cycle rank5. Its arithmetic genus is1+5=6. The candidate glued cover has normalization genera1,1,4 and the same graph, hence arithmetic genus11=2·6−1. The involution fixes graph vertices and edges. Therefore no anti-invariant graph direction is expected; finite norm-kernel gluing and its integral polarization still require the actual cover. These counts are consistency checks, not an Abel–Jacobi proof.

## 3. A new exact identification: the line covers are the original E over Q

The twist warning can be discharged for T itself, by an actual map rather than j-invariant agreement. For E:A³+B³=C³ define

    T→E: [A:B:C]=[3+y:3-y:-6w].

The identity is

    (3+y)³+(3-y)³-(-6w)³ =18(y²+3+12w³).

Its dense-open inverse is

    y=3(A-B)/(A+B), w=-C/(A+B).

These formulas compose to the identity; the forward composition is the common projective scale6/(A+B). The only omitted E point is [1:-1:0]. Since both smooth projective completions are nonsingular curves, this birational map extends uniquely to a Q-isomorphism. In particular no cube root of4 is needed for these two factors. An independent Weierstrass calculation gives Xw=-12w,Yw=12y with Yw²=Xw³-432, the usual cubic E model.

These two families are precisely two of the already admitted root(-1) elliptic cones: U is x0+x1=0 and V is x2+x3=0. Their source normalization is E; the residual lines are their generator lines. They are not independent new mathematical families or independent trajectory examples. The six-rank anti-invariant part of S is the genuinely additional normalized-component operand.

The coefficient4 in S and C remains real data. An operation w→cube_root(4)w would require a cubic extension, and cannot be silently done over Q or quadratic K=Q(zeta3). Root's proposed order3 quotient decompositions of S remain prospective: i=0 gives z=s³ with z²=1+4w³; i=2 gives z=1/s³,t=w/s² with z²=1-4t³; i=1 gives v=w/s,z=s³ and (z-2v³)²=4v⁶+1. The last genus2 curve has two candidate elliptic quotients. Maps, kernels, field descent, polarization and any resulting degree3 denominators must be checked separately. No E^3 identification of its anti-part is asserted here.

## 4. Literal compact incidence and an appropriate source adapter

The displayed residual lines define a rational map from each smooth projective normalized component cover D_j into the projective Fano scheme F(X)⊂Gr(2,5). Every rational map from a nonsingular complete curve to this projective scheme extends uniquely. Since containment in X is closed and holds densely, its extended lines remain in X. Pulling back the Grassmannian tautological rank2 bundle and projectivizing produces a literal smooth ruled incidence surface I_j→D_j, with a proper evaluation map I_j→X. Its graph image gives an integral codimension2 correspondence in D_j×X and an integral cylinder H1(D_j)(-1)→H3(X), with complex orientation. This constructs actual operands even before proving a global Prym identification. It does not evaluate their integral matrix in the old marking.

The historical Theory308 source applies to a different object: a good compactified norm kernel over A1 with fixed smooth genus2 base, integral double-cover curves, Gamma=J(C)[2], stack Poincaré kernels and verified full supports. Its equality of the named Fourier sector with 1/16 graph averaging is receiver-local. Our reducible genus6 discriminant violates its base/integrality hypotheses. The mere appearance of three covers or a sign involution does not transplant its Fourier kernels, inertia, boundary projector or Weil character. Theory307 also explicitly rejects inferring Z[1/2] Fourier kernels from rational graph averaging: fixed Todd factors can include3.

A primary source with the correct geometric scope was found during this reopening: [Nagel–Saito, arXiv:0806.1507v2](https://arxiv.org/pdf/0806.1507v2), introduction, Theorems1–2, §1.1, §2.4 and Proposition2.5. It allows smooth projective conic threefolds over perfect fields of characteristic≠2, including nodal reducible discriminants, and uses the normalized component covers. Its rational middle projector is built from incidence and (1−sigma_j)/2; its component incidence composition is sigma_j−1. This is an appropriate *source-scoped* adapter after the literal smooth conic-bundle and normalization identifications, not an import of the ordinary smooth Prym theorem. The source was inspected through the web PDF; shell downloading was denied. No local PDF-byte digest is claimed.

On the present covers the anti-H1 ranks are2,2,6. This matches10 but supplies no construction by dimension alone. Under the named theorem's hypotheses it instead supplies a rational Chow/Betti route through actual normalized incidence, with the blowup's H3 identified with X because H1(L)=H1(P1)=0.

## 5. A precise conditional 3-local reopening lemma

This is a prospective deduction for root/independent verification, not a promoted lattice result. Suppose the integral incidence cylinder operators C_j and their transposes B_j are matched to the theorem on Y, and verify on rational H3 that

    id = -(1/2) sum_j C_j P_j B_j,
    P_j=(1-sigma_j)/2.

Let H=H3(Y,Z)/torsion and V_j=H1(D_j,Z). These groups are free. The correspondences C_j,B_j and sigma_j are integral. Thus the displayed right-hand side is defined over Z_(3), with only2-power denominators. Equality over Q between endomorphisms of the free Z_(3)-module H⊗Z_(3) implies equality over Z_(3). It follows that the combined cylinders from P_j(V_j⊗Z_(3)) surject onto H⊗Z_(3). Integral torsion in H3, if relevant to a stronger statement, must be examined separately; the free-part conclusion alone does not depend on ignoring it.

This argument uses an actual operator identity, not rank matching or individual saturation. It explains why a marked GL10 matrix might be unnecessary to prove *existence* of compact3-local generation once those hypotheses are verified. A matrix remains necessary to compare the new producer with the actual old index243 lattice, name a missing mod3 column in its marking, track the integral2-primary index and extend toward affine cycles. Rational Chow identities also do not automatically become Z_(3) Chow identities: the above lift is specifically a free-Betti argument.

The conditional reopening can bypass the degree9 domination's3-denominator, but the necessary receiver/source operator identification and prospective actual query are not executed here. Existing affine boundary Z/3 and the full nonsplit Z/9+(Z/3)^4 producer quotient remain unchanged.

## 6. Complete successor tests and guards

Carry all of the following; a local formula cannot close its parent.

* P1. Identify Y=Bl_L X with the global smooth projective conic bundle, including the appropriate rank3 projective bundle transition data and seven rank1 fibre charts. Falsifier: an omitted base locus or singular total-space chart.
* P2. Match the normalized relative Fano scheme with T,T,S and verify each of the seven glued nodes scheme-theoretically. Retain fixed branches, x²/y² local maps and involution orientation. Falsifier: branch swapping, additional component, nonreduced normalization or changed cover field.
* P3. Construct the three incidence correspondences on Y, identify their blowdown with the literal I_j→X, and check source-to-target variance, Tate twist, complex orientation and transpose signs. The line components must be recognized as existing cone families, not counted twice.
* P4. Verify the Nagel–Saito receiver hypotheses and exact middle operator identity on H3, retaining all source premise authority. Then independently test the conditional free-Betti Z_(3)-surjection above. Falsifier: a hidden3-denominator, additional H3 summand, wrong incidence transpose or missing component.
* P5. Compute actual integral or3-local matrices in the current compact marking; compare the old index243 producer and all ten/ thirty elliptic cones, extract a named missing mod3 direction and an integral2-primary index. Falsifier: inability to identify a claimed vector with an actual line-incidence cycle.
* P6. Address the affine boundary: give an actual chain correction for any new compact cylinder that intersects D, or retain the obstruction. Surjective compact production never closes the boundary or integral nonsplit extension.
* P7. Analyze the S order3 quotients only through explicit maps, anti-sigma action, kernels and polarizations; keep coefficient4 and Q/K/cubic-extension fields visible. No genus/rank argument can identify a marked E-power or remove3-denominators.
* P8. For fold/retained-choice transfer, record the full seven-node incidence graph and finite gluing data; distinguish groupoid/fundamental-group information, H1 abelianization, anti-part and finite norm-kernel. A torus-rank check is not nonabelian or tail conservation.
* P9. Search the actual current backend prospectively with the literal receiver/normalized-incidence/3-local operator question; freeze question→query→feedback; only root-adjudicated receiver maps may become native constructors. No generic Prym word match or Theory308 graph projector enables automatic promotion.

Relevant parent questions include integral fillings/primitive compact, poly affine compactification, poly SNC weight, retained splitting/parallel transfer, geometric compiler CM, higher target cycle producer, fold retained tails and search-before-construction. All standing Hodge target maps, chosen CM field descent, integral markings, affine mixed-Hodge sections and native realization casts remain guarded. No benchmark gate is discharged by this packet.
