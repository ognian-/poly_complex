# Batch0300: Root source-first review of 2609.35736

Primary `/home/ogi-agent/github/poly-assist/sources/arxiv/2609.35736/source/Bound-ZK-invariant_1_.tex`,58,684 bytes/58,664 Unicode characters/590 logical lines,SHA `41644ba5888f54ccf1592087dd04fb12fe85103392c8e2e7868d6cd62a5755e1`,mode0644. Literal version NULL/unresolved,aliases[]. Source title: *A uniform lower bound for the Zhang--Kawazumi invariant and applications to the Bogomolov conjecture*,Robert Wilms.

Root consumed the whole590-line primary, including its inline bibliography, in15 successful disjoint pinned literal deliveries of at most40 lines. No rejected primary-body guard, source clipping, partial line, heading locator, or programme execution occurred. Complete actual nested objects were captured before forwarding. One aggregate delivery combined metadata with a7,565-character source output for a total8,580 characters, exceeding8,500 by80; its full available output was visible and the failure is explicitly preserved in `/tmp/poly-september-resume36-35736-source-delivery-qualification.json`. No extra source/proof credit is assigned, and no source reread is used to erase the failure. All subsequent aggregates were computed exactly before forwarding.

This text is frozen before opening this paper's native R/C or old/fresh mathematical advisory bodies. Root did consume the fresh role's administrative receipt to route the exact primary, including a scope label; this and earlier headline context prevent pristine blind credit. Fresh report mathematical bodies remain unread at this freeze. All cases below are hand-derived, source-scoped, noncomposable, promotions0, ESS0. Whole-primary reading and inline citation descriptions do not verify the cited original works.

## 1. The Laplacian sign is fixed by the volume form

The source uses (partial barpartial f)/(pi i)=(Delta f)mu, with mu positive and total mass1 (143-144). Since dz wedge dbarz=-2i dxdy and partial_z partial_barz f=(f_xx+f_yy)/4, if mu=rho dxdy the operator is Delta f=-(f_xx+f_yy)/(2pi rho). It is the nonnegative sign of the Laplacian. Replacing it by the opposite convention would reverse the integration-by-parts energy identity, so every Green inverse and lower-bound sign must change consistently.

## 2. Green inversion subtracts the constant mode

The current equation for the logarithmic Green function Glog is Delta_x Glog(x,y)=1-delta_y relative to mu, and integral Glog mu=0. Therefore T f=-integral Glog(x,y)f(x)mu(x) satisfies Delta T f=f-integral f mu; its mean is0 by symmetry and normalization. Only on the mean-zero subspace is T an actual two-sided inverse. Delta kills constants, so T cannot be an inverse on all smooth functions. The source states this boundary in149-167. Using T on a non-mean-zero matrix is allowed as a pseudoinverse but does not restore its constant mode.

## 3. Hermitian energy and its exact nullspace

Define E(A,B)=(i/pi) integral tr(partial A wedge barpartial B). Stokes on a closed curve gives E(A,B)=integral tr(A Delta B)mu. For Hermitian A, the local density is (2/pi) sum_jk |partial_z A_jk|^2 dxdy, hence nonnegative. Zero energy makes all partial derivatives zero; the Hermitian transpose relation also kills barpartial, so connectedness makes A constant. The Stokes calculation with d tr(A dB) makes E symmetric, and Hermitian trace reality makes it real-valued. Without the real Hermitian guard, take A=i f I with nonconstant real f: the same bilinear E(A,A) is -g E(f,f), negative. It is not a positive form on arbitrary complex matrix functions. On a disconnected curve the nullspace is componentwise constants.

## 4. The canonical projector is a global mean-zero producer

With an orthonormal basis omega_j=f_j dz, mu=(i/2g) sum omega_j wedge baromega_j and integral mu=1. The canonical bundle is base-point-free for g>=2, so f never vanishes simultaneously. P=f f^*/|f|^2 is a smooth rank-one Hermitian projector. A coordinate change multiplies every f_j by the same nonzero holomorphic factor, which cancels. Moreover g P_jk mu=(i/2) omega_j wedge baromega_k, so integral gP mu=I. Thus F=gP-I has mean0, is Hermitian, and tr(F)=0 pointwise. The Green inverse V=T F is Hermitian, mean0, and Delta V=F. This is an actual canonical-curve producer; an arbitrary rank-one projector does not generally have integral gP mu=I.

## 5. The Green curvature calculation produces phi=2E(V,V)

The supplied diagonal curvature formula (170-173) has its mixed signs fixed by exterior products. Squaring gives h_diag^2=2(1-g^2 tr(P(x)P(y)))mu(x)mu(y). Since tr(F(x)F(y))=g^2 tr(P(x)P(y))-g, this equals2(1-g-tr(F(x)F(y)))mu(x)mu(y). The constant term integrates against Glog to0. Consequently phi=-2 integral_XxX Glog tr(F(x)F(y))mu(x)mu(y)=2 integral tr(VF)mu=2E(V,V). This checks the factor2 and inverse sign. The quoted definition/curvature formula and existence of the normalized Green kernel are imported Arakelov foundations, not reproved from the cited originals here.

## 6. Characteristic-zero Wronskians give generic ranks

For the canonical basis, the holomorphic coefficient functions f_j are linearly independent over C. Their Wronskian is not identically zero, so jets f,...,f^(g-1) span generically. A hand route to the local criterion uses successive constant row operations to make the analytic germs have strictly increasing vanishing orders a_1<...<a_g. Their leading Wronskian coefficient is the product of the leading coefficients times the Vandermonde product of the a_j, and has power sum a_j-g(g-1)/2. It is nonzero in characteristic0. This makes every first-k jet wedge generically nonzero. Characteristic p has the hostile pair1,z^p with zero derivatives and nonzero linear independence; this criterion and factorial frames do not transfer unchanged.

## 7. Coordinate change is triangular at every jet order

If a=dz/dztilde then ftilde=a f and d/dztilde=a d/dz. Induction gives ftilde^(r)=a^(r+1)f^(r) plus lower jet terms. The triangular diagonal is nowhere zero, so the coherent jet-generated subsheaves F_k glue. Their first-k wedge picks up a^(1+...+k)=a^(k(k+1)/2), canceled exactly by (dztilde)^(k(k+1)/2). This yields a global nonzero section W_k of det(E_k) tensor K^(k(k+1)/2). The exponent is the jet-weight sum; replacing it by k or k^2 would give the wrong degree budget.

## 8. Saturation is needed at ramification points

Locally the curve's ring is a DVR. A coherent finite module with no torsion is free, and saturation removes the torsion from the ambient quotient. Thus E_k=Sat(F_k) is a rank-k subbundle of O^g. A toy stalk F=O(z e_1) inside O^2 has rank1 generically but loses its generator in the fibre at0; Sat(F)=O e_1, with a genuine subbundle frame. The raw jet matrix can similarly drop rank at zeros of W_k. Smooth projector formulae must use frames of the saturated E_k, not a singular inverse of a raw Gram matrix.

## 9. Projector frames are independent of local trivialization

For a holomorphic full-rank frame S of E_k, Gram G=S^*S is positive definite and P_k=S G^-1 S^*. Under S'=S A for an invertible holomorphic matrix, G'=A^* G A and the A factors cancel. P_k is therefore a global smooth Hermitian idempotent of rank k, even at ramification. The nested bundles make P_k P_l=P_min(k,l). Positivity/invertibility of G is guaranteed by saturation and the frame, not by generic rank alone.

## 10. The second fundamental form only advances one flag step

Holomorphicity gives (barpartial P_k)P_k=0; taking adjoints gives P_k partial P_k=0. Differentiating P_k^2=P_k gives partial P_k=(partial P_k)P_k. For a holomorphic s in E_k, (partial P_k)s=(I-P_k)partial s. On the dense nonramified set, jet differentiation puts partial s in E_(k+1) tensor K. Its image in the locally free quotient O^g/E_(k+1) is holomorphic and vanishes densely, hence everywhere. This extends the one-step condition across ramification, without dividing by a vanishing Wronskian. For l>k it follows that partial P_k=P_l(partial P_k)P_l.

## 11. Chern curvature checks the negative degree and factor two

The determinant-frame norm is det(G). Its Chern form is -(i/2pi)partial barpartial log det(G). Differentiating G^-1 and using graded trace cyclicity gives c_1(det E_k)=-(i/2pi)tr(partial P_k wedge barpartial P_k). Thus E(P_k,P_k)=-2 deg(E_k). As a concrete normalization test, the tautological line O(-1) over P^1 has frame(1,z), metric1+|z|^2, and integral degree -1; its projector energy is2, since the local trace density integrates (2/pi) integral_C(1+|z|^2)^-2 dxdy=2. This checks the convention on an actual bundle. It is outside the canonical g>=2 producer and is not asserted to realize this paper's phi.

## 12. Orthogonality uses the osculating condition

For k<l, the one-step identity in Case10 places partial P_k on both sides inside P_l. The adjoint identity (barpartial P_l)P_l=0 and trace cyclicity then give tr(partial P_k wedge barpartial P_l)=0 pointwise. Hence E(P_k,P_l)=0. Symmetry handles l<k. The conclusion does not come from commutation of the projectors alone: it uses where their derivatives map.

## 13. An actual nested flag with nonzero cross energy

On P^1 in O^3 take the line generated on the finite chart by v=(1,z,z^2), and the plane spanned by u=(1,z,0) and e_3. They extend holomorphically across infinity, with line O(-2) and plane O(-1)+O; the line lies in the plane at every point. At z=0 the line and plane are span(e_1) and span(e_1,e_3), but dv/dz=e_2 lies outside the plane. The two second fundamental forms share the nonzero component e_1->e_2, so their cross trace density at0 is positive. For nested holomorphic projectors this cross density is the squared norm of the part of the smaller bundle's second fundamental form leaving the larger bundle: restrict the larger form to the smaller bundle and use (partial P_k)P_k. It is nonnegative everywhere and positive on a neighbourhood of0, so the integrated cross energy is nonzero. This hostile flag proves why the osculating producer is necessary; it does not refute the canonical flag in the source.

## 14. The rank moment is exact

Because P_k P_1=P_1, tr(P_k F)=g-k pointwise. Therefore E(P_k,V)=integral tr(P_k Delta V)mu=g-k. For k=g, P_g=I has zero energy and this pairing is0, exactly consistent with the constant nullspace. Unit total mass and canonical mean-zero normalization are both used; an unnormalized volume or a noncanonical projector changes this coefficient.

## 15. Proper flag degrees are strictly negative

Case11 gives deg(E_k)<=0. If deg(E_k)=0, Case3 makes P_k constant. Its pairing with V is then tr(P_k integral F mu)=0, contradicting g-k>0 for k<g. Thus d_k=-deg(E_k)>0 for every1<=k<g. A general proper holomorphic subbundle of O^g can have degree0, as a constant subspace does; properness alone is insufficient. The positive moment is the missing guard that prevents division by0 in the completed square.

## 16. Jet sections bound the denominator in the correct direction

The nonzero W_k in det(E_k) tensor K^(k(k+1)/2) has an effective zero divisor. Since deg K=2g-2, this implies d_k<=k(k+1)(g-1). Together with d_k>0, reciprocation gives1/d_k>=1/[k(k+1)(g-1)]. Negative degrees must be negated before reciprocation. This supplies a lower bound on the optimized phi, not an upper bound. The total degree-zero E_g correctly has d_g=0 and is omitted from the reciprocal sum.

## 17. Ramification excludes equality in the completed square

W_g is a nonzero section of K^(g(g+1)/2), whose degree g(g+1)(g-1)>0 for g>=2. Thus it has a zero p. W_1 is nowhere zero by canonical base-point-freeness. Choose the first index l+1 whose wedge vanishes at p: W_l(p)!=0 but W_(l+1)(p)=0, with1<=l<g. The first l jets form a local frame of E_l; the next jet at p lies in their span. Differentiating that frame therefore maps into E_l(p), and Case10's frame formula gives partial P_l(p)=barpartial P_l(p)=0.

If A=V+sum a_k P_k were constant, differentiating and using nested projectors gives tr(P_l partial V)=0: every tr(P_l partial P_k)=0 by the projector identities and cyclicity. Differentiating again at p, the derivative of P_l vanishes, so0=tr(P_l barpartial partial V)=-pi i(g-l)mu(p), impossible. Hence this A is never constant for any real coefficients. Positive semidefiniteness alone would give a weak bound; this actual ramification witness makes it strict. A zero of W_g is not assumed to make every jet projector derivative vanish, only the selected P_l.

## 18. Optimizing the full quadratic form

Set b_k=g-k and d_k=-deg(E_k)>0. Cross orthogonality and the moment identities give

E(V+sum a_k P_k,V+sum a_k P_k)=phi/2+2 sum a_k b_k+2 sum d_k a_k^2.

Completing each square selects a_k=-b_k/(2d_k), the same as b_k/(2deg E_k). The resulting energy is phi/2-sum b_k^2/(2d_k), strictly positive by Case17. Thus phi>sum (g-k)^2/d_k. This is an exact orthogonal projection in the energy quotient by constants, with a positive residual rather than a zero-energy optimizer. If the Gram matrix were not diagonal, these coefficients would not optimize it.

## 19. Harmonic-number summation is exact

For each k,

(g-k)^2/[k(k+1)]=1+g^2/k-(g+1)^2/(k+1).

Summing k=1,...,g-1 yields (g-1)+g^2 H_(g-1)-(g+1)^2(H_g-1)=g(g+2)-(2g+1)H_g. Hence the general bound is B_g=[g(g+2)-(2g+1)H_g]/(g-1). All denominators are positive and finite for g>=2. There is no continuation at g=1 supplied by this formula; the canonical flag and positive W_g degree are also different there.

## 20. Exact small-genus controls

For g=2, H_2=3/2, d_1<=2, and B_2=1/2. For g=3, H_3=11/6, d_1<=4 and d_2<=12, so the two optimized terms are at least1 and1/12, giving B_3=13/12. For g=4, H_4=25/12 gives B_4=7/4. These exact rational checks retain the factor2 from phi=2E(V,V) and the negative Chern degree. A toy energy model with the same Gram matrix tests arithmetic but would not by itself produce a curve or prove strictness.

## 21. Hyperelliptic flags descend through an actual degree-two map

Write y^2=h(x) with squarefree h of degree2g+2 and unbranched infinity. On the complement of branch points, the canonical coefficient vector is f=y^-1 rho, rho=(1,x,...,x^(g-1)). Differentiation gives an invertible triangular change between its jets and rho's jets. The latter have their first k columns independent everywhere on the finite x-chart, since the corresponding first-k minor has diagonal0!,1!,..., (k-1)!. Saturation extends this polynomial jet flag across the branch points. On the infinity chart v=1/x the analogous vector is sigma=(v^(g-1),...,1), also giving full-rank saturated frames.

The diagonal jet-frame transition entries are (-1)^m v^(g-1-2m), m=0,...,k-1. Their determinant is (-1)^(k(k-1)/2) v^(k(g-k)). This is the pullback of O_P1(-k(g-k)), not a canonical transition raised without accounting for the double cover. Therefore deg E_k=-2k(g-k). The factor2 is the actual map degree; a branch point is not a separate degree multiplier.

## 22. A concrete hyperelliptic producer and saturation at a branch point

For every g>=2 the compact smooth completion of y^2=x^(2g+2)-1 is a degree-two cover of P^1 with2g+2 distinct finite branch points and two unbranched points at infinity. Distinctness follows because h and h' have no common zero in characteristic0. Riemann-Hurwitz gives2g-2=-4+(2g+2), so its genus is exactly g. A standard holomorphic basis is x^j dx/y,j=0,...,g-1, and can be orthonormalized for the canonical metric.

At a branch point x=a use t=y as local parameter: x=a+c t^2+..., c=1/h'(a)!=0. The canonical vector is u(t)rho(x(t)), where u=(dx/dt)/y has a nonzero limiting value. Its first derivative at t=0 is proportional to rho(a), so the raw first two jets are dependent. Nevertheless the saturated rank-two plane is span(rho(a),rho'(a)) and stays rank2. This is an actual curve control of the rank-loss/saturation mechanism, not just the toy DVR module in Case8. The family produces the applicable geometry, while no explicit Green integral value of phi has been computed.

## 23. The hyperelliptic Wronskian zeros also verify strictness

In the branch parameter t, a change from the polynomial jets multiplies the full Wronskian by u(t)^g (dx/dt)^(g(g-1)/2). The polynomial rho Wronskian is the nonzero constant product_j j!. Since dx/dt has a simple zero at each branch point, W_g has zero order g(g-1)/2 there. Across2g+2 branch points the total degree is (2g+2)g(g-1)/2=g(g^2-1), exactly the degree of K^(g(g+1)/2). At a branch point W_1!=0 and W_2=0, so l=1 in Case17 and partial P_1=0 there. This verifies the strictness producer on an actual family and checks the jet exponent against global degree.

## 24. The hyperelliptic bound and comparison to the general bound

The exact degrees give phi>sum (g-k)/(2k)=g(H_g-1)/2. Compare denominators: k(k+1)(g-1)-2k(g-k)=k(k-1)(g+1)>=0. The hyperelliptic term therefore dominates each general term; equality occurs at k=1. The resulting two genus-two bounds both equal1/2, so 'stronger' does not mean strictly larger for every genus. For g=3 the hyperelliptic bound is5/4, strictly above13/12, and the concrete family has d_1=d_2=4. A change of degree-two producer or of genus requires new exact degrees.

## 25. The elementary logarithmic estimates can be verified without numerics

Since1/x is convex, its trapezoidal integral from1 to g is at most H_g-1/2-1/(2g). Thus H_g>=log g+1/2+1/(2g), implying the quoted hyperelliptic estimate g(H_g-1)/2>=g(log g-1/2)/2. For the general bound, the elementary integral comparison H_g<=1+log g gives B_g-(g-2log g)>=[g-1-3log g]/(g-1). This is positive for g>=7: log7<2 and g-1-3log g is increasing there.

The omitted small cases are exact: B_3=13/12,B_4=7/4,B_5=593/240,B_6=323/100. The required logarithmic lower bounds follow from log3>1 and log2>=2/3 (midpoint convexity of1/x on[1,2]); they give log4>=4/3, log5>4/3, log6>5/3. These are stronger than the thresholds23/24,9/8,607/480,277/200 respectively. The elementary inequalities e<3 and e^2>7 follow from the exponential series, not an executed numerical calculation. This reconstructs the ancillary g-2log g statement rather than treating 'can easily be checked' as evidence.

## 26. Arithmetic self-intersection requires its separate imported inequality

Let A_g=g(g+2)/(2g+1)-H_g=(g-1)B_g/(2g+1). Summing the strictly positive complex bounds over the d_K embeddings and applying the quoted arithmetic inequalities yields omega_a^2/d_K>A_g in general, and >g(g-1)(H_g-1)/(2g+1) in the hyperelliptic case. The graph contributions may be dropped only using their cited nonnegativity. The hyperelliptic coefficient uses the source's cited equality/stronger comparison, not the general half-coefficient. Finite semistable base extension scales both unnormalized sides by the same[L:K], so division descends the inequality. The comparison, graph nonnegativity and admissible base-change compatibility are cited imports (Zhang/Cinkir/Wilms), not established by the analytic flag alone. The more general conjectural stronger inequality must not be used as if proved for every curve.

## 27. Strictness gives the height endpoint and a uniform genus threshold

The imported height theorem gives finiteness for every c<omega_a^2/[4(g-1)] in the stated h_NT=2 d_K hhat_Theta normalization. Because the self-intersection lower bound is strict, the explicit displayed thresholds may use <= on height: they are still strictly below the true upper admissible c. The general threshold divided by d_K is T_g=B_g/[4(2g+1)]. For fixed k the summand numerator ratio R(g,k)=(g-k)^2/[(2g+1)(g-1)] is increasing for g>=k+1: its logarithmic derivative has numerator (4k-1)g-k-2>0 over a positive denominator. Each old summand grows when g increases and a new positive summand appears. Thus T_g increases for g>=2.

For g>=3 its minimum is T_3=13/336. The genus-two canonical degree2 pencil makes every genus-two curve hyperelliptic, whose stronger height threshold is1/20>13/336 (the general genus-two value1/40 would be too small). This reconstructs the source's uniform13/336 constant with its special genus-two producer. It is conditional on the cited height theorem and its exact normalization; replacing h_NT by an absolute height without adjusting d_K changes the statement.

## 28. The quantitative height bound has a strict parameter gate

The quoted quantitative theorem takes0<=rho<1/(4g). Its constant contains1/(1-4g rho) and log(1/(1-4g rho)), so the endpoint is excluded and the bound diverges there. Inserting a strict lower bound for omega_a^2 into a smaller explicit threshold ensures inclusion in the theorem's finite set; the import provides the cardinality estimate. The displayed hyperelliptic quantitative threshold in101-102 is d_K rho g(g-1)(H_g-1)/(2g+1), exactly rho times the strongest preceding hyperelliptic self-intersection lower bound. The stronger comparison coefficient2(g-1)/(2g+1) multiplies the analytic g(H_g-1)/2, so those two factors2 cancel; none is missing. No numerical cardinality or original YYZ proof has been verified here.

## 29. Absolute self-intersection and the Northcott dependencies

For omega_a^2<=c, the inspected genus-growth inequality gives g<=floor(3c+5). The finite minimum eta=min_(2<=j<=G)c_j from the quoted Yuan inequality omega_a^2>=d_K c_g max(h_Fal,1) is positive. Hence d_K<=c/eta and h_Fal<=c/eta. The cited Faltings height/moduli comparison and Torelli then yield finitely many geometric isomorphism classes for each bounded genus, and hence in total. Existence of the positive c_j does not make these final moduli bounds numerically effective.

The hypothesis is the unnormalized omega_a^2. Replacing it by omega_a^2/d_K<=c does not give the above bound on d_K. Also a bound on degree does not give finitely many number fields, and the source does not need that false assertion: it counts geometric curve classes through bounded-degree moduli and height. Infinitely many twists of one geometric curve do not violate its geometric-isomorphism conclusion. These arithmetic steps are conditional on the exact imported results; the canonical projector energy alone proves none of this Northcott statement.

## 30. Basis changes preserve degree but need not preserve the energy producer

A constant GL_g(C) basis change carries the holomorphic osculating flag to an isomorphic flag, preserving its degrees. This justifies using the convenient unnormalized polynomial hyperelliptic basis to compute those degrees. The canonical measure and the mean relation integral gP mu=I, however, require an orthonormal basis, or an explicitly carried Hermitian Gram metric. A nonunitary basis change with the same standard matrix metric is not an isometry. For example replace an orthonormal first form by2omega_1 while keeping the old canonical measure. Its raw Gram is no longer I. More exactly, if p=P_11 then the new standard-metric projector has p'=4p/(1+3p)>p wherever0<p<1. Such an open set exists because the independent nonzero canonical forms have only isolated zeros. Thus integral p' mu>integral p mu=1/g, directly disproving the old mean-I relation. Degree invariance therefore does not authorize silently changing the projector energy normalization. Unitary changes preserve both and conjugate the matrices by a constant unitary map.

## Source-first receipt and remaining debt

Before this immutable freeze, Root corrected an unfrozen Case28 draft that incorrectly called the hyperelliptic quantitative threshold conservative by a factor2: the two actual factors2 cancel, and the source threshold matches its strongest preceding bound. Case30's basis control was strengthened by its exact transformed diagonal entry. An attempted corrective patch first failed on an unnecessary partial-line context hunk; the actual thrown verification error is preserved separately, and the corrected two-hunk patch then succeeded. No matched mathematical body, new source delivery, or proof promotion preceded these draft corrections. They are not an append-only edit to an already frozen proof record.

Thirty hand cases are written before matched mathematical exposure. All590 primary logical lines were actually consumed, with15 successful literal deliveries, no body guards/clips, no extra locator/reread. The first27 lines are preamble/document start, and the inline bibliography571-589 was read as literal entries; cited original papers, cited numerical Burnside value and external computations remain unverified. The aggregate8580-character operational error is retained, with all complete source actuals saved before forwarding and zero hidden missing-body credit. Primary whole=true, mathematical programme execution=false, formal=false, native/advisory mathematical bodies unread at freeze. Future Root R/C acceptance and batch300 publication remain NULL/pending.

The local mechanism is canonical mean-zero Green inversion plus a saturated osculating flag whose projector derivatives advance one step, exact diagonal Chern energy, a rank moment, and an actual ramification strictness witness. It yields receiver-local degree budgets and genus bounds under the stated analytic foundations. A new receiver needs the real mean-zero producer, saturated holomorphic flag, one-step derivative condition, compact closed connected domain, conventions, and strictness witness. General nested subbundles, arbitrary projectors, model agreement or finite formal Gram matrices do not supply those objects. Atlas/grammar/backend/manual/client obligations unchanged; source-scoped/noncomposable, automatic_promotions0, ESS0, learned readiness closed, no training/export/RL/default execution binding.
