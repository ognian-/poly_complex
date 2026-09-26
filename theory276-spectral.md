# Theory276 — root incidence changes the trace-spectral dimension

Status: main mathematical derivation, subject to independent review. The
Dyson integral is classical source input, not a discovery or reproving claim.
The contribution here is its explicit native group-chain/Fox-H/finite-cover
receiver, its residuals, and the comparison with Theory275's independent
factors. `automatic_promotions=0`.

## 1. An actual two-term group-chain receiver

Fix an integer k>=2, Gamma=Z^(k-1), Haar-normalized group trace, and characters
z_0=1,z_1,...,z_(k-1) forming coordinates on its dual torus. Put

    d_k = product_(0<=i<j<k) (1-z_j/z_i) in Z[Gamma],
    C: ell²(Gamma) --d_k--> ell²(Gamma), in degrees 1 and 0,
    Delta_k=d_k* d_k,  Lambda_k=product_(i<j)|z_i-z_j|².

This is not the full cellular complex of a (k-1)-torus. Both chain modules
have von Neumann dimension 1. All zero sets have Haar measure zero, so both
reduced Betti numbers vanish. The range is dense but nonclosed: Lambda takes
arbitrarily small positive values on sets of positive measure. Consequently
unreduced degree-zero homology must not be erased by the reduced statement.

For k=3 substitute z_1=u,z_2=uv, a unimodular change of torus coordinates.
Then d_3=(1-u)(1-v)(1-uv). This is the exact planned A_2 experiment, not
a new unrelated model. Its three factors are jointly dependent, although
every pair is independent: each pair of u,v,uv is a unimodular torus
coordinate system. Pairwise independence does not justify multiplying three
Mellin laws. This wording corrects the initial draft after skeptical review.

## 2. Classical source and exact Mellin receiver

Forrester–Warnaar, *The importance of the Selberg integral*,
[arXiv:0710.3981v1](https://arxiv.org/pdf/0710.3981v1), equations (1.10),
(1.12), and (1.17)–(1.18), gives the normalized circular Dyson integral
Gamma(1+k gamma)/Gamma(1+gamma)^k, valid for Re gamma>-1/k. Equation (1.13)
is its integral-moment constant-term identity. These displayed formulas and
their stated domain are the source-authorized input; the full historical
proof is not re-audited here. Source inspected via the pinned v1 URL.

Introduce k independent circle coordinates w_i and divide all by w_0. Haar
invariance identifies the quotient variables with our k-1 independent z_i,
while every pairwise difference modulus is unchanged. Thus, in THIS receiver,

    Z_k(s)=tau(Delta_k^(-s))=Gamma(1-ks)/Gamma(1-s)^k,
    Re s<1/k.                                               (1)

Integrability at the boundary is strict: a full collision of k points has
k-1 relative dimensions and vanishing order k(k-1), giving threshold1/k.
Partial collisions of m<k points impose only Re s<1/m. The supplied Dyson
domain establishes sufficiency globally, including simultaneous clusters.

For h_k(t)=tau exp(-t Delta_k), Tonelli followed by holomorphic continuation
on the absolutely convergent strip yields

    Mellin(h_k)(s)=Gamma(s)Gamma(1-ks)/Gamma(1-s)^k,
    0<Re s<1/k.                                             (2)

This is an actual scaled gamma packet, not an assumed product of k(k-1)/2
independent circle factors. With our Fox-H convention
Theta(s)=prod Gamma(b_j+B_js) prod Gamma(1-a_i-A_is)
divided by prod Gamma(1-b_j-B_js) prod Gamma(a_i+A_is),
one packet is p=1,q=k+1,m=n=1, a=(0,k), b_1=(0,1), and k
denominator b_j=(0,1). Its vertical contour has 0<c<1/k, t>0 and real Log t.
Then H(t)=h_k(t). Numerator pole families are separated; coincident positive
integer poles are canceled by denominator zeros, not retained as false poles.
No contour continuation, complex branch or other gamma slope is implicit.

## 3. A positive beta factorization despite dependent roots

Gauss multiplication applied to (1) gives

    Z_k(s)=k^(-ks) product_(j=1)^(k-1)
                 Gamma(j/k-s)/(Gamma(j/k)Gamma(1-s)).       (3)

Hence the positive spectral law equals the distribution of

    k^k product_(j=1)^(k-1) X_j,
    independent X_j ~ Beta(j/k,1-j/k).                     (4)

One rigorous route to equality is integer moments from (1), the elementary
beta moment formula, and compact-support moment uniqueness. The spectrum is
in [0,k^k]: the Vandermonde determinant has columns of norm sqrt(k), so
Hadamard bounds its modulus squared by k^k. Equally spaced k points attain
the bound. The beta product is in the same interval. Thus (4) is equality
of probability laws, not an invented independent factorization of the
original group operator and not an isomorphism of chain complexes.

For A_2 the law is 27XY with X~Beta(1/3,2/3), Y~Beta(2/3,1/3).
Dependence has become unequal beta exponents. In contrast, Theory275's
three independent roots have three identical square-root singularities.

## 4. Low frequencies, heat and determinant

The first Mellin pole in (2) is simple at alpha=1/k. Vertical Stirling
estimates have exponential factor exp(-pi|Im s|/2), uniformly on closed
vertical strips avoiding poles. Thus shift the inverse Mellin line to any
d in (1/k,2/k), giving the right-shift minus-residue contribution

    h_k(t) ~ A_k t^(-1/k),
    A_k=Gamma(1/k)/(k Gamma(1-1/k)^k).                       (5)

The remainder is O(t^(-d)); for k=2 the next candidate pole at1 is canceled,
but the chosen strip still suffices. No logarithm multiplies the leading
term. A direct probability check uses the unique smallest beta exponent
X_1 in (4): all remaining factors have a finite negative alpha moment.
Condition on their product and apply the beta CDF asymptotic (dominated
convergence follows from its global bound F_X(x)<=const*x^alpha). It yields

    N_k(lambda) ~ lambda^(1/k)/Gamma(1-1/k)^k.               (6)

Consequently the convention NS=2 lim log N/log lambda gives NS=2/k.
This real spectral exponent is neither chain degree nor von Neumann module
dimension. RDIC must preserve all three coordinates.

Every primitive character z_j/z_i has the one-circle Haar distribution.
Its log Laplacian is integrable with integral zero. Summing these finitely
many logs therefore gives tau(log Delta_k)=0 and FKdet(Delta_k)=1.
Independence is unnecessary for this log-moment calculation. Determinant
and reduced Betti numbers alone lose the root-incidence distinction.

## 5. Independent A_2 reconstruction of the leading constant

Near the unique triple intersection theta=phi=0,
Lambda_3~theta² phi²(theta+phi)². The homogeneous integral is

    I=int_R² exp[-x² y²(x+y)²] dxdy
     =Gamma(1/3)^3/Gamma(2/3).

To see it, set y=vx (the omitted x=0 is null). Integration over x gives
Gamma(1/3)/3 times |v(v+1)|^(-2/3). Each of the three intervals separated
by -1,0 contributes B(1/3,1/3). This integral is finite, justifying dominated
convergence under the t^(-1/6) rescaling: on a small chart, sin factors are
uniformly comparable with their linear forms. Outside the chart, zero
curves are smooth, pairwise disjoint, and give O(t^(-1/2)). Therefore

    h_3(t)~Gamma(1/3)^3/(4 pi² Gamma(2/3)) * t^(-1/3).

Euler reflection shows that this is exactly A_3 in (5). This local proof
does not invoke the Dyson evaluation and independently checks the exponent,
normalization, absence of a leading log, and residue sign.

## 6. Exact finite-cover formulas

For Gamma_N=(Z/N)^(k-1), N>=2, use the same integral boundary. Its nonzero
Fourier eigenvalues are the ordered k-tuples of DISTINCT Nth roots with
z_0=1. Thus rank r_(N,k)=(N-1)_(k-1), with value0 when N<k, and

    nullity=N^(k-1)-r_(N,k).

When N>=k, fix any one root pair and any nontrivial ratio. There are exactly
(N-2)_(k-2) completions to such an ordered tuple. This also holds for a pair
not meeting the anchored point: there are N-2 choices for its first point,
then (N-3)_(k-3) choices for the others. The product over all nontrivial
ratios of |1-z|² is N². Consequently

    pdet Delta_(N,k)=(N²)^[binom(k,2)(N-2)_(k-2)].           (7)

For N<k the positive spectrum is empty and pdet=1. Ordinary determinant is
zero in EVERY case. Normalized nullity tends to0 and normalized log pdet
tends to0 for fixed k; both agree with the infinite reduced trace results.
This explicit tower does not authorize a general determinant approximation
theorem. k must remain fixed in the stated limit.

For k=3 these specialize to nullity3N-2 and pdet=N^[6(N-2)] for N>=3,
with rank0 at N=2. For every m>=0 the infinite exact trace moment is

    tau Delta_k^m=(km)!/(m!)^k.                             (8)

Coordinate support of the mth power is within [-m(k-1),m(k-1)]^(k-1), so
finite trace equals (8) whenever N>m(k-1). This is a sufficient alias guard,
not a claim that the bound is sharp. Moment0 is1 also on the zero operator.

## 7. Hostile projections and lineage reach

The three independent factors and the dependent A_2 packet have equal
chain degrees, module trace ranks(1,1), zero reduced Betti numbers and
FKdet1. Yet their moment1 is8 versus6, low-frequency exponent1/2 versus1/3,
and leading log multiplicity2 versus0. Dropping factor incidence is lossy.
For A_2 at N=3, finite rank2 and pdet729 provide an exact native check.
Erasing finite kernels before choosing determinant versus pdet is invalid.

We now have actual adapters among a group-chain complex, root-factor
incidence, positive trace spectral law, unequal-beta factorization and a
scaled Fox-H heat packet. This strengthens Coxeter/poly/factorization,
spectral/RDIC and finite-cover lines. It supplies no nonabelian building
map, subfactor standard-invariant equivalence, Kähler/Hodge cycle or new
prime-asymptotic theorem. Spectral equality alone never licenses those maps.
All formulas using Dyson retain that classical source boundary; independent
finite computations check the native receiver rather than reprove analysis.

## 8. Successor

Probe other root systems or incomplete root arrangements only with their
actual lattice, multiplicities and collision strata specified. Unequal
weights may select different strata; repeated roots may create logarithms.
A root-incidence-to-pole constructor is promising, but not inferred solely
from the A-family closed formula. A mixed multiscale search should preserve
this construction and its beta-law alternative as separate useful routes.
