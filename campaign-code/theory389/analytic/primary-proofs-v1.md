# Theory389 analytic advisory derivations

Baseline c430cd308d4c16f3dad60f241aeed6dc80d646c6. These are proposed scoped results, not root promotions. The fifteen inherited analytic tests and three owned Cantor supplements remain distinct. Original physical history, force, marked periods, M81 expectation and weak-star Psi core are not identified with a new Cantor carrier. Exact finite checks, interval computations and written proofs are separated below.

## Cantor conditioning, matrix tower and domains

For any p in (0,1), use the Bernoulli product measure with probability p for bit1. On the depth-N functions, E_k averages the unrevealed suffix with its product weights. Direct summation gives E_j E_k=E_min(j,k), E_k1=1 and self-adjointness in the diagonal weighted Gram matrix. D_k=E_k−E_(k−1) are mutually orthogonal projections of ranks2^(k−1), independently of p. This is a statement about dimensions, not independence of nonlinear observables. Define L_N=sum16^k D_k. At t>=0,

P_t=(1−e^(−16t))E_0+sum_(k=1)^(N−1)(e^(−16^kt)−e^(−16^(k+1)t))E_k+e^(−16^Nt)E_N.

The coefficients are nonnegative and sum1, proving unital positivity, preservation of the product state and complete positivity after matrix amplification. Finite positivity is also checked at t=log2/16 with exact rational coefficients and with p=1/2 and p=4/9. In L2 of the infinite product, the closed operator has domain sum16^(2k)||D_kf||²<infinity; its form domain uses16^k instead. Cylinder functions form an operator core by spectral truncation. At t>0 the infinite conditional-expectation series converges in operator norm, since the omitted weight is e^(−16^(N+1)t), and the sum of all coefficients remains1. At t=0 it is interpreted through strong continuity, not an operator-norm limit of E_N to identity.

A genuinely noncommutative version uses the tracial tower M_(2^k) embedded by tensoring identities. E_k is normalized partial trace on the remaining tensor factors. On matrix units E_ab, it vanishes unless the tail indices agree, and otherwise replaces that tail by I/2^(N−k). Its Choi matrix has nonnegative eigenvalue2^k/2^(N−k), of multiplicity4^(N−k), and zero elsewhere. The finite code verifies the actual depth2 matrices, nesting and Choi spectra. Thus the same heat mixture is completely positive, unital and trace preserving. However the Hilbert-Schmidt detail dimensions are3·4^(k−1), not2^(k−1). In the hyperfinite tracial completion, conditional expectations converge in L2 and the same closed diagonal construction applies. Its Hilbert-space zeta function is3·16^(−s)/(1−4·16^(−s)), with abscissa1/2. This Hilbert-space trace is distinct from the normalized algebra trace, which assigns1 to the unit. No M81/Psi intertwiner has been supplied. A unital *-homomorphism M81 into a finite M_(2^N) would require81 to divide2^N, which is impossible. A trace-preserving81-cell partition of a fair finite binary stage is also impossible. For p4/9 and N>=2, atom numerators over9^N are4^k5^(N−k); exactly one is odd, whereas each cell of mass1/81 would require the odd numerator9^(N−2). Thus81 disjoint equal cells cannot occur there either. These are finite exact algebra/trace obstructions, not exclusions of arbitrary CP maps or infinite diffuse representations.

For the PB comparison only, the measure is the uniform p=1/2 residue measure; the weighted history p4/9 is not relabelled as that canonical source measure. Pearson–Bellissard v2, Theorem8, derives Haar eigenvectors from the tree choice-averaged Dirichlet form. Repeating the binary-tree calculation with diameter4^(−depth), and choosing s=s0=1/2, gives positive eigenvalues

lambda_n^PB=2(1+16+...+16^(n−2)+2·16^(n−1))=(31/120)16^n−2/15.

Consequently our spectral L equals(120/31)A_PB+(16/31)(I−E0). This is a receiver-local reconstruction of their tree mechanism on the quarter metric; their triadic theorem is not silently relabelled. The extra reset is positive, so the comparison is compatible with Markov generation. It also explains why the two exact spectra cannot simply be equated.

## Exact Mellin inversion, log phase, and a Fox-H separator

Write H(t)=sum_(k>=1)2^(k−1)e^(−16^kt). Tonelli, or absolute convergence for complex s, gives its Mellin transform Gamma(s)16^(−s)/(1−2·16^(−s)) exactly on Re(s)>1/4. The constant eigenvector has been removed. Its geometric-factor poles are s_m=1/4+2pi i m/log16, with residue1/(2log16); Gamma has no zeros there.

A direct bilateral completion supplies a certified inversion without an unproved contour shift. Let x=log_16(1/t), a=1/4 and

P(x)=(1/2)sum_(j in Z)2^(j−x)exp(−16^(j−x)).

This sum and its derivatives converge uniformly on a period, by a geometric tail at minus infinity and superexponential tail at plus infinity. It is1-periodic. Splitting the bilateral sum at k=0 yields

H(t)=t^(−a)P(x)−A(t),
A(t)=(1/2)sum_(j>=0)2^(−j)exp(−t16^(−j))
    =sum_(n>=0)(−t)^n16^n/[n!(2·16^n−1)].

In particular A(0)=1. The total heat trace is therefore t^(−a)P(x)+16t/31−128t²/511+..., with Taylor remainder at order M bounded by t^(M+1)/(M+1)! for t>=0. This bound follows by applying the real exponential Taylor remainder to each t16^(−j) and summing its positive weights, whose sum is1.

Integrating a period and substituting y=j−x then u=16^y gives the Fourier coefficient c_m=Gamma(a+2pi i m/log16)/(2log16). Rotating the Euler Gamma integral through sign(m)theta,0<theta<pi/2, is justified by the decaying large arc and a>0 at the small arc. It gives |Gamma(a+ib)|<=Gamma(a)(cos theta)^(−a)e^(−theta|b|). Thus the Fourier tail after |m|<=M is at most

Gamma(a)/(log16)(cos theta)^(−a) q^(M+1)/(1−q), q=exp(−2pi theta/log16).

Absolute convergence identifies the Fourier series with P. The code uses theta=pi/3 and M16 with outward Arb/MPFI enclosures and checks direct positive heat sums at four distinct phases. P(0) lies near0.6682900208661, whereas P(1/2) lies near0.6390224329321, with disjoint certified intervals. The former sampling on t=16^(−j) therefore did not test all heat phases.

There is also an exact source-audit guard. For geometric eigenvalues16^n and multiplicities2^(n−1), the full counting function at lambda>=16 is2^floor(log_16 lambda). Its ratio to lambda^(1/4) has no limit: lambda=16^n gives1, and lambda=8·16^n gives8^(−1/4). For the affine geometric PB eigenvalues the same two subsequence argument applies. The real-valued inversion in PB v2 pp22–23 cannot be transferred as an ordinary pointwise constant Weyl asymptotic without retaining the floor; the eigenformula and order bounds remain useful. This is a bounded correction to that literal asymptotic inference.

A finite ordinary Fox-H Mellin representation with finitely many Gamma factors, real nonzero scale slopes and arbitrary fixed complex shifts can only have poles on finitely many horizontal lines. The displayed Mellin transform has poles at infinitely many imaginary heights. Equality on a common open strip would imply equality of meromorphic continuations, so this specified finite Fox-H class is excluded for H. Complex scale slopes or infinite/q-deformed products are outside the exclusion. This has no bearing on whether some other original Thorin density admits a Fox-H expression.

## Applying the actual logarithmic Psi clock changes trace class

The inherited original clock satisfies Psi(lambda)=.5log(3lambda/4)+EulerGamma+r(lambda), with0<=r(lambda)<=4/(3lambda). On the Cantor spectrum, therefore,

exp(−t Psi(16^k))=C_t16^(−tk/2)exp(−t r(16^k)).

The last factor is bounded above and below by strictly positive constants for fixed t. Multiplying by2^(k−1) proves that exp(−t Psi(L)) is Hilbert-space trace class exactly for t>1/2, and fails also at equality because its summands tend a positive constant. On the full matrix tower the threshold is t>1. The same comparison gives the leading geometric singularity as t decreases to the threshold; the correction series is bounded there because of its extra16^(−k). Consequently the Mellin integral of this subordinated heat trace over all t>0 is divergent for every exponent: a Gamma identity for the original L cannot be reused after this clock change. The Markov semigroup itself still exists for every t>=0; trace class is a separate issue.

## Weighted history and a precise bit-law producer

For p=4/9, q=5/9 the actual event bit0=1,bit2=0 has mass pq=20/81. Conditioning fixes those two bits and leaves every other coordinate independent with the same Bernoulli law. Weighted mean/detail on one split are qf0+pf1 and the mean-zero vector(p,−q), of squared norm pq. The unweighted Haar average would not preserve this state.

No deterministic observable of a fixed finite prefix can be a fair bit: every prefix event has probability an integer divided by9^r, also after conditioning on the specified event and removing its fixed coordinates. Such a rational cannot equal1/2. This is an exact finite-sigma-algebra obstruction, not an impossibility result for variable-length algorithms.

On disjoint unused coordinate streams, accept pairs01 and10, output respectively0 and1, and discard00/11. Each output symbol has probability pq on each trial. Success has probability40/81; after J trials failure is(41/81)^J, and the expected input bits per output bit are81/20. Summing the geometric waiting distribution proves fairness, and disjoint product streams prove independence of outputs and of the initialized event. The almost-sure variable-length map supplies an honest Bernoulli-tail law port. Bounded execution records exhaustion rather than returning biased fallback bits.

The new shape3/521 (and independently5/997) is fed into the inherited small-shape Gamma constructor using disjoint labelled streams. The finite execution reconstructs every supplied128-bit word from accepted Bernoulli pairs and produces outward sample enclosures. Equality of the displayed word values in two distinct coordinate streams does not identify those random variables. The law theorem uses the product coordinates, while the deterministic word execution is one witness. Their two scaled Gamma variables, at scales2 and5, form a new finite Thorin law outside the old half-Gamma source family. For c>0 its damped Stein coefficient is k(c)=sum a_i s_i/(1+c s_i). Both independent-leg expectations vanish; reusing one leg yields the strictly positive second moment L(2c)[(k(2c)−k(c))²+sum a_i s_i²/(1+2cs_i)²]. All damped integrals are finite. Ranking comparisons are delegated to the root trajectory lane, not asserted by this source checker.

This law port requires measurable access to the iid itinerary. It is not intrinsic randomness of the deterministic physical recorder, and it does not show that the geometric mu(theta)-tilted state has the same tail product law.

## Original angular crossing is resolved at q=4.955

Consume the frozen Theory388 interval for the actual Rayleigh quotient E of f=sin u1. Its zero mean follows from simultaneous angular conjugation, which preserves the metric density. In u coordinates the positive operator is A=−9[Hinv11 f''+beta1 f'], where H=I+Re(aa*) and a_j=e^(iu_j)/(64+sum e^(iu_k)). Uniformly |a_j|<=1/61, ||a||<=sqrt3/61, and ||partial_j a||<= (1+sqrt3/61)/61. Set D=2(sqrt3/61)(1+sqrt3/61)/61. Then ||partial_jH||<=D and |tr(Hinv partial_jH)|<=D. Since ||Hinv||<=1,

|beta1|<=3D+(sqrt3/2)D.

Also0<=1−Hinv11<=H11−1<=1/3721 by Loewner order. Cauchy–Schwarz on sin/cos bounds |(A−9)f|² by81[(1/3721)²+beta_bound²]. The density lies between1 and C^(3/2), C=3724/3721, while the flat mean of sin² is1/2. Thus the spectral variance is at most

V=162 C^(3/2)[(1/3721)²+beta_bound²] <0.002233749.

Using the inherited positive spectral gap g and |Psi''(lambda)|<=1/(2g²) on lambda>=g, Jensen's Taylor remainder is at most V/(4g²)<6.91655e−6. No operator/spectral measure is replaced. A finer directed evaluation of the same original Psi integral,1024 subdivisions and cutoff34, gives

kappa(4.955) in[0.881599634734746,0.881603642261175],
threshold=0.8815965255859924...

so the original sign is strictly positive. The finite three-amplitude global stationary problem beyond cubic order is still pending; this result resolves the previously undecided clock/metric sign, not that independent optimization.

## No finite Fourier enlargement repairs the actual heat module

The symbolic checker differentiates the actual three-variable H before restricting z2=z3=1. For cos u1 it obtains a reduced rational Laurent expression whose denominator is

2z1(8711z1^4+1150644z1^3+38010466z1²+1150644z1+8711)².

The numerator and denominator are coprime. Since the nonmonomial denominator has a nonzero complex root, this function cannot be a finite Laurent polynomial. The restriction of every finite three-variable Fourier polynomial would be a Laurent polynomial. Hence no finite Fourier space containing the literal cos u1 can be invariant under the actual metric generator. This strictly strengthens the old one-coordinate noninvariance witness. It does not exclude an infinite cyclic domain, a spectral operator system, or other nonconstant invariant objects. A finite Fourier source contour/weak-star argument cannot simply be repaired by adding finitely many nearby modes.

Fejer convolution also fails to preserve the nonconstant geometric volume: its nonzero Fourier multipliers have modulus below1, so its invariant smooth density is constant. A volume-weighted normalization of a kernel changes its stationary density unless checked; two-sided CP/Lipschitz return and source-state preservation therefore remain independent obligations.

## A new stopped CIR interface and a genuine Robin-domain map

For A=3/2,b=0, z=2sqrt x transforms x dxx+(3/2)dx to dzz+(2/z)dz. On a<z<b, its killed kernel relative dw is(w/z)k_D(t,z,w), since this is the positive-z Doob transform of one-dimensional killed Brownian motion. The lower-exit harmonic probability is h(z)=a(b−z)/[z(b−a)]. Conditioning by h cancels the w/z factor, giving (b−w)/(b−z)k_D, exactly the old A=1/2 lower-conditioned kernel on the same endpoints. Its interior mass plus lower absorbing atom is1. Unconditioned Bessel3 does not hit0; h(z)/a tends(b−z)/(bz), so the a->0 conditioning is singular and cannot be called conditioning on a positive-probability zero hit. Excursion entrance and inverse-radius clocks keep their separate guards.

On the actual interval[0,1], Robin parameter alpha=pi/2 has positive ground state h(x)=cos[(pi/2)(x−1/2)], eigenvalue pi²/4. Direct differentiation verifies both outward Robin boundary conditions. Multiplication by h maps smooth Neumann functions to the Robin domain, and

h^(−1)(−dxx−pi²/4)h=−dxx−2(h'/h)dx.

The transformed heat operator is conservative with invariant density proportional to h², after shifting by the ground eigenvalue. This is a real nonidentity domain map. It changes the state and clock shift; it is not a unital intertwiner of unshifted Robin heat with the original geometric volume, nor a geometric map for the contact spectral family.

## Original-law atomic Thorin approximation and moving Hessian

For clock u>0, the actual exponent is u/2 int_0^infinity e^(−x)log(1+3c/(4x²))dx. Partition[ell,R] in dyadic octaves with positive exact weights e^(−x_i)−e^(−x_(i+1)), using midpoint scales3/(4m_i²). This produces an actual finite product of Gamma Laplace transforms, not an endpoint-fitted list. Monotonicity brackets the interior exponent by its two endpoint sums. The omitted tails satisfy

I_0<=ell[log(1+3c/(4ell²))+2],
I_R<=e^(−R)log(1+3c/(4R²)).

The code executes u=5, ell=2^(−20), R16 and a4096-budget octave grid, at c=1/2,1,2. These bounds converge as ell->0,R->infinity and mesh->0. The total atomic shape is(5/2)(e^(−ell)−e^(−R)), so both the original and these finite approximations admit at least the common Mellin strip−2<Re z<1/2. Mellin-error certification has not been inferred from the compact Laplace brackets. Each finite approximation has exponentially decaying far tail, while the original right Mellin endpoint remains1/2; whole-law/finite-Fox-H identification is explicitly rejected.

For fixed Q=Exp1 and two moving supports s,t with weight w, r_c=(1/(1+c)−[ws/(1+cs)+(1−w)t/(1+ct)])/(1+c). The checker differentiates sum_(c=1/2,1,2)r_c² in all three variables. At(w,s,t)=(2/5,1,3), the full Hessian has determinant−187950243870714313147/1244912399539200000000000. Thus the actual off-model objective is not locally convex there. The residual Hessian term cannot be replaced by2J*J. Permutation sends(w,s,t) to(1−w,t,s); fusion s=t kills the weight direction. These charts apply to the explicitly bounded finite approximation, without identifying arbitrary Thorin measures or the statistical Fisher metric.

## Complete conditional entropy on the actual nonprimitive fiber

Retain the original constant-angular M9 cyclic pinching expectation E1, whose fixed algebra has dimension27, and the actual classical two-state fiber with weights pi=(2/5,3/5). Let E2 reset the fiber to pi. These commuting state-preserving conditional expectations generate the source A=lambda(I−E1)+r(I−E2), with lambda=Psi(3q). In density language E2*=Tr_fiber(.) tensor pi. For each reset, the exact derivative of relative entropy gives

I_j(rho)=rate_j[D(rho||E_j*rho)+D(E_j*rho||rho)].

The conditional Pythagorean identity and data processing under E1 yield

D(rho||E1*E2*rho)
=D(rho||E1*rho)+D(E1*rho||E1*E2*rho)
<=D(rho||E1*rho)+D(rho||E2*rho).

Hence I_1+I_2>=min(lambda,r)D(rho||E1*E2*rho), at every finite matrix amplification and for faithful states. This is an actual complete conditional lower constant, with the true nonprimitive fixed algebra retained. It does not establish optimality; the old finite target triangle still excludes2lambda as a universal lower constant on source product states.

The code constructs two different faithful noncommuting M9 states, with their pi-weighted mean equal to the original sigma, and tests this inequality using rational matrix logarithm series with an explicit operator-norm tail. At q4.955 and r1 its production/entropy ratio lies in[3.84500237848,3.84500344546]. Ordinary traces and the explicit classical weights are used consistently. The source finite-defect/BKM paper supplies the comparison question; this conditional argument is reconstructed on the actual reset maps, rather than importing a primitive hypothesis.

## Small-jump complement and marked global-domain debt

For a,b>=c, (a−b)(log a−log b)<=(a−b)²/c. Applying the nonnegative spectral-overlap decomposition to each noncommuting jump pair proves I_smalljump(rho)<=c^(−1)E_smalljump(rho,rho), using precisely the original joint deck-conjugated Psi form. At each fixed bounded smooth core state the right side tends0 by dominated convergence in its finite full Dirichlet energy. The estimate is complete at finite ancillary size. It does not give a bound uniform in the critical-log truncation index: a pair(N,c) has quadratic upper bound of orderN² while its entropy production is orderN log N. Thus combining the inherited high-amplitude bound with this core result still leaves the uniform passage to the original LlogL cusp unresolved. The source Dirichlet-form lemma assumes a local regular-core square-root identity; we retain the actual nonlocal jump identity instead.

For the correlated Fermat source, exp(6pi i theta) makes the metric periodic in1/3, so the marked t cube covers one metric period. Gluing its opposite faces produces a metric-period quotient and may lose the original deck/period markings. In Y=−log t, one pair of opposite faces is Y0 and Y=infinity. A reflecting bounded t box does supply a conservative symmetric form with the pulled geometric density, but changes the original periodic receiver. Moreover a deterministic recorder has zero carré, whereas the metric diffusion has rank3; no smooth deterministic conjugacy identifies their generators. These are exact current reasons that the iid history law, prescribed force, full marked periods and the geometric state cannot be merged by matching one event or determinant.

## Heisenberg finite-cover transfer

For integer n>1, the descended map delta_n(t,u,v)=(nt,n²u,nv) has degree n^4. It is locally a homothety of factor n between g_(nr)(s/n²) and g_r(s), by the inherited metric identity. Its pullback U is an isometry for normalized volume states: target volume is r times the common horizontal flow factor and source volume is n times that quantity, while local Jacobian is n³ and there are n⁴ sheets. The adjoint is the genuine fibre average

Tf(x)=n^(−4)sum_(y in delta_n^(−1)(x))f(y).

This definition does not require a regular covering. Indeed the image subgroup has central coordinate divisible by n², but conjugation of a horizontal n-step by a unit transverse step shifts the center by n, so it is not normal. Replacing T by an average over a presumed global deck group would be wrong.

TU=Id and UT is the normalized-volume conditional expectation onto the pullback algebra. For smooth functions, the local metric identity gives A_source U=n² U A_target and E_source(Uf,Ug)=n²E_target(f,g). Adjointness gives the corresponding transfer square on the smooth core and its self-adjoint closure. In evolving time, source time is target time/n². The same positive fibre maps amplify completely, and conditional entropy satisfies its usual Pythagorean decomposition relative to a pullback reference state.

On actual toral characters exp(2pi i(kt+lv)), T kills a mode unless n divides both k and l; surviving modes map to(k/n,l/n). The code checks degree and these marked frequencies for n2 and n3. Central Hermite coefficients are not identified with this toral rule; the geometric fibre definition remains valid for them. This supplies a real heat/entropy receiver on the marked Heisenberg carrier, but still no original RDIC or physical Psi domain map.

The integral lane independently supplies the oriented bar-to-geometric cycle with integral1 for dx∧dy∧dz, where(t,u,v)=(x,z,y). Its positive invariant form is dt∧dv∧(du−t dv); dt∧du∧dv has the opposite sign. The transfer above uses positive volume densities and preserves this degree sign. Root must review the integral packet separately before adjoining its cycle receipt.
