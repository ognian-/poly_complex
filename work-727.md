# Work 727 — An exact \(\mathcal A_{6,3,2}\) positive lift fiber

Status: complete. Date: 2026-09-02.

The higher-\(k\) control is both cleaner and more discriminating than
expected.  The executable construction is
[apoly/a632_positive_lift_fiber.py](apoly/a632_positive_lift_fiber.py),
with frozen evidence
[evidence/A632-positive-lift-fiber-v1.json](evidence/A632-positive-lift-fiber-v1.json).

## The lift family

Take

\[
Z_{ij}=i^j,\qquad 0\le i\le5,\quad0\le j\le4,
\]

and let \(C\) be the \(3\times6\) Vandermonde matrix with rows of degrees
\(0,1,2\).  Both are totally positive in their declared ordered charts.
The ambient kernel is

\[
c=(1,-5,10,-10,5,-1),\qquad cZ=0.
\]

Every matrix in the selected exact-target gauge is

\[
\boxed{
C(a,b,d)=C+(a,b,d)^{\mathsf T}c.}
\tag{727.1}
\]

Hence \(C(a,b,d)Z=CZ\) identically.  The three lift directions are the three
source rows moving independently along the one-dimensional ambient kernel:

\[
\dim(\text{lift})=3=k\dim\ker Z^{\mathsf T}.
\tag{727.2}
\]

Because (727.1) is a rank-one update, every one of the twenty \(3\times3\)
Plücker coordinates is affine in \((a,b,d)\).

## The positive fiber is a tetrahedron

Exact halfspace intersection gives

\[
f=(1,4,6,4,1)
\]

with vertices

\[
\left(-\frac1{10},-\frac15,-\frac25\right),\quad
\left(-\frac1{30},-\frac19,-\frac4{15}\right),\quad
\left(\frac1{30},\frac1{18},-\frac1{90}\right),\quad
\left(\frac1{10},\frac3{10},\frac9{10}\right).
\]

Only four consecutive Plücker coordinates cut facets:

\[
\Delta_{012},\quad\Delta_{123},\quad
\Delta_{234},\quad\Delta_{345}.
\tag{727.3}
\]

Their affine coefficient matrix has determinant \(1756160\).  Therefore the
fiber canonical form is the simplex form

\[
\boxed{
\Omega_{\mathrm{fib}}
=\frac{1756160\;da\wedge db\wedge dd}
 {\Delta_{012}\Delta_{123}\Delta_{234}\Delta_{345}}.}
\tag{727.4}
\]

Its adjoint degree and physical wall-relation rank are both zero.

## Redundancy rank is not adjoint rank

The remaining sixteen Plücker functions have unique expansions in the
affine basis (727.3), all with nonnegative rational coefficients.  Of those
certificates:

- six use two active walls and vanish on an edge;
- six use three active walls and vanish at a vertex; and
- four use all four active walls and remain positive on the closed fiber.

The full \(20\times4\) Plücker coefficient matrix has a
sixteen-dimensional relation space, while the physical \(4\times4\) wall
matrix has none:

\[
\boxed{
\dim\ker(H_{\mathrm{all}}^{\mathsf T})=16,
\qquad
\dim\ker(H_{\mathrm{phys}}^{\mathsf T})=0.}
\tag{727.5}
\]

This is a crucial type separation.  The canonical adjoint uses irredundant
physical walls.  Relations involving all source Plücker inequalities govern
positive redundancy certificates, not numerator degree.

Likewise, the length-six ambient source circuit, the three-dimensional lift
space, the rank-sixteen redundancy space, and the rank-zero physical wall
space are related observers but not one object.  This fixture decisively
rejects any dimension-only identification among them.

## Scope boundary

This is one exact \(\mathcal A_{6,3,2}\) target and one affine lift gauge,
not a classification.  Its tetrahedral simplicity is valuable as a control:
secondary ambiguity disappears when the physical wall set is already an
affine basis, even though source redundancy remains large.  Work 728 will
compare this rigid certificate point with the nontrivial coefficient fibers
of higher-corank polygons.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import a632_positive_lift_fiber as m; print(m.self_check())'

Frozen report digest:

    42dd0bc26098d46fcfc9a4bc8a54f85d0ef5f6083a65f48646a04a3ca1fb7ad8

> **Freeze evidence, not ontology.**
