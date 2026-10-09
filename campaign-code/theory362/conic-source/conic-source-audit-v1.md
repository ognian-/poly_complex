# Theory362 advisory audit: literal Fermat incidence and the odd-prime lattice

This packet is advisory. Root alone admits mathematics; automatic_promotions=0. The [original prospect](question-proposal-freeze-v1.json), [integral refinement prospect](integral-refinement-prospect-v1.json), and [affine seam prospect](affine-boundary-prospect-v1.json) precede their calculations. The clean baseline is Theory361 commit4183f1fd4142a42048b8e6ebdd7cc9f0d4f93913. The blind packet was already frozen before source conditioning. All five persistent questions and P1–P9 survive. No atlas, grammar, defaults, mirror, or Git changes are made by this agent.

The [download receipt](download-receipt-v1.json) pins the actual versioned primary PDF and compressed source. Extracted TeX SHA256 is8adabf27fafda3672c0ed7e26c819c2f341ed516ab42b90e9bccfac19c9ab26e. PDF SHA256 isfa369aa3512bcc82ef34b342ca2dd4ccc2150d28e23ddc42a32b8598ea3cd79f. [Selected passages](selected-passages-v1.json) pin exact TeX line ranges and printed PDF pages, separating whole-source and excerpt hashes. The previous campaign's missing local download is resolved here; no claim of retrospective physical provenance or incorporation into the corpus index is made.

The checked finite identities are [55 exact checks](exact-receipt-v2.json). The old checker failure is retained: it confused an ideal with its radical when checking projective smoothness. The corrected checker uses the literal square partial derivatives. Polynomial and integer checks support the written derivation; they are not proofs of the imported geometric/topological foundations or a physical compact GL10 matrix.

## A. Source scope and exact operator

The primary is [Nagel–Saito, arXiv:0806.1507v2](https://arxiv.org/pdf/0806.1507v2). Theorem2 applies to smooth projective conic threefolds over a perfect field of characteristic different from2, with a projective surface base. The normalized discriminant component covers are used even when the discriminant is nodal and reducible. Section1.1 describes smooth ruled normalizations, while section1.4 retains nontrivial local monodromy at nodes. Section2.4 defines

    B_j = (p_j)_* g_j^*,    C_j = transpose(B_j) = (g_j)_* p_j^*,
    P_j = (1−sigma_j)/2,
    pi_0,j = −(1/2) C_j P_j B_j.

Proposition2.5 computes B_j C_j=sigma_j−1 from the two fibre components' intersection matrix [[−1,1],[1,−1]]. Distinct components give orthogonal middle projectors; Theorem2 supplies completeness. With baseP2, the two base pieces have no H3, so their sum acts as the identity on H3. These are rational Chow statements. The integral consequences below concern free Betti cohomology only.

The source's absolute/relative correspondence conventions in section1.6 are preserved: C_j belongs to Cor^1(D_j,Y), i.e. CH²(D_j×Y); B_j belongs to Cor^−1(Y,D_j), i.e. CH²(Y×D_j). Its realization is

    C_j: H¹(D_j,Z)(−1) → H³(Y,Z),
    B_j: H³(Y,Z) → H¹(D_j,Z)(−1).

Writing the Tate twist on the receiving H¹ instead as an untwisted group changes B_j's displayed twist to(+1), not its underlying integer map. The negative coefficient is fixed by the actual selfintersection computation, not selected for a desired projector. The finite matrix rejects the opposite sign and a degree3 denominator.

## B. A global receiver, not a residual equation alone

Write the compact Fermat threefold as Xbar={sum Z_i³=0} inP4 overQ. Its Q-lineL has Z1=−Z0,Z3=−Z2,Z4=0. Split Q⁵ into the line's two-dimensional vector space and the complementary three-dimensional space with coordinates(u,v,w)=(Z0+Z1,Z2+Z3,Z4).

Let E=O_P2²⊕O_P2(−1), and use the convention that P(E) parametrizes vector lines. Its fibre is the plane throughL associated to[u:v:w]. In a local representative of that base point, the actual embedding is

    (A,B,t) ↦ (A+tu/2, −A+tu/2, B+tv/2, −B+tv/2, tw).

Replacing the base representative by(u,v,w)/r replaces t byrt and keepsA,B unchanged. The ambient vector is unchanged; the residual quadratic equation scales by1/r. Thus it is a genuine global section of O_P(E)(2)⊗p*O_P2(1), not incompatible affine forms.

The ambient P(E) is Bl_L P4: it is the closure of the graph of the linear projection with base ideal(Z0+Z1,Z2+Z3,Z4). Its cubic equation is exactly tQ, where

    Q=3uA²+3vB²+(t²/4)(u³+v³+4w³).

The strict transform has Q=0. AlongL the first normal derivative is(3A²,3B²,0), never allzero, so the cubic containsL with first-order multiplicity1. The hypersurface strict transform is Bl_L Xbar, with no extra vertical component. Its exceptional locus is t=0,uA²+vB²=0, the projectivized kernel of O_L(1)³→O_L(3), (u,v,w)↦3A²u+3B²v. This also matches the blowup's actual normal bundle, rather than only the graph away fromL.

The standard blowup-along-smooth-center premise gives smoothness and projectivity. There is a direct additional chart check: at a smooth discriminant point the local form is mA²+B²+C²; its fibre crossing has derivativeA² in the base direction. At a discriminant node the local form is mA²+nB²+C²; the double line is C=0, and its two base derivatives areA²,B², which cannot both vanish on that line. Thus the total space is smooth at the singular fibres as well. All fibres are nonzero plane quadrics, sinceu=v=H=0 has no projective base point. The resulting hypersurface in a P2 bundle is flat with conic fibres; equivalently its relative Hilbert polynomial is uniformly that of a plane quadric.

HereH=u³+v³+4w³, and the discriminant isuvH. The linesu=0,v=0 meet at[0:0:1], outsideH. Each meets the smooth cubicH transversely in three simple points. There are exactly seven ordinary nodes, no triple intersections. Every node is a rank1 double-line fibre. This receiver satisfies the geometric scope of Nagel–Saito; a smooth-discriminant or unramified Prym theorem still fails.

No integral model of this algebraic threefold at arithmetic prime3 is claimed. Dividing a coordinate unit overQ is unrelated to inverting3 in its complex integral Betti groups. The cycles have integer multiplicity; the source projector coefficients are only1/2 and1/4.

## C. Scheme-theoretic node covers and the actual ruled normalizations

At a node, after dividing by the nonvanishing quadratic coefficient, write the form

    mA²+nB²+C².

The rank1 fibre lineC=0 has nearby arbitrary lineC=alpha A+beta B. Restricting the form to that line gives the three equations

    m+alpha²=0,  2alpha beta=0,  n+beta²=0.

As characteristic0 permits cancelling2, the relative Fano scheme near this point is

    k[alpha,beta]/(alpha beta),
    m=−alpha², n=−beta².

The two branches are fixed by the involution(alpha,beta)↦(−alpha,−beta). Their normalized branch maps are ramified squares, with the signs retained. This is the admissible-cover node, constructed from the actual equations. The map is degree2 generically but is not finite flat at the node: its scheme fibre has basis1,alpha,beta and length3. Replacing it by two unramified points or an everywhere-flat double cover is a hostile error.

This chart applies to all seven nodes. AtU∩V withw=1 choose m=12u/H,n=12v/H; the base Jacobian at(0,0) is9. AtU∩H withv=1 choose m=u,n=H/12; the second coordinate derivative isw², nonzero becausew³=−1/4. AtV∩H use the symmetric chart. These choices divide a unit and require no square-root extension. Nodes on the cubic have their actual residue fields; the generic covers are still Q-defined.

OnU usev=1. The line-choice function field is

    T: y²=−3(1+4w³),
    (A,−A,t(3+y)/6,t(3−y)/6,tw).

Its four branch points are the threeU∩H points andU∩V at infinity. TheV cover is identical with coordinate pairs interchanged. OnH useu=1,v=−s²; the third cover is

    S: 4w³=s⁶−1,
    (sB+t/2,t/2−sB,B−s²t/2,−B−s²t/2,tw).

Its three finite branch points arev=0, and its three infinity points areu=0. At infinityr=1/s,W=w/s² gives4W³=1−r⁶ and involutionr↦−r. All branch points have odd zero/pole valuation. Thus the covers remain connected after base change to the algebraic closure. Riemann–Hurwitz gives genera1,1,4; these are consistency checks after actual function-field identification.

The relative Fano node computation and its generic function fields identify the entire proper reduced nodal cover. Its smooth normalization is exactlyT,T,S by uniqueness of normalization. The universal line on each normalized component defines a rank2 subbundle of the pullback ofE, hence a P1 bundleI_j→D_j and a proper morphismg_j:I_j→Y. Over the nodeU∩V, the residual line is t=0; its blowdown isL, while the P1 inY retains the exceptional plane direction. At the other nodes the residual line is the literal double-line support. This prevents omitting the central exceptional fibre.

This I_j is the normalization of the corresponding discriminant inverse-image component. Its dense open identification is the generic line factorization; both extensions are proper, and the local square-node chart verifies the normalization at every omitted point. Thus the source's p_j,g_j are the actual maps just constructed. Their blowdowns are the previous campaign's extended Grassmannian incidence maps intoXbar. Integral incidence correspondence classes exist onD_j×Y andD_j×Xbar. The T factors remain the two previously known elliptic-cone families, not two new independent producer families or training examples. Their Q-isomorphisms with the originalE are unchanged inputs.

## D. Integral operator identities and the free-Betti localization

Choose the complex embeddingQ→C. The imported integral Lefschetz/UCT/PD premises makeH³(Xbar,Z) free of rank10. Blowing up the lineP1 addsH¹(P1)(−1)=0 in degree3, so blowdown identifiesH³(Y,Z) with this group integrally. Denote itH. EachV_j=H¹(D_j,Z) is free, andC_j,B_j,sigma_j are integer maps induced by the actual algebraic incidence and involution cycles.

The source rational identityB_j C_j=sigma_j−1 lifts to integralEnd(V_j), because this endomorphism group is torsionfree. The same applies to any rational zero below. Alternatively the source's generic top-cycle intersection matrix has integral coefficients; no point-supported nodal correction contributes a dimension1 correspondence. Fori≠j the relative compositionB_i C_j is supported over finitely many base nodes, so its dimension1 cycle group is zero. In particular it vanishes integrally onH¹. SetV=directsumV_j, B=(B_j), C=sumC_j, sigma=directsumsigma_j, P=(1−sigma)/2. Then

    BC=sigma−1=−2P,
    id_H=−(1/2) C P B           overQ.

The second identity is an identity onH³: source completeness andH¹(P2)=H³(P2)=0 are essential. It is not obtained by counting ten source dimensions.

ApplyingB_i to this identity and using the first identity and cross-component zeros givesP_i B_i=B_i overQ. Hence(sigma_i+1)B_i=0 integrally, sinceH andV_i are free. ThereforeB maps into the integral anti-latticeA=ker(sigma+1), and the rational identity simplifies to

    CB=−2 id_H                 integrally.

Every integral compact classh therefore has2h inC(A). OnA, BC=−2id_A. ConsequentlyC:A→H is injective, its cokernel is finite and killed by2, and

    C:A⊗Z[1/2] → H⊗Z[1/2]

is an isomorphism with inverse−B/2. In particular this is an actual3-local isomorphism, and the full integral curve-cycle cylinders also surject after localization at every odd prime. This avoids the degree9 domination's factor3. It gives a geometrically defined retraction and generation assertion, although no native GL10 coordinates for individual columns have been computed.

The torsionfree boundary cannot be dropped: identity and zero onZ/3 agree after tensorQ. This proof does not turn a rational Chow identity into a Z_(3) Chow identity, does not give a motive overZ_(3), and does not imply integral affine production or a mixed-Hodge section. The Betti operator is the precise conclusion.

## E. Exact two-primary indices without pretending to have the old matrix

There is a further receiver-local lattice deduction, still advisory. Use the integral alternating cup pairings. Proper Gysin and fibre integration give

    <C_j a,h>_H = <a,B_j h>_Vj,
    <C a,C b>_H = −2<a,b>_V  for a,b inA.

The sign agrees with the source intersection matrix and the earlier actual cone pairing. H is unimodular by integral PD. The twoT covers have baseP1, so their fullH¹ equals their anti-lattice and each has unimodular pairing.

ForS→Hcurve, the base is a smooth genus1 curve and there are six branch points. The pushforwardH₁(S,Z)→H₁(Hcurve,Z) is surjective: if a representative base loop lifts with nontrivial sheet monodromy, concatenate a conjugate small loop around a branch point. That changes the sheet monodromy but is null in the compact base homology. The corrected closed loop lifts and has the desired base class. Consequently cohomological pullback is primitive. It is exactly the invariant latticeI, since both have rank2 and the invariant lattice is primitive. Its pairing is twice the base pairing, with determinant4.

LetA_S=I^perp. This is the integral anti-lattice. Unimodularity and primitivity imply the pairing mapH¹(S,Z)→I* is onto and has kernelA_S. It follows

    H¹(S,Z)/(I+A_S) = I*/I = (Z/2)^2.

Taking determinants givesdet(pairing onA_S)=4. Its alternating elementary divisors are(1,1,2); this follows from the constructed lattice argument, not an unexplained Prym polarization import. The fullA has rank10 and determinant4.

IfL_anti=C(A), its pairing determinant is2^10·4=2^12. Thus[H:L_anti]=2^6=64. Since its cokernel was already proved killed by2, it is(Z/2)^6.

The lattice of all integral normalized-curve cylinders is larger: L_full=C(V), rather thanC(A). The kernel ofC is exactly the invariant latticeI. For the inclusionI⊂kerC, use the actual rational middle identity andBC=sigma−1, then lift zero to the free target; the reverse follows fromBC. Hence

    L_full/L_anti ≅ V/(I+A) ≅ (Z/2)^2.

Therefore[H:L_full]=64/4=16, andH/L_full=(Z/2)^4. Both indices are integral Betti lattice statements about the actual new operator family, with no dependence on a chosen compact marking. The abstract integer matrices checked in the receipt demonstrate these arithmetic identities are consistent; they are explicitly not the actual marked incidence matrix. Root/independent adjudication is required before either exact index enters the atlas.

If a physically identified oldcompact producer latticeL_old⊂thissameH had quotient killed by3, thenL_old+L_full=H: the remaining quotient would be killed by both2 and3. The previous index243 computation is not substituted for that premise here. The prior period proof proves a topological compactification map under its native angular/SNC comparison premises, but supplies no inverse singular-chain marking. This packet does not independently reconstruct the whole historical physical basis identification. The coprime combination is therefore CONDITIONAL pending an exact accepted identification of that old producer with thisH, not a current primitive-integral closure or a named missingmod3 cycle.

## F. New literal affine seam calculation

On a genericS point withs,w nonzero ands^6≠1, the complete generator line has fibre coordinates[B:t]. Its intersections with the five boundary hyperplanes are exactly

    Z4=0: t/B=0,
    Z0=0: t/B=−2s,
    Z1=0: t/B=2s,
    Z2=0: t/B=2/s²,
    Z3=0: t/B=−2/s².

They are distinct: a collision requires s=0 or s³=±1, excluded by the chosen generic open and4w³=s⁶−1. Thus the new compact incidence family has a literal five-puncturedP1 affine fibre. Its H₂ is zero while completeP1 hasH₂=Z. A loop in the admissibleS open times the sphere, cut at small positive meridian disks, has boundary equal to the five loop×meridian tori, with the actual coordinate-component labels and complex orientations. These are actual chain correction obligations. The compact fundamental fibre cannot simply be retained inside the punctured same-family fibre.

This does not rule out a global affine lift, cancellations across different families, or a broader affine construction. It identifies exactly which seams the new receiver adds. No chain filling of these five tori is constructed; P6 and the earlier boundaryZ/3, nonsplitZ/9+(Z/3)^4, weight3^73 and MHS obligations remain pending.

## G. Complete P1–P9 handoff and falsifiers

P1: The globalP(E), chart transitions, blowup normal kernel and all seven rank1 charts are constructed above. Standard smooth-center blowup and flat plane-hypersurface premises remain explicit imports. Falsifier: an omitted vertical component or singular chart.

P2: The actual Fano node ring and finite nonflat fibre, generic fieldsT,T,S and the proper ruled normalization are identified. All residue fields, fixed branches and ramified square signs survive. Falsifier: another one-dimensional Fano component, nonreduced total node ring, or wrong involution. Generic genus equality alone would fail this test.

P3: The proper normalized incidence maps are literal and integral, including the exceptionalL fibre. Variance, transpose and Tate twist are specified;T families are not doublecounted. Falsifier: replacing these maps by a smooth Prym abstract isogeny or reversing Gysin orientation.

P4: Primary hypotheses and exact rational middle operator match; the written free-Betti argument gives the Z[1/2] and3-local isomorphism, plus the bounded2-primary indices. No Z_(3) Chow promotion is supplied. Falsifier: a missingH³ base summand, absent component, hidden3 denominator or nonfree target.

P5: The integral family index is narrowed to16 and its anti-only index to64, but the nativeGL10 matrix, named oldmod3 columns and exact historic physical marking comparison are not computed. The coprime old243 conclusion stays conditional. Falsifier: treating the abstract arithmetic matrix as an actual cycle marking.

P6: The actual newS lines give five labelled boundary tori. CompleteP1 production is not an affine lift. They remain to be filled or combined by an actual chain construction. Falsifier: deleting coordinate seams or promoting relative fibreH₂ vanishing to a global impossibility.

P7: The T→E Q-isomorphisms are retained as prior inputs. S retains coefficient4, involution and its branched genus1 quotient; no degree3 quotient, cubic-extension descent, elliptic power decomposition or polarization kernel removal is asserted. Falsifier: j-invariant/rank substitution or silently settingcube_root4∈Q(zeta3).

P8: The cover and base graph each have3vertices7edges and free graphrank5. Arithmetic genera are11 and6. Their compact nodal topologicalH¹ ranks are17 and7, respectively: W0graph5 plusW1normalization12 or2. The involution fixes the graph; antiH¹ rank10 has no graph direction. Its anti-normalization projection therefore forgets invariant graph information. The five graph loops form a free-group factorF5 of the glued fundamental group, not an absent history. This mixed/topological calculation is distinct from the finite(Z/2)^2 polarization-lattice gluing above, and neither substitutes for native full-tail/Fold transport.

P9: Root's Theory362 prospective portfolio was frozen before construction, and this packet's questions were frozen before source audit and subsequent refinements. Root must run the watched current backend after integrating the actual source/correspondence result. This agent has not changed search-current, source corpus indexes or native ports. The primary bytes now permit a genuine source pin; merely adding a pointer is not searchable mathematical integration.

All five original persistent questions remain partial until root adjudication and their broader completion tests. All11 parents, all standing Hodge/KS/octic/cubic329 receiver maps, chosenCM field descent, integral affine/MHS sections, and nonabelian/history/native-realization guards remain conserved. No benchmark hard gate is discharged by this packet.
