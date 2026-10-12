# Theory390 analytic advisory derivations

These are receiver-local candidate results. Root alone admits atlas and grammar changes. `automatic_promotions=0`. The baseline, complete twenty-test questions and pre-constructor query records are frozen in `prospective-questions-v1.json` and `search-0-v1.json` through `search-6-v1.json`. No broader commitment is closed by this packet. Numerical intervals below are outward Sage MPFI/Arb intervals; exact matrices use rational coefficients. Written infinite-dimensional arguments are not formal proofs or native constructors.

## 1. Closed infinite forms, including a changed nonproduct receiver (tests 62, 64)

Let Ω={0,1}^N have the positive Markov cylinder law with initial masses (3/7,4/7) and transition rows (2/3,1/3),(2/5,3/5). This is a new nonproduct law, with every cylinder positive. Let F_k reveal the first k coordinates, E_k be conditional expectation and D_k=E_k−E_(k−1). Exhaustion of the sigma algebra gives E_k→I strongly in L²(μ). The D_k are mutually orthogonal projections, D_k1=0, and their sum is I−E_0. No product independence is needed for these facts.

Define Q(f)=Σ_{k≥1}16^k||D_kf||² with domain consisting of those functions for which the displayed sum is finite. The map f↦(E_0f,(16^(k/2)D_kf)_k) is a closed isometry for the graph norm. Thus Q is densely defined, nonnegative and closed. Its associated positive operator is L=Σ16^kD_k, with operator domain Σ16^(2k)||D_kf||²<∞. E_Nf converges to f in that graph norm, so cylinder functions are an operator core.

For t>0,

P_t=(1−e^(−16t))E_0+Σ_{k≥1}(e^(−16^kt)−e^(−16^(k+1)t))E_k.

All coefficients are nonnegative and sum one. The series converges in operator norm; replacing the suffix by its total coefficient times E_N has error at most 2e^(−16^(N+1)t). Every summand is a normal unital completely positive state-preserving map. The limit has all these properties. On L² its multiplier on D_k is e^(−16^kt), giving the semigroup law and strong continuity at zero. The Markov property of the form follows either from this Markov semigroup or directly by finite-level contraction and lower semicontinuity. Matrix amplifications follow from the same conditional expectation argument; no scalar positivity is being substituted for complete positivity.

The tracial inductive system M_(2^k), embedded by tensoring identities, has weak closure the hyperfinite finite factor. Its trace-preserving conditional expectations give exactly the same construction. Detail dimensions in its L² Hilbert space are 4^k−4^(k−1)=3·4^(k−1). In the classical filtration they are 2^(k−1). The fixed algebra is C1 in both exhaustive filtrations. A proposed injective state/expectation/generator map from a receiver with nontrivial fixed algebra must map that algebra into C1, which is impossible. This does not rule out a noninjective CP map, and no original M81 map was supplied.

A separate changed Pearson–Bellissard mechanism calculation retains its actual choice-averaged form. On a vertex v of depth j, set w_v=8^j and average (f(x)−f(y))² over independently chosen points in its two children, using their conditional μ measures. This is the quarter-metric exponent d(v)^(s−2) with s=1/2. The weighted Haar function with values p_1 and −p_0 in the two children has squared norm μ(v)p_0p_1 and eigenvalue

λ_v=w_v/[μ(v)p_0p_1]+Σ_{a proper ancestor of v}w_a/μ(child_a containing v).

Indeed its own vertex contributes w_v, each ancestor contributes w_a||f||²/μ(child_a), and every descendant contributes zero. The finite rational checker verifies the full operator eigenvector identity. The two depth-one values are 259/3 and 721/12, so the earlier affine 16^k identity cannot hold for this changed state. The sum of positive jump forms again closes by this orthogonal decomposition. The source paper defines its preferred measure through a zeta residue; identifying this new nonproduct law with that canonical measure would need a changed metric/zeta construction. We claim the reconstructed source mechanism, not that missing canonical identification. The source's Theorem 8 concerns its triadic metric and associated measure. Its formula is not a license to copy eigenvalues onto another state.

## 2. The actual Psi critical-time meromorphic expansion (test 64)

Write a=log4, c=EulerGamma+(1/2)log(3/4), and consume the original-clock bound Ψ(λ)=c+(1/2)logλ+r(λ), 0≤r(λ)≤4/(3λ). Let detail multiplicities be d b^(k−1), with (b,d)=(2,1) for the classical filtration and (4,3) for the full matrix tower. The critical time is t_c=log(b)/a. On Re t>t_c,

H(t)=Σ_{k≥1}d b^(k−1)e^(−tΨ(16^k))
    =(d/b)e^(−ct)/(e^(a(t−t_c))−1)+R(t),

R(t)=(d/b)e^(−ct)Σ_{k≥1}(b16^(−t/2))^k(e^(−tr(16^k))−1).

On a compact subset of Re t>t_c−2, |e^(−tr_k)−1|≤|t|r_k e^(|t|r_k), so this correction and all its derivatives converge normally. It is holomorphic there. Consequently the full trace has simple poles

t_m=t_c+2πim/a,   Res_(t=t_m)H=(d/b)e^(−ct_m)/a.

For real t>t_c, set z=b16^(−1−t/2). Then

−(d/b)e^(−ct)(4t/3)z/(1−z)≤R(t)≤0,

and the correction tail after k=N is bounded by the same prefactor times z^(N+1)/(1−z). In particular

H(t)=A/(t−t_c)+B+O(t−t_c),
A=(d/b)e^(−ct_c)/a,
B=−(d/b)e^(−ct_c)(1/2+c/a)+R(t_c).

This gives the exact pole and a controlled finite part, not only a comparison of growth orders. At classical t=129/256 the trace excluding the constant mode lies in [74.0000041236,74.0179026711]; A≈0.2904079109393. At t≤t_c the positive summands fail summability, including equality. The algebra-state trace remains normalized and distinct from this Hilbert-space trace.

There is a new, explicitly delimited complex-slope Gamma representation. With z=t−t_c,

1/(e^(az)−1)=e^(−az/2) Γ(1+iaz/(2π))Γ(1−iaz/(2π))/(az).

Euler reflection proves it, and its poles and residues are exactly the complete vertical lattice, including z=0. Thus the pole-carrying term is a finite complex-slope Gamma expression, while R is the explicit holomorphic correction series. This is outside the earlier finite real-slope exclusion. It does not identify the entire trace with a finite Fox-H law or produce a probability distribution. All original Thorin/Fox-H questions remain separate.

## 3. Actual geometric cylinder law and an event-preserving conditional coordinate (tests 8, 30, 52, 65)

Use the original metric a_j=z_j/(64+Σz_j), |z_j|=1, H=I+Re(aa*). The rank-two determinant identity gives

μ(u)=sqrt[1+3/D+(9−|Σz_j²|²)/(4D²)],   D=|64+Σz_j|².

Set h=1/64, Z=Σz_j, D_h=(1+hZ)(1+h Zbar). The density is the branch of
sqrt(1+3h²/D_h+h⁴(9−Z_2 Zbar_2)/(4D_h²)) equal to one at h=0. For complex |h|≤1/8 and |z_j|=1, |D_h|≥25/64 and the inner perturbation has modulus at most 3/25+18/2500<0.128. Hence the square root is holomorphic and has modulus less than 11/10. Its exact Laurent-polynomial Taylor truncation through order N has uniform remainder

(11/10)(1/8)^(N+1)/(1−1/8).

Every Laurent monomial integrates exactly over rational angular boxes using (e^(2πineb)−e^(2πinea))/(2πin), with the n=0 case b−a. Directed complex-ball exponentials enclose these constants. The box error is the uniform remainder times its volume. Division by the enclosed positive total normalizer gives certified probabilities.

For bits B_i=1{u_i/(2π)<4/9}, N=12 gives
Cov(B_0,B_1)∈[−1.538470512e−8,−1.537928672e−8],
P(B_0=1,B_2=0)∈[0.2469135253281481,0.2469135253304058],
P(B_1=1 | B_0=1,B_2=0)∈[0.4444438041233999,0.4444438041315275].

These intervals exclude zero covariance, 20/81 event mass, and 4/9 conditional probability respectively. Thus this actual geometric state cannot be relabelled as the iid history state. Integer addition retains carry C=B_0B_1. With X=B_0 xor B_1, the exact lost entropy is P(X=0)h(P(C=1|X=0))>0, computed in the packet. The entropy chain rule holds under correlation; the source's independent-block Ruzsa inequality does not, because its independence premise fails here.

Coordinate exchange symmetry gives equal unconditional probabilities of 01 and 10, so the first accepted pair is fair. It does not supply independence of repeated outputs. Conditioning on the event fixes B_0=1, so an extractor reusing (B_0,B_1) can only accept 10 and is biased. This is a concrete same-event hostile control.

There is nevertheless an actual conditional probability-space construction. Let E={B_0=1,B_2=0} and F_E(x)=P(u_1/(2π)≤x | E), obtained by integrating the same density over its two retained boxes. Strict positivity and continuity of μ imply that F_E is continuous and strictly increasing from zero to one. Therefore U=F_E(u_1/(2π)) is uniform under μ conditioned on E. Its non-dyadic binary expansion gives iid fair bits under that conditional state, while the event flag is retained. This requires access to the continuous geometric random coordinate; it does not turn a deterministic recorder into a random process and does not identify the original symbolic itinerary map. Two changed values of the conditional CDF are certified.

The iid carrier still admits a separate stronger stopping-time statement. On unused Bernoulli4/9 coordinates, stop at K accepted 01/10 pairs. The acceptance probability is 40/81 and the discarded probability 41/81. After J pairs, exact exhaustion is Σ_{j<K}binom(J,j)(40/81)^j(41/81)^(J−j), rather than a union bound. Every accepted word has conditional probability 2^(−K). Summing disjoint stopping cylinders proves the unrevealed tail remains iid and independent of the initialized event. Disjoint gamma numerator/denominator stream labels are mandatory. This theorem is not applied to the correlated geometric bits above.

## 4. Full angular logarithmic compactification and its remaining physical debt (tests 30, 52)

A one-metric-period cube loses original period markings. A different construction retains the full angular torus: s_i=theta_i/(2π) mod1, then Y_i=−log s_i on its half-open fundamental cube. Equip [0,∞]^3 with the transported smooth structure and identify each pair Y_i=0 and Y_i=∞. This is the full torus with logarithmic coordinates, not a standard reflecting orthant. The exact domain consists of f(Y)=g(e^(−Y)), g∈C∞(T³); all derivatives in D_s=−e^Y D_Y match at the identified faces.

The state becomes Z^−1 exp(−ΣY) μ(e^(−Y))dY. The flat prior becomes independent Exp1 on the same chart, whereas the geometric prior retains its tilt. The normalizer Z is certified by the Laurent computation in §3. Periodicity makes its full-torus integral equal to the averaged one-period normalizer, with the correct total-volume normalization.

For an original diffusion L=B_ij∂_ij+b_i∂_i, Ito's formula gives B_Y=diag(1/s)B diag(1/s) and b_Y,i=−b_i/s_i+B_ii/s_i², including every offdiagonal entry. Under the inherited u=3theta normalization B_s=H(6πs)^−1/(4π²). The deck translation s_i↦s_i+1/3 mod1 becomes the exact logarithmic piecewise map; a changed rational three-cycle is checked. This resolves an angular-domain producer only. The entire 95-entry Work2 carrier, its fourth marking where applicable, and the originally prescribed physical force are not supplied. A deterministic first-order recorder still has zero carré and cannot become this rank-three diffusion through a coordinate map. Numerical Euler/Beta normalization has no implicit input cast from this geometric density.

## 5. Original spectral core and a tested Clifford return (tests 10, 34)

The original H is smooth, uniformly positive, and bounded on the compact angular torus because |64+Σz_j|≥61. Its symmetric elliptic closure A has smooth eigenfunctions and a complete L² spectral basis. Elliptic graph-norm regularity gives C∞(T³)=∩_mD(A^m). It contains cos u_1 and every actual rational image A^j cos u_1; poles of the rational complex extension do not lie on the real torus. Spectral truncations give an operator core for A and for Ψ(A), whose growth is logarithmic. This infinite smooth core repairs the impossible finite Laurent closure. It is an algebra and is stable under the actual deck symmetries. Finite matrix and group extensions retain their original fixed algebra.

The actual new element g=(1+A)^−1cos u_1 satisfies Ag=cos u_1−g, ||g||∞≤1 and ||Ag||∞≤2 by the Markov resolvent formula. Set J_s(f)=e^(−sA)f⊗I_2 and R=id⊗tau_2. These are unital CP maps preserving geometric state; R J_s=P_s and ||g−P_sg||∞≤s||Ag||∞≤2s, also at finite amplification. At s=0, J_0 is a genuine algebra inclusion and R its conditional expectation, so this example does not substitute a mere Hilbert isometry for an algebra inclusion.

The two-sided source requirement fails on the new domain element 1⊗diag(1,−1): J_sR annihilates it and the error remains one. Thus these maps supply a one-sided resolvent return, not the source's full two-sided Clifford approximate order isomorphism. The flat Clifford derivations are not the variable-metric generator. The ordered Riesz adjoint −E T Pi is retained; no reordering or undeclared modular compatibility is used.

The spectral theorem proves ||z(z−A)^−1||₂≤1/sin theta outside Sigma_theta, and similarly for Ψ(A). It does not prove the source-required infinity/complete contour estimate. That exact producer, and an original receiver intertwiner preserving E81, remain pending. This is an explicit limitation of the result, not an assertion of weak-star analyticity from L².

## 6. Quartic coupled witness and a new source amplification (tests 9, 45)

On the original Fourier indices 0,4,8, retain S=diag(1/18,1/9,1/6) and V with offdiagonal entries a,b,c on edges12,23,13. The other six original diagonal entries remain unchanged. Write R_x=(S+xI)^−1. Resolvent differentiation of F(e)=D(S+eV||S) gives

D_n=(-1)^n/n ∫_0∞Tr[(VR_x)^n]dx, n≥2,
J_n=(n−1)D_n for reverse entropy.

For n=2, D_2=Σ_edges v_ij²∫r_i r_j. For n=3, D_3=−2abc∫r_1r_2r_3. For n=4,
D_4=(1/2)Σ_edges v_ij^4∫r_i²r_j²
 +a²b²∫r_1r_2²r_3+a²c²∫r_1²r_2r_3+b²c²∫r_1r_2r_3².

All integrals are explicit rational/logarithmic constants. The quartic ratio is 2+(D_3+2D_4)/(D_2+D_3+D_4). Its stationary equations are ∂_i(D_3+2D_4)D−(D_3+2D_4)∂_iD=0. For a fixed quadratic-energy constraint, subtract the corresponding multiplier times ∂_iD_2.

On the declared box with lower corner (1/500,13/5000,9/4000) and upper corner 21/20 times that vector, directed polynomial interval evaluation makes every derivative numerator strictly negative. Hence the quartic box minimum occurs at the upper boundary corner, with no interior stationary point. An independent 192-term matrix-log series with an explicit geometric remainder evaluates the actual finite entropy ratio at that corner and certifies strict positivity. This is a finite same-reference witness and a certified quartic box optimum, not an unrestricted optimum or a solution of all mixed angular directions. The saved positive angular q=991/200 sign remains an input and does not justify that stronger claim.

The actual source M9⊗classicalC2 is then amplified by M2 with faithful ancilla diag(1/3,2/3). Tensor the noncommuting target witness with population (p,1−p), reference population (2/5,3/5), and this ancilla. The two commuting conditional resets remain the actual pinching and population reset. Entropy is D_target+D_binary and production is Ψ(15)(D_target+J_target)+D_binary+J_binary at q=5,r=1. A finite rational 81-point population search chooses p and certifies a ratio below2.1, improving the inherited3.845 source example. The same complete lower constant remains1, so sharpness is not proved. The fixed algebra dimension is27 before ancillary amplification and108 afterwards; it has not been discarded.

## 7. CIR singular boundary scaling and a new nonzero drift (test 11)

The old lower-exit conditioning on (a,B) has h_a(z)=a(B−z)/(z(B−a)) for Bessel3. As a→0, h_a(z)/a→(B−z)/(Bz). The conditioned killed kernel tends (B−w)/(B−z)k_D on (0,B), with a lower absorbing atom supplied by missing interior mass. This is a singular normalized limit; unconditioned Bessel3 does not hit zero. Near the zero endpoint the inverse-radius clock ∫dt/z² diverges on a hitting path: otherwise the quadratic variation and finite variation terms in Ito log z would remain finite and log z could not tend to −∞.

For a genuine changed b=2/3, z=2sqrt x transforms x∂xx+(3/2−bx)∂x into ∂zz+(2/z−bz/2)∂z. Start from the absorbing OU kernel k_b^+(t,z,w)=k_b(t,z,w)−k_b(t,z,−w), where k_b has mean e^(−bt/2)z and variance2v, v=(1−e^(−bt))/b. Since OU applied to z equals−bz/2, the radial kernel is e^(bt/2)(w/z)k_b^+. Taking z→0 gives

p_enter(t,w)=w² exp(−w²/(4v))/(2sqrt(pi)v^(3/2)), w>0.

The Gaussian moment integral is one, and w=sqrt(v)y makes the mass/clock scaling explicit. On a finite interval, h_a(z)=∫_z^B s^−2e^(bs²/4)ds /∫_a^B s^−2e^(bs²/4)ds, so h_a/a tends the numerator. The Doob limit retains its absorbing boundary and is distinct from the unconditioned entrance kernel. No original physical excursion or inverse-clock identification follows.

## 8. New contact interval and Robin domain (test 12)

For h∈[2,5/2], the actual first toral eigenvalue is4pi²/h with multiplicity4, while the first central value ispi²h+2pi/h. Their difference is [pi²(h²−4)+2pi]/h≥4pi/5>0. The branch derivative is−4pi²/h², and strict monotonicity of Ψ preserves the nonconstant gap. Endpoints h=2 and5/2 therefore cannot have a state-unitary, same-clock generator conjugacy. Noninvertible Markov intertwiners are not excluded by this argument.

A changed Robin ground state on[0,1] is h(x)=cos[(pi/3)(x−1/2)], with outward Robin parameter pi/(3sqrt3) and eigenvaluepi²/9. Multiplication by h sends smooth Neumann functions into that Robin core. Direct differentiation gives h^−1(−d²−pi²/9)h=−d²−2h'/h d. The conservative transformed state is proportional to h²dx. Omitting the eigenvalue shift fails conservativity. This genuine one-dimensional domain map still does not identify the contact family with original RDIC.

## 9. Original Thorin Mellin and derivative control (tests 13, 41)

Retain the literal exponent ψ_u(c)=(u/2)∫_0∞e^−x log(1+3c/(4x²))dx. Positive atomic midpoint factors with weights (u/2)(e^−x_i−e^−x_(i+1)) are actual finite independent Gamma laws. Endpoint monotonicity brackets their exponent and the original integral. The same bounds used earlier at isolated c now run on an exact rational geometric mesh across [epsilon,M].

For p>0, E[X^−p]=Γ(p)^−1∫_0∞c^(p−1)L(c)dc. On [0,epsilon], the integral is bounded by epsilon^p/p. On [M,∞), retain the literal x interval[ell,4]. Both the original law and every atomic grid containing4 obey L(c)≤(1+(3/64)c)^−alpha, alpha=(u/2)(e^−ell−e^−4). Hence their upper tail is at most (3/64)^−alpha M^(p−alpha)/(alpha−p), provided p<alpha. Compact integration uses monotonicity of L and the exact weight integral (b^p−a^p)/p. This is a full Mellin error certificate with both endpoints controlled.

At u=5, ell=2^−24, R=32, epsilon=2^−24,M=2^24, the checker certifies original E[X^−1/2]∈[0.2082220462,0.2255195444] and E[X^−1]∈[0.0899226872,0.1052046560]. Positive atomic approximants have enclosed values within the respective reported difference bounds. Refining the mesh and moving the two cutoffs proves convergence on every compact negative-moment substrip allowed by the retained shape. This is an infinite positive-Gamma limit representation, not equality with any one finite Fox-H list. No high-precision assertion is made for these deliberately coarse intervals.

For j=1,2,3, differentiate under the positive integral:
ψ_u^(j)(c)=(-1)^(j−1)(j−1)!(u/2)∫e^−x[(3/4)/(x²+3c/4)]^jdx.
On c≥c0>0, omitted small-x error is at most ell c0^−j, large-x error at most e^−R(3/(4R²))^j, and cell error is the positive endpoint oscillation. Thus derivative-level errors are uniform and explicit. For the literal law, h_c(x)=(x−ψ′(c))e^(−cx) has mean zero. Its weighted Gram is

E[h_c(X)h_d(X)]=L(c+d)[(ψ′(c+d)−ψ′(c))(ψ′(c+d)−ψ′(d))−ψ″(c+d)].

The additional checker encloses this full three-observer Gram at c=1/3,2/3,4/3 and proves every diagonal strictly positive. Independent copies have zero two-leg mean; shared copies fail. Both orders of the literal source double shift integral are absolutely integrable because s/(1+cs)≤1/c and the total Thorin mass is u/2, so its double term is bounded by u²/(4cd); x e^(−cx)≤1/(ec) controls its other terms. These bounds justify the infinite-law source formula from positive finite Gamma approximants by dominated convergence. The source's unrestricted first-moment premise fails for the original law; the damped extension is independently reconstructed.

For the changed normalized two-atom chart, order0<s<t and0<w<1; divide out the permutation (w,s,t)~(1−w,t,s). At(3/7,2/3,5/2), three dampings1/3,2/3,4/3 give a nonzero exact feature-Jacobian determinant. More generally the difference of two normalized two-atom rational kappa functions has numerator degree at most2 after the leading1/c cancellation. Three distinct positive zeros force equality, and poles/residues recover the ordered atoms. Fusion s=t destroys the weight direction. Holding the new supports fixed leaves a strictly convex quadratic objective in w for the same fixed Exp1 evaluation law. The full moving-support Hessian is separately recorded; no unrestricted Thorin, Fisher, or statistical asymptotic theorem follows.

## 10. New law family, native numerical composition and trajectory boundary (tests 8, 14, 49)

The prospectively frozen ratio-law question is instantiated by independent same-rate Gamma variables with shapes a=7/997 and b=11/13. Their ratio X has Beta-prime density proportional to x^(a−1)(1+x)^−a−b; T=X/(1+X) has Beta(a,b) law. This follows by the positive change of variables (G_a,G_b)=(rt,(1−t)r) with Jacobian r, using the source's normalized Gamma mechanism. The source's special radial n/2 instance is not silently generalized geometrically; the arbitrary positive-shape probability identity is reconstructed directly.

Integration by parts gives Stein operator x(1+x)f'+[a+(1−b)x]f. For f_k=(1+x)^−k, k=2,3,4, its transformed feature is the polynomial (1−T)^(k−1)[a(1−T)+(1−b−k)T]. Beta moments E[T^j]=(a)_j/(a+b)_j are rational. The checker verifies all three feature means vanish and the full3×3 Gram matrix has positive principal minors. Disjoint observer legs therefore cancel; reusing a leg gives the positive Gram and fails cancellation. Because b<1, the undamped first moment is infinite, so the bounded-observer guard matters.

The changed a,b also pass the current public Euler native component with n=256,bits224,arithmetic budget16000 and three checker calls. The actual registered rules produce shared factors, a Beta enclosure and the final reciprocal. A two-call run preserves a useful Beta partial, while a negative shape is rejected. This is new execution of the existing admitted numerical component; this packet installs no native rules and provides no implicit physical-law cast.

The symbolic proposal can be executed with the same literal guards. The frozen campaign has no supervised model or nonempty training set from which to obtain an honest learned ranking, so that arm abstains and no ranking gain is claimed. The companion validations are one mathematical family, not independent examples. Root retains the full recurring trajectory evaluation and leakage accounting.

## 11. State-sensitive entropy bound and the remaining two-parameter limit (test 35)

For a,b>0, put r=sqrt(a/b)≥1 after exchange if needed. Then

(a−b)(log a−log b)/(sqrt(a)−sqrt(b))²
=2(r+1)log r/(r−1)≤4+2log r.

Thus pair production is bounded by [4+|log(a/b)|](sqrt(a)−sqrt(b))². Separate diagonalization of noncommuting matrices gives the same inequality after summing nonnegative overlap weights. It holds at every fixed finite amplification. On c≤a,b≤M, the factor is at most4+log(M/c), which is state-sensitive and substantially different from the previous c^−1 quadratic estimate.

This still does not automatically prove cusp uniform integrability. The actual clock has Levy density at most1/(2s), since its Thorin mass is1/2. For a fixed smooth positive truncation, the small-subordinator interval s<delta has entropy production bounded by delta E_A(rho,rho)/(2c). A critical-log cusp capped at spatial scale e^−N has a conservative derivative-energy envelope C e^(3N). Therefore along the explicit joint path delta_N=e^−4N the bound tends to zero as C e^−N/(2c). The program's displayed C=64 rows are a unit-coefficient scalar comparison; the actual original metric and matrix factor retain their own finite C and are not numerically certified by those rows.

For unrestricted joint limits, delta e^(3N) is not uniform. The new square-root bound requires logarithmically weighted energy control, and the full time-integrated LlogL chain rule remains an exact missing producer. Infinite initial production is retained and is not treated as a counterexample to integrated UI.

## 12. Original Roos differential lift and completion of the displayed scalar defect (tests 26, 27; source13)

The actual original ideals have alternating transition generators xi_h^(r−((h+j)mod2)), j=0,1. On a finite window the Roos differential is (x_h)↦(x_h−inclusion(x_(h+1))). Trivialize each principal ideal using its actual generator. The matrix then has diagonal1 and next entry−xi_h^e. The canonical coefficient map Ainf→W(k), supplied by Witt functoriality, sends every xi_h to3 and hence this differential to the matrix with next entry−3^e. For the changed r=3,depth5, both row matrices and their exact kernel basis are checked. They are surjective finite differentials; the first derived finite-window comparison cone is acyclic because specialization of a finite free split complex commutes with its cohomology. This is a differential-level compatible Ainf lift, stronger than only a coefficient map, but not an infinite-product tensor interchange.

Standard Witt reduction deletes coordinates. The source's omega_n charts have a powered transition and are different coordinates. Source semiperfection does not justify unique Frobenius roots; the actual perfect tilt does. The transported divided target retains phi(q_g)^r, including its source convention. The program preserves this guard rather than using an uncorrected q_g^r at the divided target.

For M=⊕_j Z3, derived3-adic completion is c0(Z3): each modulus has finite support and reductions are surjective, so the Roos higher inverse limit vanishes. The displayed sequence(3^j) is now in the completed source, so its old c0/direct-sum cokernel class dies in this completed coefficient comparison. This does not kill the original Bhat cohomology. In particular H0=W(k)²,H1=Bhat, and reduction modulo3 retains Bhat[3] and Bhat/3.

A new unbounded scalar test uses P=⊕_{k≥0}Z3[k] with zero differential, unbounded below cohomologically. Each degree contains one free term, so degreewise derived completion commutes in this specific receiver. Tensoring with M yields degreewise c0(Z3) after completion. The family(3^j), identical in each degree, has the uniform tail estimate j≥n modulo3^n. By contrast, a family with a unit at coordinate j=k has no uniform tail cutoff across k. This identifies the exact uniform-family condition that pointwise completion misses. No statement about arbitrary unbounded solid tensor, arbitrary product exchange, or the original full analytic Ainf realization is inferred.

## 13. Central Hermite transfer on the actual nonnormal cover (test 59)

Use the lattice convention (x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy'). For m>0 and0≤j<m, the normalized Weil–Brezin mode is

F_(m,j,h)(x,y,z)=e^(2πimz) Σ_{l∈Z}h(x+l+j/m)e^(2πi(ml+j)y),

with ||h||L²(R)=1. Integer left translations preserve this function; integrating y,z makes different summands orthogonal and its quotient L² norm is one. Hermite h may be any normalized level for the actual horizontal oscillator.

Under U_nF=F(nx,ny,n²z), write l=nq+a,0≤a<n. Then

U_nF_(m,j,h)=n^−1/2 Σ_{a=0}^{n−1}F_(n²m,nj+nma,h_n),  h_n(x)=sqrt(n)h(nx).

The code checks this exact reindexing for changed n=4,m=2,j=1,Hermite level2. Its source labels are4,12,20,28 in central frequency32, and the sum has squared norm n·(1/n)=1. Adjointness gives T on a source mode: it vanishes unless n² divides the central frequency and n divides the label. When these hold it is n^−1/2 times the target label (j'/n) mod(m'/n²), with the inverse Hermite rescaling. This coefficient is not the toral-character divisibility rule.

The inherited local homothety gives A_source U_n=n²U_nA_target on the matched evolving metric cores. Thus time3/7 on the target matches3/112 for n=4 on the source. State normalization, n^4 degree and nonnormality are retained; no fictitious global deck-group average is used. The source's timelike-center Ricci formula has the opposite signature contribution and is an explicit rejected input to positive conservative heat. An original RDIC/Psi state/domain map remains missing.

## 14. Orthogonal source challenge and complete residual handoff

The fresh corpus query returned the Markov/tangent-projection mechanism in2609.22595v1. Its exact source statement preserves one-time marginals after a conditional drift projection and retains the diffusion coefficient. It does not preserve endpoint joint laws, event flags or carry. Applied as a candidate repair for §3, it therefore lacks the needed joint-law preservation and cannot restore iid history. The full geometric cylinder covariance is its cheapest present falsifier. This orthogonal surprise is retained as a guarded future question: a reciprocal bridge with the exact original event, supplied endpoint coupling and fixed force might be useful; source proximity alone supplies none of those operands.

Every twenty-test row and every owned literal/supplemental source action remains in the successor packet. Original infinite Clifford returns, weak-star contour constants, full angular/ancillary optimum, physical itinerary/force/95-entry map, general CIR excursion clock, unrestricted Fox-H/Thorin identification, full cusp UI, canonical nonproduct PB state, complete solid tensor comparison and original Heisenberg/Psi intertwiner all remain pending with their own producers. None of the four standing clients or fifteen hard gates is closed here.
