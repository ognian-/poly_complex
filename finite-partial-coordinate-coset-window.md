# A finite partial-coordinate coset window

Status: exact finite result at Work 2219.

For a polynomial coordinate system

\[
f=(f_1,f_2,f_3),
\]

the finite model represents a type-\(r\) vertex by the rational affine span

\[
[f_1,\ldots,f_r]_{\rm aff}
=\operatorname{span}_{\mathbb Q}\{1,f_1,\ldots,f_r\}.
\]

This is an exact finite realization of the affine-output equivalence used in
the source definition: an invertible affine recombination of a partial tuple
has the same canonical row space.  It is not a finite quotient of the full
coset complex.

The window uses nine explicitly invertible tame coordinate systems generated
by triangular elementary automorphisms in three variables, and all six
coordinate orders.  Each order produces the nested flag

\[
[f_{i_1}]\subset[f_{i_1},f_{i_2}]
\subset[f_{i_1},f_{i_2},f_{i_3}].
\]

Sparse polynomial Gaussian elimination canonically identifies duplicate
classes.  Incidence is then inherited from witnessed flags, never inferred
from a numerical similarity score.  Consequently every retained simplex
has exactly one vertex of each type and every inclusion is witnessed by an
extendable polynomial coordinate system.

This gives the first concrete object-per-rank carrier for the campaign:
rank is semantic data, while affine representatives are gauge data.

