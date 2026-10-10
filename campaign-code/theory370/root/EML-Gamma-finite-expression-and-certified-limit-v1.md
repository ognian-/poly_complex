# A finite-expression boundary and a certified Gamma limit

Question and proposal pools were frozen before this construction in
`EML-Gamma-question-before-constructor-v1.json` and
`EML-Gamma-proposals-v1/freeze-v1.json`. The current-library query uses the
62 admitted Theory369 records. The two literature federations expose
candidates only; their complete answers are preserved. The independent
historical-source search found Di Vizio–Pellarin, arXiv2508.21237v1,
whose primary HTML is pinned in `EML-Gamma-primary-sources/pin-v1.json`.
Its introductory theorem, specialized to one zero shift, imports the
differential transcendence of Euler Gamma over C(x). The stronger theorem's
whole proof is not independently certified here.

## 1. Every finite guarded S word is differentially algebraic

Use the new actual real primitive S(u,v)=exp(u)-Log(v), with v>0, rational
constants and the shared finite argument DAG. Restrict a unary expression
to any nonempty open interval on which all its guards hold. Every node is
real analytic and admits a compatible local holomorphic germ. Retain one
complex branch of each logarithm at that germ.

For each primitive node introduce a=exp(u), b=Log(v) and y=a-b. In DAG
order their derivatives satisfy a'=a u', b'=v'/v, y'=a'-b'. The derivatives
of earlier nodes have already been expressed rationally in the input x
and the finitely many auxiliary nodes. Thus the field K generated over
C(x) by all auxiliaries is stable under differentiation. K has finite
ordinary transcendence degree over C(x). For any output y, sufficiently
many y,y',y'',... are algebraically dependent over C(x), giving a nonzero
algebraic differential equation. This proves differential algebraicity
directly for the finite DAG; arbitrary compositional closure is not assumed.
Any additional guarded field-arithmetic nodes preserve the same conclusion.

If such a word equalled Gamma(x) on an open positive interval, its nonzero
differential relation would hold for Gamma on a complex germ by the analytic
identity theorem. The meromorphic identity then extends away from poles,
contradicting the imported differential-transcendence theorem. Consequently
there is no exact finite S/field word for the variable Gamma function on
such an interval. A fixed Gamma value is a constant and is not excluded by
this argument; nor does the argument decide which constants the original
constant1 language produces.

The same finite-field argument applies to a coordinate, or an algebraic
readout, of a fixed finite-dimensional rational ODE trajectory as a function
of its time variable. It does not classify dependence of a flow on an
arbitrary encoded initial input, unbounded simulations, halt-time readouts,
limits, the forced PDE in OpenAI376, or the original native recorder diagram.
Those distinctions prevent an exact-generation obstruction from becoming
a noncomputability assertion.

## 2. Finite S words approximate Gamma with a uniform explicit bound

Fix rational 0<a<=b and x in [a,b]. Choose rational 0<epsilon<=1 and
T>=max(1,2 max(b-1,0)), with T strictly greater than max(b-1,0).
Euler's defining integral on this domain is

    Gamma(x) = integral_0^infinity t^(x-1) exp(-t) dt.

The lower tail is at most epsilon^a/a: for t<=1 and x>=a,
t^(x-1)<=t^(a-1). Put B=max(b-1,0). On t>=T>=1,
t^(x-1)<=t^(b-1) and

    t^(b-1) <= T^(b-1) exp(B(t-T)/T).

For b>=1 this follows from Log(t/T)<=(t-T)/T; for b<1 it follows
from the decreasing power. Hence the upper tail is at most

    T^(b-1) exp(-T)/(1-B/T) <= 2 T^(b-1) exp(-T).

On [epsilon,T] the integrand f_x(t)=exp((x-1)Log(t)-t) has derivative
f_x(t)((x-1)/t-1). Let

    M=max(1,epsilon^(a-1),epsilon^(b-1),T^(a-1),T^(b-1)),
    L=M(1+max(|a-1|,|b-1|)/epsilon).

The exponential factor is at most one; the maximum of the remaining power
over the rectangular (x,Log(t)) parameter range occurs at a corner. Thus
|f_x'|<=L uniformly. For h=(T-epsilon)/n and t_j=epsilon+jh,
the left Riemann sum

    G_(epsilon,T,n)(x)=h sum_(j=0)^(n-1) exp((x-1)Log(t_j)-t_j)

is a finite guarded S/field word by the new arithmetic compiler. Every t_j
is strictly positive. The derivative bound on each subinterval gives

    |Gamma(x)-G_(epsilon,T,n)(x)|
      <= epsilon^a/a + 2 T^(b-1) exp(-T) + L(T-epsilon)^2/(2n).

This is a uniform certificate, not a heuristic quadrature estimate. Choose
epsilon down to zero and T up to infinity; then choose n so the last term
vanishes. Computable rational upper bounds for the elementary constants give
an effective rational parameter schedule for any requested positive error.
Every finite approximant remains differentially algebraic while the limit
is not. This is a concrete cross-line construction, not an exact finite word.

One schedule uses rational inequalities only. Write a=A/D in positive
integers and choose epsilon=2^(-Dk); its lower-tail bound is exactly
2^(-Ak)/a. Put m0=max(ceil(1-a),0), m1=max(ceil(b-1),0). The compact
power bound is at most epsilon^(-m0) T^m1, so replace L by the rational
Lplus=epsilon^(-m0) T^m1(1+max(|a-1|,|b-1|)/epsilon).
For integral T, exp(-T)<=2^(-T), and the upper tail is at most
2 T^m1/2^T. Choose k and T to make each tail less than one third of the
requested rational error delta. Then choose a positive integer
n>=3 Lplus(T-epsilon)^2/(2 delta). The resulting sum has the stated
error bound, without using a Gamma oracle to select its parameters.
This deliberately conservative word-size bound is not a claim of an
efficient native implementation.

It supplies a quantitative candidate observer for Gamma normalization on a
compact positive parameter range. Native EML evaluator integration, outward
rounding, an initialized recorder implementation and comparison with the
registered density/state/expectation remain separate successor operands.
No standing benchmark gate or original parent is discharged.

## 3. The spectral clock and CM periods keep their own receiver guards

The ACTUAL original infinite-mean spectral clock exponent, pinned in
`campaign-code/theory369/analytic/proof-v1.md` section1, is

    Psi(lambda)=1/2 integral_0^infinity exp(-t)
                           Log(1+3lambda/(4t^2)) dt.

The first draft mistakenly substituted the different finite-mean pilot
(Log(1+lambda)+lambda/(1+lambda))/2. Independent receiver review caught
the substitution before admission. Neither the actual integral nor its
multiplier is declared a finite S word here, and the Gamma-function
differential-transcendence theorem does not by itself classify this clock.
The Gamma(r) denominator in the physical inverse-Mellin formula is a
different special-function operand. The near-zero density coefficient's
Gamma(u/2) likewise does not turn the whole original law into a Gamma law.

There is a separate quantitative construction for the actual Psi. Put
c=3lambda/4 and bound 0<=lambda<=Lambda. For 0<epsilon<=1, its lower
tail is at most

    epsilon/2 [Log(1+3Lambda/4)-2Log(epsilon)+2].

Indeed t^2+c<=1+3Lambda/4 and exp(-t)<=1. For T>=1 its upper tail
is at most 3Lambda exp(-T)/(8T^2), by Log(1+c/t^2)<=c/t^2.
On [epsilon,T], the absolute derivative of the actual integrand is at
most

    Lclock=1/2 [Log(1+3Lambda/(4epsilon^2))+2/epsilon].

This follows by differentiating exp(-t)Log(1+c/t^2)/2 and using
c/(t^2+c)<=1, including lambda=0 by direct evaluation. The positive
left Riemann sum of that actual integrand is a finite guarded S/field
word with uniform error bounded by these two tails plus
Lclock(T-epsilon)^2/(2n). Its value is nonnegative. For 0<=u<=U,
the multiplier exp(-u Psi_approx(lambda)) therefore has uniform error
at most U times the Psi error, by the derivative bound of exp(-u z)
on z>=0. This is an actual-clock approximation, with no exact finite-word
claim for Psi and no tail certificate inferred from compact error alone.

There is a genuine positive-law construction attached to these approximants.
Their weights w_j=h exp(-t_j)/2 and scales c_j=3/(4t_j^2) are positive,
and Psi_approx=sum w_j Log(1+c_j lambda). Its multiplier is the Laplace
transform of the SUM of independent Gamma(u w_j,c_j) random variables.
For the supplied actual normal trace-preserving heat semigroup H_t on the
original algebra, integrating H_t against this probability gives a written
normal UCP, trace-preserving operator, retaining any supplied expectation
square of H_t. Gamma convolution in u gives the semigroup law. This uses
the imported Gamma-integral/subordination foundations and the existing
actual heat producer; it does not create a registered native port.

Its total shape is p_atom=u sum w_j. Since exp(-t) decreases, the left
sum has sum w_j>= (exp(-epsilon)-exp(-T))/2. For any fixed u>=u0>0 and
0<r<u0/2, choose epsilon,T to make this lower bound exceed r/u0.
Then the negative-Mellin adapter's missing p_atom>r guard is satisfied.
The actual separate tail constant is
C_atom=product c_j^(-u w_j), not a Gamma-product Mellin formula. Combining
the compact Psi error with the actual-clock tail and this atomic tail
supplies the full three-term inverse-moment bound of the analytic lane.
This gives a concrete guard-preserving atom producer rather than merely
requesting its existence. Optimizing the error, truncation cost and selected
state comparison remains pending.

In fact a uniform atomic tail can be proved for this producer class, so
whole inverse-moment convergence is available. Require h<=1 and fix
u in [u0,U], with 0<r<u0/2. Choose p0 strictly between r and u0/2,
then epsilon,T so u0(exp(-epsilon)-exp(-T))/2>=p0. The decreasing
exponential left sum gives W=sum w_j<=(1+h)/2<=1. Since
Log^+(t)<=t and t exp(-t)<=2exp(-t/2),

    sum w_j Log^+(t_j) <= h sum exp(-t_j/2) <= h+2 <= 3.

Consequently

    C_atom=exp(u W Log(4/3)+2u sum w_j Log(t_j))
           <= exp(U(Log(4/3)+6)).

Thus all these atomic Laplace transforms have the common bound
Cstar lambda^(-p0) for lambda>=1. The actual clock has its separate
uniform bound Cactual lambda^(-u0/2), where Cactual is the maximum of
the pinned continuous c_u on [u0,U]. Refining the compact quadrature
and then increasing the spectral cutoff in the already proved two-tail
Mellin estimate gives uniform convergence of the physical inverse moment
for this fixed r and compact u range. No Gamma oracle is used for the
positive atoms. The Gamma(r) normalizer can separately be bounded by
section2's enclosure and an elementary positive lower integral on [1,2].
This is a scoped whole-observer construction, not total variation, an
optimal approximation complexity or an original state-recovery diagram.

Similarly, approximating the marked beta periods of CM11/CM15 can produce
numerical enclosures, but it does not certify algebraic relations among
special Gamma values, rational Betti maps, or the CM15 cycle target. The
finite-expression separator, the uniform approximation and the arithmetic
period/cycle problem must remain separate typed relations. Reopen the exact
expression question when the language gains a genuine integral, limit,
special-function primitive or a declared stronger observer.

Authority: receiver-local written derivation with imported Euler-integral
and Gamma-transcendence foundations; no Lean proof, no native port and zero
automatic promotions. Independent skepticism is required before admission.
