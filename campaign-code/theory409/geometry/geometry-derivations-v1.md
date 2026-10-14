# Theory409 geometry advisory: actual boundary modules and higher-cycle operands

Baseline `24bf27ac18db694a66bf528c7911f9c60059a505`; the root blind adoption and prospective geometry search preceded constructor selection. The original 27 ordinal tests and all literal, source, discovery, and watched consumers are retained. All results below are advisory until independent reconstruction and root adjudication. There are no automatic promotions, native operations, new Lean proofs, or whole-parent closures. Completed rational Hodge40, special84, compact/NS marking, all-endomorphism CM15 exclusion and all-plane exclusion are inputs with zero new proof credit.

## 1. Six new completed stalks of the same nonzero W

Use the SAME reduced correspondence from403, at a=2, c³=3:

    w³=P(t)=t(t²−1)(t²−4),  w=Xu²,  V=Yu³,
    tau=ctw/(w²+c²t²),
    zeta=t(t⁴−4)(w+ct)/(w²+c²t²)²,
    Y²=X³−1.

Here tau=1/T and zeta=Z/T² at Eplus infinity. The four408 regular Koszul charts have finite Eomega coordinate; none includes its origin O. They remain correct. We first extend the finite-Eomega calculation to t=0 and infinity, then study six previously excluded points with Eomega=O.

At t=0 write Q(t)=(t²−1)(t²−4), so tQ=w³. Cancelling in the function field gives

    tau=c w² Q/(Q²+c²w⁴),
    zeta=(t⁴−4)Q²(Q+cw²)/(Q²+c²w⁴)².

The denominators are units at t=w=0, Q(0)=4, and zeta=-1 there. Since P'(0)=4, t is a formal function of w³. The actual equations V−Yu³ and tau−tau(t,Xu²) form a regular sequence with independent derivatives in V,tau. At infinity set s=1/t, u'=u/t, V'=V/t³, w'=w/t². The same formulas hold with Q=(1−s²)(1−4s²) and t⁴−4 replaced by 1−4s⁴; Q(0)=1 and zeta=+1. Thus these finite-Eomega boundary charts are also smooth graphs. Exact reduction verifies both cancellations against w³=tQ.

At the elliptic origin put r=X/Y, h=1/Y. Its smooth equation is r³=h+h³, so h is a formal function of r and 1+h² is a unit. On the normalization write u=rk. Then

    X=r/h, Y=1/h,
    w=(1+h²)k², V=(1+h²)k³.

Because the cube-root of 1+h² with constant term1 exists in characteristic zero, change k by that unit and change r by its inverse. After this invertible change V=k³ and u=rk. At each of t=±1,±2, the implicit t equation depends only on k⁶ and r. The tau formula has leading unit times k², with higher terms a power series in r,k²,k³. The formal inverse function theorem, with r,V fixed, replaces tau by k². The completed image ring is therefore

    A2=k[[r,rk,k²,k³]] inside B=k[[r,k]].

At t=0 and infinity the cancelled tau formula instead has leading unit times k⁴, and its higher terms belong to k[[r,k³,k⁴]]. Formal inversion gives

    A3=k[[r,rk,k³,k⁴]] inside B.

These are identifications of the actual completed image, not an analogy to the older conductor model. B is finite birational over each ring and regular, hence its normalization. The fraction field contains k=(rk)/r. In A2 the sole missing monomial is k, giving length(B/A2)=1 and conductor (r,k²) in B. In A3 the missing monomials are k,k²,rk²,k⁵, giving length4; its conductor is (r²,rk³,k⁶). The exact semigroup enumeration is checked beyond its conductor region and the elementary conductor argument proves the unbounded statement. Across these six specified points the normalization quotient lengths sum to12. No claim is made that these are every global singularity or self-intersection of W.

### Actual finite resolutions and local self-Ext

Uniformly write m=2 or3 and ambient completed regular ring R=k[[r,u,v,s]], where v=k^m, s=k^(m+1), u=rk. Let T be the m×m companion matrix of k^m=v on the ordered B-generators 1,k,...,k^(m−1). Set A=uI−rT and C=sI−vT. The explicit complex

    0 → R^m --(C,-A)^t→ R^(2m) --(A,C)→ R^m → B → 0

is exact. First quotienting by the monic u operator leaves a free module over k[[r,v,s]]; the subsequent operator is monic in s. This is the matrix Koszul resolution for two commuting polynomial variables, so its exactness is not inferred merely from d²=0. The script verifies d²=0 and the B-valued generator relation.

After applying Hom_R(-,B), put D=(kI−T)^t. It has rank m−1 and a unit maximal minor, so im(D) is a direct rank-(m−1) summand of B^m. The last differential has image (r,k^m)im(D), hence

    Ext^0_R(B,B)=B,
    Ext^2_R(B,B)=B ⊕ (B/(r,k^m))^(m−1).

Thus the finite local Ext² torsion lengths are2 at each of four ordinary branch values and6 at each of t=0,infinity, total20 on these six stalks. Ext¹ has generic rank2, but is not asserted to be a free rank2 normal bundle. For example m=2 gives Ext¹≅B⊕(r,k); the rank alone would lose its nonfree point. These stalk computations concern F=normalization pushforward. Replacing F by O_W changes its number of minimal generators, from2 or3 to1, and is rejected.

No global Ext² increase by20 is inferred: local-to-global differentials and gluing must be computed. The old global ext²≥156 and full trace-kernel bound≥128 are completed inputs. This new finite-resolution operand is precisely what the reduced obstruction computation lacked at these boundary points.

### A real smooth-locus conormal/Atiyah transition

On the dense smooth graph put g1=V−Yu³ and g2=T−Tg. Under t↦1/t and T↦1/T, the generators transform by

    g1' = t^-3 g1,  g2' = −g2/(T*Tg).

On W the conormal transition is diag(t^-3,−Tg^-2), with determinant Atiyah Cech form −3dt/t−2dTg/Tg; the normal determinant has the opposite form. This is an actual overlap cocycle for the same ideal. At Eomega=O the multiplication h*g1=hV−u³ is not an invertible transition, exactly where the finite normalization modules must replace a global normal-bundle shortcut. Buchweitz–Flenner's trace diagram and Pridham's filtered obstruction theorem require the full perfect object and the glued Atiyah class; this one determinant cocycle does not provide the full matrix or the original three Cech cochains.

## 2. An explicit CM11 Bloch prechain with the prescribed boundary

This is new chain data, not new credit for the already established equality4D=0. Work first over F243, containing ζ=ζ11, on the actual C:y²=x11−1 with Weierstrass origin∞ and Abel map j:C→J11. For integral cyclotomic endomorphisms a,b, let

    m_ab(P,Q)=[a]j(P)+[b]j(Q),  f(P,Q)=x(P)−x(Q).

The actual divisor of f on C×C is

    div(f)=Delta+Gamma_iota−2(C×∞)−2(∞×C).

At generic zeros, the two sheets are distinct since characteristic is not2; at a generic infinity fibre, x has a pole of order2. The intersection of the infinity fibres is codimension2 and changes no divisor coefficient. Define H(a,b) as the proper push of the graph precycle of f along m_ab. It is a codimension4 cubical precycle on the fivefold J11, with boundary convention zero-minus-pole. Its boundary is

    ∂H(a,b)=Q(a+b)+Q(a−b)−2Q(a)−2Q(b),
    Q(a)=[a]_*[C].

This retains all proper-push multiplicities. It does not call a Rosati norm the degree of a map of unequal dimensions. Equivalently, resolve the rational graph on the smooth proper surface; exceptional curves over indeterminacy have point image in J and give zero one-cycle pushforward. The graph meets the two cube faces in codimension1. Proper push preserves admissibility; dimension-dropping image components contribute zero by the actual cycle pushforward rule. This supplies algebraic precycles even in degenerate a,b cases.

Put B(a,b)=Q(a+b)−Q(a)−Q(b). The explicit four-term integral identity is

    2B(x,y+z)−2B(x,y)−2B(x,z)
      = ∂[H(x+y,z)+H(x+z,y)−H(x,y−z)−2H(y,z)].

Let S_j=Σ_(i<j)ζ^i, j=0,...,10. Sum that certificate at (x,y,z)=(1,S_j,ζ^j). Since S_0=S_11=0, its boundary is −Σ_j 2B(1,ζ^j). The actual cycle equalities Q(ζ^j)=Q(1), Q(−a)=Q(a), and Q(ζ^j a)=Q(a) follow by precomposition with automorphisms of C. Hence

    Σ_j 2B(1,ζ^j) = 2Σ_j ∂H(1,ζ^j) − 4D,
    D=Σ_(i=1)^5 Q(1−ζ^i)−11Q(1).

Adding 2Σ_j H(1,ζ^j) to the telescoping certificate gives an explicit55-term prechain Z with ∂Z=4D. Every term's integer coefficient and ten integral cyclotomic coordinates of a,b are serialized. The exact program expands its boundary in the free cycle-symbol group modulo precisely the genuine ±ζ automorphism equalities and verifies4D. Replacing f by1/f fails the orientation test, returning−4D.

The current actual receiver is T=5D0 overF3, where D is the base extension of the descended invariant cycleD0. Proper trace F243/F3 of Z gives

    ∂Tr(Z)=4Tr(D)=20D0=4T.

Thus the requested actual boundary operand4T is now produced. This does not determine the oriented etale realization of Z, identify its integral cochain with the frozen detector basis, or select one of the four prior Bloch/Bockstein candidates. Those remain exact next operands. The chain is a precycle whose boundary is prescribed, not a closed higher-Chow class.

## 3. Eight common p-adic conic labels and nontrivial family monodromy

All eight original402 Hensel branches now live simultaneously in the same Q4177, using the retained model, g residue and c residue for each. Newton lifting at32 digits verifies every seven-coefficient section identity B(t)²−A(t)³=P(t) to at least31 digits, and reproduces every original residue. Unlike unrelated coefficient calls, these are one field embedding of the joint finite etale algebra

    Q[g3,g382,g860,g1083,c0,...,c7]/(f1(g3),f0(g382),f0(g860),f0(g1083),ci³−g_label(i)²)

localized at the supplied common prime. A finite etale algebra is not silently called a field; the common p-adic evaluation selects a field component. Its primitive-element description and a compatible complex place have not been computed. The old degree192 partial field remains an input; none of its unadjoined labels is claimed complete by numerical sorting.

For the actual relative conics c*u²=t*z, V=d*u*(t²+ep*a*z²), d²=c and d⁶(a+ep)²=−1, a positive loop around a=−ep sends d to exp(−2πi/3)d. On six ordered coefficient roots the exact permutation is j↦j−2 mod6: order3, two orbits. The coefficient-label permutation representation has fixed rank2 and nonfixed rank4. The other finite punctures do not branch that coefficient; infinity gives the inverse loop. These are actual algebraic-family label monodromies, not a supplied full H2/relative18 matrix. A globally fixed set of individual labels cannot be assumed without a cover or monodromy action.

For each of the three original finite-field ordered pencils [0,4],[0,6],[1,3], the exact equations Q0,Q1 overF4177 were tested for a projective section with coordinates constant in lambda. Coefficients in lambda generate the unit ideal on all four projective affine charts. Thus there is no such constant-coordinate section in those presentations. Nonconstant rational sections, the characteristic-zero index, and the complete historical common complex marking remain open. This does not re-credit the separate fifteen new index-two pencils.

## 4. Actual raw-W algebraic terms and the integral40 implication

The403 portfolio fixes F1={(-2,0)}_Eplus×Eomega and F2=Eplus×{O}_Eomega. The same reduced W has degree3 toS: a generic S point admits exactly the three cube roots w ofP(t), each determining the two elliptic points. Its degree8 toA follows from four generic points of C over Eplus (proved below), then two values of u from u²=w/X for each fixed Eomega point. For a generic fixed Eomega point (X,Y), its projection toS is the Cartier curve V−Yu³=0 of class3h. The Eplus coordinate is determined on the dense curve, so the push has generic multiplicity1. For a fixed generic Eplus point, use C:w³=P(t)→Eplus. Its coordinate T=(w²+c²t²)/(ctw) has poles of order2 at t=0,infinity and order1 at each of±1,±2, total8. T:Eplus→P1 has degree2, so C→Eplus has degree4. The four generic t-values give four members of |h| onS. Thus the other contraction is4h. With the axes above,

    C=[W]−8[pt×A]−3[S×pt]−h⊗(3F1+4F2), h=Bplus+Bminus.

The same integral correction holds for sigmaW, since the CM automorphism preserves axes. This independently reconstructs the403 algebraic-term formula from actual generic fibres; it does not change the full raw graph character.

The408 polarized-product receipt reports index1 for centered(C,sigmaC) in the primitive integral transverse Hodge lattice. NS(A)=U is unimodular, so H2(A,Z)=U⊕W integrally. Consequently the NS(S)⊗U piece and H2(S)⊗W piece have no inter-summand gluing. Since T(S) is primitive, the integral Hodge intersection in the latter is the actual integral transverse lattice used by408. If root's new conic equations generate all primitive NS(S), axes, those divisor products, and these two integral graph differences therefore generate the full integral Hodge40 lattice. Root owns the new index1 equation proof; this packet does not independently promote that conditional producer.

The changed producer is now concrete: root's `second-conic-actual-output-v2.json` reconstructs the seed `(anti49+anti52−tau4+tau5)/2` over the exact degree192 tower and verifies its equations, smoothness, containment and every primitive residue. The seed equals the one used by `second-conic-orbit-output-v2.json`, whose twelve actual automorphism images have index1 in primitive NS. `consume_root_NS_v1.py` verifies this interface and pins these files, the174-divisor catalog, and the48-valid/9-hostile integral40 service evidence. Independent acceptance of that reconstruction and its declared marked automorphisms is still required. The earlier candidate evidence is preserved by root rather than retroactively rewritten. This is a new usable conditional producer for the forty integral generators, not a completed common-family or original Work2 comparison. Signed integral divisor recipes for the two old named target classes do not supply their individual irreducible conic ideals.

## 5. Twisted target equations and a failed explicit-isogeny mechanism

Take a³−a−1=0 overF3. Write X=x0+x1a+x2a², Y=y0+y1a+y2a². Expanding Y²−X³−X modulo the cubic gives three explicit affine equations for the actual Weil restriction B=Res_F27/F3(Eprime). Its compactification is the Weil restriction of the smooth projective Eprime, not the naive projective closure of the affine equations. The product of the three geometric elliptic principal polarizations is Galois-invariant and descends to its canonical principal polarization, type(1,1,1).

The source2609.32065 Theorem Smith suggests factoring the difference of hyperelliptic defining polynomials to obtain a correspondence. On the actual J7/Eprime receiver this is x7−1−z³−z. Exact factorizations overF27 andF729 give one irreducible factor. More strongly, over an algebraic closure rescale z to Artin–Schreier form. A rational root could have no finite poles and would need pole order7/3 at infinity. This is impossible, so the Artin–Schreier cubic is geometrically irreducible. Its only full fibre-product correspondence factors throughP1 and acts by zero onH1. This closes the particular direct divided-polynomial route on the actual donor, not the408 odd-isogeny existence theorem. A different algebraic correspondence, explicit odd degree, pullback polarization/Rosati matrix, and original NS40/state maps remain.

## 6. Different CM donors and a new nonplanar cubic obstruction

For n=2,3 the actual different donor D_(15n):y²=x^(15n)−1 maps toC15 by (x,y)↦(x^n,y). The genus is14 or22, degree2 or3, and the pullback of x^(j−1)dx/y is n*x^(nj−1)dx/y. These are actual H1 maps; their Jacobian kernels have dimensions7 and15. The quotient maps arise from the proper factors x^n−z of x^(15n)−z15, implementing the source divided-polynomial mechanism on new donors. Their Abel curves push to n[C15], and their Pontryagin surfaces to n² times the old class, so all twelve exceptional supports remain zero on this declared family. This does not exclude non-tautological cycles or other maps on those donors. Separately, the smooth Fermat degree15 surface has H1(O)=0 by the projective hypersurface sequence, hence trivial Albanese; that concrete nonproduct surface cannot supply any nonzero map toJ15 or the required four H1 maps.

For CM19 the new equianharmonic donors lambda²−lambda+1=0 were tested at both residues135,95 of the good prime229. Character counts overF229 andF229², with the norm-compatible character relabelling, give determinant229, nonsquare discriminant, and nonintegral trace²/determinant in Q(ζ19). A rank-one E-linear factor would require an E-rational Frobenius eigenline; and a finite extension could merge eigenlines only if their ratio were a root of unity, forcing the last ratio integral. Thus this specified pair of donors is excluded after every finite extension. This neither classifies all CM19 donors nor produces the six mixed CH2 supports.

On literal cubic329, every reduced irreducible degree2 surface spansP3 and is a quadric q=0. Restricting the cubic equation to thatP3 gives F=q*l. If l≠0 the residual l=0 is an actual plane inX; if l=0 the entireP3 lies inX and again contains a plane. The completed all-plane exclusion therefore rules out every such nonplanar quadric, including quadric cones. The exact local colon test verifies the residual linear component. Higher-degree nonplanar surfaces, non-tautological categorical classes and arbitrary virtual cycles remain eligible; planes receive zero new execution credit.

## 7. Actual conductor tangents, nonexact Floer and arithmetic operator guards

For the same proper conductor family, the408 ideal presentation M(a,b) has entries in the local maximal ideal at a=b=0. Its a and b derivatives have independent constant matrices. Any infinitesimal row/column gauge UM+MV vanishes modulo that maximal ideal, so the two directions are independent module deformations. This is checked at the cusp and two nodal values. The independent elliptic Pic0 direction gives tangent dimension3 for the actual family whose base is b²−sab−a³=0 times a smooth curve. No miniversal-hull assertion follows merely from tangent independence; global fine-moduli/theta descent and universal15/6 remain.

For the SAME compact moment L=S1×S2×A in its actual Weinstein neighborhood, take a nonzero constant1-form eta on an A circle and the inherited scalar f_k(theta). The closed form epsilon(df_k+eta) never vanishes because its independent A component is nonzero. Its graph is therefore disjoint from the zero section, and the local Floer intersection complex is zero. Each graph is weakly exact in the cotangent neighborhood: its inclusion is a homotopy equivalence and pi2 of the pair vanishes. The old exact graph rank64 comparison is not Hamiltonian-continuation invariant across this nonexact deformation. As a separate exact cellular check, a rank-one F5 local system of holonomy(2,1,1,1,1) on the torus factor has an acyclic Koszul complex; tensoring withS2 remains acyclic. No global original-ambient bubbling, physical insertion coefficient, six constrained responses or quilt/Cech map is inferred.

On actual A5/F3, the old positive-degree deRham Frobenius is nilpotent. Computing the new operator1−F on every exterior degree gives kernel/cokernel dimensions(1,0,0,0,0), different from the retained F-fibre dimensions(0,2,5,4,1). A proposed syntomic/nearby adapter must specify F versus1−F, Tate twist, filtration and coefficients. Neither graded calculation supplies the actual integral derived chain fibre, original rank10/full95, or coefficient/state/solid comparison. The new CM11 prechain uses the separate prime2 etale detector and cannot identify this coefficient3 object.

### Direct pass on the original rank10 C11 crystalline module

For M=H1_crys(C11/Z3) in its actual original Cech marking, the retained integral operators satisfy FV=VF=3. The script consumes the original marked reductions and verifies that F and V modulo3 each have nilpotency index5. In particular1−F and1−V are actual integral isomorphisms, since their reductions are invertible and M is finite free overZ3.

For every r≥1 define the actual linear Nygaard lattice N^r={x∈M:F(x)∈3^rM}. Injectivity ofF and FV=3 give N^r=3^(r−1)V(M). Under its lattice parametrization z↦3^(r−1)V(z), the map inclusion−F/3^r is3^(r−1)V−1. At r=1 this is invertible by the verified nilpotency ofV; for r≥2 it reduces to−1. Thus the literal two-term linear Nygaard fibre is acyclic for every nonnegative twist, including r=0 with1−F. The program checks r=0,1,2,4 and records the proof for allr. An ordinary F=1 summand is an explicit hostile to the nilpotency guard. This is the ORIGINAL rank10 crystal operand, not A5. It still does not identify the total syntomic/deRham complex, singular derived-Witt tower, full95 or physical state map.

## 8. Actual octic thick crossing and remaining24 columns

The integral agent's new original-chart overlap proves equality of the x- and y-eliminations on qDelta=0 and identifies the boundary Delta with a unit times z8. On its smooth two-parameter transverse slice the actual divisor is q*z8=0, with cycle Dq+8Dz. The branch intersection ideal(q,z8) is a regular sequence with quotient length8. Its Rees equation is z8*U−q*V, and its normal cone has base length8 and polynomial fibres inU,V. The mixed term in the negative square is consequently−16 DqDz. Replacing z8 byz loses seven units of intersection multiplicity even though reduced support agrees.

This is a new local intersection operand for the full excess calculation. It is not a claim identifying Dq,Dz with all named global exceptional divisors, and does not supply the a=0/u=0/v=0 charts, global refined Segre class, or24 original marked columns. The old conditional −(E1+E2a+E2b+2E3)² formula remains conditional on precisely that global normal-cone identification.

## 9. Authority and next frontier

All original predicates remain pending unless root independently accepts a fully literal subclause. The strongest new operands are the same-W boundary normalization modules/resolutions and actual CM11 prechain. Their next receivers require genuine global Ext/Atiyah gluing and an oriented etale cochain evaluation respectively. The full integral40 equation result is conditional here on root's NS reconstruction. The family/common complex marking, actual odd-isogeny equations, non-tautological mixed cycles and original24 octic columns remain live. Search and reading evidence, changed valid receivers, hostile tests and estimated effort are separate from mathematical authority; companion consumer rows receive zero independent execution credit.
