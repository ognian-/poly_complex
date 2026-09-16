# Alternating occurrence cycles and Möbius cancellation

This note proves the general identities used in Claims 163.37--163.42.

## The occurrence orientation

Write \(r=|O_e|\).  For a permutation \(\sigma\in\mathfrak S_r\), let

\[
F_\sigma:
\{\sigma_1\}<\{\sigma_1,\sigma_2\}<\cdots<
\{\sigma_1,\ldots,\sigma_{r-1}\}.
\]

The alternating maximal-flag chain is

\[
z_{O_e}=\sum_{\sigma\in\mathfrak S_r}
\operatorname{sgn}(\sigma)[F_\sigma].
\]

For a boundary face obtained by deleting the prefix of size \(j\), swap the
two permutation entries in positions \(j,j+1\).  (For the last prefix these
are positions \(r-1,r\).)  The remaining flag and its boundary sign are
unchanged, while the permutation sign reverses.  This fixed-point-free pairing
proves \(\partial z_{O_e}=0\).  Its coefficients are units, so it is primitive.
It is the usual orientation of the barycentric subdivision of the boundary of
an \((r-1)\)-simplex and represents its integral top class.

## Pushforward dichotomy

If every \(e_i=1\), the colour-count map is the Boolean-poset isomorphism
used in Theory 162.  Hence \(\pi_*z_{O_e}\) is exactly the previously
constructed divisor orientation, coefficient by coefficient.

Suppose instead that \(e_i\ge2\).  Choose a transposition \(\tau\) of two
occurrences in \(O_i\).  Left composition pairs the permutation terms in
\(z_{O_e}\).  Their signs are opposite, while

\[
\pi(F_{\tau\sigma})=\pi(F_\sigma)
\]

because \(\tau\) preserves colours.  Every coefficient in the pushforward
therefore cancels:

\[
\pi_*z_{O_e}=0.
\]

The source top class has not vanished; it has entered \(\ker\pi_*\).  This is
the chain-level location of multiplicity information lost by the contracted
divisor complex.

## Isotropy and characteristic two

Relabelling all occurrences acts on \(z_{O_e}\) by the determinant character.
Restricted to

\[
G_e=\prod_i\mathfrak S_{e_i},
\]

the character is the product of the colourwise signs.  The exponent target is
trivial as a \(G_e\)-set.

Over \(\mathbf F_2\), \(-1=1\), so the sign representation itself no longer
distinguishes an odd transposition.  Nevertheless the integral pushforward is
already zero, and reduction modulo two remains zero: each target coefficient
contains paired terms, now \(1+1=0\).  Thus characteristic two is an explicit
guard:

\[
\text{sign explanation degenerates}
\quad\not\Rightarrow\quad
\text{the direct cancellation fails}.
\]

Over an odd field, the restricted sign line is again visibly nontrivial when
a repeated colour admits an odd permutation.

## Scope

The result identifies one primitive determinant-isotypic kernel class.  It
does not decompose the whole kernel into irreducible \(G_e\)-modules, and it
does not promote that still-open decomposition from bounded character data.

> **Freeze evidence, not ontology.**
