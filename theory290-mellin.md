# Theory290 — native composition across several Gamma pole walls

Let p,q,M be positive integers, a real, and ell=u+i theta a supplied logarithm.
Set z=s+a and G(s)=Gamma(z)^p Gamma(1-z)^q exp(-s ell). Suppose
delta=(p+q)pi/2-|theta|>0. Shift the upward line Re z=1/2 to Re z=M+1/2.
There are M crossed poles z=n, each of order q. The right-minus-left
normalized contour value equals the SUM of their residues. No pole may be
replaced by an unsigned multiplicity count.

## Exact local formula

For h=z-n, recurrence gives

 G(n-a+h)=(-1)^(nq) h^-q exp((a-n)ell)
   Gamma(1+h)^p Gamma(1-h)^q exp(-h ell)
   product(k+h, k=1..n-1)^(p-q).

Thus the residue is exp((a-n)ell)(-1)^(nq)((n-1)!)^(p-q) times
the coefficient of h^(q-1) in exp(sum b_j h^j), where

 b_1=(q-p)gamma-ell+(p-q)H_(n-1),
 b_j=((p(-1)^j+q)zeta(j)+(p-q)(-1)^(j+1)H_(n-1)^(j))/j, j>=2.

Here H_m^(j)=sum(k^-j,k=1..m), with H_0^(j)=0. The jet order remains
q-1, but every wall has its own sign, factorial factor and harmonic terms.
The local log-Gamma series is the inherited DLMF 5.7.E3 input; recurrence
and the displayed coefficient calculation prove the formula.

## Native analytic bounds

Let C=(2pi)^((p+q)/2), D=max(p-q,0), T>=1. On Re z=j+1/2,
Gamma recurrence and the exact half-line modulus give

 |Gamma(z)^p Gamma(1-z)^q|
 <= C (j+1+|y|)^(jD) exp(-(p+q)pi|y|/2).

For p<q every recurrence denominator has modulus >=|y|>=1; otherwise
bound each numerator by j+1+|y|. The normalized two-tail bound is

 C/pi exp((a-j-1/2)u-delta T)
   sum(k=0..jD) binom(jD,k)(j+1+T)^(jD-k) k!/delta^(k+1).

For caps x in[1/2,M+1/2], Euler's beta inequality and log-convexity give
|Gamma(x+iT)|<=2 sqrt(2pi)(M+2+T)^M exp(-pi T/2).
To bound Gamma(1-x-iT), shift its argument by M+1. Every recurrence
denominator has modulus>=T. The new real part lies in[3/2,M+3/2];
the same beta bound now has ratio at most1 and M+1 recurrence factors.
Hence |Gamma(1-x-iT)|<=sqrt(2pi)(M+2+T)^(M+1) exp(-pi T/2).
Explicitly, the beta comparison uses the anchor y=M+1/2 for the first
factor: Gamma(x)/Gamma(y)<=2 by log-convexity and endpoint values.
For the shifted real part r in[3/2,M+3/2], use y=M+3/2, giving
Gamma(r)/Gamma(y)<=1. Recurrence down to the exact half-line modulus
then gives the stated powers. This supplies the uniform horizontal,
not merely vertical, estimate required by the contour argument.
The sum of both normalized length-M caps is at most

 2^p M C/pi (M+2+T)^(Mp+(M+1)q)
   exp(a u-min(u/2,(M+1/2)u)-delta T).

Both tails and caps tend to zero. The finite rectangle residue theorem,
with right edge upward and left edge downward, proves the claimed native
transfer. Splitting the rectangle into adjacent strips gives the same
sum: intermediate upward/downward contours cancel with their actual signs.
This is an explicit Work2 composition/fold law with retained pole occurrences.

## Scope

The proof covers all positive integer p,q,M. The literal service bounds
each to1..4 and uses the parent bounded rational parser for a,u,theta/pi,T.
It constructs transfer and bounds, NOT an individual contour's closed value.
Independent recurrence checks cover64 pole jets; wrong branch, noninteger
wall counts, omitted fields and decay-sector endpoints reject. General
Fox-H slopes, nonintegral relative shifts and arbitrary pole collisions remain
open. Source inputs: https://dlmf.nist.gov/5.7.E3,
https://dlmf.nist.gov/5.4.E4, https://dlmf.nist.gov/5.12.E1.
`automatic_promotions=0`.
