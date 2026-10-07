# Theory353 — actual global forms and a bounded ambient seven-filler

There are two new actual constructions on the same named Segre quadric.
The first supplies smooth global potentials and one-, two-, and three-form
primitives, with normalized integral periods. The second supplies the chosen
ambient F associativity six-cycle, its reduction to the earlier ruling
triple residuals, and a nontrivial seven-filler where those residuals cancel
literally. They have different grading and variance. No smooth-form primitive
is used to fill an integral singular chain.

Baseline commit is `937142c08b46b31496c58dabea421c98d2379122`.
The blind halo was frozen as `theory353-blind-halo.json`, SHA256
`ca7c40e74dec98094189b3ded2ad6b311866f9d4e697e27a22bf8fd94300eeb9`.
The implementation is [theory353_geometry.py](apoly/theory353_geometry.py),
the focused independent checks are
[test_theory353_geometry.py](tests/test_theory353_geometry.py), and actual
execution receipts, full factor maps, selected shuffle expansion and digests
are retained in [theory353-geometry-evidence.json](theory353-geometry-evidence.json).
This is an advisory receiver-local packet. Only root adjudication can promote
it; `automatic_promotions = 0`. There is no Lean verification claim.

## Fixed carrier, charts, coefficient and sign convention

Retain the actual quadric and its named Segre isomorphism:

    Q: x0*x1+x2^2-x3^2=0,
    S([a:b],[c:d])=[2ac:2bd:ad-bc:ad+bc].

Its inverse uses the rank-one matrix
`[[x0,x2+x3],[x3-x2,x1]]`, with a nonzero column and row on each guarded
matrix chart. The map `f_(m,n)=S o (p_m x p_n) o S^-1` is named on all of
Q, where `p_k([a:b])=[a^k:b^k]` for positive integers k. It is holomorphic
and finite flat of degree mn, over Q embedded in C. Its actual postcomposition
on singular simplices is the frozen complete affine descriptor map; its
pullback on smooth forms is contravariant. No ambient P3 extension is inferred.

On P1 use `z=b/a=x+iy` and the reciprocal chart `zeta=a/b=1/z`.
Both charts carry their positive complex orientation. Fix explicitly

    d^c = i/(4*pi)*(barpartial-partial),
    dd^c = i/(2*pi)*partial barpartial,
    eta = dd^c log(1+|z|^2)
        = dx wedge dy / (pi*(1+x^2+y^2)^2).

Reversing the order to `barpartial partial` without changing its sign would
give the negative orientation; it is not this convention. On the overlap,
`log(1+|1/z|^2)=log(1+|z|^2)-log|z|^2`. Since
`dd^c log|z|^2=0` there, eta glues to a smooth global positive form.

## An actual global potential and one-form primitive

Let t=|z|^2 and define the positive real logarithm

    F_k(t)=(1+t^k)/(1+t)^k,
    Phi_k=log F_k(t),
    h'_k(t)=k*t^(k-1)/(1+t^k)-k/(1+t).

For t>0 one has `F_k(1/t)=F_k(t)` exactly, because the powers of t cancel.
Consequently the same expression defines Phi on both projective charts. At
t=0 its argument is a positive smooth function of x and y, so the logarithm
is smooth there; the reciprocal chart proves smoothness at infinity. Phi is
therefore an actual globally defined real smooth function, with Phi_1=0.
The logarithm has no complex branch choice and the charts do not introduce
an additive constant.

The chain rule for the holomorphic map p_k gives

    p_k^*eta = dd^c log(1+|z|^(2k)),
    p_k^*eta-k eta = dd^c Phi_k.

Thus the actual global one-form

    U_k=d^c Phi_k=h'_k(t)/(2*pi)*(x dy-y dx)

satisfies `dU_k=p_k^*eta-k eta`. Direct differentiation gives

    dU_k = (h'_k(t)+t*h''_k(t))/pi * dx wedge dy,
    h'_k(t)+t*h''_k(t)
      = k^2*t^(k-1)/(1+t^k)^2-k/(1+t)^2.

These identities also hold at t=0. For k=1 both derivatives vanish. For
k>1 there is no negative power after differentiating: the term with t^(k-2)
has k>=2. The retained code differentiates the rational one-form coefficients
using exact four-coordinate first-order jets and matches this target. The
independent checks differentiate h' separately, and compute the complex
polynomial p_k and its real Jacobian independently.

The potential composition identity is strict:

    F_(pm)(t)=F_p(t^m)*F_m(t)^p,
    Phi_(pm)=p_m^*Phi_p+p Phi_m,
    U_(pm)=p_m^*U_p+p U_m.

All arguments of the logarithm are positive, so multiplying their arguments
gives equality of real logarithms, without a branch term or constant.
The last identity uses naturality of d^c under the actual holomorphic map.
In coordinates it reads
`h'_(pm)(t)=m*t^(m-1)*h'_p(t^m)+p*h'_m(t)`. It provides a second exact local
check of the complete one-form formula and its pullback.

## Full normalized periods and the integral lattice

On the positively oriented sphere, polar coordinates give

    integral_P1 eta
      = integral_0^infinity 2r/(1+r^2)^2 dr = 1,
    integral_P1 p_k^*eta
      = integral_0^infinity k^2*t^(k-1)/(1+t^k)^2 dt = k.

The second equality follows by v=t^k and
`integral_0^infinity (1+v)^(-2) dv=1`; it also agrees with Stokes applied to
the global U. On the actual capped sphere K from Theory352, the square map
has positive pullback `2 R R'/(1+R^2)^2 du dtheta`, where R=u/(1-u).
Its integral is one, and the constant caps have zero area. Thus this period
is the period on the retained actual singular representative, not just an
abstract sphere degree.

Write eta1 and eta2 for the two pulled-back factor forms and
`vol=eta1 wedge eta2`. The actual Segre product cells have dimensions
0,2,2,4, with zero differentials and no torsion. Let L1=K x point,
L2=point x K, and Omega=K x K with the frozen ordered shuffle orientation.
Then

    <eta1,L1>=<eta2,L2>=1,
    <eta1,L2>=<eta2,L1>=0,
    <vol,Omega>=1.

The last identity is Fubini on the actual product triangulation, including
constant caps of zero integral. The degree-zero unit has value one on the
point. There are no odd groups or other nonzero degrees. The full integral
cohomology comparison is therefore

    H^*(Q,Z)=Z[x,y]/(x^2,y^2), deg x=deg y=2,
    x maps to [eta1], y maps to [eta2], x*y maps to [vol].

The squares vanish already as forms, since each factor has real dimension
two; the mixed product has unit period and is nonzero. The integral lattice
in real de Rham cohomology consists precisely of the integer coordinates in
the bases `1`; `[eta1],[eta2]`; `[vol]`. This is the full torsion-free cellular
and period comparison on this carrier. It does not construct a universal
integral cochain compiler or a chain homotopy on arbitrary input complexes.

Pullback on these bases acts by `1,diag(m,n),mn`. Its variance is
contravariant. The numerically equal homological matrices are covariant
pushforward, while the Poincare-dual Gysin matrices are
`mn,diag(n,m),1`; they are different operations. The frozen PD exchange of
L1 and L2 with y and x remains in force.

## An actual three-form and its two-form composition correction

All wedges are ordered first factor followed by second factor. Define

    W_(m,n)=U_m(first) wedge p_n^*eta2+m eta1 wedge U_n(second).

Because eta1 and p_n^*eta2 are closed, with degree two, differentiation gives

    dW = (p_m^*eta1-m eta1) wedge p_n^*eta2
         +m eta1 wedge (p_n^*eta2-n eta2)
       = f_(m,n)^*vol-mn vol.

This is an actual global smooth three-form. In particular it retains the
mixed cup/product correction before replacing any class by its period.

Let the inner map be f=(m,n) and the outer map be g=(p,q). Forms compose
as `f^*g^*=(g after f)^*`, and the composition residual is

    R=W_(pm,qn)-f^*W_(p,q)-pq W_(m,n).

Set a=U_m(first), b=U_n(second), c=p_m^*U_p(first), d=p_n^*U_q(second),
A=eta1 and B=eta2. Then P=p_m^*A=mA+da,
N=p_n^*B=nB+db, U_(pm)=c+pa, and U_(qn)=d+qb. Directly expanding the
three W terms gives

    R = p*a wedge dd-p*da wedge d
      = -p*d(a wedge d),
    T_(g,f)=-p U_m(first) wedge p_n^*U_q(second),
    dT_(g,f)=R.

The sign comes from the degree-one first factor in
`d(a wedge d)=da wedge d-a wedge dd`. The coefficient is the outer first
power p. The analogous covariant chain filler has the inner coefficient m;
using it here gives the wrong boundary. Both wrong sign and wrong coefficient
are retained as hostile exact checks at a point with nonzero residual.

These T also have literal higher coherence. For h=(r,s), write

    C=T_(h,gf)+rs*T_(g,f)-T_(hg,f)-f^*T_(h,g).

Substitute `U_(pm)=p_m^*U_p+pU_m` in its first term and
`U_(sq)=p_q^*U_s+sU_q` in its third. The terms containing
`p_m^*U_p wedge p_(qn)^*U_s` cancel with the fourth term, and the remaining
`U_m wedge p_(qn)^*U_s` and `U_m wedge p_n^*U_q` terms cancel pairwise.
Hence C is zero as an actual two-form, not merely exact or cohomologically
zero. This special strict smooth-form identity does not imply literal
coherence of the frozen integral chain F.

The local code represents pi*eta and pi*U, and pi^2*W and pi^2*T, so all
coefficients and derivatives at rational x,y are exact rational numbers.
It preserves the analytic logarithm expression rather than pretending that
a rational number is its exact logarithm. Point checks supplement these
universal proofs; they do not establish them by sampling.

## Ramification and the actual metric boundary

The compatible normalized sphere metric is

    g=(dx^2+dy^2)/(pi*(1+t)^2),
    p_k^*g=k^2*t^(k-1)/(pi*(1+t^k)^2)*(dx^2+dy^2).

The real Jacobian of z -> z^k is k^2*|z|^(2k-2), proving the stated density.
The reciprocal chart has the same formula. On the overlap the density at
1/t times the inverse-coordinate Jacobian t^(-2) equals the density at t.
Both charts are explicitly retained; infinity is not omitted.

For k>1 the derivative of p_k vanishes at zero and infinity, and its
pullback density vanishes there. Thus f^*(eta1+eta2) is smooth, closed and
semipositive. It is positive definite everywhere only when m=n=1, the
identity. The ramified pullback is not a Kähler metric or an isometry on
the whole carrier. A Ricci endomorphism does not follow: the pullback tensor
is degenerate on the branch locus, so the usual logarithmic determinant of
a positive metric is not even defined there. The native metric, domain,
source and coefficient guards reject these casts explicitly.

## The actual ambient associativity six-cycle

Retain the exact integral producers K, B_k and A_(k,l) from Theory351–352:

    dB_k=p_k#K-kK,
    dA_(k,l)=B_(kl)-p_k#B_l-lB_k,
    E_(m,n)=B_m x p_n#K+m K x B_n,
    F_(g,f)=A_(p,m) x p_(qn)#K+pm K x A_(q,n)
              -m B_p x p_q#B_n,
    dF_(g,f)=E_(pm,qn)-g#E_(m,n)-mn E_(p,q).

Each factor retains its complete affine u, positive radial exponent and phase
map, evaluated before the named Segre map. Constant pole caps and integer
phase identities remain in the unnormalized singular complex. Every product
uses the actual ordered lattice-path shuffle with sign equal to minus one
raised to the number of second steps before first steps.

For f=(m,n), g=(p,q), h=(r,s), the emitted actual integral six-chain is

    Z=F_(hg,f)+mn F_(h,g)-F_(h,gf)-h#F_(g,f).

It is closed. Expanding its boundary by the four displayed F boundaries,
the E_(hgf) terms cancel, the mn E_(hg) terms cancel, and the mn*pq E_h
terms cancel. The two h#E_(gf) terms cancel; the two mn h#E_g terms cancel;
and the remaining `(hg)#E_f` and `h#g#E_f` coincide as complete simplex maps.
This final equality holds because postcomposition multiplies both radial
exponents and phases by exactly the same positive products. It is not an
inference from scalar degree multiplication alone.

The native receipt also independently expands the selected default triple
f=g=h=(2,1), with 46560 six-simplices before collection, and checks its
boundary using complete map classes. The focused tests reconstruct the paths
recursively, independently of the producer's combination enumeration, and
check the boundary again. That selected cycle is nonzero as a collected
chain. Thus the construction does not assert strict integral F coherence.

## Actual seven-chain reduction and a nontrivial literal filler

Let the earlier ruling triple residual be the actual four-cycle

    Z_(k,l,j)=A_(kl,j)+j A_(k,l)-A_(k,lj)-p_k#A_(l,j).

Define the actual integral seven-chain

    H=-m A_(r,p) x p_(sq)#B_n-pm B_r x p_s#A_(q,n).

Expanding the twelve factor terms of Z, group the first-factor A terms into
`Z_(r,p,m) x p_(sqn)#K`. The mismatch is
`-m A_(r,p) x p_(sq)#dB_n`. Group the second-factor A terms into
`rpm K x Z_(s,q,n)`. Their mismatch is
`-pm dB_r x p_s#A_(q,n)`. Finally use
`B_(rp)-p_r#B_p=pB_r+dA_(r,p)` and
`B_(qn)-nB_q=p_q#B_n+dA_(q,n)` in the mixed B terms. Their remaining terms
are

    -m dA_(r,p) x p_(sq)#B_n
    +pm B_r x p_s#dA_(q,n).

For a degree-four A the product boundary has a plus second-factor term;
for a degree-three B it has a minus second-factor term. Adding the displayed
mismatches therefore proves the actual complete-map chain identity

    Z=Z_(r,p,m) x p_(sqn)#K+rpm K x Z_(s,q,n)+dH.

The code checks this equality before shuffle expansion with full factor map
keys and exact integer coefficients. Tensor equality here implies equality
of the actual shuffle chains, since the shuffle producer is linear and
depends on those same complete maps. It also checks the six-cycle boundary
before expansion; the independent tests implement their own map keys and
tensor boundary. This avoids repeated huge arrays without replacing the
geometric maps by formal degrees.

For the nontrivial inner map f=(2,2), middle map g=(1,2), and outer map
h=(2,1), one has `Z_(2,1,2)=0` and `Z_(1,2,2)=0` literally. Indeed A with
either argument one is the chosen empty chain, and p_1 postcomposition is
the identity. Then

    H=-2 B_2(first) x A_(2,2)(second),
    dH=Z.

Neither f nor its degree is the identity, and the complete collected Z is
nonzero. This is a real bounded seven-filler with a named producer. It has
131040 seven-simplices before collection, specified by all 24 B_2 simplices,
all 156 A_(2,2) simplices, and their 35 ordered (3,4) shuffles. The complete
factor descriptors, the executable deterministic full expansion, the digest
of that full expansion, and a selected actual 35-shuffle expansion are retained.
An independent (3,4) reconstruction checks
`d(B x A)=dB x A-B x dA` on actual maps. Flipping H's sign fails the exact
complete-factor equality. No 100 MB repeated simplex array is needed.

For general positive parameters the remaining two ruling residuals can be
nonzero actual chains. If actual five-fillers L_(r,p,m) and L_(s,q,n) were
supplied, their products with the displayed K terms, added to H, would give
the general seven-filler. Their existence from H4(P1)=0 does not emit those
chains. They remain the separate Theory351 ruling triple five-filler debt.
Likewise H6(Q)=0 proves a homological existence statement, not this missing
producer. The general seven-filler claim is explicitly false.

## Receiver envelope and remaining frontier

The port is `quadric-global-form-comparison`, with four meaningful modes:
global potential/one primitive, product/three primitive, composition/two
primitive, and actual ambient F associativity six-cycle. Supplied powers in
the form modes are exact positive integers at most eight. Supplied powers
in the higher mode are at most two; its six-cycle budget is 180000 expanded
simplices, checked before allocation. Rational point coordinates are exact
strings with at most 64-bit numerator/denominator and absolute value at most
16. A conservative 12000-bit arithmetic estimate rejects oversized native
local jet evaluations before construction. These are native execution
envelopes, not restrictions on the all-positive proofs or derived integers.

Every receipt retains input, output sort, mode, actual named maps, chart and
orientation data, and literal zero automatic promotions. The exact local
chart jet computation differentiates the actual U, W and T coefficients;
it does not evaluate a floating logarithm. The higher output retains compact
finite product descriptors with an implemented deterministic expansion.
Root runtime raw-object and literal limits remain separate re-ingress
contracts. No maximal old census is replayed as a trust ritual.

The authority is the written universal construction, local exact rational
checks, actual complete-map six-cycle expansion, exact higher reduction,
and independent focused tests. There is no generic Alexander–Whitney/Floer
adapter, no de Rham-to-integral filler cast, no ambient P3 or ruling-only
source cast, and no change to the original Work2 C4=0. The standing native
benchmark gates remain open. The strongest successor is an actual producer
for the retained ruling triple four-cycle/five-filler debt, extending the bounded
seven-filler to a general one while preserving this distinct strict
smooth-form comparison.
