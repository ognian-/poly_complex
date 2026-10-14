# Theory409 analytic receiver-local derivations

These are advisory mathematical results at the pinned baseline
`24bf27ac18db694a66bf528c7911f9c60059a505`. The prospective freeze and actual
atlas/corpus queries preceded constructor selection. The root's blind packet
released the source phase. Numerical balls, exact arithmetic, written proofs,
and source theorems remain separate authority classes. None is a Lean proof.
The completed408 constructions and all26 current qualifications remain inputs.

## Four bounded observations at the original infinite-moment law

Write theta=(A,Btilde,k,r), alpha=exp(A), b=exp(Btilde-gamma*r), and

    F_c(theta)=log L_theta(c)
       =-alpha/Gamma(k) integral y^(k-1)e^-y log(1+bc/y^r)dy.

Here gamma is Euler's constant. The four fixed positive nodes are
1/4,1/2,1,2. Put z=bc/y^r, g=z/(1+z), and ell=log(1+z). The Jacobian row is

    alpha E[-ell, -g, -(logY-digamma(k))*ell, (logY+gamma)*g].

The fourth column is in the sheared coordinate Btilde, not log b. Differentiation
is justified by an integrable power times a polynomial in |log y| near zero
and an exponential times a polynomial at infinity, uniformly on each compact
positive parameter box. It needs no positive moments of the clock variable.

`thorin_observers_v1.py` integrates in t=log y using complex Arb. Its analytic
callback rejects balls with |Im t|>=pi/(4r); thus exp(-rt) remains in a region
where the logarithm is the intended analytic continuation. The finite path is
from log(10^-45) to log180. On0<y<a, ell<=log(1+bc)+r|log y| and g<=1, giving
explicit elementary integrals of y^(k-1)|log y|^j for j<=2. On y>180 all four
factors are bounded by4bc, since log y<=y and the two actual integer k values
have |digamma(k)|<3. The upper incomplete Gamma tail is an exact finite sum.
The code adds both tails to each matrix entry before taking its determinant.

At the ORIGINAL alpha=5/2,b=3/4,k=1,r=2 the determinant is enclosed by

    0.00014526578541511582420875445 +/- 1.16e-30.

The inverse infinity norm is at most4251. At the separate k9,r1 center with
alpha2,b1 the determinant is9.541799226594558308e-15 with radius<1e-33 and
inverse norm at most145028580. The latter is the finite-cumulant center; the
former has infinite first moment and cannot use the four-cumulant formula.

For a completely explicit, deliberately coarse inverse radius, every Hessian
entry is bounded by H=10^12 on either of these broad neighborhoods:

* original: alpha in[1,4],b in[1/4,2],k in[1/2,3/2],r in[1,3];
* finite-cumulant center: alpha in[1,3],b in[1/2,2],k in[8,10],r in[1/2,3/2].

Here is an elementary bound, so the radius is not merely numerical continuity.
For the first box 1/Gamma(k)<16, by integrating its positive density on[1,2];
|digamma k| and trigamma k are below10 by their positive-series/recurrence
formulas. On(0,1) every second derivative is bounded by
155000*y^-1/2*(1+|log y|^3); its integral is below16 million. On[1,infinity)
one may use the same constant times e^-y*y^1/2*(1+y^3), whose integral is below
2 million. These estimates include the Euler-gamma shear, since0<gamma<1.
For the second box, Gamma(k)>100 by integrating on[4,5], |digamma k|<3,
trigamma k<1, and the bound100 e^-y(y^7+y^9)(1+|log y|^3) suffices. On[1,infinity)
replace |log y|^3 by y^3; even100 times the sum Gamma(8)+Gamma(10)+Gamma(11)+
Gamma(13) is below5*10^10. The integral on(0,1) is smaller than100.
The same H also bounds first derivatives. All bounds are safely below10^12.

Let N be the recorded inverse norm and rho=1/(64HN). The coordinate cube of
radius rho around the stated center lies in the corresponding broad box,
including its sheared b constraint. A row of J-J0 has at most four entries,
each changing by at most4Hrho, so

    ||J0^-1(J(theta)-J0)||_infinity <=16HN rho=1/4.

Integrate along the straight segment in this convex cube after applying
J0^-1. This gives ||F(theta)-F(theta')||>=||theta-theta'||/(2N). Thus these are
four locally injective bounded-Laplace observations at the original law, with
explicit radius1/272064000000000000. The output logarithms are only a positive
coordinate rescaling: L_min=exp(min_c F_c(center)-1) is a uniform lower bound
on the tiny cube, because4Hrho<1. Therefore the inverse Lipschitz constant for
the bounded L(c), rather than their logarithms, is at most2N/L_min.

This proves a local four-observer theorem on two specified tiny boxes. It is
not a globally injective four-feature map, a theorem for every compact K, or
a uniform inverse on all Thorin measures. The general finite-observer theorem
still depends on BOTH K and epsilon. The fixed bounded-window instability
remains valid on its original unrestricted domain. Fisher/RKHS equality and
native sampling are separate questions.

## Genuine complex Mellin evaluation with both tails

Keep the literal original clock Psi(s)=1/2 E log(1+3s/(4Y^2)), Y exponential,
L_u(s)=exp(-u Psi(s)), u>0. The completed365 common-strip Gamma-ratio/Fox-H
exclusion is an input, not a result being reproved. Its log-analytic identity
and the408 effective coefficients are necessary inputs to the new integral.

For N>=1 use L_u(s)=sum_(k<=2N,j<=N)c_kj s^(k/2)(log s)^j+R_N(s).
The coefficients come from exp(-uA(y))(-uH(y^2))^j/j!, truncated in y=sqrt s
through degree2N, with the same entire A,H and the same positive branch.
For0<s<=A<=1/16, the408 complex-disk estimate gives

    |R_N(s)| <= ME R^(-2N-1)/(1-sqrt(A)/R)
          * s^(N+1/2) sum_(j<=N)(u MH)^j |log s|^j/j!
       + ME exp(3u/(16e)) (3u/16)^(N+1)
          *s^(N+1)|log s|^(N+1)/(N+1)!, R=1/2.

Every omitted lower tail is now integrated, not only checked pointwise. For
p>0 and A<1,

    integral_0^A s^(p-1)|log s|^j ds
      =A^p sum_(l=0)^j j!/(j-l)! *(-log A)^(j-l)/p^(l+1).

At infinity the exact pointwise inequality

    Psi(s)>=1/2 log(3s/4)+gamma

follows from log(1+3s/(4Y²))>=log(3s/4)-2logY and ElogY=-gamma.
Consequently the upper tail is bounded by

    (4/3)^(u/2)e^(-u gamma) S^(-Re(w)-u/2)/(Re(w)+u/2).

For -u/2<Re(w)<N+1/2, away from the explicitly rejected subtraction poles,
the continued Mellin value is

    1/Gamma(-w) [ integral_A^S s^(-w-1)L_u(s)ds
         +sum c_kj partial_d^j(A^d/d)|_(d=k/2-w)
         +lower remainder integral + upper tail integral ].

This agrees with the absolutely convergent negative-moment formula on
-u/2<Re(w)<0, hence with the moment transform throughout its connected literal
strip -u/2<Re(w)<1/2 and with its unique meromorphic continuation farther right.
No out-of-strip value is renamed a moment. The finite integral is performed
in t=log s by complex Arb. The callback rejects analytic balls crossing
|Im t|=pi/2, so the Ci/Si and square-root expressions retain the positive-axis
clock branch. The output includes finite quadrature error, integrated lower
remainder, upper tail, and Gamma scaling. The requested component error is
checked before returning PASS.

Three genuinely nonreal changed(u,w) requests cover two moments and a value
at Re(w)=5/4. False moment interpretation and failed tail-strip requests reject.
The callable service has exact rational syntax, bounded precision/work scope,
duplicate-key rejection and no atlas mutations. It evaluates the original law,
not yet the incomplete-Gamma-selected law. Density, score, TV, inverse Mellin,
general(k,r) classification and broader infinite representations remain open.

## Integral local transport of the actual five-root periods

Set r_k(lambda)=k+lambda v_k with v=(0,1/10,-1/10,1/5,0), |lambda|<=1/10,
and C_lambda: v^6=P_lambda(t)=product(t-r_k(lambda)). Let h_R,lambda send k
to r_k, be affine on[k,k+1], and equal the identity outside[0,4]. Its slopes
are at least97/100. The maps h_lambda(x+iy)=h_R,lambda(x)+iy form an explicit
orientation-preserving ambient isotopy, preserving the upper half-plane and
fixing infinity. They are uniformly bi-Lipschitz locally.

On the plane punctured at0,...,4, R_lambda(z)=P_lambda(h_lambda(z))/P_0(z)
is nonzero. A small positive meridian around any puncture has winding1 in
both numerator and denominator; their quotient therefore has winding0. Those
meridians generate the punctured-plane fundamental group, so R_lambda has a
continuous logarithm. Since h_lambda(z)-z is bounded, R_lambda(z)->1 uniformly
at infinity; normalization Log R_lambda->0 makes the logarithm unique. The lift

    (z,v)->(h_lambda(z), v exp(Log R_lambda(z)/6))

is a homeomorphism on the unramified cover. Near each ramification point the
ratio is bounded above and away from zero by bi-Lipschitzness and root
separation, so the product with v extends continuously as zero. The inverse
does likewise. The normalization at infinity extends the unique compactifying
point, since gcd(5,6)=1. This lift commutes with the deck action v->zeta v.

Lift the line tree connecting the five branch points. Its graph has five
vertices and six oriented edges e_(i,k) across each of the four intervals.
The preimage of a thickening of the tree retracts to this graph; the exterior
is one annular collar because total monodromy5 acts transitively on six sheets.
Thus the affine curve retracts to that graph. Its integral first homology has
rank24-5+1=20 with the actual adjacent-sheet basis

    delta_(i,k)=e_(i,k)-e_(i,k+1), i=0..3,k=0..4.

The graph boundary calculation and elementary integral zero-sum kernel prove
this is a Z-basis, not only rational independence. The deck map sends delta_k
to delta_(k+1) for k<4 and delta_4 to -sum_(k=0)^4delta_k in each block. Its
matrix is integral unimodular, has sixth powerI and sum of powers zero.
The explicit lifted isotopy transports these twenty cycles, yielding I20 in
their transported labels throughout the ordered real chamber. Compactifying
adds a disk to the single boundary component, whose homology class already
vanishes, so the compact H1 has the same rank20 and genus10.

For the actual b1/b3 forms omega=((t-2)/2)^j v^(b-2)dt, j=0..3, the upper-bank
path phase on interval i is exp(i*pi*(b-2)*(4-i)/6). Therefore the genuine
closed-cycle integral is exactly

    zeta^(k*(b-2)) (1-zeta^(b-2)) times the upper-bank endpoint integral.

The endpoint substitution used in408 regularizes the powers to integers4 or6.
Arb now evaluates64 changed integrals at lambda=-1/15,1/30 and attaches this
closed-cycle factor. The parameter lift preserves the phase because the ratio
on each real interval is positive. There is no numerical rational-recognition
step. These forms are regular on the affine curve; holomorphic/Hodge assertions
at infinity are deliberately not inferred from this calculation.

This supplies actual integral affine-curve Betti transport and its integration
pairing with these differentials. It does not identify every historical named
Pham basis, the K3 quotient, all134 surface coordinates, octic24, or the common
eight-conic embedding. The integral lane consumes this spine into actual324-edge words in the original
Work2 cubical3skeleton. Their image avoids the deleted centers, yielding a
marked, nonequivariant continuous map into the ORIGINAL OPEN carrier,
surjective on H1. Its compactification has the stated deck intertwiner and
chain homotopy. The fixed-point obstruction applies only to strict equivariance
for the specified puncture-preserving affine action M_p, not to this positive
nonequivariant open map. No higher-cup/K3/Hodge40 comparison follows.

## Canonical PD basis and exhaustive Nygaard filtration

Let P=F3[x^(1/3^infinity)], A=P/(x10), and R=Phat=lim_N P/(x^N). The408
canonical inverse-perfection proof is input. It gives the regular kernel x10R.
We now describe the mixed, p-completed canonical PD envelope, p=3.

First realize W(R) without confusing a Teichmuller sum with an ordinary sum.
Let B=lim_a lim_N (Z/3^a)[x^(1/3^infinity)]/(x^N). This ring is3-adically
complete,3-torsion-free, and has perfect residue R. The strict p-ring uniqueness
theorem identifies it canonically with W(R). The compatible monomial x^q is
Teichmuller [x^q]; an arbitrary sum of monomials need not be a Teichmuller lift.
At each precision and bounded exponent interval the support is finite.

Write z=[x10]. The canonical completed PD envelope has the following topological
Z3-basis:

    e(q,n)=[x^q] gamma_n(z), 0<=q<10, q in Z[1/3], n>=0.

Precisely it is the restricted sum: modulo each3^a only finitely many basis
coefficients may be nonzero. Here is a universal-envelope argument. Start
with finite sums in the rational monomial algebra, putting
e(q,n)=x^(q+10n)/n!. Distinct pairs have distinct exponents, so these elements
are linearly independent. Their products have the integral coefficient

    e(q,n)e(r,m)=(n+m+j)!/(n!m!) e(q+r-10j,n+m+j),
    j=floor((q+r)/10) in{0,1}.

Take its3-adic completion E. A coefficient series in B maps continuously to E
by x^(q+10n)->n!e(q,n): factorial divisibility tends to infinity with n, while
bounded-exponent support is finite at every coefficient precision. The map
therefore exists for the actual completed coefficient ring, not just P.
The positive divided-power ideal has the usual integral operations
gamma_m(gamma_n(z))=(mn)!/[m!(n!)^m] gamma_(mn)(z), together with compatible
divided powers of3. The addition and scalar identities hold first on finite
sums in the rational monomial algebra and then by3-adic continuity. Thus E
is a compatible completed PD B-algebra. Conversely the completed universal
PD envelope receives every e(q,n); its dense span contains the image of B by
the preceding factorial approximation. The two maps are inverse on B and
every gamma_n(z), hence on the completions. This proves the stated restricted
basis and its topology. It also agrees mod3 with the earlier base3-digit PD
normal form; no new reduction-of-completion identity is assumed.

Frobenius fixes Z3 coefficients and sends x^q to x^(3q). If
j=floor(3q/10), direct rational monomial calculation gives

    phi(e(q,n))=(3n+j)!/n! e(3q-10j,3n+j), j=0,1,2.

Legendre's formula says v3((3n+j)!)-v3(n!)=n. The index map is bijective:
from(q',n') recover j=n' mod3, n=floor(n'/3), q=(q'+10j)/3. Consequently there
is no cross-coordinate cancellation under Frobenius. For an arbitrary
restricted sum a=sum a_(q,n)e(q,n), the canonical definition of Nygaard gives

    a in N>=i  iff  v3(a_(q,n))+n>=i for every(q,n).

Thus N>=i is the p-adically closed module generated by
3^max(i-n,0)e(q,n). The displayed formula gives divided Frobenius on every
generator. This is exhaustive, beyond the former displayed monomial subset.
Forty-two changed q,n controls include carry0,1,2 and three multiplication
controls check Frobenius exactly.

There is also a concrete completion separation. The partial sums
sum_(n<=N)gamma_n(z) are Nygaard Cauchy, since phi(gamma_n) has valuation n.
They are not p-adically Cauchy: every new gamma_n is a nonzero independent
basis vector modulo3. If their Nygaard limit lay in E, coefficient uniqueness
would force infinitely many unit coefficients, contradicting restrictedness.
Hence the Nygaard completion strictly contains canonical A_crys here.
The C2 sign action on fractional monomials respects the basis and phi. This
does not identify the full original Galois tower, K_n, AS3 polarization, or
solid tensor product. Ordinary W(A) retains its torsion and derived H1.

The integral lane's finite-window check adds a crucial guard: N^i/81N^i is
not the image of N^i in the ambient A_crys/81. For e=gamma1,81e is zero in the
latter but phi_2(81e)=54gamma3 modulo81. Divided Frobenius must use the intrinsic
filtered quotient. This is consistent with, and sharper than, the basis theorem.

## Smooth core, full modular maps, and correlated matrix entropy

For the actual geometric Rosenblatt cells the sharp E_ii sends constant1 to
a step across a smooth interior hypersurface. On a compact coordinate patch,
the original positive metric is uniformly coercive and the Rosenblatt density
and derivatives are bounded above and away from zero. Thus that step is not
H1. No unital M81 representation retaining these literal diagonal projections
can preserve the original H1 domain. Any H1 approximations converging to the
step in L2 have unbounded H1 energy: otherwise weak H1 compactness and strong
L2 convergence would put the step in H1.

There is a quantitative changed approximation. At the two boundaries of an
interior cell replace each width2epsilon jump by h(s)=3s²-2s³. Then its
U-coordinate energy is6/(5epsilon), its L2 error squared is the exact multiple
8epsilon*integral_0^(1/2)h², and its integrated idempotence defect is
4epsilon*integral_0^1 h(1-h). The sup idempotence defect is always1/4 and
sup distance to the sharp step1/2. The code evaluates three epsilon values.
These C1 positive approximations approach the projection in L2 while failing
uniform multiplication and uniform derivative bounds. Smooth mollifications
cannot avoid the energy divergence. The source C1-order-isomorphism hypothesis
therefore cannot be supplied by this literal sharp diagram.

On a different, explicit nontracial receiver, let G be the407 killed-original
Q-process and q_ij=-G_ij. The Heisenberg generator

    Q(X)=(DX+XD)/2-sum q_ij Eij X Eji, D_ii=G_ii,

is Lindblad with jump operators sqrt(q_ij)Eji. It restricts to G on diagonal
matrices and preserves diag(pi), because piG=0. Offdiagonal Eij has decay
(d_i+d_j)/2. The modular group multiplies Eij by(pi_i/pi_j)^(it), so it commutes
with Q. Tensor the retained faithful Fourier-tail state omega. The normal
expectation id tensor omega and Q tensor id intertwine the full product
modular groups. Two changed matrix inputs verify the exact algebraic Delta
square over Q(sqrt1609,sqrt10).

This gives full modular maps for the actual killed PF receiver. Its geometric
state is81pi_cell*dmu. It differs from the original uniform-cell geometric
state; the relative modular cocycle is(81diag pi)^(it) tensorI. The row/column
Lindblad orientation matters because G is not symmetric. The already completed
clock-order formula remains Psi(lambda0+G)-Psi(lambda0), not Psi(G).
The original un-killed stationarity failure and original infinite AF/PF core
remain separate.

For entropy keep the original nonnested conditional head
G0=(I-EA)+(3/2)(I-EBmod3), reference pi, and actual binary Gamma hierarchy S_t.
Now allow F_i(z) to be arbitrary positive matrices in M_d, with finite total
entropy and arbitrary correlations/moving initial supports. The old exact
Doeblin coefficient c_t=(3/4)t²exp(-5t/2)r and C=1/min pi imply in operator order

    c_t rho_t(z)<=F_i,t(z)<=C rho_t(z), rho_t=sum_i pi_iF_i,t.

All matrices therefore share support at t>0. On this support operator
monotonicity of log bounds logF_i-logF_j between +/-log(C/c_t)I. Hence their
Jeffreys trace is at most2C Tr(rho_t)log(C/c_t). The reversible Dirichlet
formula contains a factor1/2, giving head production at most
(5/2)C log(C/c_t), uniformly in d. This does not require matrices to commute.

For the tail, conditional expectations act entrywise. Quantum relative
entropy data processing applies to both directions of each Jeffreys term;
P_t and S_t commute with these expectations. Thus each tail production term
is nonincreasing under either channel. Integrating finite-dimensional entropy
dissipation gives I_tail(S_tF)<=Ent(F)/t. Finite-cylinder truncation and lower
semicontinuity give the bound for the actual infinite hierarchy and every
finite-entropy matrix-valued density. This establishes finite positive-time
production and integrated dissipation; no additional all-time differentiability
of arbitrary infinite-factor states is asserted. Two changed rank-one,
noncommuting initial-support examples in ancilla dimensions2 and3 illustrate
the operator sandwich numerically; they are not the theorem's authority.

This is a complete finite-ancilla result for the diagonal PF head and its actual
hierarchy. It is not a result for all coherent M81 heads or LF570/free-group
Gross constants. The original critical scalar tail retains infinite initial
production.

## Changed AF copy orders and coarse gauge

At each actual cyclic AF transition, the three multiplicity rows3q+s agree;
within a parent color the three child ranks have one high segment and two
equal low segments. Normalize row permutations sigma_s by sigma_s(0)=s.
Then sigma_s=[s,s+epsilon_s,s+2epsilon_s] modulo3, epsilon_s in{+1,-1}.
Exhausting the eight possibilities proves that column balance holds precisely
when all three signs agree. Both cyclic orientations are therefore valid;
the reflected orientation is new. Mixed signs still match every target rank
but one old matrix coordinate can hit a target child zero or twice instead
of once, failing the conditional square.

The exact actual stored transitions1..3 verify both orientations with full
integer rank data. The407 symbolic recurrence supplies the same all-stage
hypotheses, so the balanced reverse family extends to the AF limit. It retains
the same declared hierarchy, rather than recalibrating time. For phases on
parent cylinders, the cylinder-sum identity identifies the embedded phase
unitary with the corresponding coarse child phase unitary. Fixed base-four
phases thus give a compatible trace-preserving inner torus action. This is
not the full graph-relative gauge action, source F2 amenability, or Cuntz
relations. The classification is only within the normalized segment ansatz.

## Initialized rational Gaussian brackets and independent NPT directions

The initialized20/81 label and disjoint retained stream addresses are inputs.
The new quantile construction uses only rational arithmetic: alternating
Machin series enclose pi; rational square-root bisection encloses1/sqrt(2pi);
the integrated exponential series through order160 encloses Phi on[-8,8].
Beyond that order the terms decrease, so the alternating remainder is valid
even though earlier terms need not decrease. Monotonic bisection produces
normal brackets at both ends of five changed ternary cylinders. The extreme
prefixes remain unresolved with total probability2/3^m per stream, rather
than being resampled. All original20 labels and unused digits remain.

If each selected normal is approximated within eta, midpoint Brownian recursion
gives per-axis grid error <=eta+eta sum_(j>=0)2^(-j/2-1)<3eta. The radial error
is below8eta. Add the408 unresolved bridge error delta, then apply its same-path
clock bound with delta+8eta. Exact Gaussian values, continuous limits, stopping
infima and original force remain different operations. The seven-rule native
recorder has not compiled the variable-loop quantile constructor; finite rational
executability is not that native claim.

Finally the actual54-state entropy center now receives twelve independent
corner/block Cayley variations around the408 improved point. The full reset
term is recomputed because rotations of the two reset corners are independent.
Each positive spectrum and the actual partial-transpose witness are checked,
and the selected combined rational step strictly lowers the full quotient.
The spatial field is constant over literal L81, hence has zero spatial cost.
This is six restricted parameters, not all54-state stationarity, a constrained
NPT optimum, or the original smooth angular metric.

## Original infinite-mean Gamma law with a retained perpetuity

The exact JRY Prop1.6 perpetuity mechanism applies to the original clock with
m=u/2 and K=(3/4)E/Y², E,Y independent exponential(1). Its logarithmic
integrability holds: E log(1+1/Y²)<infinity by integrability of |log Y| near0.
Retain independent uniform triples (U_i,V_i,W_i), set A_i=U_i^(1/m) and
K_i=(3/4)(-log V_i)/(-log W_i)². Then

    X_u=sum_(i>=1) (product_(j<=i) A_j) K_i

has the literal original Laplace transform exp(-u Psi). One can also derive
the formula directly: the arrivals S_i of a rate m Poisson process have
exp(-S_i)=product A_j, and the Poisson Laplace functional is

    exp[-m integral_0^infinity (1-E exp(-s e^-t K))dt]
      =exp[-m E log(1+(3/4)s/Y²)].

Tonelli applies because every integrand is nonnegative. This is the original
law, without a positive first moment or a selected-law replacement.
For0<p<1/2, fractional subadditivity and independence give

    E K^p=(3/4)^p Gamma(1+p) Gamma(1-2p),
    r=E A^p=m/(m+p)<1,
    E |X_u-X_u^(N)|^p <= E K^p r^(N+1)/(1-r).

This also proves convergence almost surely, since the expected sum of pth
powers is finite. Markov's inequality supplies an explicit absolute-error
probability. At p=1/4 the changed u/error/probability requests in the output
require83,52,37 terms respectively. All unused streams and the future suffix
remain retained. These finite term counts therefore do not erase the residual
law or initialized history. Logarithm, real powers, infinite readout and exact
random-law semantics still need the original native instruction adapter.
The p=1 hostile is rejected because Gamma(1-2p) represents a divergent integral.

A separate source2609.21210 total-positivity surprise is executed on the actual
scalar resolvent kernel K(c,y)=c/(c+y²/b), b=3/4, four observer nodes and
sample points y=1,2,3,4. The exact Cauchy determinant identity gives

    det K = product c_i * Vandermonde(c) * Vandermonde(y²/b)
             /product_(i,j)(c_i+y_j²/b)>0.

A duplicate observer makes it exactly zero. This establishes the scalar-kernel
minor. It cannot substitute for the original four-parameter Jacobian, whose
log-k/r score columns are not this Cauchy matrix, and gives no global inverse.
