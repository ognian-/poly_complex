# Nodal metric and moment observers

Status: active notebook. Date: 2026-09-07.

## 1. Smoothing has a conical minimum energy

On the fibre \(xy=q\subset\mathbb C^2\), use the Euclidean energy

\[
 E(x,y)=|x|^2+|y|^2.
\tag{NMM.1}
\]

### Proposition 1 (exact nodal fibre cost)

For every \(q\in\mathbb C\),

\[
 \min_{xy=q}E(x,y)=2|q|.
\tag{NMM.2}
\]

For \(q\ne0\), equality holds exactly when
\(|x|=|y|=\sqrt{|q|}\) and the phases multiply to that of \(q\). The
minimizer set is a circle. At \(q=0\), the unique minimum is \((0,0)\).

Proof. Put \(r=|x|^2>0\). Then \(|y|^2=|q|^2/r\), and

\[
 r+\frac{|q|^2}{r}-2|q|
 =\frac{(r-|q|)^2}{r}\ge0.
\tag{NMM.3}
\]

The zero fibre is immediate. \(\square\)

The optimized energy is conical at the boundary: \(2|q|\) is not
differentiable at \(q=0\) as a function on the real two-plane. The Euclidean
distance of an optimal point from the origin is \(\sqrt{2|q|}\), so the
minimizing lift is only radial Holder-\(1/2\) at the node. This is a native
stratified response, not a missing ordinary Hessian.

The circle of minimizers is a phase/framing fibre. Quotienting it gives the
scalar cone; retaining it preserves how the two node branches share phase.

## 2. A graph-adapted potential preserves the original metric exactly

Write \(r=q-xy\). There are two natural ambient potentials:

\[
 \Psi_\tau=|x|^2+|y|^2+\tau|r|^2,
 \qquad
 \Phi_\tau=\Psi_\tau+|q|^2,
 \qquad \tau>0.
\tag{NMM.4}
\]

The second is the identity-coordinate potential frozen as the initial hostile
model in Work 1614. The first is the graph-adapted repair suggested by the
general nonlinear theorem of Theory 86.

### Theorem 2 (strict Kahler graph repair)

The holomorphic map

\[
 (x,y,q)\longmapsto(x,y,r=q-xy)
\tag{NMM.5}
\]

is a global polynomial coordinate change with determinant one. In these
coordinates \(\Psi_\tau=|x|^2+|y|^2+\tau|r|^2\), hence it is globally
strictly plurisubharmonic. Explicitly, its Levi form on
\((\alpha,\beta,\gamma)\) is

\[
 |\alpha|^2+|\beta|^2+
 \tau|\gamma-y\alpha-x\beta|^2>0
\tag{NMM.6}
\]

for every nonzero tangent vector.

On the graph \(q=xy\),

\[
 \Psi_\tau|_{r=0}=|x|^2+|y|^2,
 \qquad
 \Phi_\tau|_{r=0}=|x|^2+|y|^2+|xy|^2.
\tag{NMM.7}
\]

Thus \(\Psi_\tau\), not the identity-coordinate \(\Phi_\tau\), gives exact
metric and normalized-moment pullback for any equivariant action preserving
the graph. Both are valid Kahler metrics, but they answer different
questions. The normal coordinate \(r\) has weight \(\tau\) and is the metric
residual forgotten on the graph.

## 3. Scalar commutator and \(A_2\) moment see different amounts

There are two easily conflated scalarizations.

### Proposition 3 (moment visibility ladder)

If \(q\) is placed as a scalar endomorphism of one one-dimensional object,

\[
 [q,q^*]=0
\tag{NMM.8}
\]

for every \(q\). This one-object commutator is completely blind to the nodal
or cross-ratio parameter. The same remains true for the central lift
\(qI_n\).

If \(u\) is instead the arrow of the two-idempotent \(A_2\) representation,
its unshifted moment contribution is, up to the fixed sign convention,

\[
 \mu_{A_2}(u)=(-|u|^2,+|u|^2).
\tag{NMM.9}
\]

It detects zero versus nonzero and the norm \(|u|\), but not the phase of
\(u\), the scalar sewing phase of \(\lambda q\), or logarithmic winding.
Adding a fixed \(\theta\) shifts both panels and restores none of the lost
data.

Thus “the scalar moment is blind” is true only for the one-object
commutator. The source-shaped \(A_2\) moment is norm-sensitive but still
nonfaithful to the full stratified deformation packet. This distinction is a
guard, not a defect to erase.

## 4. A based noncommutative lift exposes the hidden scalar

Choose a nonzero framing \(c\in\mathbb C^\times\) and set

\[
 Q_c(q)=\begin{pmatrix}q&c\\0&0\end{pmatrix}.
\tag{NMM.10}
\]

### Proposition 4 (framed commutator response)

For \(C_c(q)=[Q_c(q)^*,Q_c(q)]\), the baseline-subtracted response is

\[
 R_c(q)=C_c(q)-C_c(0)
 =\begin{pmatrix}0&\bar q c\\\bar c q&0\end{pmatrix}.
\tag{NMM.11}
\]

It vanishes exactly at \(q=0\), has eigenvalues
\(\pm|c||q|\), and satisfies

\[
 \det R_c(q)=-|c|^2|q|^2,
 \qquad
 \|R_c(q)\|_{\rm HS}^2=2|c|^2|q|^2.
\tag{NMM.12}
\]

In the displayed basis, an off-diagonal entry recovers the complex scalar
relative to \(c\). Spectrum and norm recover only \(|q|\). Replacing \(c\)
changes the observer, while the central lift \(qI_2\) remains completely
blind. Hence noncommutativity can expose the modulus and framed phase, but it
does not canonically belong to the scalar cross-ratio datum.

This is a useful candidate-producing adapter: a backend may choose a lift
and retain its baseline and framing as residual fields. It is not a solution
of the source's canonical unweighted presentation-independence conjecture.

> **Freeze evidence, not ontology.**
