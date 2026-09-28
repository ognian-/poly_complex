# Theory306 — permitted-operation certificates, not a root oracle

For exact rational R,rho,a,b,t on the singular determinant chart, the actual
two-row incidence matrix M has rank one and Frobenius norm one. First require
the circle guards and w in im(M). Then x0=M^t w is the minimum-norm solution.
For a nonzero row (a0,b0), put n=(-b0,a0)/sqrt(a0^2+b0^2) and D=1-|x0|^2.
For D>=0 the full set of unit solutions is x0 +/- sqrt(D)n (one when D=0).

The new constructor emits an addressed, replayable trace using only the
explicitly declared operations rational, addition, multiplication, nonzero
division and nonnegative square root. It derives M,w,x0,D and both directions
from the original inputs; it does not insert the computed roots as new
constants. It independently checks them in the inherited native circle/mark
receiver. Removing square root from the allowed list rejects the recorded
two-lift construction, rather than silently adjoining an operation.

This is the standard idealized arithmetic/square-root construction model.
We do not supply physical ruler-motion paths or claim minimal operations.
In particular success at this singular chart does not solve an arbitrary
elimination polynomial, implement an unrestricted neusis selector, or bypass
the second-order motion obstruction of theory306-deformation.md. Failure of
the declared trace under a smaller operation set is not an impossibility
theorem for every trace in that set. Work2 retains all three questions:
root existence, native real placement, and a supplied permitted construction.
