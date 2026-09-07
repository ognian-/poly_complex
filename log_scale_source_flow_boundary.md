# Log-scale source-flow boundary

Status: exact first-response limit; naïve tropical dynamics obstructed.
Date: 2026-09-07.

Put (w=-\log\beta), (r=B\beta), and
(	heta_v=\arg(z+r_v)), where (z=x+iy), (y>0).  The exact source flow is

\[
 \dot w=-B^{\mathsf T}\theta(B e^{-w}).                    \tag{LSF.1}
\]

Translate toward the zero representation by (w\mapsto w+c\mathbf1).  Since
(B^{\mathsf T}\mathbf1=0), Taylor expansion of the argument gives

\[
 \lim_{c\to\infty}e^c\dot w(w+c\mathbf1)
 =\kappa B^{\mathsf T}B e^{-w},\qquad
 \kappa={y\over x^2+y^2}.                                  \tag{LSF.2}
\]

Thus the unrescaled log field degenerates to zero.  Its first response is an
orientation-sensitive smooth exponential field, not a piecewise-linear
min-plus flow.  Tropical support is therefore an asymptotic skeleton, not a
complete dynamics.  The missing datum is precisely a response jet together
with the signed edge Gram matrix.

On the equal-arm invariant rays this also distinguishes geometry:
(t\beta\to1/\kappa) for a chain and
(t\beta\to1/(3\kappa)) for a source fork.  This last conclusion uses the
forest convergence already proved in Work 1702 and the scalar asymptotic
ODE lemma.

> **Freeze evidence, not ontology.**
