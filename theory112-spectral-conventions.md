# Theory 112 spectral conventions

Status: fixed before the finite laboratory. Date: 2026-09-10.

## Represented operator data

All Hilbert spaces are complex unless a finite exact calculation explicitly
uses a real matrix whose complexification is understood. The algebra action is
written `pi(a)`. An unbounded commutator is first formed on `Dom(D)`; “bounded
commutator” means that this operator has a unique bounded extension to `H`.

Compact resolvent is checked through compactness of `(1+D^2)^(-1/2)`, or an
explicitly proved equivalent resolvent condition. Kernels of `D` are therefore
retained and never removed just to make `|D|^(-1)` meaningful.

For an even triple, `Gamma` is self-adjoint, squares to one, commutes with the
represented algebra, and anticommutes with `D`. Real-structure signs will be
indexed by the declared KO-dimension rather than inferred from parity.

## Weighted graph blocks

The inverse edge-length scaling is fixed before any computation.
An undirected edge `e={u,v}` of positive length `ell_e` contributes

\[
\pi_e(f)=\operatorname{diag}(f(u),f(v)),\qquad
D_e=\begin{pmatrix}0&1/\ell_e\\1/\ell_e&0\end{pmatrix}.
\]

Thus `||[D_e,pi_e(f)]||=|f(u)-f(v)|/ell_e`. Each geometric undirected edge is
included once; the two coordinates inside its block already retain both
orientations. This is the declared edge difference quotient. Direct sums use
the maximum block norm.

The Connes distance takes values in the nonnegative extended reals. If no
bounded-Lipschitz constraint controls two states, their distance is `+infinity`,
not a large numeric sentinel.

## Fold convention

For a decomposition `H=H_R direct-sum H_V`, operator elimination is studied
through the Feshbach--Schur family

\[
D_{\mathrm{eff}}(z)=D_{RR}-D_{RV}(D_{VV}-z)^{-1}D_{VR}
\]

on the resolvent set of the hidden block. This is generally `z`-dependent and
is not silently replaced by the metric Gram Schur complement. Equality of
boundary distances, resolvents, heat traces, and K-homology classes are
separate questions.

## Equivalence ladder

1. **Unitary spectral equivalence** intertwines algebra actions and `D`.
2. **Metric spectral equivalence** identifies the Lipschitz seminorms or the
   specified state-space metric.
3. **K-homological equivalence** identifies bounded-transform classes.
4. **C-star Morita equivalence** identifies module categories through an
   imprimitivity bimodule.
5. **Isospectrality** identifies only the declared eigenvalue multiplicities.

No reverse implication is adopted without proof. Metric residuals are stored
as an exact difference, ratio, distortion interval, or infinite-distance
pattern according to their native codomain.

> **Freeze evidence, not ontology.**
