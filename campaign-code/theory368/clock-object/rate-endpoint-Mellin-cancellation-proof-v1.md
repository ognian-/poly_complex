# Sharp positive-rate endpoint and even-time Mellin cancellation

Receiver-local advisory proof after `constructor-choice-freeze-v1.json`.
The fresh CBF/Stieltjes source supplies a representation question, not a law
identification. Necessary input is the original all-u keyhole identity in
Theory367. No automatic promotion, finite Gamma-ratio conclusion or stochastic
primitive follows. All powers and Ei/E1 use its fixed positive-real convention.

Put beta=u/2, b=sqrt(3r)/2 and retain exactly

    B=log b+gamma+(exp(b)E1(b)-exp(-b)Ei(b))/2,
    kappa_u(r)=exp(-u B)sin(pi beta(1-exp(-b)))/pi,
    L_u(s)=integral kappa_u(r)/(s+r)dr.

For 0<u<=2 the sine is strictly positive for every finite r>0, including
the previously omitted endpoint u=2. The absolute mass integral converges
by the inherited small/large-cut bounds. Its mass is L_u(0)=1, so
kappa_u(r)dr/r is a positive rate probability and f_u(x)=int exp(-rx)kappa_u(r)dr
is a positive exponential-density mixture. At u=2 the large-rate sine is
sin(pi exp(-b)), not a nonzero constant. This distinction matters for endpoint
regularity and cancellations.

This positive-rate class is sharp. On the positive real axis write b_s=sqrt(3s)/2.
Directly from the original exponent,

    Psi(s)=log b_s+gamma+(1/2)int exp(-x)log(1+x^2/b_s^2)dx.

The last integral is between 0 and 1/b_s^2, using log(1+t)<=t and
int x^2 exp(-x)dx=2. Thus L_u(s)~exp(-u gamma)(4/3)^beta s^-beta.
If u>2 then s L_u(s)->0. Any probability eta on strictly positive rates
with L(s)=int r/(s+r)eta(dr) instead has

    sL(s)=int sr/(s+r)eta(dr) -> int r eta(dr)>0,

possibly infinity, by monotone convergence. This is a contradiction. Rate0
does not define a probability exponential law; an atom at clock time0 is also
excluded by L_u(infinity)=0. Hence the actual law has a positive exponential
rate-probability representation exactly when 0<u<=2. No bound on the number
of rate atoms is used. Positive additive convolution for u>2 remains valid;
the obstruction is to the exponential-rate representation alone.

## Smooth, nonanalytic endpoint at u=2

The inherited bound |B-log b-gamma|<=3/b^2 for b>=2 and
0<sin(pi exp(-b))<=pi exp(-b) imply

    0<kappa_2(r)<=exp(-2gamma+6/b^2)b^-2 exp(-b).

For b>=2, pi exp(-b)<pi/2 and sin t>=2t/pi, so also

    kappa_2(r)>= (2/pi) exp(-2gamma-6/b^2)b^-2 exp(-b).

Every A_j=int_0^infinity r^j kappa_2(r)dr is finite and positive. Near0
the inherited O(sqrt r) bound applies; at infinity substitute r=4b^2/3.
Dominated differentiation gives f_2 in C^infinity([0,infinity)) with

    f_2^(j)(0)=(-1)^j A_j.

Moreover A_0=lim_(s->infinity)sL_2(s)=c=4 exp(-2gamma)/3 by dominated
convergence in s int kappa_2/(s+r). This limit does not use a Tauberian theorem.
For large j the upper and lower bounds compare A_j to constant multiples of
(4/3)^j int_2^infinity b^(2j-1)exp(-b)db. The omitted integral0..2 is at
most 2^(2j)/(2j), which is negligible relative to Gamma(2j). Consequently
A_j grows like Gamma(2j) up to fixed exponential factors. In particular
(A_j/j!)^(1/j) is unbounded. The Taylor series at0 has radius0: f_2 is
smooth but not real analytic at0. The same estimates supply a one-sided
Gevrey2 derivative bound A_j<=C R^j(j!)^2. This is a regularity statement
about the original law, not a new EML atom or a formal endpoint evaluator.

## Exact negative poles for every even u=2m

The original convolution semigroup gives f_(2m)=f_2 convolved m times for
integer m>=1. Taylor's theorem on a compact interval at0, followed by the
finite simplex integral, yields for every finite N

    f_(2m)(x)=sum_(j=0)^N d_(m,j)x^(m+j-1)+O(x^(m+N)),
    d_(m,j)=(-1)^j/(m+j-1)! *
               sum_(n1+...+nm=j) product_i A_(ni).

Every coefficient is nonzero. This is a finite-order asymptotic expansion;
it does not claim that its infinite series converges. The leading coefficient
is c^m/(m-1)!. Subtract this finite Taylor jet in the Mellin integral on0<x<1.
The remainder is holomorphic on Re w>-(m+N+1), while the integral1..infinity
is holomorphic on Re w<1/2 (probability and the inherited right-tail strip).
The added rational terms d_(m,j)/(w+m+j) therefore give compatible left
meromorphic continuations. Their negative poles are exactly simple poles at

    w=-(m+j), j=0,1,..., with residue d_(m,j).

In particular w=-1,...,-(m-1) are regular, as they are already inside the
literal moment strip. The apparent Gamma(w+1) poles in a rate-integral
continuation must cancel there. This proves the cancellations rather than
guessing them from a numerical Gamma factor. These negative simple poles
coexist with the inherited unbounded-order POSITIVE integer poles; the two
endpoint mechanisms do not cancel each other.

For even u, sin(pi m(1-exp(-b)))=(-1)^(m+1)sin(pi m exp(-b)) gives exponential
large-rate damping, so all signed-cut rate moments are absolutely finite.
The same dominated differentiation and the convolution jet imply the exact
signed cancellations

    int r^j kappa_(2m)(r)dr=0, 0<=j<m-1,
    int r^(m-1) kappa_(2m)(r)dr=(-1)^(m-1)c^m.

For m=2 this includes int kappa_4=0 and int r kappa_4=-c^2. A positive
rate interpretation of kappa_4 would contradict these identities. Thin-time
convolution positivity remains an independent retained proof of f_4>0.

Residuals: a certified executable evaluator for all these endpoint moments,
noninteger higher left strips, effective right logarithmic subtractions,
general-a selected negative poles, original native test/random/EML bindings
and full geometric/global metric realization remain open. Reopen with a
certified endpoint-moment service or supplied native receiver, not by counting
numerical samples. The original broader FoxH/Stein/object parents remain pending.
