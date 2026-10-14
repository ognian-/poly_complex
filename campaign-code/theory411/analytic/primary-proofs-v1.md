# Theory411 analytic derivations

This advisory lane consumes the closed Theory410 maps, qualifications and
original GEM TV result. New proofs below are written arguments, exact algebra
or interval certificates, separately identified in the outputs. No automatic
promotion, new Lean proof, native composition or broad-parent closure occurs.
The actual elliptic target basis and 80 certified Betti labels are proved in
`elliptic-period-basis-proof-v1.md`; they are part of this mathematical packet.

## Arbitrary-shape effective normalization of the original clock

Write L_u(z)=E exp(−zX_u)=exp(−u Ψ(z)) for the original k=1,r=2 clock,
Ψ(z)=1/2 E log(1+(3/4)z/Y²), Y exponential. The normalized incomplete gamma
functions P(a,x), Q(a,x)=1−P(a,x) use their ordinary positive-real definitions
in DLMF8.2, equations1–5. For a>0 and Re(s)>−1, Fubini on the gamma integral
gives

    Qhat_a(s)=∫₀∞ e^(−sx)Q(a,x)dx = [1−(1+s)^−a]/s.

The apparent singularity at s=0 is removable. The principal power is used
where Re(1+s)>0. Fix c=1/8 and set s=−c+it. The function
h(x)=e^(cx)Q(a,x) on x>=0, extended by zero on x<0, is integrable and bounded.
Its derivative away from zero is integrable for every a>0. Symmetric Fejér
Fourier inversion converges at every x>0 and is uniformly bounded. Also
P(X_u=0)=lim_(z→∞)L_u(z)=0: the lower bound Ψ(z)>=1/2 log((3/4)z)+γ
tends to infinity. Thus dominated convergence against e^(−cx)law(X_u)
justifies the expected Fejér inversion even when a density formula for X_u
is outside the old sufficient strip.

For t>0 the original logarithm gives

    |L_u(c−it)| <= K_u t^(−m),
    m=u/2, K_u=(4/3)^m exp(−uγ).

Indeed |1+(3/4)(c−it)/Y²|>=(3/4)t/Y² and E logY=−γ. Also
|Qhat_a(−c+it)| <= (1+t^(−a))/t. Consequently the product is integrable
at infinity for EVERY u>0,a>0. The Fejér limit is the ordinary absolutely
convergent integral, yielding

    Z_a(u)=E P(a,X_u)
      =1−(1/π)Re∫₀∞ Qhat_a(−c+it)L_u(c−it)dt.

The omitted tail beyond T is at most

    K_u/π [T^(−m)/m + T^(−m−a)/(m+a)].

This is the new all-shape effective representation. It is distinct from the
already completed original/all-a GEM total-variation theorem. Since X_u>0
and P(a,x) is strictly between zero and one for x>0, 0<Z_a(u)<1. Arbitrarily
precise certified integration can resolve this positivity, but the delivered
bounded program may refuse for its work limit or unresolved positivity.

The program checks exact schema, original receiver, canonical rational
parameters, 2<=u<=12, 0<a<=8, error between1e−7 and1e−2, and cutoff<=4096.
Arb integrates each analytic segment with both Re(−s)>0 and Re(1+s)>0.
It evaluates the original Ci/Si formula in its right half-plane. The changed
requests (u,a)=(10,1/2),(6,3/2) give positive certified normalizers. An
independent exact a=1 formula 1−L_u(1) overlaps the contour certificate.
Eight hostile schema/domain inputs reject. Unknown keys, bool rationals,
noncanonical fractions and wrong receivers are not silently coerced.

For a=1/2,x=1, the actual weight is erf(1), with derivative e^−1/sqrtπ.
Consuming the earlier certified u10,x1 density and derivative, the new
normalizer gives selected density w f/Z and spatial score w'/w+f'/f.
This is a new noninteger selection, not a new proof of the consumed density.

## Adaptive observer charts on the complete positive alpha,b orbit

The existing original center has alpha*=5/2,b*=3/4,k=1,r=2 and nodes
c=(1/4,1/2,1,2). Its radius1/400000 inverse theorem in Euler-sheared
coordinates is a completed input. At any new center alpha₀,b₀>0 use
c'_j=b* c_j/b₀. Translate logalpha by log(alpha₀/alpha*) and
logb+γr by log(b₀/b*). In the full four-dimensional translated cube,

    log L_theta(c'_j)=(alpha₀/alpha*) log L_translated(theta)(c_j).

This identity holds pointwise inside the original gamma expectation for all
k,r, so no finite-moment or differentiation interchange is needed. Therefore
every positive alpha₀,b₀ has the same radius chart, with inverse log-feature
Lipschitz bound4648 alpha*/alpha₀. The script checks changed centers and
node scaling exactly. This is a family of adaptive local charts over a
noncompact two-parameter orbit. It does not make the original four fixed
observers globally injective, nor remove K-and-epsilon dependence. A bounded
L-feature constant also divides by the positive chart minimum, which is not
uniform as alpha tends to infinity.

## State-preserving smoothing of the actual sharp finite algebra

Let pi:M81→B(Hgeo) be the completed retained-tail representation. Choose a
normal state rho extending the specified faithful head state sigma, and let
H>=0 be the actual geometric Friedrichs operator. Put S_e=(I+eH)^−1 and
sigma_e=pi_*(S_e rho S_e). Let m>0 be a lower bound on sigma, delta_e an
upper bound on ||sigma_e−sigma||, eta²=m/(m+delta_e), and
kappa=1−eta² Tr(sigma_e). Then

    sigma_e <= sigma+delta_e I <= (1+delta_e/m)sigma,
    tau_e=(sigma−eta² sigma_e)/kappa

is a state when kappa>0. Define

    Phi_e(A)=eta² S_e pi(A) S_e + tau_e(A)(I−eta² S_e²).

Both terms are completely positive, and Phi_e(1)=1. Taking the rho
expectation gives eta² Tr(sigma_e A)+kappa Tr(tau_e A)=Tr(sigma A), exactly.
If kappa=0 the positive difference sigma−eta²sigma_e is zero; choose any
preparation state. Its correction has zero rho expectation and still gives
unitality. It must not be omitted unless I−eta²S_e²=0.

Spectral calculus gives ||H^(1/2)S_e||<=1/(2sqrt(e)), while the multiplier
I−eta²S_e² preserves D(H^(1/2)). Thus the new map preserves the actual form
domain. Strong convergence S_e→I implies S_e rho S_e→rho in trace norm,
so delta_e can tend to zero, eta→1, and Phi_e(A)→pi(A) strongly. No regularity
of rho beyond normality is needed for this existence/convergence assertion;
effective rates require additional information.

The exact code uses the original81 capacitance matrix and actual quadratic
40/41 PF density, with rational resolvent parameters1/20 and1/200. A rational
row-sum norm bound and rational lower bound on sigma certify tau>=0. Unitality,
normalization and the state identity are exact over Q(sqrt1609). This finite
test is an instance of the operator argument, not a replacement for it.
The preparation using tr81 instead has a nonzero state defect. The corrected
map still has a nonzero exact modular defect on E_(0,42): failure at the
imaginary-time action A↦sigma A sigma^−1 rules out covariance for all real
modular times by finite-dimensional analytic continuation. Thus state
preservation has advanced; modular/action/physical-clock comparison remains.

## One genuinely coupled scale and coherent entropy

Let G0 be the actual81 nonnested head and pi its faithful invariant law.
On head×one binary bit define

    G=G0 tensor I₂ + diag(r_i) tensor(I−flip),
    r_i=2 for i<40, and1 otherwise.

This is reversible for mu_i,b=pi_i/2. It is genuinely nonproduct because
[G0,diag(r)] is nonzero, as checked on a transition from0 to42. Its full
matrix-unit GKSL extension retains the same diagonal generator.

Write q_ij=−G_ij off the diagonal and dmax=max G_ii. The earlier81 head
has q_head² entrywise positive. For two endpoints with different bits, two
head jumps plus one bit flip give a positive three-jump path. With equal
bits, three head jumps suffice because q_head²>0 and q_head has no zero
column. Thus q³>0 on all162 labels. The three-jump Dyson/Kraus terms give

    T_t >=_CP c_t E_mu,
    c_t=t³ exp(−dmax t) min_ij[(q³)_ij/mu_j]/6 >0.

This is CP order and survives any finite ancilla. With ancilla marginal rho_A,
the support inequalities are c_t mu tensor rho_A <=rho_t<=C mu tensor rho_A,
C=162/minmu. Operator monotonicity of log and the Lindblad trace norm bound
2dmax give finite head entropy production <=2dmax log(C/c_t). The remaining
Gamma tail commutes with this enlarged finite head and retains its
Ent_initial/t positive-time bound by data processing. Finite-cylinder
approximation yields the integrated statement. The code's floating
eigenvalue margins are consistency checks; the exact graph/Kraus proof is
the authority. Arbitrary all-scale couplings, initial critical production,
unrestricted infinite-factor differentiability and LF570 constants remain.

## A changed AF receiver and a source-hypothesis obstruction

For the actual boundary X=partial F2, B=C(X) tensor M_(2^infinity) is a
unital separable AF algebra: use finite cylinder partitions and finite matrix
levels. The original boundary action extends exactly by beta=alpha tensor id
and j(f)=f tensor1. Its K0 group uses pointwise nonnegative locally constant
Z[1/2]-valued functions. B is not simple; this changes the strict order of
the old simple AF and leaves the fixed rho1/5 obstruction intact.

Any invariant state on B would restrict to an invariant boundary probability.
An a-invariant probability is supported on {a^infinity,a^−infinity}. Indeed
north-south dynamics sends every compact set away from the repeller into any
neighborhood of the attractor; invariant mass outside those two points is
zero. The analogous b pair is disjoint, so there is no F2-invariant
probability. Exact cylinder counts in the script also expose the failure of
the retained uniform harmonic state under each generator.

Suzuki2610.01460 constructs a simple AF algebra by C(Xtilde) crossed with a
free minimal locally finite H action commuting with F2. It cannot use the
original boundary as Xtilde. A boundary homeomorphism commuting with every
g fixes g's attracting endpoint: apply north-south convergence to a point
whose image is not the repeller. Attracting endpoints of nontrivial free
group elements are dense in the boundary, so that homeomorphism is the
identity. The centralizer is trivial and supplies no free/minimal nontrivial
H. An enlarged Cantor space and explicit equivariant factor are therefore
real missing inputs to this source mechanism. Generic existence on another
space does not repair the original state, hierarchy or native action.

## Intrinsic Nygaard products and ordinary differential caution

For the actual restricted PD basis e(q,n), multiply by carrying
l=floor((q+r)/10):

    e(q,n)e(r,m)=(n+m+l)!/(n!m!) e(q+r−10l,n+m+l).

In intrinsic b_i(q,n)=3^max(i−n,0)e(q,n) coordinates, multiply the factorial
coefficient by3^[max(i−n,0)+max(j−m,0)−max(i+j−n−m−l,0)]. This coefficient
is integral. The rational monomial realization proves it and the script
checks Legendre valuations, finite precisions and divided Frobenius squares
in180 changed cases. These are intrinsic quotients; the old ambient-zero
81e1/divided-phi54e3 control remains.

The completed BMS2 qrsp comparison is consumed. A different source passage,
the canonical Cech representative after theorem_structure_Acrys, requires a
regular original base. A=P/(x10) has a nonzero nilpotent x and fails that
hypothesis. One must supply an actual regular base, its perfect cover and
the corresponding Cech maps to use that construction on original cochains.

There is also a precise ordinary differential check. Semiperfectness gives
every a=b³, so Omega¹_(A/F3)=0. In W_n(A), surjective Frobenius writes every
Witt vector as a finite sum3^j[b_j]: start with the Verschiebung expansion
and lift each coefficient through Frobenius^j. Each b_j has a3^n-th root c,
so d[b_j]=d([c]^(3^n))=0 over Z/3^n. Hence ordinary Kahler
Omega¹_(W_n(A)/(Z/3^n))=0. This argument concerns ordinary differentials,
not derived tensor reduction. Ordinary W(A) still has3-torsion, whose
derived reduction has the saved nonzero H1. The particular retained nine
forms were already killed in Theory406 and receive no new credit here.
Original Galois/K_n/solid and AS3-marked comparisons remain separate.

## Further actual receiver probes

The actual54-state near-PPT-boundary point at dephasing821/1000 admits the
population variation rho0↦(1+delta/q)rho0,
rho1↦(1−delta/(1−q))rho1 with q fixed at2/5 in the reference generator.
It preserves trace and positivity, and corner rescaling preserves the
nonpositive partial-transpose direction. Differentiating both entropy and
full reset/pinching production yields a certified nonzero quotient gradient.
The chosen rational step strictly decreases the quotient. This rules out
stationarity at that point in one additional direction; it is no unrestricted
NPT optimum theorem.

The fresh integral lane supplies a general weighted-divergence-free quadratic
velocity test. Its pressure-curl y³ coefficient2c(t)² forces real c=0, hence
y-independent horizontal velocity; the actual equal-start/different-end
initialized marks exclude that entire class at one common time. This is a
new finite-ansatz obstruction, not general PDE impossibility. Its arbitrary
partition recorder now has one fixed finite program with the partition on
tape, but its finite counts/history bounds and rational operations do not
lower variable-precision analytic log/power limits, density quadrature or
same-path physical clocks. Both completed inputs are consumed in the watched
receipt with zero duplicate producer credit.
