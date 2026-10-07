# Batch 0300: Root source-first review of 2609.35731

This is a bounded, receiver-local, hand-derived source review. It is frozen before Root opens this row's native reading, native cards, old source-first/comparison packets, or fresh source-guard mathematical bodies. Earlier headline-level context conditions this review: pristine blind credit and effective independent sample size are zero. No atlas, grammar, proof authority, or composability is promoted.

Primary: `/home/ogi-agent/github/poly-assist/sources/arxiv/2609.35731/source/generalcodim4.tex`; 57,258 bytes; 748 logical lines; SHA-256 `dbf51702ef9fe66b2998ed7a85fda7844029b92833b42e72ba7a859398e7ad7f`; actual mode 0644. The literal identity is 2609.35731, with version NULL and aliases empty in the accepted allocation. The title in the primary is *Partial Regularity of Stable Stationary Harmonic Maps into Compact Lie Groups*, by Jacob Krantz.

Root consumed all 748 primary lines in 12 successful complete, pinned literal deliveries. Fifteen delivery attempts include three guards that rejected an oversized body before printing it. The guards are evidence of failed delivery attempts, not source reading. This whole-primary depth includes the preamble and bibliography command; it does not include an external bibliography or cited primary works. Source geometry here is mathematical inspection, not TeX, CAS, verifier, or source-program execution.

All sphere constants below use the unit round domain S^2 and the specified compact, bi-invariant target metric. Complex Killing form kappa is bilinear; h(X,Y)=kappa(X,Y^dagger) is Hermitian. Confusing these two orthogonality notions would break the quotient argument.

## 1. Radial separation and the actual cone threshold

For U(r,theta)=phi(theta) on R^m minus the origin and a compactly supported variation V(r,theta)=eta(r)X(theta), the cone second variation separates as

Q_U(V)=N(X) integral r^(m-1) eta'^2 dr + I_phi(X) integral r^(m-3) eta^2 dr,

where N is the sphere L^2 norm and I is the angular map index form. The radial covariant derivative of the angular field is zero in this trivialization; the angular derivatives and curvature acquire r^-2. With a=(m-2)/2, integration by parts for compact support gives

integral r^(m-1)(eta'+a eta/r)^2 dr = integral r^(m-1)eta'^2 dr - a^2 integral r^(m-3)eta^2 dr.

Thus the cone stability barrier for the R^3 cone is I+N/4, not I+N or just I. The definition and inequality around primary lines 279 onward use this special dimension. The same angular map in a different radial dimension meets a different barrier.

## 2. Sharpness requires a finite admissible cutoff

Let chi be any nonzero smooth compactly supported function of one variable and eta(r)=r^-a chi(log(r)/L). Set t=log(r). The denominator becomes integral chi(t/L)^2 dt, and the completed-square numerator above becomes integral |chi'(t/L)|^2/L^2 dt. Hence the Hardy quotient is a^2+C/L^2 with C=integral chi'^2/integral chi^2. If I/N<-a^2, a finite L makes the compactly supported cone variation negative. No inadmissible infinite-support optimizer is required. At equality I/N=-a^2 this argument proves no negative compactly supported variation; it must not manufacture one. For m=4, a^2=1.

## 3. Long-root normalization and a real global candidate

In a simple target choose a highest long root theta, with long-root squared length 2 under the stated normalization. Choose h-unit e=e_theta, set f=e^dagger and H=[e,f]. Then [H,e]=2e, [H,f]=-2f, kappa(e,f)=1, and kappa(H,H)=2. Compact conjugation is encoded by dagger; H^dagger=H, so sigma=iH lies in the compact real Lie algebra and has real metric norm squared 2. This numerical normalization is essential to the later sphere mass 8pi. Multiplying the metric changes both norm and index, not the sign conclusion.

## 4. The five grades and what makes them finite

The eigenspaces of ad(H) give g_C=sum g_j for j=-2,-1,0,1,2. Root-coroot integrality gives integer eigenvalues, while the long-root length bound and Cauchy-Schwarz give absolute value at most 2. Equality occurs only at the roots plus/minus theta, so g_2=C e and g_-2=C f. The Lie bracket has additive grade and dagger reverses grade. These facts require the actual finite root system and long-root normalization. An arbitrary five-labelled vector space does not supply them.

## 5. Centralizer and line stabilizer, with an alternate proof

Write g_0=C H plus c, where c centralizes the e,f,H sl_2. Here is a local check of the required centralizer assertion. For X in g_0 with kappa(X,H)=0, write [X,e]=c_1 e and [X,f]=c_2 f. Jacobi applied to H=[e,f] gives c_1+c_2=0. Invariance gives 0=kappa(X,H)=kappa([X,e],f)=c_1, so both coefficients vanish. Conversely H supplies the missing one-dimensional direction.

The stabilizer of C e is g_0+g_1+g_2. A g_-2 component brackets e to a nonzero H. For X in g_-1, if [X,e]=0, then [X,f] has grade -3 and is zero, while [[X,e],f]=[X,H]=X; hence X=0. Different bracket outputs have different grades and cannot cancel. The nonnegative grades preserve the line and contain a Borel, giving the parabolic P_theta used in the flag construction. This retains an alternate derivation alongside the source's argument around lines 400-406; it does not diagnose an error in that source argument.

## 6. Harmonicity produces a holomorphic Higgs field

Let alpha=phi^*omega be the left Maurer-Cartan form. For a bi-invariant metric the Levi-Civita connection in left trivialization is C=alpha/2, so D=d+ad(C). In a complex coordinate, Maurer-Cartan is partial_z alpha_barz-partial_barz alpha_z+[alpha_z,alpha_barz]=0 and harmonicity is partial_z alpha_barz+partial_barz alpha_z=0. Together they give D_barz alpha_z=0. Set A=alpha_z/2 and Phi=A dz; Phi is a holomorphic section of ad(P) tensor K.

Since alpha_z^dagger=-alpha_barz, the curvature is F_C=-[alpha_z,alpha_barz] dz wedge dbarz/4=[A,A^dagger] dz wedge dbarz. The minus sign, factor 1/2 in C, and factor 1/4 in curvature are linked. These equations are not valid unchanged for a merely left-invariant metric.

## 7. Holomorphic splitting is not smooth triviality

The source invokes the principal-bundle Grothendieck theorem to split the holomorphic adjoint bundle into toral zero-degree lines and root lines L_alpha. A dominant cocharacter xi makes their degrees integer root pairings. This named theorem is an imported foundation; the source's use and numerical consequences are inspected here, not an independent proof of principal-bundle Grothendieck classification.

A smooth product bundle can have a nontrivial holomorphic splitting. The formal SL_2 example O(2)+O+O(-2) has total first Chern class zero and still has nonzero sections after twisting its positive component by K=O(-2). Treating the smooth trivialization as a holomorphic one would incorrectly force Phi=0.

## 8. Positive degree and the highest-root line

Since Phi is holomorphic and K=O(-2), any nonzero root component requires degree(L_alpha)>=2. Nonconstant phi has Phi not identically zero. Dominance and the fact that theta-alpha is a nonnegative sum of simple roots imply d=degree(L_theta)>=degree(L_alpha)>=2. Positive-root Higgs components commute with e_theta because theta+alpha is not a root. This yields [Phi,L_theta]=0.

The argument has a nonconstant-map guard: for a constant map Phi=0 and no degree >=2 follows. A torus has no highest-root line at all and needs a separate argument. A positive degree formal splitting also does not itself construct a harmonic map realizing it.

## 9. The grade-zero Higgs term is central, not arbitrary

In a compact flag gauge let A=A_0+A_1+A_2. Its commutation with e gives [A_0,e]=0 because the other brackets vanish by grade. The decomposition in Case 5 then puts A_0 in c, not in all of g_0: its H component must vanish. Consequently A_0 commutes with e, f, and H. This is the specific input that kills the grade -2 part of [A,A^dagger]. Saying only that A has nonnegative grades omits a necessary guard.

## 10. Compact flag gauges patch the field without trivializing the line

The smooth highest-root line determines q:S^2 -> G_C/P_theta=G/M_theta. Choose local compact lifts k_i. Their unit generators e_i=Ad(k_i)e differ by unit phases on overlaps: compact stabilizers of the line act isometrically. Thus H_i=[e_i,e_i^dagger] agree, since a phase times its conjugate is 1. The field sigma=iH_i is globally defined, real, and has pointwise norm squared 2.

There need not be a global unit section of the positive-degree line. The construction patches its bracket instead. The line stabilizer also fixes H and therefore preserves every grade. Even for a stabilizer with several components, the overlap derivative m^-1 dm belongs to grade zero. These overlap facts are the producer of the global field; an abstract root decomposition alone is insufficient.

## 11. Negative connection grades and their transition law

Write the compact-gauge connection as b. Holomorphicity of the highest-root line gives b_barz in its stabilizer, hence in g_0+g_1+g_2. Compact reality gives b_z=-b_barz^dagger, so b_z is in g_0+g_-1+g_-2. For a change k'=km, b'_z=Ad(m^-1)b_z+m^-1 partial_z m. The inhomogeneous term has grade zero. Thus beta=b_-2 dz transforms homogeneously and is a well-defined smooth section of the negative-grade line tensor K.

The smooth negative-grade line is not yet asserted to be a holomorphic subbundle. The next quotient supplies the needed holomorphic object. Omitting this distinction would turn a unitary smooth splitting into an unjustified holomorphic splitting.

## 12. A bilinear annihilator supplies the correct holomorphic quotient

Let L=L_theta. Its bilinear annihilator L^perp_kappa is a holomorphic subbundle, since D preserves kappa and D^(0,1) preserves L. The rank-one quotient Q=ad(P)/L^perp_kappa is holomorphic. The pairing map X -> (ell -> kappa(X,ell)) identifies Q with L^*, so degree(Q)=-d. The projection of the smooth g_-2 line onto Q is an isomorphism because kappa(f,e)=1 and all other grades annihilate e.

This is bilinear annihilation. Hermitian perpendiculars cannot replace it: the tautological O(-1) inside holomorphic O^2 over P^1 has a smooth Hermitian complement of degree +1, which cannot be a holomorphic line subbundle of O^2 because a holomorphic map O(1)->O^2 would require sections of O(-1). This is an actual standard bundle hostile control for the orthogonality substitution, not a counterexample to the paper.

## 13. The grade -2 curvature equation gives quotient holomorphicity

By Case 9, the right-hand grade -2 curvature is [A_0,A_2^dagger]=0. The left-hand component is minus (partial_barz b_-2+[b_barz,0,b_-2]); higher b_barz grades bracket into grades -1 or 0, which project to zero in Q. It follows that the projection beta_Q of b_-2 dz is a holomorphic section of Q tensor K. Differentiation in the fixed local graded frame does not change grades. Both the centrality in Case 9 and the quotient in Case 12 are necessary; neither follows from mere naming of a flag.

## 14. Negative degree removes the obstructing term

degree(Q tensor K)=-d-2<=-4. A nonzero holomorphic section of a line bundle on the sphere would have an effective zero divisor with that degree, an impossibility. Therefore beta_Q=0. The smooth negative-grade line maps isomorphically onto Q, so b_-2=0 itself.

For a general compact curve of genus g the degree would be -d+2g-2. Vanishing needs d>2g-2 and cannot be obtained from d>=2 alone at arbitrary genus. This is a sphere-specific producer, rather than a portable theorem about every harmonic curve or every parabolic reduction.

## 15. Chern-Weil signs and the weighted energy budget

Set lambda(X)=kappa(X,H). It acts as the character derivative on the highest-root line, and lambda([X_j,X_j^dagger])=j |X_j|^2. With b_-2=0, the grade-zero curvature and the induced line connection give

F_L,zbar=|A_1|^2+2|A_2|^2-|b_-1|^2.

Indeed the extra grade-zero bracket on the left is [b_-1,-b_-1^dagger], whose lambda value is +|b_-1|^2. The grade-zero character kills commutators within g_0; brackets of unequal grades project away. Since dz wedge dbarz=-2i dxdy and c_1=(i/2pi) integral F_L, one gets

pi d=integral (|A_1|^2+2|A_2|^2-|b_-1|^2) dxdy.

The domain orientation and the curvature convention determine the sign. Reversing just one convention would reverse d and spoil this positive-degree budget. The equality is a geometric identity of the constructed connection, not an optimization over arbitrary independent coefficients.

## 16. The index form and its fourfold coefficient

For a bi-invariant metric, R(X,Y)Y=-[[X,Y],Y]/4 and <R(X,Y)Y,X>=|[X,Y]|^2/4. In a conformal coordinate, the domain conformal factor cancels from the two-dimensional index integral. The real field sigma satisfies

I_phi(sigma)=4 integral (|D_z sigma|^2-|[A,sigma]|^2) dxdy.

This factor 4 follows by writing the real x,y derivatives, using A=alpha_z/2, and combining their conjugate complex components. Now D_z sigma=i b_-1 and [A,sigma]=-iA_1-2iA_2. Orthogonal grades give

I_phi(sigma)=4 integral (|b_-1|^2-|A_1|^2-4|A_2|^2) dxdy.

The formula would have an additional 4|b_-2|^2 inside the parentheses if that term had not been removed. Thus normalization and the vanishing producer both affect the eventual sign.

## 17. The contradiction is quantitative and also proves ordinary instability

Combining Cases 15-16 yields

I_phi(sigma)=-4pi d-8 integral |A_2|^2 dxdy <= -8pi.

The unit domain sphere has area 4pi, so N(sigma)=8pi. Therefore

I_phi(sigma)+N(sigma)/4=2pi-4pi d-8 integral |A_2|^2 dxdy <= -6pi < 0.

Case 2 converts this strictly negative Hardy-shifted form into a finite admissible R^3 cone variation. The construction only used harmonicity until this final comparison: it also gives a negative ordinary angular index field without assuming cone stability. Thus, within the inspected structural imports, the same local construction excludes both ordinary stable and cone-stable nonconstant harmonic spheres. The source cites the earlier ordinary-instability theorem separately; that external paper has not been read here. This local argument does not require that citation as an extra premise.

## 18. Metric scales and compact product factors

If the target metric is multiplied by c>0, N, I, and the shifted form all multiply by c. The connection stays alpha/2, and the (1,3)-curvature stays the same; numerical inner products scale. Hence the sign obstruction survives, while the numbers -8pi and -6pi belong to the normalized simple-factor metric.

For a compact connected group the standard covering and Lie-algebra decomposition gives a Euclidean abelian cover times compact simple factors. A sphere map lifts because S^2 is simply connected. Its abelian harmonic coordinates on compact S^2 are constant. A nonconstant lift therefore has a nonconstant simple factor, and the variation from that factor has negative index in the product, with its positive metric weight. In an Ad-invariant metric the centre and derived algebra, and distinct simple ideals, are orthogonal: invariance pairs a bracket from one ideal with commuting other ideals to zero. The product reduction is conditional on these named structure and lifting foundations, not an independently reconstructed classification of compact Lie groups.

## 19. Components and the Sobolev guard

A smooth sphere into a disconnected compact group has image in one component and can be translated isometrically to the identity component. For W^(1,2) maps on a connected domain, a smooth function on G that is constant with distinct values on components has zero differential. Sobolev composition then has zero weak gradient, so Poincare makes the component value almost everywhere constant. This uses the Sobolev chain-rule/Poincare foundations. Disconnected domains are treated componentwise. The source's reduction cites a companion for some general-group details; that companion was not consumed in this source review.

## 20. An actual SU(2) sphere checks the constants

Take kappa(X,Y)=tr(XY), e=E_12, f=E_21, and H=diag(1,-1); the compact metric is -tr. Identifying SU(2) with unit quaternions gives the round three-sphere of radius sqrt(2), sectional curvature 1/2. The pure-imaginary unit quaternions form a totally geodesic equatorial two-sphere. The map from the unit domain S^2 onto that equator is a constant homothety by sqrt(2), hence harmonic.

The ambient quaternion normal 1 is parallel along the equator, has target norm squared 2, and the map has |dphi|^2=4. Its index density is -(1/2)*4*2=-4. Thus I=-16pi, N=8pi, and the Hardy-shifted form is -14pi. In rank one g_1=0 and c=0, so b_-1=0. The complex energy normalization gives integral |A_2|^2 dxdy=pi; the Chern identity gives d=2. Case 17 then gives exactly -16pi. This is an actual target/map control, independently checked against ambient geometry, rather than a made-up coefficient tuple.

## 21. A local sharp codimension-four cone, with its full angular check

The radial identity U(x)=x/|x| from R^4 minus 0 to SU(2) as unit quaternions is a different map from the equatorial S^2 in Case 20. It is harmonic away from zero. Its target-scaled energy density is 6/r^2, integrable near 0 in dimension four. The origin is an actual discontinuity. The weak harmonic equation has no delta residue: the radial derivative is zero and the vanishing boundary area factors remove any other distributional residue. The stationarity boundary stress is bounded by O(r^3/r^2)=O(r), also vanishing.

Here the angular map is the identity of unit S^3 onto the target-scaled S^3. Its tangent Jacobi operator is B-2, where B is the rough Laplacian and Ric=2. For exact vector fields grad(f), Hodge Weitzenbock gives B=Delta_H-2. The scalar S^3 eigenvalues are l(l+2), so the lowest nonzero exact value is B=1, and the exact angular Jacobi minimum is -1. Scalar harmonic modes can be obtained by restrictions of homogeneous harmonic polynomials; their degrees l>=1 give the asserted gap 3.

For a coexact, divergence-free field V, integration by parts gives integral (nabla_i V_j)(nabla_j V_i)=-2 integral |V|^2. Therefore the nonnegative squared symmetric gradient is (integral |nabla V|^2-2 integral |V|^2)/2. This proves B>=2 on the coexact sector. H^1(S^3)=0 removes a harmonic one-form sector, and Hodge orthogonality separates exact and coexact sectors. Hence the full angular index is bounded below by minus the L^2 mass. Equality is attained by gradients of the four coordinate functions.

The Hilbert-valued radial Hardy inequality in R^4 gives integral r^3 |partial_r V|^2 >= integral r |V|^2. It cancels the worst angular value -1, proving stability for compactly supported tangent variations of this actual cone. Thus its local singular set {0} has codimension four. This is a local model on a ball or all of R^4 with compactly supported variations. No extension to a smooth compact boundaryless source is supplied or claimed. The needed S^3 angular calculation is derived here because it is an input to this new local witness, not an old-result replay for trust. The dimension-three instability and dimension-four stability use different Hardy constants and different angular domains.

## 22. What remains imported in the regularity theorem

The smooth-sphere construction above is not the stable stationary W^(1,2) regularity theorem. The source imports the compactness, tangent-cone, and dimension-reduction machinery that turns the absence of two-dimensional stable spheres and three-dimensional stable cones into the codimension-four singular-set bound. The Hsu cited primary has not been independently consumed. Weak-map regularity and the source's stated sharpness references are separate debts.

Other named structural imports are root-system integrality/length theory, principal-bundle Grothendieck splitting, holomorphic-connection foundations, the flag quotient identification, Chern-Weil conventions, compact-group covering structure, Hodge decomposition, sphere harmonic spectral completeness, and Sobolev composition. Their specific local consequences have been checked or hand-derived where written above; that does not constitute a new proof of every foundation. The source's bibliography command does not count as reading any of its cited works.

## 23. Leaving the lowest grade uncontrolled loses the proof

If b_-2 were not removed, the budgets would instead be

pi d=integral (a_1+2a_2-b_1-2b_2),

I=-4pi d-8 integral a_2+8 integral b_2,

where a_j=|A_j|^2 and b_j=|b_-j|^2. The last positive term can erase the -6pi margin. This exposes exactly why the quotient-holomorphicity and negative-degree steps are essential. Arbitrary coefficients satisfying this altered budget are formal hostile controls, not constructed harmonic maps; they cannot refute the original theorem. Non-bi-invariant metrics, a higher-genus domain, a constant map, a missing flag lift, or an unnormalized long root each removes a different premise and needs a different producer.

## 24. A bounded defect test and the actual successor question

If an attempted generalization contributes a positive uncontrolled defect epsilon to the shifted identity, the inspected margin only yields Q<=-6pi+epsilon. A strict instability conclusion requires epsilon<6pi. In Case 23, even the most favourable formal setting d=2 and a_2=0 loses the margin when integral b_2>=3pi/4. A bound on d alone does not repair that loss. These are dimensional bookkeeping falsifiers for a proposed extension; existence of maps with those independent coefficient values remains unproved.

The strongest local mechanism is the global real field produced by the highest-root line, the bilinear quotient, and its negative-degree vanishing, followed by an exact Chern/index identity and the radial Hardy guard. A changed domain or connection needs an actual replacement for that vanishing producer and a defect budget. Neither model confidence, atlas proximity, nor existence of a formal grading supplies that replacement.

## Delivery and authority receipt before comparison

All 748 primary lines are consumed; 12 successful deliveries, 15 attempts. The three rejected attempted ranges were 171-255 (10,112 body characters), 511-595 (10,738), and 596-680 (8,126). They printed no primary body. Successful disjoint replacements were 171-212/213-255, 511-553/554-595, and 596-638/639-680, alongside the six originally successful ranges. A cached 7,614-character replacement delivery was initially withheld by an erroneous stricter local threshold, then forwarded within the actual 8,500-character aggregate limit; no helper replay or duplicate source credit occurred. Complete actual result objects were saved before forwarding. A scope-construction JavaScript backtick error happened before any nested tool or file write and is retained as an operational qualification.

Twenty-four mathematical cases are written above. No native/card/advisory mathematical body for this row has been opened by Root at this freeze point. The fresh source reviewer reports a bounded 400-line packet, but Root has seen only its administrative pins. Earlier headline conditioning means pristine independence=0 and ESS=0. Source primary whole=true; external citation verification=false; mathematical execution=false; automatic_promotions=0; source-scoped/noncomposable remains the boundary. All later comparisons must be append-only, preserve this source-first text and its digest, and report any corrected claim without rewriting this pre-comparison state.
