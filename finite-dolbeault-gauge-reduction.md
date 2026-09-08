# Finite Dolbeault gauge reduction

Let `N=E12`, so `N^2=0`, and put `A=N dbar(z)`.  The polynomial matrix

\[
g=I-\bar zN,\qquad g^{-1}=I+\bar zN
\]

satisfies `dg+A g=0` exactly.  Hence the transformed connection is zero.
The calculation is symbolic over rational polynomial coefficients; no
floating-point evaluation or analytic solver is involved.

The nilpotence condition is active.  Replacing `N` by the identity while
retaining the linear ansatz leaves residual `-bar(z) I`.  Thus the macro is
a guarded finite gauge reduction, not a universal formula.  It models the
shape of the transverse step in the source proof but neither supplies
Block's analytic gauge theorem nor justifies shrinking a polydisc.

