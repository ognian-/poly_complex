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

> **Freeze evidence, not ontology.**
