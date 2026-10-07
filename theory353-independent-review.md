# Theory353 independent receiver-local reconstruction

This fresh skeptical lane is advisory. Baseline is
`937142c08b46b31496c58dabea421c98d2379122`; the blind packet is pinned at
`ca7c40e74dec98094189b3ded2ad6b311866f9d4e697e27a22bf8fd94300eeb9`
and the subsequent fresh source packet at
`3e21e657e9679b713020f0272497f983779ca137ba85d1712758b27c44d1324b`.
Root alone adjudicates; automatic promotions are zero. The review reconstructs
the actual geometry and analytic proofs, with bounded independent exact checks.
It does not infer authority from agreement among agents, source tags, or test
counts. Mathematical review status is PASS: the final root main/spec, reviewed
mechanism contracts and sixteen actual focused-test receipts were inspected and
their pins verified. Exact dependencies and the 123-check execution are frozen
in [theory353-independent-review.json](theory353-independent-review.json).

The full retained reconstruction code is
[independent-review.py](campaign-code/theory353/independent-review.py).
Its final execution passed 123 exact checks. The new geometric and analytic
proofs were read in full; inherited K/B/A producers were used because their
actual maps are necessary inputs to the new higher proof. No old census and
no full 131040-simplex seven-chain array were replayed.

## Actual global forms, conventions, and periods

The receiver is the fixed complex Segre quadric, with the named isomorphism
`S([a:b],[c:d])=[2ac:2bd:ad-bc:ad+bc]`. Product charts use `z=b/a` and
`zeta=a/b=1/z`, each with its positive complex orientation. For the receiver's
`d^c=i/(4*pi)(barpartial-partial)`, real coordinates give

    d^c f=(-f_y dx+f_x dy)/(4*pi),
    dd^c f=(f_xx+f_yy)/(4*pi) dx wedge dy.

Therefore `dd^c log(1+t)=dx wedge dy/[pi(1+t)^2]`, with `t=x^2+y^2`.
This is the stated eta, with unit period. The fresh Do–Pham source uses twice
this d^c, accompanied by one-half of its potential; carrying both factors
recovers exactly the receiver normalization. No convention cast is needed.

For `Phi_k=log[(1+t^k)/(1+t)^k]`, reciprocal substitution cancels the
powers of t. Its positive logarithm argument extends smoothly at the origin
in each chart, so Phi is a smooth global function. Direct differentiation
gives

    U_k=Phi'_k(t)(x dy-y dx)/(2*pi),
    dU_k=(Phi'_k+t Phi''_k)/pi dx wedge dy
        =p_k^*eta-k eta.

At k=1 the derivative vanishes identically. At a chart origin k>=2 presents
no negative power in the second derivative. The review independently
differentiated the radial expression and checked actual coefficients and
pullbacks at two exact points, including a pole. Ten reciprocal cases,
including derived k=64, checked the complete one-form pullback under the
Jacobian of `z -> 1/z`, rather than comparing endpoint values. The determinant
of that real Jacobian is `t^(-2)>0`. The metric density obeys the same
reciprocal transformation.

Positive real logarithms give the strict global identities

    Phi_pm=p_m^*Phi_p+p Phi_m,
    U_pm=p_m^*U_p+p U_m.

There is no branch constant. W is an actual global three-form,

    W_(m,n)=U_m wedge p_n^*eta2+m eta1 wedge U_n,
    dW=f_(m,n)^*(eta1 wedge eta2)-mn eta1 wedge eta2.

For inner f=(m,n), outer g=(p,q), put `alpha=U_m`,
`delta=p_n^*U_q`, and `gamma=p_m^*U_p`. Expanding W after composition
and subtracting `f^*W_g+pq W_f` yields

    p alpha wedge ddelta-p dalpha wedge delta
      =d(-p alpha wedge delta).

The sign uses the degree-one alpha, and the coefficient p is the outer first
power. Thus the supplied T is correct. Its four exact local exterior
coefficients were independently derived from the radial U values and dU
density, then compared with the production composition residual.

For h=(r,s), the first term of the higher T expression is

    -r(gamma+p alpha) wedge p_(qn)^*U_s.

The negative third term is
`+rp alpha wedge [p_(qn)^*U_s+s p_n^*U_q]`; the negative fourth term is
`+r gamma wedge p_(qn)^*U_s`; and `rs T_(g,f)` is
`-rsp alpha wedge p_n^*U_q`. These four terms cancel literally. This proves
the stated strict two-form coherence with contravariant composition
`f^*g^*=(g after f)^*`. It makes no assertion of strict integral F coherence.

The period calculation has the explicit primitive
`-1/(1+v)` for `dv/(1+v)^2`. Its endpoints give unit period for eta, and
the substitution `v=t^k` gives period k for `p_k^*eta`. On the retained K,
the two oriented square triangles cover the positive `du wedge dtheta`
domain. The radius `R=u/(1-u)` gives pullback
`2RR'/(1+R^2)^2 du wedge dtheta`; its period is one, and constant caps
have zero area. These K maps are smooth in a finite or reciprocal target
chart at each pole. The ordered K×K triangulation has the positive product
orientation and product period one by Fubini.

The actual product CW structure has one point, two two-cells, and one
four-cell, all differentials zero. Consequently the integral ring and its
full real de Rham lattice are

    Z[x,y]/(x^2,y^2), degrees(x)=degrees(y)=2;
    Z*1; Z*[eta1]+Z*[eta2]; Z*[eta1 wedge eta2].

The two ruling periods form the identity matrix. There is no torsion and
no missing odd or higher group. The homological pushforward, cohomological
pullback, and PD-defined Gysin retain their separate variance and bases;
their respective degree-two matrices are `diag(m,n)`, `diag(m,n)`, and
`diag(n,m)`. This period/CW comparison is a theorem on this named carrier,
not a generic integral cochain compiler or a filler cast.

The actual pulled-back metric density is
`k^2*t^(k-1)/[pi(1+t^k)^2]`. It vanishes at both chart origins for k>1.
Hence the ramified pullback is smooth and semipositive but fails to be a
Kähler metric on the whole carrier; its usual positive-metric Ricci tensor
cannot be obtained through a degenerate logarithmic determinant. The only
everywhere positive identity case has m=n=1. No isometry or Floer data follow.

## Actual F associativity and the seven-chain reduction

Write P_k for actual postcomposition on a sphere chain. The inherited
complete producers satisfy

    dB_k=P_k K-kK,
    dA_(k,l)=B_kl-P_k B_l-lB_k,
    F_(g,f)=A_(p,m) x P_qn K+pm K x A_(q,n)-m B_p x P_q B_n.

The independent code constructs this F formula locally from the actual K,
B and A maps. It then forms
`Z=F_(hg,f)+mn F_(h,g)-F_(h,gf)-h#F_(g,f)` locally, without calling the
new Z producer. Expanding dF proves dZ=0: the E terms cancel and
`(hg)#E_f=h#g#E_f` is equality of complete maps, since each actual exponent
and phase is multiplied by the same integer product. Degree multiplication
alone would not justify that last equality.

The twelve terms have three independent blocks. The first-factor A block is

    Z_(r,p,m) x P_sqn K-m A_(r,p) x P_sq dB_n.

The second-factor A block is

    rpm K x Z_(s,q,n)-pm dB_r x P_s A_(q,n).

For the mixed block, its exact expression is

    -m(B_rp-P_r B_p) x P_sq B_n
       +pm B_r x P_s(B_qn-nB_q).

Substitute `B_rp-P_r B_p=pB_r+dA_(r,p)` and
`B_qn-nB_q=P_q B_n+dA_(q,n)`. The B×B terms cancel, leaving
`-m dA_(r,p) x P_sq B_n+pm B_r x P_s dA_(q,n)`.
Because A has dimension four and B dimension three, the product boundary
of

    H=-m A_(r,p) x P_sq B_n-pm B_r x P_s A_(q,n)

is exactly these remaining mixed terms and the two displayed mismatches.
This independently establishes the actual identity

    Z=Z_(r,p,m) x P_sqn K+rpm K x Z_(s,q,n)+dH.

Three bounded triples checked that identity and dZ=0 with independently
implemented complete factor-map keys and tensor boundary signs. Their
expanded six-simplex counts are 46560, 75840, and 146880. All three collected
Z chains are nonzero. Key equality only uses affine descriptor equality,
constant poles, and common integer phase shifts. Such keys certify equality
of actual maps; a common target vertex alone is never a key. A hostile
interior exponent change is detected. Equality of factor chains carries to
the ordered shuffle product by linearity and the unchanged affine projections.

For f=(2,2), g=(1,2), h=(2,1), both ruling residuals vanish literally:
`Z_(2,1,2)=A_(2,2)-A_(2,2)` and
`Z_(1,2,2)=A_(2,2)-P_1 A_(2,2)`. All other A terms have a unit argument
and are the chosen empty chain. The nonzero H is consequently

    H=-2 B_2 x A_(2,2),  dH=Z.

It retains 24 B factors, 156 A factors and all 35 ordered (3,4) shuffles,
for 131040 seven-simplices before collection. An independent recursive grid
enumeration checks a nonconstant selected factor pair's 35 actual maps and
their complete boundary against `dB x A-B x dA`. It agrees with the retained
deterministic producer. Changing the overall H sign fails the full factor
boundary identity. Compact explicit factors plus this implemented producer
are an actual retained expansion, not a homological existence label. The
full seven-array was intentionally not rebuilt.

For general parameters the two ruling four-cycles can remain nonzero.
Actual ruling five-fillers would extend this seven-filler. Neither
H4(P1)=0 nor H6(Q)=0 supplies their producer. This remains a precise general
seven-filler and ruling triple four-cycle/five-filler debt.

Native form inputs are supplied positive integers at most eight; derived
integers and universal identities are uncapped. A native derived-64 form
case executes. The separate conservative local-jet arithmetic estimate is
12000 bits, so the eight bound does not guarantee every possible triple
passes ingress. Higher inputs are at most two and carry a 180000 expanded
six-simplex allocation budget. Native and transport envelopes are separate
from mathematical authority.

## Normalized diffuse response law and the bounded operator boundary

On the actual named diffuse family, direct adjugate algebra gives
`det A_a=2x^2(x^2+3a/4)` and normalized Jacobi response
`1/[2(a+4x^2/3)]`. The A0–V commutator remains nonzero; no scalar-shift
replacement is made. Subtracting the finite inherited F0 yields

    Psi(a)=(1/2) integral exp(-x) log(1+3a/(4x^2)) dx.

The actual substitution lambda=4x²/3 has derivative 8x/3, inverse
sqrt(3lambda)/2, and density
`rho=sqrt(3)/(8sqrt(lambda))*exp(-sqrt(3lambda)/2)`. Its pullback is exactly
`exp(-x)dx/2`, so its mass is 1/2. This is a Thorin measure, not half a
probability law or the eigenvalue distribution of A_a. Local logarithmic
integrability at zero and exponential tail decay justify the written
Stieltjes and derivative formulas. No doubling normalizer is needed.

Tonelli proves the logarithmic Laplace identity through
`(1-exp(-at))/t=integral_0^a exp(-bt)db`. Thus the actual Lévy density is

    k(t)=(1/(2t)) integral exp(-x-(4t/3)x^2) dx.

Writing b=4t/3 gives
`bx²+x=b(x+1/(2b))²-1/(4b)`. Changing variables in the positive-real Gaussian
integral, then substituting its squared variable into upper Gamma, gives

    k(t)=sqrt(3)/(8t^(3/2))*exp(3/(16t))*Gamma(1/2,3/(16t)).

The independent checks compare complete polynomial square completions and
the squared positive prefactor, without calling an incomplete-Gamma evaluator.
The branch is positive real here; the inherited complex Gamma/Log expression
for Psi continues to require its paired principal branches.

The written end proofs are valid dominated-convergence arguments:
`t k(t)->1/2` at zero and `t^(3/2)k(t)->sqrt(3pi)/8` at infinity.
The bounds `k(t)<=1/(2t)` and `k(t)<=t^(-3/2)` give small first moment at
most 1/2, large jump activity at most 2, and total Lévy integrability at
most 5/2. Activity is infinite at zero; the mean is infinite from the tail.
These are distinct endpoint phenomena.

Every positive-jump annulus has finite positive mass. Its explicitly
normalized compound-Poisson mixture exists as a positive probability law.
The countable product probability theorem supplies independent coordinates.
The small-jump total has expected value at most u/2 and is therefore finite
almost surely. The large-jump coordinate has a finite Poisson count almost
surely, although its expected size is infinite. Their sum is almost surely
finite; its pushforward has mass one. Bounded convergence of the finite-sum
Laplace transforms proves the actual normalized law
`integral exp(-ar)mu_u(dr)=exp(-u Psi(a))`, rather than presuming it from a
formal exponential. For u>0 its mean is infinite and its atom at zero is
zero; mu0 is delta0.

Laplace uniqueness is also reconstructed locally: `r -> exp(-r)` gives
probability measures on [0,1] with no mass at zero. Integer Laplace arguments
give all polynomial moments, uniform polynomial approximation identifies
the measures, and the measurable inverse recovers the original law.
Products of transforms therefore give the convolution identity. The bound
`Pr(S_h>epsilon)<=2h+h/(2epsilon)` gives continuity at zero; convolution
and tightness (neighboring positive laws are dominated by a fixed later law)
give continuity at other finite parameters. No path-valued process or
sampler is inferred. The positive exponential sign would exceed one and
is rejected by native ingress.

The cumulative Thorin mass is `T(s)=(1-exp(-sqrt(3s)/2))/2`. Positive
Tonelli transforms the logarithmic representation into

    Psi(a)=integral a/(a+s) sigma(s) ds, sigma(s)=T(s)/s.

It also gives `k(t)=integral exp(-st)T(s)ds`; T is bounded, so derivatives
are dominated at every positive t. This proves the complete Bernstein
organization locally. The source convention uses `mu=pi*sigma` with a
`1/pi` prefactor; both factors must be carried. A source theorem tag alone
would not supply this density or receiver.

The actual bounded `B_a=(I+A_a)^-1` acts on the same H and belongs to the
same M, with `0<=B_a<=I`. It need not have a bounded inverse. For any positive
bounded B in this algebra, however, B+sI does have a bounded inverse for
s>0. The norm bound one near zero and `norm(B)/s` at infinity, together
with `sigma(s)<=sqrt(3)/(4sqrt(s))` and `sigma(s)<=1/(2s)`, proves Bochner
norm integrability. Local norm continuity also ensures measurability. This
is an actual bounded functional-calculus construction.

For coercive C, completing the Hilbert-space square proves

    <v,C^-1 v>=sup_y[2Re<v,y>-<y,Cy>].

Thus inversion is order reversing and convex in C; applying the formula to
B+sI makes `I-s(B+sI)^-1` monotone and concave. Positive norm integration
preserves these properties. This covers arbitrary positive bounded B,C on
the named representation, with no commutativity assumption. Independent
actual-fibre adjugates, completed squares and positive matrix gaps supplement
the universal variational proof. Parameter order yields
`Psi(B_(a+u))<=Psi(B_a)`.

No unbounded Psi(A_a) domain is supplied, and no scalar determinant increment
is silently equated with tau(Psi(B_a)). A Markov positivity cone, killing or
restriction construction would require its own actual receiver and operation
order; the source's two orders cannot be cast as equal. Numerical Gamma,
quadrature, sampler, CDF, general heat Fox–H, normalized RDIC and the original
heat-Mellin endpoint differentiation remain debts.

## Advisory finding and unaffected clients

No mathematical gap was found in the reviewed claims. One drafting phrase
about the ruling triple debt was corrected by the geometry owner to keep
residual dimension four and filler dimension five explicit. The exact
companions are one family, not 123 independent research examples or formally
verified continuum theorems. The eight new analytic tests supplement the
written source-independent law and bounded-operator proofs; theorem labels
are not their authority.

Original Work2 C4=0, rank84, its retained-choice/nonuniform-period debt and
universal norm interval remain untouched. All 15 standing v31 gates remain
open. The strongest primary successor is an actual ruling triple five-filler
producer and integral/form comparison; the orthogonal source successor is a
named Markov/RDIC receiver with exact restriction/subordination-order guards.
Search/runtime adapter auditing is outside this mathematical pass and will be
recorded separately after activation. This frozen PASS applies to the constructor,
proof, evidence and root main/spec bytes listed in the JSON packet. Root alone
performs atlas/grammar promotion.
