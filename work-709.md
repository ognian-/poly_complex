# Work 709 — The genuine \(\mathcal A_{5,2,2}\) lift fiber is polyhedral

Status: complete. Date: 2026-09-02.

The campaign has moved beyond the \(k=1\) simplex.  The exact positive lift
fiber of Work 706's \(\mathcal A_{5,2,2}\) target is computed in
[apoly/a522_positive_lift_fiber.py](apoly/a522_positive_lift_fiber.py), with
archive
[evidence/A522-positive-lift-fiber-v1.json](evidence/A522-positive-lift-fiber-v1.json).

## Exact gauge and the rank-one lift law

Let

\[
c=(1,-4,6,-4,1),\qquad cZ=0,
\]

and retain the base lift \(C\) and exact target \(Y=CZ\) from Work 706.
Every matrix in the fixed-target gauge has the form

\[
\boxed{
C(a,b)=C+\binom ab c.}
\tag{709.1}
\]

Both rows of any difference between two exact lifts lie in the
one-dimensional kernel of \(Z^{\mathsf T}\), so \((a,b)\) are the complete
lift parameters in this gauge.  Direct symbolic multiplication gives

\[
C(a,b)Z=Y.
\]

There is a useful exterior-algebra reason that the fiber becomes
polyhedral.  Each Plücker coordinate is

\[
\Delta_{ij}(a,b)
=\det(C_i+u c_i,C_j+u c_j),\qquad u=(a,b)^{\mathsf T}.
\]

The quadratic term vanishes because \(u\wedge u=0\).  Hence all ten
\(\Delta_{ij}\) are affine functions of \((a,b)\), and positivity cuts out
an intersection of halfspaces rather than a quadratic region.  This
rank-one lift linearization is a genuine exterior/ETP-to-polyhedral adapter,
not a numerical accident of the chosen point.

## The fiber polygon

The closed positive region is the counterclockwise quadrilateral

\[
\left(-\frac16,-\frac13\right),\quad
\left(\frac1{24},-\frac1{24}\right),\quad
\left(\frac19,\frac29\right),\quad
\left(\frac1{24},\frac5{24}\right).
\tag{709.2}
\]

It is bounded, has exact chart area \(5/144\), and every point still maps to
the same target plane.  Its four edges are cut out, in counterclockwise
order, by

\[
\Delta_{12},\quad\Delta_{34},\quad\Delta_{01},\quad\Delta_{23}.
\tag{709.3}
\]

Thus only consecutive Plücker coordinates supply facets.  The other six
positivity inequalities are not silently discarded: the archive gives an
explicit nonnegative affine certificate for each in terms of the four
active walls.  For example,

\[
\Delta_{02}=\frac54\Delta_{12}+\frac34\Delta_{23},
\qquad
\Delta_{13}=\frac43\Delta_{01}+\frac23\Delta_{12}.
\tag{709.4}
\]

The active wall functions themselves obey

\[
\boxed{
2\Delta_{01}+\Delta_{12}
=\Delta_{23}+2\Delta_{34}.}
\tag{709.5}
\]

All five quadratic Plücker relations for \(\operatorname{Gr}(2,5)\) also
hold identically on the parameter plane.  Equations (709.4) and (709.5)
show two different constraint layers: positive affine redundancy after
restriction to the fiber, and the ambient quadratic Grassmannian ideal.

## Relative incidence is necessary

At three fiber vertices exactly two displayed edge minors vanish.  At
\((-1/6,-1/3)\), however, the entire source column \(C_2(a,b)\) is zero and

\[
\Delta_{02}=\Delta_{12}=\Delta_{23}=\Delta_{24}=0.
\]

The fiber remains an ordinary polygon at that point, but its attachment to
the source positive-Grassmannian boundary has higher incidence.  A bare
fiber vertex therefore does not determine its source stratum.  The relative
observer packet must retain both:

\[
\boxed{
\text{residual polygon incidence}
\quad+\quad
\text{source Plücker vanishing set}.}
\tag{709.6}
\]

This is direct traction for object-per-dimension and relative-dimension
semantics: the same zero-dimensional residual object can carry a
higher-codimension attachment profile in its ambient source.

## Effective–residual reading

The exact fixed target \(Y\) is the effective component.  The quadrilateral
is a two-dimensional provenance residual describing positive source lifts
which semantic evaluation identifies.  Its boundary walls, Plücker ideal,
positive redundancy certificates, and chart area are kept as distinct
observer types.  In particular, the area is chart-dependent and is not yet
an intrinsic metric invariant.

## Boundaries retained

- This is one exact fiber, not a classification of
  \(\mathcal A_{5,2,2}\) fibers.
- The fixed-target matrix gauge is explicit; no gauge-dependent coordinate
  is called intrinsic.
- Positive affine certificates do not replace the Grassmannian relations.
- The residual quadrilateral is not identified with the target
  amplituhedron.
- Its area is not treated as a conserved fold residual.
- Reflection has still inspected no candidate.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import a522_positive_lift_fiber as m; print(m.self_check())'

Frozen report digest:

    64d6073efce04908871f354a561834dd52365228e38965189f3e0630ff7dc889

> **Freeze evidence, not ontology.**
