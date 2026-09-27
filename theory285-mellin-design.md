# Theory285 — Gamma quotient normalization design

Before computation, normalize every literal unit-slope factor Gamma(d*s+a)^e,
d,e in{+1,-1}, a rational, using a=f+n with0<=f<1. Retain the source
occurrence ID, canonical Gamma bases and ALL produced linear factors, their
integer powers and leading signs. Compare net local pole orders directly
from original Gamma factors, independently of the recurrence normal form.

Freeze a grid d,e=+/-1, denominators1,2,3, shifts in[-4,4], points k/6,
-6<=k/6<=6. Include opposite-side collisions, repeated factors, noninteger
relative shifts, denominator zeros, negative slopes and a reversed-sign
hostile. The constructor computes a meromorphic identity and requested local
orders, not convergence, residue coefficients or a native contour.
