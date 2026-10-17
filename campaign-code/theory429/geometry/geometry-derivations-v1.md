# Theory429 geometry: actual inverse cycles and changed receivers

This is an advisory packet under the admitted Theory429 scope, based on closed428 commit 2cd006d615896edcc845d3fcf34dcb43f7769e0f. Research began prospectively while the canonical opening was installed. The root alone adjudicates and publishes. Automatic promotions remain zero. Current completed operands and all914 qualifications take precedence over inherited missing-producer prose. None of the broad original predicates is closed here.

## Exact inverse cycle construction on the native octic

Write F=x0^8+x1^8-x2^8+x3^8+x4^8-x5^8+s x0^4 x1^4+t x3^4 x4^4. Let r_a(s),q_b(t) be the eight roots of R^8+sR^4+1 and Q^8+tQ^4+1, continued from r z^a,r z^b at zero; eta_c=r z^c, where z is the retained primitive eighth root and r²=z. There are512 actual planes with ideals

    (x0-r_a x1, x3-q_b x4, x2-eta_c x5).

Substitution proves containment identically in s,t. Each ideal is linear, saturated, reduced, of projective dimension2 and degree1. Root collisions occur at s²=4 or t²=4; the callable service restricts to canonical rational |s|,|t|<1 and the fixed continued labels. These field extensions and labels are construction data, not rational descent to Q.

At the central fiber, the determinant polynomial of each plane in the ordered pairs (0,1),(3,4),(2,5) is

    -512 Σ_(j,k,l=0..6) r_a^(j+1) q_b^(k+1) eta_c^(l+1)
         x0^(6-j)x1^j x3^(6-k)x4^k x2^(6-l)x5^l.

The minus sign comes from the negative third binary summand; the displayed variable permutation is even. The exact Fourier inverse in probe_octic_planes_v1.py solves the full343 monomial system for all six retained zero-pair sector classes. The coefficients are rational, not merely elements of the auxiliary number field. Support sizes are256,128,256,256,128,256 and denominator bounds8,4,4,8,4,4. Each coefficient sum is zero. The entire primitive determinant polynomial is matched, rather than a character truncation or a rank surrogate.

Normalization is essential. Villaflor, arXiv1812.03964v5, Theorem1.1, PDFp1, gives for n4,d8 the class deg(Z)/8 h² minus one quarter of its determinant residue. Each old support has degree16, and each of the six old rational basis vectors has coefficient sum4. Thus the actual output is

    Σ_(a,b,c) w_abc [P_abc] = Σ_j c_j[Z_j] - 8h².

For a general input in the six-dimensional sector the correction is 2(Σ_j c_j)h². Omitting it is false. Equality of the full primitive residue polynomials proves equality of central cohomology classes. The original six sectors are flat Hodge sections by428, and the plane cycles are flat over the retained smooth root cover; equality therefore continues locally. This is cohomological equality with specified markings, not Chow equality or an original24/Pham integral comparison.

The service octic_plane_service_v1.py accepts an arbitrary64-vector of canonical rationals in the original receiver, computes its full primitive image through a frozen288-row rational matrix, checks exact membership in this six-dimensional image, and returns actual plane ideals with weights and the hyperplane correction. It refuses classes outside this domain, a misleading uncorrected receiver, singular/out-of-box parameters, noncanonical rationals and wrong vector sizes. This is a proved, narrow inverse criterion with degree-one output, not a general period-kernel reconstruction theorem. Movasati--Sertöz-style reconstruction supplies the baseline; here explicit available geometric producers, full residue comparison and all-order flatness jointly certify success. No external novelty is asserted.

## Producer-span growth and the two different actions

Root's exact cup computation gives plane intersections 0,1,-6,43 for0,1,2,3 shared labels. Villaflor Corollary8.3, PDFp19, gives (1-(1-d)^(m+1))/d with m the intersection dimension. Thus root's G=(J512-(J8-8I)^tensor3)/8 is the actual cup matrix, rank344 with primitive rank343. Rational weighted outputs do not become integral merely because their Gram matrix is integral.

There are two commuting actions. Left actions are actual fiber automorphisms x0↦i x0, x0↔x1 and their second-pair analogues. Right actions are root-cover automorphisms; rotation acts a↦a+2 on even a and a↦a-2 on odd a, while inversion acts a↦a-1 on even a and a↦a+1 on odd a. Left actions must not be called parameter monodromy. Right root-cover permutations still need a based-loop generator convention before identifying a specific topological monodromy representation.

The full primitive polynomial matrices yield left closure20, right closure12, intersection8 and their first union24. Each separate span and their24-dimensional union intersects the old36-dimensional span in exactly6. The24 is a valid intermediate result, not a final joint closure. Iterating both actions gives ranks20,32,36,36. The final36 plane classes have intersection6 with old36, giving union66 and30 new independent directions. plane-joint-closure-output-v2.json records a six-seed index and explicit sequence of left/right generators for every basis producer; its equations are obtained by those root-label permutations on the displayed planes. The independent word validator constructs all36 literal rational weight lists from these permutations and checks all512 Fourier coefficients per output, for18,432 exact checks. The four remaining CM-sector classes have nonzero pair-degree characters and cannot be supplied by this zero-pair plane language; their separate quotient/surface map compositions still require expansion.

For completeness, let W be this flat36-dimensional algebraic plane span and V the old36-dimensional flat span. Since W is Hodge everywhere, for any germwise Hodge condition on V+W, subtraction of w shows its dimension is dim W + dim Hodge(V) - dim(V∩W). Consequently428's exact constant10 and curved-branch12 classifications give constant40 and branch42 in the new66. These are germwise flat-section counts. They are not uniform per-fibre Hodge dimensions: at the Fermat fiber all old36 classes are Hodge. Four of the old constant10 still need expanded CM-i quotient/surface correspondence equations; the two moving classes retain Theory422's completed equations and bounds. Integral saturation, based loops, field descent, original24/Pham marking and Chow comparison remain pending.

## Full filtered crystalline Hom, not just a chosen coefficient family

Use the actual AS3 source F,V at precision98, the A5 and J7 target matrices and their specified Hodge filtrations. For extension degree N24 or12, choose the previously retained coefficient c whose N Frobenius conjugates are independent modulo3. For every rational matrix X put

    A(X)=Σ_(i=0..N-1) 3^(N-1-i) Ft^i X Vs^i σ^i(c).

The exact scalar-return identities make A(X) invariant under T(Y)=Ft σ(Y) Fs^-1. Independence of the conjugates shows X↦A(X) is injective: its i0 coefficient is3^(N-1)X. Since T^N=1, semilinear Galois descent gives dimension d*6 over Q3 for its invariant space. All matrix units therefore span the entire F-equivariant Hom on these receivers. This is the missing step that the old fixed-X computation did not supply.

Impose the actual lower-left Hodge block on these24 and36 basis images. Every pivot in full-filtered-hom-output-v1.json has valuation strictly below its absolute precision; the certified lower ranks are24 and36, already the total domain dimensions. Hence the filtered Hom is zero for both specified smooth lifts and filtrations. Approximate zero entries are never used to prove an upper rank. Other lifts, ramified extensions, torsion/derived maps, polarization changes and finite PD/Nygaard/solid transitions are outside this result. It does not close the original95/delta7/Work2 comparison.

## CM19: the literal genus9 donor has real multiplication only

The actual curve is W²=(Z-2)(D19(Z)+6). The existing quotient correspondence supplies the degree9 field K+=Q(zeta19+zeta19^-1) in its characteristic-zero endomorphism algebra. At good primes191 and229, exact PARI point-count polynomials have degree18, are irreducible and ordinary. Squarefreeness of the curve reductions is checked. Earlier43/79 examples were not absolutely simple and are retained as a failed shortcut.

Absolute simplicity is now certified without extrapolating from a few powers. For each polynomial P, compute res_x(P(x),P(tx)) modulo1000003. A ratio of two roots that is a root of unity of order n forces Phi_n to divide this integral resultant. Its degree is324, so phi(n)≤324. The elementary inequality phi(n)²≥n/2 bounds n≤209952; all633 eligible n≥2 are enumerated, and none of their cyclotomic polynomials divides the reduced resultant. Monic divisibility over Z would survive this reduction. Thus no two distinct roots have root-of-unity ratio. Every power of Frobenius still has18 distinct conjugates, so each reduction remains simple over every finite extension.

Milne, Abelian Varieties II Theorem2.9 (PDFp87, printed81), identifies the center with the Frobenius field and gives 2g=[D:center]^(1/2)[center:Q]. Degree18=2g therefore forces D to be exactly that field, over all finite extensions. Every geometric endomorphism is defined over a finite extension, so these are also the geometric reduction endomorphism fields. Their exact field discriminants differ: the191 field is unramified at2 and the229 field ramifies there.

Good-reduction specialization injects characteristic-zero geometric endomorphisms into each reduction: after a finite number-field extension each endomorphism extends across the abelian scheme, and its prime-to-p Tate-module action detects it. The characteristic-zero algebra is thus a commutative field containing K+, with degree either9 or18. Degree18 would identify it with both nonisomorphic Frobenius fields, impossible. Hence End^0 is exactly K+, and this particular donor is not CM. This strengthens the old real-operator-language exclusion; it does not exclude another CM19 donor, a higher cycle, or all targets labelled CM19.

## Same nonzero conductor object: local versality versus global trace

conductor-formal-versality-v1.md supplies the full proof. For the actual fixed ambient A=Q[r,v,u,s] and B=Q[r,t], v=t^m,u=rt,s=t^(m+1), use arbitrary coefficient polynomials A0,B0,C0 in t-degree<m over an Artin base. The monic algebra t^m-v+C0 and commuting actions u=rt+A0,s=vt+B0 give an unconstrained flat family. Its coefficient tangent map surjects onto the actual Ext1 presentation. The square-zero lift torsor of Stacks91.5, together with induction on maximal-ideal powers, shows every Artin module deformation is represented. Arbitrary coefficient lifts therefore prove formal smoothness of this local module deformation functor. The exact changed m2,m3,m5 computations check simultaneous parameter terms and chain identities.

This does not identify a deformation functor with fixed support, determinant, trace or global descent conditions. Ext2 is not claimed zero. In particular the actual global conductor cover/transitions, eight-doublepoint gluing, Cech d2 and semiregularity trace on all16 directions remain obligations for the same nonzero geometric object.

## Theta: an actual cyclic-nine quotient

On the actual degree72 map phi:G→F and degree81 cover h(x,y)=(9x,y-phi(x)), the finite kernel of phi restricted to G[9] has order9 and is cyclic: the actual period matrix [[0,-18],[2,4]] gives vectors(-2b,b) modulo9. The polynomial gcd of the exact Kphi numerator with psi9 has degree4. Sage constructs the corresponding degree9 isogeny G→G' with literal rational x,y maps and codomain coefficients over the retained number field. This is an actual quotient producer, not a lattice-size identification.

The81-element cover kernel factors through this cyclic9 subgroup and a remaining cyclic9 group. It reduces the729-section invariant problem to81 sections after the first quotient, then nine after the second. The completed Miller rigidifier restricts coherently to the subgroup. The descended degree9 line bundle may have a nontrivial Pic0 translation; it has not been identified with O(9[0]). Computing that normalization, the nine literal invariant sections and81 products remains necessary, along with N/lambda, field descent, original15/6/134/Work2 and global stack comparisons.

## A genuine cyclic object on a changed response receiver

The corpus source2609.35071 requires a perfect degree-3 chain pairing. Source2609.27799's cotangent construction suggests supplying one explicitly. For the actual six-dimensional cellular L, form L plus its dual placed in degrees3-originaldegree. The matrices are DD=diag(d,-d^T), HH=diag(h,-h^T), PP=diag(P,P^T), with the off-diagonal perfect pairing J. The script checks DD²=0, HH²=0, DDHH+HHDD=1-PP, graded skew-adjointness, pairing compatibility and all144 degree-wise cyclic equations; changed g1,2,7 pass. At g0 the differential and cohomology change and the rational contraction is undefined.

The all-arity cyclic extension is the formal cotangent lift of the completed428 L-infinity coderivation Q: its Hamiltonian is the linear-in-momentum expression Σp_i Q^i(q). The Poisson square is the cotangent symbol of Q² and vanishes. Thus the doubled receiver has a perfect cyclic all-arity structure. Its cohomology has one class in each of degrees0,1,2,3. It adds dual cohomology and is not a quasi-isomorphic repair of the original six-dimensional receiver or of its degenerate degree-1 pairing. No Floer/brane/quilt/Novikov map, integral divided operations, analytic convergence or g0 repair follows.

## CM11: the whole two-variable x-language is at most two-torsion

Let k=F_(3^10), C:y²=x11-1, and pi:C×C→P1×P1. Suppose xi in ordinary Milnor K2(k(xP,xQ)) pulls back unramified. For every base divisor, tame-symbol functoriality gives the residue to the ramification-index power after an injective residue-field extension. The only ramified divisors are vertical/horizontal branch fibers and infinity, all with index2; elsewhere the index is1. Therefore every base residue of2xi is trivial. Unramified K2 of P1×P1 is K2(k)=0, by two applications of the rational-variable tame sequence. Hence2xi=0 already in the base field and its pullback is at most two-torsion. A rational regulator on this whole language is consequently zero.

The script tests three changed symbols {-1,(x-zeta11^j)/(x-1)}, j1,2,4: ramified orders are±2 and the tame symbols vanish. Their nonzero ordinary two-torsion status is not asserted. Replacing -1 by a fourth root of unity gives tame symbol-1 and is rejected. Since -1 is a square in this k, these examples vanish modulo2; ordinary K2 and quotient coefficients must remain distinct. Genuine y-coordinate, higher-cycle and nonzero-regulator constructions, original4T/D and55 homotopies remain open.

## Other full-scope receivers and bounded residuals

Five additional literal cubic exceptional points on a4=-1/3, including zero coordinates and b7=-1, have row-saturated DVR quadratic limits with the same Hilbert polynomial3t²+2t+1. Generic row rank4 and the old flatness criterion apply on each path. This does not stratify the full eight-parameter discriminant or supply the original cochain/deRham/period marking.

For the full9472 second generators and151552 third-stage multiples, exact characteristic-zero elimination exceeded the PARI stack. An exact reduction at103 (zeta3=46,cubert3=44) certified rank lower bounds on28 of128 actual coupling components before the root-requested campaign bound. Kernel dimensions are upper bounds only; actual characteristic-zero kernel bases and the other100 components remain pending. Forensic v4 log strings 'kernel0' refer to an empty placeholder and are explicitly disqualified by mixed-bounded-rank-output-v1.json.

The actual u-rotation of order6 and deck involution act on all174 catalog equations, with transported original primitive NS coordinates and field places. Their12-element subgroup produces exactly the same12 previously solved missing supports and no additional one. Thus120 remain; this is a complete subgroup bound, not an exclusion for the full144 transport or every automorphism.

For each completed phase pair49/65,54/72,69/80, the sum of the actual NS classes is primitive isotropic and has pairing divisibility2. The two effective rational components intersect twice, making their sum nef. The resulting genus-one pencil therefore has no section in the actual NS lattice: a section would pair to1. This supplies a retained torsor obstruction, while the full14-coefficient pencil and original markings remain open.

For C15:y²=x15-1, the explicit maps (x,y)↦(x5,y) and (x3,y) give C3/C5 factors with differential indices5 and3,6. The primitive fourfold has CM-type{1,2,4,7}; its stabilizer in (Z/15)* is trivial, hence the CM type is primitive and the factor simple. Any abelian-surface H1 donor, including root's changed quaternionic E_i² carrier, has zero projection to this simple four-dimensional factor. This is a current receiver check, not another independent source execution or an exclusion of higher correspondences.

Root's new C49 rank24 envelope and quaternionic carrier are consumed as peer results with zero independent geometry credit. Their actual maps and polarization data are useful producers; equal ranks alone do not identify original18/84/134/Work2 receivers. Analytic's genus6 Euler-source versus genus5 quotient obstruction excludes nonconstant curve morphisms only. Correspondences and common covers remain available questions; no actual Euler-period geometric operator has been supplied here.

All proposed extensions, especially local formal versality, CM19 endomorphism rigidity and the enlarged octic germwise counts, remain advisory until independent root adjudication. The successor packet gives precise consumer ordinals, changed guards, missing producers and reopening conditions.
