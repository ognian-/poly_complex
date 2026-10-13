# Theory399 geometry: reduced correspondences, marked cohomology and full detectors

Baseline `84a1dc9a1c972f8bf0ffc7933d5b828a90f49bcd`. This is advisory research after the frozen blind packet. Root alone promotes atlas results. Exact probes certify the displayed finite algebra; arguments about proper maps, cohomology and source hypotheses are written proofs requiring review. No full benchmark, broader parent, native constructor, or original compound binding is declared complete.

## 1. The K3 correspondence has a reduced integral producer

Keep the actual surface S: V²=P(t)−u⁶, P=t(t²−1)(t²−4), and the actual curves C:z⁶=P(t), D:v²=1−r⁶. The predecessor map is f(t,z,r,v)=(t,zr,z³v). The maps to A=E+×Eomega are p:C→E+ of degree8 and q:D→Eomega of degree2, with q(r,v)=(r⁻²,v/r³). All predecessor field, form and Picard-rank arguments remain inputs.

The simultaneous involution j:(z,r,v)→(−z,−r,−v) fixes f,p and q. Thus the previous image cycle is not generically reduced: Z=2[W]. This is exactly the generic multiplicity. On the image, the Eomega coordinate X recovers w=z²=Xu². Given f and g, z has precisely the two choices ±sqrt(w), and r=u/z,v=V/z³ are then determined. The other two possible values of w in f's degree6 cover change X, so no further generic identification occurs. The normalization of W is birational to (C×D)/j. Let Y be a common resolution on which f0:Y→S and g0:Y→A are morphisms. Their degrees are3 and8, respectively, and

Z0=(f0,g0)_*[Y]=[W] in CH²(S×A),     Z=2Z0.

The quotient before further resolution has twelve A1 singularities. The involution on C has six fixed points by Riemann–Hurwitz, that on D has two, and its action at each product fixed point is (−1,−1). Invariant one-forms have dimensions4+1=5. Invariant two-forms have dimension4·1+6·1=10. Rational double points and further point blowups preserve q,p_g and chi, so chi(O_Y)=1−5+10=6. No claim about the final resolution's canonical self-intersection is needed.

The reduced differential trace is

(Z0)_*(dt∧du/V)=−c² omega+∧omegaomega,     c³=3.

This is half the old trace because the actual image multiplicity was two. It is an integral cycle, not formal division of an unknown integral class.

## 2. Exact polarization and a prescribed transcendental projector

Write A1=r_B dr_B/s_B and B1=dr_B/s_B on the genus-two quotient of C, and d=dr/v on D. On these forms p*omega+=A1−B1, p_*A1=4omega+, p_*B1=−4omega+, q*omegaomega=−2d and q_*d=−omegaomega. The generator h of the degree6 cover of S acts on (A1⊗d,B1⊗d) by diag(1,zeta3²). Its norm is diag(6,0). Consequently

g_* (sum h^k) g* = (-4,4) diag(6,0) (-2,2)^t =48

on H^(2,0)(A). Passing to Z0 on both sides divides this scalar by four, giving12. The predecessor proof identifies the simple rank4 transcendental Hodge structure T(S) with W=H¹(E+)⊗H¹(Eomega); its Hodge endomorphism field is Q(zeta3). Equality on the holomorphic line identifies an element of this field, so the scalar calculation gives the full rational Hodge identity, not merely one matrix entry.

Use the actual integral projectors pi1_E=Delta_E−E×0−0×E and define C=(pi1_E+ tensor pi1_Eomega) composed Z0. The rational (1,1) part of W is zero because the two elliptic curves are not isogenous. Hence C kills NS(S), and its transpose maps W into T(S). We obtain

C C^t=12 Id_W,     C^t C=12 pi_T(S).

Thus the explicit algebraic correspondence C^t C/12 realizes the prescribed transcendental identity projector in rational cohomology. Its cohomological square equals itself. Chow idempotence has not been proved. Since C and its transpose are integral cycle operators and cohomology lattices are torsion-free, their restrictions give an isomorphism of transcendental Z_ell lattices for ell different from2 and3, with inverse C^t/12 and polarization similitude12. Ordered integral Pham marking and the2/3-primary gluing remain.

There is a useful integral discriminant bound even before the ordered Pham map. Since the two elliptic curves are not isogenous, NS(A) is the unimodular hyperbolic plane and T(A)=U plusU is unimodular. The lattice C^t T(A) inside T(S) has Gram12 times that of T(A), so e² disc(T(S))=12⁴, where e is its integral index. Consequently disc(T(S))=d² with d a positive divisor of144, leaving fifteen possible magnitudes. More strongly, if x belongs to T(S)^dual, then (Cx,y)=(x,C^t y) is integral for every y in T(A), so Cx lies in T(A) and12x=C^t Cx lies in T(S). Thus the discriminant group is annihilated by12. This is a genuine integral bound, not saturation, a chosen discriminant form or a computed ordered basis.

The two actual CM companions C and sigma_Eomega C have trace-pairing Gram [[24,-12],[-12,24]], using Tr_T(C_i^t C_j)/2. This is an explicit positive metric on the two-dimensional rational Hodge-map space. It does not assert that the displayed pair is a saturated integral basis of all Hodge maps.

## 3. Equations, divisor rows, Mukai components and an actual deformation

The reduced graph has a concrete saturated ideal on an affine chart. Put w=Xu², where (X,Y) are Eomega coordinates and (T,Z) are E+ coordinates. Besides the three surface/elliptic equations, impose

V=Yu³,
ctwT=w²+c²t²,
3tw²Z=c(t⁴−4)(w+ct).

The ideal saturated by t*u*X has dimension two. The unsaturated ideal differs from it: simply clearing denominators introduces unwanted boundary components. `k3-graph-ideal-v1.json` contains the full equations and exact saturated Groebner basis. Projective closure and resolution still belong to the proper geometric construction. This is an actual algebraization/ideal comparison for this compiler input, not identification with every historical definable-jet receiver.

There are now24 explicit rational curves on the literal double sextic

V²=tz(t²−z²)(t²−4z²)−u⁶.

For each of the six lines t=a z, a=0,±1,±2,infinity, take V=±i u³. For b=-2 with d=1, and b=2 with d=3, choose the three cube roots s satisfying s³=i d; set k=s². The conic u²=k tz splits as

V=epsilon*u(t²+bz²)/s, epsilon=±1.

The polynomial identity is P6+d²t³z³=tz(t²+bz²)², and k³=-d². Each component is a smooth rational curve, hence has square−2 on S. Opposite components over a line meet with total multiplicity3. Components over distinct lines meet once when their signs agree and otherwise not at all. Opposite conic components meet with multiplicity6: once at each endpoint0,infinity and at four other simple zeros of t²+bz². Distinct conics meet only at0,infinity; their tangent slopes are different, so every pair of their components has intersection2. For a finite nonzero branch root a, the line/conic intersection is2 precisely when epsilon_line*epsilon_conic=−(a²+b)/(da), and is0 otherwise. At0,infinity it is1 for either line sign.

The exact24-by24 Gram has rank10; ten selected independent curves have determinant−2304. The primitive kernel against h has rank9. These are explicit equations and primitive rows, not all eighteen NS classes or the previously abstract twelve coinvariant directions. In fact these curves remain invariant as sets under the symplectic involution g², so they cannot supply every missing eigendirection. A compatible seventeen-row target and the original Picard-nineteen carrier remain separate obligations.

Let K0=R(f0,g0)_*O_Y. It is perfect on the smooth fourfold S×A and has ch0=ch1=0, ch2=[W]. GRR gives ch3=−(f0,g0)_*K_Y/2. Since td(S×A)=1+2pS*[point], the integrated top component is

integral ch4(K0)=chi(O_Y)−2 deg(f0)=6−6=0.

The square-root Todd correction adds deg(f0)=3, so integral v4(K0)=3. The old object had chi9 and deg(f)=6, hence integral ch4=-3 and integral v4=3. Thus halving its ch2 cannot be implemented by halving its entire K-class: K_old is not2K0. The full ch3 cycle, top Chow class rather than its degree, Ext² and prescribed p remain uncomputed.

An actual joint deformation is now available. Replace P by t(t²−1)(t²−a²) near a=2, retain c(a)³=a²−1, and use

E+_a: Z²=(T+2)(T³−3T+k(a)), k(a)=2(1+a²)/(a²−1).

The covers, quotient and maps vary algebraically after this etale local basechange. A common relative resolution after shrinking provides a family of perfect pushforward kernels. Its joint Kodaira–Spencer direction (kappa_S,kappa_A) therefore has zero Atiyah obstruction. The exact derivative j'(2)=−11873925/4 is nonzero, so the donor must vary: this is not a lift with A held fixed, nor one of the three original Cech directions without an explicit coordinate comparison. The source cap-trace theorem does not upgrade this one family to semiregularity or all mixed higher products.

## 4. A genuinely closed Gamma-period cycle

Take gamma_C from t=0 to1, with z=P(t)^(1/6)>0. Both endpoints have z=0 and are fixed by sigma_C:z→zeta6 z. Thus delta_C=(1−sigma_C)gamma_C is an integral closed one-cycle. On D take gamma_D from r=-1 to1 with v=+sqrt(1−r⁶), and tau_v(r,v)=(r,−v). Both endpoints are fixed by tau_v, so delta_D=(1−tau_v)gamma_D is an integral closed one-cycle with period

integral_delta_D dr/v =4 integral_0^1 dr/sqrt(1−r⁶)= (2/3) B(1/6,1/2).

The product lies in the finite chart where f is polynomial. Its pushforward is an actual integral two-cycle on S, with nonzero period

(1−zeta6^-2) [integral_0^1 dt/P(t)^(1/3)] [(2/3)B(1/6,1/2)].

The analytic lane independently encloses this complex period. This two-cycle is not an algebraic divisor cycle: its holomorphic two-form period is nonzero. The graph correspondence in CH²(S×A) is a different algebraic cycle. The quotient push q_*(delta_C×delta_D) is integral; no division or primitive marking is inferred.

## 5. Full25 and full40 numerical cycle detectors

For the actual J11/F3, keep the predecessor crossed algebra and the full25 actual divisor recipes. A curve B_alpha=alpha_*C11 has divisor functional D.B_alpha=Tr(D alpha alpha^dagger)/2. This orientation follows the projection formula; alpha^dagger alpha cannot replace alpha alpha^dagger without commutativity. Evaluating the actual Lang powers alpha=(1−F)^n, n0..4, against all25 divisors gives five independent rows, with theta degrees5,20,110,680,4430. Since the F3-fixed divisor rank is five, these actual F3 curves span the full rational F3 numerical curve space. Linear polynomials1−nF only give rank two, a useful failure control. The five CM curves' Frobenius sums equal11C numerically against all25 detectors; this sharpens the old five-detector statement but does not prove integral Chow equality.

On J7, the actual Frobenius polynomial is T⁶+27 and F⁶=-27. Use Q(zeta7)[F;sigma], sigma(zeta7)=zeta7³, Rosati F^dagger=3/F. From actual endomorphisms u=zeta7^k F^j, the divisors (1+u)^*Theta−(1+3^j)Theta represent u+u^dagger. Exact trace algebra selects fifteen independent actual divisors over F729, with positive Rosati Gram. Supersingularity bounds geometric NS by15, so they span NS(J7)_Q. Their F3-fixed subspace has rank3, and the first three Lang powers of C7 give three independent functionals.

Now use the actual degree-two quotient phi:J7×J11→B. Slopes1/2 on J7 and1/5,4/5 on J11 rule out cross Hom over every finite extension. Hence NS(B)_Q has dimension15+25=40. Take the norms under phi of the forty factor divisors. Translation acts trivially numerically, so phi*Norm_phi(D)=2D. These are forty actual rationally independent divisor recipes on B, not an asserted saturated integral basis. The eight actual F3 curves obtained by pushing the three J7 and five J11 Lang curves into B pair with these detectors by twice the two factor blocks. Their rank is eight, the entire F3 numerical dual. This is a complete rational detector comparison for these curves; the original degree-one integral pair, prescribed isogeny equations and arbitrary Chow kernel remain separate.

The strict bounded service `curve_pairing_service_v1.py` accepts an actual polynomial alpha(F), verifies it is an isogeny using its exact Frobenius polynomial, and evaluates these numerical pairings on the written actual cycle recipe. Its schema rejects other fields, nonintegers, zero/noncanonical coefficients, degree or size overflow, and non-isogenies. Positive, changed and hostile requests run in the receipt. It returns neither a saturated NS basis nor a decision procedure for equality in Chow.

## 6. Marked characteristic-three cohomology and retained torsion

There is now an actual integral Cech marking on C11/Z3. Cover the curve by U0=C minus infinity and Uinfty=C minus the two points x=0. Write t=1/x and s=y/x⁶ on Uinfty; s²=t−t¹². Use alpha_j=x^(j−1)dx/y, j1..5, and Cech functions f_j=y/(2x^j). Their derivatives split as

d f_j=((11−2j)/4)x^(10−j)dx/y + (j/2)x^(−j−1)dx/y.

The first term is the U0 form, and minus the second is the Uinfty form. The latter is regular on Uinfty: near infinity its order is nonnegative. The functions have the required five pole orders in H¹(O); residues of f_j alpha_i at the two x=0 points give delta_ij. Thus these ten classes form a perfect symplectic integral de Rham basis. Their restriction to the affine MW basis x^i dx/y is the explicit diagonal/permutation matrix in the receipt. The coefficients9/4 and3/4 explain the earlier apparent denominators.

Actual Sage MW Frobenius computations at precisions8 and12, transported by this exact matrix, give integral F and V=3F^-1, F^t J F=3J to the recorded precision, and the expected polynomial T¹⁰+24T⁵+243. The two computations agree modulo3⁶. The exact Cech/basis statement is written mathematics. Numerical p-adic coefficients are finite precision backend results, not a formal all-precision Frobenius proof. The literal Theory396 marking is now compared explicitly, not left implicit: its eta_j uses y/x^j, hence eta_j=2 beta_j, while the five holomorphic forms are unchanged. With D=diag(1,1,1,1,1,2,2,2,2,2), its MW matrix is T D. Its cup uses residue at infinity, the negative of the two x=0 residue convention above, so its exact cup is -D^t J D, the original block matrix with off-diagonal -2 and2. Actual Frobenius and Verschiebung transported to this literal basis reduce to the original Theory396 matrices modulo3, and preserve the original cup to the recorded precision. Thus this is an actual finite-precision crystalline lift in the original Cech marking, with no arbitrary unit gauge left in that finite computation. An all-precision proof and original physical coefficient/state chain map remain separate.

For the actual order-five class t with F(t)=-t, the Lang map acts by2 and H=(1−F)(1−V) acts by3 modulo5. Every Lang-power push of the old translation difference remains order five because the Lang isogeny has degree268, a unit at five, and the predecessor Chow inverse applies. The theta-Albanese multipliers are d_n−3^n, giving4,2,1,3,4 modulo5 for n0..4. Thus the newly complete numerical basis still has explicit nonzero integral Chow details invisible to every numerical divisor pairing. Their coefficient-Galois eigenvalue remains−1 and their norm to F3 remains0; rational coefficients kill them. Neither numerical completeness nor the new Cech basis can erase this field/coefficient distinction.

## 7. CM15 and CM19: changed donor families with exact bounds

For CM15, use the actual degree-five quotient C15→C3 and form a general smooth fibre of the sum map C15³→J(C3). This supplies a new nonproduct surface family with the three coordinate maps, beyond five-divisor surfaces inside J15. Nevertheless, every original exceptional fourfold cup factoring those three coordinates vanishes. Each of the twelve exceptional supports has no inverse pair. In any assignment of four forms to three curves, one curve receives at least two; its cup vanishes unless their weights are inverse. All12×81 assignments were checked exactly. This excludes this particular family and its CM-linear coordinate combinations. It does not exclude surfaces with more general maps, nor prove the original nondivisorial exceptional cycles do not exist.

For CM19, four genuinely changed smooth donors y^19=x(x−1)(x−lambda)^5, lambda=-1,2,4,5, were tested at the good prime191. Exact character counts over F191 and F191² give a nonsquare quadratic character discriminant and nonintegral t²/d of denominator191 in every case. The same algebraic-integer argument as the predecessor excludes an E-compatible CM19 factor after every finite extension for each of these four donors. This remains a four-donor result. It does not turn into a statement about all cross-ratios or solve the six original CH² supports. The source's family unitary-monodromy theorem cannot be invoked merely from these isolated fibres.

## 8. Categorical, cubic and characteristic-three junctions

The current Fourier modes admit a concrete whitening map: with r=-1/4, replace B^k by B^k−rB^(k−1), k1..4. Their uniform-source Gram becomes diag(1,15/16,...,15/16), so division by sqrt(15)/4 gives an orthonormal frame. This is an exact function-frame operation; it does not identify the missing geometric normal frame.

The actual moment correspondence on P1×A5 factorizes as L_mu(P1)×Delta_A5. Since pi2(A5^-×A5,Delta_A5)=0, every compatible holomorphic disk in its A5 factor has zero area and is constant. The source's unobstructedness applies, but it cannot generate a coupled response in the original A5 directions. Any such response needs a new coupling or a separately supplied transport. Six original same-energy terms and continuation data remain explicit missing producers.

For a declared formal extension of the conductor across collision, the local base difference and fibre-inversion coordinate transform as (m,n)→(-m,-n). The invariant ring is Q[a,b,c]/(ac−b²), an A1 quotient, and its minimal resolution adds a(-2)-curve. This gives an actual collision model and explains why the free-open push formula cannot simply be carried through an arbitrary compactification. It is not an identification of the original unspecified fine stability/sheaf-degree compactification; those choices still determine its global push and localization maps.

For the literal smooth cubic329, impose the codimension-two Schubert condition that a line lies in a general P4, then one Plucker hyperplane. This cuts an actual curve of class g c2(U*) on F(X) and an effective incidence-cylinder surface. The exact Grassmann coefficient integrates g²c2(U*) to45. Its cylinder class is15h². The old three-Plucker-hyperplane family36h² is retained only as an inherited control with zero discovery credit. Here is the universality argument: over the projective space of all cubic equations, the universal cubic is the projective bundle over P5 whose fibre consists of equations vanishing at the selected point. Its Chow group in codimension two is generated by h², hH and H², where H is the parameter hyperplane. The universal incidence cycle extends across the full parameter space. Restriction to any smooth cubic kills H, so its class is a multiple of h². The displayed degree computes that multiple as15. This excludes the entire class of surface cycles that extend over the full universal cubic family, while leaving special-fibre correspondences and non-tautological Fano curves open. This uses the universal family, rather than inferring a Chow class from degree alone. Thus this new positive family again fails to leave V. A non-tautological Fano curve or another independent surface is the required changed producer; the K3 correspondence cannot be substituted.

On the characteristic-three supersingular E² receiver, all H¹ slopes are1/2. Every odd exterior degree of H*(J11) has slopes (a+4b)/5, never a half-integer. Therefore every Frobenius-equivariant map from H¹(E) with any integral Tate twist into odd H*(J11) vanishes after any finite extension. This rules out that entire H¹-correspondence bridge while keeping the actual even Tate/divisor correspondences eligible. The completed characteristic-two target remains a different input.

## 9. The poly/open-carrier comparison retains a precise extension

Let A be the original marked abelian surface and P the actual256-point puncture set with four coordinate values1/2,3/2,5/2,1/4 modulo3. The differences P−p0 are twelve-torsion; on the old81-point subset they are three-torsion. The exact denominators of all points are checked.

Poincare–Lefschetz duality identifies H³(A minusP) with H1(A,P)(−2). The relative homology extension is the realization of the explicit one-motive [Z[P]^0→A], sending a divisor to the sum of its points. It has weight3 rank4 and weight4 rank255. Its extension classes are precisely the Abel–Jacobi point differences, so multiplication by12 kills them. After inverting6 the mixed Hodge extension splits; an integral marked splitting still retains the twelve-torsion choices. The extra175 linking classes are the new Tate quotient directions relative to the81-point carrier. This gives their correct weight and coefficient comparison rather than placing them in pure genus-two H¹.

The map is a statement about this geometric open carrier's mixed Hodge realization. The root's integral linking SDR does not automatically become a strict original cup or recorder map, and the pure weight1 genus-two model cannot replace this extension. In characteristic3, clearing12 is unavailable and the3-primary point sections collide: the lost80 directions require a relative/nearby-cycle producer, not counting nonreduced scheme length.

On the common open W5 in A5³, the previous compact higher Picard-cube class actually vanishes. Each subset-sum map m_I lands in U5=A5 minus81points, and H⁴(U5,Z)=0. Equivalently m_I*(theta²/2)=m_I*[point] is supported on a deleted fibre. The seven support classes are independent on the compact cube, and the nonzero alternating class is their explicit signed sum. Thus its common-open restriction is zero even integrally in cohomology. This does not assert Chow-rational equivalence or settle the monic-ideal adapter. It provides an exact falsifier for importing the compact higher class as a nonzero class on that open.

The integral-history lane now supplies the actual compact CM isogeny Pi of degree25 and its forced2025-puncture preimage domain. Since Pi is invertible on A[3], the differences of that preimage puncture set form A[3]+ker(Pi), of exponent15. Its one-motive H3 therefore has weight3 rank4, weight4 rank2024, and extension killed by15. The1944 extra linking directions are Tate. Enlarging the domain gives an honest rational mixed-Hodge route with explicit3/5 integral choices; it does not restore a selfmap of the original81-puncture open. This is written co-consumption of the peer degree25 calculation, with no duplicate independent credit.

The common appearance of2 and3 in this open-carrier extension and the K3 polarization factor12 is a prospective compatibility question. It supplies no map between their differently graded or weighted objects.

## 10. Durable continuation

All twenty current tests,588 exact binding pairs,198 facets, twelve literal source actions, five supplements and declared discovery consumers remain in the packet. New positive constructions, exact obstructions and guard changes are shared mathematical families, not independent experiments per consumer. The reduced K3 projector, explicit equations, joint deformation, full40 detectors, actual Cech marking, genuine closed period cycle, and one-motive extension reopen their consumers. The successor must retain ordered2/3 gluing, remaining divisor eigendirections, full Ext/p/HKR and original Cech lifts, the CM15 nondivisorial surface, alternative CM19 donors, original arithmetic/state and integral NS maps, coupled Floer transport, chosen conductor compactification, relative characteristic-three puncture data, and the full monic-ideal operation.
