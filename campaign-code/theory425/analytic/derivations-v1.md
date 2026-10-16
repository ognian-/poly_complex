# Theory425 analytic receiver-local derivations

This is an advisory mathematical packet. The exact installed role contains all25 tests and their complete Theory424 payloads. Queries were frozen before constructors against the immutable424 backend. Completed operands are inputs. Only root can admit an atlas statement; automatic promotions are zero. No result here is a Lean theorem or a native grammar constructor.

## Stationary Gaussian interval obstruction

Use the original density r>0 and force(0,r−1), and the stationary stream

    ψ(r,y)=exp(r²/2)y³+B(r)y+C(r).

The velocity is (ψ_y/r,−ψ_r/r). Form the original forced viscous residual R=r(u·∇)u−(∂_r(r∂_r u)+r∂_yy u)−(0,r−1), and curl ∂_r R_y−∂_y R_r. Let q_j be its y^j coefficient. The previous four-jet is an input. The source function used to construct the curl is selected by AST from the pinned424 script; no old module writes execute.

The coefficient of B''' in q3 is exactly −3exp(r²/2)/r, nonzero for r>0. Hence q3 solves for B'''=F(r,B,B',B'',E), where E=exp(r²/2). The full six coefficients and this nonzero division are retained in physical-denominators-v1.json. F is the exact linear inhomogeneous equation printed in physical-compatibility-initial-v1.json. Substitute it and its derivative into q1. With b_i=B^(i), the remaining coefficient P is the following numerator divided by9r²:

    3b0²r⁴+3b0²r²−9b0b1r³−9b0b1r−3b0b2r²
    −18b0Er²−4b0r⁶−28b0r⁴−12b0r²+9b1b2r
    +54b1Er+27b1r³+3b1r+10b2r⁴+21b2r²
    +60Er⁴+126Er²+54E+r⁸+23r⁶+62r⁴+12r².

Apply the total derivative

    D=∂r+b1∂b0+b2∂b1+F∂b2+rE∂E.

Here P includes that denominator9r². For an interval solution, P,DP,D²P,D³P all vanish. Evaluate at r=1 and clear only nonzero rational denominators to obtain four explicit polynomials p0,...,p3 in Q[b0,b1,b2,E]. The four equations have a degree14 eliminant H(E). It is retained in full, without numerical rounding, in physical-polynomial-certificate-output-v1.json. More strongly, physical-membership-output-v1.json.gz retains explicit polynomial multipliers v0,...,v3 and the exact checked identity

    v0 p0+v1 p1+v2 p2+v3 p3=H(E).

Thus this is checkable by polynomial multiplication without trusting a Groebner-basis conclusion. A256-bit outward ball gives H(exp(1/2))=199756.16296725168395... with radius below10^-70, strictly positive. There is no transcendence specialization assumption and no unknown denominator. The independent SymPy Q(E) calculation is corroborative; the polynomial identity plus interval value is the selected certificate.

Why is evaluation at1 legitimate for any open positive interval? The equation for B is a linear third-order ODE with real analytic coefficients throughout(0,∞). Every solution on a nonempty interval extends uniquely across any compact subinterval of(0,∞), and is real analytic. Hence the substituted q1 is real analytic throughout(0,∞). If it vanishes on an interval, it vanishes at1 with all derivatives. The displayed identity rules this out. A classical solution of sufficient differentiability bootstraps through this ODE. No choice of C can repair the B obstruction, so q2/q0 need not be solved for this branch.

The old specific four-jet also fails the first new compatibility derivative: at E=exp(1/2) it equals4(9720E²−14196E+631)/2883. The existence of a compatible four-jet therefore did not imply an interval solution. This excludes precisely the stationary A=0,D=exp(r²/2) branch. Variable leading coefficients, other c, time-dependent/general leading first integrals, unrestricted physical flows and all original12 initialized endpoints and the physical iid clock remain open. The constant-leading log² obstruction belongs to420 and earns no credit.

## Finite-ancilla entropy is absolutely continuous

Fix the actual81-dimensional PF head, UHF tail, and one finite ancillary algebra. Work on the support of the ancillary reference. Let σ be the actual faithful reference, T_t the inherited normal predual-C0 quantum Markov semigroup, and E_n the conditional expectation retaining the head, ancilla and first n qubits. Let ρ be normal with D(ρ||σ)<∞. Set ρ_n=E_nρ and H_n(t)=D(T_tρ_n||σ).

The same E_n commutes with every actual generator component: head jumps act on the retained head, nested Gamma–Haar expectations commute, and partial trace is invariant under each tail X_k conjugation. For a coupling L_(D⊗X_k), partial trace sends its conjugation term to D(E_nρ)D and its anticommutator to{D²,E_nρ}/2 whenever k>n. Therefore the finite restriction includes the omitted-tail head dissipator

    (sum_(k>n)2^-k)L_D=2^-n L_D.

It must not be discarded. On a head matrix unit crossing D eigenvalues2 and1, that term is−2^(-n−1)E_ab. On diagonal classical controls it vanishes. These exact local identities and the inherited closed semigroup construction give T_tE_n=E_nT_t on normal states. This is compatible restriction, not a newly chosen truncation.

At each finite level the state is a real-analytic positive matrix path. Locally its eigenvalues can be chosen real analytic. A nonzero eigenvalue vanishing at t0 has finite order m and its entropy derivative is O(|t−t0|^(m−1)(1+|log|t−t0||)), which is integrable; an identically zero eigenvalue contributes zero. The reference cross-entropy term is linear and analytic on its support. A finite cover of[0,T] proves that H_n is AC, including a nonfaithful endpoint. This proof requires no unsupported claim that a nonfaithful ancillary marginal becomes faithful. Set P_n=−H_n'≥0 almost everywhere. On the common full-measure set of differentiability of all finite levels, the finite matrix production expression is valid on the conserved support.

For m≥n, E_nρ_m=ρ_n. The conditional entropy chain rule, with the actual reference and actual conditional expectation, gives

    H_m(t)−H_n(t)=D(T_tρ_m||T_tρ_n).

Data processing under T_s shows that this difference decreases with t. Consequently P_m(t)−P_n(t)≥0 on the common full-measure set for all finite pairs m≥n. Choose their versions to be zero on its null complement. This monotonicity is the missing step beyond uniform entropy continuity. By424, H_n(t) increases to H(t)=D(T_tρ||σ), including t=0. Monotone convergence now yields

    integral_0^T lim_n P_n(t)dt
      =lim_n[H_n(0)−H_n(T)]
      =H(0)−H(T)<∞.

Write P∞=lim_n P_n. The same argument on every subinterval gives H(t)=H(0)−integral_0^t P∞. Hence H is locally absolutely continuous including0, and P∞ is its almost-everywhere nonnegative production. This is an integrated de Bruijn identity with canonical monotone-limit production. No uniform upper bound on P_n(0) is needed: the existing420 finite-entropy example has infinite initial production and is consistent with the theorem.

The executable controls use the actual six head classes formed by the40/41 partition and residues mod3. They are exactly lumpable for the nonnested81-head generator. The implementation checks exact intertwinings termwise for successive binary levels, then uses certified uniformization with the actual Gamma-Haar rates and actual DX flips. Levels1–4 and times0,1/1024,1/64,1/4 are checked for both a stationary head and a changed nonstationary head density. Every production increment is strictly positive. These finite controls supplement the all-normal-state argument; they do not substitute for it.

The formal unbounded expression Tr[(Lρ)logρ] still needs its own domain and identification with P∞. Infinite ancillary references, sharp complete MLSI, geometric metric and physical clock remain separate. The theorem cannot be transported to noncommuting arbitrary expectations, infinite initial entropy or a changed semigroup by name alone.

## Actual octic variation and Haar commutator

Use the same smooth octic C_s:z⁸=x⁸+1+s x⁴, s=2sqrt(1+ρ⁸), ρ>0. In the actual chart x⁴=ρ⁴H−s/2,z=ρZ,H²=Z⁸+1, fix η⁴=−1 and x=η(a−bH)^(1/4), where a=sqrt(1+ρ⁸), b=ρ⁴. Since a>b, the positive fourth root exists on the entire retained two-sheet radial cycle. Branch endpoints H=0 glue both sheets, and the x branch returns too.

The new forms are

    ω_(ρ,k)=ρ^(3−k) η x² dx/z^(7−k),  k=0,1,2.

Their homogeneous adjunction numerator is x²z^k y^(3−k), of degree5, so they are actual global holomorphic forms on each smooth octic. Their chart pullback is(a−bH)^(-1/4) Z^k dZ/H. This differs from the completed424 x³-scaled forms, whose pullback was parameter independent.

Put h=sqrt(1-u⁸) on a radial leg. The closed two-sheet radial integrand uses

    Mρ(h)=[(a−bh)^(-1/4)+(a+bh)^(-1/4)]/2.

Its period is2(η1^(k+1)−η0^(k+1)) Iρ,k, with Iρ,k=integral_0^1 u^k Mρ(sqrt(1-u⁸))/sqrt(1-u⁸)du. Here η0=exp(πi/8), η1=exp(3πi/8); this η_j is the radial branch endpoint and is distinct from the fixed x-root η.

Euler's hypergeometric integral, or an absolutely convergent binomial expansion with κ=b/a<1, gives

    Iρ,k=a^(-1/4) B(α,1/2)/8
           * 2F1(1/8,5/8;α+1/2;ρ⁸/(1+ρ⁸)), α=(k+1)/8.

Indeed the even binomial coefficients are(1/4)_(2m)/(2m)!, and their Beta integrals contribute(1/2)_m/(α+1/2)_m; duplication cancels the extra(1/2)_m. The expansion atρ=0 is

    Iρ,k=I0,k [1−k ρ⁸/(8(k+5))+O(ρ¹⁶)].

Thus k1 and k2 are genuinely varying periods. For k0 the hypergeometric cancellation is exact and the period is constant. This is a useful hostile control: a varying integrand and nonzero detail commutator need not vary a total period.

After u=1−(1−v)², the endpoint-regularized integrand is fρ,k(v)=2u(v)^k Mρ(h(v))/sqrt(sum_(j=0)^7u(v)^j). On these selected actual integrands, transport fromρ0 toρ is multiplication by m=Mρ/Mρ0. It is a geometric multiplier arising from the chosen forms and chart, not a full flat Gauss–Manin map on cohomology. On eight cells, let E3 be conditional averaging. The implementation certifies

    ||[E3,M_m]f||²
      =sum_cells |cell|[gbar²−2gbar fbar mbar+fbar² overline(m²)], g=mf.

Every quantity comes from the same four cell moments for both operator orderings. Changedρ=1/2 and1 give strictly positive commutators;ρ=ρ0 gives zero. Independent certified quadrature agrees with the hypergeometric period formula. All endpoint denominators have the explicit lower bound a−b>0. The integral-cost comparison is held fixed; neither a total-integral speedup nor a geometric Gamma-Haar generator follows. Original24 integral/Pham/saturation and global Prym, K3 and Work2 marking remain original obligations.

## All-positive real Gamma selection and source boundary

The actual unselected law has L(s)=exp[−α E log(1+bs/Y²)], Y~Gamma(1,1),b=3/4. The source Gamma–Dirichlet representation supplies X=G_α M with independent G_α and M>0. For every real a>0, let N_a(s)=E[e^(-sX)P(a,X)]. For any integer m>a,

    N_a(s)=1/[Γ(a)Γ(m−a)] integral_0^1 u^(a−1)
             integral_0^∞ t^(m−a−1)(−1)^m L^(m)(s+u+t)dt du.

Positive Tonelli proves this, since the t integral produces X^a and the u integral produces the Gamma CDF. It remains valid at s=0; N_a(0) is strictly between0 and1. The normalized transform is N_a(s)/N_a(0). The finite integer differential operator is a special case, not a formula that can be assigned fractional indices.

Let L(s)=K s^(−α) A(1/s), where K=b^(−α)exp(−2αγ) and

    A(z)=exp(sum_(n>=1) α(−1)^n(2n)! z^n/(n b^n)).

This is used as a finite asymptotic jet, not as a convergent series. The identity E[(M+z)^(-α)]=K A(z), with z>0, and differentiation followed by monotone convergence give every finite negative M moment. The Thorin logarithm has the needed one-sided derivatives because all Y moments are finite. The Gamma mixture density has a finite Taylor expansion after removing x^(α−1), with controlled remainder from these negative moments. Multiplying by

    P(a,x)=x^a/Γ(a+1) sum_(j>=0)(−x)^j a/[j!(a+j)]

therefore gives the normalized large-s coefficient, for every a>0,

    H_l=sum_(n=0)^l A_n (−1)^(l−n)(α+a)_l/(α)_n/(l−n)! *a/(a+l−n).

The new implementation uses exact rationals for these coefficients. Integer cases agree exactly with424 and receive no novelty credit. Nine new cases have α in{1,3/2,5/2} and a in{1/2,3/2,5/2}. Their leading power forces α'=α+a in any unselected positive four-parameter Gamma–Thorin representation. The selected survival correction is exponentially suppressed at large X, so its small-s contribution is analytic; the old nonzero sqrt(s) cusp remains and forces r'=2k'. The inherited strict Gamma ratio monotonicity fixes at most one k'. Certified nonzero third-ratio gaps then exclude that entire positive four-parameter unselected family for each new selected law. Arbitrary α,a and arbitrary Fox-H representations are not excluded.

The prospective source search also exposed an orthogonal guard failure in2610.06136. Its positive integral M_a(s)=1/[Γ(a)Γ(s)] integral_0^∞ x^(s−1)e^(−x)γ(a,x)dx is usable on its initial domain. Its claim that M_a is entire for every a>0 is false. The small-x expansion has leading x^a/a, so meromorphic continuation has residue1/[Γ(a+1)Γ(−a)] at s=−a. This is nonzero for noninteger a; at a=1/2,3/2,5/2 it is respectively−1/π,+1/π,−1/π. For positive integer m, the finite formula1−2^(−s)sum_(j<m)(s)_j/(2^j j!) is entire. The source's positive integral mechanism is retained with this exact branch/domain correction. No broader source invalidity is asserted.

## Singular Witt root formulas and PD choices

Keep A=F3[t,e]/e¹⁰→B=F3[t,d]/d²⁷, e→d³. For v=1,2, the inherited root identity1+e⁹h^(3^v)=(1+e^(9/3^v)h)^(3^v) gives θ_n(h^(3^v))=3^v dlog[1+e^(9/3^v)h]_n. The Witt projection formula and Fdlog=dlog refine this, for n>v, to

    θ_n(h^(3^v))=V^v(dlog[1+e^(9/3^v)h]_(n−v)).

The code prints the ordinary root logarithmic forms at the first unresolved length v+1, for changed h=t,t+1,t²+t. For v1,h=t this is V((e³−e⁶t+e⁹t²)dt). For v2 the root logarithm has both dt and de terms. Nonzero ordinary forms do not establish nonzero V images in this singular ring; in particular θ2(t³) remains an exact pending question. No smooth Cartier/V injectivity theorem is imported into A.

The actual classical PD target has many compatible structures. On J=(d⁹)⊂B, for every c(t)∈F3[t], set

    γ1(x)=x, γ2(x)=x²/2,
    γ3(a d⁹)=a³ c(t)d¹⁸, γn(x)=0 for n≥4.

The γ3 formula is well-defined since two representatives differ by(d¹⁸), whose cube kills d¹⁸. Addition follows from Frobenius additivity and J³=0; all higher mixed products lie in J³. Scaling is explicit. Both γ2 and γ3 land in J², where every γm for m≥2 vanishes, so all iterated divided-power axioms hold. The executable checks515 axioms per changed c=0,1,t+t², but the ideal argument covers all indices and all c. On A/(e⁹), the corresponding γ3(ae³)=a³c(t)e⁶ is compatible with e→d³.

The original A ideal(e³) still has the old PD obstruction e⁹≠0. These newly constructed target structures all kill the old logarithmic family, yet differ inγ3. Thus the underlying singular ring map plus classical PD existence does not choose a Nygaard/prismatic comparison. These are explicit PD structures, not a claim that a particular quotient is the universal PD envelope. Full positive Witt kernel/cokernel, derived/solid/tensor/limit and original smooth AS3 comparisons remain.

## Amenable AF action versus invariant original state

The pinned AF source uses amenability implying equality of full and reduced crossed products. Suppose an F2 action on any unital C*-algebra A preserves a stateφ. Its covariant GNS representation has U_gΩ=Ω. Therefore the full crossed-product element S=(u_a+u_a^-1+u_b+u_b^-1)/4 has norm at least1. In the reduced crossed product the group copy is isometric to C*_r(F2).

The weighted Schur test on the4-regular tree, with w(g)=(4/7)^|g|, gives row sum4/7 at the root and97/112 elsewhere for the averaging operator. Hence its reduced norm is at most97/112<1. Equality of full and reduced crossed products is impossible. This proves that the original joint request for a source-amenable F2 self-action and invariant normalized PF state is obstructed. The result does not prohibit amenable AF actions without that state, or state-preserving actions without amenability. Actual source free-H minimal/simple carriers and other PF/cable/clock action comparisons remain separate.

For the separate Z-suspended building marginal, any probabilityμ on Z satisfies||Sμ−μ||1≥2sup_kμ{k}: telescope variation from both infinities, usingμ(k)→0. Thus μ([-R,R])≤(2R+1)||Sμ−μ||1/2. Every near-invariant sequence escapes each finite window and cannot be tight or converge to a normal probability. Uniform and triangular finite laws are changed controls. A weak-star invariant mean is not a normal state on this countable marginal; the F2 Cantor boundary is not silently identified with the Z suspension.

## Actual conditional NPT descent and normalization

Reconstruction of the exact414→424 state has trace7200061/7200000. This historical raw functional is preserved as evidence. Normalize all blocks by that exact mass before differentiating. Conditional relative entropy and production are homogeneous: D(cρ||E(cρ))=cD(ρ||Eρ), and Tr[G(cρ)(log(cρ)−log(E(cρ)))]=cEP(ρ). The published424 conditional quotient therefore survives normalization; no old numerical quotient is overwritten.

At the normalized actual state, use the source BKM derivative Dlog_A and differentiate both reset-coupled corners. The entropy gradient is log A_r−log(p_r diag(A0+A1)); the production gradient is G*log(ρ/σ_fixed)+Dlog_ρ[Gρ]. Their quotient gradient is projected to the trace-zero hyperplane. All matrices and derivatives remain in the actual three2×2 plus21-singleton decomposition per corner. Every offblock or imaginary Hermitian tangent pairs to zero, so this computes the full1457-dimensional real tangent gradient, not only population directions.

A rational approximation to its negative gives an exact trace-zero direction. The step10^-7 retains exact positivity and a negative partial-transpose determinant. Certified source-normalized evaluation lowers EP/D_E from2.628950550519... to2.628809744847.... The derivative is approximately−1408.231469201... and a smaller symmetric difference agrees. The source convention remains EP≥2αD_E, so the quotient must be halved for an MLSI upper bound. This is strict descent, not stationarity or a global NPT/PPT-boundary optimum; spatial directions, M54 extension and original geometric/physical comparisons remain.

## Retained iid histories and stopping

The changed noninteger Gamma selection a=3/2, α=1 now has a single retained dyadic-cylinder history with decisions REFINE,REFINE,REJECT at attempts1,2,3. Every old stream prefix is literally preserved. The source schedule keeps n_j,h_j andδ_j deterministic before observing data. No new iid source is introduced.

There is also a written extension to all attempts: refine the finite cylinder and quantile widths below2^-j, preserving old bits. Every inner refinement terminates almost surely because finitely many input uniforms are interior and the finite transforms are continuous there. The unchanged unconditional tail bounds have summableδ_j, so Borel–Cantelli makes their violations eventually absent. Since h_j→0 and Z_n→Z, and the independent continuous Gamma threshold Q equals Z with probability zero, a strict decision is eventually reached almost surely. ACCEPT is exact; any false REJECT belongs to the union of scheduled bad-tail events, of probability at mostδ. Independence between attempts is unnecessary.

The actual callable service still has attempt≤32, bits≤256 and term≤10000 caps. The unbounded a.s. theorem is not an implemented unbounded runtime, an expected-cost theorem, or a physical clock. Quantitative gap/anti-concentration for expected recorder cost, original12 initialized endpoints, EML/Fold lowering and all original continuous observers remain.

## Live donor and preserved interfaces

The current integral lane supplies the actual dynamic cable/Stinespring calculation in cable-stinespring-v1.json: original dd* finite environment amplification, true domain bubbles, and strictly positive interior-memory plus length-mixing residual. This is consumed as a current producer, with no own execution credit. It sharpens why preserved PF/D² alone cannot return the original cable dynamics. Root's current geometric results remain donor comparisons until their exact markings match the original receiver. No C49 or local tail example closes original24/134, K3, Work2, cycle-class/Chow, cochain or global period comparisons.

Every inherited literal, source, discovery, discussion and current-qualification consumer is carried by exact full-payload reference. The per-test judgments distinguish these shared mathematical families from independent experiments. All broader parents remain open, and every remaining exact interface is preserved in the handoff.
