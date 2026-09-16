# Equitable quotient and exponent-operator calculus

This note proves the operator identities used in Claims 163.47--163.51.

## Exact orbit quotient

Join two proper occurrence subsets when one labelled occurrence is toggled
and the result remains proper.  Give every toggle of colour \(i\) a positive
weight \(w_i\).  From any subset in the fibre over \(a\), precisely
\(e_i-a_i\) absent occurrences of colour \(i\) can be added and precisely
\(a_i\) present ones can be removed.  Hence the orbit partition is equitable,
with quotient coefficients

\[
q_{a,a+\varepsilon_i}=w_i(e_i-a_i),\qquad
q_{a,a-\varepsilon_i}=w_i a_i,
\]

whenever both states lie in the proper part.

Let

\[
m(a)=|\pi^{-1}(a)|=\prod_j\binom{e_j}{a_j}.
\]

The binomial identity

\[
\binom{e_i}{a_i}(e_i-a_i)
=\binom{e_i}{a_i+1}(a_i+1)
\]

gives detailed balance

\[
m(a)q_{ab}=m(b)q_{ba}.
\]

Thus \(q\) is self-adjoint in the \(m\)-weighted inner product.  Conjugating
by \(m^{1/2}\) produces a symmetric edge coefficient
\(\sqrt{q_{ab}q_{ba}}\).  The implementation stores its exact square rather
than introducing floating-point eigenvalue evidence.

The quotient is the restriction of the occurrence adjacency operator to
functions constant on every orbit.  It is not claimed to contain all
nontrivial isotypic spectra of the occurrence graph.

## The full exponent chart

Before removing endpoints, define

\[
N_i|a\rangle=a_i|a\rangle,
\quad U_i|a\rangle=(e_i-a_i)|a+\varepsilon_i\rangle,
\quad D_i|a\rangle=a_i|a-\varepsilon_i\rangle.
\]

Direct calculation on \(|a\rangle\) gives

\[
[D_i,U_i]|a\rangle
=\big((e_i-a_i)(a_i+1)-a_i(e_i-a_i+1)\big)|a\rangle
=(e_i-2a_i)|a\rangle.
\]

Therefore

\[
[D_i,U_i]=e_iI-2N_i.
\]

Endpoint deletion is a projection and may add boundary residuals; the displayed
relation belongs to the declared full chart.

## Polynomial finite differences

For an integer-valued polynomial written in the binomial basis,

\[
P(N)=\sum_k c_k\prod_i\binom{N_i}{k_i},
\]

Pascal's identity yields

\[
\Delta_i\binom{N_i}{k}=\binom{N_i}{k-1}.
\]

Evaluating on a basis state proves

\[
[P(N),U_i]=U_i\Delta_iP(N),
\qquad
[P(N),D_i]=-D_i\nabla_iP(N).
\]

On the finite chart every function has a unique Newton expansion of degrees
at most \(e_i\); triangularity of the binomial evaluation matrix proves
existence and uniqueness.  Vandermonde's identity gives the coproduct law for
folded additive grades.

These are chart-relative operators.  No universal \(N\), spectrum or metric
is inferred across carriers.  Prime weights retain addresses and can separate
charts related by an unweighted coordinate permutation, but spectral
separation is an observer, not proof authority.

> **Freeze evidence, not ontology.**
