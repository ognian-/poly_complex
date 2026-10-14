# Qualified geometry derivations, version2

This version corrects only the Rosati saturation rationale in section4. The original sealed version1 remains preserved. The actual half-map, all exact computations and the saturation conclusion are unchanged.

# Theory405 geometry: pencil functions, actual division, and deformation guards

This advisory packet follows the frozen blind pass and root's opened Theory405 scope. It consumes all 29 assigned tests and their complete literal, discovery and source clauses. Root alone adjudicates. Exact computations, written geometric arguments, recursive proper-cycle constructions and a separately callable checker have different authority. None is automatically native or Lean verified.

## 1. An actual rational function for the conic genus-one pencil

Use the literal compatible characteristic-zero sections from Theory402, with homogeneous binary forms A_i of degree2 and B_i of degree3 satisfying B_i²−A_i³=P. On S:V²=P−u⁶ put q_i=u²+A_i and R_i=(q_i,V−B_i). The opposite sheet is R_i^-=(q_i,V+B_i). For the original pair (i,j)=(0,4), the reviewed intersection R_i.R_j=2 and absence of a common conic component imply that g=gcd(A_i−A_j,B_i−B_j) is a binary linear form. Intersection above each common base root has length two, including possible ramification multiplicities. The gcd degree is therefore one. The same argument applies to any two of the retained orthogonal E8 roots. Define

    L=(A_i−A_j)/g,  Q=(B_i−B_j)/g,
    N=L(V+B_i)−q_i Q,
    f=N/(q_i q_j).

These are actual expressions in the already specified compatible coefficient fields, not arbitrary independent conjugates. Both terms in N have weighted degree4. On R_i^- the numerator vanishes; on R_j^- it is L(B_i−B_j)−(A_i−A_j)Q=0. Thus its poles are contained in F=R_i+R_j. The numerator does not vanish identically on either positive component: on R_i it is 2LB_i, and on R_j it is 2LB_j. Since V has nonzero coefficient L, f is nonconstant. The existing primitive nef square-zero proof and the K3 nef-pencil theorem give h0(O(F))=2. Hence 1,f form the entire pencil. This supplies the missing rational pencil function in characteristic zero by a symbolic exact construction; the coefficient compositum is retained rather than falsely identified with Q.

The finite exact probe evaluates the original pair and changed valid pairs (0,6),(1,3) over the pinned split prime4177. It verifies both opposite-sheet vanishings, both noncancellations, and wrong-sign rejection. Pairs (0,5),(1,4) have gcd degrees0,2 and are rejected as inputs to this construction. These finite checks are controls for the written characteristic-zero identity, not a finite-field proof of the complex assertion.

An explicit fibre is the closure of N−lambda q_iq_j=0 after removing the fixed opposite sheets. On the chart L≠0 eliminate V and cancel q_iq_j:

    H_lambda(x,t,z) = ((lambda(x+A_i)(x+A_j)+(x+A_i)Q−B_i L)²
                      −L²(P−x³))/((x+A_i)(x+A_j)),  x=u².

The quotient is a polynomial, checked on the actual finite instances; divisibility in characteristic zero follows by substituting x=−A_i,−A_j and using the same identities. Saturation and projective closure remain essential at the base and L=0. This is a genus-one function and explicit affine elimination recipe, not an asserted already minimal Weierstrass equation.

Known branch lines are degree-two multisections. All intersections with the retained rank18 divisor sublattice are even: F has invariant part2h and its E8(-2) pairing is even. This does not prove absence of a section in the full integral NS lattice, since gluing may add an odd intersection class. The index divides2; its exact value, a Jacobian comparison, a cubic model and nonisotriviality are still required before the Pichon–Pharabod elliptic-surface algorithm can run. The rational quotient j=0 surface remains a different receiver.

## 2. A cycle portfolio for the smooth 84-dimensional fibre

Keep a=1/3 and k=-5/2. On Eplus, x=1/(T+2), y=Z/(T+2)² gives

    y²=−(9/2)x³+9x²−6x+1.

Putting r=x−2/3 yields y²=−(9/2)r³−1/3. Choose compatible coefficients κ³=−27/2 and s²=3; then X=κr, Y=sy gives the actual elliptic isomorphism phi:Eplus→Eomega:Y²=X³−1. It sends the chosen origin(-2,0) to infinity. These rational maps extend on the smooth proper curves. This uses a different coefficient field from the generic graph's cube root of3.

On A=Eplus×Eomega the four actual divisors F1,F2,Gamma_phi,Gamma_(omega phi) have Gram

    [0 1 1 1; 1 0 1 1; 1 1 0 3; 1 1 3 0].

The graph intersection is deg(1−omega)=3. Centering gives alpha0=Gamma_phi−F1−F2 and alpha1=Gamma_(omega phi)−F1−F2, orthogonal to the axes with Gram[-2,1;1,-2].

The same reduced relative correspondence and integral pi1 projectors define C. The identity CC^t=12 on the flat rank4 mixed local system holds on the generic smooth family and therefore throughout its connected smooth continuation. It is an equality of flat cohomology operators, not a specialization of an unproved integral inverse. The old relative18 divisor classes lie in ker C generically and hence throughout. Thus

    D18=C^t alpha0, D19=C^t alpha1

are two actual rational divisor-cycle constructions, orthogonal to the old18 and with Gram[-24,12;12,-24]. Their determinant432 is nonzero. They are constructed by proper pullback of the graph-minus-axes divisors on a common resolution of the actual correspondence, followed by proper pushforward to S, retaining component degrees. They are not abstract applications of Lefschetz(1,1).

The old18 specialize along a smooth path on their relative algebraic coefficient cover: the invariant10 and eight root-section divisors remain actual cycles. Their old a=2 coefficient arrays cannot simply be substituted at a=1/3. Together with D18,D19 they form a rational NS basis. The two factor classes, all20×4 products, and the two CM transcendental companion correspondences span the complete84 rational Hodge directions. Centering the latter removes their now nonzero algebraic Kunneth components. Full H4 still has134 coordinates:2 factors,80 divisor products,48 off-type mixed terms,4 T-tensor coordinates with a two-dimensional Hodge subspace.

This is a finite recursive proper-cycle portfolio and an explicit new two-divisor construction. It is not yet an84-output polynomial-ideal service. Expanding the special root-section coefficients, all saturated ideals, component multiplicities, original Pham marking and integral saturation remains. The generic40 constructor retains its separate domain.

## 3. Fixed-donor Hodge directions for the actual nonzero object

Let F=i_*nu_*O_N on X=S×A be the same nonzero normalization-pushforward object. Its ch2 is the reduced graph W0. The exact correspondence identity supplies

    W0^t(Omega_A)=−12/c² Omega_S !=0,  c³=3.

The centred and uncentred graph have the same action on H20. Suppose A is held fixed and the flat marked class[W0] stays Hodge in a deformation of S. Its transpose is then a Hodge morphism on every fibre. Applying it to the fixed nonzero Omega_A gives one fixed flat nonzero vector whose line must equal H20(S). The K3 period line is constant. Infinitesimally contraction with Omega_S identifies H1(T_S) with H1(Omega_S^1), so local Torelli forces the K3 Kodaira–Spencer class to vanish.

Therefore every nonzero fixed-A K3 deformation is already ineligible for preservation of this full marked nonzero correspondence class. This applies to any perfect object whose ch2 has that same nonzero H20 transpose. It is a receiver-specific Hodge obstruction, independent of whether the object's full Ext-to-trace map is injective. Buchweitz–Flenner's Atiyah/Chern-character diagram (mirrored math/9912245v1 lines475–535) then shows the actual object obstruction cannot vanish in such a direction. Pridham1208.3111v4's theorem retains the distinction between vanishing image and vanishing obstruction.

The known joint a-family is a hostile control to an overbroad conclusion: A varies there, and j'(2)=-11873925/4 is nonzero. Its existence is consistent with this fixed-donor obstruction. Coupled moving-donor directions, other full marked classes and genuinely different receiver objects remain eligible.

The original three rational Cech normal lifts are not closed by this result. Theory395 §33 places them on the separate extension receiver with H1(L)=10 and a two-dimensional theta space; its20-dimensional upper-right extension block is already an input. Theory397's obstructed line direction also belongs to that receiver. Neither is the same fourfold graph object, and a full-p projection is not automatically the full[W0] class. The new moment Hamiltonian adapter below does not provide those missing algebraic Cech cochains. These exact type failures, and the required map of the three cocycles into the appropriate ambient Kodaira–Spencer spaces, remain explicit.

There is also a new full-Chow constraint on the Pic0 family. For P in Pic0(A), projection formula identifies the actual twist with F tensor pA*P. Since ch0=ch1=0,

    Delta ch3=[W0] pA*c1(P),
    pA,*(Delta ch3)=8 c1(P).

The coefficient8 is the actual graph degree over A. For a non-torsion P this is nonzero in Pic(A)_Q, so these two Picard directions fail preservation of the full Chow character even though their cohomological character is unchanged. More generally the norm Pic0(N)→Pic0(A) is surjective because its composition with pullback is[8]. Its connected kernel has dimension3. Full Chow preservation requires membership in this norm kernel up to torsion, but that is only a necessary condition; ch4 and the remaining pushforward ch3 can still change. Full semiregularity of the same object remains false.

## 4. Actual Hermitian two-torsion produces an odd Rosati norm

Use the same H/F729:X²⁸+Y²⁸+Z²⁸=0 and unitary matrices M=M12M23, N=M12M23M12. The original p:H→C7 has x=−(X/Z)^4,y=(Y/Z)^14, so C7:y²=x7−1 and degree56. The elliptic quotient has U=(X/Z)^14,V=(Y/Z)^7, U²+V4+1=0, with origin(V=0,U=i). Write W=U/i. Its pointed isomorphism to E:Y_E²=X_E³−X_E is

    X_E=2(W+1)/V², Y_E=4(W+1)/V³.

At V=0,W=1 it is infinity; at V=0,W=-1 it is(0,0); the two points at infinity map to(±2,0). The probe includes these boundary branches rather than dividing by zero.

All C7 branch points are F729-rational. If a^7=-1, the original branch point has x=-a. Its pullback has four points[X:0:1] with X4=a, each of multiplicity14. Infinity pulls back to the28 points[X:1:0], X28=-1, each of multiplicity2. Consequently the actual map q_*M_*p* on the branch divisor is computed by

    14 sum_(X4=a) q(M[X:0:1]) −2 sum_(X28=-1)q(M[X:1:0]).

The seven branch-minus-infinity classes have their one relation and span the entire six-dimensional geometric J(C7)[2]. Exact elliptic group addition proves that M kills all of them; N does not, and M+N does not. In characteristic3 the group scheme[2] is etale, so the full geometric-point calculation is the full group-scheme calculation. The quotient universal property supplies a unique actual map M/2:J7→E, defined overF729 by uniqueness of descent.

Using the inherited reviewed Gram[[36,-6],[-6,60]], the actual pair(M/2,N) has Gram[[9,-3],[-3,60]], determinant531. Its Rosati norm9 is odd and prime to5. This is a composition scalar, not the degree of a dimension-changing map. Its lattice is saturated at2 in its rational two-plane, but odd determinant alone is not sufficient because Rosati pairings can be half-integral. Every order-two extension has a nonzero coset represented by (a(M/2)+bN)/2 with (a,b)=(1,0),(0,1),(1,1). Their norms are9/4,15,63/4. The first and third cannot be actual homomorphisms because their Rosati norm is nonintegral; the middle would be N/2, excluded by its actual nonzero geometric two-torsion action. Translating by the existing lattice changes these norms by integers. Therefore no order-two extension exists, and no higher2-power extension exists either. The full quaternionic Hom lattice is not computed.

The separately callable checker accepts exact bounded integers(a,b) and determines whether(aM+bN)/2 exists: precisely b even. It returns norm9a²−3ab+15b² and the actual quotient-factorization recipe. Positive(1,0), changed(1,2), negative coefficient and hostile odd-b, wrong receiver, denominator, bool and extra-key tests are recorded. Rational functions for M/2, its action on the prescribed delta7, the chosen three-factor isogeny and degree/descent remain. No primitive2-class or original physical state comparison is silently supplied.

## 5. Actual A5 formal coordinates through total degree nine

For C5:y²=x5−1 use the translated Abel map near the degree-two divisor(1,0)+infinity. Let y be the finite local parameter, x=(1+y²)^(1/5). At infinity take t=−x²/y and z=1/x, so z=t²(1−z5). The local integrals of dx/y and x dx/y give a two-variable logarithm. Its linear matrix is[[2/5,0],[2/5,2]], determinant4/5 a3-adic unit. This is an actual etale coordinate chart of the original Jacobian, unlike using two copies of the infinity parameter, whose Abel derivative is singular.

Normalize the logarithm to identity linear term and solve log([3](y,t))=3log(y,t) by order-raising composition. Every coefficient through total degree9 is3-integral. Reduction gives

    [3](y,t)=(y³−t³−y⁹−t⁹, y³−t³+t⁹) modulo degree10 and3.

A changed[2] input is independently composed against the same logarithm. The logarithm itself has denominators divisible by3, so termwise reduction before inversion is rejected. This advances the actual formal-coordinate producer, retaining the old good model, Cartier and inertia facts as inputs. It does not provide the original full95 filtered cup/recorder, coefficient3 nearby extension or singular-Witt/solid map. The finite jet is not an all-degree formula.

## 6. A nonzero higher two-primary detector target

Theory393 supplied an actual chosen C11 integral Tate2 marking, including zeta and Frobenius modulo32. Apply exterior degree7 and the explicit Tate twist3^-4. The order11 projector is(1/11)sum zeta^i; its rank is10. Choose10 columns independent modulo2 and an invertible row minor to obtain an actual basis over Z/4 and Z/8, then compute Frobenius there. Exact Smith calculations on[F−I | modulus I] give cokernel and hence fixed-group size4, with exponent2, at both levels. Thus the actual order11-invariant F3-fixed target is(Z/2)^2 at those finite coefficient levels.

The next detector is not zero by representation theory. This prevents another false target-vanishing argument for the four-torsion norm difference D. It does not compute the image of D, identify a canonical finite-level torsion cycle map, or prove injectivity on Chow. A class defined only overF243 requires the F5 fixed condition instead; arithmetic descent is retained. The complete Z5 equality is not reopened, and arbitrary CH1 generation remains separate.

## 7. Changed exceptional and cubic producers

On the actual genus-seven C15 choose d=14 or15 and the normalized Poincare bundle on J(C15)×C15. Bhosle2602.19152v1 Definition2.1 supplies the actual Picard bundle construction E_d=pJ,*(P tensor O(d infinity)); H1 vanishes for all Pic0 twists since d>2g−2, giving ranks8,9. GRR on the curve gives cohomological ch(E_d)=d+1−g−theta. For a theta twist m, the total Chern polynomial is

    c_t(E_d tensor O(m theta))=(1+m theta t)^rank exp(−theta t/(1+m theta t)).

The exact script computes four changed cases through c7. Every resulting c5 is a multiple of theta5, and all twelve original exceptional four-support cups vanish. These are actual nontrivial Picard bundles, not merely direct sums of divisor line bundles, but their higher Chern classes still do not escape the cohomological divisor algebra. No rational Chow identification or expected-dimension degeneracy surface is inferred without its separate hypotheses. The source's genus-two ACM and nodal-curve statements are not transported to genus seven.

The actual CM19 four-branch family is probed at new rational donors lambda6,8,12. Exact character counts over F191 and F191² give nonsquare discriminants and nonintegral trace²/determinant in the prescribed cyclotomic field for each. Thus the specified E-linear rank-one CM factor is excluded after every finite extension on those three fibres. The proof and original type/polarization/six mixed CH2 guards remain. Other isolated and nonrational donors stay live.

For literal cubic329 a new bounded search covers every plane contained in x5=0, not only the old directrix-containing pencil. All ten standard Gr(3,5) charts are evaluated over Q. Each coefficient ideal has Groebner basis[1], with an exact certificate sum f_i g_i=1. Hence no such plane exists over any characteristic-zero extension. This does not exclude planes outside x5=0, non-tautological Fano curves or other surfaces. The source nonzero complementary producer still has not been constructed.

## 8. A Hamiltonian normal adapter with a genuine constant kernel

On the actual moment Lagrangian, retain the global frame N_i=J T_i and metric G from404. Let n inS2, k=e3 cross n. Direct calculation gives

    G^-1 n=(2n−k)/(3−z²).

Declare a Hamiltonian insertion convention i_X omega=-df. For a scalar f(theta), the normal vector J grad_g f has its first three frame coefficients f'(theta)(2n−k)/(3−z²), and its last four coefficients zero. This is a concrete seven-by-five adapter for the actual complexified scalar modes f_j=B(e^(i theta))^j, j0..4, B(z)=(z²−1/4)/(1−z²/4). Here f'_j=i j J(theta)B^j, where J is the actual angular Jacobian.

The constant column is zero, a necessary hostile against identifying the old positive function Gram with normal insertion energy. For normalized uniform theta measure the derivative Gram is

    H_ij=i j [(68/15) delta_ij+(16/15) delta_|i-j|,1], i,j=0..4.

To derive it, put r=1/4 and change variables by the degree-two Blaschke map. On the inverse circle J=2|1+rB|²/(1−r²), and the double-cover Jacobian gives mean(J²B^m)=4[(1+r²)delta_m0+r delta_|m|1]/(1−r²). The nonconstant block is positive definite of rank4. The induced metric volume has sqrt(detG)=3−z², while n^tG^-1n=2/(3−z²), so the sphere factor in the Dirichlet energy is8pi. The A block2g_A contributes4Vol(A).

This newly declared Hamiltonian adapter is smooth at the poles and retains the metric. Its equality with the original physical response insertion is still a missing comparison; it does not compute the six disk responses, quilts or higher continuation. The existing source Maslov/diagonal Floer results are unchanged inputs. The entire abelian translation sector is zero for these theta-only Hamiltonians, rather than invented coupling.

## 9. The collision retains a nontrivial Poincare jet

In the proper Ferrand family from404, Z=p+q is a finite flat length-two conductor on the elliptic normalization. At q=p, the rank-two vector bundle over Pic0(E) obtained by restricting the normalized Poincare line to2p is an extension of P_p by P_p tensor cotangent_pE. After tensoring by P_p^-1 and choosing the one-dimensional cotangent factor, its extension class is the differential of E→Pic0(Pic0(E)) defined by the Poincare bundle. Autoduality makes that differential nonzero. The bundle is therefore the indecomposable Atiyah E2, not O²; h0(E2)=1 distinguishes them.

Consequently the collision's parabolic normalization surface is P(E2), not the trivial E×P1 obtained by forgetting the infinitesimal conductor. The actual universal parabolic sheaf chart remains flat. Locally a retained horizontal jet has beta=b+q, u=q²,v=q³, with cusp equation v²=u³ and conductor q². The derivative killed by the pinch is partial_q−partial_b. This exact local model explains why boundary section coincidence alone is insufficient global gluing data.

The full moduli-map identification, determinant-theta descent and original universal15/6 Chow localization/push still require their specified compactification. Bhosle2602.19152v1 assumes at most nodes; its seminormality and embedding results do not apply to the cusp fibre. This is a concrete new boundary-jet operand, not a blanket source import.

## 10. Octic and original marking co-consumers

Root independently supplies the original Pham involution lattice and second symmetry, giving the actual twelve-dimensional algebraic kernel and rank-four projector. Geometry consumes those results at their adjudicated authority, without duplicate execution credit. Named conic-to-Pham columns, rational correspondence target marking and integral gluing remain subject to the root result's exact residuals; the old unspecified Poincare sign is not selected by a Gram match.

Integral-history independently computes a new octic chart excess. On the leaf with resolved map[Aq x:Aq y:Czq:u:v:Dzq], the two Theory294 quadrics have factor q. On the actual Ct branches u4±i v4=0, the third equation has valuation4, so the naive inverse ideal contains an entire exceptional divisor. Its generic valuations are(1,1,4). This is a codimension-one excess, not a valid codimension-two class pullback. Refined intersection/excess corrections and all24 original marked columns remain. The pointwise and relative rank24 algebraicity theorems are completed inputs, not reopened existence questions.

## 11. Corrected source provenance and complete continuation

Exact mirrored TeX and the official arXiv record identify2609.34751 as Shi–Sui's hyperbolic p-convex Plateau paper. The inherited supplemental spelling `schur-2609.34751` is a source misbinding. Its frozen rows remain history; they cannot support Schur/Porteous claims. The independently derived divisor-algebra arguments survive on their own proofs. The actual source requires a codimension-one hyperbolic vertical graph and a scalar principal-curvature operator. The compact moment Lagrangian has real dimension7 and codimension7 in a symplectic product; neither its positive metric nor its normal frame supplies those hypotheses. The new precise producer obligation is a compatible hyperbolic hypersurface/shape/boundary model or a separately proved higher-codimension adaptation.

The source mechanism budget is spent on the actual pencil function, finite subgroup division, Picard bundles, formal coordinates, Hamiltonian insertion, Tate detector and conductor jet constructions; source reading, packaging and repeated consumer rows receive zero implementation credit. All 29 tests and every attached literal/source/discovery consumer are mapped to changed operands or precise current receiver/source probes. Local successes do not close their broader parents. New accepted questions remain pending with explicit next operands in the advisory records.

## 12. Why the new original projector does not fix the historical sign

Root's new exact algebraic kernel and transcendental projector improve the literal original marking, but remain unchanged under C -> -C. The same is true of CC^t=12 I, C^t C=12 Pi, both integral kernel lattices and all Rosati Gram tests. The two signed rational cycle correspondences C and -C are both algebraic and satisfy these constraints; their nonzero action on H20 changes sign. Consequently no combination of these newly supplied sign-invariant constraints decides an older unspecified Poincare convention. The actual graph's signed differential identity fixes its own normalization; comparing that convention to the old receiver still requires one nonzero ordered cycle image or the originally declared orientation. This is a specific current-producer ambiguity, not a claim that the actual graph has an arbitrary sign, and it leaves test88's full historical predicate pending.

## 13. Late root correspondence candidate: keep the review boundary

After geometry's main derivations, root computed `root/marking/original-correspondence-period-bound-v1.json`: bounded period-plus-norm enumeration gives candidate exact C(4 by16), C^t(16 by4), with CC^t=12I, C^tC=12Pi and the exact polarization identity. This consumes the integral role's independently evaluated ordered elliptic periods. Root explicitly requested fresh period-basis review before promotion. The geometry packet co-consumes this candidate at that authority: its completion would remove the full rational transcendental comparison residual, while ordered named-divisor columns, historical convention comparison and applicable integral gluing remain. Geometry neither duplicates the enumeration nor declares that review complete.
