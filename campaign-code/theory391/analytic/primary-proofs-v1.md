# Theory391 analytic lane: new receiver-local derivations

Advisory packet, automatic_promotions=0. Baseline and complete ownership are pinned by `../root/assignment-analytic-v1.json`. The twenty numbered tests and 950 inherited binding rows remain separate from whole-parent closure. All source hypotheses, branches, states, coefficients and original markings survive. No new native rule is installed. Sources were inspected only after the blind packet was sealed; `source-read-pins-v1.json` records literal files and intervals. Source13 implementation credit belongs to the integral lane only.

## 1. Canonical PB geometry for the actual Markov law (62)

Let pi=(3/7,4/7), P=((2/3,1/3),(2/5,3/5)), and mu([w])=pi(w1)prod P(wi,wi+1). For the root put mu=1. On the boundary of the binary tree define diam(v)=mu(v)^2 and distance(x,y)=diam(x meet y). Strictly positive probabilities bounded away from one make this a compact regular ultrametric without isolated points. The resulting metric is new: for fair probabilities it reduces to the quarter metric, but here same-depth diameters differ.

Set q=2s and P_q=(P_ij^q) entrywise. The PB Dirac zeta function, with its two-dimensional vertex fiber, is

    zeta(s)=2[1+pi_q (I-P_q)^(-1) 1], Re(s)>1/2.

For real q>1 every row sum of P_q is less than one, proving convergence. For q<1 every row sum exceeds one, proving divergence. At q=1, P is primitive with right vector1, stationary left vector l=(6/11,5/11), and simple Perron eigenvalue1. Differentiation of the simple eigenvalue gives

    lambda'(1)=sum_i,j l_i P_ij log(P_ij)=-h<0.

The adjugate formula for the 2x2 resolvent, or its simple spectral projection, therefore gives `(I-P_q)^(-1)=1*l/[(q-1)h]+O(1)`. For a cylinder [v] ending in i its descendant trace is `2 mu(v)^q e_i^T(I-P_q)^(-1)1`. Ancestors contribute only finitely many bounded terms, independently of the source choice function. Dividing by zeta and taking s down to1/2 gives exactly mu(v). Cylinder approximation then proves the canonical PB zeta state is the original Markov mu on every continuous function. This supplies the formerly missing canonical state, not merely a chosen auxiliary measure. It also proves dimension1/2; alternatively the bounded child ratios make mu Ahlfors1/2 regular.

For the source form at parameter s=1/2, the vertex weight is diam(v)^(s-2)=mu(v)^(-3). The weighted Haar detail at v has value p1 on child0 and -p0 on child1. Direct evaluation of the averaged two-child difference form yields

    lambda_v = mu(v)^(-4)/(p0 p1) + sum_(a proper ancestor v) mu(a)^(-3)/mu(child_a(v)).

The root eigenvalue is49/12. The depth-one values are computed as exact rationals in `pb-output-v1.json` and are unequal. Thus canonical PB geometry is now supplied, but no affine16^k spectrum survives this nonproduct change automatically. The closed form is the sum of lambda_v times squared Haar coefficients; the operator domain uses lambda_v squared. Finite cylinders are a form and operator core because their orthogonal detail projections converge in those weighted norms. The state and Dirichlet form are distinct from the full matrix tower's Hilbert multiplicities.

The original finite M81 receiver still has no unital star embedding into any M_(2^N), since matrix dimensions require81 to divide2^N. An abstract M81 subfactor in the hyperfinite II1 factor is possible and is a legitimate reopening route; its expectation, retained fixed algebra and first two generator detail levels must be supplied rather than inferred from existence.

## 2. Whole hierarchical trace by compatible Gamma representations (64)

The actual clock is `Psi(lambda)=1/2 integral_0^infty exp(-x)log(1+3lambda/(4x^2))dx`. Put c=EulerGamma+(1/2)log(3/4), a=log4. Separating the logarithm gives

    Psi(lambda)=c+(1/2)log(lambda)+r(lambda),
    r(lambda)=1/2 integral exp(-x)log(1+4x^2/(3lambda))dx.

For y>=0 the finite alternating expansion of log(1+y) has remainder bounded by y^(N+1)/(N+1). Integrating the exact exponential moments gives, for every finite N,

    r(lambda)=sum_(j=1)^N r_j lambda^(-j)+O_N(lambda^(-N-1)),
    r_j=(-1)^(j+1)(2j)!/(2j)*(4/3)^j,
    |remainder| <= (2N+2)!/(2(N+1))*(4/(3lambda))^(N+1).

No convergence of the factorial series is claimed. In fact its radius is zero. Define polynomials C0=1 and

    C_n(t)=-(t/n)sum_(j=1)^n j r_j C_(n-j)(t).

They are the formal coefficients of exp(-t sum r_j z^j). On any compact set of t, the finite expansion of exp(-t r(lambda)) has remainder O(lambda^(-N-1)); this follows from the displayed r bound, its r=O(lambda^-1) bound, and the finite Taylor formula for the exponential.

For multiplicities d b^(k-1), put tc=log(b)/log4. The actual full positive Hilbert trace excluding its zero mode therefore has the exact representation

    H(t)=(d/b) exp(-ct) sum_(n=0)^N C_n(t)/[exp(a(t-tc+2n))-1] + R_N(t),

where R_N is the explicit sum over k>=1 of the original exponential minus its first N+1 terms. The remainder converges normally on Re(t)>tc-2(N+1). This is an exact identity first on Re(t)>tc and then by continuation. Adjacent representations agree on overlap, giving a meromorphic continuation to the entire t-plane. Every possible pole is simple and lies at

    t_nm=tc-2n+2pi i m/log4,
    residue=(d/b)exp(-c t_nm) C_n(t_nm)/log4.

A zero of C_n at that location cancels that pole; the formula is not a claim that no cancellation ever occurs. The code computes five correction polynomials and the first four real lattice residues for classical (b,d,tc)=(2,1,1/2) and matrix (4,3,1).

Each geometric factor equals `exp(-az/2) Gamma(1+iaz/(2pi))Gamma(1-iaz/(2pi))/(az)` with z=t-tc+2n. Consequently this is a whole-trace family of finite complex-slope Gamma representations with a controlled normal-convergence correction on every half-plane. It goes beyond the old leading pole plus one holomorphic strip. It is not a convergent sum of the divergent factorial coefficients, not a finite real-slope Fox-H identification, and not a probability law or a normalized algebra-state trace.

## 3. Literal Thorin full negative-moment strip and original-law Hessian (13,41)

For time u the Laplace transform is L_u(c)=exp(-u Psi(c)). The exact decomposition in Section2 has0<=r(c)<=4/(3c). Hence

    exp(-u c0)c^(-u/2)exp(-4u/(3c)) <= L_u(c) <= exp(-u c0)c^(-u/2).

Tonelli's positive Mellin formula proves that E[X^-p] is finite exactly for0<p<u/2; at and beyond u/2 the lower bound forces divergence. This replaces the merely sufficient retained-octave shape threshold with the full literal strip. For an upper cutoff M the remaining Mellin integral is at most

    exp(-u c0) M^(p-u/2)/[(u/2-p)Gamma(p)].

The new p=12/5 at u=5 is close to the endpoint5/2. Two independent refinements decrease the x cutoff, enlarge its upper limit and the c upper limit, and double both interval grids. Below c64, positive exponential cell weights and monotonicity bound the literal integral. Above c64, the displayed asymptotic sandwich is sharper. The two certificates include separate lower- and upper-end Mellin errors. They do not pretend to be high-precision values. No finite Gamma approximation is relabelled as the exact law.

A genuinely original-law moving-atom objective is now declared:

    F(w,s,t)=sum_c E_original[exp(-2cX)(X-kappa_theta(c))^2],
    kappa_theta(c)=w s/(1+c s)+(1-w)t/(1+c t), c=1/3,2/3,4/3.

Its full parameter Hessian is

    2sum_c L_u(2c)[grad(kappa)grad(kappa)^T+(kappa-psi_u'(2c))Hess(kappa)].

This is obtained by expanding the actual damped square and differentiating its rational parameter functions on an ordered compact chart. The damping makes every required original moment finite. No Fisher or source KSD equality is asserted. At(w,s,t)=(3/7,2/3,5/2), directed literal-law quadrature gives a strictly negative determinant at both refinements, while the weight diagonal is strictly positive. Therefore the full original-law Hessian is indefinite, even though the fixed-support weight problem is strictly convex. This carries the former Exp1 hostile into the literal original law and prevents an unjustified global convexity inference. The exact interval matrices and all derivative ingredients are recorded.

## 4. Actual nonconstant angular cubic/quartic coupling (9)

Keep the same reference diagonal(1/18,1/9,1/6) and same three matrix edges. Let lambda=Psi(2973/200), B=Psi(A+2973/200)-lambda on the original geometric torus, where A is its positive metric generator. The shifted exponent is Bernstein, so B generates a state-preserving Markov semigroup and has the same constant kernel. Set

    g=(1+B)^(-1)[(cos(u1)-mu(cos(u1)))/2].

Then mu(g)=0, ||g||infinity<=1, ||Bg||infinity<=2, and g is nonconstant. The inherited smooth resolvent domain is retained. Replace only edge a by a+epsilon g, keeping b,c constant. Write m_j=mu(g^j) and J_j=mu(g^j Bg). These are actual receiver moments, with |m_j|<=1, |J_j|<=2 and J1>=0.

Let A,Bc,Cc be the three quadratic resolvent coefficients, T the triple integral, U,V,W the edge quartic integrals and X,Y,Z the shared-vertex quartic integrals from the exact inherited reference. Averaging gives

    D2=A(a^2+epsilon^2 m2)+Bc b^2+Cc c^2,
    D3=-2T abc,
    D4=U/2(a^4+6a^2 epsilon^2 m2+4a epsilon^3 m3+epsilon^4 m4)
       +(V b^4+W c^4)/2
       +(X b^2+Y c^2)(a^2+epsilon^2 m2)+Z b^2 c^2.

Production is the derivative of each homogeneous entropy term in the actual generator direction. Thus I2=2lambda D2+2A epsilon^2 J1, I3=3lambda D3, and

    I4=4lambda D4
       +2U(3a^2 epsilon^2 J1+3a epsilon^3 J2+epsilon^4 J3)
       +2(X b^2+Y c^2)epsilon^2 J1.

This computes every cross term through order four on a genuinely nonconstant angular state. The exact symbolic and interval certificate uses epsilon=10^-6, the original q=991/200, lambda in[1,10], all moment guards and the previously retained amplitude box. It expands each full derivative numerator before evaluating the interval. All three remain strictly negative. Therefore this nonconstant angular quartic box has its minimum at the upper corner, with positivity secured by the unchanged Gershgorin margin. The true resolvent moments have not been individually numerically integrated; interval guards suffice for this stated sign. The claim is a quartic box result, not the global exact entropy optimum or an arbitrary ancillary optimum. The fifth-order remainder and a larger angular amplitude remain concrete successors.

## 5. Joint population improvement and full ancillary boundary (45)

For the original C2 reset, q=2/5. Write D(p||q), J=D(q||p). The scalar production ratio is1+J/D. Its derivative numerator G=J'D-JD', and G'=J''D-JD''. Directed logs give G<0 at4998624708/10^10, G>0 at4998624709/10^10 and G'>0 throughout this interval. Thus there is exactly one stationary point in that interval and it is a strict local minimum, with ratio about1.98650315, improving the finite grid witness. No global uniqueness outside the certified interval is asserted.

For product target/fiber states, total production/entropy is the D-weighted average of the target and fiber ratios. The inherited small positive triangle and every radial scaling toward zero have target ratio above3, whereas this fiber interval is below1.987. To see the uniform target bound, relative Gershgorin gives ||sigma^-1/2 V sigma^-1/2||<1/10. Resolvent comparison bounds the relative-entropy Hessian along sigma+tV between(1+delta)^-1 and(1-delta)^-1 times its value at sigma. Integrating with weights t and1-t gives J/D>9/11, and lambda=Psi(15)>17/10 gives lambda(1+J/D)>34/11>3. Scaling the target amplitudes toward zero therefore approaches the fiber minimum from above in this product cone; small noncommuting positive witnesses remain available. This is a boundary optimization over the target-amplitude closure, not a claim that every possible target or entangled ancilla has larger ratio. The true fixed algebra remains dimension27, becomes108 after M2 amplification and243 after M3. A supposed original intertwiner must still act on every one of these zero modes.

## 6. Infinity resolvent and an actual finite state-preserving return (10,34)

For B=A or Psi(A), the Markov semigroup is a complete contraction. If Re(z)<0 then its weak-star Laplace resolvent gives

    (z-B)^(-1)=-integral_0^infinity exp(tz)exp(-tB)dt,
    ||z(z-B)^(-1)||cb <= |z|/(-Re z).

Consequently the original receiver, at every finite matrix amplification, has an explicit infinity bound sqrt2 outside the sector of angle3pi/4. This is an infinity result, not the old L2 estimate. It does not prove the literal source's analytic sector strictly belowpi/2. That exact narrower contour remains pending.

There is also a different, genuinely state-preserving finite approximation. Partition the actual geometric torus into angular cubes of mesh2^-N. Let R_N be conditional averaging with the actual volume measure on those cubes; J_N includes the resulting finite commutative algebra as step functions. Tensor both with id_M2. Then R_N J_N=id on the entire finite algebra, including traceless ancillary constants. They are unital completely positive and state-preserving. For a smooth original resolvent element g,

    ||g-J_N R_N g||infinity <= sqrt3 2^-N ||grad g||infinity.

The right side is finite by smoothness; no uncomputed numerical gradient constant is supplied. The source Clifford requirement still fails: a nonconstant step approximation has jumps and infinite classical Lipschitz/Dirac seminorm. Thus this candidate repairs state and both order returns on its declared finite range, but loses the smooth derivation bound. Keeping the full ancilla avoids the old trace-out hostile; it does not supply the desired finite Clifford/spectral approximation. The ordered Riesz adjoint remains -E T Pi, with modular compatibility and domain obligations explicit.

## 7. A competing cusp schedule disproves initial joint UI (35)

The actual smooth uniformly elliptic geometric heat has a local positive Gaussian lower bound. In a fixed coordinate chart take the inherited one-coordinate cusp f(r)=1/[r log(1/r)^p],2<p<=3, smoothly capped for r<exp(-N). Its L1 normalizers are bounded above and below uniformly. Retain the literal reference sigma=I3/3 tensor diag(1/6,1/3,1/2) and R=sigma+epsilon(E04+E40),0<epsilon<=1/144. Take rho_N=f_N R with the normalized positive cusp cutoff. These retain the actual lower floor7/1152. On the no-deck-jump component, rho_N(x) and rho_N(y) are scalar multiples of the same R, so their logarithm difference is exactly log(f_N(x)/f_N(y))I, even though R does not commute with sigma. The scalar lower bound therefore transfers exactly, with Tr R=1.

Put s=exp(-2m), x1=exp(-n) with2m<=n<=(5/2)m, and y1 in[exp(-m),2exp(-m)]. Integrate the other coordinates over a fixed interior patch and their heat-scale neighborhoods. The Gaussian lower bound gives a uniformly positive probability of this y band from each such x. On it, f(x)>>f(y), log(f(x)/f(y))>=c m for large m, and

    integral_(exp(-(5/2)m))^(exp(-2m)) f(x)dx >= c m^(1-p).

Hence the symmetric heat entropy production is at least c m^(2-p). A finite deck extension retains a no-deck-jump component of uniformly positive weight for these small times, so it does not remove this lower bound. For m<=N/3 the inspected radii satisfy n<=5N/6, so they stay uniformly outside the cap and its smoothing region. Equivalently choose the original amplitude cutoffs M_N proportional to exp(N)/N^p; this is a reparameterized sequence of the same inherited truncation family.

The literal Levy density is

    nu(s)=(1/(2s))integral_0^infinity exp(-x)exp(-4x^2 s/3)dx.

Restrict x to[0,1] to obtain nu(s)>=c/s for0<s<=1. Choose delta_N=exp(-N/3), equivalently m>=N/6. Integrating m fromN/6 toN/3 yields

    I_(s<delta_N)(rho_N) >= c integral_(N/6)^(N/3) m^(2-p)dm.

At p=3 this is c log2>0, and for p<3 it grows as a positive multiple of N^(3-p). Initial-data production is therefore not jointly uniformly integrable in cusp cap and small-jump cutoff. This is stronger than failure of the previous upper bound. It is consistent with the previously proved vanishing much-faster diagonal cutoff exp(-4N). It does **not** disprove time-integrated entropy dissipation or decide the original LlogL chain rule after positive evolution time; that successor must retain the time variable. This written analytic argument uses the standard local Gaussian heat-kernel theorem for the actual smooth uniformly elliptic operator; no finite numerical heat-kernel certificate or Lean proof is claimed.

## 8. Infinite specialized Roos sections and nonuniform scalar defect (26,27)

For the actual specialized alternating row put e_h=r-((h+j)mod2), r>=3. On compact profinite test space S, sections are C(S,Z3) with their uniform p-adic norm. Let `(T x)_h=3^e_h x_(h+1)`. Then T^K is divisible by3^(2K), uniformly in h and S. Therefore

    (1-T)^(-1)=sum_(K>=0)T^K

converges uniformly and continuously on every product of these section modules. It is natural in S, and reduction modulo3^n uses only ceil(n/2) terms. Both inverse identities follow from telescoping and the uniform tail. This constructs an actual infinite-row inverse on compact sections, not only a finite matrix inverse. The checker uses two changed r values and three moduli.

Now take the scalar complex with P^(-k)=direct_sum_(j>=0)Z3 in every k>=0 and zero differential. Each nonpositive degree has genuinely infinite rank. Its degreewise derived completion is c0_j(Z3). Completion of `(direct_sum_j Z3) tensor product_h Z3` consists of arrays uniformly c0 in j across h; `product_h c0_j(Z3)` requires only pointwise c0. The diagonal array a_hj=1_(h=j) survives their quotient modulo every3^n, so the termwise completed tensor/product map is not surjective. This is a literal new infinite-rank obstruction.

Nevertheless the same sum T^K preserves uniform-c0, pointwise-c0 and their quotient, because h-shifts preserve uniform tail control and the coefficient bound is independent of every index. It contracts the two-term specialized row comparison cone. This exhibits a useful distinction: a nonzero termwise interchange defect need not survive the row differential. The original full total complex, its H0=W(k)^2 and H1=Bhat, its Ainf topology and its analytic/solid base-change map remain unproved. In particular xi_h is not automatically p-adically contracting before specialization, and no uniform completed totalization across all cohomological degrees is inferred. Root's new C10/CM11 2/5 torsion square is a separate coefficient guard, not a license to delete Bhat or derived reduction torsion.

## 9. Actual angular itinerary decoding and quantitative event cost (8,30,52,65)

There is now an actual itinerary map on the original angular carrier: let i_n(s1) be its successive binary coordinate digits, with a fixed dyadic convention. The inverse is `s1=sum i_n 2^-n`. This is the coordinate-refinement itinerary, not an identification with the original physical tag/recorder itinerary. For the same original metric H=I+Re(aa*) and |64+sum z|>=61, the rank-two determinant bound gives

    1<=mu(s)<=1+3/61^2=:M.

For E={s0<4/9,s2>=4/9}, the actual conditional CDF F_E has derivative between1/M andM. Thus U=F_E(sum i_n2^-n) is an exact uniform variable under mu conditioned on E and retains the event flag. Its binary digits have all joint word masses2^-K; disjoint digit subsequences give independent output streams. For a finite N-digit input prefix, each U threshold can be ambiguous on probability at most2M2^-N. A union over2^K-1 thresholds yields the explicit bound in `physical-output-v1.json` atN28,K8. It is a measurable law construction with a certified finite-prefix ambiguity budget, not a smooth generator intertwiner.

The original symbolic Bernoulli event mass is20/81 while the actual geometric event has the strictly smaller certified mass retained in Theory390. Any coupling that tries to keep those two event flags equal must edit a set of mass at least their difference; this follows from |P(E)-P(F)|<=P(E triangle F) and is attained for the two Bernoulli flags by threshold coupling. The quantitative lower bound is recorded separately. Thus no exact measure-preserving map can preserve that literal event under both states. The conditional coordinate construction correctly uses the geometric mass instead.

A bit threshold has a jump across a smooth hypersurface and is not in the original smooth elliptic core. The measurable decoder therefore fails the original state/core/force adapter independently of its correct law. Under an actual smooth coordinate map the second-order symbol transforms by J B J^T; a deterministic recorder with zero symbol remains zero. These are concrete candidate tests, not a no-go theorem for all stochastic/enlarged physical realizations. The full85/95 Work2 carrier, its fourth marking, actual -10/-11/-12 tail access and prescribed force remain pending. New nonlinear three-chart and fixed-force work from the integral lane can reopen this map only with those precise operands.

## 10. Shared Gamma DAG and honest ranking comparison (14,49)

Let A,B,C be independent unit-rate Gammas of shapes a=5/17,b=13/7,c=17/9. Set X=A/B, Y=A/C. Positive change of variables gives Beta-prime marginals, but the joint ratios share A. Direct Gamma moments give

    E[X]=a/(b-1), E[Y]=a/(c-1),
    E[XY]=a(a+1)/[(b-1)(c-1)],
    Cov(X,Y)=a/[(b-1)(c-1)]>0.

Here b,c are below2: the individual second moments diverge even though the first cross moment and the covariance expression are finite. No finite L2 Gram or variance bound is inferred. The strict new checker retains this dependence and rejects an independence declaration, negative shapes, divergent inverse denominator moments and a physical-history input cast. Two changed positive contracts and four hostiles are executed. The current native Euler component independently executes the new marginal numeric target with three checker calls; its exact output is losslessly gzipped to keep repository artifacts compact. Numeric shared factors are not random stream labels and do not certify a physical law.

A prospectively frozen deterministic shared-stream score ranker and the symbolic lexical baseline each actually execute all six contracts with one checker call per contract (twelve calls total). There is only one compatible registered service action, so this is explicitly a degenerate route comparison. They agree; the learned arm abstains because no trained frozen model was supplied. These cases are one mathematical family. The current campaign and entire lineage are held out from fitting (none occurs); no nonempty training or predictive gain is invented. Readiness for return-conditioned/RL training remains false. Root's broader trajectory lane retains its own accounting.

## 11. CIR clock, contact/Robin and original Heisenberg-map probes (11,12,59)

For A=3/2,b=0 on0<z<3, the old lower-exit mass h_a(z)=a(3-z)/(z(3-a)) has normalized limit h0=(3-z)/(3z). Direct differentiation gives the conditioned limiting generator dzz-2/(3-z)dz. At z=1 the event mass is2a/(3-a), with mass/a tending2/3. The limiting physical-time kernel has an absorbing0 atom. Under the original inverse-radius clock ds=dt/z^2, reaching0 takes infinite s, so at each finite changed time that atom is absent. This gives an exact clock/order-of-limits distinction; no physical excursion normalization is silently substituted.

For the contact toral sector, the actual anisotropic toral cover diag(2,1) sends the two first coordinate frequencies to squared factors4 and1. No one clock makes it an operator conjugacy, before central modes are even checked. The product Robin map `f(x,y)->h(x)h(y)f(x,y)` with h=cos[(pi/3)(x-1/2)] has exact shift2pi^2/9 and stateh(x)^2h(y)^2dxdy; it remains a two-dimensional weighted-domain map, not a contact central-spectrum map.

For the Heisenberg cover n=3, a source central mode(m',j')=(18,9) transfers to target(2,1) with coefficient1/sqrt3, while(19,9) is killed. The actual central-coordinate forgetful torus projection kills both, so it fails the retained coefficient test and cannot supply the proposed faithful original adapter. This rejects a specific plausible map, not every noninvertible Markov map. The full cover retains degree81, normalized trace and energy factor9. A timelike central signature has a negative quadratic central term dominating its positive O(|m|) oscillator term; its would-be positive heat generator is unbounded below and exp(-tA) is unbounded for t>0. This is an explicit signature hostile, beyond merely labelling the source pseudo-Riemannian.

## 12. Fresh orthogonal surprise: conditioning as a typed state transform

The fresh corpus query returned2609.22499v1, whose Q-process theorem distinguishes the endpoint quasi-stationary measure, bulk quasi-ergodic measure and finite-horizon conditioned law. The new actual finite killed kernel is

    Q=((8/15,4/15),(6/25,9/25)),

obtained by soft killing the changed Markov chain with survival probabilities4/5 and3/5. Its positive Perron pair (lambda,h) gives the exact stochastic transform `P^Q_ij=Q_ij h_j/(lambda h_i)`. The source's positive finite-kernel hypotheses hold. The checker constructs the radical Perron data, the endpoint left eigenmeasure, the distinct stationary bulk measure proportional to mu_i h_i, and the exact finite-survival-six first transition. It checks row sums and stationarity symbolically.

This is an actual use of the retrieved mechanism. It supplies a new cross-line question: combine the canonical Markov PB geometry of Section1 with a declared survival-conditioned state, retaining its new metric and generator. Endpoint and bulk laws cannot be conflated. The source's metric-pole stable-law conclusions require non-atomic local geometry and do not apply to this finite example; no such conclusion is imported. The original physical event is also not declared to be this cemetery event.

The fresh integral packet also splits the next genuinely unvisited original bit -12; both child cylinders preserve both endpoint tubes, but its physical density integral remains conditional on an original itinerary map. Its three-chart T(-2) after T5 equals T3 cocycle preserves the intermediate pole guard. The fixed-force correction family has exact rank6 versus augmented7, so the tested entire six-dimensional quadratic Hamiltonian family fails; none of these are relabelled as a solution of the full original force problem.

External analytic dependency checked: [Aronson, Gaussian Estimates: A Brief History, pp.1–2](https://arxiv.org/pdf/1707.04620), written by the author of the original bounds, states the two-sided Gaussian theorem with uniform ellipticity and bounded lower coefficients. The actual periodic smooth coefficient lift satisfies those hypotheses; periodization and the bounded positive volume density transfer its local lower bound to the original torus. The primary1967 AMS PDF returned403; no claim of reading that inaccessible PDF is made.

On the exact geometric conditional CDF output, the first digit from each of two disjoint digit subsequences is genuinely independent fair Bernoulli. For these changed output bits, carry C=B1 B2 and XOR X have H(C|X)=(1/2)log2. Thus the source independent-block carry premise is now available on this declared measurable conditional output; it remains unavailable on the raw correlated geometric bits or unsupplied physical recorder stream.
