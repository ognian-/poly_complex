# Theory401 geometry: actual maps, norms and marked Frobenius

This is an advisory mathematical packet, rooted at b390ddedb4248a5260cd06f0736235ec9a4ff24b. The complete twenty-test assignment, 588 original binding pairs and every source and discovery consumer remain obligations. The prospective freeze precedes the probes. Written proofs, exact finite computations and proposed callable checks remain separate. Root alone admits claims. No native constructor or original whole-parent closure is claimed.

## 1. A finite effective construction of the missing K3 maps

Keep the literal C: z^6=P(t), P=t(t^2−1)(t^2−4), D: v^2=1−r^6 and degree-six quotient to S: V^2=P(t)−u^6. The primitive-six factor and rational Chow projector completed in400 are inputs. Consider the new rational elliptic surface Y^2=X^3+P(t). P has five simple finite roots; at infinity the minimal coefficient is s^6P(1/s)=s−5s^3+4s^5. All six singular fibres are irreducible type II. The surface is rational and its section height lattice is E8: its trivial lattice is the unimodular rank-two fibre/zero-section lattice and its orthogonal complement in the rational surface Neron–Severi lattice is E8. Schütt–Shioda, §§8,11.14,11.16–11.20, supplies the precise source mechanism, height formula and base-change factor. There is no reducible-fibre correction.

Write A=a t^2+b t+c and B=d t^3+e t^2+f t+g. The coefficient equations B^2−A^3=P are serialized and checked by a Gröbner basis. The ideal is zero-dimensional of length240. A lex basis has c^3=g^2, a squarefree degree80 polynomial h(g) with nonzero constant, and formulas for a,b,d,e,f in c,g. Thus it has precisely240 reduced geometric points. h factors over Q into degrees16,16,48; each associated coordinate residue field has degree at most48,48,144 respectively. These are bounds, not computed minimal splitting fields. The short reduced formulas and full lex certificate are retained. All240 sections avoid the zero section and have height2, and they are the240 E8 roots. They generate the full rank-eight Mordell–Weil lattice by the cited source, not by a numerical rank guess.

Every root defines the actual algebraic map

    phi_A,B: C → E0, (t,z) ↦ (A(t)/z^2, B(t)/z^3),   E0: y^2=x^3+1.

At a simple zero of P, A and B cannot both vanish, since that would make B^2−A^3 vanish to order at least2. The x-coordinate has pole order2 at each of the five finite branch points. d is nonzero by the t^5 equation, hence a is nonzero; the x-coordinate has another pole of order2 at infinity. There are no other poles, so phi has degree6. The rational map extends uniquely between smooth proper curves. It sends each branch point to the elliptic origin, and its deck covariance is exact, not merely modulo translations. Identifying E0 with E:y^2=1−x^3 by x↦−x retains the actual D quotient q'(r,v)=(r^2,v), of degree2.

The sixfold base change to C makes the elliptic surface constant. Source base-change of height gives 6〈P,Q〉; on the constant surface the section height is twice the degree bilinear form. Hence the degree bilinear form of phi maps is3〈P,Q〉. A normalized Poincaré divisor pulled back by (phi,q') has mixed intersection pairing −12〈P,Q〉 on C×D. Thus its diagonal is−24 for a root map. These classes are invariant under the diagonal deck action and anti-invariant under (u,V)↦(−u,−V). On a common resolution they intersect every contracted curve trivially: contracted curves come from coordinate fibres or exceptional curves, and the normalized mixed class has zero degree on each coordinate fibre. The quotient transfer therefore gives a rational anti-involution divisor with pairing −2〈P,Q〉 after division by6. The resulting rational lattice with its retained section marking is E8(−2). The undivided proper pushforward has pairing −72〈P,Q〉 and is integral.

This gives finite algebraic equations for240 actual degree-six maps and a source-supported rank-eight height/degree structure. It does not select an ordered eight-section basis, solve all residue fields, prove that division by6 descends integrally, or compute primitive2/3 gluing against the original ordered Pham marking. Those remain successor tasks. A Nikulin-lattice resemblance is not used to bypass this integral comparison. The original Picard19 benchmark remains distinct from this rho18 K3.

## 2. Which modifications cannot repair the actual Ext obstruction

On the actual Calabi–Yau fourfold X=S×A, the completed reduced correspondence W0 has ch2-square144 and HH_{−2}(X) dimension28. Consider any simple universally gluable perfect object F with ch0=ch1=0 and ch2=r[W0]. Universal gluability means Ext^i(F,F)=0 for i<0; Serre duality then also kills i>4. GRR depends only on ch2 in the self-Euler pairing, so

    chi(F,F)=144r^2,       ext2=144r^2−2+2ext1 ≥144r^2−2.

For r=1 the lower bound142 survives arbitrary changes of ch3 and ch4, including zero-dimensional elementary modifications of a simple rank-one torsion-free sheaf on the same support. Therefore that entire specified family fails semiregularity. Tensoring by a line bundle, shifting or an ambient automorphism preserves the obstruction. A direct sum retaining K0 cannot repair it either: the old Ext2 block and its trace kernel embed into the new Ext2, with the trace restricting to the old trace. No claim is made about arbitrary cones or nonsimple objects with a different full leading class. A K0 cancellation is not a constructed perfect object.

The actual joint K3/donor family and its second jet remain useful inputs. They do not identify the three original Cech directions or kill individual mixed Atiyah products. A new family of objects must satisfy the full p, support, ch3/ch4 and corrected HKR requirements together. Lipman’s rational-singularity theorem is already a completed input for K0; it is not reread as a new simplicity proof.

## 3. Exact Hermitian composition norms

Keep H/F729: X^28+Y^28+Z^28=0, p:H→C7 of degree56 and q:H→E of degree98, with the literal maps and unitary matrices from400. Let G=mu4×mu14 be p's deck group and Hq=mu14×mu7 q's group. For F=q_*M_*p^*:J(C7)→E, its Rosati norm F F^dagger is an integer scalar [n]. Cyclicity of the H1 trace gives

    2n = sum(g in G,h in Hq) Tr(g M^{-1} h M | H1(H)).

The order of G and Hq is prime to3, but their products need not be tame; the computation never replaces a wild fixed scheme by a point count. Each nonidentity projective automorphism is evaluated by its scheme-theoretic fixed locus on the degree28 curve. A nonzero quadratic projective minor bounds its length by56. Three disjoint affine-chart calculations preserve nilpotents at infinity using powers56. Lefschetz gives trace2−length; the identity trace is702. All five matrices are evaluated exactly, with shared automorphisms cached only for identical input matrices.

The resulting scalar norms are 0,0,36,0,60. Positivity of Rosati proves the three norm-zero homomorphisms are zero, now independently of their vanishing differential. The two nonzero maps have actual scalar compositions36 and60. They are not themselves isogenies between equal-dimensional varieties; these scalars are composition norms, not their map degrees. Neither supplies the original integral Hom basis, CRT2/5 condition, delta7 kernel or degree-one cycle. Integral linear combinations and deck translates remain live candidates, and an even norm for one map does not exclude an odd-degree isogeny built from other maps.

The order-seven deck orbit of a nonzero elliptic image generates a nonzero deck-stable abelian subvariety of J7. The field Q(zeta7) acts faithfully on it, so its dimension is at least3; it is therefore all of J7. This supplies a finite explicit spanning family of elliptic images, not a selected three-factor isogeny or its degree. The odd-slope J11 receiver remains distinct.

## 4. Actual all-precision Frobenius in the original Cech marking

On C11/Z3: y^2=x^11−1 use the exact Cech-to-MW matrix T and the original Theory396 factor D=diag(1^5,2^5) from399. The original basis matrix is TD, and its cup is −D^tJD. This fixes the actual marking; no arbitrary eigenunit gauge is substituted.

On the weak completion with y inverted, lift Frobenius by

    x ↦ x^3,  y ↦ y^3(1+3x^11/y^4)^(1/2).

For omega_i=x^{i−1}dx/y, its image is the convergent sum of

    3^{n+1} binom(−1/2,n) x^{3i−1+11n} dx/y^{4n+3}.

Exact differentials give the two reduction rules

    [x^{a−1}dx/y^{2m+1}] = product(j=1..m,(2a−11(2j−1))/(11(2j−1))) [x^{a−1}dx/y],
    [x^{r+11h−1}dx/y] = product(j=0..h−1,2(r+11j)/(2(r+11j)+11)) [x^{r−1}dx/y].

Set a=3i+11n, m=2n+1 and r=3i mod11. This gives an explicit scalar series for every one of the ten nonzero Frobenius entries. The numerator and denominator progressions have steps prime to3; counts of multiples of3^j differ by at most one. Each term therefore has valuation at least

    n+1−floor(log_3(4n+1))−floor(log_3(22n+60)).

It tends to infinity. The lower envelope n+1−2log_3(30(n+2)) increases for n≥0 and gives a computable uniform tail bound. Transport by TD loses at most two valuations. The48-term probe certifies tail divisibility by3^33 in the original basis, reports twenty digits, and agrees with the independent Sage MW backend modulo3^10. All displayed entries, F and V=3F^{-1}, are integral to the certified precision, and preserve the original cup there.

Kedlaya’s actual MW Frobenius construction and the proper crystalline comparison identify this convergent formula with the actual geometric Frobenius. Thus the written result is an all-precision formula in the original marking. Exact integrality and cup compatibility also follow from the proper crystalline origin and the already proved integral unit-cup Cech basis; finite residue agreement alone is not their proof. No Lean kernel verification is claimed. The physical coefficient/state chain map and the full formal Lie/Cartier derived fibre, including negative cohomology and singular completed comparisons, remain open.

## 5. A rational Chow equality for the specific CM11 norm

For the characteristic-zero lift C11 with its infinity Weierstrass point, Fu–Herbaut, Proposition3 and the final paragraph of §6, gives q1=0 and the rational tautological ring Q[p1]/(p1^6). In particular the actual Abel curve satisfies [C11]=Theta^4/24 in CH1(J11)_Q. This is a statement modulo rational equivalence with rational coefficients; Colombo–van Geemen’s older statement modulo algebraic equivalence would not suffice.

Let alpha_i=1−zeta11^i for i=1,...,5. Fourier transforms interchange proper pushforward by alpha_i with pullback by the dual isogeny. Under the principal polarization F([C])=−Theta (the global Fourier sign cancels if another convention is selected). The divisor identity is governed by

    sum_i alpha_i alpha_i^dagger = sum_i(2−zeta11^i−zeta11^{−i}) = 11.

The corresponding symmetric divisors agree in CH1_Q: any Pic0 discrepancy is symmetric and therefore2-torsion. Inverting Fourier yields

    sum_i (alpha_i)_*[C11] = 11[C11]  in CH1(J11)_Q.

The smooth curve, infinity section, symmetric theta and all alpha_i lift over the localization of Z[zeta11,1/2] at a prime above3, whose residue field is F243. The curve has good reduction there. Specialization of Chow groups and of the proper isogeny pushforwards gives the same equality over F243. This closes the specified rational norm-difference clause. It proves neither integral equality nor equality after tensoring with Z5: the rational source theorem does not provide a denominator/annihilator bound. The nonzero order-five translation detail over F9 and its signed Picard realization remain compatible with this result because rational coefficients kill that detail. Arbitrary CH1 generation and the full integral NS/state comparison remain pending.

The root's new six-factor signed Picard carrier is consumed with its actual hyperelliptic involution, inverse pullback action and kernel ±I. It supplies finite-field geometric torsion action; its F3 norm and rational cycle class are still zero. It does not replace the actual Cech F-crystal, despite both now having explicit constructions.

## 6. Wider CM15 and CM19 candidate tests

A useful general exclusion enlarges the earlier E3-fibre obstruction without excluding arbitrary surfaces. Any morphism from a product of two smooth projective curves to an abelian variety decomposes, by the Albanese universal property, as a sum of two curve maps and a constant. Its surface pushforward is a Pontryagin product of curve classes. A rational Hodge class of a curve is a divisor-generated cohomology class by hard Lefschetz and Lefschetz(1,1). The divisor-generated cohomology algebra is stable under Fourier transformation, hence under Pontryagin product. One direct verification uses F(exp(theta))=chi(theta)exp(−dual_theta) for ample rational polarizations and polarization of the resulting polynomial identity; mixed divisor products span it. Therefore the surface class has no exceptional component outside that algebra.

It follows that the original CM15 exceptional cups vanish for surfaces dominated generically finitely by products of curves, with the corresponding actual maps to its abelian target. This applies to arbitrary curve donors in this specified product-dominated mechanism, not only E3 constraints. It is a cohomological statement, not rational equivalence of arbitrary curve classes. The same-surface nondivisorial target must escape this mechanism; the original12 supports,1001 coordinates and integral gluing remain independent obligations.

A new CM19 donor family, outside the old three-branchCM57 family, is

    Y^19=t(1−t)^18(1−lambda t), lambda≠0,1.

It has genus18 and four branch exponents(1,18,1,18). Every nonzero character has Hodge signature(1,1), so all relabelings of the prescribed CM19 type pass the necessary signature test. The literal periods of (1−t)^{k−1}dt/Y^k are B(1−a,a) 2F1(a,1−a;1;lambda), a=k/19, with the Euler integration branch retained. The exact recurrence verifies the Picard–Fuchs equation lambda(1−lambda)y''+(1−2lambda)y'−a(1−a)y=0. At0 and1 the local monodromies are nontrivial unipotents with different fixed lines: the solution regular at0 has a nonzero logarithmic coefficient at1, equal up to orientation to1/(Gamma(a)Gamma(1−a)). Thus no nonzero constant subvariation survives finite base change. This excludes a fixed CM19 factor throughout the family; it does not exclude isolated CM fibres. Finding such a fibre and its actual Hom/cycle map is now a concrete successor question, not an automatic signature promotion.

## 7. Literal moment geometry and a collision conductor

For the actual moment Lagrangian L_mu≅S1×P1×A5, the normal bundle is JTL_mu. The new connection probe computes its theta transport at q=1/2: its three-dimensional moment block has characteristic polynomial x(x^2+7/121). Parallel transport around the theta circle is exp(−2pi A), with eigenphases exp(±2pi i sqrt(7)/11); it is not the identity. The theta/phi curvature is also nonzero. A constant Fourier function Gram or pointwise whitening cannot by itself identify this normal connection.

The actual inclusion on pi1 is injective: the S1 coordinate persists in T*S1 and A5 maps diagonally. On pi2 the P1 factor maps diagonally Z→Z². Hence pi2(ambient,L_mu)=Z²/diagonal Z=Z. On a generator, the ambient first Chern number is2, so its Maslov index is4. The minimal Maslov number is4; this literal product carrier has no Maslov2 disk class. This invalidates importing the equator's two Maslov2 hemispheres. It does not compute quilts, constrained operations, all six original response terms or continuation, and does not establish an original Fourier-frame comparison.

For the collision use the explicit local family y²=x²(x+lambda), normalized by x=t²−lambda,y=t(t²−lambda). It is nodal for lambda≠0 and cuspidal at0. The gluing group is units of k[t]/(t²−lambda) modulo scalars, represented by1+ut with1−lambda u² invertible. Its exact group law is (u+v)/(1+lambda uv). After adjoining sqrt(lambda) the ratio (1+u sqrt(lambda))/(1−u sqrt(lambda)) identifies the generic group with Gm; at lambda0 the group becomes Ga. The two omitted boundary points in the P1 compactification collide into a nonreduced divisor of length2. Treating them as two disjoint conductor sections would lose nilpotent data. This is an actual local collision adapter; the original universal15/6 Chow localization and global compactified moduli/stability maps remain unconstructed.

## 8. Further exact receiver controls

The cubic329 plane sieve extends from one chart to all20 Grassmann graph charts, with each free coefficient in{−1,0,1}, using the literal integral cubic and reduction modulo101. This is a bound on these chart presentations; no claim about arbitrary algebraic coefficients or nonplane surfaces follows. Source amplification still requires a class outside its old span before it can execute.

For the actual changed supersingular receiver A=E²/F3, E:y²=x³−x, the formal parameter t=−x/y has [3](t) beginning in degree9 with unit leading coefficient. Consequently the completed A[3] algebra is F3[t1,t2]/(t1^9,t2^9), of length81 with one geometric point. Its cotangent complex is [R²→R²] in degrees−1,0 with zero differential. This supplies actual negative cohomology rather than replacing a derived fibre by a cokernel. Ordinary etale complements ignore nilpotent thickening, so removing this subgroup or its reduced support gives the same open. A comparison recovering the80 characteristic-zero puncture labels must use vanishing/nearby and derived information. This changed supersingular receiver is not an asserted identification of the original A5 integral model or its full95 cup/recorder.

Every source and discovery consumer is compared with these new operands in the accompanying records. Shared proofs count as one mathematical family. Source hypotheses that remain false do not become true merely because a related carrier is now explicit. The full integral and physical adapters remain recorded with their exact original predicates.
