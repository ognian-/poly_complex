# Exact cotangent graph-brane theorem

Status: native exact calculation. Date: 2026-09-05.

Let (Q=T^2), with angular coordinates (x,y), and write

\[
 \lambda=p_x,dx+p_y,dy,qquad \omega=d\lambda.
\]

For

\[
 f_{a,b}(x,y)=\cos(x-a)+\cos(y-b),
\]

define (O_Q={p=0}) and

\[
 L_{a,b}^{\varepsilon}=\operatorname{graph}(\varepsilon df_{a,b})
 =\{p_x=-\varepsilon\sin(x-a),
     p_y=-\varepsilon\sin(y-b)\}.
\]

The pullbacks of the Liouville form are

\[
 \lambda|_{O_Q}=0,qquad
 \lambda|_{L_{a,b}^{\varepsilon}}=\varepsilon,df_{a,b}.
\]

Consequently both are exact Lagrangians, with primitives (0) and
(arepsilon f_{a,b}). Their intersections are the four points

\[
 (a,b),\quad(a+\pi,b),\quad(a,b+\pi),\quad(a+\pi,b+\pi),
\]

with Morse indices (2,1,1,0). The Hessian is diagonal with entries
(-\cos(x-a),-\cos(y-b)), so its determinant is (pm1) at every critical
point. Every intersection is transverse for every (arepsilon\ne0).

Exactness has a precise analytic consequence. A sphere has zero symplectic
area because (omega) is exact. A disk with boundary on either single brane
also has zero area because the boundary integral of its exact primitive
vanishes. Hence no nonconstant pseudoholomorphic sphere or single-brane disk
bubble occurs in this chart. This does **not** supply strip compactness on the
noncompact cotangent bundle, regularity, or a comparison with gradient flow;
those require the separate source contract.

The graph is joined to the zero section by the exact graph isotopy
(t\mapsto\operatorname{graph}(t\varepsilon df_{a,b})). Orientation, spin,
and grading choices are retained as brane data rather than inferred from the
underlying subsets.

> **Freeze evidence, not ontology.**
