# The intrinsic rank-jump distribution of Tamari rotations

Let `T_n` be the rooted plane binary trees with `n` internal vertices. Give
them the usual directed Tamari right rotations

\[
  ((A,B),C)\longrightarrow(A,(B,C)).
\]

Under the inverse-Catalan bijection with the selected type-`A` sortable
permutations, write `ell` for symmetric-group Coxeter length. Define
`R_(n,j)` to be the number of directed rotations whose length increase is
exactly `j`.

## Rank-jump theorem

For every `n >= 2` and `1 <= j < n`,

\[
\boxed{
  R_{n,j}=C_{j-1}\binom{2(n-j)}{n-j-1}.
}
\]

This is stronger than the bounded observation that Tamari order embeds in
right weak order: it gives the complete distribution of its rank skips.

## Why the formula holds

For the recursive Catalan permutation of a tree `(A,B)`, inversion length
satisfies

\[
  L(A,B)=L(A)+L(B)+|B|.
\]

Inversion does not change Coxeter length. Therefore the displayed rotation
has

\[
  L(A,(B,C))-L((A,B),C)=|C|+1.
\]

Thus jump `j` means precisely that the local subtree `C` has `j-1` internal
vertices, giving the factor `C_(j-1)`.

What remains is a binary-tree context with a distinguished rotatable node and
two arbitrary local subtrees. If

\[
  C(x)=1+xC(x)^2
\]

is the Catalan series, one-hole contexts contribute

\[
  \frac1{1-2xC(x)}=\frac1{\sqrt{1-4x}}.
\]

The fixed-jump marked-tree series is consequently

\[
  C_{j-1}x^{j+1}\frac{C(x)^2}{\sqrt{1-4x}}
  =C_{j-1}x^{j+1}C'(x).
\]

Putting `m=n-j`, coefficient extraction gives

\[
  [x^{m-1}]C'(x)=mC_m=\binom{2m}{m-1},
\]

which proves the theorem.

The total follows as a consistency check:

\[
  \sum_{j=1}^{n-1}R_{n,j}=\frac{n-1}{2}C_n,
\]

the number of directed associahedral edges.

## What it does not say

For `j>1`, a Tamari edge is not a weak-order cover; it is an intrinsic
rank-skipping incidence. Reversing the rotation changes the sign, and changing
the sortable orientation changes which weak order comparison is appropriate.
The theorem is therefore typed by direction, orientation, and Coxeter length.

The executable
[apoly/tamari_rank_jump_reconstruction.py](apoly/tamari_rank_jump_reconstruction.py)
independently regenerates every tree and rotation through `n=9`, checks 26,181
local rotations, and verifies the formula in every bounded case. The argument
above, rather than that finite search, supplies the all-`n` proof.

> **Freeze evidence, not ontology.**
