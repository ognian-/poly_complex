# Work 669 — Analytic and dynamical transfer adapters

Status: complete. Date: 2026-09-01.

The residual-transfer theorem now reaches branch topology, finite path sums,
and finite dynamics, but only through typed adapters that preserve the source
of each transition.

## Root monodromy is an intrinsic transfer system

For the nonzero $n$-th-power cover

\[
p:\mathbb C^\times\longrightarrow\mathbb C^\times,
\qquad p(y)=y^n,
\]

each fibre is a $C_n$-torsor. A loop of winding $w$ acts on its sheets by

\[
s\longmapsto s+w\pmod n.
\]

This is the regular action, so Work 658 applies without adding a chosen
kernel:

\[
\boxed{
\operatorname{End}_{C_n}(\mathbb C[C_n])
\cong \mathbb C[C_n]^{\mathrm{op}}.}
\tag{69.1}
\]

The branch transfer algebra is convolution on the deck torsor. This is a
natural transfer system because the cover itself supplies the action. The
orders $2$ through $12$ verify 165 winding records, all 649 products of
the regular shift bases, and the expected total commutant dimension $77$.

The root relation and a local elementary/EML-representable root macro can
both map to this cover, but the monodromy comes from the cover and its lift
data—not from an untyped EML expression tree.

## Logarithm and EML retain a necessary infinity

Logarithm branches form a genuine $\mathbb Z$-torsor:

\[
\operatorname{Log}_k y=\operatorname{Log}_0y+2\pi i k.
\]

For $E(x,y)=e^x-\log y$, deck translation changes the value, while

\[
dE=e^x\,dx-\frac{dy}{y}
\]

is branch-blind. The composite $E(E(x,y),1)$ applies an outer exponential
and kills every integral deck translation. Thus value, derivative, and
descended composite are three different observers of one branch fibre.

The eleven cyclic panels are finite controls for this action and descent.
They are not a claim that $\mathbb Z$ has become finite, nor a completion of
the infinite translation commutant.

## Path sums and finite dynamical zeta

Given a finite weighted transition correspondence with matrix $T$, iterated
fibrewise pushforward gives

\[
T^m,
\]

and folding its closed paths gives

\[
\operatorname{tr}(T^m).
\tag{69.2}
\]

This is the exact finite path integral: multiply weights along a path and
sum over the internal states. For eleven directed and weighted systems,
independent edge-path enumeration agrees with matrix powers in all 77
length panels.

The same traces assemble the formal dynamical zeta identity

\[
\boxed{
\det(I-zT)^{-1}
=\exp\!\left(\sum_{m\ge1}\frac{\operatorname{tr}(T^m)}m z^m\right).}
\tag{69.3}
\]

The determinant is reconstructed independently by the Leibniz formula, and
all 121 coefficients through degree ten agree exactly over $\mathbb Q$.
This makes periodic traces a derived invariant of a declared finite transfer
system.

## Exact frontier

Equation (69.1) is intrinsic for root-cover monodromy. Equations (69.2–3)
are universal once a finite weighted transition correspondence is supplied.
The distinction matters:

- a generic EML tree supplies computation, not an external phase space or
  transition law;
- a finite path fold supplies no continuum or oscillatory measure;
- a finite formal determinant supplies no Fredholm convergence, Ruelle
  space, hyperbolicity, or Lorenz realization.

The finite determinant/trace relation is adjacent to classical dynamical
zeta constructions such as
[Ruelle's transfer-operator formulation](https://arxiv.org/abs/math/9404235),
but those analytic hypotheses remain external obligations.

The executable certificate is
[`apoly/analytic_transfer_adapters.py`](apoly/analytic_transfer_adapters.py),
with evidence in
[`evidence/analytic-transfer-adapters-v1.json`](evidence/analytic-transfer-adapters-v1.json).

> **Freeze evidence, not ontology.**
