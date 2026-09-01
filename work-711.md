# Work 711 — Naturality separates canonical and metric residuals

Status: complete. Date: 2026-09-02.

The \(\mathcal A_{5,2,2}\) fixture now has a complete typed
effective–residual packet and two independent change-of-basis tests.  The
executable calculation is
[apoly/amplituhedron_effective_residual_naturality.py](apoly/amplituhedron_effective_residual_naturality.py),
with archive
[evidence/amplituhedron-effective-residual-naturality-v1.json](evidence/amplituhedron-effective-residual-naturality-v1.json).

## Two distinct naturality laws

For an invertible target-coordinate change \(G\), transform both

\[
Z\longmapsto ZG,
\qquad
Y\longmapsto YG.
\]

Then

\[
C'ZG=YG
\quad\Longleftrightarrow\quad
C'Z=Y.
\tag{711.1}
\]

The fixed-target lift fiber, its parameter inequalities, and its provenance
are literally unchanged.  Ordered maximal minors of \(Z\) scale by
\(\det G>0\), so positivity is retained.

A positive source gauge change \(H\in GL^+(2)\) acts differently:

\[
C+u c^{\mathsf T}
\longmapsto
HC+(Hu)c^{\mathsf T}.
\tag{711.2}
\]

Thus residual coordinates transform by \(u'=Hu\), all source Plücker
coordinates scale by \(\det H\), and the fiber polygon is transported
linearly.  Exact triangle-form reconstruction verifies

\[
\boxed{
\Omega_{HF}(u')
=
\Omega_F(H^{-1}u')/\det H.}
\tag{711.3}
\]

Equation (711.3) is coefficient notation for equality of the pulled/pushed
top differential form.  The canonical observer is natural, not numerically
fixed in every chart.

## The fold retains lost metric information

Equip source matrices with the Frobenius metric.  The rational orthogonal
projector onto the row space detected by \(Z\) is

\[
P=Z(Z^{\mathsf T}Z)^{-1}Z^{\mathsf T}.
\]

For this fixture the base lift is already the unique minimum-norm lift:

\[
YP_Z=C,
\qquad
P_Z=(Z^{\mathsf T}Z)^{-1}Z^{\mathsf T}.
\]

The circuit has squared norm

\[
\langle c,c\rangle=70,
\]

and is orthogonal to the effective row space.  Consequently every lift has
the exact Pythagorean split

\[
\boxed{
\|C+u c^{\mathsf T}\|_F^2
=35+70(a^2+b^2).}
\tag{711.4}
\]

This is a concrete answer to the earlier metric-loss question.  The fold to
the target does not have to pretend that length was preserved.  It can
retain the discarded component as a residual quadratic form.  Under the
nonconformal source gauge

\[
H=\begin{pmatrix}2&1\\0&1\end{pmatrix},
\]

the split becomes

\[
\|H(C+u c^{\mathsf T})\|_F^2
=120+70\bigl((2a+b)^2+b^2\bigr).
\tag{711.5}
\]

The metric residual has transformed by \(H^{\mathsf T}H\); it has not been
erased.

## Canonical persistence does not imply isometry

For the same \(H\):

- the quadrilateral area scales by \(\det H=2\);
- all four squared edge lengths change nonuniformly;
- all four angle invariants change; yet
- the canonical form satisfies (711.3) exactly.

Therefore

\[
\boxed{
\text{canonical naturality}
\not\Rightarrow
\text{Euclidean isometry or conformality}.}
\tag{711.6}
\]

The typed packet makes the positive statement just as important as the
separation: canonical geometry survives, while metric distortion survives
as its own quadratic observer.

## Unified consequence

The amplituhedron adapter now realizes the fold pattern at three levels:

\[
\begin{array}{c|c|c}
\text{observer}&\text{effective part}&\text{residual part}\\\hline
\text{algebraic}&Y&u c^{\mathsf T}\\
\text{positive/canonical}&\pi_Z(C')&F,\Omega_F\\
\text{metric}&\|C\|_F^2&70\|u\|^2.
\end{array}
\]

This is not one universal conservation law imposed on every observer.  It is
a compatible family of typed transport laws.  The Hodge circuit controls
the algebraic kernel, the positive domain restricts it to a residual
geometry, the canonical form orients that geometry, and the Gram projector
records the metric energy that semantic evaluation forgets.

## Boundaries retained

- The orthogonal split depends on the declared Frobenius metric.
- Target-coordinate naturality and source-gauge naturality are not
  conflated.
- Canonical form equality is not called metric equality.
- A positive determinant is required for orientation/positivity transport.
- The minimum-norm coincidence \(C=YP_Z\) belongs to this fixture.
- Reflection has still inspected no candidate.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import amplituhedron_effective_residual_naturality as m; print(m.self_check())'

Frozen report digest:

    d2d9450ca499b30106f0907d33196724452a499aa95f65ceeacc9eacacfa287d

> **Freeze evidence, not ontology.**
