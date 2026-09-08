# A nonlinear EML macro detects branch transport in its jets

Status: exact local formulas and guarded finite panels at Work 2059.

On the five-chart logarithm cover, consider the two-node macro

\[
N_n(x,y)=E(x,E_n(x,y))
=e^x-\Log\!\left(e^x-\log y-2\pi i n\right).
\]

The inner branch value is now an argument of the outer logarithm.  Therefore
an integral deck shift is no longer merely an additive output shift.  Across
the five zero-transition overlaps the macro and its two-jet agree literally;
across the unique nonzero seam, its value transition varies with `(x,y)` and
both its gradient and Hessian transitions are nonzero.

This is the first genuinely nonlinear branch sheaf in the reopening lane.
It also corrects the tempting extrapolation from a single EML cell: its
Jacobian descends because its branch discrepancy is constant, whereas a
nested EML macro generally needs the *full transition germ* to transport its
response jets.

All panels keep the inner output away from zero and record the chosen outer
continuation.  They are local germs, not a global analytic section.

Evidence: [local-system certificate](evidence/nonlinear-EML-local-system-v1.json).
