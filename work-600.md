# Work 600 — Marked, orientation-free, and full equivalence

Status: complete. Date: 2026-09-01.

Let \(M_A=(\mathbb Z/N^2)^d\) carry deck action \(z=I+NA\). Work 598's
classification sharpens in the presence of the two automorphisms of
\(\pi_1\cong\mathbb Z\).

An isomorphism preserving the chosen generator \(z\) exists exactly when

\[
B=UAU^{-1}\qquad\text{over }\mathbb Z/N.
\]

If the induced fundamental-group map sends \(z\mapsto z^{-1}\), then the
target action is inverted:

\[
(I+NB)^{-1}=I-NB\pmod {N^2}.
\]

Consequently

\[
\boxed{
M_A\simeq M_B\text{ semilinearly}
\quad\Longleftrightarrow\quad
B\sim A\text{ or }B\sim-A.}
\tag{OR-1}
\]

This is also a complete classification of their Postnikov \(2\)-types. The
first \(k\)-invariant lies in

\[
H^3(\mathbb Z;M_A),
\]

and this group vanishes: the trivial module \(\mathbb Z\) has the
length-one free resolution

\[
0\to R\xrightarrow{z-1}R\to\mathbb Z\to0.
\]

Thus the action is the only \(2\)-type datum beyond \(\pi_1\) and the
underlying abelian group.

For the finite \(4d+4\)-cell realizations the logical direction is:

\[
X_A\simeq X_B
\quad\Longrightarrow\quad
B\sim\pm A.
\tag{OR-2}
\]

Therefore failure of signed similarity proves underlying homotopy
inequivalence for every choice of spherical lifts. The converse for the
complete finite spaces is not promoted: higher Postnikov data and the
four-cell lift choices have not been classified.

A realization is **orientation-chiral** when it has no self-homotopy
equivalence inducing \(z\mapsto z^{-1}\). At the \(2\)-type level the exact
obstruction is

\[
A\not\sim-A.
\]

In rank one this becomes simply

\[
\boxed{2a\ne0\pmod N.}
\tag{OR-3}
\]

For every finite realization, (OR-3) certifies orientation chirality. The
converse remains part of the unclassified higher data. Hence every odd
modulus has chiral unit-action examples. Complete rank-one censuses through
\(N=20\) and rank-two similarity/orientation censuses over
\(N=2,3,4,6\) pass. Characteristic two correctly collapses the sign:
all six \(2\times2\) similarity classes are self-reversing.

The classification of \(2\)-types uses the standard Postnikov invariant
framework; see George W. Whitehead, [*Elements of Homotopy Theory*, Chapter
X](https://doi.org/10.1007/978-1-4612-6318-0). The vanishing needed here is
also proved directly by the displayed length-one resolution.

> **Freeze evidence, not ontology.**
