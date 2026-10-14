# Theory402 analytic constructions and exact receiver boundaries

Baseline700e4ea78f8db963dec19bd3d5621ad00c2d6ed7 and the sealed fresh blind
manifest precede `questions-frozen-v1.json`. The six current-atlas query outputs
were frozen before choosing these constructors. Theory401 selectedv4 results
are completed inputs. Everything below is advisory until root adjudication;
automatic promotions and admitted native ports are zero. The shared arguments
below are mathematical families, not one independent experiment per binding.

## 1. Gamma-power source laws, the original Mellin strip, and requested error

Use the exact compound-Poisson mechanism in James–Roynette–Yor,
[0708.3932v2, Proposition1.6](https://arxiv.org/pdf/0708.3932), with reciprocal
scale G=Y^r/b, Y~Gamma(k,1), independent exponential E. Its logarithmic
integrability holds for all k,r,b>0. For alpha>0 define independent jumps
K=b E/Y^r and contractions U^(1/alpha). The positive perpetuity

    X=sum(j>=1) (product(i<=j) U_i^(1/alpha)) K_j

has Laplace transform exp[-alpha E log(1+c b/Y^r)]. This follows directly
by the Poisson Laplace functional and the elementary integral
int_0^infinity[1-(1+cS exp(-t))^-1]dt=log(1+cS). The original time-five
law is precisely alpha=5/2,k=1,r=2,b=3/4. The source mechanism is thus applied
with its reciprocal scale orientation retained.

The jump has Mellin transform

    E K^(s-1)=b^(s-1) Gamma(s) Gamma(k+r-rs)/Gamma(k),
    0<Re(s)<1+k/r.

In the standard Mellin definition this is the positive Fox-H density
(b Gamma(k))^-1 H_(1,1)^(1,1)[x/b | (1-k-r,r);(0,1)]. This assertion concerns
the jump. No Fox-H identity for the whole perpetuity is inferred.

Put beta=k/r. For0<p<min(1,beta), subadditivity gives

    E X^p <= (alpha/p) b^p Gamma(p+1) Gamma(k-rp)/Gamma(k),
    E(X-X_N)^p <= C_p (alpha/(alpha+p))^N.

For1<=p<beta, Minkowski instead gives
||X||p <= ||K||p sum(j>=1)(alpha/(alpha+p))^(j/p), which is finite.
For p>=beta the first positive summand already has infinite p-moment.
For negative moments write L(c)=E exp(-cX). Since E|logS|<infinity,

    c^alpha L(c) -> exp[-alpha E logS]>0.

Indeed Elog(1+cS)=logc+ElogS+Elog(1+1/(cS)), and the last expectation
decreases to zero, dominated by the integrable log(1+1/S). The identity
E X^-q=Gamma(q)^-1 int c^(q-1)L(c)dc shows finiteness exactly forq<alpha.
Therefore the **exact absolute Mellin strip** of the whole perpetuity is

    1-alpha<Re(s)<1+beta.

For the original law this is -3/2<Re(s)<3/2. These are actual integrability
endpoints, not a claimed meromorphic continuation. New parameters withbeta>1
have finite first moment alpha b Gamma(k-r)/Gamma(k), so the source
finite-first-moment gate can reopen on those changed laws. The original law
still fails that gate. The finite same-exponent beta-prime exclusion from401
is an input and is not rerun as a new discovery.

`law_family_v1.py` implements this parameter/moment interface and a complete
requested-error planner for the original law. For total error e and failurep
overL independent legs, choose delta=e/3, per-legp/L, N with
15(10/11)^N delta^-1/4 <=p/(2L), and eta=p/(24LN). The constant15 bounds the
proved original C_(1/4). Excluding endpoints costs12Neta per leg. On the
safe box, -log(1-eta)>=eta and -logeta<=1/eta give

    Kmax=3/(4eta^3), CV=3/(4eta^3), CW=3/(2eta^5),
    Lipschitzsum <=N(N+1)Kmax/(5eta)+N(CV+CW).

Choose a ternary mesh3^-d whose half-mesh times this bound ise/3. If each
root/log enclosure has widthzeta, the product roots contribute at most
Kmax N(N+1)zeta/2. On log-denominator>=eta/2, differentiating3v/(4w²)
bounds the remaining contribution byN(3/eta²+12/eta⁴)zeta: the numerator
along the comparison segment is <=1/eta because log(1/eta)<=1/eta-1 and
zeta<1. Range reduction and the artanh remainder choose the required number
of log terms; fixed dyadic bisection chooses the root bits. Roots remain in
[0,1], enforced by zeta<=eta/4 and 1-u^(2/5)>=2eta/5 on the safe box.

For e=1/1000,p=1/10000,L=2, the executable plan chooses161 terms per leg,
95 ternary digits per primitive and128 root bits. Both changed161-term tapes
were evaluated with outward240-bit intervals, strictly positive log
denominators, disjoint primitive addresses and recorded final arithmetic widths.
These are deterministic test tapes. Their addresses alone do not assert that
the inputs are random; Section2 supplies the separate product-law semantics.
The probability coupling is neither total variation nor W1 convergence.

For the damped Stein factors h_c=(x-A_c)e^-cx, retain the already established
source A_c. Their bounds B_c=A_c+1/(ec) and Lip_c=1+cA_c+1/e turn a coupling
(e,p) into expectation error Lip_c e+2B_c p. Two independent legs telescope
with error B_c(error1+error2). Changing k,r to a finite-mean law reopens the
moment premise but does not prove that law has the original source objective,
score or RKHS discrepancy. Those exact maps remain explicit producers.

## 2. Forward observation on the original density and retained stream semantics

The completed399 original partial-correlation coordinates have product density

    30t1²(1-t1)² ·6t2(1-t2), with t3 uniform on(0,1).

Their forward map U1=6t1^5-15t1^4+10t1^3, U2=3t2²-2t2³, U3=t3 has independent
uniform coordinates. Differentiating proves the Jacobian identity, and each
coordinate CDF increases from0 to1. To **observe** the corrected original
event, evaluate U1<=4/9 and U3>4/9. Rational source coordinates require only
integer polynomial comparisons after keeping positive denominators. No inverse
quintic is required for this direction. Sampling a source coordinate from a
given U1 still requires the inverse branch; this distinction does not repeal
the earlier rational-affine inverse obstruction.

In ternary source coordinates, retain the first two digits ofU1 andU3,
equivalently their nine-cell prefixes. The event accepts four cells inU1 and
five cells inU3, so its exact mass is20/81. Under this actual product density,
each remaining ternary tail is independent uniform and independent of both
prefixes. U2 remains independent as well. Splitting the remaining digit
addresses into disjoint subsequences supplies any finite collection of
independent uniform primitives, also independent of the retained event.
Endpoint ambiguities form a null set. An actual finite digit observer must
still implement floor/comparison on source names; this is not a physical
instruction-time assertion.

`forward_history_v1.py` executes four changed rational forward-CDF tapes in
the integral lane's declared signed-binary register interpreter. It also
executes two changed19-term original-law logarithm tapes and53-bit roots in
that interpreter. Its immutable registers preserve intermediate values and
shared DAG addresses. This is a concrete separately callable extension, not
admission into the old seven-rule recorder grammar.

For the separate Bernoulli4/9 history, von Neumann pairs01 and10 have equal
mass20/81. Keeping every rejected pair gives failure(41/81)^K afterK trials
and equal accepted-bit masses. The exact enumeration runsK=2,4,6. Its
correlated-tilt hostile has a nonzero joint-minus-product defect; unused
coordinates are not independent under an undeclared geometric tilt. The
original forward-CDF product identity is the reason independence is valid
here. Both original carries, full-tail inverse, prescribed force and physical
clock remain required for the original native realization.

## 3. A stronger complete modified Gamma bound and the AF production criterion

The completed375 scalar CP floor1/3 for the actual LF570 tensorflatT4 base at
s>=4 is a fixed operand. The original whole Gamma clock has

    nu(dy)=k(y)dy/y,
    k(y)=1/2 int_0^infinity exp(-u-4yu²/3)du.

On disjoint rectangles y in[4·4^j,16·4^j], u in[0,2^-j/8], the exponent is
at most1/3+2^-j/8. Therefore

    nu([4,infinity)) >= log4/16 e^-1/3
       sum(j>=0)2^-j exp(-2^-j/8)
      >= log4/16 e^-1/3 (2-(1/8)(4/3))
       =11log4 e^-1/3/96.

The second inequality uses e^-x>=1-x. All terms are positive, and the intervals
partition the entire tail, so no sign or tail interchange is hidden. Source
conditional entropy/BKM calculus is used only after preserving the actual
reference. For every y>=4 write P_y=(1/3)E+(2/3)R_y, withR_y normal UCP and
the same trace expectationE. The original generator decomposes as

    A_Psi = beta(I-E)+B, beta=nu([4,infinity))/3,

whereB is again a Markov generator, built from the untouched small jumps and
the positive (2/3)(I-R_y) remainder. E commutes withB and is fixed by it.
Thus for allt>=0,

    Q_t=(1-e^-beta t)E+e^-beta t exp(-tB).

After any declared finite tracial ancilla, the reference is the unchanged
ancillary marginal sigma=E(rho). Joint convexity and data processing give
D(Q_t rho||sigma)<=e^-beta t D(rho||sigma). The explicit new rate is

    beta0=11log4 e^-1/3/288=0.03793943218596...,

8.8675108 times the previous certified rate. The argument works with extended
relative entropy; differentiation gives complete modified production on its
positive differentiability core. It does not establish the scalar-source
Gross constant2 as a complete conditional theorem or identify the original
fixed-B/E81 expectation. A nonconstant fixed ancilla still falsifies an
absolute scalar-reference amplification.

For the unchanged nested AF filtration and arbitrary increasing actual Gamma
ratesb_n, telescoping on finite cylinder cores gives

    A=b1(I-E0)+sum(n>=1)(b_(n+1)-b_n)(I-En),
    I_A(rho)=b1 J(rho,E0rho)+sum(n>=1)(b_(n+1)-b_n)J(rho,Enrho),
    J(r,s)=D(r||s)+D(s||r).

The equality Tr((rho-Erho)logrho)=J(rho,Erho) follows from trace preservation,
bimodularity and Tr((rho-Erho)log(Erho))=0. It extends monotonically as an
extended positive form where the pairing exists. This is a precise original
receiver tail criterion: the weighted Jeffreys tails, rather than unweighted
finite entropy alone, must be uniformly small for a claimed approximation
family. Three changed finite diagonal tensor cores verify the identity with
declared log-rates; these are not falsely relabelled exact originalPsi values.
The fixed positive-time support from401 remains an input. Arbitrary finite
entropy endpoint equality still needs the actual weighted-tail estimate;
the diffusion source's square-root identity is not a Gamma jump identity.

## 4. The full quotient reference term reverses the constant-profile signs

For a fixed faithful sigma, rho variationH and unchanged positive generatorL,
setD=Tr rho(logrho-logsigma), I=Tr Lrho(logrho-logsigma). For trace-zeroH,

    D'=Tr H(logrho-logsigma),
    I'=Tr (LH)(logrho-logsigma)+Tr(Lrho)Dlog_rho[H],
    (I/D)'=(I'D-ID')/D².

The source BKM derivative is the integral of(rho+s)^-1 H(rho+s)^-1. At the
actual rational constant angular center and skew rotationsS=Eji-Eij, H=[S,rho],
the fixed-reference derivative must be retained. Rigorous algebraic spectral
intervals give the quotient derivatives+0.00220780497,+0.00287921430,
+0.00038061419 for01,02,12. Holding the denominator fixed would incorrectly
give-3.32494473,-6.14692964,-2.83676510. These are normalized pinching-restriction
calculations on the actual constant center. For nonconstant f(x), H=if[T,rho]
must be inserted into the **actual spatial** LH; the source/state/core map and
uniform nonconstant remainder remain distinct producers.

The actual finite54-dimensional pinching/reset NPT receiver is also advanced.
Start at the inherited simultaneous step1/1000 and compute all nine quotient
gradients. None is zero. On a full nine-coordinate cube of radius10^-18,
positivity has a uniform floor>10^-4. Let h=1/27,n=54,m=10^-4,ell=30 and letd
be half the enclosed entropy at the center. Throughout the cube,
||Hj||<=h, ||G||<=4, ||G_j||<=4h, ||logrho-logsigma||<=ell. Resolvent
integration gives ||Dlog[H]||<=h/m and||D²log[H,K]||<=h²/m². Consequently

    |D_j|<=nh ell, |D_jk|<=nh²/m,
    |I|<=4n ell,
    |I_j|<=n(4h ell+4h/m),
    |I_jk|<=n(8h²/m+4h²/m²).

The quotient Hessian bound follows by differentiatingI/D twice, as recorded
in the script. The mean-value bound9r times that bound is6.85e-6, smaller
than every absolute gradient. Thus no stationary point lies in this full
positive cube. Inherited NPT at its center persists in a sufficiently small
cube by the eigenvalue perturbation bound; the script's stationarity claim
needs only positivity. No eventual NPT stationary branch, uniqueness or global
optimum is claimed. This is a certified local exclusion, not a declaration
that further continuation failed globally.

## 5. PB state interfaces and the full-star positive spectral embedding

The rapid-decay canonical PB maximal-domain theorem is used as a completed
input. It does not produce a map from a noncommutative M81 fibre to the
commutative PB multiplication algebra. A diagonal measurement is normalUCP,
but kills E01 while retaining E01E10. Its pure two-coordinate input has
purity1 and measured output purity1/2. No recovery channel can invert a channel
that identifies distinct off-diagonal states. More generally a complete-order
isomorphism between a noncommutative matrix algebra and a commuting algebra
would preserve their C*-product; the required noncommuting matrix units
contradict this. Also, a unital representationM81->M_(2^n) would require
2^n to be a multiple of81, impossible at every finite binary level. These
arguments do not exclude nonhomomorphic coarse UCP maps or representations
inside an independently supplied infinite factor.

Root's fresh RN cutoff theorem is consumed as a separate stronger guard:
on the actual reduced-word boundary ||[E_m,U_a^n]||=1 for everym,n>=1, and
its named soft hierarchical heat has a fixed nonzero small-time commutator
lower bound. Strong convergence to the identity therefore does not give norm
equivariance. This source RN representation is not automatically the PB Doob
law, and its hypothesis must be verified before applying that obstruction.

There is nevertheless a useful exact map from the original positive AF
spectral subspace into the completed401 connected star. For each actual
positive levelLambda_j,multiplicitym_j, take an orthonormal Helmert basis of
the sum-zero subspace of the m_j+1 equal legs. Multiply each leg coefficient
by sqrt(2/(w_j L_j)) sin(pi x/(2L_j)). The weighted squared norm is1, all
hub values vanish and the weighted derivatives cancel, so these are genuine
star eigenfunctions of eigenvalueLambda_j. Their direct sum defines an
isometryJ withA_starJ=JA_AFpositive. Coefficient square summability with
Lambda_j² gives equality on the corresponding graph domains and heat
intertwining for everyt>=0. Exact changed multiplicities2,4,7 reconstruct
the Helmert orthogonality and projectors.

This map has signed leg amplitudes and is not a positive Markov map. Any
injective full intertwiner would send the original104436-dimensional kernel
to the one-dimensional star kernel, impossible. The exact kernel defect
is104435. At a groupj outer endpoint, summing the first antisymmetric modes
also gives the genuine heat-kernel lower bound

    p_t(x,x)>=2^(j+1)m_j exp(-tLambda_j).

The full natural-boundary theorem atRe(s)=2 is inherited and is not rerun.
No original full-state/core isospectrality, smooth compact heat model, doubling
or physical clock follows from the positive-sector isometry.

## 6. Singular transition nilpotence without false Frobenius completion

OnR=F3[e]/e10, the completed inputK_n=kerF onW_nR has coordinates inI=(e4).
Its additive structure isF3-linear since every degree-three carry monomial
inI vanishes. Teichmuller scalar multiplication acts by

    [e]^a(x0,x1,...)= (e^a x0,e^(3a)x1,e^(9a)x2,...).

Apply the actual transition **shape**T=[[0,[e]^3],[-[e]^2,0]] at a declared
constant-e singular specialization. It kills all Witt coordinates abovezero;
on coordinatezeroT²=-e5I andT³=0 becauseI already starts at degree4.
Thus on any history carrier with these transitions S³=0 and

    (1-S)^-1=1+S+S².

Both kernel and cokernel vanish on this sector. Unlike an infinite tail
summation, this finite inverse is continuous in every specified topology where
finite shifts and scalar multiplications are continuous. W2,W3,W5 histories
of lengths2,4,7 verify both inverse identities exactly.

The nontrivial transition is still incompatible withV: TV=0 butVT has rank7
at every Witt length>=2. Its coefficient kernel consists of first coordinates
u0 in(e8),v0 in(e7), with unrestricted higherI coordinates; thereT itself
vanishes. Hence forcingV compatibility collapses this nontrivial transition
sector. The original inverse-Frobenius sequence would requiree_(h+1)^3=e_h
withe0=e, which has no first successor inR. Constant-e specialization is
therefore a changed receiver, not a covert lift of the originalAinf sequence.

The source insertion's split monomorphism supplies a useful finite inverse
mechanism only after these coefficients are declared. The actual cotangent
complex [R --e9--> R] still hasH^-1=(e),dimension9 andH0=R/(e9),dimension9.
The completed401 nine one-form Frobenius lifts remain valid; they neither
invert coefficientF nor insertK_n into the missing derived cotangent degrees.
Both kernel and cokernel of the full original Galois/solid completed
comparison, not just this acyclic sector, remain required.

## 7. Actual ruled full jets, contragredient metric and divisor obstruction

On the actual ruled overlap wP=t wU, witht!=0, add a declared spectatorz to
test the rank-three symbol. Full ordinary jets are obtained by total
differentiation. In particular

    b_wP=t b_w+w b_t+3v_t a_w+3a_t v_w.

The script verifies all twelve components, the rational inverse and the
actual shear square wU->wU+12t² versuswP->wP+12t³. No top-symbol quotient
is used to erase lower terms. For the rank-eight source quotient, sP=C sU
hasdetC=t8. Coefficients instead obeyaP=T aU,T=C^-T. A metric transported
fromGU=I isGP=T^-T GU T^-1=C C^T. Its positive quadratic form is preserved,
and the exact connectionOmegaP=-(dT)T^-1 has zero curvature and satisfies
dGP=OmegaP^T GP+GP OmegaP. This is distinct from pulling back a fixed target
metric; the variance direction is explicit.

The new extension test givesdetGP=t16. The particular constant-U metric
cannot extend as a nondegenerate continuous metric at the omittedt0 divisor
inP coordinates. Other nonconstantU metrics can behave differently; no global
Hermitian metric impossibility is inferred. For realt<0 the base orientation
reverses whiledetC=t8 stays positive, so this rank-eight determinant cannot
carry the original signed boundary orientation. The actual85 marked classes,
cable memory and K3 ordered sections have their own grades and maps; the
Gaussian density and this local jet connection cannot identify them.

## 8. Original force projection and the noncommuting Clifford return

The completedD3 crossing has eight toral labels a²+b²=153 and two charged
nine-dimensional blocks. Every toral label hasb!=0. The original strip force
(0,x), explicitly lifted as coefficientx of the globalHeisenbergY frame,
fails the smooth quotient seamx->x+1. Its declared sawtoothL2 realization
depends onlyonx, with mean1/2 and Fourier coefficients-1/(2pi i a). Thus its
scalar projection onto all eight toral crossing modes is zero byy integration,
and onto both charged blocks is zero bycentral integration. This computes
the full26-dimensional projection of that declared cylindrical lift. It does
not pretend that a scalar component calculation already includes the
geometric vector Laplacian or Ricci/pressure coupling.

The sawtooth belongsH^s precisely fors<1/2; smoothing or removing its mean
changes the force. For changed charged basis forces, the exact complementary
projectorQ gives zero-initial response (1-exp(-Lambda t))QF/Lambda. Four
changed inputs explicitly retain the complement. Completing the projector
does not alter the unchanged-time defect J(8Ah+80Av) of theD3 pullback.
An original globalforce, curvature-coupled vectorgenerator and pressure/domain
map remain exact missing inputs.

The canonical torus source2610.01132 has CliffordD²=sumP_j² because its
derivations commute. On the actual Heisenberg frame P=-i(X,Y,Z),[X,Y]=Z,
we instead have[Px,Py]=-iPz. Exact Pauli multiplication therefore gives

    D0²=(Px²+Py²+Pz²)I+sigma3 Pz.

On centralchargen the scalar eigenvalues4pi²n²+2pi|n|(2k+1) split by+/-2pin.
The normalized spin heat is cosh(2pint) times the scalar heat in that charge.
Nine changed charge/level checks certify the positive split and strict heat
defect. A charge-independent scalar clock cannot erase it. ThisD0 is the
declared left-invariant Clifford operator; the geometric Levi-Civita Dirac
may add its own connection term and is not silently identified withD0.

## 9. Literal scope, sources, reusable services and successors

The literal ownership table, all source consumers and all discovery consumers
are consumed by semantic family and exact override, never by ordinal alone.
`literal-results-v1.json.gz` records every owned pending pair with its full
original question/completion test, current family applicability, exact
remaining clauses and a prospective next probe with named producer. Shared
family mathematical credit is counted once. Local results do not close broader
parents. The current fresh root/integral/geometry producers are separately
pinned and reopen only the receivers named by their actual hypotheses.

The read-only source windows and primary PDF versions/digests are recorded.
BKM is applied to actual faithful references; its source fixed-algebra and
complete-constant claims are not automatically inherited. The Stein finite
moment condition fails for the original law but holds for declared changed
Gamma-power laws withk>r. Robin simplicity fails at the full crossing. Riesz
ordered-adjoint identities need their original conditional expectation;
the PB domain theorem and commuting measurements do not provide it. Complex
heat's Davies–Gaffney, kernel continuity and volume hypotheses remain separate
from our weighted-star lower bound. Weak-star sector estimates do not follow
from anL2 selfadjoint core. The source smooth3-manifold heat coefficients do
not apply to the singular star. Timelike pseudo-Riemannian signs do not
provide the positive elliptic domain. The scalar free-group Gross theorem
is kept separate from our complete modified result.

Public invocation uses`./campaign-code/theory361/run-python.sh` for the Sage
scripts, and ordinaryPython for`forward_history_v1.py`. The source laws and
error budget have callable functions; the finite register interpreter is a
separately callable declared extension. No native grammar production, Lean
theorem, original physical observer or authoritative atlas mutation is claimed.
The strongest next fronts are originalgrammar admission with forwarddensity
observation, full nonconstant angular derivative/core control, originalnormalCP
state/domain maps after the RN bound, and the genuine derived/Galois/solid
comparison after the singular nilpotent sector.

## 10. Retained law choice and the normalized state adjoint

The two completed time-four unitary extensions have common moments0 through6
and seventh moments kappa+h and kappa-h, with h>0. Use the actual source event
of Section2 to select the first unitary with probability20/81 and the second
with probability61/81. Retain the event prefix and the selected unitary label.
The resulting **full** spectral law is the corresponding convex mixture,
not just a newly prescribed moment. Its seventh moment is kappa-41h/81;
the conditional seventh-moment gap remains2h. The matrices already define
every higher moment, so this is an exact source-law marked-history choice.
The time-four finite-moment receiver and original time-five Thorin law remain
distinct; no native instruction admission follows from this selection.

Root's new Phi:M6->M81 is diag(X repeated13,tau6(X)I3). For normalized traces,
its adjoint is

    Theta(Y)=(2/27) sum(j=1..13) Yjj + Tr3(Ytail)/81 I6.

The coefficients follow by equating tau81(Phi(X)Y) and tau6(X Theta(Y));
off-diagonal blocks make no contribution to that trace pairing. Each summand
is CP, Theta(I81)=I6, and the adjoint relation makes Theta trace preserving.
Substitution gives

    Theta Phi(X)=(26/27)X+(1/27)tau6(X)I6.

Thus the pair supplies a quantified state-preserving approximate reverse.
On traceless inputs the roundtrip defect is exactly -X/27. Four changed
matrix units are checked. It does not contradict root's exact retraction
obstruction: an exact normalized-state UCP retraction would force Phi
multiplicative by faithfulness and Schwarz, whereas6 does not divide81.
The actual Work2 clock defect remains. This noncommutative channel is not
the commutative PB measurement ruled out in Section6.

The final root reopening also supplies a source-defined finite-machine order
predicate, with unary inputs and retained marks. This advances the comparator
operand in Section2; unary formation from the binary arithmetic register and
the full original instruction compiler remain separate. The source fluid
theorem contains `sorry`, so its finite-machine definition is the authority
used here, not a formal fluid realization.

Root's changed dynamic-boundary cable derivative is closed on edge H1 with
vertex traces retained as positive-mass states. Its adjoint allows arbitrary
endpoint flux, unlike the ordinary Kirchhoff domain. This admits the actual
84 mark constraints as mild data. A nonzero-flux constant current need not
belong to the heat operator domain, and a zero-mean interior sine changes no
mark while changing the initialized state. Consequently this new actual
closed-domain producer reopens marked-domain transport, but the full interior
resolvent, source initialization and original heat clock cannot be discarded.
