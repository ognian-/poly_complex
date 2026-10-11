# The genuinely new fractional inverseweighted characteristic kernel

This append-only Theory376 proof corrects the historical scope of
characteristic-damped-Stein-proof-v1.md. Theory369 analytic proof-v1.md,
Section4 ALREADY proves characteristicness of the continuum r=0 damped
discrepancy. Its Laplace ODE is an inherited proof input. The v1 countable
kernel and geometric tail are effective representation refinements; they
are not first-origin claims for r=0 characteristicness. The unresolved
Theory373--375 question is the inverseweighted family 0<r<1, treated here.

Fix r in (0,1), clock u>0, and the original k(y)=1/2 integral_0^infinity
exp(-t-4yt²/3)dt. The original operator-first inverseweighted feature is

    phi_(b,r)(x)=x^(1-r)exp(-bx)
       -u integral_0^infinity k(y)(x+y)^(-r)exp[-b(x+y)]dy.

Its old proved envelope for b>=1 is
B_r=[(1-r)/e]^(1-r)+uGamma(1-r)/2; in particular every probability on
[0,infinity), including an atom at zero, has finite feature expectations.
The entire integral and both shifted legs are retained.

## A right fractional integral, with the necessary derivative first

Write phi_(a,0)(x)=(x-uPsi'(a))exp(-ax), with the same original law.
For every b>0 the elementary Gamma integral gives

    phi_(b,r)(x)=1/Gamma(r) integral_b^infinity
                       (a-b)^(r-1)phi_(a,0)(x)da.       (1)

For the first term integrate x exp(-ax); at x=0 it is zero. For the
second term use Psi'(a)=integral k(y)exp(-ay)dy and Tonelli. This yields
the full shifted factor (x+y)^(-r), not a weight placed after applying
the operator. Both resulting integrals are absolutely finite under the
envelope, which justifies integration against any finite signed measure.

Let mu be the difference of two probabilities, and set
F(a)=integral phi_(a,0)dmu, G(b)=integral phi_(b,r)dmu.
The uniform scalar damping estimates and k<=1/2 give, for a bounded
away from zero,

    |F(a)|<=C/a, |F'(a)|<=C'/a², F(a)->0 as a->infinity.

For example sup x exp(-ax)=1/(ea), sup x²exp(-ax)=4/(e²a²),
Psi'(a)<=1/(2a) and |Psi''(a)|<=1/(2a²) suffice. Equation (1) becomes
G=I_-^r F. Differentiating after writing a=b+t is justified by the
F' bound, so G'=I_-^r F'. The integral-composition identity is now
absolutely justified:

    I_-^(1-r) G'(b)
       =I_-^(1-r) I_-^r F'(b)
       =integral_b^infinity F'(a)da=-F(b).              (2)

To verify the middle equality, interchange the two absolutely integrable
integrals and evaluate the inner beta integral; its Gamma factors cancel.
The final integral converges because F'=O(a^-2).

It would be INVALID to apply I_-^(1-r) directly to G without first
differentiating: integral_b^infinity F(a)da can diverge logarithmically.
An atom at zero is a concrete hostile to silently using that shortcut.

## Dense damped tests determine every probability

The function G is real analytic for b>0: differentiating any number of
times introduces only powers of x+y inside exponential damping, bounded
uniformly on smaller positive b intervals using k<=1/2. If the feature
means coincide on a dense sequence b_m in [1,2], continuity gives G=0
there, and analyticity gives G=0 on (0,infinity). Then (2) gives F=0.
The inherited r=0 Laplace-ODE uniqueness theorem, or the proof in v1,
now gives mu=0. Thus every SINGLE fixed r in (0,1) provides a
characteristic full feature family on all half-line probabilities.

The explicit bounded kernel

    K_r(x,y)=sum_(m>=1) 2^(-m)/(1+B_r²)
                             phi_(b_m,r)(x)phi_(b_m,r)(y)

is therefore a characteristic RKHS kernel. Its original target law has
zero mean feature. Independent-leg discrepancy is nonnegative and
vanishes exactly at the original law. Uniform series/Fubini control is
provided by B_r, and its first M terms have absolute kernel/discrepancy
tail at most [B_r²/(1+B_r²)]2^(-M). The finite truncation does not become
characteristic merely because its truncation error is small.

This closes the bounded fractional-family uniqueness operand, subject to
root reconstruction. The endpoint r=1 remains excluded: at x=0 its jump
integral has a nonintegrable k(0)y^-1 singularity. A selected law still
requires its own full operator-first weighted or Laplace-ODE comparison;
the simple r=0 selected correction in v1 does not automatically furnish
a fractional selected Stein operator. Native random/EML/RKHS execution,
original81 state/reference/core transport, and all broader receiver maps
remain pending.
