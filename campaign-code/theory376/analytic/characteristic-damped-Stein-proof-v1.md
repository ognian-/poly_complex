# A bounded characteristic Stein kernel for the actual infinite-mean clock

Advisory Theory376 receiver-local construction. The law here is the ORIGINAL
positive X_u with Laplace transform L_u(b)=exp(-uPsi(b)), u>0, and
Psi(b)=1/2 integral e^(-t)log(1+3b/(4t²))dt. The root9 compensated jump
identity and its operator-first damped test are inherited inputs. Source
2609.24681v1, the independent-leg and RKHS spans pinned in
primary-exposure-v1.json, motivates the full-family uniqueness test. Its
finite-first-moment or undamped Fourier assumptions are not imported.

For b>0 put m(b)=uPsi'(b) and

    phi_b(x)=(x-m(b))exp(-bx), x>=0.

The whole positive integral gives Psi'(b)<=1/(2b). Thus for b in [1,2],
|phi_b(x)|<=B=1/e+u/2 uniformly over x>=0. Its expectation under X_u is
zero by the already justified damped Laplace derivative. This remains a
literal application of the nonlocal operator before choosing the feature;
it is not an undamped first-moment identity.

Choose an explicit countable dense sequence b_m in [1,2], for example
1 plus the binary radical inverse of m, m>=1. Set

    w_m=2^(-m)/(1+B²),
    K(x,y)=sum_(m>=1) w_m phi_(b_m)(x)phi_(b_m)(y).        (1)

The series converges absolutely and uniformly, is bounded by B²/(1+B²),
and is positive semidefinite by its l2 feature map. Consequently it defines
an actual bounded reproducing-kernel Hilbert space and every probability
measure has a Bochner-integrable feature mean. Independent expectations
and the series may be interchanged by uniform absolute domination.

## Injectivity is a Laplace ODE, not a finite-feature assumption

Suppose probabilities P,Q have equal feature means. For the finite signed
measure mu=P-Q put F(b)=integral exp(-bx)mu(dx). For every b>0 its derivative
exists, because x exp(-bx) is bounded, and

    integral phi_b dmu = -F'(b)-uPsi'(b)F(b).

Equality of the feature means gives this expression zero at every b_m.
It is continuous in b, hence zero on [1,2]. Both F and Psi are real
analytic on (0,infinity): their local derivatives are dominated by
exponentially damped polynomials and by the positive Stieltjes integral,
respectively. Therefore the analytic function F exp(uPsi) has derivative
zero everywhere, so F(b)=C exp(-uPsi(b)) for all b>0. As b decreases to
zero, bounded convergence gives F(b)->mu([0,infinity))=0 and Psi(b)->0.
Thus C=0. Uniqueness of Laplace transforms of finite measures gives P=Q.

One elementary uniqueness justification maps x to z=exp(-x) in (0,1].
The equal transforms at positive integers give all positive polynomial
moments of the pushforward signed measure; its total mass also vanishes.
Polynomials are dense in C([0,1]), and the pushforwards have no atom at
the extra endpoint zero. Hence their signed difference is zero.

Thus K is characteristic on ALL probability measures on [0,infinity),
without any finite first moment. The target X_u has zero feature mean, so

    D_K(P)=E_(X,X' independent~P) K(X,X')
          =sum_m w_m (E_P phi_(b_m))²

is finite, nonnegative, and zero exactly when P is the original X_u law.
This is a full countable-family result. A finite truncation remains only
a finite feature test and is explicitly not an identifiability theorem.

## Error controls and independent-leg hostile

If K_M retains m<=M, then

    sup_(x,y)|K-K_M|<=B²/(1+B²) 2^(-M).                  (2)

The same bound controls D_K(P)-D_(K_M)(P) for every probability P. For a
two-probability squared mean difference the bound is at most four times
(2). Also |phi_b'(x)|<=1+1/e+u for b in [1,2]. Therefore a deterministic
quadrature approximation with cellwise displacement at most delta and
omitted probability mass eta changes each feature mean by at most
(1+1/e+u)delta+2B eta. This gives a separately declared mean/discrepancy
error after summing weights. A numerical point cloud without a certified
probability/tail coupling supplies no such certificate automatically.

For the target, the independent-leg expectation is zero. The shared-leg
expectation is sum_m w_m E[phi_(b_m)(X_u)²]>0: the nondegenerate law is not
supported on the common zeros of the features. This is an exact hostile
to replacing two independent draws with one shared draw. The target may
have infinite E[X_u] and all the displayed damped expectations still exist.

## Selected laws and charts have their own ODE

For a nonnegative bounded selector w with Z=E[w(X_u)]>0, define the
selected law P_w=w P/Z and its Laplace transform L_w. Then
m_w(b)=-L_w'(b)/L_w(b) is finite for b>0, and
phi_(w,b)=(x-m_w(b))exp(-bx) has zero P_w expectation. The normalizer Z
cancels from the ratio defining m_w. Whenever the required boundedness
of m_w on [1,2] is certified, the same construction and ODE argument give
a characteristic bounded selected-law kernel. Positivity of L_w and
compactness suffice for existence of such a bound; an effective numerical
bound needs the existing event normalizer/derivative evaluator.

Keeping the original m(b) while changing to P_w generally fails. For
example a nontrivial compactly supported selection cannot equal the
unbounded-support original law, so its original-kernel discrepancy is
strictly positive. Conversely selected observations alone do not recover
the unselected law outside the selected support. Intrinsic law and chart
information remain different objects.

The result supplies the previously missing characteristic-family and
uniform feature-truncation operands. It does not supply a native stochastic
port, an original81 state/reference/core map, finite Fox-H identity,
absolute entropy comparison, or a finite exact EML representation of
the infinite feature sum. Those original receiver obligations remain open.
