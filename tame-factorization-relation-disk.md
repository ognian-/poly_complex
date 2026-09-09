# A tame factorization relation becomes a native disk

Status: exact polynomial theorem at Work 2237.

Choose

\[
P(y,z)=y^2+yz,\qquad Q(z)=z^2.
\]

Define triangular automorphisms

\[
\begin{aligned}
A&=(x+P(y,z),y,z),\\
B&=(x,y+Q(z),z),\\
C&=(x+P(y-Q(z),z),y,z).
\end{aligned}
\]

Direct sparse-polynomial composition proves the two factorizations

\[
\boxed{B\circ A=C\circ B}.
\]

Every map has an explicitly checked polynomial inverse.  Consequently the
boundary word

\[
(C\circ B)^{-1}\circ(B\circ A)
\]

is the identity automorphism.  The two intermediate coordinate systems are
different and have different maximum degrees, so the equality is not merely
duplicate syntax.

This is a concrete instance of the two-factorization disk described in the
source.  Its coset refinement can be triangulated around the retained
\([z]\) vertex; the campaign freezes the verified polynomial square as the
native semantic 2-cell and does not infer every source relation from it.

