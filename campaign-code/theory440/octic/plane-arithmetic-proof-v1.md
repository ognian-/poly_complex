# Complementary plane arithmetic on the actual signed octic

Advisory for independent and root review. Baseline
`7fdd0a186207189e31b72009c031509e562cad83`. The receiver throughout is

\[
X:x_0^8+x_1^8-x_2^8+x_3^8+x_4^8-x_5^8=0.
\]

It is smooth. Write \(\eta=e^{\pi i/8}\), \(z=\eta^2\),
\(E=\mathbf Q(\eta)\). Keep the source-standard six-variable Omega and
the inherited signed-coordinate/old-marking conventions. The full36 Aoki
lattice \(L_A\), its integral primitivity, determinant \(2^{276}\), arithmetic
fixed rank6 and restricted norm-image index256 are inputs, not re-proved work.

## 1. Source priority and receiver adaptation

The planes, their complete-intersection splitting relations and intersection
formula are classical. Degtyarev--Shimada, *On the topology of projective
subspaces in complex Fermat varieties*, JMSJ68(2016),975--996, Corollary1.6
already proves that the512 planes of one pair partition span a primitive
rank \(7^3+1=344\) lattice. Their Theorem2.2 gives their integral Pham
pairings. Thus rank344 and primitivity below are a source reconstruction,
not a new theorem. AMV arXiv:1711.02628v2, Section3, equation(13jan16-2),
gives the plane-intersection formula and the polarization splitting. Its
main computational table does not assert a full integral octic Hodge theorem.
Aoki1987 Theorem1.1 supplies the plane-character description, and
Corollary2.3 already supplies rational Hodge algebraicity for degree8.

The source formulas are transported by
\(y_2=\eta x_2,y_5=\eta x_5\), with the other \(y_j=x_j\), to the
literal signed planes below. The new finite adapter computes their actual
arithmetic orbit image, integral fixed coordinates, rational orbit equations
and continuation obstruction. No exhaustive priority claim is made for this
particular arithmetic calculation. The sources and exact passages are pinned
in `source-manifest-v1.json`.

## 2. The fixed partition and its integral lattice

For odd \(a\bmod16\), \(b,d\bmod8\), put

\[
P(a,b,d): x_0=\eta^a x_1,\quad x_2=z^b x_3,\quad x_4=z^d x_5.\tag{1}
\]

Substitution gives zero in the actual equation of \(X\). The512 ideals are
distinct prime linear ideals. Use unsigned source phases

\[
p=(-a-1)/2,\quad q=-1-b,\quad r=-d\pmod8.
\]

Then in the \(y\) coordinates their equations are
\(y_1=\eta z^p y_0,y_3=\eta z^q y_2,y_5=\eta z^r y_4\).
The primitive support is the343 characters
\((u,8-u,v,8-v,w,8-w)\), \(1\leq u,v,w\leq7\). Both this support
and its negative are disjoint from the inherited36 Aoki characters. Therefore
every plane pairs zero with \(L_A\), and its projection to the retained old
Aoki/original marking is zero. This is an exact character separation, not a
comparison of dimensions.

Let \(h=h_X^2\). Holding two phases fixed and summing all eight values of
the third gives \(h\) **in Chow**: the corresponding codimension-two
linear section of \(X\) splits into eight distinct planes, each with
multiplicity one. Thus a basis for the plane lattice is

\[
\mathcal B=(P(p,q,r):0\leq p,q,r\leq6;h).\tag{2}
\]

For a triple with \(k\) entries equal7, expansion by these splitting
relations has coefficient \((-1)^k\) on each grid term and coefficient
\((1-(-7)^k)/8\) on \(h\). The script checks every one of the192
splitting identities in these integer coordinates.

For two planes let \(e\) be the number of equal pair slopes. Their linear
intersection has projective dimension \(e-1\). The source formula
\((1-(-7)^{m+1})/8\), where \(m\) is that dimension, gives

\[
P\cdot P'=0,1,-6,43\qquad(e=0,1,2,3).\tag{3}
\]

This also follows receiver-locally from refined intersection. A plane has
\(c(N_{P/X})=(1+h_X)^3/(1+8h_X)\), hence self-intersection43.
Two distinct planes meeting along a line meet cleanly: the excess line
bundle has degree \(c_1(N_{P/X}|_{\ell})-c_1(N_{\ell/P'})=-5-1=-6\).
A point intersection is transverse and has multiplicity1. The negative
line intersection is not its positive projective degree. These are regular
immersions in smooth \(X\), the hypotheses of Stacks0FV9. They do not
construct a model of a singular ambient moving fibre.

For completeness, the source integral primitivity has a short explicit
certificate. On a Pham translate with phase
\((t_0,0,t_1,0,t_2)\), a plane in (2) has period

\[
\prod_{j=0}^2s_8(p_j-t_j),\qquad s_8(0)=1,\ s_8(7)=-1,
\quad s_8(k)=0\text{ otherwise}.\tag{4}
\]

This is the inherited source-normalized Degtyarev--Shimada formula, including
its sign; it is not a fitted matrix. Restrict all \(t_j\) to0,...,6.
The period matrix is the third tensor power of the upper triangular
7-by-7 matrix with diagonal1 and upper diagonal-1, so its determinant is1.
The primitive Pham cycles pair zero with \(h\). Adding any integral plane
as the last test cycle makes its pairing with \(h\) equal1, producing a
344-by-344 unit determinant pairing matrix. This proves primitivity on this
receiver independently of numerical discriminant agreement, and reconstructs
the known source theorem.

The full Gram determinant is \(2^{1620}\). Indeed, subtract \(h/8\)
from each of the343 plane basis vectors. Their rational primitive Gram is
\((8I_7-J_7)^{\otimes3}/8\). Its determinant is \(8^{539}\), and
the orthogonal ambient entry8 gives \(8^{540}\). The exact matrix
calculation agrees. This lattice describes the whole343-character sector of
this fixed partition; it does not describe all Hodge characters or all15
pair partitions.

## 3. Arithmetic closure of the previous rank38 sector

For \(g\in(\mathbf Z/16)^\times\), coefficient conjugation gives

\[
g:P(a,b,d)\longmapsto P(ga,gb,gd).\tag{5}
\]

All512 planes have trivial stabilizer in \(\operatorname{Gal}(E/\mathbf Q)\),
because their first slope has odd exponent. This is arithmetic conjugation
of actual equations, distinct from coefficient action on an abstract
cohomology tensor product. The script checks every action and composition.

The original \(\Pi=P(1,0,0)\) has orbit \(\Pi_a=P(a,0,0)\), odd
\(a\). Their sum is \(h\), and their Gram matrix is \(49I_8-6J_8\).
They are independent, with determinant \(7^{14}\). The actual planes
\(Q_a=P(a,1,1)\) pair as \((\Pi_a,Q_b)=\delta_{ab}\), and also
pair zero with \(L_A\). Consequently, if
\(v+\sum c_a\Pi_a\), \(v\in L_A\otimes\mathbf Q\), is ambient
integral, pairing with the \(Q_a\) gives \(c_a\in\mathbf Z\), and
the inherited primitivity then gives \(v\in L_A\). Hence

\[
L_A+\sum_{a\text{ odd}}\mathbf Z\Pi_a
\]

is the primitive **rank44** arithmetic closure of the previous rank38
sector, of determinant \(7^{14}2^{276}\). Its plane invariant lattice
is just \(\mathbf Z h\); with the inherited fixed Aoki rank6 the fixed
rank is7. The composite field with the Aoki field is used implicitly by
restriction of arithmetic actions; no identification of \(E\) with
\(\mathbf Q(z,c)\) is made. This original plane orbit gives no nonzero
primitive rational-field direction.

## 4. Exact integral arithmetic descent in the larger plane sector

There are64 arithmetic orbits of (1), each of size8. Each reduced union is
defined by the intersection of its conjugate prime ideals. It is invariant
with its structure-sheaf inclusion and therefore descends to \(\mathbf Q\)
by Galois descent of quasi-coherent ideals (Stacks0CDR). Each geometric
component has multiplicity one, so its integral cycle pulls back to the sum
of the eight distinct planes. No division by a geometric stabilizer occurs.

The runnable calculation writes the64 orbit-cycle vectors in (2). Their
rational span is the fixed space: averaging any vector in the plane lattice
expresses its invariant part in this span. Saturating that row lattice in
\(\mathbf Z^{344}\) therefore gives exactly the integral fixed lattice.
It has **rank35**. In the displayed fixed basis the64 orbit sums have Smith
factors all1. This is stronger than equality of rational ranks: the actual
integral orbit-cycle image equals the entire integral fixed lattice of this
specified plane sector.

The output retains integer certificates \(U O=I_{35}\) and
\(F V^t=I_{35}\), where \(O\) is the64-by-35 orbit matrix and \(F\)
the35-by-344 fixed-basis matrix. It also checks all eight arithmetic actions
on \(F\). Thus the finite checker returns an actual integer combination of
64 rational orbit cycles for every supplied bounded integral fixed vector.
The degree-zero kernel has rank34, so it supplies34 primitive invariant
directions with integral rational-field algebraic-cycle representatives.
Signed combinations are cycles; they are not asserted to be effective.

This does not compute a Chow kernel or rational-equivalence classification.
It does not decide all integral Chow descent on \(X\). In particular these
primitive directions are orthogonal to \(L_A\); they do not fill any of
the missing fixed vectors in the old index256 Aoki orbit image. The
rational sum of the entire plane sector and \(L_A\) has rank380, but
primitivity or mixed integral gluing of that full sum has **not** been
computed here. The rank44 primitivity statement above has its own exact proof.

## 5. A concrete nonzero primitive rational-field cycle

Let \(S\) be the sum of conjugates of \(P(1,1,0)\). Its reduced union
has the following rational Groebner basis:

\[
\begin{split}
&x_0^8+x_1^8,\quad x_0^6x_2+x_1^6x_3,\quad
x_0^4x_2^2+x_1^4x_3^2,\\
&x_0^2x_2^3+x_1^2x_3^3,\quad x_2^4+x_3^4,\quad
x_1^2x_2-x_0^2x_3,\quad x_4-x_5.
\end{split}\tag{6}
\]

The checker constructs this ideal by intersecting the eight actual prime
plane ideals, verifies rational coefficients and zero ambient remainder,
and computes Hilbert polynomial \(4t^2+8t-36\), degree8. Radicallity
follows from that prime-ideal intersection, not merely from its degree.
The eight-by-eight linear-stack ranks check every intersection dimension.
Each plane meets one conjugate along a line and six in a point. Thus

\[
S^2=8(43-6+6)=344,\quad S\cdot h=8,\quad (S-h)^2=336.
\]

The primitive vector \(S-h\) has coordinate content1 in the saturated
plane basis, so it is primitive in ambient integral cohomology. Its square
is nonzero. Although it pairs evenly with every plane of this partition,
that observation does not imply divisibility by2 in ambient cohomology;
the integral Pham duals distinguish the two statements. This is a useful
hostile control against inferring ambient integrality from algebraic pairings
alone. In contrast the original \(\Pi\)-orbit ideal is
\((x_0^8+x_1^8,x_2-x_3,x_4-x_5)\), with Hilbert polynomial
\(4t^2-16t+36\), and represents \(h\), with zero primitive part.

## 6. First-order moving obstruction and singular receiver guard

For the actual two-parameter perturbation
\(F_{s,t}=F+sH_1+tH_2\),
\(H_1=x_0^4x_1^4\), \(H_2=x_3^4x_4^4\), use Villaflor
arXiv:1812.03964v5 Corollary8.2. Its complete-intersection-type hypothesis
holds for each plane and every integer orbit sum. For slopes
\((\lambda_0,\lambda_1,\lambda_2)\) in (1), the actual interleaved
Jacobian determinant is

\[
Q_P=-512\prod_{j=0}^2\sum_{k=0}^6
\lambda_j^{k+1}x_{2j}^{6-k}x_{2j+1}^{k}.
\]

Modulo \(J_F=(x_0^7,\ldots,x_5^7)\), \(H_1Q_P=0\) and
\(H_2Q_P\ne0\) for every one of the512 planes. For \(S\), summing
the actual eight determinants gives the same kernel \(t'=0\); its
\(H_2\) obstruction has nine monomials, including
\(4096x_0x_1^5x_2^6x_3^4x_4^4x_5^6\). The original orbit sum has
zero primitive determinant, as it must for \(h\).

Thus the new nonzero rational-field primitive class cannot continue as a
flat Hodge class in the retained curved direction with nonzero \(t'/s'\).
This obstruction applies to the class, so changing its support does not
remove this particular first-order obstruction. It says nothing stronger
about the different old \(C_1,C_2\) classes, whose first-order cancellation
is inherited. Along \(t=0\) the planes do have the explicit local
continuation obtained by replacing the first slope by a root of
\(\lambda^8+1+s\lambda^4=0\); the derivative at \(s=0\) is nonzero.
This supplies a bounded positive control, not a family in the curved direction.

The union (6) has intersecting plane components; these are not the sixteen
ordinary double points of the old residual surface. The refined line
calculation in Section2 is the relevant new local receiver. A regular or
semistable model of the ramified singular ambient moving family and its
exceptional specialization remain separate pending producers.
