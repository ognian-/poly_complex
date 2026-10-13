# Theory401 analytic receiver-local proofs

Baseline `b390ddedb4248a5260cd06f0736235ec9a4ff24b`. The sealed blind packet
precedes this conditioned investigation. Theory400 selected v2, its mathematical
qualification v2 and the literal 21-test assignment are operands. These results
are advisory until root adjudication. The 950 binding investigations and 265
inherited discovery consumers share the mathematical constructions below;
they are not 1,215 independent experiments. Native ports and automatic
promotions are zero. Local progress does not close any broader parent.

## 1. A whole-family obstruction, followed by an exact original-law replacement

Put alpha=5/2 and c0=EulerGamma+(log(3/4))/2. The existing original law has

    L(c)=exp(-5c0)c^(-alpha) exp[-5 Re(exp(iz) E1(iz))], z=sqrt(3c/4).

This original transform and its positive Thorin measure are fixed operands.
The integral identity

    Re(exp(iz) E1(iz)) = integral_0^infinity exp(-u) u/(u^2+z^2) du

is especially useful: finite geometric expansion of the denominator, with its
retained remainder, gives an all-orders Poincare expansion whose coefficient
of c^(-n) is (-1)^(n-1)(2n-1)!(4/3)^n. Write

    exp(sum_(n>=1) a_n t^n)=sum_(n>=0) b_n t^n,
    a_n=5(2n-1)!(4/3)^n, b_0=1,
    n b_n=sum_(k=1)^n k a_k b_(n-k).

Every term is positive, hence b_n>=a_n. The actual normalized Laplace
coefficients are (-1)^n b_n; there is no cancellation hidden in the bound.
Suppose that the original density were a finite mixture of scaled
BetaPrime(5/2,1/2) densities with finite, strictly positive scales. Its factor
after dividing by x^(3/2) would be a finite sum of constants times
(1+z_j x)^(-3), analytic in a nonzero disk around zero. Its Taylor coefficients
would therefore have geometric growth, and Watson's Laplace expansion would
force their absolute values to equal b_n/(alpha)_n, up to one fixed constant.
But these quantities are at least

    5(2n-1)!(4/3)^n/(5/2)_n,

whose consecutive ratio is (4/3)(2n)(2n+1)/(n+5/2), tending to infinity.
This is impossible. The same argument excludes signed finite sums in this
fixed family. It does not exclude infinite mixtures, zero/infinite scales,
varying exponents or other Fox-H families. No convergent Taylor expansion or
analyticity of the original density was assumed: analyticity is a consequence
of the proposed finite representation that is being contradicted. The exact
32-coefficient computation is a diagnostic for this infinite written proof.

Search then led to an exact constructive replacement. James, Roynette and Yor,
[arXiv:0708.3932v2](https://arxiv.org/pdf/0708.3932), Proposition 1.6, supplies a
compound-Poisson representation of finite-mass generalized Gamma convolutions.
Our parameter orientation is explicit: their reciprocal scale G is
4 E^2/3, where E is an exponential variable of mean one; their total mass is
alpha=5/2. Thus our scale S=1/G=3/(4E^2), with density
sqrt(3)s^(-3/2)exp[-sqrt(3)/(2sqrt(s))]/4. Multiplying by alpha gives exactly
the original Thorin density. Its logarithmic integrability holds directly;
its first moment is infinite.

Take independent uniforms U_i,V_i,W_i on (0,1), independently for every i,
and define

    R_j=product_(i=1)^j U_i^(2/5),
    K_j=3(-log V_j)/(4(-log W_j)^2),
    X_N=sum_(j=1)^N R_j K_j.

The sum to infinity is the original X. Indeed, a rate-alpha Poisson process
has arrival times T_j with exp(-T_j)=R_j. Jumps K_j=S_j E'_j have Laplace
transform E[1/(1+c S_j)]. The Poisson Laplace functional gives

    -log E exp(-c sum exp(-T_j) K_j)
      =alpha E integral_0^infinity [1-1/(1+c exp(-t)S)]dt
      =alpha E log(1+cS),

which is the original exponent, with the same physical time-five parameter.
This is equality of laws; no original mechanical clock is thereby constructed.

For every 0<p<1/2,

    E K^p=(3/4)^p Gamma(p+1) Gamma(1-2p),
    q=E U^(p/alpha)=alpha/(alpha+p),
    E X^p <= sum_(j>=1) q^j E K^p
            =alpha Gamma(p)(3/4)^p Gamma(1-2p)=C_p.

The inequality uses subadditivity for p<1, not the nonexistent mean. It also
proves almost-sure convergence: the expected sum of pth powers is finite.
After N terms the remaining future is R_N X', independent of R_N, with X'
again distributed as X. Consequently

    E (X-X_N)^p <= C_p q^N,
    P(X-X_N>delta) <= C_p q^N delta^(-p),
    sup_(0<=c<=C) |L(c)-E exp(-cX_N)| <= C^p C_p q^N.

For p=1/4, q=10/11 and C_p is rigorously enclosed around14.95069342021284.
The source theorem is consumed on its actual reciprocal-scale parameters;
the new fractional-moment bound and finite evaluator are receiver-local work.
The bounded service evaluates this error budget for changed N, delta and C.
It neither samples X nor proves a native construction by returning a number.
This exact representation replaces a perpetually growing list of finite
residue fits. Their independently useful local objectives remain searchable.

## 2. Retained integer instructions, independent legs and safe-cell errors

The rational log evaluator is now an explicit integer-pair tape. For a
positive rational x, range reduction chooses y in[1,2), x=2^k y. With
z=(y-1)/(y+1),

    log y=2 sum_(j=0)^(m-1) z^(2j+1)/(2j+1)+error,
    0<=error<=2 z^(2m+1)/[(2m+1)(1-z^2)].

The same positive expansion bounds log2, with the sign of k retained.
Every rational addition and multiplication is replaced by operations on an
unreduced integer numerator and positive denominator. Independent evaluation
of all2,600 recorded integer nodes reconstructs the five source numerator and
five source denominator logs. The root x^(2/5) is bracketed on a fixed dyadic
grid using the exact integer comparison

    mid^5 denominator(x)^2 <= numerator(x)^2 2^(5b).

Two- and three-term original perpetuity sums propagate these root/log intervals
and retain strictly positive denominator lower bounds. The log tape is a
candidate integer arithmetic language, with range and loop control explicit;
it is not an implementation of the old native machine unless that machine's
actual instruction compiler is supplied. Native ports remain zero.

The same stopped ternary source blocks keep both carries. For a,b,c in[0,N),

    a+b=r1+N c1, r1+c=r2+N c2,
    a+b+c=r2+N(c1+c2).

All N^3 triples for N=3,9 were executed. An independent retained81-cell event
register of size20 gives each input triple joint event mass20/(81N^3).
This composes the supplied event algebraically. It does not identify the
original event's prescribed-force initialization or physical observation.
Shared primitive addresses cannot be relabelled as independent uniforms.

There is also a uniform finite-input error bound. On the box
[eta,1-eta]^(3N), put a=-log(1-eta), b=-log eta and

    Kmax=3b/(4a^2), C_V=3/(4eta a^2), C_W=3b/(2eta a^3).

The sum of the coordinate Lipschitz bounds of X_N is at most

    L=N(N+1)Kmax/(5eta)+N(C_V+C_W).

The U_i contribution follows from dR_j/dU_i=(2/5)R_j/U_i for j>=i.
For true uniforms in[2eta,1-2eta] and midpoint mesh1/M smaller than2eta,
the joining segments stay in the larger safe box. The union of excluded
endpoint events has probability at most12Neta. Therefore the rounded
perpetuity differs by at most L/(2M), outside that exceptional event.
Combining this with the fractional-moment tail and the separately computed
arithmetic width gives a whole-law coupling bound, without asserting TV or W1
convergence. Finite midpoint outputs are atomic, so TV distance to a diffuse
law remains one.

For the actual damped Stein factor h_c(x)=(x-A_c)exp(-cx), keep the already
proved original A_c and independent source integrations. We have
B_c=sup|h_c|<=A_c+1/(ec) and Lipschitz constant at most1+cA_c+1/e. A good-event
input error e and exceptional probability p give expectation error at most
Lip e+2B_c p. For two independent legs, telescope the product to get a bound
B_c(e1+e2), where e1,e2 are their factor expectation-error bounds. This is a
new executable error route through the actual whole-law producer. It does
not restore the source's failed undamped first-moment hypothesis.

## 3. The transported PB maximal domain, beyond a fixed multiplier theorem

Use the actual radical Doob kernel P, stationary initial distribution pi, and
P_j=P+epsilon a^j[[1,-1],[1,-1]] for transition j>=1. We require
0<epsilon<1/16 and0<a<1/256. The actual P entries exceed101/400, so all changed
transition probabilities remain above1/4 under this guard. Let mu be the
original path law and nu=r mu the changed path law. Likelihood products give
r between1/2 and2 and, for a shared prefix v of depth k,

    oscillation_v(r) <= [64epsilon/(1-a)] a^k.

The constant is deliberately loose at depth zero. The factor a^k begins at
the first possibly different transition; it must not be shifted to a^(k+1).
Conditional means r_v=nu(v)/mu(v) obey the same bound.

For the binary Pearson–Bellissard form with the declared mass metric
radius(v)=mu(v)^2 and parameter s=1/2, its positive generator has kernel

    K_mu(x,y)=mu(v)^(-3)/(mu(v0)mu(v1)),

where v is the branching prefix. This is the binary specialization of
[PB equation(3)](https://arxiv.org/pdf/0802.1336); its cylinder spaces are
invariant, and their union is an operator core. It is essential to keep the
metric change: using nu to define the new mass metric gives

    K_nu/K_mu=r_v^(-3)/(r_v0 r_v1).

On the common space of measurable functions, before unitary transport,

    A_nu=M_(r^-4) A_mu+R.

To verify this formula, subtract r(x)^(-4) from
r_v^(-3)r_v0^(-1)r_v1^(-1)r(y), the coefficient of the new integral kernel
relative to dmu. The function t0^-3 t1^-1 t2^-1 t3 has sum of absolute partial
bounds672 on[1/2,2]^4. Its discrepancy is therefore bounded by672 times the
prefix oscillation. At level k, integrating K_mu over the opposite child
is at most4·256^k. The same bound controls columns because this majorant is
symmetric in x,y. Schur's test, including the diagonal subtraction, yields

    ||R|| <=5376 [64epsilon/(1-a)]/(1-256a).

All cylinder depths share this bound. Exact radical finite kernel matrices at
depths2,3,4 and a changed parameter verify the actual kernel orientation,
weighted symmetry, constants and the row/weighted-column estimates.

The conclusion is stronger than norm-resolvent convergence. Multiplication by
r^-4 is bounded and invertible. Hence M_(r^-4)A_mu+R is closed on exactly
Dom(A_mu), and the cylinder core remains a graph core. Both A_mu and A_nu are
the closures of their cylinder restrictions in equivalent L2 norms. Thus

    Dom(A_nu)=Dom(A_mu)

as sets of functions. The already proved rapid-tail multiplier theorem also
gives sqrt(r)Dom(A_mu)=Dom(A_mu). For the actual unitary
U:L2(nu)->L2(mu), Uf=sqrt(r)f, we obtain

    Dom(U A_nu U^-1)=Dom(A_mu).

The result concerns this changed canonical-metric continuation. The operators
are not equal. Form-domain bounds alone, a=1/32, bounded densities without
oscillation control, original angular H/E81 and PF/Fock state/core or physical
clock identifications remain outside this theorem. The source holomorphic
subordination theorem applies on the stated selfadjoint L2 core, not on an
unproved norm-C0 algebra completion.

## 4. Full connected-star spectrum and persistence of the natural boundary

Enumerate all positive AF groups starting with (Lambda_1,m_1)=(4,314568).
For j=k+1, k>=1, use the prime-block level Lambda_j=(23/15)6^N_k-6/5
and its actual multiplicity, where N_k>=k. The finite base is included in
every sum below. For each such positive level use the Theory400 connected star: m_j+1 equal legs of length
L_j=pi/(2sqrt(Lambda_j)), with Neumann outer ends, common hub, and per-leg
weight 2^-j/((m_j+1)L_j) in both speed measure and energy. This is a declared
change from the original AF state and104436-dimensional zero eigenspace.

For completeness the compactness argument is now explicit. A fixed leg bounds
the hub trace h by its H1 norm, hence by the global form norm. On the remaining
legs, Cauchy–Schwarz gives

    tail ||f||_2^2 <=2 |h|^2 sum_(j>N)2^-j
                     +2 sup_(j>N)L_j^2 Q(f).

Both coefficients tend to zero; ordinary compact embedding on finitely many
legs proves compactness globally. Common hub trace is a closed form condition,
and energy zero forces one common constant. There is exactly one zero mode.

Decompose each group into its sum-zero and symmetric parts. The sum-zero part
has m_j copies of every Dirichlet-hub/Neumann-end mode,

    d_(j,k)=(2k+1)^2 Lambda_j, k>=0.

The remaining radial form has one interval for every j, weight2^-j/L_j and one
common hub trace. Away from its poles, its frequency equation is

    F(w)=sum_j (2^-j/L_j) tan(w L_j)=0.

On each compact set avoiding poles, the tail is uniformly convergent, since
its leading term is w sum2^-j. Its derivative is positive. Every pole has the
same residue sign, so there is one simple zero between consecutive distinct
positive poles and none between zero and the first pole. At a pole common to
q groups, the hub value is zero and one nonzero weighted Kirchhoff equation
on their q amplitudes leaves exactly q-1 radial modes. Dividing by cosine at
a pole would discard these modes. The exact changed family with sqrt-levels
1,3,5 verifies all eight poles up to frequency15 and rigorously brackets the
seven intervening roots. At frequency15 the radial multiplicity is two and
the total pole multiplicity is17.

An independent min–max argument checks completeness and trace control.
Requiring hub trace zero is codimension one in the radial form domain; the
result is the direct sum of those DN intervals. If H_D is its heat trace,
including coincident poles with repetition, then

    H_D(t)<=H_radial(t)<=H_D(t)+1.

Thus the exact full heat trace is

    H_star(t)=sum_j m_j sum_k exp[-t(2k+1)^2Lambda_j]+H_radial(t).

The finite base contributes one DN interval to the radial comparison. The
remaining levels grow at least geometrically because N_k>=k. Consequently
the positive radial zeta converges absolutely and is holomorphic for Re(s)>1/2.
Indeed the DN zeta is the product of sum_j Lambda_j^-s and the convergent odd
integer sum in that half-plane; interlacing transfers the positive spectral
bound to the radial operator. Initially for Re(s)>2,

    Z_star(s)=(1-2^-2s) zeta_Riemann(2s) Z_actual_AF(s)+Z_radial_positive(s).

Here Z_actual_AF includes the finite term 314568*4^(-s) as well as all
prime blocks, exactly matching the star groups. If one instead names only
the prime-block series Z_tail, the first term of the formula is the prefactor
times [314568*4^(-s)+Z_tail(s)]; the finite term is never silently dropped.
The prefactor is holomorphic and nonzero for Re(s)>1/2: the Euler product
shows zeta_Riemann is zero-free when Re(2s)>1. The current Theory400 theorem
establishes a natural boundary at every point of Re(s)=2 for Z_actual_AF.
If Z_star continued across any such point, subtracting the analytic radial
term and dividing by the nonzero prefactor would continue Z_actual_AF there,
a contradiction. The full connected conservative star therefore retains the
natural boundary, and so does its heat Mellin transform after multiplication
by Gamma(s). This conclusion uses the whole radial trace, not just a reducing
sector. It still supplies no original PF state or physical-core intertwiner.

## 5. Positive NPT coupled improvements and the non-diagonal reference guard

The exact54-dimensional finite pinching/reset receiver is reconstructed with
q=2/5 and pinching rate17/10. Starting from the actual earlier one-direction
bracket midpoint, use all three population and six coupling tangents together,
each with sign opposite its rigorously enclosed gradient. The Frechet-log
spectral divided differences retain the actual entropy denominator. Rational
steps1/100000,1/10000 and1/1000 all strictly lower the quotient. Every changed
state has a positive algebraic eigenvalue floor and a rigorously negative
partial-transpose eigenvalue. Partial transpose is checked on its explicit
three-by-three coupled block on labels0,10,20 in each reset corner. Thus these
are actual positive NPT improvements in the same finite source, not merely
positive proposals that may have exited the NPT region. No new stationary
point or global optimum follows; the original angular state/core map is still
required.

For the original amplitude cube there is a separate exact warning about
non-diagonal unitary directions. The fixed reference sigma has distinct
diagonal entries1/18,1/9,1/6. Its unitary stabilizer is precisely the diagonal
torus. Under T=i(Eij-Eji),

    d/dt D(exp(itT)rho exp(-itT)||sigma)|0
       =2 rho_ij log(sigma_i/sigma_j).

All three values are strictly negative at the actual real amplitude, with
uniform interval errors over the inherited spatial/amplitude cube. They
therefore change the denominator at first order. Real symmetric off-diagonal
generators have zero first derivative there, but their second derivative at
the constant profile is2(sigma_i-sigma_j)log(sigma_i/sigma_j)>0. A general
non-diagonal orbit is not a phase symmetry of the old reference. Moving sigma
as well changes that reference. These computations do not decide the full
production/entropy quotient derivative; they supply its necessary missing
term rather than claiming that the diagonal positive-phase theorem extends.

## 6. Unchanged hierarchical support, versus a moving Hamiltonian extension

For the actual increasing AF expectation filtration, let
A=sum_n lambda_n(E_n-E_(n-1)), with strictly increasing positive lambda_n
and lambda_n tending to infinity. Telescoping gives, for t>0,

    T_t=(1-exp(-t lambda1))E0
          +sum_(n>=1)(exp(-t lambda_n)-exp(-t lambda_(n+1)))E_n.

The coefficients are positive and sum one. The same formula holds after the
original increasing unbounded Bernstein/Gamma spectral clock. If rho is a
positive normal density and P=supp(E0rho), then P belongs to N0. Faithful
state preservation implies rho=P rho P; bimodularity then gives
E_n rho=P E_n rho P. The strictly positive E0 coefficient proves

    supp(T_t rho)=supp(E0rho), for every t>0.

Nine exact finite matrix instances verify immediate filling from rank one to
rank two or four. This proves that the unchanged hierarchical generator
cannot produce the genuinely rotating positive-time support from the changed
Theory400 Hamiltonian example. At time zero the support may be smaller. A
nonnested PF generator needs its own argument. The entropy-production endpoint
identity still requires its original integrability and closed-gradient data;
the support theorem alone is not such an identity. It does, however, provide
a fixed reference and an exact receiver-local obstruction to silently importing
the moving-reference construction.

## 7. Singular Witt memory and form-degree reopening

Let R=F3[e]/e^10. On W(R), Frobenius cubes every Witt coordinate. Its kernel K
has all coordinates in I=(e^4), and I^3=0. The higher Witt addition carry
polynomials therefore vanish on this ideal, so W_n(I) is an additive F3-vector
space of dimension6n. On full Witt vectors, FV=VF=3 gives3K=0 and V(K) subsetK.
Full V is injective; a truncated W_n has its explicitly retained last-coordinate
kernel. The code checks lengths2,3,5 and dimensions12,18,30.

On an additive bilateral tape use

    F_seq(x)_h=F_W(x_(h+1)), V_seq(x)_h=V_W(x_(h-1)).

These satisfy FV=VF=3 without inverse Frobenius. Restriction to h>=0 has
V-defect V_W(x_-1) at coordinate zero. Nevertheless the tapes supported in
h>=0 with coefficients in K form a nonzero invariant subspace with zero defect:
F_seq is zero, V_seq shifts right, and3 is zero. Teich(e^4) at position zero
is a literal nonzero witness. The earlier perfect,3-torsion-free proof excluding
such a subspace cannot be applied here: its injectivity premise is false.

This repairs only an additive torsion sector. The actual transition coefficients
remain a real obstruction. Teichmuller multiplication obeys
[a] V(x)=V([a^3]x). For a=e^2 or e^3 and x=[e^4],

    V([a]x)=V([e^6]) or V([e^7]), both nonzero in W2,
    [a]V(x)=V([e^10]) or V([e^13])=0.

These are exactly the powers used in the inherited shifted matrix shape;
coefficient covariance cannot be inferred from additive FV relations.

The integral-history lane supplies a separate new producer: F on W2 one-forms
surjects onto Omega_R^1 even though coefficient F misses e. Its nine explicit
lifts use F dV=d and F d[e]=e^2de. This form-degree result must be consumed
without promoting it to a linear section, higher-form or derived comparison.
The nine negative cotangent classes, both original comparison kernel and
cokernel, Galois maps and completed/solid tensor topology remain required.

## 8. Whole crossing projectors, metric determinants and Gamma normalization

In the retained standard compact Heisenberg theta convention,
psi_(1,0)(d x,d y,d^2 z) splits its integer index as k=d ell+a. The normalized
pullback is1/sqrt(d) times the sum of target charge d^2 theta labels j=d a,
a=0,...,d-1. The negative-charge block is the complex conjugate. Thus its
projector is vv*/d, where v has one on labels divisible by d and zero otherwise;
the whole charged crossing projector is identity_(d^2). Exact idempotence and
complement computations run for d=2,3,4,5. For d=3, the whole crossing contains
the eight toral labels and two charged blocks of dimension nine. The previous
rank-ten pullback misses an explicitly retained rank-sixteen complement.
There is no assertion that the cover is regular or that a full deck-group
invariant description exists. The normalization contains sqrt(d), while the
projector has rational1/d entries. Horizontal and central generator factors
are still9 and81 for d3; completing the spectral projector does not repair
the original force or turn those into one unchanged clock.

The actual rank-eight weight-five third-jet symbol quotient also gives a
concrete determinant/metric/Gamma connection. For polynomial-symbol
substitution by a rank-three Jacobian J, the Schur(2,1) action C satisfies

    det C=(det J)^8, det(C^T C)=(det J)^16.

This follows either from its rank-eight, weight-three determinant character or
the exact three rational nonlinear-chart computations. With the declared
Euclidean symbol-coordinate reference, the Gaussian integral on this rank-eight
space changes by |det J|^-8. Geometric jet-differential coefficients transform
contragrediently by C^-T: their determinants and Gaussian factor have the
opposite powers. Both variances are explicitly recorded. The Gaussian factor
is an actual Gamma normalization in a local metric receiver; it is not the
original Thorin/Fox-H law, a primitive Hodge class or a global geometric map.
The full third jet still has Jb+3H(v,a)+C(v,v,v), and its lower terms cannot be
dropped outside this quotient.

## 9. Sources, remaining comparisons and authority

The15 exact mirrored windows are pinned read-only, including the fixed-reference
BKM argument, simple-eigenvalue Robin hypothesis, source Stein first moment,
nonprimitive semigroup algebra, ordered Riesz adjoints, carry entropy,
pseudo-Riemannian sign, Q-process and insertion inverse limits. The newly
implemented source mechanisms are recorded by exact receiver and output.
Read-only source access, administrative packaging and old proof replay earn
no paper-to-execution credit. The PB source is used for its binary kernel and
invariant cylinders, not as an automatic theorem about the original physical
operator. The complex-heat source still needs its actual Davies–Gaffney,
continuous-kernel and growth hypotheses. The connected star is not asserted
to satisfy a global ordinary doubling condition. Holomorphic subordination
is used only on the named L2 generator. Source finite-first-moment Stein and
source simple-eigenvalue conclusions remain unavailable on their failed
hypotheses. Root RN/compact-heat and marked-memory results are consumed through
their separately pinned receiver-local interfaces, without duplicate effort.

No Lean theorem is claimed. The stable kernels here have exact rational,
algebraic or interval checks plus full written proofs; source results retain
their source authority. The proposed tail checker is separately callable,
not native composition. All original benchmark hard gates and broader parent
completion predicates remain for root to adjudicate.
