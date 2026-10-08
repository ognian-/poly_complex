# Effective actual Thorin quadrature and the law-chart boundary

The original normalized clock has c=sqrt(3)/8,b=sqrt(3)/2 and

`Psi(a)=2c integral_0^infinity exp(-bt) log(1+a/t²) dt`,
`Psi'(a)=2c integral_0^infinity exp(-bt)/(a+t²) dt`, for a>0.

This is the actual Thorin measure after lambda=t². Its total mass is2c/b=1/2.
It is not the law mu_u of the subordinating random time. In particular its
finite node weights do not become atom masses of mu_u, whose mean is infinite.

The native constructor produces rational outward enclosures of both integrals.
Square root bounds come from integer-square-root inequalities. For exp(-x)
it bounds exp(x) by its positive Taylor sum plus a geometric remainder,
then reverses inequalities under reciprocation. For log(x), first scale x into
[1,2), then use the positive atanh series with an explicit geometric tail.
Rounding is always outward. These are rational bounds, not floating checks.

The integrands are positive decreasing on their declared intervals, so
right/left rectangles give lower/upper sums. For eta>0,

`integral_0^eta exp(-bt) log(1+a/t²) dt
 <= eta [log(1+a/eta²)+2]`.

Indeed `1+a/t² <= (1+a/eta²)(eta/t)²` there, and
integral_0^eta log(eta/t)dt=eta. For R>eta, the missing clock tail is at most
`a exp(-bR)/(bR²)`. For the derivative, rectangles start at0 and the tail is
at most `exp(-bR)/(b(a+R²))`. Multiplying by the enclosing2c gives literal
certified remainder fields. Independent sqrt bounds select b endpoints in
the correct monotone directions.

Every retained Thorin cell supplies an actual squared midpoint and bounds on
its actual measure mass. Error fields retain the near-zero omission, within-cell
oscillation and infinite tail. The64-cell a1 fixture bounds Psi between
0.593836066846 and1.106959468932 and Psi' between0.264031316667 and
0.318164627621. This deliberately coarse clock enclosure becomes narrower
with the declared128-cell/eta1/128 resource. Accuracy is a resource choice;
no highprecision numerical value is substituted for a certificate.

This supplies effective bounded Stein multiplier/Thorin-clock data without
a first-moment assumption. It does not supply actual mu_u law-cell masses,
a coercive law-chart inverse, an identifiability theorem for finitely many
measurements, a Fox-H representation, or the original Gamma jump observer
adapter on every domain. Those distinct facets remain on the successor.

The question, implementation, tests, independent review and literal fixture
are under campaign-code/theory358. automatic_promotions=0.
