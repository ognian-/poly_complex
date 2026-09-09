# EML discrete differential/integral laboratory

Status: established at Work 2207.

On the oriented triangle cycle, a vertex function `f=(f0,f1,f2)` has

`df=(f1-f0,f2-f1,f0-f2)`.

Every exact one-cochain has zero period.  The EML logarithm branch cocycle
`(0,0,1)` has period one and no single-valued primitive; the zero-period
cochain `(1,-2,1)` integrates to `(0,1,-1)` up to a constant.  Constants of
integration are therefore `H0`, while the branch period is the `H1`
obstruction.

Fill the cycle by one oriented face.  Discrete exterior differentiation is
`d omega(face)=omega01+omega12+omega20`, and Stokes is the same equality
viewed as pairing with its boundary.  The unit log period becomes curvature
one and prevents extension across a face containing the branch locus.
Reversing orientation changes both sides' signs.

On an interval, `f=(2,5)` gives `integral df=3=f(5)-f(2)`, the finite
fundamental theorem.  This realizes object-per-dimension as values on
vertices, differentials on edges, curvature on faces, and integration by
pairing with chains.  It is discrete finite calculus, not analytic
quadrature or a path-integral convergence result.
