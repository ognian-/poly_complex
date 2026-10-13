# Theory398 geometry: actual producers and their unchanged targets

Baseline `0f3e1daa15214499ab035429fdff42a5cb833adc`. This is an advisory lane: the root alone adjudicates and changes the atlas. Equations and finite matrices below were checked by the seven local scripts. Hodge theory, proper-map extension, reciprocity, and deformation assertions remain written mathematical arguments; no Lean or native compiler authority is implied. Every broader original question remains visible in the companion literal coverage.

## 1. A product cover of the literal K3

Use the centered literal equation

`S: V²=t(t²−1)(t²−4)−u⁶`, where `t=x−2`.

Let C be the smooth projective normalization of `z⁶=t(t²−1)(t²−4)` and D the smooth genus-two curve `v²=1−r⁶`. C has genus ten. The rational map

`(t,z;r,v) -> (t,u=zr,V=z³v)`

satisfies the equation exactly. At a generic point of S there are six choices for z, and then r and v are determined. Its deck action is `(z,r,v)->(ζ6 z,ζ6^−1 r,−v)`; its invariant function field is that of S. Resolve this rational map by point blowups `π:Y->C×D`. Then `f:Y->S` is proper and generically finite of degree six. This argument does not assume that the affine formulas extend through every zero or point at infinity without modification.

For the holomorphic two-form,

`f*(dt∧du/V)=(dt/z²)∧(dr/v)`.

The term containing dz drops because dz is proportional to dt in the function field of C. The C differential has order-three character. In particular, the primitive order-six character is not the source of this two-form. The holomorphic character dimensions in the order-six presentation are `(0,1,2,3,4)`.

Proper push-pull gives `f_* f*=6 Id` over Q. Exceptional divisors from π are algebraic, so they do not contribute to the transcendental Hodge summand. This gives a rational correspondence with its degree retained, not an integral isometry or an ordered lattice marking.

## 2. Actual elliptic quotients and the differential trace

First pass to `C3:w³=t(t²−1)(t²−4)` by `w=z²`, a degree-two quotient of C. C3 has genus four. Its involution `(t,w)->(−t,−w)` has two fixed points and quotient B of genus two. Invariant coordinates are

`b=w/t`, `eta=t²−4/t²`, `eta²=b⁶+10b³+9`.

Over `Q(c)`, `c³=3`, put `b=cr`, `eta=3s`. Then

`B:s²=r⁶+(10/3)r³+1`.

The involution `ι(r,s)=(1/r,s/r³)` has the elliptic quotient

`T=r+1/r`, `Z=s(r+1)/r²`,

`E+: Z²=(T+2)(T³−3T+10/3)`.

The point `(-2,0)` is a rational origin. This quotient has degree two, so `p:C->E+` has degree eight. The exact binary-quartic invariant computation gives

`j(E+)=−3472875/4`.

A rational nonintegral j-invariant cannot be CM: CM j-invariants are algebraic integers. The other quotient has j `10125/64`, also non-CM; no isogeny between the two is needed here.

There is an actual degree-two map

`q:D->Eω`, `X=r^−2`, `Y=v/r³`, `Eω:Y²=X³−1`.

All these nonconstant maps of function fields extend uniquely between the smooth projective curves. They are not merely identities among complex periods.

The trace calculation is essential. On C3 the differential `η=dt/w` descends to B as `(3/2)b db/eta=(c²/2)r dr/s`. Under ι,

`ι*(r dr/s)=−dr/s`, while `dT/Z=(r−1)dr/s`.

Therefore the trace B->E+ sends η to `(c²/2)dT/Z`. The preceding two degree-two quotients each multiply the trace of a descended form by two. Thus

`p_*(dt/z²)=2c² ω+`, with `ω+=dT/Z`.

On D, `q*ωω=−2 dr/v`, hence `q_*(dr/v)=−ωω` because q has degree two. Let `g=(p×q)π:Y->A=E+×Eω`. We obtain

`g_*f*Ω=−2c² ω+∧ωω !=0`.

The degrees six, eight and two play different roles. The trace is not the inverse of the displayed pullback without its degree factor.

## 3. A nonzero perfect kernel, Picard rank, and the incompatible eighteen rows

The integral algebraic cycle `Z=(f,g)_*[Y]` lies in `CH²(S×A)` over Q(c). The complex `R(f,g)_*O_Y` is perfect because the target is smooth and the pushforward is bounded coherent. Its support has codimension two; it has rank zero and first Chern character zero, and GRR identifies its second Chern character with Z, including generic multiplicities. Consequently the square-root Todd correction does not change this lowest nonzero term. Its action on Ω is the nonzero tensor computed above.

This is an actual nonzero transcendental perfect-object producer. It does not establish the source low-Ext bound, semiregularity, prescribed full algebraic components p, the original 512-fold non-CM elliptic donor, or the ordered Clifford/HKR normalization. No Ext² dimension has been computed for this object.

Here is the rank argument, flagged for independent reconstruction. The transcendental rational Hodge structure T(S) of a projective K3 is simple. The mixed Kunneth summand

`W=H¹(E+,Q)⊗H¹(Eω,Q)`

has dimension four and is simple over Q. Indeed, the non-CM elliptic factor has derived Hodge group SL2; the CM factor has its nontrivial CM torus. These factors have no common nontrivial quotient, so the Hodge group on their product contains their product. The tensor representation is irreducible over Q: the centralizer is the field Q(ζ3), and the CM torus acts irreducibly on its two-dimensional rational factor. Equivalently, irreducibility can be checked after decomposing the CM factor into its two conjugate complex characters and observing their rational Galois coupling.

The correspondence sends T(S) into W, because its projections to the two algebraic H² factors vanish on a simple Hodge structure having a (2,0) part. Its nonzero action on Ω makes it a nonzero map. Simplicity on both sides therefore makes it an isomorphism. Hence

`rank T(S)=4`, `rho(S)=22−4=18`.

Relative to a polarization h, primitive NS has rank seventeen. The source Picard-nineteen target requests eighteen independent primitive rows. That literal target is impossible on this literal surface even after replacing the donor. The original Picard-nineteen carrier must remain a separate question; alternatively one must explicitly formulate and prove a seventeen-row variant. This is a guard on an exact target, not permission to silently modify it.

There is also a small, complete rational amplification in this receiver. `End_HS(W)=Q(ζ3)`. Composing Z with the actual automorphism `(X,Y)->(ζ3 X,Y)` of Eω gives a second cycle. These two cycles span all rational Hodge maps from T(S) to H²(A). The cycles are over Q(c,ζ3), with rational correspondence coefficients. This uses actual graph composition and the source rational-span principle. It is not the generic SO21/Clifford amplification theorem.

The twelve previously found coinvariant algebraic directions are now subject to an exact rank bound. Equations for their individual divisors, the full ordered integral Pham-to-divisor comparison, primitive gluing, polarization matrix, and any Kummer or Shioda–Inose identification remain. A degree-two K3 quotient or a rational Hodge isomorphism is insufficient for these claims.

The period co-consumer is explicit. On the oriented real branch `0<r<1`, `v=sqrt(1−r⁶)`, the D period is `B(1/6,1/2)/6`. The product-cover expression therefore supplies a Gamma factor in a geometric period. The branch lift, end-point orientation and compact cycle multiplicities remain necessary; this is distinct from a Hilbert heat trace or a normalized operator-algebra trace.

## 4. Finite-field Chow: an actual curve beyond all translates

On `J=Jac(C11)/F3`, `C11:y²=x¹¹−1`, let `λ=1−Frob3`. This is the Lang isogeny of degree `#J(F3)=268`. The actual map from C11 sends P to `[P−Frob(P)]`. On the open `x!=x³` a Mumford presentation is

`u(X)=(X−x)(X−x³)`,

`v(X)=aX+b`, `a=(y+y³)/(x−x³)`, `b=y−ax`.

Exact reduction verifies `v²=X¹¹−1 mod u`. The group-law map extends over the omitted points. Let `B=λ_*[C11]` be the integral effective curve cycle, with its multiplicity; no degree-one normalization onto its image is asserted.

The actual Weil polynomial is `T¹⁰+24T⁵+243`. For the principal polarization, `λ†λ=4−F−3F^−1=H`. The exact trace calculations give

`Theta.B=Tr(H)/2=20`,

`D.B=Tr(H²)/2=110`, `D=λ*Theta`, while `D.C11=20` and `Theta.C11=5`.

Every point translate of C11 has the same numerical divisor pairings as C11. If B belonged to the rational span of all such translates, the first pairing would force numerical class 4C11, whose second pairing is 80, contradicting 110. This produces an actual F3 curve outside the entire translate span, not merely outside a finite search.

For a smooth proper abelian variety over a finite field of odd characteristic, the empty-modulus reciprocity/Albanese identification gives `CH0(A)^0=A(Fq)`. We use the inherited Kerz–Saito primary theorem together with the abelian etale fundamental group and Lang coinvariants; this source-dependent step is not an exact-matrix proof. It implies that the Pontryagin augmentation ideal squares to zero: `([s]−[0])*([t]−[0])` has degree and Albanese zero. Thus on every Chow group

`(T_s−1)(T_t−1)=0`.

It follows that translation differences add linearly. It does not follow that all cycles are translations.

For λ, the rational kernel is `Z/67 +(Z/2)²`; its point sum is zero. Therefore its zero-cycle is `268[0]`. The two graph compositions are both `268 Delta` in the correspondence Chow group: one by finite flat degree, the other by the kernel translation sum. This gives an actual full-rank-ten Chow inverse after inverting 268, in particular over Z5. It does not manufacture the original coefficient-state chain map.

If an etale kernel has a unique nonzero two-torsion point, its sum need not vanish; the translation correction remains. It is nilpotent of square zero under the displayed augmentation identity, but cannot simply be discarded.

Over F243, the actual endomorphisms `α_i=1−ζ11^i`, i=1,...,5, give five further integral curves `B_i=α_i*C11` and divisors `D_j=α_j*Theta`. Their pairing matrix is

`11 I5 +22 J5`, determinant `11⁶`.

Each curve has theta degree eleven, and the five classes are independent in the five-dimensional real-CM numerical sector, with pairing invertible at five. Their Frobenius norm agrees numerically with 11C on that sector. This is not an integral Chow equality or a computation of the other twenty geometric NS directions.

## 5. An actual five-primary Galois detail and arithmetic consumer

Use the precise F9 modulus recorded by Sage. The point `P=(2i,i)` lies on C11. The Jacobian point

`t=11792[P−infinity]`

has the exact Mumford representation printed in `finitefield-lang-and-cm-curves-v1.json`; exact group operations check `t!=0`, `5t=0`, and coefficientwise cubic Frobenius `σt=−t`. In that field presentation its u is `x⁴+2x³+2x²+1` and its v is `(2i+2)(x²+x+1)`.

The curve difference `Delta_t=T_t[C11]−[C11]` has order dividing five by the finite-field CH0 identity and convolution. Its theta-intersection Albanese is `(g−1)t=4t`, nonzero, so its order is exactly five. The multiplier is g−1, not g: pulling theta across the translation contributes the Poincare correction −t in addition to the degree-g translation term.

Thus Delta survives `CH1⊗Z5`, dies with rational coefficients, and has zero norm to F3. Since σDelta=−Delta, the honest idempotents `(1±σ)/2` over Z5 split it as pure detail. This is the actual Galois/Haar consumer. The degree-three Frobenius isogeny on cycle pushforwards is a different operation.

The integral-history lane supplies the literal congruence group `N=ker(SL2(Z[1/2])->SL2(F5))`. Its character `chi_b(g)=g12/5 mod5` is additive because first congruence terms add modulo five. The local script independently multiplies its twenty-two values by the actual twenty-two-by-thirty-one augmentation matrix and gets all zero relator sums. Generator two has value one. Hence

`psi(g)=chi_b(g) Delta_t`

is an actual surjection from H1(N,Z) to this Chow subgroup. The normalizer `d=diag(2,1/2)` multiplies chi_b by four, so psi intertwines its conjugation with σ. This is one declared symmetry, not full SL2(F5) equivariance into a cyclic target. A full adjoint representation has no such one-dimensional equivariant quotient. The root is separately developing a changed three-factor additive correspondence target. None of these maps identifies the original physical rank-ten state.

## 6. Original CM15 maps, CM19 extension powers, and CM11 gauges

For CM15, an actual existence construction supplies all H1 types on one surface: take five general divisors from the very ample `|3Theta|` on the seven-dimensional original J15. Their smooth complete intersection S has dimension two. Weak Lefschetz identifies H1(S,Z) with H1(J15,Z), rank fourteen. Inclusion and the actual factor quotients give the original weight-one maps. Coefficients for the five divisors are not serialized; this is a Bertini construction with retained choices, not an explicit equation list.

The same construction fails the exceptional cup requirement. Every divisor support is an inverse pair `{i,15−i}`. A product of five occupies five of the seven pairs, so its complementary degree-four support consists of two inverse pairs. None of the twelve original exceptional supports does. The script checks all 12×21 intersections and an ordinary nonzero control. Therefore all these exceptional fourfold periods vanish on every divisorial surface, even though all weight-one maps exist. A nondivisorial surface class is needed. The new K3 donor reaches only the lower CM3 factor of J15: the non-CM elliptic component has no Hom to CM factors, and the CM3 factor is distinct from CM5 and primitive CM15.

For the actual unsymmetric CM19 donor from Theory397, let t,d be the exact degree-two E=Q(ζ19) character trace and determinant at 191. The discriminant is nonsquare in E, and the computed `t²/d` is nonintegral with denominator 191. If its two eigenvalues α,β had root-of-unity ratio, `t²/d=2+α/β+β/α` would be an algebraic integer. Hence no positive powers α^n,β^n coincide. Quadratic conjugation exchanges them, so neither power lies in E. No positive Frobenius power has an E-eigenline. A characteristic-zero E-compatible CM19 factor would be defined after a finite extension and would specialize to such a line, a contradiction. This excludes finite-extension rescue of this donor. It says nothing universal about different donors or the six original exceptional CH2 supports.

For C11 in characteristic three, work over W(F243), where the actual order-eleven automorphism splits the integral crystalline module by the projectors `e_i=(1/11)sum ζ11^(−ia)σ^a`. Every nonzero weight has rank one. Semilinear Frobenius permutes weights by i->3i; FV=3 forces elementary valuations zero or one, fixed by the geometric Hodge filtration. The two five-cycles are `(1,3,9,5,4)` and `(2,6,7,10,8)`. Their fifth-iterate scalars are the two roots of `T²+24T+243`, of valuations one and four.

Two such rank-one cycle systems with the same valuations and fifth-iterate scalar differ by integral unit gauges. Recursively solve `b_(3i)=sigma(b_i) u_i/u'_i`; the last equation is precisely equality of twisted products. Opposite character gauges are chosen dually to preserve the cup. Thus the prior normal form represents the actual polarized CM F-crystal up to an unmarked integral gauge. The finite-field probe checks a nonconstant consistent gauge and rejects a one-unit perturbation. It does not compute the actual original Cech-to-crystalline comparison or its fixed unit cocycle. The ordinary-prime 23/67 theorem is a completed input, not a new pending task.

## 7. Global nearby gluing and a Hamiltonian receiver

For the actual double cover of the punctured elliptic base, use handle generators a,b and branch loop c, with the other branch loop `d=([a,b]c)^−1`. The cover has two vertices and six lifted edges. Attach branch disks along c² and d². The exact integer matrices have boundary ranks one and one. Collapsing c0 as a tree and eliminating c1 with its cap leaves the actual genus-two surface relation on a0,a1,b0,b1. The degree-two Magnus expansion computes the unimodular alternating cup form. The deck involution preserves it.

This is done for each of the four handle-monodromy choices; only the zero-zero row is the inherited selected branch choice, and the others are declared two-torsion twists. After `t=s²`, the family has finite monodromy, N=0 and pure limiting H1 of weight one. The local stars have now been glued through explicit global paths with the full integral genus-two cup. This still does not identify the original 95-dimensional filtered receiver or the root's extra 175 linking-sphere cochains. The cap disks are fixed equivariant cells, so naive Borel cochains on the reduced ordinary cell model would be incorrect.

For the actual Blaschke map `B(z)=(z²−1/4)/(1−z²/4)`, the pulled Fourier modes `1,B,...,B⁴` have uniform-source Gram

`Gij=(-1/4)^|i−j|`, determinant `(15/16)^4`.

This follows from the mean-value identity for analytic powers of B. Its angular Jacobian is `J=2(1−r²)/(1−2r cos2theta+r²)`, r=1/4. Weighted source measure J/2 gives the identity Gram; uniform source measure does not. At theta zero J is 10/3, versus two for z². This supplies a full small Fourier Gram, not the missing original normal frame or six disk counts.

The explicit changed compact carrier `Y=P1×A5`, with circle action on P1 alone, is Hamiltonian for the product Kahler form. It is closed, connected and spin since c1=2h. Its two fixed components `{0,infinity}×A5` each induce a pi1 isomorphism. It therefore meets the literal moment-Lagrangian source hypotheses and receives that source's unobstructedness conclusion. The original marked chains can be retained in the A5 factor at a chosen P1 point, but the new action is on the extra factor; it does not turn abelian translations into a Hamiltonian action or construct the original Floer response.

## 8. Conductor, cubic and characteristic-three integral cycles

On the distinct-branch conductor open m=q−p !=0, the exchange `(z,m)->(z+m,−m)` is free, including when m is nonzero two-torsion. For `P(O⊕M)`, let h satisfy `h(h−m)=0`. Exchange sends h to h−m and m to−m, so `n=2h−m` is invariant and `n²=m²` retains the Poincare term. Under the degree-two etale quotient, the two exchanged disjoint sections each map isomorphically to their image D. Their normal bundles compare etale-locally, giving the integral push `q_*(h²)=D²` on this open. This does not assert an answer for collision stabilizers, bridge compactifications or a different sheaf degree. In particular there is no BS2 stabilizer on the free distinct-branch open.

For literal cubic329, every plane containing the selected line span(e3,e4) is tested over all characteristic-zero extensions. The linear coefficient equations reduce a candidate extra direction to `(a,2a,a,0,0,0)`; substitution leaves `9a²s u²−3a²t u²−9a³u³`, which cannot vanish for a genuine plane a!=0. This excludes the full declared plane pencil, not arbitrary planes or surface classes. Modulo three the obstruction disappears, furnishing the necessary false-positive control against importing this special cycle to characteristic zero.

On `E/F3:y²=x³−x`, the actual automorphisms a:(x,y)->(x+1,y) and i:(x,y)->(−x,i y) (the latter over F9) satisfy `π=−1−2a` for the Frobenius isogeny, as checked by the exact group law. The endomorphism basis `1,i,a,ia` has quaternion norm-trace determinant nine, hence maximal order of discriminant three. The two fiber divisors and four graph divisors on E² have Gram determinant −9 and give the full integral geometric NS lattice of rank six. These graph divisors are defined over F9, not all over F3. The characteristic-two lattice has determinant −4, so an integral isometry cannot be obtained by copying it. A target-specific characteristic-three correspondence remains necessary.

For the dimension-eight quotient target, Tate's integral Hom theorem permits a terminating enumeration strategy once the prescribed compatible Tate-module homomorphism and finite congruence conditions are actually supplied: enumerate rational graph equations, check the group identities over the finite field, extend rational maps between abelian varieties, and test the finite torsion conditions. Existence plus CRT gives termination for realizable finite congruences, not an effective degree bound. We have neither implemented that enumeration nor produced the requested equations or full NS40 comparison. The new Lang curve is outside all translates on J11 but does not by its theta degree twenty solve the dimension-eight degree-one target.

## 9. The Picard cube and a higher class

On the actual A5³ cube, the alternating first Chern class of the eight pullback lines is zero. Compute instead the alternating `ch2=(c1²)/2`. In a principal integral basis `(a0,b0,a1,b1)` on each A5, direct exterior multiplication gives coefficient one on the ordered wedge with indices `(0,1,6,11)`. The higher compact class is therefore nonzero. The mixed maps id,ζ5,2+ζ5 are obtained by a product of actual isogenies; its rational cohomology pullback is injective, so nonvanishing persists on the compact mixed cube.

This does not establish nonvanishing after restriction to W5: the deleted loci have codimension two and can contribute to H4 with supports. The actual localization cone and original monic-ideal adapter are now the exact successor. Tensor-product triviality of line bundles and additive higher-cycle vanishing are different tests.

At characteristic three, J5 has p-rank zero. Its 3-torsion has scheme length 81 but only one geometric support point. After choosing a suitable integral model and torsion extension, the eighty extra puncture-residue directions cannot remain the same distinct-point complement. With ell !=3, a once-punctured abelian surface has H3 rank four, whereas the 81-point characteristic-zero complement has rank 84. Scheme length cannot replace the lost geometric marking.

## 10. Authority and continuation

All original completion predicates, registered producers and reopening conditions are preserved in the 588 binding records. Shared calculations are one family even when many commitments consume them. The exact rank18 argument, crystalline gauge identification, finite-field source application and conductor push warrant fresh root/skeptical adjudication. Source proximity and successful parsing do not promote them. The successor must carry the compatible seventeen-row versus original eighteen-row fork, the integral marking and divisor equations, original CM15 nondivisorial cup, new CM19 donor, original crystalline unit gauge, global filtered/cochain identifications, original state maps, finite-field full NS and new-cycle targets, and Floer response counts.
