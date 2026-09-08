# Associahedral and GKZ data acquire projective toric and Kähler carriers

Status: exact smooth pentagon realization and guarded GKZ lift at Work 2134.

The lattice pentagon

\[
 P=\operatorname{conv}\{(0,0),(2,0),(2,1),(1,2),(0,2)\}             \tag{2134.1}
\]

has the face poset of the two-dimensional associahedron: its five vertices
can be addressed by the five triangulations of a convex pentagon and its
edges by flips.  Its primitive inward normal rays form a complete smooth fan,
since every consecutive determinant is one.  Therefore `P` defines a smooth
projective toric surface `X_P`.

This is one lattice realization of the associahedral combinatorics, not a
claim that every metric or secondary realization is canonically identical.
The surface has five torus fixed points and Chow ranks `(1,3,1)`; the middle
rank is `#rays-rank(N)=3`.  Its ray complex is a five-cycle, so its
Stanley--Reisner ideal has the five nonedge quadratic generators.

## GKZ lift

For any finite integral feature set `g_T` and positive weights `a_T`, put

\[
 K(\theta)=\log\sum_T a_Te^{\langle\theta,g_T\rangle}.              \tag{2134.2}
\]

Then

\[
 \nabla K=\mathbb E_\theta[g],\qquad
 \nabla^2K=\operatorname{Cov}_\theta(g).                           \tag{2134.3}
\]

This is the positive-real log-sum-exp chart of the projective toric monomial
embedding determined by the `g_T`; its gradient lies in their convex hull.
At the barycentre of (2134.1) with equal weights, the exact covariance is

\[
 \begin{pmatrix}4/5&-1/5\\-1/5&4/5\end{pmatrix},
\]

which is positive definite.  Changing positive weights changes the metric
while retaining the same feature polytope/fan.  An integral affine coordinate
change transports covariance by congruence.

For a convex `n`-gon, the GKZ secondary polytope has associahedral
combinatorics.  Work 944's 14 triangulation features of a hexagon span rank
three, exactly the dimension `6-3`, and its covariance is the Kähler metric
of this finite toric chart.  This turns that earlier metric from a free
statistical analogy into a guarded projective-toric realization.

## Unified consequence

- poly/factorization supplies the monomial embedding and Newton/secondary
  polytope;
- fold supplies triangulation flips and coarsen/refine routes;
- object-per-dimension supplies faces, orbit strata, and normal directions;
- metrics supply the Hessian response retained beyond fan combinatorics;
- ETP supplies higher coherence among flip/relation paths.

The amplituhedron and general positive geometries may share boundary and
canonical-form technology, but they are not declared toric by this result.

## Boundary

The selected pentagon is a smooth projective realization with associahedral
face type.  Work 944 supplies a finite positive chart, not a global Kähler
classification.  Canonical metrics, arbitrary secondary fans, singular
toric varieties, and amplituhedron equivalence remain open.

> **Freeze evidence, not ontology.**  Face type, lattice realization,
> projective embedding, weights, and Hessian metric remain separate knobs.

