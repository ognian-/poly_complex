# EML branch kernels transport the shifted BGP cell

Status: guarded metric connection theorem established at Work 2108.

At every noncritical EML panel, write its differential as the nonzero
covector

\[
 f_n=dN_n:\mathbb C^2\longrightarrow\mathbb C.
\]

The ordered Hermitian tangent coordinates give a unit transverse vector and
a unit kernel vector.  Let `F_n` be the frame with those columns.  Define

\[
 U_{nm}=F_m
 \begin{pmatrix}\lVert f_n\rVert/\lVert f_m\rVert&0\\0&1\end{pmatrix}
 F_n^*.                                                   \tag{EB.1}
\]

Then

\[
 f_mU_{nm}=f_n,
 \qquad U_{nm}\ker f_n=\ker f_m,                         \tag{EB.2}
\]

and the frame construction makes the transports strictly flat:

\[
 \boxed{U_{m\ell}U_{nm}=U_{n\ell}.}                     \tag{EB.3}
\]

Thus every sheet change gives a literal morphism square of `A2` arrow
complexes.  Naturality from Work 2106 transports the central-shift cell:

\[
 \mathbb L_{121}(f_n)\cong\mathbb R_{212}(f_n)[2]
 \quad\longrightarrow\quad
 \mathbb L_{121}(f_m)\cong\mathbb R_{212}(f_m)[2].       \tag{EB.4}
\]

All 100 ordered sheet transitions and 500 triples pass.  Outer logarithm
sheets, which leave the first jet unchanged, have identity tangent
transport.  Inner sheets move the projective kernel, but (EB.1) now turns
that movement into a flat metric-framed connection rather than an unnamed
failure.

The metric is load-bearing.  Without the ordered Hermitian frame there is no
preferred map between two kernel lines; many `GL2` intertwiners satisfy the
same row equation.  Nor does (EB.4) identify second jets or nonlinear germs.
The result is a first-order, metric-dependent bridge among EML, BGP,
residual local systems, and the metric lineage.

Evidence: [branch-connection certificate](evidence/EML-BGP-shifted-branch-connection-v1.json).

