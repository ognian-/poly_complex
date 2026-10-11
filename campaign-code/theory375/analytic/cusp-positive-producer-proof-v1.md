# A positive cusp-retaining Thorin corner repairs the finite-atom derivative defect

The current whole-law receiver and source2609.15805v1 continuous/distributional
Euler reading are inputs. Finite positive Gamma atoms have right derivative0
at the real origin, whereas the original G_u(x)=exp[-uPsi(x²)] has right slope
-u kappa, kappa=pi sqrt3/4. This is the inherited hostile, not a new finding.
The new proposal retains the missing continuous low-t Thorin corner analytically.
It has an infinite first moment, so does not pretend to be a finite Gamma sum.

Put c=sqrt3/2, a=c²x², epsilon>0 and T>epsilon. On0<t<epsilon replacee^{-t}
by1 rather than deleting this interval. The EXACT positive contribution is

    P_low(x)=epsilon/2 log(1+a/epsilon²)
                 +c|x| arctan(epsilon/(c|x|)),   P_low(0)=0.

This follows by integrating(1/2)log(1+a/t²)dt. The apparent origin singularity
is removable in value; onx>0 its derivative is
c arctan(epsilon/(cx)), with limitpi c/2=kappa asx↓0. It is even continuous
with the correct nonzero one-sided cusp. The continuous positive Thorin measure
dt/2 on(0,epsilon) obeys the Laplace integrability guard despite infinite mean.

On the middle interval use the literal512 panels t_j=2^{-20+3j/64},j0..512,
epsilon=2^{-20},T16, shapesw_j=(e^{-t_j}-e^{-t_{j+1}})/2 and
c_j=c²/(t_jt_{j+1}), all strictly positive. Define

    P_plus(x)=P_low(x)+sum_j w_j log(1+c_jx²),
    G_plus,u(x)=exp[-uP_plus(x)].

Both contributions are positive Bernstein exponents inb=x², and their sum
defines an actual positive infinitely divisible law. Its total law is a
continuous-corner plus finite positive independent Gamma convolution, rather
than an identified original law. No random sampler or native syntax is inferred.

## Separate whole value and one-sided derivative certificates

The low-t value excess over the original is at most

    E_low(X)=1/4[epsilon² log(1+c²X²/epsilon²)
                      +c²X² log(1+epsilon²/(c²X²))],

with value0 atX0. This uses1-e^{-t}<=t and an exact tlog integral. It is
nonnegative. With delta=3log2/64, the panel value estimate isdelta/2. Indeed,
the logarithmic t derivative of log(1+c²x²/t²) has absolute value at most2.
The geometric midpoint has logarithmic distance at mostdelta/2 from either
endpoint, so every integrand difference is at mostdelta; the total positive
middle weight (1/2)int_epsilon^T e^{-t}dt is at most1/2.
The omitted upper tail is at most
e^{-T}/2 log(1+c²X²/T²). Therefore on[-X,X],

    |P_plus-P_original|<=E_X=E_low(X)+delta/2
                                      +e^{-T}/2 log(1+c²X²/T²),
    |G_plus,u-G_u|<=uE_X.

Derivative control is independently proved, INCLUDING arbitrarily small positive
x; a value bound is never differentiated. Write
D_x(t)=2c²x/(t²+c²x²), x>0. The low excess derivative is bounded by
(c²x/2)log(1+epsilon²/(c²x²))<=c epsilon, usinglog(1+z²)<=2z.
For a panel[l,h] withh=e^delta l, D_x is positive decreasing and the chosen
middle scale corresponds tosqrt(lh). Its weighted error is at most
(h-l)[D_x(l)-D_x(h)]/2. Sinceh-l<=(e^delta-1)t for eacht in[l,h], summing all
panels bounds the error by

    (e^delta-1)/2 integral_0^infinity t|partial_tD_x(t)|dt
          =(e^delta-1)pi c/2,

uniformly inx>0. The last integral ispi c, by substitutingt=cxv and
int_0^infinityv²/(1+v²)²dv=pi/4. The omitted upper derivative tail is at most
c e^{-T}/(2T), sinceD_x(t)<=c/t. Consequently

    |P_plus'(x)-P_original'(x)|<=d_X
          =c epsilon+(e^delta-1)pi c/2+c e^{-T}/(2T),  x>0.

The bound is global inx, despite its notation. Both limiting right derivatives
at0 equal kappa EXACTLY; left derivatives equal-kappa. Since
|P_original'|<=kappa, a whole transform derivative bound on0<x<=X is

    |G_plus,u'-G_u'|<=u d_X+u² kappa E_X.

The even functions continue to have a cusp and are not classicalC1 at0.
Their right/left derivative comparisons are meaningful; through-origin
distributional Euler inversion remains the correct common observer. For
F_plus(x)=int_0^1G_plus(tx)dt, bothvalue and one-sided derivative errors inherit
the transform bounds (derivative acquires factorint_0^1t dt=1/2). Thus the
finite-atom derivative boundary layer is repaired by an actual POSITIVE
continuous-corner law, not by an illegal finite-mean claim.

The low closed expression uses a positive-real square root, principal positive
arctangent and real logarithm. Its sharedDAG can reusea,epsilon² and every
panel-scale and exponential weight; exp is applied once at the end. A native
EML operation-language realization still requires an admitted arctan/branch
or integral operand and its full cost/normalization contract. This is a written
analytic producer, not automatic native execution or a finiteFoxH identity.
Further density/score/TV/continuedMellin certificates, stochastic completion,
original81/free-B state map and characteristic infinite RKHS remain pending.
