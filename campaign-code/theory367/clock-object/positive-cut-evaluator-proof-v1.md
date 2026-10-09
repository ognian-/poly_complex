# Practical outward evaluation of the unchanged original clock

Advisory receiver-local proof, selected after `constructor-choice-freeze-v1`.
The baseline actual exponent, Gamma–GEM producer and positive-cut proof are
necessary retained inputs. Fresh source-cut and Tonelli passages supply a
portable mechanism; they do not identify a stable law with this clock.
All automatic promotions are zero. Exact/certified code is a separate finite
operational authority, with Sage/FLINT ball arithmetic as its trusted backend.

Write beta=u/2>0 and b=sqrt(3r)/2. The actual upper-cut boundary is

    Psi(-r+i0)=B(r)+i*pi/2*(1-exp(-b)),
    B(r)=log b+gamma+(exp(b)E1(b)-exp(-b)Ei(b))/2,
    kappa_u(r)=exp(-u B(r))*sin(u*pi/2*(1-exp(-b)))/pi.

The real Ei principal value and positive E1 have the same conventions as the
original proof. Ei and E1, as functions of b, are holomorphic on Re b>0.
The numerical integration callback rejects any analytic ball failing that
whole-ball condition. A real endpoint check alone would be insufficient.

## One-dimensional signed inversion works for every u>0

The admitted keyhole argument needs beta>0, not beta<1. At large circles
L_u(z)=exp(-u Psi(z)) is O(|z|^-beta), so Cauchy's large-circle contribution
is O(R^-beta); the small-circle contribution tends to zero. Upper/lower
cut boundary values are conjugates. Their absolute rate integrals below
are convergent. Consequently for ALL u>0,

    L_u(z)=integral_0^infinity kappa_u(r)/(z+r)dr.

For 0<u<2 the sine is positive, so this is the already retained positive
rate probability kappa_u(r)dr/r. For larger u it is a SIGNED rate measure;
it must never be called a positive rate mixture. When u>2 the sine can
change sign. The exact Gamma–GEM law supplies positivity of the final
clock density independently; alternatively thin-time positive convolutions
remain a separate complete proof path.

Since integral |kappa_u(r)|/r dr is finite, Fubini gives a finite signed
measure with density integral exp(-rx)kappa_u(r)dr, total mass L_u(0)=1,
and Laplace transform L_u(s). Uniqueness for finite signed measures
identifies it with the original probability law. Thus

    f_u(x)=integral exp(-rx)kappa_u(r)dr,
    f_u'(x)=-integral r exp(-rx)kappa_u(r)dr,
    S_u(x)=integral exp(-rx)kappa_u(r)/r dr,   F_u=1-S_u.

These identities retain the ORIGINAL law, including all u and its infinite
first moment. Differentiation on any compact x>0 is justified by exponential
rate damping and the absolute bounds below. This reduces practical density,
CDF, derivative and selected score evaluation to one real integration
coordinate even for large u. It is not a deterministic random sampler.

## Global explicit rate tails

Let I_-=integral exp(-x)log|x-b|dx and I_+=integral exp(-x)log(x+b)dx.
The negative part of log|x-b| is supported where |x-b|<1 and has unweighted
integral at most2. Therefore I_->=-2. Also I_+>=integral exp(-x)log x dx
=-gamma. Since B=(I_-+I_++2gamma)/2 and gamma>=0, B>=-1 for EVERY b>0.
Using |sin t|<=t and 1-exp(-b)<=b gives

    |kappa_u(r)| <= K_s sqrt(r),
    K_s=exp(u)*u*sqrt(3)/4.

For b>=1, Ei(b)=Ei(1)+integral_1^b exp(t)/t dt <=exp(b), because
Ei(1)<exp(1). This last strict comparison can be certified by its convergent
series, independently of numerical plotting. E1(b)>0, hence
B>=log b+gamma-1/2>=log b-1/2. Thus for r>=4/3,

    |kappa_u(r)| <= K_l r^-beta,
    K_l=exp(u/2)*(4/3)^beta/pi.

For 0<u<2 one may safely use K_s<7 and K_l<4. The code uses the sharper
actual outward constants. For cutoffs d<=4/3<=R and x>0, the omitted
absolute errors are bounded by

    density:    (2 K_s/3)d^(3/2) + K_l R^-beta exp(-Rx)/x,
    derivative: (2 K_s/5)d^(5/2)
                   + K_l R^-beta exp(-Rx)(R/x+1/x^2),
    survival:   2 K_s sqrt(d) + K_l R^(-beta-1)exp(-Rx)/x.

These bounds are finite, explicit and shrink with the cutoffs. For positive
thin-time integrands the tail contribution has a known sign; for general u
the symmetric absolute error is mandatory. The derivative sign is also
tracked rather than guessed from a plotted score.

The substitution r=4b^2/3, then b=exp(t), gives respectively compact
integrands (8/3)b^2 kappa exp(-4xb^2/3), -(32/9)b^4 kappa exp(-4xb^2/3)
and 2 kappa exp(-4xb^2/3). Certified adaptive complex-ball integration along
the real t path returns an outward enclosure. Every callback validates its
holomorphic branch on the full ball. Finite budget exhaustion/nonfinite
output yields no certificate; a wide finite enclosure retains its width.
Cutoffs and elementary precision can be refined to any requested tolerance.
On a compact positive x interval all the above tails are uniform.

For independent Gamma(a=1,1) selection w(x)=1-exp(-x), the normalizer is
A=1-L_u(1)=1-exp(-u Psi(1))>0 and selected score is

    w'(x)/w(x)+f_u'(x)/f_u(x).

It cancels the normalizer, but needs a positive certified f lower endpoint.
The selected density is w f/A. General a>0 keeps the admitted incomplete
Gamma evaluator and normalizer as separate inputs. A finite score table
never replaces the full Stein test family or the no-atom0 condition.

## A practical original Psi evaluator with an exact tail sandwich

For s>0, b_s^2=3s/4, the inherited nonsingular integrand is
h_s(x)=(1-exp(-x))/x * b_s^2/(x^2+b_s^2), with h_s(0)=1.
Its removable factor is the entire function 1F1(1;2;-x), so the certified
callback has no falsely unresolved endpoint division. For x>=R,
1-exp(-R)<=1-exp(-x)<=1 and

    T_R=integral_R^infinity b_s^2/[x(x^2+b_s^2)]dx
       =log(1+b_s^2/R^2)/2.

Hence the true tail belongs to [(1-exp(-R))T_R,T_R]. The width is
exp(-R)T_R, rather than merely retaining the full polynomial tail bound.
A moderate R therefore gives practical high accuracy with one-dimensional
quadrature. This evaluates the literal original exponent, heat multipliers,
selection normalizers and inherited variational arguments. It is not an
optimal entropy proof. s=0 is handled as an exact separate output; negative
s is rejected by this positive-real receiver.

## One actual effective meromorphic continuation beyond the literal strip

Here retain 0<u<2 and beta in(0,1). Put R0=16/3 (b=2),
A_c=exp(-u gamma)(4/3)^beta/pi and k_c=A_c sin(pi beta).
For b>=2, direct positive integral estimates give

    1/b-1/b^2 <= exp(b)E1(b) <=1/b,
    1/b-exp(-b/2)/b <=exp(-b)Ei(b)
                            <=1/b+2/b^2+exp(-b/2).

For the second line split Ei at b/2; the earlier bound at b/2>=1 controls
its first piece and 1/(b-t)=1/b+t/[b(b-t)] controls the remaining positive
integral0<=t<=b/2. Thus for epsilon=B-log b-gamma,
|epsilon|<=3/(2b^2)+exp(-b/2)/2<=3/b^2. The last inequality follows
b^2 exp(-b/2)<=3, whose maximum occurs at b=4 and is16/exp(2)<3.
Also b^2 exp(-b)<=1 for b>=2. Since u<2, u|epsilon|<=3/2 and
exp(3/2)<5, elementary exponential and sine Lipschitz bounds yield

    |kappa_u(r)-k_c r^-beta|
           <= A_c*(200/3) r^(-beta-1),        r>=R0.

The loose rational200/3 deliberately keeps all exponent/sine errors. This
is a proven remainder, not an unquantified asymptotic.

The operational code uses a sharper bound for the omitted tail starting
at b=B>=2. Since exp(3u/b^2)<=exp(3u/B^2), and b^2 exp(-b) decreases
for b>=2, the exponential difference and sine Lipschitz bounds give

    |kappa_u(r)-k_c r^-beta| <= A_c C(u,B) r^(-beta-1),
    C(u,B)=(4/3) exp(3u/B^2) [3u+beta*pi*B^2 exp(-B)].

The factor4/3 converts b^-2 to r^-1. This bound uses the same fixed
positive-real branch and is valid on the whole omitted interval, rather
than just at its first endpoint. It explains the smaller tail error in
the saved continued-Mellin receipt. The coarse200/3 remains an alternate
fully rational bound for the analytic continuation proof.

Initially on the literal strip -beta<Re w<1/2, positive Tonelli/absolute
Fubini gives M(w)=Gamma(w+1) integral kappa(r)r^(-w-1)dr. Split at R0,
subtract only the declared leading high-rate term and integrate it exactly:

    M_cont(w)=Gamma(w+1) [
       integral_0^R0 kappa(r) r^(-w-1)dr
       + integral_R0^infinity (kappa(r)-k_c r^-beta)r^(-w-1)dr
       + k_c R0^(-beta-w)/(beta+w)].

Both integrals are locally holomorphic on

    -beta-1 < Re w < 1/2.

The displayed meromorphic expression agrees on the original strip, hence
is its continuation on that connected larger strip. Potential poles from
the explicit rational term and Gamma factor are retained; the implemented
real-slice evaluator rejects w=-beta and w=-1. It does not assert a pole
cancellation. The same positive-real logarithm fixes all powers.
For an omitted small-rate interval0<r<d and large-rate intervalr>R>=R0,
absolute bracket errors are

    K_s d^(1/2-Re w)/(1/2-Re w),
    A_c*(200/3) R^(-beta-1-Re w)/(beta+1+Re w).

Multiply by an outward |Gamma(w+1)|. Compact logarithmic-rate quadrature
now supplies a terminating effective continuation algorithm; the executable
receipt evaluates an actual point outside the literal strip. This is a
nonliteral meromorphic value, never a finite divergent moment or law
substitution. Higher continuation strips and the right-side logarithmic
remainders/multiplicity obstruction remain open. This first left extension
does not imply one finite FoxH Gamma quotient or an entire operation-closed
EML expression.

The all-u signed evaluator, the thin positive FoxH mixture, the arbitrary-u
positive convolution and the original Gamma–GEM law are useful alternate
proof paths for the SAME clock. They remain one dependent mathematical
family for trajectory data and holdouts.

## A finite selected total-variation certificate and corrected Stein tests

For the actual a=1 selection, A=1-L_u(1) is evaluated above. With
0<epsilon<R, w(x)=1-exp(-x), the selected mass omitted outside
[epsilon,R] is at most

    [w(epsilon) F_u(epsilon)+S_u(R)]/A.

Conditioning the selected probability on this interval has total variation
distance exactly its omitted mass, using TV=sup_A|P(A)-Q(A)|. The displayed
outward upper bound is therefore a finite error certificate; it is not a
sampler or a claim that a finite numerical table defines the original law.
`selected_tv_v1.py` actually executes the two CDF/survival evaluations and
normalizer to obtain such a bound. A requested tighter bound requires new
cutoffs and quadrature resources; a finite budget does not decide failure
of random completion.

For phi in C_c^infinity((0,infinity)), the certified formula for the actual
selected density g=w f/A and its derivative gives

    integral [phi'(x)+(w'/w+f'/f)(x) phi(x)] g(x)dx=0.

This is direct integration by parts with zero endpoint terms. It supplies
a corrected compact Stein domain tied to the unchanged selected measure.
Extending the test domain to zero, arbitrary inverse weights or pointwise
Schwartz precomposition requires its separate boundary/integrability
guards. The finite score evaluator is an operand for this identity, not a
finite-test identifiability theorem.
