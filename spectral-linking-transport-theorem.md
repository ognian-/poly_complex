# Spectral linking: transport theorem and separators

Status: proved at the stated finite and conditional levels. Date: 2026-09-10.

## The connection-defect gate

Let a differentiable right module `X` carry a connection `nabla` and let

\[
D_X(x\otimes\xi)=x\otimes D\xi+c(\nabla x)\xi.
\]

For a left action of `b`, the commutator is not controlled by fullness of the
module.  It is controlled by the connection defect

\[
\delta_\nabla(b)x=\nabla(bx)-b\nabla x,
\qquad
[D_X,b](x\otimes\xi)=T_{\delta_\nabla(b)}(x\otimes\xi).       \tag{SL.1}
\]

Thus a represented completely bounded defect gives
`|T_{\delta_\nabla(b)}| <= C |\delta_\nabla(b)|_cb`.  In finite dimensions
boundedness is automatic, but the formula identifies the datum that must
remain uniform in an infinite family.  Tensoring correspondences gives the
expected Leibniz/cocycle law for these defects; it does not erase them.

For the standard `M_n(A)`--`A` module, the Grassmann connection is entrywise
and the product operator is `I_n tensor D`.  Consequently

\[
[I_n\otimes D,(b_{ij})]=([D,b_{ij}]).                         \tag{SL.2}
\]

## Exact unitary transport

Suppose `beta:A_0 -> A_1` is a star-isomorphism and `U:H_0 -> H_1` is unitary
with

\[
U\pi_0(a)U^*=\pi_1(\beta a),\qquad UD_0U^*=D_1.
\]

Then

\[
[D_1,\pi_1(\beta a)]=U[D_0,\pi_0(a)]U^*,
\]

so the Lipschitz seminorms agree.  Pulling states back along `beta` gives an
isometry of Connes state metrics.  Regularity, summability, spectrum, grading,
and any transported reality or orientation data are preserved under their
own hypotheses.  Scaling is weaker: replacing `D` by `cD` multiplies `L_D`
by `|c|` and divides distances by `|c|`.

## Morita is not metric

For the amplified triple on `M_n(A)`, every constant internal matrix
`h tensor 1` commutes with `I_n tensor D`.  If two internal vector states
distinguish `h`, arbitrary scalar multiples of this zero-Lipschitz witness
show that their Connes distance is infinite.  Meanwhile the scalar corner
`a I_n` retains the base distance.

Hence

\[
\boxed{\text{Morita equivalence does not imply metric equivalence.}}
\]

Adding an internal Dirac operator can remove this kernel, as in an
almost-commutative product, but that is additional spectral structure rather
than a consequence of imprimitivity.

## The Theory 111 positive-gauge seam

For `S_s=exp(sh/2)` and `D_s=S_sDS_s^{-1}`,

\[
D_s-D_s^*=s[h,D]+O(s^2).                                     \tag{SL.3}
\]

Theory 111's non-scalar first response therefore creates a rank-two
self-adjointness residual for a transverse test Dirac operator.  One can make
`S_s` unitary by transporting the Hilbert metric by `S_s^{-2}`, but then the
concrete fibre functor has changed.  This is a spectral refinement of the
identity-anchored dagger residual, not an obstruction to every choice of `D`
or every linking route.

## Spectral-linking ladder theorem

The following implications are valid only down the displayed ladder:

```text
strict/unitary spectral equivalence
    => exact Lipschitz and state-metric equivalence
differentiable imprimitivity + connection defect bounds
    => unbounded K-homological transport with bounded commutators
full C-star imprimitivity alone
    != concrete Hilbert-fibre or full metric equivalence
positive algebraic similarity alone
    != self-adjoint spectral transport.
```

This closes the strict generated presentation component and the standard
matrix-amplification model.  It sharpens the arbitrary-presentation seam into
connection, Lipschitz-kernel, and self-adjointness residuals.  Conjecture 5.8
remains open outside the generated strict component.  No counterexample to
the conjecture is claimed.

> **Freeze evidence, not ontology.**
