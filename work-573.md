# Work 573 — Whitehead \(\Gamma\) amplifies hidden jet depth

Status: complete. Date: 2026-08-31.

Whitehead's universal quadratic functor has now been computed for the
discovered pair, with the deck action retained.  The calculation uses the
universal laws from [J. H. C. Whitehead, *A Certain Exact Sequence*
(1950)](https://doi.org/10.2307/1969511): the cross-effect of \(\gamma\) is
symmetric bilinear, \([a,a]=2\gamma(a)\), and

\[
\Gamma(A\oplus B)
\cong\Gamma(A)\oplus\Gamma(B)\oplus(A\otimes B).
\]

Both discovered modules have the same underlying abelian group, so both
underlying quadratic groups are

\[
\boxed{
\Gamma(M)_{\rm ab}\cong\Gamma(N)_{\rm ab}
\cong(\mathbb Z/4)^6\oplus(\mathbb Z/2)^{15}
\oplus(\mathbb Z/3)^{21}.}
\]

The equality disappears when the induced deck action is retained.

## Odd-primary acceleration

At characteristic three, \(\Gamma((\mathbb Z/3)^6)\) is the 21-dimensional
symmetric-square representation.  For the partitions \((4,2)\) and
\((3,3)\), the dimensions of its quotients by successive powers of the
induced \(q=z-1\) are

\[
\begin{aligned}
(4,2):&\quad5,10,15,17,19,20,21,\\
(3,3):&\quad7,14,21,21,21,21,21.
\end{aligned}
\]

Thus the original modules first separate at jet order two, but their
three-primary quadratic images separate already at order zero.

## Even-primary Bockstein sensitivity

At characteristic two it is essential not to replace full \(\Gamma\) by a
vector-space symmetric square.  The exact group is

\[
(\mathbb Z/4)^6\oplus(\mathbb Z/2)^{15}.
\]

Modulo the first power of induced \(q\), both partitions give

\[
(\mathbb Z/4)^2\oplus(\mathbb Z/2)^5.
\]

Modulo \(q^2\), however, they give

\[
\begin{array}{c|c}
(4,2)&(\mathbb Z/4)^3\oplus(\mathbb Z/2)^{10}\\
(3,3)&(\mathbb Z/4)^4\oplus(\mathbb Z/2)^9.
\end{array}
\]

So full two-primary \(\Gamma\) advances separation from order two to order
one.  Yet reducing these quadratic groups mod two produces the identical
complete nilpotent profile

\[
7,13,17,21,21.
\]

The distinction lives in the \(\mathbb Z/4\) lift—the Bockstein layer—not in
the mod-two shadow.  This is the campaign's sharpest instance so far of one
observer erasing information that its integral refinement recovers.

The computation establishes the deck-equivariant \(\Gamma\)-module
separation.  It does not unconditionally identify these groups with \(\pi_3\):
that conclusion requires a topological realization with integral
\(H_4=H_3=0\), as in Whitehead's exact sequence.  Such a realization has not
been constructed in this work.

> **Freeze evidence, not ontology.**
