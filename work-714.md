# Work 714 — Canonical geometry survives nonaffine projective distortion

Status: complete. Date: 2026-09-02.

The metric/canonical gate is now tested under a genuinely projective, not
merely affine, change of realization.  The executable panel is
[apoly/projective_canonical_metric_gate.py](apoly/projective_canonical_metric_gate.py),
with archive
[evidence/projective-canonical-metric-gate-v1.json](evidence/projective-canonical-metric-gate-v1.json).

## Declared projective deformation

In homogeneous coordinates use

\[
M=
\begin{pmatrix}
10&1&0\\
0&10&0\\
0&0&10
\end{pmatrix},
\qquad \det M=1000>0.
\]

On the selected affine chart this is

\[
\phi(x,y)
=\left(\frac{10x}{10+x},\frac{10y}{10+x}\right).
\tag{714.1}
\]

All moment-curve polygon vertices for \(n=4,5,6,7\) stay in the chart with
positive denominator.  The ordered chirotope signs of all 69 vertex triples
are preserved.  Three independent homogeneous-bracket ratios available for
\(n\ge5\) are also preserved exactly.

An affine map fitted to the first three noncollinear vertices fails already
on the fourth in every polygon.  Thus the control is genuinely nonaffine.

## Canonical form covariance

The inverse chart map is

\[
x=\frac{10X}{10-X},
\qquad
y=\frac{10Y}{10-X},
\]

with inverse Jacobian determinant

\[
\det\frac{\partial(x,y)}{\partial(X,Y)}
=\frac{1000}{(10-X)^3}.
\]

For every one of the 63 cyclic-polygon triangulations, direct exact
reconstruction gives

\[
\boxed{
\Omega_{\phi(P)}(X,Y)
=
\Omega_P\!\left(\phi^{-1}(X,Y)\right)
\frac{1000}{(10-X)^3}.}
\tag{714.2}
\]

All triangulations of each deformed polygon still give one form.  Equation
(714.2) is projective naturality of the differential form, including its
Jacobian—not equality of raw coefficient strings in unrelated charts.

## Euclidean data changes at every tested scale

For each polygon:

- the squared edge-length ratios are nonuniform;
- the full angle-invariant profile changes; and
- the pullback metric \(J_\phi^{\mathsf T}J_\phi\) differs between the first
  and last vertex.

The distortion is therefore not a hidden similarity.  Unlike Work 711's
linear source gauge, it cannot even be described by one constant Gram
matrix.  The appropriate metric residual is a field

\[
\boxed{
\Delta_\phi(x,y)
=J_\phi(x,y)^{\mathsf T}J_\phi(x,y)-I.}
\tag{714.3}
\]

The canonical form transports exactly while (714.3) varies over the
carrier.  This strengthens the fold answer: when exact isometry fails, the
lost information can be retained as a position-dependent metric residual,
not forced into the canonical observer.

## The gate ladder

Together with the frozen controls, the evidence now separates four levels:

\[
\boxed{
\text{canonical boundary/form}
\;|\;
\text{projective realization and chirotope}
\;|\;
\text{affine realization}
\;|\;
\text{Euclidean isometry}.}
\tag{714.4}
\]

The separator bars are gates, not asserted implications in both directions.
The new panel has canonical and projective exactness but fails affinity and
isometry.  The associahedral control retains 84 canonical facet residues,
only 45 affine product maps, and only 15 isometries; 39 canonical rows are
nonaffine and 30 more are affine but nonisometric.  The \(\mathcal A_{5,2,2}\)
fiber independently retains its canonical form under a nonconformal linear
gauge.

This places amplituhedron and associahedron geometry on the same *typed
comparison ladder* without identifying their spaces.

## Boundaries retained

- The projective map, affine chart, and Euclidean metric are all declared.
- Projective naturality is not called metric invariance.
- Chirotope preservation does not determine lengths or angles.
- Canonical boundary recursion can exist even when no compared projective
  realization has been supplied.
- The position-dependent metric residual is optional observer data, not a
  new canonical-form coefficient.
- Reflection has still inspected no candidate.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import projective_canonical_metric_gate as m; print(m.self_check())'

Frozen report digest:

    6baa53d8fcc5808601d96c3cf82a208462640b3d2328b6c196739cbe7f53a0cb

> **Freeze evidence, not ontology.**
