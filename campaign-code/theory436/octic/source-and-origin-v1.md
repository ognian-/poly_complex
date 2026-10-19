# Source comparison and geometric origin of the degree128 surface

Primary sources were read after the blind packet was frozen. The three
byte-pinned PDFs and extracted texts are the existing files under
`campaign-code/theory435/octic/sources/`; no mirror file was changed.

| Source | Exact scope used | What it does not supply here |
|---|---|---|
| N. Aoki, *Some new algebraic cycles on Fermat varieties*, J. Math. Soc. Japan39 (1987),385–396; printedp388, Theorem1.4 and Remark2.2 | The explicit p=2 standard curve and nonzero standard character component; join/deletion algebraicity | The saturated degree128 S ideal, its boundary linkage multiplicities, its coefficient-normalized class, or this integral orbit lattice |
| R. Villaflor Loyola, *Periods of complete intersection algebraic cycles*, arXiv:1812.03964v5, Theorem1.1, Theorem1.2, Proposition5.1, Definition8.1, Corollary8.1 and Remark8.1 | Exact interleaved Jacobian class and socle pairing for complete-intersection-type signed cycles; deformation permits singular complete intersections with the stated hypotheses | A universal algebraization procedure or sufficient criterion for primitive integral Betti saturation; Remark8.1 gives necessary integrality conditions |
| Miranda–Movasati–Rufino–Villaflor, arXiv:2609.27301v2, §§3.3–3.4, Definitions3.7–3.8 and Proposition3.7 | Current explicit normalization of the Aoki–Shioda standard curve and its standard character; how that construction enters the character operations | This particular residual-Chow formula or its integral orbit/module equality |

The last column is a bounded comparison of the inspected passages and objects,
not a global literature novelty proof. In particular the character
\((1,5,6,1,5,6)\) is already algebraic by the two standard tuples and deletion
of \((4,4)\). The paper should not claim new algebraicity of this character.
The previous explicit map comparison identifies each actual residual Z_c as
a degree4 Shioda image of two phased genus9 Aoki standard curves. It does
not identify S with one of those residual surfaces: their degrees are128
and16 respectively, and S is their signed linkage combination with h².

The source-normalized determinant is adapted to the *literal signed*
polynomial F. There is no unrecorded all-plus coordinate change. The
six-by-six determinant, its factored expression, and its pole-three
pairing are executed anew because they are necessary inputs to the new
orbit/index and marking calculations. Written source results,
separately callable checks, and native atlas composition remain distinct.

## A rational-scroll origin

Set

\[
 K=\sqrt2(x_0x_1)^2,\quad L=\sqrt2(x_3x_4)^2,\quad
 C=x_2^4,\quad D=x_5^4,\quad
 U=x_0^4+x_1^4,\quad V=x_3^4+x_4^4.
\]

The six quartics give a morphism
\(\phi:\mathbf P^5\to\mathbf P^5\),
\(x\mapsto[K:L:V:C:D:U]\). They have no common projective zero:
K=U=0 forces x0=x1=0, L=V=0 forces x3=x4=0, and C=D=0 forces x2=x5=0.
Since \(\phi^*\mathcal O(1)=\mathcal O(4)\) is ample, φ is finite.
It is flat: source and target are smooth of the same dimension, so the
finite local modules satisfy the Cohen–Macaulay flatness criterion.

In the target take the Segre image of a projective line times the smooth
conic \(v^2=k^2+l^2\). Explicitly its points are the rank-one matrices

\[
 \begin{pmatrix}K&L&V\\C&D&U\end{pmatrix}
 =\begin{pmatrix}\lambda k&\lambda l&\lambda v\\
 \mu k&\mu l&\mu v\end{pmatrix},
 \qquad v^2=k^2+l^2.
\]

Its six quadratic equations are the three two-by-two minors and

\[
 V^2-K^2-L^2=0,\quad U^2-C^2-D^2=0,\quad VU-KC-LD=0.
\]

This is a degree4 rational normal scroll (the Segre line-conic surface),
and it lies in the quadric
\(U^2-K^2-C^2+V^2-L^2-D^2=0\). The pullback quadric is exactly F.
The inverse-image fundamental cycle is the flat pullback of the degree4
codimension-three target class, hence has degree \(4\cdot4^3=256\).
The independent homogeneous Hilbert-polynomial calculation gives the
same degree.

On the dense coordinate torus its rank-one equation KD=LC becomes

\[
 (x_0x_1x_5^2-x_3x_4x_2^2)
 (x_0x_1x_5^2+x_3x_4x_2^2)=0.
\]

The plus sheet is the torus-saturated scheme with equations

\[
 x_0x_1x_5^2-x_3x_4x_2^2=0,\quad KU-CV=0,\quad
 K^2-V^2+L^2=0;
\]

this is the actual S. The phase x5→i x5 exchanges it with the other
sheet, while preserving the signed octic. The inspectable ideal
certificate verifies the saturated inverse image is exactly the reduced
union of the two sheets, with no extra coordinate-boundary components.
Each therefore has degree128. This origin concerns two square-root
choices in KD=LC; it should not be confused with a different historical
plus/minus convention for the sign of KU−CV.

## Global linkage certificate and boundary lengths

For \(J=(F,Q_1,Q_2)\), let \(I\) be the saturated ideal of S and
\(E=J:I\). The certificate prints all16 generators of I, all reduced
Groebner bases used, and exact polynomial multiplier witnesses for each
\(T^n g\in(Q_1,Q_2,Q_3)\), where \(T=x_0\cdots x_5\) and g is a printed
generator of I. The colon fixed-point equality \(I:T=I\) and these
memberships make the saturation audit inspectable. It also retains
two-direction polynomial lifts for the global ideal equalities

\[
 I\cap E=J,\qquad E:T^\infty=\bigcap_{d^4=-2}I(Z_d),
\]
\[
 \sqrt E=\bigcap_d I(Z_d)\cap(x_0,x_2,F)\cap(x_1,x_2,F).
\]

At the generic point of \(T_0=(x_0=x_2=F=0)\), Q1 eliminates
\(x_0=B x_2^2/(x_1x_5^2)\). Then

\[
 Q_2=x_2^4\bigl(\sqrt2 B^2U/x_5^4-V\bigr),
\]

and the remaining factor has nonzero residue modulo T0. Its local
multiplicity is4; x0↔x1 gives the other boundary multiplicity4. Since
both coordinate sections have class h², the resulting equality is

\[
 32h^2=[S]+\sum_{d^4=-2}[Z_d]+4[T_0]+4[T_1],
 \qquad [S]=24h^2-\sum_d[Z_d].
\]

This is a global homogeneous-ideal computation with explicit boundary
components. The old excess-curve Samuel multiplicity8 versus colength7
concerns different subschemes and is not changed or set to zero here.
