# Work 710 — The fiber adjoint is a physical-boundary gate

Status: complete. Date: 2026-09-02.

Work 709's positive lift quadrilateral now carries its exact canonical
differential form.  The executable calculation is
[apoly/a522_fiber_canonical_form.py](apoly/a522_fiber_canonical_form.py),
with archive
[evidence/A522-fiber-canonical-form-v1.json](evidence/A522-fiber-canonical-form-v1.json).

## One form from two triangulations

Let \(h_{ij}=\Delta_{ij}|_{\pi_Z^{-1}(Y)}\) for the four active walls.  The
two triangulations use diagonals

\[
b-2a=0
\qquad\text{and}\qquad
24a-1=0.
\]

Each gives a sum of two exact triangle forms.  Both sums agree, and the
residues of the two incident triangles on either internal diagonal cancel
with opposite orientation.  The common form is

\[
\boxed{
\Omega_F
=
\frac{450(1-4a)\,da\wedge db}
{h_{01}h_{12}h_{23}h_{34}}.}
\tag{710.1}
\]

No triangulation diagonal survives in the denominator.

## The numerator remembers non-incidence

The four facet lines have six pairwise intersections.  Four are the actual
vertices of the fiber.  The two nonincident pairs meet outside the positive
quadrilateral at

\[
(a,b)=\left(\frac14,\frac14\right),
\qquad
(a,b)=\left(\frac14,\frac34\right).
\]

Both lie on the adjoint line

\[
1-4a=0,
\]

which is exactly the numerator of (710.1), up to normalization.  Therefore
the canonical form remembers not just the set of facet equations but which
facets are allowed to meet.

For an ordered pair of wall coordinates \((u,v)=(h_i,h_j)\), exact double
residue gives

\[
\operatorname{Res}_{v=0}\operatorname{Res}_{u=0}\Omega_F
=
\begin{cases}
\pm1,& h_i\cap h_j\text{ is a fiber vertex},\\
0,& h_i,h_j\text{ are nonincident}.
\end{cases}
\tag{710.2}
\]

Reversing the order changes the sign in all six cases.  The adjoint is thus
an exact **physical-boundary gate**: denominator candidates alone would
suggest six codimension-two channels, while the numerator suppresses the
two forbidden ones.

## Source boundaries versus residual boundaries

Six other source Plücker coordinates remain meaningful constraints, and
several vanish at the exceptional fiber vertex identified in Work 709.
But none defines a codimension-one facet of this fiber, and none occurs as a
divisorial pole of (710.1).  Hence

\[
\boxed{
\text{source divisor meets the fiber}
\not\Rightarrow
\text{fiber canonical-form pole}.}
\tag{710.3}
\]

The right question is relative: what is the codimension of that source
boundary *after pullback to the fixed-target fiber*?  This supplies a clean
object-per-dimension rule.  Only codimension-one residual attachments enter
the first residue boundary; higher-codimension source coincidences remain
in the attachment profile and must not be overcounted as facets.

## Consequences for the unified line

This fixture binds four previously separate ideas:

1. **Poly/factorization.** Actual facets appear as denominator factors;
   adjoint zeros remove algebraically possible but geometrically forbidden
   nested factorizations.
2. **Fold.** The effective target is fixed while the residual has its own
   canonical positive geometry and oriented boundary complex.
3. **ETP/exterior algebra.** The rank-one kernel lift made the Plücker walls
   affine; their wedge orientation controls residue signs.
4. **Object per dimension.** Source vanishing sets, residual facets,
   residual vertices, and ordered residues are compatible but not
   interchangeable layers.

This is also a concrete model of what reflectivity should later search for:
an apparent pole pair, an incidence observer declaring it absent, and a
numerator observer supplying the missing cancellation.  The relation was
derived directly here; it has not been selected by reflection.

## Boundaries retained

- The adjoint line is projective/canonical data, not a Euclidean metric.
- A zero nested residue is not called absence of the two source divisors;
  it records their non-incidence in this residual polygon.
- The result concerns the fixed exact fiber, not all amplituhedron fibers.
- Spurious-diagonal cancellation is exhibited algebraically; it is not by
  itself promoted to a source higher filler.
- Coefficient residues are not conflated with oriented form residues.
- Reflection has still inspected no candidate.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import a522_fiber_canonical_form as m; print(m.self_check())'

Frozen report digest:

    93cf8170db5ffa0c0123fc55207ef5d118efd89049afd03bfe2143877e99b627

> **Freeze evidence, not ontology.**
