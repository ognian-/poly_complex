# A genuine four-line surface alternative, with an unchanged index

This is a fresh follow-on from the index729 trigger, not a source-derived
producer. Its question is frozen in surface-rectangle-before-probe.json.
Automatic promotions remain0. It uses the exact Fermat boundary cubic
surface and the same characteristic-zero open threefold, not cubic329.

Set delta=1/10, R=10, |q|=1/10. Let eta=exp(pi*i/3), and let all sector
cube roots below be the analytic roots in the positive sector. For a,b in
{0,1}, the four actual line cylinders, after inserting the nonzero normal
coordinate q, are

    Z=(1, eta*zeta^a*(1+q^3)^(1/3), eta*zeta^b*t, t, q),
    delta <= |t| <= R.

Every coordinate is nonzero, and sum Z_i^3=0. Each parameter boundary
circle at |t|=delta orR is repaired, rather than promoted to a closed
line. At the small radius rotate b continuously from0 to1 with parameterv:

    Z1=eta*zeta^a*[1+q^3+t^3*(1-exp(2pi*i*v))]^(1/3),
    Z2=eta*t*exp(2pi*i*v/3), Z3=t, Z4=q, Z0=1.

At the large radius rotate a with parameteru:

    Z1=eta*exp(2pi*i*u/3)*(1+q^3)^(1/3),
    Z2=eta*zeta^b*t*[1+(1+q^3)*(1-exp(2pi*i*u))/t^3]^(1/3),
    Z3=t, Z4=q, Z0=1.

The small bracket differs from1 by at most3/1000. The large correction
bracket differs from1 by at most2002/10^6. The bracket1+q^3 differs by at
most1/1000. All roots are consequently analytic on the entire compact
parameter sets, uniformly nonzero and in a sector with a large margin.
At u,v=0,1 the repairs meet the line cylinders exactly, including the
retained zeta factors. Both positive phase circles in t andq close.

The eight successive polygon pieces are line(a0,b0) delta->R, large
rotation a0->a1, line(a1,b0) R->delta, small b0->b1, line(a1,b1)
delta->R, large a1->a0, line(a0,b1) R->delta, small b1->b0. Together
with the t-angle and q-angle this is a literal closed T3 map. Its central
surface is the signed rectangle of the four characteristic-zero Fermat
lines; it is an alternate boundary-surface construction.

Contract all small bracket phase corrections. On small repairs the first
coordinate phase remains within less than1/100 of a half-integer (in
third-turn units), so cannot be a deleted center. On large repairs the
phase difference of Z2 andZ3 remains within less than1/100 of a
half-integer, so the two cannot simultaneously be centers. On line
cylinders both properties hold. Thus this contraction is a permitted
phase homotopy. The polygon contracts to the positive unit square
boundary in(a,b), and its phase image is

    (1/2+a, 1/2+b+tau, tau, sigma),   modulo3,

where tau andsigma each traverse a positive circle of length3. The
auxiliary square disk times these two circles has local determinant+1.
It meets precisely the nine centers with a=b=1/2 and integer tau,sigma.
The native chain is therefore

    sum_(t,s=0..2) B_(0,t,t-1,s-1).

All projective reorderings and deck shifts give270 distinct columns of
rank50. Crucially every one lies in the index729 lattice already supplied
by the triple commutators and inherited family: the combined index remains
729. It therefore supplies no additional rational direction and no
integral-debt reduction. Its value is a distinct literal line/collar proof
path and a bounded falsifier of the expectation that these simple surface
rectangles repair the3-primary gap. A triangular or other primitive
surface patch, or a genuine non-chart vanishing sphere, remains a concrete
reopening condition. No period or surface on cubic329 is inferred.
