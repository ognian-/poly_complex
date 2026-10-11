# Theory379 analytic primary constructions — advisory for independent review

The prospective questions and maintained-atlas search were frozen before these
constructors. No native Source port, source theorem promotion, geometric cycle,
or original-clock equality is asserted. Completed Theory378 results are inputs.

## 1. Fixed-partition Gamma coordinates, retained inverse, and full metric

Let n>=2, x_i>0, s=sum x_i, p_i=x_i/s, and retain all labels. The map
(s,p_1,...,p_(n-1))->(s p_1,...,s p_n), p_n=1-sum_(i<n)p_i,
is an orientation-signed diffeomorphism with absolute Jacobian s^(n-1).
Subtracting the last row in its derivative, or factoring s from the last n-1
columns, proves this determinant. The inverse is the literal sum and ratios.
For independent Gamma(alpha_i,b) masses with a COMMON rate b, multiplication
of densities and this Jacobian factorizes the law into independent
Gamma(A,b) total and Dirichlet(alpha) simplex, A=sum alpha. Positivity and
common rate are essential; for unequal rates the exponent is
exp(-s sum b_i p_i), so these coordinates are generally dependent.

Source2609.27752, funk-beta.tex lines280–304, uses the two-factor instance with
alpha_1=n/2 and alpha_2=beta to construct a beta-ball radial variable. The
receiver construction here generalizes the finite factorization directly;
it does not import the paper's asymptotic pyramids or directed Funk geometry.
The public `gamma_simplex_v1.py` calculates and checks the full rational
Jacobian, both metrics, means and covariances for supplied rational masses.
Positive, changed dimension, zero-mass and Boolean/rank hostiles are recorded.

For the Euclidean metric, the pullback is
sum p_i^2 ds^2 + 2s ds sum p_i dp_i + s^2 sum dp_i^2.
It has cross terms and is not determined by the scalar Jacobian. For the
SEPARATELY DECLARED inverse-mass metric sum dx_i^2/x_i, cancellation of
sum dp_i=0 gives

    g = ds^2/s + s sum dp_i^2/p_i.

In independent simplex coordinates the second tensor is
F_ij=delta_ij/p_i+1/p_n. The code computes the two tensors independently and
checks the displayed identities exactly. This is the multinomial Fisher
metric on simplex probabilities; it is not the Fisher metric on Dirichlet
shape parameters (whose coefficients involve trigamma functions).

For a partition of labels into blocks, q_B=sum_(i in B)p_i and S_B=sum x_i.
Cauchy–Schwarz gives (sum_(i in B)v_i)^2/S_B <= sum_(i in B)v_i^2/x_i,
with equality exactly when v_i/x_i is constant on each block. Thus summing
masses contracts this declared metric and loses actual within-block directions.
The exact inverse retains q_B and every inner simplex p_i/q_B, as well as
labels. Example x=(1,2,3), v=(1,-1,0), merging the first two masses kills v
although its squared norm is3/2. Summation is not a reverse Lipschitz map.
No initialized physical Fold inverse follows: random bit seeds/partition
choices and rejected proposals are extra data, not functions of a coarse total.

## 2. The same Gamma law does not give a product heat operator

On the positive orthant let pi be the product Gamma density and take the
weighted divergence operator

 L f = pi^(-1) sum_i d_i(pi x_i d_i f)
     = sum_i [x_i d_ii f +(alpha_i-b x_i)d_i f].

A direct chain rule gives, in the coordinates above,

 L = s d_ss +(A-bs)d_s + s^(-1) L_D,
 L_D = sum_(i,j<n) p_i(delta_ij-p_j)d_ij
       +sum_(i<n)(alpha_i-Ap_i)d_i.

Indeed Gamma(s,s)=s, Gamma(s,p_i)=0, and
Gamma(p_i,p_j)=(p_i delta_ij-p_i p_j)/s, while
L p_i=(alpha_i-Ap_i)/s. These identities are checked symbolically for
three and four actual coordinates, then proved by differentiation for all n.
The Gamma and Dirichlet laws factorize, but the simplex generator is multiplied
by the random radial factor1/s. For f=p_i, two points with the same p but
s=1 and s=2 have different Lf unless alpha_i=Ap_i. Hence a simplex-only
observable is generally not lumpable to a time-homogeneous deterministic-clock
Markov generator. On a stopped region s>=epsilon>0 its formal angular clock
is integral dt/s_t. No global boundary classification or strong solution is
claimed here. In particular A<=1 requires its own boundary/domain analysis.
This is an actual law/tensor/generator separator relevant to object/Gamma/RDIC;
there is no supplied map from this orthant to the original angular E81 algebra.

## 3. General rational-shape Gamma sampling without a physical radius cutoff

The new public `gamma_marginal_v1.py` executes independent Gamma(alpha_i,b_i)
sums for arbitrary positive rational shapes in its resource range, not only
integer shape. It uses Sage's MPFI RealIntervalField(256) for directed interval
logarithm/exponential and exact rational endpoints. There is no Gamma special
function or normalizing-constant call in the sampler.

Write alpha=m+a with integer m>=0 and0<=a<1. The integer contribution is a
sum of independent unit exponentials. For0<a<1 use the integrable envelope

 h_a(x)=x^(a-1) for0<x<1, and h_a(x)=exp(-x) for x>=1,
 H_a=1/a+exp(-1).

Choose the first piece with probability1/(1+a/e). On that piece propose
x=U^(1/a) and accept with probabilityexp(-x); on the second propose
x=1-log U and accept with probabilityx^(a-1). Multiplying the proposal by
the acceptance probability gives x^(a-1) exp(-x)/H_a on both pieces.
Conditioning on acceptance therefore gives Gamma(a,1), and division by b
supplies the requested rate. Its acceptance probability is Gamma(a)/H_a.
Since integral_0^1 x^(a-1)exp(-x)dx>=exp(-1)/a,
acceptance>=1/(e+a)>1/4. At most K attempts per fractional factor consequently
has rejection-exhaustion probability <=(3/4)^K; sum over components is a
valid union bound. Integer convolution supplies Gamma(m+a,1).

Each uniform is an interval specified by a growing random-bit prefix. Branch
and acceptance decisions occur only after disjoint interval comparison.
Accepted outputs enclose the continuous construction for the corresponding
infinite bit streams; tiny x is enclosed in[0,eta] instead of allocating an
astronomical rational denominator. The code refines each accepted contribution
until its radius is below the requested component tolerance. The independent
bitstream probability model is explicit. Python's seeded PRNG supplies only
reproducible runs, not a certified physical random source. A finite-bit output
has TV distance1 from a continuous law; we report a coupling/enclosure instead.

Both rejection and 256-bit refinement limits return an explicit budget-stop.
The rejection-exhaustion bound does NOT cover refinement exhaustion, whose
probability is not claimed. Successful finite runs do not establish a global
runtime theorem. In particular conditioning on successful finite execution
must not be silently called an exact unconditional sampler. This limitation
is retained with the public contract and broad marginal-sampling debt.

## 4. The entire actual changed cusp marginal, with a small observer error

The receiver is the Theory375/376 CHANGED clock at declared rational u. Its
Thorin measure is dt/2 on(0,epsilon), epsilon=2^-20, plus512 atoms
w_j=(exp(-t_j)-exp(-t_(j+1)))/2 at rates b_j=4t_j t_(j+1)/3,
t_j=2^(-20+3j/64). The new finite sampler executes all512 middle atoms at
shapes u w_j, with rational outward-controlled approximations to shapes and
rates. It imposes NO physical upper radius cutoff. The tiny low continuum
is omitted under a quantitative p=1/4 coupling certificate, not forgotten.

For positive jump couplings and0<p<1, subadditivity yields
E|sum differences|^p <= integral |jump difference|^p intensity.
A Gamma jump cloud with shape a and rate b has p-cost integral
 a Gamma(p)b^(-p). The omitted low part therefore costs at most

 (u Gamma(p)/2) (3/4)^p epsilon^(1-2p)/(1-2p).

At p=1/4 this is <=9u/(2*1024), using Gamma(1/4)<4+exp(-1)<9/2 and
(3/4)^(1/4)<1. Independent gamma common-shape couplings control each rounded
shape by (9/2)|a-a_q|min(b,b_q)^(-1/4). Coupling a common unit-rate Gamma
variable controls each rate by (9/2)a_q |1/b-1/b_q|^(1/4). The script
`build_cusp_marginal_inputs_v1.py` evaluates all512 such terms outwardly and
pins the generated rational input. At u=1/16 the external p-cost is less than
0.000275, and at u=1/8 it is less than0.000550. Successful sample enclosure
width contributes its own fourth-root error. These control bounded
1/4-Holder observers with constant1 on the coupling, subject to the explicitly
reported execution-failure limitation above. They are not density, TV, score,
finite first-moment, original exp(-t)-clock equality or Fox-H identities.

The law actually retains an infinite mean in its low continuum. A small
fractional coupling error cannot be upgraded to a first-moment error; the
finite middle sum has a finite mean, providing a concrete hostile. The whole
marginal execution is a substantial improvement over the prior R=1/32 CDF
which clipped about98.7% of the mass, but it is a different guarded numerical
contract, not a rerun or certification of that CDF algorithm.

## 5. An actual compact moment-law bridge with a sharp heat separator

Geometry's new carrier Y=(P1)^2 has positive A_i, nonzero integer circle
weights, and normalized Liouville measure with independent t_i uniform[-1,1].
Set u_i=(t_i+1)/2. On the open moment square define

 p_1=1-sqrt(u_1), p_2=sqrt(u_1)(1-u_2), p_3=sqrt(u_1)u_2.

Its inverse is u_1=(1-p_1)^2, u_2=p_3/(1-p_1). Its absolute coordinate
Jacobian is1/2, so the uniform square pushes to the uniform simplex
Dirichlet(1,1,1). This consumes an actual newly constructed geometric moment
law, rather than only matching dimensions. In ambient Euclidean R3 the full
pullback tensor has determinant3/4 but coefficients

 g11=[1+(1-u2)^2+u2^2]/(4u1), g12=(2u2-1)/2, g22=2u1.

At(1/4,1/3) it is [[14/9,-1/6],[-1/6,1/2]]. As u1 approaches0 one
coefficient diverges and the other vanishes despite the constant determinant.
The entire boundary edge u1=0 collapses to the simplex vertex(1,0,0).
The flat-square Laplacian of p1 is1/(4u1^(3/2)), equal to2 at this point;
the intrinsic flat-simplex Laplacian of the affine coordinate p1 is0.
Thus the actual probability-law bridge fails the uncorrected flat-heat
intertwiner. Transporting the full metric and domain, rather than its
Jacobian alone, gives the appropriate local operator comparison.

This is a map of moment observations. It is not a map Y->CP2, does not retain
angle tori or integer lattice gluing, and cannot erase b2(Y)=2 versus b2(CP2)=1.
The geometry lane notes CP2 is nonspin, while(P1)^2 is spin; consequently its
moment-Lagrangian unobstructedness theorem does not transfer through equality
of probability laws. Original poly attachments, marked Hodge periods, Floer
counts, and initialized history maps remain separate producers.

## 6. A whole-clock noncommuting ancilla trajectory and entropy ceiling

Use the actual previously constructed B=L(F570) tensor L-infinity(T3) receiver
with the wordlength-plus-flat-angular base H. This carrier is distinct from
the original variable-metric E81 receiver. For a reduced nontrivial word g,
write ell=|g| and w=lambda_g. On M2 tensor B put

 sigma=diag(s,t), s,t>0, s+t=2,
 rho(a)=[[s,a sqrt(st) w],[a sqrt(st) w*,t]], 0<|a|<1.

Normalized trace is tr2 tensor tau. The fixed conditional expectation onto
M2 erases w, so E rho=sigma. Positivity is exactly |a|<1. If s!=t and a!=0,
[rho,sigma]!=0. The WHOLE Gamma clock, not a pinching substitute, acts by
rho(a)->rho(a exp(-u Psi(ell))) because every offdiagonal coefficient is an
actual base eigenoperator and diagonal coefficients are fixed. The unitarily
conjugate scalar2x2 matrix has eigenvalues

 lambda_±=(s+t ± sqrt((s-t)^2+4a²st))/2.

Therefore D(rho(a)||sigma) equals
[lambda_+ log lambda_+ +lambda_- log lambda_- -s log s-t log t]/2.
Let Delta=sqrt((s-t)^2+4a²st). Direct differentiation gives

 dD/da = (a st/Delta) log(lambda_+/lambda_-),
 I(a) = Psi(ell) a² st/Delta log(lambda_+/lambda_-).

Both the finite entropy drop and its exact integrated production now come
from an actual full generator on this noncommuting family. Source2609.15902's
finite-defect/BKM hypotheses can be checked with rho<=(1+|a|)sigma, the same
faithful fixed reference, and no primitive scalarization of the whole algebra.
As a->0, D~a²st log(s/t)/(2(s-t)) and I/D->2Psi(ell), with continuous s=t
limit. Thus under the convention I>=cD, the optimal complete relative constant
on THIS receiver satisfies c<=2Psi(1). Under I>=2alpha D it says alpha<=Psi(1).
This is a new explicit variational ceiling, not an optimality proof. A lower
reset certificate and this ceiling need not coincide. Nielsen g1->g1g2 changes
Psi(1) toPsi(2), so the same marked trajectory also detects generator change.
No original E81, variable-metric, native state or full entropy-topology adapter
is thereby supplied.

## 7. Orthogonal surprise: finite observations can alias a whole Gamma mode

After the blind freeze, source2609.39171, hemisph_arxiv.tex lines520–542, was
read as an orthogonal unconverted sampling mechanism. It requires spherical
polynomials, a sufficiently small equal-area partition and a degree-dependent
oscillation bound. It does not certify arbitrary angular or free-word states.
The receiver-local circle test exposes the exact missing degree/mesh guard.
On N equally spaced circle points, f(theta)=cos(N theta) is identical to the
constant1, yet Haar mean(f)=0 and the whole flat Gamma semigroup sends it to
exp(-u Psi(N²)) f, whereas constants remain1. Consequently sampling followed
by any deterministic operator on the sampled vector cannot intertwine both
whole actions. Retaining the degree and using more than2d points restores
exact L2 Parseval quadrature for trigonometric polynomials of degree<=d;
this follows by summing the nonzero roots of unity, not by importing the
hemisphere theorem. Neither a fixed sample size nor a probability-law equality
supplies an all-frequency/native heat representation. The exact checks retain
N=8 and the repaired degree3,M=8 bound; the degree8 alias is rejected.

## 8. The new fractional observer guarantee cannot be cast as entropy convergence

On the actual uniform two-coordinate Dirichlet simplex identify p1 with[0,1].
For N>e, let a_N=1/log N and
rho_N=1-a_N+a_N N 1_[0,1/N]. This is a positive normalized density with
L1 distance2a_N(1-1/N)->0 from1. Its relative entropy is exactly

 D_N=(1/N)c_N log c_N+(1-1/N)(1-a_N)log(1-a_N),
 c_N=1-a_N+a_N N,

and D_N->1. Indeed c_N/N~1/log N and log c_N~log N; the outside term tends0.
Thus even TV/L1 convergence on this new fixed simplex receiver does not give
entropy convergence without uniform integrability. The weaker p=1/4 observer
certificate from the implemented marginal cannot meet source2609.18201's
separate endpoint and integrated-energy convergence hypotheses. This is a
new receiver-local falsifier, not a replay of its general warning. Unbounded
normal-state entropy and original E81 jump-energy equality stay open.

## 9. Damped Stein and source independence on the implemented finite law

For X=sum independent Gamma(a_i,b_i), its Laplace transform is
L(r)=product_i(b_i/(b_i+r))^(a_i), r>0. Differentiation gives
E[X exp(-rX)]=L(r) sum_i a_i/(b_i+r). This is the finite-atomic specialization
of source2609.24681's jump Stein operator, reconstructed directly. Its two
jump legs must be independent: with equal unit rates and r=1, a shared
exponential has E exp(-2E)=1/3, while independent legs give1/4. The new
primitive supplies each leg separately under its declared bitstream model.
The actual infinite-mean changed law cannot inherit the source's unrestricted
finite-first-moment theorem. However exp(-rx) and x exp(-rx) are bounded,
and for r=1 both have a valid1/4-Holder bound1, so the new marginal coupling
certificate applies to those two independently justified observers. General
selected inverse weights, unrestricted RKHS tests and native stochastic ports
remain separate questions. Exponential selection of the finite law changes
every b_i to b_i+c with normalization product(b_i/(b_i+c))^(a_i); it does
not establish a selector for the original infinite Thorin law.
