# Work 708 — The minimal fiber is a circuit filler

Status: complete. Date: 2026-09-02.

The first amplituhedron fold has now produced a proof-relevant object which
is invisible after semantic evaluation.  The executable calculation is
[apoly/minimal_amplituhedron_circuit_fiber.py](apoly/minimal_amplituhedron_circuit_fiber.py),
with archive
[evidence/minimal-amplituhedron-circuit-fiber-v1.json](evidence/minimal-amplituhedron-circuit-fiber-v1.json).

## The circuit

Let \(n=m+2\) and put

\[
 Z_i=(1,i,i^2,\ldots,i^m),\qquad i=0,\ldots,m+1.
\]

The signed-maximal-minor, or cofactor/Hodge, vector is

\[
 c_i=(-1)^i\det Z_{\widehat i}.
\]

It spans \(\ker Z^{\mathsf T}\).  For consecutive moment-curve nodes its
primitive normalization is

\[
\boxed{c_i=(-1)^i {m+1\choose i}.}
\tag{708.1}
\]

Indeed, for every coordinate degree \(0\le r\le m\),

\[
 \sum_{i=0}^{m+1}(-1)^i{m+1\choose i}i^r=0,
\]

the vanishing \((m+1)\)-st finite difference of a degree-\(r\) polynomial.
This explains, rather than merely extends, the alternating-binomial pattern
noticed in Work 706.

## Two triangulations and one filler

Write \(F_i=[0\cdots\widehat i\cdots m+1]\) for the image of the \(i\)-th
oriented source facet.  The positive and negative circuit supports select

\[
 T_+=\{F_i:i\text{ even}\},
 \qquad
 T_-=\{F_i:i\text{ odd}\}.
\]

These are the two circuit triangulations of the cyclic image.  But their
difference is not an invented relation cell: it is already the cellular
boundary of the source simplex,

\[
\boxed{
 \partial[0\cdots m+1]
 =\sum_i(-1)^iF_i
 =T_+-T_- .}
\tag{708.2}
\]

Thus the oriented source \((m+1)\)-simplex is an explicit higher filler for
the image triangulation flip.  The map sends its boundary relation to

\[
 \Omega(T_+)-\Omega(T_-)=0,
\tag{708.3}
\]

while the source object retains *why* the equality holds.

Dimensions \(m=1,2,3,4\) were checked exactly.  In every row:

- the cofactor circuit equals (708.1);
- both simplex families have normalized volume equal to the entire cyclic
  polytope;
- their rational canonical top-form sums are identical; and
- the source boundary has precisely the signs in (708.2).

The normalized target volumes are respectively

\[
2,\quad 8,\quad 96,\quad 4608.
\]

No numerical sampling enters these equalities.

## Fiber provenance

For the source barycenter \(\lambda\), all lifts of its target on the
one-dimensional fiber are

\[
 \lambda(s)=\lambda+s c.
\]

Intersecting this line with the nonnegative simplex gives a closed interval.
Its lower endpoint hits facets indexed by the positive circuit support, and
its upper endpoint hits facets indexed by the negative support.  Direct
matrix multiplication verifies

\[
 Z^{\mathsf T}\lambda(s_-)
 =Z^{\mathsf T}\lambda
 =Z^{\mathsf T}\lambda(s_+).
\]

The circuit therefore has three simultaneous, typed readings:

\[
\boxed{
\begin{array}{ccl}
\text{linear/Hodge}&:&Z^{\mathsf T}c=0,\\
\text{combinatorial}&:&\operatorname{sign}(c)\text{ selects }T_+,T_-,\\
\text{fiber/proof}&:&c\text{ joins opposite source-boundary witnesses.}
\end{array}}
\tag{708.4}
\]

This is the first direct amplituhedron instance of the unified fold law:
the effective image retains the common canonical form, while the residual
fiber retains source provenance and an actual filler for semantic flatness.
It also gives object-per-dimension genuine content: image \(m\)-simplices,
their \(m\)-form, source \((m+1)\)-cell, and its boundary relation are
different compatible objects rather than labels forced into one dimension.

## Boundaries retained

- The executable canonical-form comparison is bounded to \(m\le4\).
- A source filler is not inferred from arbitrary spurious-pole cancellation;
  here it is exhibited as the simplex boundary.
- Circuit signs are oriented-combinatorial data, not Euclidean metric data.
- Equality of image forms does not delete either source triangulation.
- This minimal \(k=1\) circuit is not promoted to all amplituhedra.
- Reflection has still inspected no candidate.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import minimal_amplituhedron_circuit_fiber as m; print(m.self_check())'

Frozen report digest:

    db040285f65e170e5105c809d01fbfa4a1c999f924b8472c32cfe164edeef593

> **Freeze evidence, not ontology.**
