# Hyperaddition associativity-span theorem

Status: promoted finite/general quotient theorem at Work 1783.

Fix quotient inputs `A,B,C` and output `Z`.  The left and right quotient
history fibres are

\[
 L_Z=\{U:U\in A\boxplus B,\ Z\in U\boxplus C\},
\quad
 R_Z=\{V:V\in B\boxplus C,\ Z\in A\boxplus V\}.          \tag{AS.1}
\]

Although associativity makes the endpoint output sets equal, `L_Z` and
`R_Z` need not be bijective.  `F_7/{+-1}` has twelve panels with unequal
cardinalities; `F_13/(F_13*)^2` has four.

The correct comparison is the coherent source-triple fibre

\[
 T_Z=\{(a,b,c):q(a)=A,q(b)=B,q(c)=C,q(a+b+c)=Z\}.         \tag{AS.2}
\]

It projects to both sides by

\[
 (a,b,c)\mapsto q(a+b),
 \qquad
 (a,b,c)\mapsto q(b+c).                                  \tag{AS.3}
\]

For a multiplicative quotient these projections are surjective.  For
example, a left history with second-stage representative
`u'=g(a+b)` is represented by the coherent triple `(a,b,g^-1 c)`; its total
sum differs by the unit `g` and has the same quotient output.  The right
case is symmetric.

Thus hyperassociativity is represented by a span

\[
 L_Z\longleftarrow T_Z\longrightarrow R_Z,               \tag{AS.4}
\]

not by an arbitrary equality or bijection of histories.  This supplies a
native higher-cell shape for the global relation complex while retaining
both derivation boundaries.

