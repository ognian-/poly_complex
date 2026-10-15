# Theory414 analytic constructions and receiver boundaries

This is an advisory packet after the fresh frozen Theory414 blind pass.
The current literal questions were frozen in `prospective-questions-v1.json`
before the four actual current-atlas queries and constructor selection. The
closed Theory413 results are inputs, not new work. All calculations below
retain their exact receivers. There is no automatic promotion, native
registration, full-parent closure or claimed formal Lean proof.

## Effective entropy of the original continuous Gamma–GEM law

Retain the actual law, its continuous Gamma/Beta/exponential primitives,
alpha=u/2, b=3/4, truncation Z_n=G sum_(j<=n)P_j b/X_j², and limit Z.
Theory365 supplies dTV<=epsilon_n, where

    epsilon_n=B_TV (alpha/(alpha+p))^(n-1),
    B_TV=(c_alpha alpha/p)Gamma(p)Gamma(1-p)Gamma(1-2p)Gamma(1+2p),
    c_alpha=alpha^alpha exp(-alpha)/Gamma(alpha), 0<p<1/2.

Its completed arbitrary-normal-ancilla cb consequence stays completed. Here
we use the new consequence of combining this with the actual Theory413
uniform density and moment bounds. Let f,g be two probability densities on
(0,infinity), with integral f^(1+delta), integral g^(1+delta)<=B and
integral x^p f, integral x^p g<=M. Suppose ||f-g||_1<=epsilon<=1/2.
Put e=1/10, p=1/4, beta=p(1-e)-e=1/8, and

    C=M^(1-e)/(exp(1)e)*(p(1-e)/e-1)^(-e).

The weighted Holder mechanism in Bensaid 2609.19217v1, proof of Lemma xfg,
is reconstructed directly on these densities. In particular

    integral_(x>R,f<1) -f log f <= C R^(-beta).

This requires the actual fractional moment, not a false first moment or an
imported Schrodinger solution theorem. For phi(s)=s log s, remove the part
above K>=1 by replacing phi(s) by phi(min(s,K)). Its total error for each
density is at most

    2B/(exp(1)delta) K^(-delta/2),

because log s<=2 s^(delta/2)/(exp(1)delta), and s>K. On [0,R], also replace
values below h<=exp(-1) by phi(h). This error is at most R h log(1/h), and
the resulting function of s is Lipschitz with constant
L=max(|1+log h|,1+log K). Outside [0,R], the remaining positive part is at
most log(K) M R^(-p), and the negative part has the bound above. Therefore

    |H(f)-H(g)| <= epsilon L +2 R h log(1/h)
       +4B/(exp(1)delta) K^(-delta/2)
       +2C R^(-beta)+2 M log(K) R^(-p).                    (1)

The high-density error is counted once over the whole half-line; it is not
counted again in the spatial tail. Set

    R=epsilon^(-1/beta), K=epsilon^(-2/delta), h=epsilon/R.

Then h<=2^-9<exp(-1), R h=epsilon, K^(-delta/2)=epsilon,
R^(-beta)=epsilon, and R^(-p)=epsilon². Thus (1) is an explicit
O(epsilon log(1/epsilon)) bound with alpha-dependent constants.

The actual Gamma mixture constants are

    B=Gamma(q(alpha-1)+1)/(Gamma(alpha)^q q^(q(alpha-1)+1))
       *Gamma(1-delta)Gamma(alpha+1)/Gamma(alpha+1-delta)
       *b^(-delta)Gamma(1+2delta), q=1+delta,
    M=alpha Gamma(p)b^p Gamma(1-2p).

The service takes delta=alpha/[2(1+alpha)]; the key integrability expression
alpha(1+delta)-delta=alpha(1+3alpha)/[2(1+alpha)] is positive. It uses
**epsilon=2 epsilon_n**, a density L1 bound, not probability-TV. Its public
requests specify u and n only, so callers cannot invent smaller B,M or a
normalizer. Three changed actual-law cases pass, including u=1/4,n=100 with
entropy error below 2.181e-44, and u=5,n=1000. Small n can be refused when
the finite epsilon bound exceeds1/2. Canonical rational, size and boolean
guards are checked. This is a separately callable checker, not a sampler.

For the actual Gamma selected density w_a f/A, any a>0, the same argument
works once a separately certified lower bound ell<=A_n,A is supplied:
B becomes B ell^(-q), M becomes M/ell and the selected density L1 bound is
at most4 epsilon_n/ell. This selected assertion is a written guarded
consequence, not an additional public service input. No arbitrary infinite
quantum entropy or discrete Shannon convergence follows.

## Exact Gamma–Haar smoothing threshold and the coupled counterexample

On the actual binary diagonal, E_n is cylinder averaging and D_n=E_n-E_(n-1).
The quarter-metric Laplacian has eigenvalue16^n on D_n and multiplicity
2^(n-1). For the actual clock, the completed exact asymptotic is

    beta_n=Psi(16^n)=n log4+c0+r_n,
    c0=log(3/4)/2+EulerGamma, 0<=r_n<=4/(3*16^n).

The diagonal heat kernel is

    K_t=1+sum_(n>=1)2^(n-1)exp(-t beta_n).

For f_N=2^N 1_[0^N], positivity and the cylinder spectral expansion give
T_t f_N(x)=1+sum_(n=1)^N2^(n-1)exp(-t beta_n) for x in [0^N]. These partial
sums diverge when t<=1/2. For t>1/2 the kernel series converges absolutely
uniformly, since the pointwise D_n kernels are bounded by2^(n-1), and

    ||T_t||_(L1->Linfinity)
      <=1+exp(-t c0)16^(-t/2)/(1-2*16^(-t/2)).

The reverse bound from f_N proves the exact threshold on this classical
diagonal. No full noncommutative ultracontractivity theorem is asserted.

A single finite-entropy state defeats automatic bounded-relative-density
regularization at a positive time. Take t=1/4, q=2^(-1/4),

    f=sum_(N>=1)(1-q)q^(N-1) f_N.

This is a normal probability density. Convexity of entropy, first for finite
mixtures and then by lower semicontinuity, gives
Ent(f)<=sum_N(1-q)q^(N-1)N log2=log2/(1-q)<infinity.
On each cylinder [0^M], retain the first M nonnegative summands in T_t f.
The upper bound beta_n<=n log4+c0+1/12 gives a lower bound on exp(-t beta_n)
and implies growth ratio
q*2^(1-2t)=2^(1/4)>1, so these lower bounds diverge with M. Every cylinder
has positive measure: the output is **essentially** unbounded, not merely
infinite at one null point.

The actual head is G=(5/2)I-E_A-(3/2)E_B, where E_A averages the40/41
partition and E_B averages the three residue classes, both with the exact
faithful pi weights. Its previously declared Theory410 matrix-unit extension
is Q(A)={diag(G_ii),A}/2-sum_(i!=j)q_ij E_ij A E_ji with q_ij=-G_ij.
On every diagonal basis matrix its output is diagonal, with column G[:,j].
Exact checks in `qms-diagonal-output-v1.json` establish this for all81
columns, pi G=0, G1=0, detailed balance and positivity of all two-jump
coefficients. Consequently the actual coherent head preserves the classical
diagonal, and its predual acts on pi-relative diagonal densities by the
same reversible Markov semigroup. This is the specified head, not an
arbitrary quantum Hamiltonian or the different killed-L81 generator.

The actual Theory412 coupling has jumps D tensor X_n, D=diag(2 on40,
1 on41), with weights2^-n. On that invariant diagonal it acts as

    V F(i,z)=D_i² sum_n 2^-n(F(i,z xor e_n)-F(i,z)).

It therefore has a scalar positive Markov interpretation and has
total flip rate D_i² sum2^-n<=4. The positive Dyson/Feynman–Kac expansion
retaining paths with no additional bit flip gives

    T_t^coupled(pi tensor f)>=exp(-4t) pi tensor T_t^Gamma f.

The head motion can change D_i along a path, but its integrated killing is
still at most4t. Gamma tail motion is independent in this no-extra-flip
term. This proves that the same finite-entropy initial state stays unbounded
at t=1/4 after the genuinely nonproduct summable coupling. It disproves the
proposed automatic entry of every finite-entropy state into the earlier
bounded order interval at every positive time. It does not disprove entropy
contraction, the regular-orbit chain rule, or a direct Orlicz/energy production
theorem. Those stronger arbitrary-state obligations remain pending.

The next regularization probe has a concrete input. Every bit translation
preserves the first-k-bit sigma algebra and product measure, hence commutes
with E_k and every Gamma spectral projection. Exact finite matrices through
five bits check this identity in `qms-diagonal-output-v1.json`; the argument
proves it at all levels. Thus Gamma smoothing commutes with the head/flip
part even though G does not commute with D². The Gamma kernel also has the
positive constant contribution 1-exp(-t beta_1). Together with its upper
bound for t>1/2 and the irreducible finite head, these are the operands for
an eventual coupled classical order interval and delayed production theorem.
That further theorem, especially its domain and fully quantum/ancillary
variants, is a successor question, not a claimed consequence of a quantum
anticommutator inequality.

## Actual retained M81 labels on the 324-edge cable

Read the literal 324 by81 boundary matrix from the original marked comparison.
Each row has one -1 and one +1; every vertex has exactly four outgoing and
four incoming edges. Order each outgoing fiber by the original edge index.
For edge j, retain length ell_j=(1+(j mod3)/5)^(-2). The explicit unitary is

    U:directsum_j L2(0,ell_j) -> C81 tensor C4 tensor L2(0,1),
    (Uf)_(a,k)(x)=sqrt(ell_j)f_j(ell_j x), j=fiber[a][k].

This gives actual matrix units pi(E_ab)=U^-1(E_ab tensor I tensor I)U,
with literal puncture labels and a declared slot choice. It is no longer
only an abstract Hilbert-space dimension identification. On raw quartic
bubbles phi_j(s)=s²(ell_j-s)², the coefficient from edge b to edge a is
sqrt(G_b/G_a), G_j=ell_j^9/630. The exact tests verify multiplication and
norm preservation for changed triples including labels0,42,80. All bubbles
and first derivatives vanish at endpoints, so their324-dimensional subspace
is invariant and remains in D(Hplus). Its orthogonal complement is invariant
as well. The completed hidden detail with zero bubble coefficient and mean
3/10 transports to another fiber with a nonzero rescaled mean. Its initial
forcing cannot be discarded in the memory equation.

Full operator-domain invariance fails. The constant edge function1 has all
signed vertex fluxes zero and all derivatives zero, hence lies in the actual
D(Hplus). Its image under pi(E_00) is1 on the four outgoing edges of vertex0
and0 elsewhere. Its vertex0 flux is -4, while every derivative stays zero.
It fails the boundary equation -f'(0)=v_start. Thus this actual representation
preserves the finite bubble domain and the H1 form domain (finite edge
rescaling), but does not preserve all D(Hplus) or commute with original Hplus.
This is independent of the earlier degree-zero atomic cut obstruction and
bad full-tail modular eigenvector. A full prescribed geometric PF state,
regular extension-state tail, original source action and physical clock are
still separate comparisons.

## Positive ordinary Witt forms and the lost base differential

Let A=F3[x], B=F3[t], x=t^(3^n), and B1=F3[t,d]/d^(3^n), the actual first
Cech algebra. In the ordinary de Rham–Witt complex the functorial cochain
eta01=d[t1]-d[t0] is an actual positive-degree form, and its additive Cech
identity telescopes. It is a coboundary, not a new cohomology class. The
standard identity F d[t]=[t]²d[t] gives, after restriction to W1,

    F eta01=(t+d)² d(t+d)-t²dt
            =d(t²d+td²)+d² dd.                          (2)

The first summand is the derivative of the previously computed nonlinear
Witt carry. The second is nonexact in B1: the dd coefficient of the derivative
of any polynomial cannot contain d², since differentiation of d³ is zero
in characteristic3. This remains true with arbitrary polynomial coefficients
in t; the code checks the entire d-derivative matrix at root levels1,2,3.
Likewise t²dt is the nonzero first Cartier class in F3[t]. Merely applying d
to the first Witt coordinate would miss (2).

The original positive direction dx is killed by ordinary root pullback:
d(t^(3^n))=0. Its actual missing derived operand is explicit. The relative
cotangent complex of B=A[t]/(t^(3^n)-x) is

    L_(B/A)=[B e -> B dt], differential0, degrees[-1,0].

In the transitivity triangle, e maps to -dx in B tensor_A Omega_A1.
Thus a degree-zero/ordinary pullback alone cannot carry the original base
one-form; the relation generator in degree-1 is necessary. This is a
receiver-local implementation of the distinction underlying the BMS2
derived Nygaard/conjugate comparison. Finite B is not semiperfect, and B1
is nonreduced. They cannot be renamed as BMS's quasiregular-semiperfect
receiver. Full ordinary Witt presentations, perfected cover totalization,
actual AS3 integral rank6 F,V/polarization and solid tensor-limit arrows
remain open; smooth CM valuation operands do not fill them.

## A larger actual AF compression with exact overlap

Starting from the completed five stage3 prefix projections in one endpoint
block, adjoin a second actual prefix of grade0. The six actual matrix units
give q6Mq6 isomorphic to M6(R). Its compressed grade expectation is block
pinching with block sizes(1,1,2,1,1), hence range R+R+M2(R)+R+R. Restricting
to q5 gives the old matrix-unit map exactly. Conditioning the six unequal PF
weights on the first five gives precisely the previous five weights. The
new retained offdiagonal grade0 matrix unit is an actual additional operand;
this is not an assertion about every original45 corner.

The source Suzuki2610.01460 also gives a sharper action guard. An action on
a compact Cantor diagonal that preserves the declared PF state preserves a
probability measure. A topologically amenable action with an invariant
probability makes the acting group amenable: integrate its approximately
equivariant probability-valued functions against the invariant probability,
then take a weak-star cluster invariant mean. F2 is nonamenable. Therefore
an action preserving both this diagonal and PF state cannot be the source's
amenable F2 action. One of those identifications must change. This does not
exclude arbitrary F2 actions or non-state-preserving amenable actions. The
range still has center C5, so neither compression is a Jones subfactor.

## Fixed Eplus exact differential reduction as a compiler operand

The mirrored elliptic-exactness paper2609.16444v1 distinguishes global
elliptic primitives from quasiperiodic ones, and realizes H1dR by second-kind
differentials modulo exact meromorphic forms. On the **actual** fixed Eplus
use V²=Q(U)=(4/3)U³+9U²-6U+1, omega=dU/V, eta=U dU/V. The completed
residue cup(omega,eta)=3 proves their independence. Every polynomial
P(U)omega has zero residues: in the local parameter U=z^-2 at infinity its
powers have even Laurent exponents, so there is no z^-1 dz term.

For n>=0,

    d(U^n V)=[(4n/3+2)U^(n+2)+9(n+1)U^(n+1)
                     -(6n+3)U^n+nU^(n-1)]omega.        (3)

The leading coefficient never vanishes over Q. Repeated degree reduction
therefore gives a unique pair a,b and a displayed polynomial R with

    P(U)omega=a omega+b eta+d(R(U)V).

The exact polynomial identity is checked independently. The form is globally
meromorphically exact iff a=b=0, by the nonzero de Rham cup. The primitive in
that case is R(U)V. In particular U²omega=(3/2)omega-(9/2)eta+(1/2)dV;
(-3+9U+2U²)omega=dV. Changed degree5 requests and independently generated
exact derivatives through primitive degree20 pass. The bounded public
contract accepts canonical rational coefficients through degree64 and rejects
wrong curves, booleans, noncanonical fractions and oversized inputs. This
constructs exact period constraints before numerical evaluation; the two
completed Eplus periods and the actual degree8 pullback/2-by20 marking
transport a,b exactly. It does not identify original134/Work2 cochains,
construct cycle ideals, solve arbitrary rational-pole forms, or replace the
original nonmatching CM target by Eplus.

## Observer overlap, higher normalizer and NPT population directions

For the actual four k2 Laplace observers, retain the reviewed Jacobian
inverse norm N<16623 and entry Hessian H<=200000 on the radius1/4 cube in
(A,B,k,r)=(logalpha,logb+gamma r,k,r). Move only k by6e-12. Each Jacobian
entry changes by at most H*6e-12, so its preconditioned infinity norm changes
by at most q0=4NH*6e-12<1. The changed-center inverse norm is <=N/(1-q0).
A local radius8e-12 has 16H*N/(1-q0)*8e-12<1/2. The same contraction proof
therefore gives a new inverse chart with an explicit nonempty overlap and
inverse Lipschitz constant2N/(1-q0). A naive interval determinant wraps zero;
the Neumann norm certificate supplies invertibility, and that failed
interval criterion is not hidden. Observer pullback metric JtJ is not an
actual density Fisher metric without the missing score-L2 comparison.

The previous all-order original-clock Bell remainder is now implemented at
orders3 and4, with a separate request schema, u>=1/512 and unchanged
bounded absolute-error/work guards. The four-term subtraction supplies
actual positive enclosures at u=1/256,a=1 and u=1/128,a=3/2, below the previous
u>=1/64 domain. For order p, the omitted tail is

 K mu_(p+1)/[(p+1)! pi]
 [T^(-u/2-p-1)/(u/2+p+1)+T^(-u/2-a-p-1)/(u/2+a+p+1)].

All branch and Gamma conventions are inherited exactly; the actual new
implementation is checked against Z_1(u)=1-exp(-u Psi(1)). Exact rational
interval endpoints are authoritative: short Arb display strings can widen
upon reparsing and are only display metadata. Old services are unchanged;
valid requests can still be refused and no unbounded adaptive guarantee is
made.

At the actual413 six-angle-descended NPT state, change relative masses of
its six 2-by2 blocks, retaining every other1-by1 block in the full54-state
carrier. For each of five independent directions, add delta A/Tr(A) to one
block and subtract delta B/Tr(B) from the reference block. Total trace is
exactly preserved. The directional logarithmic derivative on each scaled
block is the corresponding scalar multiple of I. Differentiate both states'
reset-coupled production, including the cross terms, and the entropy
quotient. All five gradients are nonzero; a rational step of magnitude1e-7
against each sign gives certified strict descent, positive blocks and an
exact negative partial-transpose minor. This supplies five additional
stationarity failures. It is not a global optimum or complete54-state
stationary classification, and it does not infer a physical metric.

## Other changed producers and broad predicates

The integral peer's complete r^(3/2)y² pressure-curl substitution is now an
input: the stationary b=-1/2 radial branch is obstructed after its lower
c equation, while irrational b modes and time dependence survive. This is
stronger than checking only the leading cancellation; it is not unrestricted
PDE impossibility or a replacement physical clock. Its actual machine
multiplication and rational bit-rejection sampler preserve explicit machine
and primitive semantics; neither supplies an atomless law by a finite
stopping digital output. Its next Work2 branch and compact cochain/cup
comparison are distinct from the elliptic de Rham exactness checker above.
The root's actual divisor functions and the geometry peer's quotient/current
operands are consumed with their literal receiver guards in the per-test,
source and discovery tables. None is promoted by proximity or agreement.
Every inherited broad completion predicate remains pending unless root
separately adjudicates a literal completion. The exact recovered365 TV/cb
predicates are completed inputs with zero new proof credit.
