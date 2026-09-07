# A genuine tame strong-shrinking certificate

Status: exact all-scales construction. Date: 2026-09-07.

Let (X=[-1,1]), let the only nondegenerate decomposition element be
(D=[-a,a]), and let every point of (X\setminus D) be a singleton.  Given a
saturated cover (mathcal U), choose a member (U_0) containing (D) and
(a<b<1) with ([-b,b]\subset U_0).  Given the small-image cover
(mathcal V), choose (0<\delta<a) so that ([-\delta,\delta]) lies in one
member of (mathcal V).

There is a unique linear interpolation through

\[
 (-1,-1),(-b,-b),(-a,-\delta),(a,\delta),(b,b),(1,1).       \tag{TIS.1}
\]

Every slope is positive, so (TIS.1) defines an orientation-preserving PL
self-homeomorphism (h_{b,\delta}) of (X).  It is the identity outside
((-b,b)), and

\[
 h_{b,\delta}(D)=[-\delta,\delta],\qquad
 \operatorname{diam}h_{b,\delta}(D)=2\delta.               \tag{TIS.2}
\]

Points in the support and their images both lie in the saturated (U_0);
points outside are fixed.  Singleton decomposition elements are automatically
small in (mathcal V).  Since (delta) is arbitrary, equations (TIS.1--2)
prove the full two-cover Bing condition at every scale.  Since (b) may be
chosen inside any neighbourhood of (D), the decomposition is strongly
shrinkable and the construction fixes the complement of that neighbourhood.

The executable artifact evaluates exact rational instances at four scales and
checks all slopes, support, endpoints, images, and monotone convergence.  The
finite panel illustrates the displayed general proof; it is not being used as
a replacement for its universal quantifiers.

This is the campaign's first genuine positive shrinking certificate.  It also
shows how an attachment-aware fold can become ambient geometry: the fold fibre
must have a collar in which the quotient motion can be absorbed.

> **Freeze evidence, not ontology.**
