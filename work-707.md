# Work 707 — Oriented canonical forms refine coefficient recursion

Status: complete. Date: 2026-09-02.

The \(k=1,m=2\) amplituhedra are now equipped with exact differential
forms rather than only rational coefficients.  The executable calculation is
[apoly/oriented_cyclic_canonical_forms.py](apoly/oriented_cyclic_canonical_forms.py),
with archive
[evidence/oriented-cyclic-canonical-forms-v1.json](evidence/oriented-cyclic-canonical-forms-v1.json).

## Triangle form

For a positively oriented affine triangle \(A,B,C\), let
\(\lambda_A,\lambda_B,\lambda_C\) be its barycentric coordinates and

\[
D=\det(B-A,C-A)>0.
\]

Its canonical form in the ambient orientation \(dx\wedge dy\) is

\[
\boxed{
\Omega_{ABC}
=
\frac{dx\wedge dy}
{D\,\lambda_A\lambda_B\lambda_C}.}
\tag{707.1}
\]

Every triangulation of the cyclic polygon is evaluated as the exact sum of
its triangle forms in the rational function field \(\mathbb Q(x,y)\).

For polygon sizes four through seven:

| quantity | exact total |
|---|---:|
| triangulations | 63 |
| oriented triangle terms | 285 |
| triangulation-form equalities | 63 / 63 |
| distinct polygon forms | 4 |
| boundary-edge residue checks | 411 / 411 |
| internal-diagonal cancellation pairs | 222 / 222 |

Thus every triangulation of a fixed polygon produces one and the same
canonical two-form, and every spurious internal diagonal cancels because
its two incident triangles induce opposite orientations.

## The orientation sign

The archive fixes one explicit convention:

- \(dx\wedge dy\) orients the polygon;
- polygon vertices run counterclockwise;
- \(u\) is a positive inward coordinate at an edge;
- the residue is the coefficient of \(du/u\) written on the left; and
- \(s\) runs counterclockwise along the edge.

In barycentric coordinates,

\[
X=(1-s-u)A+sB+uC
\]

has

\[
dx\wedge dy=-D\,du\wedge ds.
\]

Consequently

\[
\boxed{
\operatorname{Res}_{u=0}\Omega_{ABC}
=-\frac{ds}{s(1-s)}.}
\tag{707.2}
\]

The minus sign is not cosmetic.  The residues of this oriented interval
form at its start and end are respectively

\[
-1,\qquad +1.
\]

At every polygon vertex, the incoming edge contributes \(+1\) and the
outgoing edge contributes \(-1\).  Therefore the oriented canonical-form
boundary realizes the cellular law

\[
\boxed{\partial^2=0.}
\tag{707.3}
\]

## Consequence for Theory 48

Work 697's coefficient residues commute because coefficient extraction does
not carry wedge order.  Equation (707.2) shows what must be added before
transporting that result to amplituhedra: an oriented differential form and
an incidence convention.  Canonical recursion now occupies a genuine
object-per-dimension complex:

\[
\text{polygon 2-form}
\xrightarrow{\operatorname{Res}}
\text{edge 1-form}
\xrightarrow{\operatorname{Res}}
\text{signed vertex}.
\]

The equality of triangulated forms is semantic flatness.  The source chain
which witnesses a flip remains a separate proof-relevant object and is the
next Work's target.

## Boundaries retained

- Coefficient residues are not called differential-form residues.
- Equality of form sums does not identify the source triangulations.
- Internal-pole cancellation is not yet called a higher filler.
- The calculation is the bounded cyclic-polygon sector.
- No reflective candidate has been inspected.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import oriented_cyclic_canonical_forms as m; print(m.self_check())'

Frozen report digest:

    68d2fb20303de4d0774faa47b6bb09a858c80ddc2103a3d401bafc3fe8ffc9b1

> **Freeze evidence, not ontology.**
