# The coloured-occurrence quotient and its chain map

This note proves the general identities used in Claims 163.33--163.36.  The
finite census in `theory163-mobius-panel.json` is evidence for the
implementation; it is not being substituted for the argument.

## Carrier and quotient

Fix an **addressed** exponent chart

\[
e=(e_1,\ldots,e_s),\qquad
O_e=\coprod_{i=1}^s O_i,\quad |O_i|=e_i.
\]

Let \(\mathcal B(O_e)^\circ\) be the nonempty proper subsets of \(O_e\), and
let

\[
D_e^\circ=\left(\prod_i[0,e_i]\right)\setminus\{0,e\}.
\]

Both are ordered by inclusion or coordinatewise comparison.  Define

\[
\pi(S)=(|S\cap O_1|,\ldots,|S\cap O_s|).
\]

If \(S\subsetneq T\), at least one colour count strictly increases, so
\(\pi(S)<\pi(T)\).  Nonempty proper subsets cannot map to either excluded
endpoint.  Conversely, choosing \(a_i\) elements of every \(O_i\) lifts any
\(a\in D_e^\circ\).  Thus \(\pi\) is an order-preserving surjection.

The group

\[
G_e=\prod_i\mathfrak S(O_i)
\]

acts on the source and fixes the target.  Two subsets are in the same
\(G_e\)-orbit exactly when all their colour counts agree.  Consequently
\(D_e^\circ\) is the orbit poset, not merely a set receiving an accidental
map.

## Fibres

Choices in distinct colour fibres are independent, hence

\[
|\pi^{-1}(a)|=\prod_i\binom{e_i}{a_i}.
\]

This formula includes the endpoint fibres, although the proper-poset complex
uses only interior states.  It also records precisely the information erased
when labelled occurrences are replaced by an exponent vector.

## Augmented simplicial chains

A simplex of the order complex is a strict flag

\[
S_0<\cdots<S_k.
\]

Strictness of \(\pi(S_j)<\pi(S_{j+1})\) means that applying \(\pi\) vertex by
vertex produces a nondegenerate target simplex.  Define

\[
\pi_*[S_0<\cdots<S_k]
=[\pi S_0<\cdots<\pi S_k].
\]

Deleting a vertex before or after applying \(\pi\) gives the same flag, with
the same alternating sign.  This proves

\[
\partial\pi_*=\pi_*\partial
\]

in every nonnegative degree.  In degree zero both augmentations send a vertex
to \(1\), so it is also a map of augmented complexes.

Every target flag lifts: for each colour, choose nested subsets whose sizes
are the successive coordinates of that flag.  Therefore \(\pi_*\) is
surjective on the standard simplex bases in every degree.  It is generally
far from injective.

## Scope

The chart, colour addresses and coefficient ring are part of the type.  This
argument does not identify differently addressed exponent charts, assert a
canonical prime ordering, or supply an irreducible decomposition of
\(\ker\pi_*\).

> **Freeze evidence, not ontology.**
