# Work 719 — Independent amplituhedron reflection checker

Status: complete. Date: 2026-09-02.

The eight Work 718 candidates have been rebuilt from definitions by
[apoly/amplituhedron_reflective_checker.py](apoly/amplituhedron_reflective_checker.py).
The checker reads the candidate archive only for identifiers and requested
scope; it imports neither the search nor any campaign builder.  Its exact
record is
[evidence/amplituhedron-reflective-checker-v1.json](evidence/amplituhedron-reflective-checker-v1.json).

The verdict is deliberately mixed:

\[
\boxed{4\text{ promoted},\qquad3\text{ rejected},\qquad1\text{ deferred}.}
\]

## Promoted: the quadrilateral wall-circuit theorem

Every labelled convex quadrilateral is affinely equivalent to

\[
(0,0),\quad(1,0),\quad(u,v),\quad(0,1),
\qquad u,v>0,\quad u+v>1.
\]

For its four inward edge functions \(h_i\), let \(W\) be the \(4\times3\)
coefficient matrix and

\[
c_i=(-1)^i\det W_{\widehat i}.
\]

The checker proves symbolically in \(\mathbb Q[u,v,x,y]\) that

\[
W^{\mathsf T}c=0,
\qquad
c=(u(u+v-1),-u,v,-v(u+v-1)),
\]

and that the two halves of this circuit are exactly the canonical adjoint:

\[
N=c_0h_0+c_2h_2=-c_1h_1-c_3h_3.
\]

More strongly, a direct sum of the two triangle canonical forms gives

\[
\Omega_Q=
\frac{N\,dx\wedge dy}{h_0h_1h_2h_3},
\]

so dividing either circuit half by the wall product gives the two
triangulation partial-fraction expansions.  This is not merely a matching
sign vector: the **raw** maximal minors fix the canonical normalization.

For the \(\mathcal A_{5,2,2}\) fiber this specializes to

\[
c=(300,150,-150,-300),
\qquad
N=450(1-4a).
\]

The primitive circuit \((2,1,-1,-2)\) preserves the syzygy but loses the
factor \(150\), confirming that circuit magnitude carries residue
normalization while its sign carries the two positive decompositions.

## Promoted within bounded scope: a secondary factorization fold

The checker independently reconstructs all ten Plücker affine functions
from

\[
C(a,b)=C+(a,b)^{\mathsf T}(1,-4,6,-4,1).
\]

For every inactive function \(v\), the active-wall coefficient solutions

\[
W^{\mathsf T}\lambda=v,qquad\lambda\ge0
\]

are the intersection of

\[
\lambda_0+t(2,1,-1,-2)
\]

with the nonnegative orthant.  The six exact fibers comprise four segments
and two points, with ten endpoints.  Each endpoint is an exact positive
factorization of the same inactive Plücker function.  Thus the same Hodge
circuit controls both:

- the two canonical-form decompositions; and
- the family of alternative positive redundancy certificates.

This is a substantive fold/factorization connection: semantic equality is
the common affine image, while the residual interval retains the choice of
positive proof.

## Promoted only as a five-fixture bridge

Direct reconstruction for cyclic polygons with \(n=4,5,6,7\), and for the
single \(\mathcal A_{5,2,2}\) fiber, gives

\[
\dim\ker Z=\dim\ker W^{\mathsf T}=\deg N.
\]

The four cyclic values are \(1,2,3,4\); the \(\mathcal A_{5,2,2}\) value is
\(1\).  This is now a proved finite atlas relation, not a theorem about all
amplituhedra.  Its first two terms measure alternative source and wall
presentations, while the third measures the algebraic correction required
after boundary denominators are combined.

## Promoted as an adapter, not a novelty claim

Determinant multiplicativity proves, for a square Jacobian and metric \(G\),

\[
\det(J^{\mathsf T}GJ)=\det(G)(\det J)^2.
\]

Consequently metric volume retains \(|\det J|\), while canonical-form
transport retains the oriented factor \(\det J\).  This provides an exact
canonical/metric adapter and locates the lost datum: orientation.  It is a
useful bridge inside the framework, but a standard determinant identity.

## Rejected and deferred controls

- **Rejected:** total lift-fiber dimension is not numerator degree.  The
  \(\mathcal A_{5,2,2}\) values are \(2\) and \(1\).
- **Deferred:** no ETP interpretation or proof constructor has yet been
  given for the Hodge/simplex fillers.  Shared exterior language does not
  type the map.
- **Rejected:** raw EML does not inherit associahedral reassociation:
  \(E(E(0,1),1)=e\), while \(E(0,E(1,1))=0\), with every logarithm evaluated
  on a positive argument.
- **Rejected:** square and pentagon shells do not both vanish.  An explicit
  square has zero tetrahedron shell, whereas the pentagon shell is the
  nonzero oriented boundary of \([01234]\).

These failures are part of the result.  Reflection helped expose the strong
wall-circuit relation, but the checker—not its visibility score—decided what
survived.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import amplituhedron_reflective_checker as m; print(m.self_check())'

Frozen report digest:

    eec49438baee519ce272b7a2421f6af11847a0d6b578330898899458eb1790cc

> **Freeze evidence, promote only independently reconstructed structure.**
