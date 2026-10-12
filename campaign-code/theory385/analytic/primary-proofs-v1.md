# Theory385 analytic constructions and retained interfaces

This advisory packet begins at c8165ff56db26598f423b0965f8768276d168f59. The ten prospective questions were frozen before the five current reviewed-atlas queries and five fast corpus-card queries. Actual primary mirror spans are pinned in source-exposure-v1.json. Source mirrors were read only. All arithmetic outputs use exact rational inputs and directed Sage/Arb enclosures; library arithmetic is a computational trust boundary. No analytical theorem is promoted by a CLI output. Root alone admits results. All original parents, historical contexts and the165 additive source qualifications remain operative.

## 1. A rational-shape Gamma source with unconditional errors

For any rational a in[1/8,1], let U,V be independent uniforms and put Y=-log U, X=Y^(1/a). Its proposal density is q_a(x)=a x^(a-1)exp(-x^a). The maximum of x^a-x is

 c_a=(1-a)a^(a/(1-a)) for a<1, c_1=0.

Accept when V<exp(X^a-X-c_a). The unnormalized accepted density is a exp(-c_a)x^(a-1)exp(-x), so the output is exactly Gamma(a,1), with acceptance p_a=a Gamma(a)exp(-c_a). The elementary integral over[0,1] gives a Gamma(a)>=e^-1, hence p_a>=exp(-1-c_a). This is a source-law proof, not a claim that deterministic fixture words are random. Independent disjoint coordinate families give independent Gamma components. Their normalized vector has the actual Dirichlet(a_i) law by the Gamma change of variables, whose Jacobian is total^(n-1).

With M=2^B and endpoint eta=2^-cut, restrict U to[eta,1]. Let L=log(1/eta). The map U↦X has Lipschitz bound L^(1/a-1)/(a eta). The acceptance threshold has Lipschitz bound eta^-1+that bound: its exponential factor is at most1 and X^a=-log U. Thus one trial differs from the ideal accept/reject decision only on the endpoint event, the uniform threshold cell or a threshold ambiguity strip, of total mass at most eta+M^-1+M^-1(eta^-1+LipX), plus a conservative directed-arithmetic slack. After J trials add (1-exp(-1-c_a))^J for ideal exhaustion. Sum this per-component bound over all n components; do not condition on a successful inner draw.

Let dz=M^-1 sum_i LipX_i, rho>dz, and d=2dz/rho. On a total at least rho the normalized midpoint vector differs in l1 by at most d. Since the ideal total is Gamma(A,1), A=sum a_i, its probability below2rho is at most (2rho)^A/Gamma(A+1). For fixed g>0 and positive rates b_i, accept the simplex proposal with exp(-g sum_i(b_i-min b)P_i). Write D=g(max b-min b). This exact rejection produces the unequal-rate conditional Gamma simplex law, with acceptance at least exp(-D). For K outer attempts the service union-bounds all inner failures, small-total events, threshold-cell/ambiguity events and outer exhaustion:

 beta <= K[sum_i inner_bad_i +(2rho)^A/Gamma(A+1)+M^-1+Dd+slack]
         +(1-exp(-D))^K.

The returned fallback is always a simplex vertex, even if every word is zero. Hence beta is unconditional, and the stop fixture carries the same guarantee. The good-event l1 error is d. For |v_i|<=1, the independent-copy variance identity gives covariance error at most4(d+beta); the ORIGINAL unshifted Fisher quadratic g² Var(v.P) therefore has error at most4g²(d+beta). There is no derivative of min b. Shapes1/3 and1/4 are genuine non-half-integer and below1/2; a common-rate tie is a changed case. The code does not claim all positive shapes or all-shape efficiency, although adding integer exponential summands is a prospective extension.

## 2. A substantially sharper actual angular crossing bracket

Retain the full original metric g=(2pi)²H, I<=H<=C I, C=3724/3721, and actual E81. Replace the earlier centered cosine by f=sin(6pi theta1). Conjugation reverses f and preserves the actual volume, so its mean is exactly0; ||f||<=1. Let w be the normalized metric density. C^-3/2<=w<=C^3/2 gives m=integral f²>=C^-3/2/2. Its energy is at most9 C^3/2/2, hence its actual geometric Rayleigh quotient is at most9 C³, improving18 C².

There is also a lower bound, not merely a sufficient certificate. Every deck-invariant zero-mean function has flat variance bounded by its flat energy/9. Comparing the full energies and variances gives the original invariant-sector spectral gap at least9 C^-4. The spectral theorem and monotonicity of the ORIGINAL Bernstein clock give

 Psi(9 C^-4) <= <f,Psi(Delta_g)f>/m <= Psi(9 C³),

where the upper bound uses spectral Jensen. Division by lambda=Psi(3q) brackets the actual kappa, retaining all coefficients and the full variable metric. For the admitted scalar branch d=(a,b,b), a=14979762847/10^10, b=(3-a)/2, let D0=avg d log d, J0=-avg log d, R0=1+J0/D0, S1=avg1/d, S2=avg(d-1)/d². The actual second-variation sign is that of kappa-(R0+S2/S1)/2. Both signs, and the inconclusive band, are computed rather than interpreting the sign of an upper certificate as stability.

For finite e>0 use r_j=d_j-e and the same positive divided-difference estimate as the admitted finite-amplitude derivation. The normalized entropy-production defect is bounded by e²m times

 C_e=kappa_upper avg(1/r)-S2/2-R0 S1/2
       +e[avg|d-1|/(3r³)+R0 avg1/(6r²)].

This includes every nonzero-amplitude remainder and proves descent whenever its directed upper endpoint is negative.

A different genuinely noncommuting direction in M3 tensor M2 connects indices(2,5), zero-based: the two repeated-b first-factor states and opposite ancilla eigenvalues. Its partial trace over M3 is0, while its commutator with I tensor diag(s,2-s) has modulus2e|s-1|. The perturbed2x2 block has diagonals b s,b(2-s). Exact eigenvalues and diagonal logarithms evaluate the same original production D+J and the BKM divided differences. This is distinct from the predecessor's two cross-a/b pairs. Its result is bounded to this faithful family; neither an ascent nor a descent closes the ancillary infimum.

## 3. A genuine refining finite Dirac family and the remaining C1 boundary

Partition the actual full-volume torus into N³ coordinate cubes. Their full-metric radius is at most delta_N=pi sqrt(3C)/N. For their centers x_i define

 c_ij=2pi sqrt(C) d_flat(x_i,x_j)+2delta_N.

On the finite algebra direct-sum_i M_r, faithfully represent each pair as diag(b_i,b_j), and take the self-adjoint direct sum of blocks [[0,I_r/c_ij],[I_r/c_ij,0]]. These are actual finite matrices, with eigenvalues ±1/c_ij and compact resolvent. Their commutator seminorm is exactly max_ij ||b_i-b_j||/c_ij; its kernel is the diagonal M_r. The executable constructs every block for meshes2,4,8, preserving full-metric constants and amplification. It does not name an arbitrary quotient seminorm a Dirac operator.

Let T_N be actual full-volume cell conditional averages, I_N the piecewise-constant inclusion, and S_N=P_t I_N the ORIGINAL geometric heat semigroup. Both maps are normal UCP, preserve the actual trace and fix every kernel element. Denote the actual heat displacement by d_t=sup_x integral d_g(x,y)p_t(x,dy). Compact smooth heat approximate identity implies d_t→0; an input target for d_t is explicitly a condition, not a supplied numerical proof of a specific t. The original commutator dominates directional Lipschitz norm, giving

 ||a-S_N T_N a|| <= (2delta_N+d_t) L_D(a).

Conversely c_ij<=sqrt(C)d_g(x,y)+4delta_N for x,y in the indicated cells. Averaging that inequality against the actual heat kernel gives

 ||b-T_N S_N b|| <= (sqrt(C)d_t+4delta_N) L_fin(b).

Thus both CP roundtrip error coefficients tend to0 as N→infinity and t→0. This repairs the predecessor's fixed nonzero return error. No density cap was used to prove an energy estimate.

The relative-kernel statement is precise: states differing on diagonal M_r have infinite commutator distance, since arbitrary multiples of a distinguishing kernel element are admissible. On any fixed kernel-restriction fibre the finite distance is finite and metrizes the usual topology: subtract b_0 from every component, bound the centered unit ball by max c_ij, and apply finite-dimensional compactness. On the original continuous compact carrier and fixed finite r the analogous centered equicontinuous unit ball is norm totally bounded, giving the relative weak-star metric statement. On normal densities the cap remains a separate normality/compactness restriction.

The source2610.01132 theorem also requires Lipschitz contractivity of S_N for the FULL Clifford commutator, which these estimates do not prove. All-pairs L_fin is directional at matrix level, and the completed Pauli-jet witness distinguishes it from the Clifford norm. Hence the new vanishing CP errors are real progress but do not establish the source's C1-approximate order isomorphism, scalar-kernel theorem, or an isometric limiting comparison. The missing operand is a commutator-compatible return or an explicitly quantified near-isometric replacement, not the absence of finite Dirac matrices.

## 4. Exact joint CIR duration/angular-clock observables

Keep the actual reflecting coordinate CIR process, 0<A<1, b>0, radial generator L=x partial²+(A-bx)partial and local-time normalization n(T_h<zeta)=1/s(h), s'(x)=x^-A e^(bx). For h>epsilon>0, let tau be the first downcrossing of epsilon and C_tau=integral_0^tau dt/S_t. For every k>0, direct differentiation gives

 L x^-k=[bk+k(k+1-A)/x] x^-k.

Consequently the bounded Feynman–Kac martingale, stopped between epsilon and a large upper boundary, gives

 E_h exp[-bk tau-k(k+1-A)C_tau]=(epsilon/h)^k.

The upper-boundary term disappears because x^-k≤R^-k there. Hitting epsilon occurs almost surely for the positive recurrent CIR coordinate process; localization also controls the terminal martingale. This is a joint transform of the actual random duration and retained inverse-radius clock, not a substitution of their means.

For the actual Wright–Fisher degree-m angular eigenmode, k=m+A-1>0 gives k(k+1-A)=m(m+A-1). Thus the same formula composes its correlation at the random clock, with duration Laplace parameter b(m+A-1). The angular process is the coordinate-derived stationary two-sided entrance process, independent of the radial noise in the skew-product. At zero, Ito's formula for log S shows that finite integral dt/S would force a finite log-limit, contradicting S→0. Symmetric excursion reversal gives the same entrance divergence. Therefore a WHOLE positive excursion has infinite clock at both endpoints: on the height-truncated finite excursion measure the whole-clock Laplace transform is0 for any strictly positive clock parameter. This explains the vanishing epsilon-limit, and prevents an arbitrary angular value at a zero or chronological iid zero enumeration.

Duration alone remains nontrivial. Solving (L-lambda)F=0 with F(0)=1 gives

 F_lambda(x)=Gamma(lambda/b+1-A)/Gamma(1-A) U(lambda/b,A,bx).

Its small-x expansion and s(x)~x^(1-A)/(1-A) yield the normalized inverse-local-time Laplace exponent

 n(1-e^-lambda zeta)=b^(1-A) Gamma(A) Gamma(lambda/b+1-A)
                       /[Gamma(1-A) Gamma(lambda/b)].

The derivative at0 is Gamma(A)b^-A, the total speed mass, providing an independent normalization check. The executable checks changed angular degree and epsilon and the exact ODE coefficients. It constructs no autonomous physical-time fraction semigroup.

## 5. Whole contact branch mass rather than a conditional law alone

Use the exact fixed-lattice central eigenvalues lambda_nj=pi²n²h+(2j+1)2pi n/h and multiplicity2n. For u=3+delta, p=u/2, c_u=e^-u gamma(4/3)^p, K_u=c_u pi^(1-u)/(u-2), define

 Cmain=K_u h^(2-p) zeta(1+delta).

The positive j-grid comparison and the original remainder0<=Psi(lambda)-[log(3lambda/4)/2+gamma]<=4/(3lambda) give

 Cmain(1-rho)e^-4u/(3pi²h) <= C_u <= Cmain(1+rho),
 rho=4(p-1)/(pi h²).

This deliberately conservative bound dominates the monotone midpoint error separately for every n and remains uniform as delta↓0.

Write q_u(lambda)=e^-uPsi(lambda) and A_u=integral_R² q_u(4pi²|z|²)dz. The elementary bounds Psi(lambda)<=pi sqrt(3lambda)/4 and q_u<=min(1,c_u lambda^-p) give explicit positive bounds

 8/(3pi³u²) <= A_u <= c_u^(1/p)p/[4pi(p-1)].

For the actual toral lattice, including its zero mode, square cells of radius a_h=1/sqrt(2h) yield

 |B_u/h-A_u| <=2pi a_h J+pi a_h²,
 J=1+c_3/[2(4pi²)^(3/2)].

Indeed radial monotonicity sandwiches each cell between f((r-a_h)_+) and f(r+a_h); polar integration gives the displayed error, and q_u<=q_3 bounds the one-dimensional radial integral by J. No exchange with the divergent central harmonic sum is needed. Combining these inequalities computes a nontrivial actual central probability C_u/(B_u+C_u) in critical scaling, then multiplies it by the already proved conditional central label/energy event enclosure. This is now a whole spectral-law event, with honest coarse errors.

The separate original81 map remains absent. A contact shear still sends toral mode(0,1) to(2,1), multiplying horizontal energy by5. Its lost original H1 and H3 periods and this generator mismatch survive the total-mass calculation. Geometric Haar state, conditional spectral label law and whole spectral law remain distinct.

## 6. Positive original alpha2 inversion and a valid Fox-H candidate test

The original continuous Thorin law has transform L_u(s)=e^-uPsi(s). Independent original u2 variables sum to the original u4 law: Laplace multiplication proves the equality. Both original gamma random measures add, so this construction retains the Gamma(alpha=2) random-mean factor; it is not a signed cut measure for alpha>1.

Let f2(x)=integral_0^infinity (8/3)a w(a)e^-(4a²/3)x da, with the admitted positive original u2 cut w(a). Then

 f4(x)=integral_0^x f2(t)f2(x-t)dt.

Each f2 is decreasing and nonnegative. Directed dyadic range integration with the admitted near-zero and large-a tails encloses f2 at every convolution-cell endpoint. Products of endpoint ranges therefore enclose the convolution without any unverified quadrature equality. The code evaluates changed x1 and x2 and retains explicit omitted cut tails. H(a)>=0 and sin(pi e^-a)<=pi e^-a give f2(0)<=8/3, justifying finite endpoint values.

For Mellin at z=-1, Tonelli gives E X4^-1=integral_0^infinity L4(s)ds. The same small/large-s bounds give the certified nonzero enclosure

 2/(3pi²) <= E X4^-1 <=2 sqrt(c_4).

The Gamma factor is Gamma(2-1)/Gamma(2)=1, so this also bounds E M^-1 in the original random-mean decomposition. These are coarse but rigorous tail-controlled Mellin bounds, not a fitted moment.

The independent finite Fox-H proposal is a genuine inverse-Gamma(1/2,c) law with c=3pi²/4. In standard notation its density is [c Gamma(1/2)]^-1 H_{1,0}^{0,1}[x/c | (-1/2,1); -], with moment c^z Gamma(1/2-z)/Gamma(1/2). It has the correct positive boundary z<1/2 and the same leading small-s square-root Laplace coefficient as original u4. It nevertheless fails: the exact original large-s asymptotic L4(s)~c_4 s^-2 implies E X4^-p is finite precisely for p<2, whereas the proposed inverse-Gamma has every negative moment. This rejects this fully specified valid Fox-H list, not all possible finite lists. General u>2 inversion remains open.

## 7. Growing identifying kernels and an actual planner draft

For the original u2 target define k(c)=2Psi'(c), h_c(x)=(x-k(c))e^-cx. Let c_j=1+1/(j+1), B*=1/e+k(1), and w_j=2^-j/B*². Positivity and monotonicity of the original Laplace integral imply |h_cj|<=B*. Hence

 K_m(x,y)=sum_(j=1)^m w_j h_cj(x)h_cj(y)

is bounded PSD and ||K_infinity-K_m||∞<=2^-m. Under two independent legs, its expectation is the sum of positive weighted squared feature means. If the infinite expectation is0, every feature mean vanishes. Analyticity in c and the accumulation c_j→1 give -F'(c)=k(c)F(c) throughout Re c>0; normalization at0 determines F=e^-2Psi, so Laplace uniqueness identifies the original law. A finite m still does not identify it.

For each finite m, a concrete exact competitor can also be described without assuming moment finiteness. Choose m+2 disjoint compact intervals of positive original-law mass. The (m+1)-by-(m+2) matrix with rows their mass and damped-feature integrals has a nonzero real null vector a. With 0<epsilon<=1/(2max|a_i|), the density 1+epsilon sum_i a_i1_(I_i) relative to the original law is positive, normalized, different and has exactly the same m observations. Actual finite-node execution additionally certifies positive atomic competitors for m3,4,6: the supports are respectively(1/4,5/16,15/8,31/16), (0,5/8,11/16,45/16,23/8), and(0,1/2,9/16,2,33/16,41/8,83/16). For their exact weights invert the matrix of mass and original damped features; Arb certifies positivity and nonzero determinant. The exact feature constant has the independent closed form k(c)=-(3/(4a)) Im[e^(ia)E1(ia)], a=sqrt(3c)/2, obtained by partial fractions of integral exp(-y)/(c+4y²/3)dy. The continuous target therefore differs from every atomic competitor. The null vector and the changed finite-node tests are receiver-local computations; this finite competitor result does not challenge the infinite identifying theorem.

The new draft actually uses the repository's object-bound Rule/InterfaceSpec/SearchEngine planner. Only DeclaredTwoLegProductBits385 is a raw input sort. The first rule validates distinct indexed source families and executes the original retained u2 producer, preserving its unconditional failures, sample errors and histories; its intermediate RetainedOriginalU2ThorinPair385 is not a raw certificate sort. The second rule consumes that produced value and executes the growing observer, propagating per-leg error eta_j=(2+c_j k(c_j))dX+2B_j beta and cross error sum2w_j B_j eta_j. Changed m4/m8 plans use both checker steps. The shared-family hostile rejects before the observer runs. Raw intermediate injection is a separate hostile.

This is an integration-ready mathematical/runtime DRAFT, with actual local native-engine composition tests. It has zero installed atlas-native rules and requires fresh root mathematics/runtime admission. The declared product probability law and physical source independence are explicit external premises; repeated literal words in distinct independent coordinates do not certify or refute independence. No theorem is promoted from sample output. This does not silently relabel the predecessor finite checker as native.

## 8. Initialized transcript disintegration and a sharp generator obstruction

The new integral/history producer supplies an actual initialized source376 law on two retained full transcripts with masses1/3,2/3, including control, tape lengths, history symbols and12 transitions. It is atomic, and frontier progression prevents stationarity. Tensor it with a separately declared independent uniform U. For one common event E={U<eta}, P(E)=eta; the retained transcript masses after selection are unchanged. The map

 (transcript,U) -> (transcript,Y=-log(U/eta))

has inverse Jacobian eta e^-Y. The conditional law is exactly the original atomic transcript law tensor Gamma(1,1). Thus pullback gives a normal unital state-preserving *-homomorphism from the commutative Gamma probability algebra into the selected extended history algebra. The program consumes the actual fresh producer bytes and full selected states, not a rectangle fixture substituted for the source measure. The changed test uses a different event and a later initialized prefix.

This map does not intertwine the original dynamics. The deterministic recorded transition leaves the independent U coordinate fixed, so its difference generator on f(Y)=e^-Y is0. The Gamma CIR generator y partial²+(1-y)partial gives (2y-1)e^-y, nonzero. More generally a smooth deterministic derivation has zero carré du champ on f, whereas a diffusion has a positive second-order symbol. The explicit state map therefore exposes the missing control/noise/generator operand. It does not reconstruct forgotten history, certify source physical randomness, or provide an original RDIC full-metric/core square. The rational-shape and original-Thorin independent product extensions can be tensor-added in the same manner; they inherit this dynamical obstruction.

## 9. Dedicated source6: a full-algebra analytic changed clock

On the actual original constant-deck M3 reducing algebra, A=lambda(I-E81), lambda=Psi(3q), so T_z=E81+e^-lambda z(I-E81). This is a genuine complex operator calculation. Its weak-star domain is all M3, its norm is at most3 throughout Re z>0, and z(z-A)^-1=E81+[z/(z-lambda)](I-E81) has norm at most3 on Re z<0. This finite reducing-algebra theorem is not the full original operator/domain estimate.

The source's fractional-power suggestion can nevertheless be realized on the WHOLE original algebra with a honestly changed clock. Let A be the actual weak-star generator of the original normal CP contraction T_t=e^-tPsi(L_original), and set B=sqrt(A). For |arg z|<pi/4 define the weak-star integral

 S_z=z/(2sqrt(pi)) integral_0^infinity t^-3/2 exp(-z²/(4t)) T_t dt.

For real z>0 this is positive subordination, hence normal UCP and reference-preserving. Absolute integration gives the exact operator estimate

 ||S_z|| <= |z|/sqrt(Re z²) = [cos(2arg z)]^-1/2.

Dominated differentiation on smaller sectors proves weak-star holomorphy for every pairing with the actual predual, and the scalar Laplace identity plus Fubini proves S_z S_w=S_(z+w). Thus on |arg z|<=pi/8 the uniform bound is2^(1/4). This is a full von Neumann operator estimate, not scalar positivity extrapolated to operators.

Specify the domain using the actual predual: let A_1 be its strongly continuous contraction generator; B_1 is the closure of (1/pi) integral_0^infinity t^-1/2 A_1(t+A_1)^-1 dt on D(A_1). Let B=B_1^* with its dual domain, namely those x for which pairing against B_1 extends to a bounded functional on L1. This is weak-star densely defined, and is the generator just constructed. On the original smooth common core it agrees spectrally with sqrt(Psi(L_original)).

For a complex resolvent point z outside the sector of angle3pi/8, rotate the semigroup integration ray by sign(arg z)3pi/16. The real part of z times that ray is at most-|z|sin(pi/16), while the semigroup norm is at most[cos(3pi/8)]^-1/2. The convergent weak-star Laplace resolvent therefore gives

 ||z(z-B)^-1|| <=[sqrt(cos(3pi/8)) sin(pi/16)]^-1.

This supplies an actual domain, complex sector and resolvent bound for the changed operator. The CLI also compares original and square-root complex multipliers on the genuine reducing algebra. The ORIGINAL clock A remains distinct; no theorem asserting its full-sector estimate is claimed. All97 original source6 qualifications retain their exact literal and family residuals and add this watched square-root-clock producer.

## 10. Dedicated source39: actual jump production and finite-entropy convergence

The source lemma explicitly assumes the regular identity -d Ent/dt=4E(sqrt h,sqrt h). That identity is not the original subordinated jump identity. In the original constant-deck algebra use h=(a,b,b), average1, A=lambda(I-E). Its exact production is

 I(h)=lambda avg[(h-1)log h],

whereas4E(sqrt h)=4lambda[1-(avg sqrt h)²]. Pairwise symmetrization and (r-s)(log r-log s)>=4(sqrt r-sqrt s)² give strict inequality whenever the density is nonconstant. This is a hostile for the ACTUAL original jump generator; the predecessor's unrelated capped high-frequency local-Dirac hostile is not used as a nonlocal theorem. For general regular faithful matrices the exact functional is tau(Ah log h), with BKM derivative conventions; no local chain rule has been inserted.

There is also a new positive finite-entropy approximation result on this actual reducing algebra. Let h_n=(3-2/n,1/n,1/n) and h=(3,0,0). Every h_n is a regular faithful density; Ent(h_n)→log3=Ent(h). Evolution is explicit:

 h_n(t)=1+e^-lambda t(h_n-1), h(t)=1+e^-lambda t(h-1).

For every t>0 these are faithful and I(h_n(t))→I(h(t)). Direct differentiation and integration give

 integral_0^T I(h_n(t))dt=Ent(h_n)-Ent(h_n(T))
   -> log3-Ent(h(T))=integral_0^T I(h(t))dt.

The last equality follows first on[epsilon,T] and then epsilon↓0 by explicit entropy continuity. All productions are nonnegative. Scheffe's lemma consequently gives L1([0,T]) convergence of the actual logarithmic production, hence uniform integrability, including the singular initial endpoint. This is a genuine time-integrated energy convergence result, not a density cap assertion. Changed n16 and1024 are computed with directed original lambda and a strict source-identity defect. Extension to arbitrary unbounded finite-entropy diffuse or amplified data remains a pending original obligation on all68 exact qualified bindings.
