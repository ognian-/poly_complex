# Theory289 — unequal Gamma powers admit a native contour transfer

Let p,q≥1 be integers, a real, ell=u+i theta a SUPPLIED logarithm, and
G(s)=Gamma(s+a)^p Gamma(1−s−a)^q exp(−s ell). Put z=s+a. Orient both
vertical lines Re z=1/2 and3/2 upward. If

    delta=(p+q)pi/2−|theta|>0,

both normalized integrals exist absolutely and their right-minus-left
difference equals the residue at z=1, a pole of order q. The formula
below and explicit vanishing cap bounds prove a native deformation, not
merely a formal residue. Unequal p,q cannot be silently replaced by a
paired sine power.

## Residue and multiplicity

For h=z−1, Gamma(−h)=−Gamma(1−h)/h. The residue is

    (−1)^q exp((a−1)ell) [h^(q−1)] exp(
      ((q−p)gamma−ell)h
      + Σ(n≥2) (p(−1)^n+q) zeta(n) h^n/n).

This follows from the convergent local log-Gamma series, for |h|<1.
See [DLMF 5.7](https://dlmf.nist.gov/5.7.E3). The coefficient requires
exactly the (q−1)-jet. For q=1 the polynomial is −1; for q=2 it is
(2−p)gamma−ell. For q=3 it is minus
`L²/2+(p+3)zeta(2)/2`, with L=(q−p)gamma−ell in each case. For q=4 it is
`L³/6+L(p+4)zeta(2)/2+(4−p)zeta(3)/3`.
In particular removing the unpaired factor changes the p=1,q=2 residue
by gamma relative to p=q=2. Erasing multiplicity loses response order.

## Explicit bounds without an unspecified Stirling constant

Set C=(2pi)^((p+q)/2), D=max(p−q,0), T≥1. The exact
[half-integer identity](https://dlmf.nist.gov/5.4.E4) bounds each Gamma
modulus on Re z=1/2 by sqrt(2pi)exp(−pi|Im z|/2). On Re z=3/2,
recurrence contributes `(y²+1/4)^((p−q)/2)`, bounded for |y|≥1 by
`(1+|y|)^D`. Thus each line c=1/2,3/2 has normalized two-tail bound

    C/pi exp((a−c)u−delta T)
      Σ(k=0..D) binom(D,k)(1+T)^(D−k) k!/delta^(k+1).       (1)

For the horizontal caps use the [Euler beta integral](https://dlmf.nist.gov/5.12.E1):
for 1/2≤sigma<3/2,
`|Gamma(sigma+iy)|≤Gamma(sigma)/Gamma(3/2) |Gamma(3/2+iy)|`.
Indeed take the absolute value of B(sigma+iy,3/2−sigma) and use its
positive real beta bound. The endpoint follows directly. Log-convexity
of positive Gamma, itself obtained from Euler's integral by Hölder,
gives Gamma(sigma)≤sqrt(pi), so the ratio is ≤2.

Uniformly in 1/2≤x≤3/2 and |y|=T≥1 this implies

    |Gamma(x+iy)|≤2(1+T)sqrt(2pi)e^(−pi T/2),
    |Gamma(1−x−iy)|≤4sqrt(2pi)e^(−pi T/2),

where the second bound uses Gamma(2−z)/(1−z) and |1−z|≥T.
The sum of the two normalized length-one cap integrals is therefore ≤

    2^p 4^q C/pi (1+T)^p
       exp(a u−min(u/2,3u/2)−delta T).                     (2)

(1) and (2) tend to zero. The positively oriented rectangle has the
right edge upward and left edge downward, giving exactly the declared
right-minus-left sign. There is just one pole in the strip; finite
segments of the two lines are pole-free. This proves the theorem.

## Native service and limits

The literal executor `unequal-gamma-contour-exact` accepts p,q=1..4,
rational a,u,theta/pi,T within the inherited bounded rational parser,
and the supplied-log branch. It returns the residue, positive decay and
both actual analytic bounds. It does NOT compute either contour's closed
value. The proof covers every positive integer p,q; that wider theorem
is not misreported as executor support. Strict sector boundaries reject.
There is no general Fox-H, nonintegral slope, arbitrary crossing lattice,
or solid/topological tensor claim. See [exact evidence](theory289-mellin.json)
and the frozen design. automatic_promotions=0.
