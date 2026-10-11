# F570: normal radial density, earlier whole-clock reset, and a distinct coefficient-state obstruction

This is a receiver-local advisory reconstruction. The frozen original question is
`campaign-code/theory374/root/free-radial-resolvent-floor-question-v1.json`.
Haagerup–Knudby, arXiv1304.5763v2, Section2/Lemma2.1, supplies only the
normalized radial convolution recurrence. Its exact primary HTML/PDF was read
before this candidate was chosen. The actual primary bytes and initial timing
qualification are in `initial-source-portfolio-freeze-v1.json`. The arguments
below independently supply operator bounds, normality, trace and CP subtraction.

Let d=1140, q=d-1=1139, B=L(F570) with the marked 570 generators, their inverses,
left regular unitaries and canonical normalized trace. Put A=sum_{|g|=1}lambda_g.
The word length throughout is this marked length. Let X_k=sum_{|g|=k}lambda_g,
X_0=1. Counting cancellation gives A X_1=X_2+d1 and
A X_k=X_{k+1}+q X_{k-1} for k>=2. Dividing by d q^{k-1} recovers the primary
source recurrence, including its exceptional unnormalized root coefficient.

## Operator bound and sharp endpoints

On the Cayley tree set w(g)=q^{-|g|/2}. A nonroot vertex has one parent and q
children, so sum_{h~g}w(h)/w(g)=2sqrt(q). At the root the ratio is
d/sqrt(q)<=2sqrt(q). The weighted Schur bound, proved by applying
2|u_g u_h|<=|u_g|² w(h)/w(g)+|u_h|² w(g)/w(h) to every undirected edge, gives
|<u,A u>|<=2sqrt(q)||u||² for each finitely supported u. Thus
-2sqrt(q)1<=A<=2sqrt(q)1 in B; no universal-group-C* norm is used.

The upper endpoint is sharp. Take u_R(g)=q^{-|g|/2} on 1<=|g|<=R and zero
elsewhere. Its squared norm is R d/q. Between two successive nonroot shells
there are d q^k edges and every product of values is q^{-k-1/2}; consequently
<u_R,A u_R>=2(R-1)d/sqrt(q). The Rayleigh quotient is
2sqrt(q)(1-1/R). Alternating shell signs supplies the negative endpoint.
Hence both endpoints belong to the spectrum. This supplies sharp lower
density bounds below without invoking a remembered Kesten theorem.

## The prospective resolvent is an actual bounded normal density

Fix 0<=r<q^{-1/2}. The vector v_r(g)=r^{|g|} is in l2, since
||v_r||²=1+d r²/(1-q r²). For D_r=1-r A+q r²1 the operator bound gives
(1-sqrt(q)r)²1<=D_r<=(1+sqrt(q)r)²1. At the root,
(D_r v_r)(e)=1+q r²-d r²=1-r². At each nonroot g the parent/children sum is
r^{|g|-1}+q r^{|g|+1}, and D_r v_r=0. Therefore

    h_r=(1-r²)D_r^{-1} in B,       h_r delta_e=v_r.

It follows exactly that tau(h_r)=1 and
tau(h_r lambda_g*)=r^{|g|}. Functional calculus proves h_r positive and normal
as a bounded density for the finite trace; this is stronger than coefficient
positive definiteness. The exact operator bounds are

    beta(r)1 <= h_r <= (1-r²)/(1-sqrt(q)r)²1,
    beta(r)=(1-r²)/(1+sqrt(q)r)².

Sharpness follows from the negative spectral endpoint proved above. In
particular h_r-beta(r)1 is a positive normal density of trace1-beta(r).
The function phi_r(g)=r^{|g|}-beta(r)delta_e(g) is its coefficient function.
For a finite group polynomial x, its PD quadratic form is
tau((h_r-beta1)x* x)>=0. The actual subtraction is beta delta_e;
subtracting a constant beta on every word would be a different, unproved map.
Forr>0, after division by1-beta, phi_r is normalized PD. Atr0 the channel is
the pure trace reset and the residual is zero, so no such division is used.
The PD multiplier construction
on the group von Neumann algebra gives a normal UCP Fourier multiplier. One
can reconstruct normality directly from the usual isometry
delta_g -> delta_g tensor pi(g^{-1})xi for the PD GNS representation: compression
of x tensor1 realizes lambda_g ->phi_r(g)lambda_g and respects the canonical
normal representation. Every finite amplification is positive. Thus the
actual word Poisson channel at s=-log(r) decomposes as

    W_s = beta(r) tau_B(.)1 + (1-beta(r))R_s.

The residual preserves trace, is selfadjoint for the trace pairing, and fixes1.
The threshold s>log(q)/2 is sufficient for this bounded density construction.
It is not the optimal CP-floor threshold: the later end-oriented construction
in `free-end-oriented-CP-floor-proof-v1.md` proves the same sharp multiplier
floor for EVERys>0 without requiring a normal coefficient density.

## The critical endpoint is normal L1, unbounded and outside L2

There is an actual sharper normality boundary. Put t(r)=r^{-1}+q r for
0<r<q^{-1/2}. Since D_r=r(t(r)-A), the already proved root calculation gives

    tau((t(r)-A)^{-1})=r/(1-r²).

As r increases to q^{-1/2}, t(r) decreases to t0=2sqrt(q). The positive
spectral resolvents (t-A)^{-1} increase monotonically. Normal trace monotone
convergence therefore gives

    tau((t0-A)^{-1})=sqrt(q)/(q-1)<infinity.

Here the endpoint inverse is a positive affiliated operator defined by spectral
functional calculus; its infinite value at a hypothetical endpoint eigenspace
would force infinite trace, so that eigenspace has trace zero. The finite trace
integral proves it is in L1(B). This conclusion needs no imported Kesten measure.
Let D_c=2-A/sqrt(q). The density

    h_c=(1-1/q)D_c^{-1}

has trace1, is positive normalL1 and has exact lower bound
beta_c=(1-1/q)/4. Resolvents converge to their endpoint in L1: the trace of
the positive difference tends0. The scalar prefactors also converge, so the
bounded h_r converge in L1 to h_c. Thus all coefficients of h_c are
q^{-|g|/2}. Endpoint spectral sharpness shows h_c is unbounded. It is not in
L2: its coefficient squared sum has each nonempty shell contributiond/q and
there are infinitely many shells. This does not defeat the normalL1 PD residual
h_c-beta_c1 or the resulting normal CP reset at the exact base times0=log(q)/2.

Conversely for r>q^{-1/2}, the later shell norm estimate makes
(d q^{k-1}r^k)/||X_k|| diverge exponentially. Such r^{|g|} has no bounded
reduced-C* coefficient-functional extension, hence no normal trace density.
The exact receiver boundaries are: bounded normal density for r<q^{-1/2};
unbounded normalL1 outsideL2 at r=q^{-1/2}; no bounded reduced coefficient
functional for r>q^{-1/2}. PD normal multiplier channels have a different
boundary and continue to exist. At r0 the density is1, as separately covered.

## An explicit earlier full joint reset

At s4, r=e^{-4}. The exponential series through degree9 gives e^4>54, and
sqrt(1139)<34. Hence sqrt(q)r<34/54<1 and

    beta(e^{-4}) > (1-1/54²)/(1+34/54)²
                  =2915/7744 >3/8.

On the actual flat normalized T4 with K=I4, the full heat density has Fourier
coefficients exp(-4pi² s |n|²). For s>=4, pi>3 and e>2 imply
a=exp(-4pi² s)<2^{-144}. In one coordinate,
sum_{n in Z}exp(-4pi²s n²)<=1+2a/(1-a), by n²>=n for n>=1. Therefore the
absolute sum over EVERY nonzero signed T4 mode is at most
[(1+2a/(1-a))^4-1]<1/1000. To check the last coarse rational inequality it is
enough to substitute the much larger a=1/16384. Uniform absolute convergence
and the known whole Gaussian law give k_s>=999/1000, trace1. This is a full
law floor, rather than a finite Fourier completion. Tensoring the independently
positive residual decompositions gives joint W_s tensor P_s floor greater
than (3/8)(999/1000)>1/3 at s4. For all s>=4 use the same floor by composition
with the trace-preserving base semigroup. Neither monotonicity of one Gaussian
term nor uniformity over an undeclared variable full metric is assumed.

Use the ACTUAL inherited whole Gamma exponent

    Psi(lambda)=1/2 integral_0^infinity e^{-t}log(1+3lambda/(4t²))dt,
    nu(dy)=k(y)dy/y,
    k(y)=1/2 integral_0^infinity exp(-t-4yt²/3)dt.

Separate the finite positive Levy measure on [4,5]. Its intensity c45 obeys,
on t in[0,1/4],y in[4,5], t+4yt²/3<=1/4+5/12=2/3 and1/y>=1/5. Thus

    c45 >= (1/2)(1/4)(1/5)e^{-2/3}=c0=e^{-2/3}/40.

The whole subordinator S_u is the sum of its independent untruncated remainder
and these compound-Poisson jumps. The event at least one such jump has
probability1-e^{-u c45}; on it S_u>=4. Conditional joint base channels admit
the same1/3 CP scalar trace floor. Averaging this conditional law with its
full complement therefore gives, on the entire actual B spatial-tensor T4,

    exp[-u Psi(L_word+A_T4)] = a_u tau(.)1+(1-a_u)T_u,
    a_u=(1/3)(1-e^{-u c0})>0,             every u>0.

Surplus reset mass is explicitly included in the residual. T_u is normal UCP,
trace preserving, selfadjoint and fixes1. This improves an available certified
constant and base threshold; it is not an optimal scalar or complete LSI.
At every finite-tracial ancilla N the reference is the SAME ancillary marginal
embedded as sigma=(Id_N tensor tau)(rho) tensor1. Joint convexity and normal CP data processing give
D((Id_N tensor Q_u)rho||sigma)<= (1-a_u)D(rho||sigma), including extended relative
entropy. This reference differs explicitly from the old coefficient-fixed B
expectation. An arbitrary normal ancillary state is allowed where the inherited
relative-entropy/data-processing foundation is declared. No absolute entropy
difference, finite Hilbert trace or blank infinite-recorder initializer follows.

## Whole Gamma coefficient state fails even bounded reduced-C* extension

This is a different statement from normality of the multiplier. A norm estimate
for X_k follows from the radial recurrence and the Chebyshev polynomials U_k:

    X_k=q^{k/2}[U_k(A/(2sqrt(q)))-q^{-1}U_{k-2}(A/(2sqrt(q)))], k>=2.

The k1 formula is X_1=A. Since |U_k(x)|<=k+1 on[-1,1],
||X_k|| <= q^{k/2}[(k+1)+(k-1)/q]. This is an independent bounded-operator
shell estimate, not the Hilbert multiplicity count. Suppose the whole function
f_u(g)=exp[-u Psi(|g|)] were the coefficients of a bounded linear functional
ell on C*_r(F570). Then

    ell(X_k)=d q^{k-1}exp[-u Psi(k)].

The actual exponent satisfies Psi(k)<=C+(1/2)log(k), directly because for k>=1
1+3k/(4t²)<=k(1+3/(4t²)). Here
C=(1/2) integral_0^infinity e^{-t}log(1+3/(4t²))dt is finite: its only
near-zero singularity is logarithmic, and at infinity the exponential controls
it. Consequently ell(X_k)/||X_k|| is at least a positive constant
times q^{k/2}k^{-u/2}/(k+1), which tends to infinity for EVERY finiteu>0.
This contradicts boundedness of ell. Thus the whole Gamma coefficient function
has NO bounded reduced-C* coefficient-state extension, in particular no normal
trace density on B. It remains a normalized PD function on the full group and
defines the existing NORMAL UCP multiplier through its whole probability law.
The reset residual multiplier can also be normal without having a normal
coefficient-state density. The base h_r density proof above is unaffected.

Separately, the actual word eigenspaces have d q^{k-1} orthonormal elements,
so the whole Gamma channel has infinite Hilbert L2 operator trace for everyu.
The two obstructions use different tests and are recorded separately.

Reopening conditions for a normal coefficient state include an explicitly
changed exponentially damped word law, a linear base clock without Gamma
subordination, or a different receiver with controlled growth. They do not
silently change this marked F570 law. Optimal reset/c45 evaluation, full
complete-LSI comparison, Nielsen change of
marking, fixed original81 coefficients, full initialized recorder tail, native
Fold/recorder quotient and physical RDIC adapter remain pending. The ordered
word observer, rather than entropy alone, is needed to retain orientation.

No authoritative atlas mutation, automatic promotion, native port or analytic
Lean theorem is made by this advisory packet.
