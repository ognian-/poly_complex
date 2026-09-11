# Theory 119 type and variance contract

Status: prospectively frozen.
Date: 2026-09-11.

## Core sorts

```text
PotentialRing              = (S,W)
CurvedComplex(S,W)         = (E,d), d odd, d^2=W id
FlatFactorization(S,W)     = finite-flat CurvedComplex(S,W)
PotentialMap               = f:(S,W)->(T,f(W))
CurvedPullback              = T tensor_S - : CurvedComplex(S,W)->CurvedComplex(T,f(W))
IncidenceDiagram           = ordered functor from a face poset
CurvedIncidenceDiagram     = facewise CurvedComplex with compatible potentials
CurvedTotalizer            = parity fold of a signed finite bicomplex
ComparisonCone             = first failure object in the common curved target
CoefficientResolution      = bounded finite-free ordinary complex
CoefficientCurvedShadow    = coefficient tensor curved object
RawTensorDiagonal          = M -> M tensor^p
AlgebraicTateCandidate     = C -> (C tensor^p)^{t C_p} in D(Z)
SpectralTateDiagonal       = X -> (X tensor^p)^{t C_p} in spectra
SymmetricFrobeniusShadow   = Frobenius-semilinear M -> Sym^p(M)
```

These sorts are adjacent but not interchangeable.

## Variance and port rules

For an inclusion of face sets `I subset J`, the quotient map is

\[
q_{I,J}:S_I\longrightarrow S_J.
\]

Curved restriction is covariant along this ring map by extension of scalars:

\[
q_{I,J}^*: \operatorname{Curv}(S_I,W_I)
\longrightarrow \operatorname{Curv}(S_J,W_J).
\]

The incidence cochain differential follows increasing face rank. Reversing
the face poset requires an independently typed restriction or pushforward;
the notation `restriction` alone does not license it.

The three factor ports are ordered `(t,u,v)`. Permuting them acts
simultaneously on exterior generators, quotient axes, incidence signs, and
the potential. A permutation of names without its Koszul sign is not a
commuting square.

## Potential-preserving composition

A morphism of curved objects exists only over a common target potential. For
`f:(S,W)->(T,V)`, pullback is typed when `V=f(W)`. If the two displayed
potentials differ, the composition is rejected before homology or search.

For odd differentials `d_E,d_F`, the signed tensor differential

\[
d(e\otimes f)=d_Ee\otimes f+(-1)^{|e|}e\otimes d_Ff
\]

has curvature `W_E+W_F`. The unsigned version carries the cross residual
`2 d_E tensor d_F`.

## Totalization sign

If `delta` is the curved odd differential and `partial` is the incidence
cochain differential, totalization acts on bidegree `(parity,q)` by

\[
D=\delta+(-1)^{\mathrm{parity}}\partial.
\]

Thus the two components anticommute, and `D^2=W`. Any alternative convention
must prove the same equation rather than relying on endpoint agreement.

## Frobenius variance

The four diagonal requests use different scalar laws:

| object | scalar behavior | authority |
|---|---|---|
| raw linear diagonal | `Delta(lambda m)=lambda Delta(m)` and naturality would force `lambda^p` | candidate, usually impossible |
| algebraic Tate candidate | map in `D(Z)` | source-backed no-go on homology |
| symmetric-power Frobenius in characteristic `p` | `F(lambda m)=lambda^p F(m)` | finite semilinear toy |
| spectral Tate diagonal | natural transformation of spectral functors | source-backed positive construction |

Changing receiver or semilinearity is a visible adapter, never a silent cast.

## Authority grades

```text
source-fact
native-finite-calculation
proof-backed-scoped-theorem
proof-backed-negative-control
heuristic-contact
open-adapter-request
```

Search may only produce the last two grades. Proof authority is not a search
output.

> **Freeze evidence, not ontology.**
