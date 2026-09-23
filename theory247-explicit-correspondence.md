# Theory 247 — explicit quotient-graph surfaces for all residual Fermat-octic orbits

The [orthogonal construction packet](theory247-orthogonal.md) suggested a
hidden curve quotient. I independently checked its equations, graph
orientation, rational projector and [Ran join](theory246-fermat-join-closure.md)
types, with a [nine-check finite orbit audit](theory247-explicit-residual.json)
and a skeptical second reading. The result replaces Theory 246's
*existential* Lefschetz divisor input by a finite, algebraic recipe for
all 45 residual rational character orbits on the **same fixed Fermat
octic**. It gives no family or nonsplit lift.

Let (C) be (x^8+y^8=1) in an affine chart of the smooth Fermat
octic curve. Choose (c^4=2), and set

\[
 \phi:C\to D,qquad X=cxy,\quad Y=2x^8-1,qquad
 D:\ X^8+Y^2=1.                                           \tag{1}
\]

Since (c^8=4) and (y^8=1-x^8),
(X^8+Y^2=4x^8(1-x^8)+(2x^8-1)^2=1).
The generic degree is eight, with anti-diagonal deck group
((x,y)\mapsto(\zeta x,\zeta^{-1}y)), (\zeta^8=1).
The smooth model (D) has genus three. Its birational self-map

\[
 j(X,Y)=\left(X^{-1},\frac{iY}{X^4}\right)                  \tag{2}
\]

preserves (X^8+Y^2=1), extends on a smooth complete curve, and has
(j^2(X,Y)=(X,-Y)). With (\omega_1=dX/Y) and
(\omega_3=X^2dX/Y), direct differentiation gives

\[
 j^*\omega_1=i\omega_3,\qquad j^*\omega_3=i\omega_1,
 \quad
 \phi^*\omega_1=-c\frac{dx}{y^7},\qquad
 \phi^*\omega_3=-c^3\frac{x^2dx}{y^5}.                         \tag{3}
\]

The two pulled-back holomorphic Fermat characters are
(A=(1,1,6)) and (3A=(3,3,2)). In particular the
anti-holomorphic dual of (3A) has character
(-3A=(5,5,6)=B). This explains why coordinate-permutation or
diagonal automorphism graphs of (C) missed (A\mid B): the
character exchange becomes an automorphism only **after** quotienting
to (D).

On (D\times D), let (\Gamma_j) be the graph of (j). It has a
nonzero (\omega_1\otimes\overline{\omega_3}) Künneth component,
because

\[
 \int_{\Gamma_j}\operatorname{pr}_1^*\overline{\omega_1}
                 \wedge\operatorname{pr}_2^*\omega_3
 =i\int_D\overline{\omega_1}\wedge\omega_1\ne0.           \tag{4}
\]

The final integral is nonzero by polarization. The test forms in
(4) are dual to the claimed Künneth component; this fixes the graph
orientation rather than inferring it from matching dimensions. For
two Fermat copies (C,C'), the algebraic divisor
(Z=(\phi\times\phi')^*[\Gamma_j]\in CH^1(C\times C'))
retains that nonzero component. Pairing with the pulled-back test
forms multiplies (4) by the finite degree (8^2). Thus (Z) has a
nonzero (A\mid B=(1,1,6\mid5,5,6)) Hodge component.

Let (G=\mu_8^2\times\mu_8^2) act through the two Fermat factors,
let (a=(1,1,6,5,5,6)), and let (O(a)=\{ua:u=1,3,5,7\}).
The projector

\[
 e_{O(a)}=\frac1{|G|}\sum_{g\in G}
       \left(\sum_{u\in\{1,3,5,7\}}\chi_{ua}(g)^{-1}\right)g^*
                                                               \tag{5}
\]

is rational: the inner sum is a cyclotomic field trace. It is a
finite (\mathbf Q)-linear combination of algebraic automorphism
translates. The nonzero coefficient detected in (4) survives the
projector; rationality implies all four Galois-conjugate components
are nonzero, with no other character support. This gives an
**explicit rational divisor correspondence** (e_{O(a)}Z), though
not a single effective divisor or a claimed rational field of
definition.

The resolved 3+3 join from (C\times C') to
(X=\{z_0^8+\cdots+z_5^8=0\}\subset\mathbf P^5)
maps this divisor to (CH^2(X)_{\mathbf Q}). Ran's primitive
injectivity and character-concatenation theorem preserve its
nonzero orbit component. It is therefore an **algebraic surface**
on (X), not merely a rational Hodge class inferred from
Lefschetz ((1,1)).

This one construction reaches all 45 orbits by coordinate
permutations. The multiset of (a) is
((1,1,5,5,6,6)), with 90 distinct permutations. Within each
four-character rational unit orbit, (u=1,5) have this multiset;
(u=3,7) have ((2,2,3,3,7,7)). Thus 90/2 = 45 distinct
rational orbits, exactly Theory 246's 180 residual complex lines.
Permute the ordered 3+3 split, transport (1)–(5), and join each
projected graph. This finite recipe supplies the 45 previously
existential divisor-orbit inputs. With the existing pair/surface
joins and (h_X^2), it makes the fixed-Fermat rank-5882 algebraic
span **explicit at the level of cycle recipes**; the rank itself was
already established in Theory 246, so it is not counted again as a
new numerical Hodge theorem.

The cross-lineage mechanism is concrete: a degree-eight **fold** to
a genus-three quotient retains ramification and a hidden
automorphism; its graph is a native **factor/product divisor**;
the rational projector isolates an **object-per-dimension**
((1,1))-class; Ran's join makes a codimension-two **polyhedral
cycle**. The source curve period
(\int_0^1 X^{k-1}dX/\sqrt{1-X^8}=\frac18B(k/8,1/2))
for (k=1,3) is a useful Mellin/gamma/Fox-H-adjacent local
normalization, but it is not an oriented fourfold period matrix.

Hostile limits: the [residual IVHS witness](theory247-residual-response.md)
already shows a labelled orbit class can leave Hodge type on a
mixed nonsplit tangent. The projector has denominators and gives no
integral saturation or 2-primary regulator. A fixed-fibre cycle
recipe cannot be called a relative Chow family. The source period
paper [1705.00084](https://arxiv.org/abs/1705.00084) treats linear
cycles and its dense-open theorem may omit the Fermat point; it
does not supply persistence of this graph-join surface. The
standing unrestricted classical-Hodge benchmark remains open.
`automatic_promotions=0`.
