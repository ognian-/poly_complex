# Theory 247 — residual dual-join classes detect every Fermat-octic tangent

Let \(X=\{z_0^8+\cdots+z_5^8=0\}\subset\mathbf P^5\), and put

\[
R=\mathbf C[z_0,\ldots,z_5]/(z_0^7,\ldots,z_5^7).
\]

The projective hypersurface deformation tangent modulo coordinate
changes is \(R_8\), with monomial dimension 1251. Griffiths' residue
identification puts primitive \(H^{2,2}\) in \(R_{18}\) and its
first-order \(H^{1,3}\) response in \(R_{26}\); for
\(q\in R_8\) it is multiplication \(P\mapsto qP\). The
precise labelled-class criterion and normalization used here are
the ones already audited in
[Theory 246](theory246-nonsplit-ivhs.md), using
[Villaflor Loyola's period/IVHS treatment](https://arxiv.org/pdf/1812.03964v5).

By [Ran's rational Fermat-character criterion](https://www.numdam.org/item/CM_1980__42_1_121_0.pdf),
the complexification of the primitive **rational** Hodge subspace is the
direct sum of the 5881 eigenmonomial lines \(P_a=z^{a-1}\) with
\(a_i\in\{1,\ldots,7\}\) and
\(\sum_i[ua_i]_8=24\) for every \(u\in\{1,3,5,7\}\).
Theory 246's pair/surface joins account for (5701) such addresses.
The residual set \(E\) has 180 addresses in 45 four-character
Galois orbits, and its 3+3 curve-product joins give a rational algebraic
subspace \(W_E\subset H^4(X,\mathbf Q)\cap H^{2,2}(X)\).

**Theorem (first-order residual detection).** The simultaneous Hodge
locus of every flat class in \(W_E\) has zero tangent in \(R_8\):

\[
\{q\in R_8:qP=0\text{ for all }P\in W_E\otimes\mathbf C\}=0.
\]

Indeed, the [exact character checker](theory247-hodge-response.json)
enumerates all (1251) degree-eight monomials (z^b) in (R_8). For
each it finds at least twelve residual addresses (a\in E) with
(b_i+a_i-1\le6) for all six coordinates. Thus
(z^bP_a\ne0\in R_{26}). If (q=\sum_b c_bz^b\ne0), choose
one (b) with (c_b\ne0) and one compatible (a). In (qP_a),
the coefficient of (z^{b+a-1}) is exactly (c_b): multiplying by a
fixed monomial cannot merge distinct (b)'s. So (qP_a\ne0).
If (q) killed **every rational** class in (W_E), complex linearity
would make it kill its full complexification and every (P_a), a
contradiction. This last step matters: a single rational orbit vector
is a Galois sum, not a monomial.

A deterministic greedy *certificate*, not a minimality claim, selects
nine of the 45 rational orbit subspaces (36 complex character lines)
whose union of multiplication supports already covers all 1251 tangent
monomials. The exact orbit representatives and cumulative coverage
(580,937,1149,1196,1227,1241,1247,1249,1251) are in the receipt.
This gives a compact first-order **detection** packet, not a basis for
all 5881 Hodge classes.

There is also a class-specific witness beyond the prior root-join
example. Take (a=(1,1,6\mid5,5,6)) and
(q=z_0^3z_1z_2z_3z_4z_5). The product of (q) with
(P_a=z_2^5z_3^4z_4^4z_5^5) survives as
(z_0^3z_1z_2^6z_3^5z_4^5z_5^6), whereas products with the other
three conjugate character monomials vanish. Every nonzero rational
class in that irreducible four-character orbit has a nonzero
(a)-component, so its flat transport loses Hodge type along
(F+tq) at first order. This is a genuinely mixed tangent; it does
not say whether another algebraic class exists nearby.

Two hostile controls prevent over-reading. First, the old (3301)
linear-plane character directions **also** detect all (1251)
tangent monomials. This can be proved without enumeration: sort the
exponents (b_1\ge\cdots\ge b_6), pair extremes
((1,6),(2,5),(3,4)), and use (\sum b_i=8) to see each paired sum is
at most six. On a pair ((i,j)), set (p_i=6-b_i) and (p_j=b_i);
then (p_i+p_j=6) and (p+b\le6). Thus full-lattice
first-order rigidity was already latent in explicit plane cycles;
the new information is that the *residual dual-join packet by itself*
has this property and that one residual orbit has a named hostile
nonsplit tangent.

Second, the initial residual divisor input was existential. Graphs of obvious
coordinate-permutation and diagonal Fermat-curve automorphisms pair
triple characters (A) with (-\sigma A). Here
(A=(1,1,6)) and (-B=(3,3,2)) for (B=(5,5,6)), which are not
permutations. Those elementary graphs cannot realize this orbit.
The later [quotient-graph construction](theory247-explicit-correspondence.md)
supplies precisely the different correspondence needed, via a
genus-three quotient of the Fermat curve. The mismatch remains a
useful separator for the elementary automorphism-graph family,
not an obstruction to algebraicity.

Authority: the finite monomial census and nine-orbit certificate have
ten exact checks; the geometric character/cycle and IVHS
interpretations are receiver-local mathematics with cited primary
sources. The result concerns the **intersection** of Hodge loci of a
selected subspace on one fixed Fermat fibre, modulo projective
coordinate changes. It says neither that each class individually has
zero-dimensional Hodge locus, nor that the analytic local ring is
reduced, nor that all Hodge classes remain algebraic on nonsplit
octics. `automatic_promotions=0`.
