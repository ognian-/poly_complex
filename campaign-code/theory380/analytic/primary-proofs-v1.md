# Theory380 analytic constructions: advisory proofs and exact scope

Prospective questions and actual current-atlas/corpus retrieval preceded constructor selection. The baseline Theory379 root qualifications, especially the full metric, actual E81, source-domain and unsuccessful-sampling guards, remain in force. No native Source composition or standing benchmark completion is asserted.

## 1. Fixed-bit rational Gamma sampling with a total algorithmic failure bound

The Theory379 envelope for shape a=m+f, m integer and 0<f<1, is an input: h_f(x)=x^(f-1) on (0,1), exp(-x) on [1,infinity), with integral 1/f+e^-1. Select its first branch with q=1/(1+f/e), propose U^(1/f) there and 1-log U otherwise, and accept against exp(-x) and x^(f-1), respectively. Each accepted exact proposal has Gamma(f,1) law and acceptance >1/4. Add m independent exponentials and divide by rate b.

The NEW implementation fixes B bits for each uniform, h=2^-B, and declares delta=2^-r. It aborts if the proposal/exponential uniform cell has lower endpoint below delta, or a branch/acceptance comparison cannot be separated by the enclosing intervals. Every elementary endpoint value is enclosed to width at most epsilon=h by directed arithmetic with precision refinement. This refinement consumes no extra random bits. The mathematical arithmetic routine terminates at each positive rational endpoint by convergence of directed elementary evaluation; tool timeouts and hardware/library failures are external execution failures, not probability claims. Tiny positive values may be enclosed by [0,epsilon], preventing giant exact denominators.

On [delta,1], -log U has Lipschitz constant 1/delta. For first-branch x=U^(1/f), the constant is 1/f; for the second branch it is 1/delta. Both acceptance functions as functions of U have Lipschitz constant at most L_f=max(1/f,1/delta). These bounds follow from f<1, x>=1 on the second branch, and |d exp(-x)/dx|<=1, |d x^(f-1)/dx|<=1 there.

A uniform cell straddling a threshold enclosed in an interval of width w occurs with probability at most w+2h. The cutoff event has probability exactly delta because delta is a dyadic grid point. Thus, per attempted fractional proposal, the union bound

    delta + (2h+epsilon) + (2h+L_f h+4epsilon)

covers cutoff, branch ambiguity and acceptance ambiguity. The extra padding covers both certified endpoint enclosures. Allocate K independent potential proposal triples for every fractional factor in advance, whether consumed or not. For a declared list (a_i,b_i), with m_i=floor(a_i), F={i:f_i>0}, the full mathematical failure probability is at most

    p_fail = min(1, sum_i m_i delta
      + sum_(i in F) K[delta+4h+L_fi h+5epsilon]
      + |F|(3/4)^K).

This now covers random-bit exhaustion/ambiguity as well as rejection exhaustion; it is not just a successful-run certificate. On success, every enclosed value equals the corresponding infinite-fair-bit Gamma construction. The total enclosure width is at most

    W = sum_i [m_i(h/delta+2epsilon)
             + 1_(fi>0)(L_fi h+2epsilon)]/b_i.

The input is rejected before sampling unless W<=requested absolute error. The public CLI tests general rational shapes, all 512 actual changed-cusp middle atoms, zero shape and insufficient-bit hostiles. There is no physical upper-radius clipping. A deterministic zero fallback on failure gives, for a bounded p-Holder observable phi with constant H,

 |E phi(output)-E phi(exact finite Gamma sum)|
     <= H W^p + 2||phi||infinity p_fail.

Any midpoint inside the returned interval may be used. This is an unconditional bounded-observer coupling guarantee under independent fair bits; it does NOT claim that conditioning on success gives the exact Gamma law. Seeded Python PRNG execution is reproducibility, not a certified random source. Discrete outputs still have TV distance one from a continuous law.

For the actual 512-atom changed cusp, the independently reviewed Theory379 low-continuum/rounding p=1/4 certificate is an input. Add its cost to W^(1/4)+2||phi||infinity p_fail. The infinite-mean low continuum is still present only through that fractional-observer bound. No first-moment, entropy, Mellin, Fox-H or original-clock equality follows.

## 2. An implemented retained conditional Gamma bridge

Source2609.27752's independent Gamma/Beta mechanism is now implemented for a new conditional receiver. For positive integer shapes alpha_1,...,alpha_n, A=sum alpha_i, take A-1 independent uniforms and their ordered values U_(1),...,U_(A-1). Include endpoints 0 and 1. The joint density of the ordered uniforms is (A-1)! on the ordered chamber, so the A spacings are uniform Dirichlet(1,...,1). Integrating over the within-block simplexes of alpha_i spacings gives density proportional to product p_i^(alpha_i-1), hence Dirichlet(alpha). For independent common-rate Gamma masses X_i, the retained total/simplex density calculation gives exactly this conditional law given total g>0. The rate cancels only because it is common.

`integer_gamma_bridge_v1.py` rounds each input uniform to its B-bit cell midpoint, sorts, groups spacings and multiplies by supplied rational g. Sorting is 1-Lipschitz in the sup norm: if every labeled coordinate moves at most eta, each order statistic moves at most eta by counting coordinates below thresholds. Therefore each grouped spacing moves by at most 2eta=2^-B. Every returned mass has absolute error <=g2^-B, the l1 error is <=ng2^-B, and the total is EXACTLY g. There is no rejection or random refinement failure. Finite ties may give zero rounded masses; the coupled continuous ideal masses are positive almost surely. The complete sorted prefixes, labels and shapes are retained.

This creates a conditional kernel, not a deterministic inverse of forgotten masses. Exact original total and exact simplex fractions would invert coarsening; fresh conditional randomness does not identify those original fractions or the rejected history. Noninteger rational shapes and unequal-rate conditionals remain separate operands. A common total is not an initialized Fold recorder.

## 3. Original branch M3, all 81 amplified tangent modes, and a strict entropy ceiling

Use the ACTUAL original K=T3 x C3, crossed by C3^4, normalized full logarithmic metric state, A0=L_geo+q L_deck, q>0. This is the literal embedded carrier of campaign-code/theory361/root-crossed-carrier-proof.md, not a newly disconnected replacement: z_j=epsilon exp(2pi i theta_j), h=1+sum z_j^3, z4=omega^k eta h^(1/3), 3epsilon^3<1, eta^3=-1 and omega^3=1. The principal root is globally smooth because Re h>0; every angular period leaves that root unchanged, so there is no sheet exchange across theta_j=0/1. The three images are disjoint since h never vanishes. The fourth deck translation actually permutes these embedded components. In a neighborhood with Re h>0, the smooth function chi=z4/(eta h^(1/3)) restricts to omega^k on K. Therefore

    b_i=(1/3)sum_(l=0)^2 omega^(-i l) chi^l

is a globally smooth idempotent ON K, equal to its component indicator. It is not an angular fundamental-domain indicator and has no angular seam distribution. Its angular derivatives vanish identically, and the full metric density is independent of k. Thus L_geo b_i=0 on the original periodic smooth core. Let V=lambda_(0,0,0,1). Then e_ij=b_i V^(i-j) are genuine matrix units. Each coefficient is constant on an entire connected branch, so every e_ij is in every geometric generator domain and L_geo e_ij=0. Every Fourier coefficient of each e_ij is one of these smooth branch idempotents, so coefficientwise geometric heat fixes it. Bounded deck action preserves this finite-dimensional span; hence the units belong to Dom(A0^m) and Dom(Psi(A0)^m) for every finite m. This is a different explicitly marked M3 from an angular Borel-selector M3: the latter seam obstruction is unchanged. Theory369 already supplied branch scalar jump tests and accessible original character corners; those are inputs, not new claims. The new result here is the complete amplified tangent decomposition, its exact semigroup restriction on noncommuting states, and the strict nonlinear entropy ceiling below2Psi(3q).

The other three deck translations commute with this algebra. On it L_deck=2Id-Ad V-Ad V* =3(Id-E3), where E3=(Id+Ad V+Ad V*)/3. In V's Fourier basis E3 is diagonal pinching. Therefore the ORIGINAL full Gamma generator restricted here is

    L = lambda (Id-E3), lambda=Psi(3q),
    Q_t = E3+exp(-lambda t)(Id-E3).

Amplifying with an actual M3 ancilla yields 81 matrix-unit tangent directions. Exactly 27 (i=j in the first factor, arbitrary ancillary indices) are fixed, and 54 have eigenvalue lambda. For every faithful fixed block-diagonal reference sigma, all centered offdiagonal blocks have the same BKM dissipation quotient lambda; changing reference ratios cannot reduce that tangent quotient. Offdiagonal corner weights can be arbitrarily positive, but full nonlinear entropy constants require a separate test.

For any faithful rho on this branch algebra and any finite ancilla, sigma=E3 rho,

    I_L(rho)=lambda [D(rho||sigma)+D(sigma||rho)] >=lambda D(rho||sigma).

The equality follows by expanding both entropies and using tau((rho-sigma)log sigma)=0. Thus the complete relative constant of THIS branch restriction is at least lambda. This lower bound does not apply to all geometric angular modes of the full original algebra.

For a nonlinear upper test, use rho=diag(3/2,3/4,3/4) in the BRANCH-position basis, with identity ancilla; its E3 expectation is 1. Then

    D=(1/2) log(9/8), D(reverse)=(1/3)log(32/27),
    I/D=lambda R, R=1+(2/3)log(32/27)/log(9/8)<2.

The strict inequality is equivalent to (32/27)^2<(9/8)^3, checked as integer arithmetic. It supplies an upper bound for the full original relative constant as well, because these are actual admissible original densities. It does not prove an optimum, arbitrary-corner minimum or finite-ancilla attainment. Changed faithful noncommuting-reference matrices are checked independently with rational matrix-log enclosures. Their exact full-generator action is lambda(rho-sigma), no longer merely a comparison-channel substitution.

## 4. Actual anisotropic contact degeneration changes the crossover exponent

The complete contact spectrum and clock asymptotic from Theories369/375 are inputs. Keep all signed central multiplicities and the same compact contact manifold, but now vary the retained lattice marking ell=h^beta with FIXED beta>1/2. This regime was excluded by the old fixed-ell or compact-ell uniformity guard. Its toral eigenvalues are

    4pi^2[h^(-1-2beta)p^2+h^(2beta-1)q^2].

Set a_h=h^(-1/2-beta), b_h=h^(beta-1/2). For u near 3 from above, the q=0 row is a one-dimensional Riemann sum, uniformly in u:

    B_u(h,h^beta)/h^(1/2+beta) -> A1,
    A1=integral_R exp[-3Psi(4pi^2 x^2)]dx in (0,infinity).

To justify deleting the other rows, use the uniform bound q_u(lambda)<=C(1+lambda)^(-u/2), 3<=u<=4. The monotone p sum is bounded by its integral plus its endpoint, giving after division by a_h^-1 a bound C b_h^(1-u) sum_(q>=1)q^(1-u), plus a_h C b_h^-u sum q^-u. This tends to zero uniformly. The q=0 dominated Riemann sum uses the integrable tail (1+x^2)^(-3/2). It also yields convergence of the retained toral label p/h^(1/2+beta) to density q_3(4pi^2 x^2)/A1 and probability of q!=0 tending to zero. Labels are not erased from the construction.

The central spectrum is independent of ell. Its already proved uniform comparison gives

 C_u(h) ~ c_u pi^(1-u) zeta(u-2)/(u-2) h^(2-u/2),
 c_u=exp(-u gamma)(4/3)^(u/2).

Consequently if (u-3)h^beta ->kappa in (0,infinity), then

    C_u/(B_u+C_u) -> c3/[c3+kappa pi^2 A1].

The NEW crossover exponent is beta, not 1/2. At every fixed h and ell the trace still diverges at u=3. The geometric volume remains 2sqrt(h), while the toral trace/volume grows as (A1/2)h^beta along this nearcritical regime. No uniform trace majorant or normal probability state on fixed spectral labels is manufactured.

The same exact local curvature tensors and full heat coefficients a0 through a4 remain independent of ell. Thus two marked degenerations with identical local curvature and heat coefficients have different global spectral crossover scaling. The central closed geodesic remains length 2/sqrt(h), and the x-loop has length sqrt(h)ell=h^(1/2+beta). The source28380 collapse diagnostic stays compatible but cannot recover this marking-dependent normalized trace law. A varying ell path is a family of actual metrics, NOT the Ricci flow ODE with fixed ell. No claim that it solves a different Ricci flow is made.

## 5. Actual weighted finite CP maps: state preservation versus seam/heat failure

On the original K and full metric probability mu, partition each angular circle into 3N equal intervals and retain the three disconnected branch labels. The resulting algebra of cell-constant functions is deck invariant. Let E_N be conditional averaging in the ACTUAL measure mu on each cell, extended coefficientwise to the crossed product. It is a normal UCP trace-preserving conditional expectation: in the regular finite matrix representation it integrates positive matrix fields on each deck-related cell with the same translated measure. Inclusion I_N of this finite crossed algebra is a unital star map, E_N I_N=Id, and I_N E_N is the conditional expectation. Both preserve the original global E81 expectation (global coefficient averages), because E_N is trace preserving and fixes every lambda_g.

For any function/operator coefficient field with common angular Lipschitz constant L, the original metric diameter of a cell is at most

    D_N=(2pi)sqrt(3 Hmax)/(3N),
    Hmax=1+3r^2/(1-3r)^2, r=epsilon^3<1/3.

Integrating f(x)-f(y) proves ||f-E_N f||infinity<=D_N L, with the same argument for matrix-valued fields and all amplifications. This supplies actual finite CP/order/state comparison on a declared common Lipschitz class. It is not a bound for a seminorm that ignores other angular directions or free coefficient variation.

There is an exact Fourier test on the ORIGINAL variable-density carrier: z(theta)=exp(6pi i theta_1), with N>=3. Weighted averages over adjacent cells lie in the interior of their distinct angular sectors of width 2pi/N, since the measure density is strictly positive. Hence E_N z is nonconstant and has genuine face jumps; it is not in H1. At t>0, geometric P_t E_N z is smooth, whereas E_N P_t z remains cell constant. If these were equal, that common function would be smooth and cell constant, thus constant on each branch. Injectivity of P_t on L2 would force E_N z branch constant, a contradiction. Therefore P_t E_N !=E_N P_t on this actual Fourier input. The finite inclusion fails geometric-domain and reverse-Lipschitz requirements. Source2610.01132's full C1 approximate-order theorem is not imported.

This gives a new controlled CP approximation on the correct state and an explicit remaining heat defect, rather than applying a flat Fourier multiplier to the wrong metric. Changing N from 9 to 12 decreases the explicit forward bound, but never removes a finite-N jump. Smooth heat-composed variants remain candidates; full two-sided common Lipschitz and geometric generator bounds are still required.

## 6. Forgetting the radial Gamma variable creates a quantified memory defect

For the actual Gamma orthant with common rate b and total shape A, Theory379 proved L=L_r+s^-1 D, D the Dirichlet generator. Let J lift simplex functions and E average the independent stationary total s~Gamma(A,b). For A>2, E(s^-1)=b/(A-1)=m1 and E(s^-2)=b^2/[(A-1)(A-2)]=m2. Since L_r(s^-1)=(2-A)s^-2+b s^-1, its stationary average vanishes. On bounded simplex polynomials the following second derivative is interpreted weakly between such polynomials. Indeed Jf belongs to Dom(L) because E(s^-2)<infinity, so the spectral theorem gives the second derivative of <Jg,exp(tL)Jf> at zero as <LJg,LJf>. Dirichlet symmetry then gives the displayed D^2 pairing. No claim that Jf belongs to the strong Dom(L^2) is needed:

    E L J=m1 D, E L^2 J=m2 D^2,
    E L^2 J-(E L J)^2=Var(s^-1) D^2.

The variance b^2/[(A-1)^2(A-2)] is strictly positive. Thus the compressed stationary family E exp(tL)J fails the second-order semigroup identity; averaging the random angular clock is not a repair. For A=3,b=1 and f=p1-alpha1/3, Df=-3f and the defect is 9f/4. For 1<A<=2 the second inverse moment diverges, so this differentiability statement is not available; for A<=1 even the averaged first generator requires a separate domain treatment. This is an explicit retained-object memory obstruction, beyond the earlier pointwise 1/s discrepancy.

The conditional integer bridge retains the total and sampled fractions and therefore exposes the lost variable; it does not make the projected process Markov. The compact moment law from Theory379 supplies a Dirichlet(1,1,1) stationary law, but not this radial extension or the original E81/Floer operator. Metric, domain and clock remain separate data.

## 7. Bounded damped independent-leg Stein kernel on actual finite Gamma data

For the finite declared Gamma sum X, put F(c)=E exp(-cX)=product_i (b_i/(b_i+c))^a_i and k(c)=sum_i a_i/(b_i+c). Differentiation gives E[X exp(-cX)]=F(c)k(c). Therefore h_c(x)=(x-k(c))exp(-cx) has mean zero for c>0. This is the source24681 independent-jump Stein identity after evaluating its exponential jump leg: E exp[-c(X+E/b_i)] =F(c)b_i/(b_i+c). All integrals are absolutely finite on the finite law.

For c,d>0, the weighted Gram entry is

 G_cd=F(c+d){k(c+d)^2+sum_i a_i/(b_i+c+d)^2
                  -[k(c)+k(d)]k(c+d)+k(c)k(d)}.

It equals E h_c(X)h_d(X), so every finite Gram matrix is PSD, by E(sum v_c h_c)^2>=0. For integer shapes and rational rates/c,d all entries are rational; the exact new checker evaluates a 3-observer matrix on two changed finite Gamma receivers and principal minors. This is a genuine bounded, independently integrated two-leg source adapter, not the shared-leg contraction. A small mean under our finite-bit approximation has an explicit bounded-observer error from Section1; the original infinite-mean law requires its own damped integral justification and no unrestricted polynomial/RKHS claim is made. Equal-rate atom fusion preserves F and every G_cd but destroys parameter-chart identifiability, which is exactly the source's quotient/ordered-chart guard.

## 8. Exact sectorial and jump-energy tests on the new original branch restriction

For the actual branch L=lambda(Id-E3), all finite amplifications obey ||tL exp(-tL)||cb <=2/e. For z outside a sector of half-angle theta around the positive ray, z(z-L)^-1=E3+[z/(z-lambda)](Id-E3), so the cb norm is <=1+2/sin(theta), uniformly in the branch rate and ancillary size. This is an actual uniform corner test of source22898, not the full original angular weak-star analyticity assertion. The weighted finite cell spaces of Section5 are not generator-invariant, and their seam jumps prevent promoting this branch estimate by a Fourier dimension count.

On every faithful branch density the exact jump entropy balance is finite-dimensional and integrates dD/dt=-lambda[D(rho_t||sigma)+D(sigma||rho_t)] over each finite interval. For the new nonlinear (3/2,3/4,3/4) input its production differs strictly from the diffusion formula 4E(sqrt rho,sqrt rho), because each unequal positive pair has (x-y)(log x-log y)>4(sqrt x-sqrt y)^2. This newly admissible branch/full-generator test retains the source18201 failure of the regular diffusion equality; approximation cannot upgrade it to that formula. The actual nonlocal equality is valid on this faithful branch receiver. General unbounded original densities, endpoint entropy and integrated jump-energy uniform integrability remain separate obligations.

## 9. Integral EML12xy realizes a local nonlinear third-jet recipe

On a genuine local trivializing chart of the original smooth elliptic ruled surface S, change holomorphic coordinates by (z1,z2)->(z1,z2+12z1^2). This is a triangular polynomial automorphism of the chart image with inverse (w1,w2)->(w1,w2-12w1^2), after restricting to their common open image. It is not asserted to be a global automorphism of S. Ordinary path derivatives (v,a,b) transform by

 v2 ->v2+24z1v1,
 a2 ->a2+24v1^2+24z1a1,
 b2 ->b2+72v1a1+24z1b1,

while all first-coordinate jets stay unchanged. Subtracting these shifts is the exact inverse. Derive them by differentiating the actual coordinate map three times; there is no divided-power convention. The lower-jet transformation is triangular and closes without b, but the full b transition retains the mixed 72v1a1 term. The source33710 highest-symbol quotient forgets that term and cannot replace the full law.

Every displayed product is an integer sum of the inherited EML primitive P(x,y)=12xy: the coordinate shift is P(z1,z1), the first shift is 2P(z1,v1), the second is 2P(v1,v1)+2P(z1,a1), and the third is 6P(v1,a1)+2P(z1,b1). The coordinate map and inverse are literal compositions of the real EML language after representing each complex register by its ordered real/imaginary pair: 12(x+iy)(u+iv) has components P(x,u)-P(y,v) and P(x,v)+P(y,u). Thus no unsupported complex extension of a real primitive is assumed. This uses four real coordinate registers for the complex surface; it does not identify the three-real-dimensional angular torus with a complex surface. Extending this to a typed register-level jet interface still requires the native object/EML assignment of those derivative registers; this recipe does not silently supply that interface. No division by12, arbitrary bilinear multiplication, global invariant section, positive-characteristic descent or original physical recorder is inferred.
