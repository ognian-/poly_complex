# Theory323 — a nonmonogenic geometric collision and spectral continuity guards

## 1. An actual transverse slice of the elliptic flat closure

Theory321's elliptic fourfold has, at its t=4 collision, the local flat ideal
J=((w−tau)a,wb,ab), where w=(x1−2)(x1+2), tau=t−4,
a=(x2−2)(y3−2)(y4−4), b=(x2²−5)(y3−3)(y4−5).
Choose a point with x1=x2=2, y3=3, y4=0. Such points exist on the stated
elliptic curves y²=x³−x. The x coordinates at2 and the y coordinates at3
and0 are unramified there. The derivatives of a in x2 and b in y3 are
nonzero, while their other first-order terms vanish at the point. Thus
(w,a,b,y4) are etale local coordinates. This is an actual named chart,
not an identification of an arbitrary finite algebra by its length.

Intersect the flat closure with y4=0 and w+a+b=2tau. Eliminating w gives

    B=R[a,b]/(a²−tau a, b²−2tau b, ab), R=C[[tau]].                 (1)

This statement concerns the completed transverse local family. It does not
assert that the entire global elliptic family is finite over its parameter.
The three relations form a monic Groebner basis: reductions of a²b and ab²
agree at zero, and the other critical pairs have disjoint leading terms.
The standard monomials 1,a,b form a free R-basis. Hence the slice is finite
flat of length3. The same equations define a polynomial model over C[tau].
For tau nonzero its three points are (0,0),(tau,0),(0,2tau), each reduced.
At zero its maximal ideal (a,b) squares to zero and has dimension2.
Its Hilbert function is (1,2), unlike C[u]/u³ with Hilbert function (1,1,1).
Both have length3, but they are not isomorphic. The missing information is
the multiplication tensor/embedding dimension, not an invented cell count.

The closure relation ab cannot be omitted before slicing. Without it the
special fibre has relations a²+ab=0, b²+ab=0 and maps onto C[a] by b=−a;
it remains positive-dimensional. This is the original Work2 native closure
repair surviving a new geometric test.

## 2. Faithful regular representation and its selected differential

In the ordered coefficient basis (1,a,b), multiplication is

    A(tau)=[[0,0,0],[1,tau,0],[0,0,0]],
    B(tau)=[[0,0,0],[0,0,0],[1,0,2tau]].                         (2)

A²=tau A, B²=2tau B, AB=BA=0. The regular representation is faithful,
since applying an operator to1 recovers its algebra element. It commutes
with specialization in this fixed free basis. These are actual maps out of
(1), not a nearby-cycle functor inferred from a numerical profile.

Supply the Euclidean coefficient metric and tau_alpha=alpha Tr on M3(C),
alpha>0. Let C=A+B and d be left multiplication by C on the right regular
trace Hilbert module. For real tau the matrix C*C is

    [[2,tau,2tau],[tau,tau²,0],[2tau,0,4tau²]].                  (3)

There is always a kernel. For tau nonzero its trace dimension is alpha;
at zero it is2alpha. The two remaining eigenvalue branches are

    lambda_±=(2+5tau² ± sqrt(4+9tau^4))/2.                     (4)

Their sum is T=2+5tau² and product D=tau²(5+4tau²). At zero C is nilpotent
with Jordan partition (2,1), not J3. The algebra retains two independent
generators; a selected one-operator differential does not recover its full
multiplication tensor. Both Laplacians have the same trace distribution.

For tau>0 evaluation at the three reduced points is the algebra isomorphism

    V=[[1,0,0],[1,tau,0],[1,0,2tau]],
    V C V^-1=diag(0,tau,2tau).                                (5)

The normalized evaluation metric is G=V*V/3, with detG=4tau^4/27.
It degenerates at zero. Its varying-metric squared singular values are
0,tau²,4tau², whereas the fixed metric has (4) and0. Thus spectral collapse
in an evaluation metric cannot erase the nonzero nilpotent limit in (3).

## 3. Diffuse trace, heat envelopes and the reduced determinant

On M=L-infinity((0,epsilon),M3), supply the normalized trace
alpha/epsilon integral Tr and use its trace Hilbert completion L2(M,tau).
The positive epsilon receiver has kernel trace alpha, while its measures

    nu_epsilon=alpha delta0+(alpha/epsilon) integral_0^epsilon
                         (delta_lambda+(t)+delta_lambda-(t))dt             (6)

converge weakly to2alpha delta0+alpha delta2. The small positive branch has
lambda-(t)~(5/2)t², so the image is nonclosed on its kernel complement:
unit vectors localized to shrinking parameter intervals have images tending
to zero. Density holds only in the orthogonal complement of the adjoint
kernel. Reduced cohomology in both degrees has trace alpha, jumping to2alpha
at the special fibre. Do not claim that the whole image is dense here.

For t>0,

    t² <= lambda-(t) <= (5/2)t²,
    2+(5/2)t² <= lambda+(t) <= 2+4t².                          (7)

These follow from 2<=sqrt(4+9t^4)<=2+3t². Consequently the heat trace with
its zero mass subtracted lies between

    alpha[e^(-h(2+4epsilon²))+(1/epsilon) integral_0^epsilon e^(-(5/2)h t²)dt]
and alpha[e^(-2h)+(1/epsilon) integral_0^epsilon e^(-h t²)dt].             (8)

The positive spectral distribution near zero is asymptotic to
alpha sqrt(2lambda/5)/epsilon. This is a scoped square-root asymptotic,
not a claimed full Fox-H representation. Its elementary Gaussian integrals
are Mellin/heat clients; branches and domains remain explicit.

The full Fuglede–Kadison determinant is zero for every fibre because of the
persistent kernel. The reduced logarithmic determinant for tau>0 is alpha
log[tau²(5+4tau²)]. Integrating exactly gives

    log det'_epsilon = alpha[2 log epsilon+log(5+4epsilon²)−4
                    +(sqrt5/epsilon) arctan(2epsilon/sqrt5)].             (9)

It tends to minus infinity; the limiting fibre instead has reduced determinant
2^alpha. This is a sharp example where full determinants are identically zero
and reduced determinants distinguish the degeneration. Positive integer
moments remain exactly computable: P0=2,P1=T,Pm=T P(m−1)−D P(m−2),
integrating each coefficient t^(2j) as epsilon^(2j)/(2j+1). The total zeroth
mass is3alpha, including the separate zero branch.

## 4. Sufficient hypotheses, and why logarithmic control is separate

Let finite positive spectral measures mu_n on[0,M] converge weakly to mu.
Their masses are bounded. If all are supported in {0} union[delta,M] for one
delta>0, so is mu. Continuous cutoff functions equal to the zero-indicator
on that support prove mu_n({0})->mu({0}); a continuous extension of log on
[delta,M] which vanishes near zero proves convergence of reduced log moments.
This is a sufficient common-gap theorem, not a necessary condition.

More generally suppose the zero masses converge and the positive logarithmic
tails are uniformly integrable:

    lim_(eta->0) sup_n integral_(0,eta) |log lambda| dmu_n =0.             (10)

Subtract the convergent atoms to obtain weak convergence of positive measures.
Truncate log by a continuous cutoff near zero, pass to the weak limit, then
let the cutoff shrink. Portmanteau/truncated nonnegative integrals pass the
same tail bound to the limit, so (10) proves reduced-log convergence. A finite
list of samples cannot certify the supremum hypothesis.

The kernel condition alone is insufficient. For n>=1,

    mu_n=(1−1/n)delta1+(1/n)delta_exp(-n)

converges weakly to delta1 and every zero mass is0, but its log moment is−1
instead of the limiting0. Replacing exp(-n) by exp(-sqrt(n)) gives log moment
−1/sqrt(n)->0 and uniform logarithmic tails, despite no common positive gap.
These may be realized in one diffuse finite von Neumann algebra by step
multipliers on subsets of trace1/n. The exponent is an EML-evaluable local
expression; the trace measure and uniform family estimate are extra data.

## Authority and limits

The transverse completed chart, finite-free algebra, matrix spectra and
integrals are derived here from the previously supplied geometric closure.
Exact bounded checks verify the relations, evaluation map, characteristic
coefficients and moments. General continuity assertions use the displayed
measure argument, not a finite test of uniform integrability. No canonical
trace, global finite elliptic family, full higher-cycle regulator, Hodge span,
or general spectral approximation theorem is inferred. Root authored this
lane; a separate reviewer must check it before publication.
