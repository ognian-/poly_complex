# Theory 246 — complete rational Hodge span on one Fermat octic by two join geometries

Let
\[
X=\{z_0^8+\cdots+z_5^8=0\}\subset\mathbf P^5_{\mathbf C}.
\]
This is one smooth, highly special fourfold, not a general octic.  The claim
below is a receiver-local **construction of the rational Hodge span on this
same \(X\)** from algebraic joins.  The Hodge conjecture for degree-eight
Fermat hypersurfaces was already known by Shioda; this supplies a particularly
small two-geometry atlas for this case, not a new proof of the unrestricted
conjecture.

## Character target and the first join geometry

Write a primitive character address as \(a=(a_0,\ldots,a_5)\), with
\(a_i\in\{1,\ldots,7\}\) and \(\sum a_i\equiv0\pmod8\).  Each relevant
complex eigenspace is one-dimensional.  By [Ran, Proposition 1.7](https://www.numdam.org/item/CM_1980__42_1_121_0.pdf), it belongs to the
complexification of the *rational* primitive Hodge subspace precisely when
\[
  \sum_i [u a_i]_8=24\quad\text{for every }u\in(\mathbf Z/8)^\times
  =\{1,3,5,7\}.                                      \tag{1}
\]
Here brackets denote residues in \(1,\ldots,7\).  The exact addressed census
in [`theory246-fermat-characters.json`](theory246-fermat-characters.json),
independently checked by a bivariate coefficient dynamic program, gives
\[
\dim_{\mathbf Q}{\rm Hdg}^2_{\rm prim}(X)=5881,
\qquad \dim_{\mathbf Q}{\rm Hdg}^2(X)=5882,              \tag{2}
\]
where the extra direction is \(h_X^2\).  The middle complex Hodge number is
\(h^{2,2}_{\rm prim}=9331\): substituting this for (2) would be a wrong-
coefficient error.

For any unordered pair \(P=\{i,j\}\) of coordinate indices, regard \(X\) as
the join of its Fermat binary root set in the \(P\)-coordinates and the
Fermat octic surface in the four complementary coordinates.  Theory 245's
refined intersection law gives an injective rational cycle-class map from
the seven-dimensional root-augmentation space tensored with the surface's
175-dimensional primitive Néron–Severi space.  Its image has dimension
\(7\cdot175=1225\).  This map is equivariant under the diagonal
\(\mu_8^6/\Delta\)-action.  Its source characters have
\[
  a_i+a_j=8,
  \qquad (a_k)_{k\notin P}\text{ a rational surface }(1,1)
  \text{ character}.                                   \tag{3}
\]
Because every target eigenspace is one-dimensional, injectivity and
equivariance identify the image with exactly the characters (3), not merely
an abstract 1225-space.  Taking the union over all 15 coordinate pairs
reaches **5701** primitive rational Hodge character lines.  The coordinate
linear-plane packet (3301 lines) is contained in this union.  For one fixed
pair, the line-divisor subpacket has 889 directions and its full divisor
packet has 1225.

The remaining **180** character addresses are not arbitrary numerical
noise.  Their residue multisets are exactly
\[
  (1,1,5,5,6,6)\quad\text{or}\quad(2,2,3,3,7,7),       \tag{4}
\]
with 90 distinct permutations of each.  They form 45 four-element Galois
orbits.  This is a strict failure of the 2+4 coordinate-pair *representation*
to span the full target, not a failure of algebraicity.

## The second join geometry closes the 180 directions

For the first multiset in (4), split the coordinates into triples with
residues \((1,1,6)\mid(5,5,6)\); for the second, use
\((2,3,3)\mid(2,7,7)\).  The two triple sums are 8 and 16.  The same
opposite Hodge types remain after each unit acts modulo 8, because the
whole sextuple satisfies (1).  Thus each residual Galois orbit is a
rational \((1,1)\)-sub-Hodge structure of
\[
H^1(C,\mathbf Q)\otimes H^1(C',\mathbf Q)
\subset H^2(C\times C',\mathbf Q),                          \tag{5}
\]
where \(C,C'\subset\mathbf P^2\) are the Fermat octic curves on the two
disjoint coordinate triples.  By the Lefschetz \((1,1)\) theorem, (5) has
rational divisor representatives on \(C\times C'\).  The representatives
may be existential; no equation for each of the 45 divisor orbits is claimed.

Let \(W=\mathbf P_{C\times C'}(\mathcal O(-1,0)\oplus
\mathcal O(0,-1))\).  Its resolved projective-join map \(j:W\to X\)
and projection \(\pi:W\to C\times C'\) give
\[
  J=j_*\pi^*:CH^1(C\times C')_{\mathbf Q}
  \longrightarrow CH^2(X)_{\mathbf Q}.                 \tag{6}
\]
Divisor base curves become algebraic surfaces on \(X\); taking the whole
threefold join would have been the wrong codimension.  [Ran, Proposition
4.6, Corollary 4.7, and Theorem 4.8](https://www.numdam.org/item/CM_1980__42_1_121_0.pdf)
give Fermat-specific injectivity, character concatenation, and general
smooth-case injectivity of this join on primitive homology.  Taking the
rational Galois-orbit projector in the source of (5), then using the
one-dimensional target complex eigenspaces, shows that (6) fills each
indicated rational orbit rather than merely an isomorphic subspace.  The finite control
shows every one of the 180 residual addresses occurs in exactly two of the
ten unordered 3+3 partitions; each partition supports 36 residual
addresses.  This both confirms coverage and exposes the overlap.

Consequently the 15 pair/surface joins, the curve-product divisor joins,
and \(h_X^2\) span all 5882 rational Hodge directions on this \(X\):
\[
  {\rm cl}\bigl(CH^2(X)_{\mathbf Q}\bigr)
  =H^4(X,\mathbf Q)\cap H^{2,2}(X).                    \tag{7}
\]
This is a rederivation of a known special Fermat case using two typed join
constructors.  It says nothing about an arbitrary octic or a nonsplit
deformation; a class on this \(X\) need not remain Hodge under deformation.
For historical comparison, [Shioda's \(m\le20\) Fermat result as recorded
in a later primary research article](https://www.cambridge.org/core/journals/experimental-results/article/notes-on-the-hodge-conjecture-for-fermat-varieties/214625A5A650A760059F9C06D92A196D)
already includes degree eight.  The exact 5701/180 split and its dual join
receiver are the Theory 246 atlas contribution.

## Guards and checks

The 18 finite checks in `apoly/theory246_fermat_characters.py` include an
independent bivariate generating-function count for (2), separate surface
and line ranks, all-pair union, the two exceptional multisets, and 3+3
coverage/incidence.  Ran supplies the geometric join/character theorem;
the finite computation alone would not prove (7).  Conversely the cited
historical general result does not supply the exact typed support census.
Neither complex eigenspaces individually nor arbitrary complex ((2,2))
classes are called rational cycles.  Coefficients remain (\mathbf Q),
the fourfold is fixed and smooth, and automatic promotions remain zero.
