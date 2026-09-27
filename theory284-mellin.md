# Theory284 — the actual Barnes receiver as a rank-two local system

Working receiver-local proof for skeptical review. `automatic_promotions=0`.
Retain the SAME upward integral and contour guards as Theory283:

    H(a,b;L)=(2pi i)^-1 integral Gamma(s)^2 Gamma(a-s)
                              Gamma(b-s) exp(-sL) ds,
    0<a,b<1/4, 0<Re s<min(a,b), |Im L|<2pi.                 (1)

The initial branch z=exp(L)>0 has L real. All subsequent continuations are
of this particular solution, not arbitrary solutions of its differential
equation. Parameter poles and argument monodromy are different operations.

## 1. A current-receiver source match, including normalization

Malmendier--Schultz, arXiv2108.06873v2, source proposition `prop:MB`, has
B=(1,1,-1,-1), gamma=(0,0,-a,-b), u=(z,1,1,1) when n=2.
Its integrand is Gamma(-s)^2 Gamma(a+s) Gamma(b+s) z^s.
The substitution r=-s reverses the vertical orientation and ds=-dr;
after restoring the upward orientation and our factor1/(2pi i), it is (1).
The source's -min(a,b)<Re s<0 and zonotope(-1,1) become precisely the
strip and |Im L|<2pi above. Fixed distinct rational a,b meet its stated
parameter assumptions. The following direct convolution proof works for
all real parameters in the stated interval, including a=b.

We use the source's method (actual contour -> Frobenius solution -> basis
transport), not its geometric K3 identification for our different receiver.
The primary source is pinned in the corpus packet. The paper is by
Andreas Malmendier and Michael T. Schultz, not Doran--Malmendier.

## 2. Mellin convolution identifies the solution

For f_a(x)=(1+x)^(-a), its Mellin transform in 0<Re s<a is
Gamma(s)Gamma(a-s)/Gamma(a), by the beta integral. Products of these
transforms give, for positive z,

    H=Gamma(a)Gamma(b) integral_0^infinity
           (1+x)^(-a)(1+z/x)^(-b) dx/x.                    (2)

The convolution is integrable at0 and infinity since a,b>0. Tonelli
applies to its positive Mellin integrals in the common strip, and Mellin
inversion applies to the smooth convolution with the gamma transform's
exponential vertical decay. Thus (2) has exactly the contour normalization
of (1). This is not a fit of finitely many values.

Set x=z*u/(1-u) in (2). The integrand becomes
u^(b-1)(1-u)^(a-1)[1-(1-z)u]^(-a) du. Euler's beta formula gives

    H=C F(a,b;a+b;1-z),
    C=Gamma(a)^2 Gamma(b)^2 / Gamma(a+b),                   (3)

where F is the ordinary Gauss 2F1 (not Olver's regularized function).
The normalization distinction matters in DLMF15.6.1. Both sides are
holomorphic for z in the principal slit plane C\(-infinity,0], with
the chosen logarithm, so equality extends there from positive z. Further
continuation is along explicitly chosen paths avoiding0 and1. On the
logarithm strip of (1), equality means the continuation of the initial
germ, not repeated evaluation of a principal-branch library call.

In particular z=1 gives the inherited Barnes value C. The gamma packet
alone would not have fixed this actual-solution coefficient.

## 3. Actual logarithmic response at zero

Put G=Gamma(a)Gamma(b), f(z)=F(a,b;1;z), g(z)=H/G.
The zero-balanced hypergeometric expansion of (3) is

    g(z)=sum_(n>=0) A_n [b_n-Log z] z^n,
    A_n=(a)_n(b)_n/(n!)^2,
    b_n=2psi(n+1)-psi(a+n)-psi(b+n).                        (4)

It converges for |z|<1 on a slit punctured disk. It can also be derived
from the double poles at s=-n in (1): Gamma(s)^2 has double leading
coefficient1/(n!)^2; the other gamma derivatives contribute
-psi(a+n)-psi(b+n), and exp(-sL) contributes -L. The simple Laurent
coefficient of Gamma(s)^2 is2psi(n+1)/(n!)^2. This fixes the minus sign.
The standard convergent zero-balanced continuation, or the corresponding
convergent residue sum, supplies (4); DLMF15.8.10 with m=0 records it.

With theta=z*d/dz, both f and g solve

    [theta^2-z(theta+a)(theta+b)] y=0.                     (5)

One direct check uses A_(n+1)/A_n=(n+a)(n+b)/(n+1)^2 and
b_(n+1)-b_n=2/(n+1)-1/(n+a)-1/(n+b).
Their Wronskian in the order(f,g) is

    f*g'-f'*g=-1/[z*(1-z)^(a+b)].                         (6)

Abel's identity for (5) gives the functional form; (4) fixes its nonzero
constant at z=0. A nonconstant Wronskian is not a degeneracy.

Let kappa=2pi i. Positive continuation around a small circle about0 gives

    (f,g)^t -> M0 (f,g)^t,
    M0=[[1,0],[-kappa,1]].                               (7)

Consequently the actual H changes by -kappa*G*f. Forgetting the logarithm
sheet loses an explicitly nonzero residue response. It is not legitimate
to use this to infer parameter monodromy around a=0 or b=0.

## 4. A second local transport, retaining the contour vector

Use a basepoint z in(0,1), paths along that interval, and positive loops.
Write d=1-a-b in(1/2,1), eta=exp(2pi i*d),

    D=Gamma(a)Gamma(b)/Gamma(a+b),
    A=Gamma(1-a-b)/(Gamma(1-a)Gamma(1-b)),
    B=Gamma(a+b-1)/(Gamma(a)Gamma(b)).

The ordinary Gauss connection formula at1 is

    f=A F(a,b;a+b;1-z)
      +B (1-z)^d F(1-a,1-b;2-a-b;1-z),
    g=D F(a,b;a+b;1-z).                                  (8)

All factors are finite and nonzero in our interval. The second summand
has multiplier eta, whereas g is analytic at1. Therefore

    M1=[[eta,(1-eta)*A/D],[0,1]].                         (9)

Equations(7),(9) are a normalized two-generator transport description of
the actual rank-two solution local system on C\{0,1}. They do not assert
that every solution is the original contour integral. In particular the
initial H is G*g, and is locally invariant around1, but its continuation
around0 acquires a nonzero f component. Since eta!=1, subsequent transport
around1 then changes that branch. M0 and M1 do not commute. Thus the
single contour solution develops nontrivial path-history information even
though its initial branch is regular at1. This is a genuine history/fold
residual, not just two unrelated matrices.

The distinct-parameter source's basis at infinity may be transferred using
its transition matrix, but no unverified convention for the product of
based loops or confluent infinity basis is imported here. The0/1 matrices
remain regular at a=b within our parameter interval.

## 5. Parameter walls and remaining debts

The Theory283 meromorphic continuation in(a,b) near0 is a separate native
construction. Its diagonal cancellation, generic blowup order3, anti-diagonal
principal part L/a^2 and zero L=0 slice remain valid. None supplies a native
separating contour at a=b=0. Here argument loops are based with positive
parameters away from that pinch; analytic continuation in parameters can
only be combined with them after retaining contour changes and bases.

No octic period is identified with this Gauss system, no geometric K3
realization is imported, and no finite Fox-H packet is manufactured for
the noncommuting free-group heat law. The concrete gain is an actual
integral-to-local-system adapter with its scalar, branch and history data.

Sources used with exact scope: arXiv2108.06873v2 section4.2/prop:MB;
[Euler integral](https://dlmf.nist.gov/15.6.E1),
[Gauss equation](https://dlmf.nist.gov/15.10.E1),
[zero-balanced continuation](https://dlmf.nist.gov/15.8.E10), and
[connection formula](https://dlmf.nist.gov/15.10.E21).
Numerical companions do not certify these analytic theorems.
