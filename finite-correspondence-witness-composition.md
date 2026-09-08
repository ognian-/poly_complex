# Finite correspondences retain the witnesses behind matrix products

Status: general finite theorem established at Work 2101.

A finite correspondence is a span

\[
 A\xleftarrow{\ell}X\xrightarrow{r}B.                    \tag{FC.1}
\]

Two spans compose by the literal pullback

\[
 X\times_B Y=\{(x,y):r_X(x)=\ell_Y(y)\}.                 \tag{FC.2}
\]

Linearize (FC.1) to the natural-number matrix

\[
 M_X(b,a)=\#\{x:\ell(x)=a,\ r(x)=b\}.                   \tag{FC.3}
\]

Then

\[
 \boxed{M_{X\times_BY}=M_YM_X.}                          \tag{FC.4}
\]

The proof of (FC.4) is the partition of joint witnesses by their middle
address.  Triple composition is not merely associative in cardinality: its
proof fibre has the canonical bijection

\[
 ((x,y),z)\longleftrightarrow(x,(y,z)).                   \tag{FC.5}
\]

All 7,225 pairs of bounded two-state spans and all 4,096 three-span panels
pass.  Empty fibres and multiplicities are included.

This is the first common carrier rather than a verbal analogy:

- finite trace is pushforward along a map-shaped correspondence;
- Beck--Chevalley is its pullback witness bijection;
- composed HDAG witness refinements use the same fibre product; and
- matrix multiplication is the multiplicity shadow of composition.

Two spans with different occurrence addresses can have the same matrix.
Thus (FC.3) is a useful decategorification, not a replacement for (FC.1).

Evidence: [correspondence certificate](evidence/Finite-correspondence-witness-composition-v1.json).

