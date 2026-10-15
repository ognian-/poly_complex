# Theory417 analytic receiver-local derivations

This packet is advisory until root adjudication. It preserves the original
receivers and distinguishes exact computations, interval certificates, source
imports and written arguments. There are no native grammar admissions here.
The previous results are inputs; their scripts are consumed only where a new
construction needs an actual operand.

## Continuous positivity of the original bidomain heat

Let B be the exact original rational 81 by 81 matrix from Theory415. The
completed variational comparison gives 0<=B<=12I. Set C=12I-B and
p_N(t)=sum_(k=0)^N C^k t^k/k!, N=40. For a<=t<=b, b=1/5, the omitted
unscaled operator norm is bounded by

    R_N(b)=(12b)^(N+1)/(N+1)! / (1-12b/(N+2)).

Write t=a+(b-a)s, a=1/10. The implementation converts every entry of p_N
from powers of s to its degree40 Bernstein coefficients. All these
coefficients, minus R_N(b), have strictly positive outward lower bounds.
The Bernstein basis is nonnegative and sums to1. Multiplication by
exp(-12t)>=exp(-12b) proves every heat entry is strictly positive throughout
the whole interval[1/10,1/5]. This is one interval certificate, not a plot.

For every real t>=1/10 choose n>=0 and s in[1/10,1/5) with t=n/10+s.
The semigroup identity writes exp(-tB)=exp(-B/10)^n exp(-sB), a product of
positive stochastic matrices. Thus positivity holds for all such real times.
The inherited negative entry at1/20 remains a lower obstruction to immediate
positivity. The sharp onset, a positive coordinate generator at0 and the
original physical clock are not supplied.

A stronger state/clock comparison is now exact. Form the actual faithful
40/41 head G=(5/2)I-E_A-(3/2)E_B over Q(sqrt1609). The exact characteristic
polynomials of B and G have gcd x. Both are diagonalizable in their reversible
inner products and each has a one-dimensional zero eigenspace. Consequently
BJ=JG implies rankJ<=1. A unital such map is uniquely J=1*pi, where pi is
G's stationary row vector. In the reverse direction it is the uniform mean.
These positive reset maps preserve the requested states but discard every
nonconstant label. Hence a same-time, information-preserving linear clock
intertwiner between these exact generators does not exist. Rescaling time,
changing a generator, or asking for a weaker comparison requires a new test.

## Normal ancillary algebras and finite-window entropy

The fixed normal semigroup T on M=M81 tensor the hyperfinite tracial tail
already has a verified normal completely positive floor
T_tau>=cp epsilon_tau Pi, Pi(x)=nu(x)1. Here

    epsilon_tau=(1-exp(-tau(log4+c0))) exp(-tau(dmax+4)) tau² m/2,

with actual m,dmax pinned from the two-jump calculation and
c0=log(3/4)/2+EulerGamma. These are consumed operands.

A fresh primary source, Hiai arXiv:1805.02050v1, Theorem4.1(ii),(iv), supplies
joint convexity and data processing of Araki relative entropy for normal
functionals and normal unital Schwarz maps. Its exact PDF and reading anchor
are pinned. This is the standard relative entropy, not maximal f-divergence.

For an arbitrary von Neumann algebra N, spatially tensor the normal CP
residual R=(T_tau-epsilon_tau Pi)/(1-epsilon_tau) with id_N. It remains
normal UCP. For a normal state rho put sigma=nu tensor rho_N. Then
(Pi tensor id)_*rho=sigma and (R tensor id)_*sigma=sigma. Joint convexity
followed by data processing proves

    D((T_tau tensor id)_*rho || sigma)
      <=(1-epsilon_tau) D(rho||sigma).

No finite-dimensional or hyperfinite approximation of N is necessary.
Iteration and monotonicity on the leftover time yield

    D(rho_t||sigma)<= (1-epsilon_tau)^floor(t/tau) D(rho||sigma).

The evaluator provides outward rates for changed windows and rejects singular
states, an unspecified algebraic tensor product, zero windows and replacement
of the actual generator by killed L81. This advances the arbitrary normal
ancillary integrated statement. It does not differentiate an O(t³) floor into
an instantaneous MLSI constant. Entropy-production domains, the general
conditional chain-rule comparison and optimal constants remain pending.

## New selected Mellin evaluations beyond the diagonal q=a

Retain the actual original Thorin Laplace transform L_u(r)=exp(-u Psi(r)).
The Gamma/Tonelli mechanism from2609.22952v1 is applied to this law, without
substituting the source's stable law. Let q=a+b with b a positive integer.
Changing variables r=s+t in the positive double integral gives

    N_(a,b)=1/(Gamma(a)Gamma(b)) integral_0^infinity L_u(r) h_(a,b)(r) dr,
    h_(a,b)(r)=integral_0^min(1,r) s^(a-1)(r-s)^(b-1) ds.

For r<=1, h/(Gamma(a)Gamma(b))=r^(q-1)/Gamma(q). For r>=1,

    h(r)=sum_(j=0)^(b-1) (-1)^j binomial(b-1,j) r^(b-1-j)/(a+j).

This reduces the earlier unexecuted double integral to two one-dimensional
integrals and a polynomial tail. Set m=u/2, beta=3/4 and
K=beta^(-m)exp(-u EulerGamma). The actual positive integral representation
of Psi gives

    0 <= K r^(-m)-L_u(r) <= K u/beta r^(-m-1).

Indeed Psi(r)=m/u log(beta r)+EulerGamma+
(1/2)E log(1+Y²/(beta r)), Y~Exp(1), and the correction lies between0 and
1/(beta r). Since h(r)<=r^(b-1)/a, subtracting the exact leading tail from
T to infinity leaves absolute error at most

    K u/beta T^(b-m-1)/(a(m+1-b)Gamma(a)Gamma(b)).

The near-zero omission is at most eps^q/(q Gamma(q)). The exact leading tail
is integrated term by term. Outward quadrature and a strictly positive actual
selection normalizer then enclose N_(a,b)/E P(a,Z).

The new implementation executes b=1,2,3 at (u,a)=(4,1),(6,3/2),(8,5/2).
The exact guard is m>b, equivalently q<a+u/2; the boundary and beyond diverge
by the same positive asymptotic. These are genuine q>a evaluations, while
noninteger offsets, complex Mellin, general arbitrary-precision evaluation
and density/score reconstruction remain open. Mixture posterior weights still
require their same-law normalizers.

## A larger original observation inverse

The direct interval-parameter quadrature experiment at radii1e-7 and1e-6
returned overwide Jacobian enclosures and is retained as a failed bounded
route. It did not certify those boxes. An independent analytic estimate
succeeds instead.

Write the original four log-Laplace observables as

    F_s=-alpha/Gamma(k) integral_0^infinity y^(k-1)e^-y
          log(1+b s y^-r)dy,

at s=1/4,1/2,1,2, with alpha=(5/2)exp(x0),
b=(3/4)exp(x1-gamma*x3), k=2+x2, r=2+x3. On the outer parameter box
||x||infty<=1/100, alpha<3, k,r in[3/2,5/2], bs<8/5. Also
Gamma(k)^(-1)<8, |digamma(k)|<1 and trigamma(k)<2. The Gamma bound follows
by integrating on[0,1]; the digamma bounds follow by monotonicity between1
and3; the trigamma series is bounded by1/k²+1/k.

Put l=|log y| and h=log(1+bsy^-r). Every second parameter derivative of the
integrand, after removing alpha times the Gamma density, is bounded in
absolute value by ((l+1)²+2)h. This uses
A/(1+A)<=log(1+A) and A/(1+A)²<=A/(1+A), with A=bsy^-r.
For y<1, h<=1+3l, so integrating the polynomial envelope gives3152/9.
For y>=1, h<=2y^-3/2, the density without alpha is at most8y^3/2e^-y,
and ((log y+1)²+2)<=2y+4. The large-y contribution is at most288.
Thus every Hessian entry is bounded by5744/9<640.

Using the actual J0 and ||J0^-1||infty<16623, the preconditioned contraction
constant on radius r0 is q=16*16623*640*r0. At r0=1/250000000, q<1.
The radius is400 times the previous certified parameter radius. Every
observation satisfying ||J0^-1(y-F0)||infty<(1-q)r0 has a unique inverse in
that box; the residual gives the usual error bound divided by1-q.
Changed observations with parameter displacements1e-10 are tested separately,
well outside the old1e-11 box. This remains a local observation-only inverse,
not global81-chart coverage or the actual density Fisher/RKHS comparison.

## Noninteger Gamma-GEM prefix reconstruction and source control

The finite-GEM checker now uses arbitrary admitted rational alpha=u/2,
including alpha=3/2 and5/4. For a retained uniform prefix interval I_G,
monotonicity of the exact Gamma CDF supplies an outward inverse bracket
for G~Gamma(alpha,1). Each quantile endpoint is bracketed by64 rational
bisections, with an explicit finite budget and refusal if a comparison is
undecided. For the other independent uniforms set

    V_i=1-U_i^(1/alpha), X_i=-log W_i,
    Z_n=G sum_(i<n) V_i product_(j<i)(1-V_j) (3/4)/X_i².

Outward interval powers and logarithms enclose the actual finite Z_n.
A separate selection prefix is compared against P(a,Z_n), giving ACCEPT,
REJECT or NEEDS_MORE_BITS. Changed noninteger Gamma/selection shapes and a
consistent longer prefix are executed; the longer interval nests in the
first. Boundary and short prefixes and a claimed deterministic-iid receiver
are rejected. This adds an actual noninteger Gamma quantile operand to the
previous alpha1 prefix observer.

A deterministic prefix certifies containment, not a sampling law. Under the
external independent fair infinite-bit premise the quantile and inverse
transforms have the specified laws. The fresh integral lane supplies an
actual44-instruction normalized source program for the capped first-one
allocator, executed through all seven OAI recorder rules. Its conditional
fresh-bit law can feed this interface, but its two-bit outputs alone do not
supply all indefinitely refining independent real names. Repeated requests
must remain predictable and fair to every named stream. Unbounded marks
(3/4)/X_i² also mean the residual stick alone does not control Z-Z_n; the
completed fractional-moment/TV tail producer is still necessary.

## Quantum coherence retained by the AF carrier

At actual stage3 in each of the nine phases, choose a retained q prefix i
and a discarded q-perpendicular prefix j at the same endpoint and same
grade. These are actual matrix units of the existing AF algebra. Starting
from its PF diagonal density sigma, insert offdiagonal entries
sqrt(sigma_i sigma_j)/2. The two-by-two determinant is3sigma_i sigma_j/4>0;
the state remains positive and has the same diagonal and trace.

The original grade expectation fixes this state because both prefixes have
the same grade. Pinching by q and its complement returns exactly sigma.
The computed relative entropy loss is strictly positive in all nine phases.
Therefore even retaining both conditional corner states, their masses,
phase and grade misses cross-corner coherence. This is a concrete Fold/AF
comparison: classical branch memory is insufficient for the quantum receiver.
The source2609.15902 conditional relative-entropy chain identity applies to
this actual finite-stage pinching. No unital original whole-to-corner
expectation or source-action/physical-clock map follows.

The actual M27 directsum M27 NPT state is also advanced. Starting from the
completed416 state, recompute the entire trace-constrained1457-dimensional
first variation before each of three steps. Exact positive blocks and
negative partial-transpose determinants survive, and outward entropy/
production computations strictly decrease the quotient to
2.619625010778789352... . This is a new local descent, not a stationary or
global optimum and not an enlargement to offdiagonal reset blocks of M54.

## All forward powers of the actual boundary compression

Let P project L2(P²(Q2),mu) to the seven normalized depth1 cylinders and let
g be the actual diagonal projective action in the source-surprise packet.
For a cylinder with x0 odd, n forward steps land in(1,0,0) with multiplier
2^-n. On a cylinder b=(0,b1,b2), the conditional valuation r=v2(x0)>=1
has mass2^-r. If r>n, the image is b with multiplier2^(n/2); if r=n it is
(1,b1,b2) with that multiplier; if r<n it is(1,0,0) with multiplier
2^(r/2)2^(-(n-r)). Summing these strata gives the exact compressed matrix

    G_n[b,b]=G_n[b,(1,b1,b2)]=2^(-n/2),
    G_n[b,(1,0,0)]=2^-n sum_(r=1)^(n-1)2^(r/2).

The formula obeys G_(n+1)=G_nG and G_1=G, hence P rho(g)^n P=G^n for every
n>=0. Exact changed n up to63 check the formula, while the valuation proof
covers all n. This strengthens the source-surprise tests at n=2,3.
The inverse word still has I-G*G a rank3 projection; the actual shear still
does not commute with G. Thus this is a one-generator forward-semigroup
result, not a full group representation or an application of Ando's
commuting-strict-pair hypothesis. Original depth6 markings and PF/clock
maps remain separate.

## Base-dt de Rham extension and the positive-Witt guard

For the actual ring map A=F3[t,e]/e10 to B=F3[t,d]/d27, e maps to d³ and t
is fixed. Work over the untruncated coefficient ring F3[t³]. Both absolute
ordinary de Rham complexes have finite free matrices over this ring.
The source ranks in degrees0,1,2 are30,57,27: e9 de=0 follows from d(e10).
The target ranks are81,162,81: d(d27)=0 in characteristic3, so there is no
corresponding last differential relation. Direct exact matrices give
H(A) ranks4,7,3 and H(B) ranks9,18,9. The induced cohomology map has
ranks3,3,0. In degree1 the surviving image consists of the dt classes;
e-direction forms map to zero. All coefficient Leibniz and chain-square
checks are performed. Dropping dt already fails on d(t)=dt.

This uses the polynomial mechanism with the scalar/weight guards retrieved
from2609.34819. Its printed unqualified scalar-linearity is not imported;
over F3 the scalar Frobenius issue is harmless, but weight3 is zero and
cannot be divided out by an Euler contraction.

Hesselholt's actual basic-Witt formulas also force new coefficient terms:

    F dV([t]^a[x]^j)
      =a[t]^(a-1)[x]^j d[t]+j[t]^a[x]^(j-1)d[x],
    V([t]^a[x]^(j-1)d[x])
      =(3/j)dV([t]^a[x]^j)
        -(1/j)V(a[t]^(a-1)[x]^j d[t])  (3 does not divide j).

These identities are source-scoped positive-length constraints, not a
complete new higher-length quotient implementation. The former scalar-only
finite F/V/R cone cannot be advertised as closed under this coefficient
extension. The seven negative cotangent classes have degree-1 and are not
identified with the coincidental rank7 ordinary H1. A graded comparison to
PD/Nygaard, the full positive-length coefficient quotient and the solid
limit remain open.

## Actual genus-two cover and its integral splitting obstruction

For the same-W curve v²=(u³+1)(u³+9), c³=3, use the actual Eplus map
U=cu/(u+c)², V=v/(u+c)³. The exact inverse square-root description is

    w=(u-c)/(u+c), w²=1-4U,
    u=c(1+w)/(1-w), v=V(2c/(1-w))³.

The two simple branch points are U=1/4,V=±sqrt3/6. The pole at elliptic
infinity has order2 and is unramified. A slit joining the branch points,
with its winding chosen to encode this double cover's handle monodromy,
gives a two-sheeted cut construction. Choose an oriented symplectic handle
pair disjoint from that slit with trivial covering character. Their two
lifts a1,b1,a2,b2 give J directsum J, and deck exchange swaps the pairs.
This is a declared cut marking of this cover, not the original Work2 marking.

Transfer has columns a1+a2,b1+b2, pushforward adds the two sheets, and the
anti-invariant columns are a1-a2,b1-b2. Both rank2 sublattices are primitive;
each has cup2J; they are perpendicular. Their combined Smith diagonal is
1,1,2,2, so the gluing quotient is(C2)^2 of index4. The rational projector
(1+deck)/2 sends a1 to(a1+a2)/2 and is not integral. This identifies the
integral data missing from a naive division-by-two trace split. The original
NS18 index16 gluing is a different lattice, and neither index identifies
original134/312 markings or solves global same-W Ext/Atiyah semiregularity.

The integral lane independently strengthens the physical force comparison:
the entire time-dependent quadratic-y ansatz, including both irrational
radial modes, forces A=0 by its unique resonant logarithmic coefficient.
Our constant-A calculation remains an alternate restricted derivation;
it does not override that newer complete ansatz result. Higher-y flows,
all12 initialized endpoints, boundaries and one physical clock remain open.
