# Actual orbit descent, a complementary integral plane, and nodal intersections

Advisory proof packet for root review. Baseline is
`0aaeb9359d37f48a1b774672aa55b399bc90ab1d`. Every assertion concerns the
smooth signed central octic

\[
X:x_0^8+x_1^8-x_2^8+x_3^8+x_4^8-x_5^8=0.
\]

Put \(z=e^{2\pi i/8}\), \(i=z^2\), and
\(L=\mathbf Q(z,c)\), \(c^2=z+z^3\). The actual integral basis
\(b_1,\ldots,b_{36}\) and primitive lattice \(L_A\) are the frozen436/438
inputs. Source-standard Omega and all original marking qualifications survive.
The new calculations do not classify all integral Chow descent or Chow kernels.

## 1. Scheme equality and the two different stabilizers

For \(u,v\in\mathbf Z/8\), \(e\in\mathbf Z/2\), define the literal ideal

\[
I_{u,v,e}=(x_2^2-cz^u x_0x_1,\quad x_5^2-cz^v x_3x_4,\quad
x_0^4+(-1)^u x_1^4-i(-1)^e x_3^4-i(-1)^{v+e}x_4^4).
\tag{1}
\]

A projective diagonal phase \(w=(0,w_1,\ldots,w_5)\) produces
\(u=w_1-2w_2\), \(v=w_3+w_4-2w_5\), \(e=w_3\bmod2\).
These equations cover all32768 phases. In lexicographic variable order
\(x_2,x_5,x_0,x_1,x_3,x_4\), the three monic equations have pairwise coprime
leading monomials \(x_2^2,x_5^2,x_0^4\); their tails are reduced. They are
therefore a reduced Groebner basis. The checker also reduces all three
S-polynomials and the ambient equation exactly. Distinct triples give distinct
reduced ideals. There are exactly128 schemes, each with256 diagonal phases.
The actual frozen character patterns give a bijection between these128 schemes
and the128 primitive cohomology classes. This bijection was checked rather than
assumed from equality of classes.

Each scheme is geometrically integral. Forgetting \(x_2,x_5\) maps it finitely
to the smooth diagonal quartic surface in coordinates \(x_0,x_1,x_3,x_4\).
The two square roots have radicands \(cz^u x_0x_1\) and \(cz^v x_3x_4\).
Their square classes are independent: the irreducible coordinate hyperplane
sections \(x_0=0\) and \(x_3=0\) have valuations respectively \((1,0)\)
and \((0,1)\). The generic cover has degree4 and is a field. The monic
quadrics make the cover finite locally free, and the complete-intersection
ring is Cohen--Macaulay with no extra lower-dimensional components. Equivalently,
the generic field and the free rank4 module over the quartic coordinate ring
show it is a domain. Thus the cycles in the orbit have multiplicity one.

For an arithmetic embedding write \(z\mapsto z^a\), \(c\mapsto cz^k\),
where \(a\in\{1,3,5,7\}\), \(k\) is the appropriate even integer, and
\(\epsilon=(a-1)/2\bmod2\). Conjugating the coefficients of (1) gives

\[
(u,v,e)\longmapsto(au+k,av+k,e+\epsilon).\tag{2}
\]

All1024 literal equation comparisons and all64 action-composition identities
pass. Transported class coordinates agree with the inherited36-by36 arithmetic
matrices. **Every arithmetic scheme stabilizer is trivial.** One can also see
this without a census: fixing (1) fixes \(i\), hence \(a=1\) or5. If
\(a=1\), fixed \(cz^u\) forces \(k=0\). If \(a=5\), the permitted
\(k=2\) or6 makes \(4u+k\not\equiv0\pmod8\). The only stabilizer
element is the identity.

Consequently the diagonal stabilizer order256 cannot be used to divide an
arithmetic norm. These are different acting groups. The source stabilizer
normalization on Aoki printedp386 is a normalization for the specified geometric
orbit; it does not license division by the stabilizer of a different action.

## 2. Integral descent of orbit cycles and its exact limitation

For a subgroup \(H\leq\operatorname{Gal}(L/\mathbf Q)\), the reduced union
of one \(H\)-orbit of the schemes (1) has an \(H\)-stable ideal sheaf.
Galois descent for quasi-coherent modules, together with its inclusion in the
structure sheaf, descends this ideal to \(L^H\). Multiplication and the ideal
property descend by faithful flatness. This uses
[Stacks0CDR](https://stacks.math.columbia.edu/tag/0CDR); the affine-morphism
effectivity statement [Stacks0245](https://stacks.math.columbia.edu/tag/0245)
gives an equivalent scheme formulation. Each component has multiplicity one,
so the flat pullback of the descended cycle is the sum of distinct orbit
components, with integral coefficients. Proper transfer/base change is the
separate compatibility in [Stacks02RF](https://stacks.math.columbia.edu/tag/02RF).

All arithmetic stabilizers being trivial, every orbit has \(|H|\) terms.
Its primitive class is \(\sum_{g\in H}g[Z]-2|H|h^2\). Since the128
primitive classes generate \(L_A\) over \(\mathbf Z\), these orbit classes
generate exactly the subgroup norm image, not a larger lattice. The calculation
checks this equality for every one of the10 subgroups, retaining Hermite
transforms and actual cycle expressions.

| Subgroup labels beyond identity | Fixed rank | Orbit-image index |
|---|---:|---:|
| none |36|1|
| `1:-1` |20|16|
| any one of `3:+1`, `3:-1`, `7:+1`, `7:-1` |18|4|
| `1:-1,3:+1,3:-1` |10|64|
| `1:-1,5:+1,5:-1` |12|256|
| `1:-1,7:+1,7:-1` |10|64|
| full group |6|256|

For \(\mathbf Q\), there are16 orbit cycles of geometric degree128. Their
image in the frozen fixed basis has Smith factors \((1,1,2,2,8,8)\).
The minimal positive multipliers of the six *displayed fixed-basis vectors*
are \((8,8,8,2,4,4)\); these differ from Smith factors because the displayed
basis is not a Smith-adapted basis. The public finite checker returns actual
integer orbit-cycle expressions for the minimal multiple of any supplied
bounded fixed vector. A failed membership test excludes only this explicit
family, not other \(\mathbf Q\)-cycles or rational-equivalence constructions.

There is a literal nonzero descended scheme over \(\mathbf Q\). Set
\(A=x_0x_1\), \(B=x_3x_4\), \(U=x_0^4+x_1^4\),
\(W=x_3^4-x_4^4\), and \(T=x_2^2x_5^2+AB\). Then

\[
J=(x_2^8+2A^4,\ T^2+(AB)^2,\ ABU-TW):(AB)^\infty\tag{3}
\]

is the descended reduced orbit of \(I_{0,1,0}\). On \(AB\ne0\), put
\(p=x_2^2/A\), \(q=x_5^2/B\). Equations (3) say
\(p^4=-2\), \((pq+1)^2=-1\), \(U=(pq+1)W\).
For the actual seed, \(p=c,q=cz\), so \(pq+1=c^2z+1=i\).
The four choices of \(p\) and two choices of \(i\) give exactly its eight
distinct conjugates. Each component meets this open, and saturation takes
their reduced closures. The explicit rational Groebner elimination yields31
generators, Hilbert polynomial \(64t^2-128t-2144\), degree128, and zero
ambient Fermat remainder. Its primitive class has fixed coordinates
\((2,0,0,0,-5,0)\), so this is a nonzero actual \(\mathbf Q\)-cycle.

For comparison, the unshifted seed's rational orbit has ideal
\((Bx_2^2-Ax_5^2,x_2^8+2A^4,U^2+V^2):(AB)^\infty\),
with11 computed generators and Hilbert polynomial \(64t^2-384t-352\).
Its primitive class vanishes. Equal degrees do not identify these two schemes.
No rational equivalence is inferred from the vanishing Betti class.

## 3. A complementary plane enlarges the primitive integral sector

Let \(\eta=e^{\pi i/8}\) and consider the actual planes

\[
\begin{array}{ll}
\Pi:&x_0=\eta x_1,\ x_2=x_3,\ x_4=x_5,\\
\Pi_0:&x_0=\eta z x_1,\ x_2=z x_3,\ x_4=z x_5,\\
\Pi_1:&x_0=\eta x_1,\ x_2=z x_3,\ x_4=z x_5.
\end{array}
\]

Literal substitution verifies containment in \(X\). The stacked linear
equations for \(\Pi,\Pi_0\) have rank6, so they are disjoint. Those for
\(\Pi,\Pi_1\) have rank5, so the intersection is one reduced point; their
tangent planes intersect trivially in the smooth fourfold tangent space,
giving transverse intersection multiplicity1. All planes have degree1.

The primitive plane support is
\(\{(a,8-a,b,8-b,d,8-d):1\leq a,b,d\leq7\}\), with343 characters.
This is the linear-cycle mechanism of Aoki Theorem1.1, transported by the
displayed signed-coordinate phases. It is disjoint from the36-character
Aoki support and its complementary characters, as checked literally.
The same holds for the two phase planes. Character orthogonality therefore
gives \((L_A,\Pi)=(L_A,\Pi_0)=(L_A,\Pi_1)=0\).

If \(\alpha=a h^2+v+b\Pi\), \(v\in V_A\), is an integral Betti class,
then \((\alpha,\Pi_0)=a\) and \((\alpha,\Pi_1)=a+b\) are integers.
Thus \(a,b\in\mathbf Z\), and the inherited primitivity theorem gives
\(v\in L_A\). Conversely every such integer combination is algebraic.
Hence

\[
(\mathbf Qh^2+V_A+\mathbf Q\Pi)\cap H^4(X,\mathbf Z)
=\mathbf Zh^2+L_A+\mathbf Z\Pi.\tag{4}
\]

The normal sequence of \(\Pi\subset X\subset\mathbf P^5\) gives
\(c(N_{\Pi/X})=(1+h)^3/(1+8h)\), whose degree-two coefficient is43.
In the order \(h^2,b_1,\ldots,b_{36},\Pi\), the Gram matrix is the old
36-block orthogonal to \(\left(\begin{smallmatrix}8&1\\1&43\end{smallmatrix}\right)\).
It has determinant \(343\cdot2^{276}\). All entries and Smith factors are
computed in `geometry-extensions-output-v2.json`.

An alternate dual proof preserves the old36 integral Pham duals \(\Psi_j\).
They have zero \(h^2\)-period. Replace them by
\(\Psi_j-(\Pi,\Psi_j)(\Pi_1-\Pi_0)\), and add \(\Pi_0\) and
\(\Pi_1-\Pi_0\). These are integral duals to all38 classes. The old-new
periods are integral by topology; their numerical matrix was not evaluated.
The direct coefficient-extraction proof above needs no such evaluation.

This extends one explicit integral sector. It does not identify the whole343
plane-character span with the new one-dimensional direction, classify all
Hodge classes, or compute arithmetic closure/descent of this enlarged sector.

## 4. Singular surfaces inside the smooth octic: a refined calculation

The actual seed \(Z_c\) has16 ordinary double points. Eight have the entire
left triple zero; on the right chart \(x_4=1\) their equations are
\(t^4+1=0,y^2=ct\). Both \(t\) and \(y\) are units, and the Jacobian
determinant \(8t^3y\) has inverse \(-y/(8c)\), so this node scheme is
finite etale of degree8. There are eight analogous points with the right
triple zero. If both triples are nonzero, a linear dependence among the
three gradients would force \(x_2=0\) and then one of \(x_0,x_1\) to
vanish, contradicting the corresponding nonzero quartic derivative; the
same argument applies on the right. Thus these are all singularities.

At a left-zero point, the right two equations eliminate two local coordinates.
The remaining completed equation is \(z_0^2-cuv=0\), with nonzero Hessian
determinant \(-2c^2\). Blowing up its vertex has charts
\(z_1^2-cv_1=0\), \(z_1^2-cu_1=0\), and \(1-cu_1v_1=0\), all smooth.
The exceptional conic has normal bundle \(\mathcal O_{\mathbf P^1}(-2)\).
Blowing up the16 disjoint geometric nodes resolves this surface and gives
16 disjoint exceptional \((-2)\)-curves. This is a surface resolution;
it is not a semistable model of a singular ambient octic family.

Nevertheless \(Z_c\to X\) is a regular immersion of codimension2. The
complete-intersection factorization \(F=\sum f_jg_j\) restricts the
coefficient sections to
\((-4c^3A^3,-4c^3B^3,2U)\). They have no common projective zero on
\(Z_c\): \(A=B=U=0\) forces every coordinate to vanish. Therefore

\[
0\longrightarrow N_{Z_c/X}\longrightarrow
\mathcal O_{Z_c}(2)^2\oplus\mathcal O_{Z_c}(4)
\longrightarrow\mathcal O_{Z_c}(8)\longrightarrow0.
\]

The refined self-intersection formula for regular immersions follows by base
changing the immersion along itself in
[Stacks0FV9](https://stacks.math.columbia.edu/tag/0FV9): the pulled-back immersion
is the identity of the surface and the excess bundle is its normal bundle.
It applies to this singular source because regular immersion, not smoothness
of the source, is the needed condition. Here \(c_1(N)=0,c_2(N)=20h^2\),
so \(Z_c^2=20\deg Z_c=320\), and
\(([Z_c]-2h^2)^2=320-64+32=288\), matching the actual lattice.
The Segre class through dimension2 is \((1-20h^2)\cap[Z_c]\).
The blowup excess formula [Stacks0FVA](https://stacks.math.columbia.edu/tag/0FVA)
requires its own regular-immersion diagram; it cannot simply be transported to
a singular ambient fibre. Constructing that family and its exceptional
comparison remains a separate producer obligation.

## 5. Continuation and prior-art scope

The separately frozen moving-lane source adaptation of Villaflor
arXiv:1812.03964v5 Corollary8.2 tests the actual family
\(F_0+s x_0^4x_1^4+t x_3^4x_4^4\). All128 individual permuted residual
classes have tangent kernels \(t'=s'\) or \(t'=-s'\),64 each.
The retained curved slope \(\kappa=(1-2(z+z^3))/3\) is neither.
Consequently none of the displayed individual supports can be transported
as a flat family in that direction. The complete central combinations
\(C_1,C_2\), using26 and28 terms, respectively, cancel exactly in the
Jacobian-ring obstruction. A changed slope2 fails. These shared-family inputs
are pinned in `cross-lane-inputs-v1.json` with zero duplicate execution credit.
An alternate integral representative or higher-order deformation remains open;
vanishing first order does not construct a family.

Primary priority remains with Aoki's 1987 standard curves (Remark2.2), the
Shioda/Ran join/deletion mechanism (Theorem1.4), and the explicit plane
characters (Theorem1.1). The frozen435 map-level comparison identifies our
actual residual surface as a degree-four Shioda image of their product.
Its standard-character algebraicity is established prior art. Aoki's
Corollary2.3 already covers rational algebraicity for prime-power degrees,
including8. The newer `Lengths of Hodge characters` v2 presents a formal
character calculus; its coefficient Galois action in Section2.5 is distinct
from arithmetic conjugation of cycle equations tested here.

Aljovin--Movasati--Villaflor arXiv:1711.02628v2 provides integral lattice and
vanishing-cycle methods; its stated computational confirmation covers quartic
and quintic fourfolds. This packet supplies a particular octic rank38
comparison and exact scheme-orbit descent calculation, without claiming
exhaustive literature novelty or a new general Fermat Hodge theorem.
The elementary dual-plane argument and regular-embedding proof are preserved
as alternate receiver-local paths, not as replacements for source priority.

`orbit_cycle_checker_v1.py` checks supplied subgroup/seed/target data under
exact immutable inputs. It has zero native ports and zero automatic promotion.
Written geometric proofs and finite checker outputs retain separate authority.
